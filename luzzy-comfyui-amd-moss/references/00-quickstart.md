# ComfyUI + MOSS-Image 本地部署（AMD RX 6800 XT）

本目录是这台机器的 ComfyUI 本地绘图环境，按“官方 ComfyUI AMD 便携包 + MOSS-Image 原生工作流”部署。

## 硬件与环境

| 项目 | 实际情况 |
|---|---|
| CPU | AMD Ryzen 5 7500F（6C/12T） |
| 内存 | 32GB DDR5-4800 |
| 显卡 | AMD Radeon RX 6800 XT 16GB（RDNA2 / gfx1030） |
| 系统 | Windows 11 23H2（22631） |
| 数据盘 | 项目数据盘（1TB SSD，盘符由部署环境决定） |
| ComfyUI | v0.44.0（官方 Windows AMD 便携包解压） |
| 推理后端 | **venv + ROCm 10.1 PyTorch（device-gfx1030）** |
| 实际模型 | **bf16 扩散模型**（int8 在 gfx1030 上不可用，见 docs/06） |

## 目录结构

```text
<PROJECT_ROOT>\
├─ app\                         ComfyUI 便携版本体（解压后）
├─ downloads\                   安装包与节点 zip
│  ├─ ComfyUI_windows_portable_amd.7z
│  └─ nodes\                    自定义节点包
├─ docs\                        知识库（先看这里）
│  ├─ 01-AMD-ComfyUI-部署知识库.md
│  ├─ 02-MOSS-Image-模型与工作流.md
│  ├─ 03-文件映射与安装清单.md
│  ├─ 04-验证与故障排查.md
│  └─ 05-资料来源.md
├─ workflows\                   原始工作流备份
│  ├─ 快速出图.json
│  └─ 精修.json
└─ scripts\                     安装/校验脚本
```

部署完成后，模型会放在：

```text
ComfyUI\models\diffusion_models\moss_image_base_bf16.safetensors
ComfyUI\models\text_encoders\moss\qwen3.5_9b_int8_convrot.safetensors
ComfyUI\models\vae\flux2-vae.safetensors
ComfyUI\models\loras\*.safetensors
```

## 启动

双击 `start_comfyui.bat` 即可（内部使用 `venv\Scripts\python.exe`）。

等价命令：

```bat
cd /d <PORTABLE_ROOT>
<PROJECT_ROOT>\venv\Scripts\python.exe -s ComfyUI\main.py --windows-standalone-build --use-pytorch-cross-attention --preview-method auto --reserve-vram 1.5 --disable-pinned-memory
```

浏览器打开 `http://127.0.0.1:8188`，把 `workflows\快速出图.json` 或 `精修.json` 拖进页面即可。

## 两个工作流

- `快速出图.json`：42 个节点，base 模型 + 8 个启用的 LoRA，适合快速出图。
- `精修.json`：45 个节点，在快速出图基础上加 VAEEncode / 二次采样 / 对比节点，适合精修。

两个工作流启用中的 LoRA 全部已在本地；被绕过（mode=4）的 9 个风格/滑块 LoRA 目前缺失，不影响默认出图，需要时再补。

## 重要备注

1. `moss base_copy.safetensors` 是画 **shipilka** 用的 LoRA，使用时提示词必须包含 `shipilka`。
2. 分辨率宽高必须是 **16 的倍数**；推荐 1–2MP，模型可外推到约 4MP。
3. 官方模板默认 25 步、CFG 2.5、`er_sde`；Base 官方推荐 50 步、CFG 3、`euler`。
4. SLG（Skip Layer Guidance）官方层是 22；工作流里已带 `SkipLayerGuidanceDiTSimple`。
5. Windows 11 23H2 可用，但 ROCm 10 官方矩阵验证的是 25H2；如果遇到驱动/ROCm 兼容问题，优先升级系统与 Adrenalin 驱动。

## 当前状态

- [x] 便携包下载/解压
- [x] 模型归位（bf16 扩散模型已下载并校验 SHA256）
- [x] 自定义节点安装
- [x] 启动验证（`Device: cuda:0 AMD Radeon RX 6800 XT : native`）
- [x] 工作流加载验证（所有节点类型已注册）
- [x] 出图冒烟测试（512×512，success）

> **重要**：官方 AMD 便携包内置的 ROCm 7.2.1 在 gfx1030 上会导致 torch 崩溃；本机已改用 venv + ROCm 10.1。int8 扩散模型因 hipBLASLt 缺 gfx1030 kernel 不可用，实际使用 bf16 模型。详细见 `06-deployment-record.md`。
