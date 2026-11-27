# 06 · 本机实际部署记录（2026-11-04）

> 本文记录这台机器上真实执行过的步骤、报错和最终可用配置。优先级高于通用教程。

## 1. 最终可用配置

| 项目 | 实际值 |
|---|---|
| ComfyUI | v0.44.0（官方 Windows AMD 便携包解压） |
| Python | 3.13.17（系统安装，独立 venv） |
| PyTorch | **2.13.0+rocm10.1.0** |
| ROCm SDK | 10.1.0（`device-gfx1030`） |
| GPU 识别 | `Device: cuda:0 AMD Radeon RX 6800 XT : native` |
| 扩散模型 | **`moss_image_base_bf16.safetensors`（9.47GB）** |
| 文本编码器 | `qwen3.5_9b_int8_convrot.safetensors`（9.08GB） |
| VAE | `flux2-vae.safetensors`（0.32GB） |
| 启动脚本 | `<PROJECT_ROOT>\start_comfyui.bat` |
| Web UI | `http://127.0.0.1:8188` |

## 2. 官方 AMD 便携包的问题

官方 `ComfyUI_windows_portable_amd.7z`（v0.44.0）内置：

- Python 3.12.10
- **torch 2.9.1+rocm7.2.1**

在 RX 6800 XT（gfx1030）上，`import torch` 直接崩溃：

```text
退出码 -1073741819 (0xC0000005, access violation)
```

原因：ROCm 7.2.1 的 Windows 包不支持 gfx1030（HIP SDK 7.2 表中 RX 6800 XT 为 ❌）。

**处理**：不使用便携包自带的 `python_embeded`，改用系统 Python 3.13 + 独立 venv + ROCm 10.1 的 `device-gfx1030` 轮子。ComfyUI 源码仍用便携包里的 v0.44.0。

## 3. 手工安装命令（已执行）

```powershell
# Python 3.13
winget install --id Python.Python.3.13 -e --silent

# venv
<PYTHON_EXE> -m venv <PROJECT_ROOT>\venv

# ROCm 10.1 + gfx1030
<PROJECT_ROOT>\venv\Scripts\python.exe -m pip install --index-url https://stable.repo.amd.com/rocm/whl-next/ `
  "torch[device-gfx1030]==2.13.0+rocm10.1.0" `
  "torchvision[device-gfx1030]==0.28.0+rocm10.1.0" `
  "torchaudio==2.11.0.2+rocm10.1.0"

# ComfyUI 依赖（官方 PyPI + 代理）
<PROJECT_ROOT>\venv\Scripts\python.exe -m pip install -r `
  <COMFYUI_ROOT>\requirements.txt `
  -i https://pypi.org/simple --proxy http://127.0.0.1:7890
```

验证：

```text
torch 2.13.0+rocm10.1.0
cuda_available True
device AMD Radeon RX 6800 XT
```

## 4. int8 模型的致命问题

使用 `moss_image_base_int8_convrot.safetensors` 跑 KSampler 时：

```text
RuntimeError: CUDA error: HIPBLAS_STATUS_INVALID_VALUE when calling
`hipblasLtMatmulAlgoGetHeuristic(...)`

rocblaslt error: Cannot read "TensileLibrary_lazy_gfx1030.dat"
rocblaslt error: Could not load "TensileLibrary_lazy_gfx1030.dat"
hipModuleLoad failed: Kernels.so-000-gfx1030.hsaco: file not found
```

结论：

- ROCm 10.0 和 10.1 的 Windows 包都**没有 gfx1030 的 rocBLASLt int8 kernel**；
- `comfy_kitchen` 的 int8 线性层走 `torch._int_mm` → hipBLASLt，因此在 gfx1030 上必挂；
- 禁用 hipBLASLt（`TORCH_BLAS_PREFER_HIPBLASLT=0`）无效；
- `preferred_blas_library` 在 Windows 上不支持；
- `torch.mm` 对 int8 直接报 `"addmm_cuda" not implemented for 'Char'`。

**处理**：改用官方 **bf16** 扩散模型，避开了 int8 路径。int8 文件保留，等 ROCm/hipBLASLt 修复后可再试。

## 5. 模型归位结果

```text
ComfyUI\models\diffusion_models\
  moss_image_base_bf16.safetensors        9.47GB  （实际使用）
  moss_image_base_int8_convrot.safetensors 5.04GB （保留，当前不可用）
ComfyUI\models\text_encoders\moss\
  qwen3.5_9b_int8_convrot.safetensors      9.08GB
ComfyUI\models\vae\
  flux2-vae.safetensors                    0.32GB
ComfyUI\models\loras\
  BunnySlop_MOSS.safetensors
  ChenbinStyleAnimaKrea2_v10MossImage.safetensors
  cunnyfunky_moss_v1_lokr.safetensors
  kzmynon-moss-v1_comfyui.safetensors
  lodestones-8-steps-dmd2-lora.safetensors
  moss base_copy.safetensors
  moss_age_silder_rank2.safetensors
  moss_anima_pure_text_slider_rank16.safetensors
```

bf16 模型 SHA256（HF LFS 校验通过）：

```text
cacd158728a1fb9e57c408a922b54752ec71fceb566b3821269927964e62b41f
```

## 6. 自定义节点

已安装：

| 节点包 | 状态 |
|---|---|
| ComfyUI-Manager | 已装 |
| ComfyUI_Comfyroll_CustomNodes | 已装 |
| ComfyUI-KJNodes | 已装（`triton` 可选 VAE 节点警告，不影响 MOSS） |
| rgthree-comfy | 已装（Fast Groups Bypasser 是前端节点，`/object_info` 不显示属正常） |
| ComfyUI_LC123_nodes | 已装 v1.55.4，159 节点 |
| ComfyUI-INT8-Fast-ROCM | 已下载，但 import 失败（缺 triton），已重命名为 `.disabled` |

### `LCMOSSBoxEdit` 缺失

两个工作流里有一个私有节点 `LCMOSSBoxEdit`，它**不在 LC123 v1.55.4 的任何公开版本/历史里**，`LCMOSSLayoutPrompt` 和 `LCBoundingBoxes` 是公开的，但 `LCMOSSBoxEdit` 是朋友本地/私有的节点。

处理：在 `快速出图.json` / `精修.json` 的副本中，把它替换成核心 `ImagePass`（只保留 image 直通），其余链路不变。原版备份在 `workflows\original\`。

## 7. 工作流改动

- UNETLoader 从 `moss_image_base_int8_convrot.safetensors` 改为 **`moss_image_base_bf16.safetensors`**。
- `LCMOSSBoxEdit` → `ImagePass`。
- 其他 42/45 个节点保持不变。
- 已复制到：
  - `<PROJECT_ROOT>\workflows\快速出图.json`
  - `<PROJECT_ROOT>\workflows\精修.json`
  - `ComfyUI\user\default\workflows\`（UI 里直接可见）

## 8. 冒烟测试结果

使用 ComfyUI API 跑最小 MOSS 图：

- 模型：`moss_image_base_bf16.safetensors`
- 文本编码器：`moss\qwen3.5_9b_int8_convrot.safetensors`
- 分辨率：512×512
- 步数：12，CFG 2.5，Euler / simple
- **状态：success**
- 输出：`ComfyUI\output\moss_bf16_smoke_00001_.png`（354,239 bytes）
- 画面：雨天咖啡馆、窗台猫，与提示词一致

设备日志：

```text
Total VRAM 16368 MB, total RAM 32374 MB
pytorch version: 2.13.0+rocm10.1.0
AMD arch: gfx1030
Device: cuda:0 AMD Radeon RX 6800 XT : native
```

## 9. 启动方式

双击 `<PROJECT_ROOT>\start_comfyui.bat`，然后浏览器打开：

```text
http://127.0.0.1:8188
```

把 `快速出图.json` 或 `精修.json` 拖进页面即可。

## 10. 已知限制

1. **int8 扩散模型不可用**：gfx1030 上 hipBLASLt 缺 int8 kernel；必须用 bf16（或等 ROCm 修复）。
2. **显存偏紧**：bf16 模型 9.47GB + int8 文本编码器 9.08GB，16GB 显存靠 ComfyUI 的异步卸载；建议关掉浏览器大页面、录屏、Unity 等。若 OOM：
   - 分辨率降到 512×512 或 384×384（16 的倍数）；
   - 步数降到 12–20；
   - 启动加 `--reserve-vram 1`；
   - 或换 `qwen3.5_9b_w4a8_gptq.safetensors`（6.84GB，需另下）。
3. **9 个可选 LoRA 缺失**：默认被绕过（mode=4），不影响出图；需要时向朋友要文件。
4. **`LCMOSSBoxEdit` 私有节点缺失**：已用 ImagePass 直通替代，box edit 分支不再执行；需要原功能得向朋友要节点包。
5. **ALCOM/Unity 许可证**：与本任务无关，但 Unity Hub 登录仍需用户完成。
