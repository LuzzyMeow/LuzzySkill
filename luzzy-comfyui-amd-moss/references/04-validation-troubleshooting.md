# 04 · 验证与故障排查

## 1. 启动前检查

```powershell
# 便携包路径
Test-Path <PORTABLE_ROOT>\python_embeded\python.exe

# 模型
Test-Path <COMFYUI_ROOT>\models\diffusion_models\moss_image_base_bf16.safetensors
Test-Path <COMFYUI_ROOT>\models\text_encoders\moss\qwen3.5_9b_int8_convrot.safetensors
Test-Path <COMFYUI_ROOT>\models\vae\flux2-vae.safetensors
```

（实际路径以解压后的文件夹名为准。）

## 2. 启动成功的判据

日志中应出现：

```text
Total VRAM 16384 MB, total RAM 32768 MB
pytorch version: 2.x.x+rocm10.x
Device: cuda:0 AMD Radeon RX 6800 XT : native
Using pytorch cross attention
To see the GUI go to: http://127.0.0.1:8188
```

- `native` 表示 ROCm 正常识别 gfx1030；
- 如果显示 `cpu` 或 `Device: cpu`，说明 PyTorch 没装对；
- 如果 `torch.cuda.is_available()` 为 False，见下面“ROCm 不识别”。

验证 PyTorch：

```bat
python_embeded\python.exe -c "import torch; print(torch.__version__); print(torch.cuda.is_available()); print(torch.cuda.get_device_name(0))"
```

应输出 `True` 与 `AMD Radeon RX 6800 XT`。

## 3. 节点是否装齐

启动后访问：

```text
http://127.0.0.1:8188/object_info
```

在返回 JSON 中搜索以下 key，存在即节点已加载：

- `CR Prompt Text`
- `JoinStringMulti`
- `Fast Groups Bypasser (rgthree)`
- `LCMOSSLayoutPrompt`
- `LCMOSSBoxEdit`
- `LCBoundingBoxes`
- `LCBatchImageComparer`
- `UNETLoader`、`CLIPLoader`、`VAELoader`、`LoraLoaderModelOnly`

如果工作流打开后出现红色缺失节点，按 `docs/03` 的节点清单安装对应包。

## 4. 常见问题

### 4.1 `torch.cuda.is_available()` 为 False / 设备显示 CPU

- 确认用的是 **AMD 便携包**，不是 NVIDIA/CPU 包；
- 确认 Windows 是 64 位，Python 3.13；
- 更新 AMD Adrenalin 驱动；
- 检查是否误装了 CPU 版 torch：`pip uninstall torch torchvision torchaudio` 后重装 AMD 包；
- 看日志中的 `pytorch version` 是否带 `+rocm`。

### 4.2 `hipErrorNoBinaryForGpu` / `gfx1030 not supported`

- 说明当前 torch 的 device kernel 与 gfx1030 不匹配；
- 用官方 AMD 便携包（ROCm 10 多架构）应包含 gfx1030；
- 若仍失败，尝试环境变量 `HSA_OVERRIDE_GFX_VERSION=10.3.0`（ComfyUI README 对 6700/6600 的建议；6800/6900 理论上不需要）；
- 仍失败则换 `comfyui-rocm` 的 gfx1030 包。

### 4.3 OOM（显存不足）

- 分辨率降到 1MP 或 0.5MP；宽高保持 16 的倍数；
- 减少步数（25 → 20/15）；
- 关闭浏览器其他标签、Unity、录屏；
- 启动加 `--reserve-vram 1`；
- 确认用的是 `int8_convrot`，不是 bf16；
- 不要一开始就上 `--lowvram`，16GB 跑 5B int8 一般够。

### 4.4 工作流节点变红 / 缺失

- 更新 ComfyUI 到 ≥0.42.0（本机 0.44.0）；
- 安装 `docs/03` 的 5 个节点包；
- 重启 ComfyUI，让 `custom_nodes` 重新加载；
- 看启动日志 `Cannot import ... custom_nodes` 的报错，按缺包补。

### 4.5 模型下拉框里找不到文件

- 文件名必须与工作流完全一致（含 `moss\` 子目录）；
- 放错目录：扩散模型 `diffusion_models`、文本编码器 `text_encoders`、VAE `vae`、LoRA `loras`；
- 刷新页面或重启 ComfyUI；
- 检查文件是否为 0 字节/未下载完整。

### 4.6 出图没有文字 / 排版乱

- 用 layout 工作流，给每个 box 写 caption；
- 文字要写进 box 的 caption，不要只写在总提示词；
- 分辨率保持 1–2MP；宽高 16 的倍数；
- 官方 Base 用 50 步、CFG 3、Euler；模板默认 25 步、CFG 2.5 是快速预览。

### 4.7 首次启动特别慢

- 首次会编译 kernel / 缓存，正常；
- 可设 `PYTORCH_TUNABLEOP_ENABLED=1`，但第一次会更慢；
- 0.30.x 曾有 pinned memory 回归；如果加载异常慢，加 `--disable-pinned-memory`；
- 把 `<PROJECT_ROOT>` 加入杀毒排除项。

### 4.8 端口被占用

```bat
python_embeded\python.exe -s ComfyUI\main.py --port 8189
```

然后访问 `http://127.0.0.1:8189`。

## 5. 冒烟测试建议

1. 打开 `快速出图.json`，确认没有红色节点；
2. 分辨率选 1MP（如 1024×1024 或 1344×768，16 的倍数）；
3. 步数先 20，CFG 2.5；
4. 提示词写一个简单场景，点 Queue；
5. 看控制台是否出现 KSampler 进度与显存占用；
6. 出图后检查画面、文字、LoRA 风格是否符合预期；
7. 再试 `精修.json` 的图生图链路。

## 6. 参考

- ComfyUI 系统要求与 AMD Windows 说明：https://docs.comfy.org/installation/system_requirements
- ComfyUI README（AMD 安装、HSA_OVERRIDE、性能建议）：https://github.com/comfyanonymous/ComfyUI
- MOSS-Image 官方教程（分辨率、步数、CFG、SLG、layout）：https://docs.comfy.org/tutorials/image/moss-image/moss-image
- comfyui-rocm（AMD 排错参考）：https://github.com/patientx-cfz/comfyui-rocm

## 7. 本机实测错误与解决（2026-11-04）

- `HIPBLAS_STATUS_INVALID_VALUE ... hipblasLtMatmulAlgoGetHeuristic` + `TensileLibrary_lazy_gfx1030.dat` missing：
  gfx1030 没有 rocBLASLt int8 kernel；**换 bf16 模型**解决。
- `torch 2.9.1+rocm7.2.1` 导入即 `0xC0000005`：
  ROCm 7.2.1 不支持 gfx1030；换 **ROCm 10.1 venv**（本项目已换）。
- `ComfyUI-INT8-Fast-ROCM` 导入失败：缺 `triton`；已禁用，不影响 MOSS。
- bf16 冒烟测试：512×512、12 步、Euler/simple，状态 success，输出 `moss_bf16_smoke_00001_.png`。
