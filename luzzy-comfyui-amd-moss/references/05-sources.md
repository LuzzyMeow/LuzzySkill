# 05 · 资料来源与置信度

> 调研日期：2026-11-04；官方版本复核 2026-11-25。以下按“官方/一手 > 社区实测 > 二手文章”排序。

## A. 官方/一手（高置信度）

1. **ComfyUI 官方系统要求**
   - https://docs.comfy.org/installation/system_requirements
   - 关键：AMD GPU (Windows) 使用 ROCm 10.x 多架构 PyTorch（当前矩阵 10.2.0），支持 RDNA 2/3/3.5/4，无需 HIP SDK；Python 3.13 推荐，Chrome 143+。

2. **ComfyUI 官方 README**
   - https://github.com/comfyanonymous/ComfyUI
   - 关键：AMD Windows 安装命令、`device-*` extras、`HSA_OVERRIDE_GFX_VERSION` 建议、`PYTORCH_TUNABLEOP_ENABLED=1`。

3. **ComfyUI 官方 MOSS-Image 教程**
   - https://docs.comfy.org/tutorials/image/moss-image/moss-image
   - https://docs.comfy.org/tutorials/image/moss-image/moss-image.md（可直接抓取的 Markdown）
   - 关键：MOSS 5B、Qwen3.5-9B、FLUX.2 VAE、模型文件、ComfyUI ≥0.42/0.43、25 步/CFG 2.5、Base 50 步/CFG 3、SLG 层 22、分辨率 16 倍数、1–2MP、layout 用法、Edit/Color & Depth、Prompt Enhancer、>2MP 两阶段放大。
   - 配套内置节点文档：`https://docs.comfy.org/built-in-nodes/CreateBoundingBoxes`、`MOSSImageLayoutPrompt`、`SkipLayerGuidanceDiTSimple`、`ModelSamplingAuraFlow`。

4. **OpenMOSS/MOSS-Image 仓库与 ComfyUI 说明**
   - https://github.com/OpenMOSS/MOSS-Image
   - https://github.com/OpenMOSS/MOSS-Image/blob/main/comfyui/README.md
   - 关键：原生 ComfyUI 支持于 2026-10-16 合并（commit `e087d8f6`）；v0.41.3 不含；使用 Load Diffusion Model、CLIPLoader type `moss_image`、Load VAE；原生模型 shift 5。

5. **Comfy-Org/MOSS-Image 权重库**
   - https://huggingface.co/Comfy-Org/MOSS-Image
   - 关键：base/sft 的 bf16 与 int8_convrot 文件、qwen3.5_9b 的 bf16/int8/w4a8 文件、flux2-vae small/常规文件、目录结构。

6. **AMD HIP SDK 7.2 Windows 支持表**
   - https://rocm.docs.amd.com/projects/install-on-windows/en/latest/reference/system-requirements.html
   - 关键：RX 6800 XT（gfx1030）在 HIP SDK 7.2 表中为 ❌；用于说明旧栈限制，不代表 ROCm 10 多架构包。

7. **AMD ROCm 10.2 兼容矩阵**
   - https://rocm.docs.amd.com/en/latest/compatibility/compatibility-matrix.html
   - 关键：最新稳定版 10.2.0（页面日期 2026-08-26）；Radeon 的 Windows 验证系统为 Windows 11 25H2；LLVM target 含 gfx1030；HIP 7.17.0 / hipBLASLt 1.5.0 / rocBLAS 5.8.0 / MIOpen 3.6.2 / LLVM 24.0.0。
   - PyTorch 版本组合：https://rocm.docs.amd.com/projects/ai-ecosystem/en/latest/frameworks/pytorch/install.html（ROCm 10.2.0/10.1.0/10.0，PyTorch 2.15.0/2.14.0/2.13.0/2.12.0）。

## B. 社区实测/开源项目（中高置信度）

8. **comfyui-rocm（patientx-cfz）**
   - https://github.com/patientx-cfz/comfyui-rocm
   - 关键：RX 6800 作者实测，支持 RDNA1–4；自动装 AMD ROCm/PyTorch；含 Triton/Sage/Flash Attention、INT8 Fast ROCm。

9. **ComfyUI-Zluda（patientx）**
   - https://github.com/patientx/ComfyUI-Zluda
   - 关键：Windows ZLUDA 路线、RX 6800+、杀软误报说明。

10. **ComfyUI_LC123_nodes**
    - https://github.com/lonecatone23/ComfyUI_LC123_nodes
    - 关键：`LCBoundingBoxes`、`LCMOSSLayoutPrompt`、`LCMOSSBoxEdit`、`LCBatchImageComparer` 等节点来源。

11. **ComfyUI_Comfyroll_CustomNodes**
    - https://github.com/Suzie1/ComfyUI_Comfyroll_CustomNodes
    - 关键：`CR Prompt Text`。

12. **ComfyUI-KJNodes**
    - https://github.com/kijai/ComfyUI-KJNodes
    - 关键：`JoinStringMulti`。

13. **rgthree-comfy**
    - https://github.com/rgthree/rgthree-comfy
    - 关键：`Fast Groups Bypasser (rgthree)`。

## C. 二手文章/测试（中置信度，仅作参考）

14. **DirectML vs ROCm 性能测试（RX 7900 XT/XTX）**
    - https://news.mydrivers.com/1/973/973880.htm
    - 关键：ROCm Ubuntu 比 Windows DirectML 快约 94–96%；用于说明 DirectML 不推荐。

15. **WSL2 + RX 6800 XT 讨论**
    - https://github.com/ROCm/TheRock/discussions/8046
    - 关键：gfx1030 在 WSL2 下支持不稳定。

## D. 本机实测（最高置信度，针对这台机器）

- 硬件：`Win32_Processor` / `Win32_VideoController` / 注册表 `HardwareInformation.qwMemorySize` 读取。
- 显卡：AMD Radeon RX 6800 XT，16GB；驱动 32.0.21045.16010。
- 系统：Windows 11 Pro 23H2，22631。
- 内存：32GB DDR5-4800；D 盘致仕 Ti600 1TB SSD，约 560GB 可用。
- ComfyUI：v0.44.0 AMD 便携包（部署记录见 `06-deployment-record.md` 与启动日志）。
- 官方 AMD 便携包 v0.44.0 内置 torch 2.9.1+rocm7.2.1，在 gfx1030 上 `import torch` 崩溃。
- 改装 torch 2.13.0+rocm10.1.0（device-gfx1030）后设备识别正常。
- int8 扩散模型因 hipBLASLt 缺 gfx1030 kernel 不可用；bf16 模型可出图。
- bf16 文件：https://huggingface.co/Comfy-Org/MOSS-Image/blob/main/diffusion_models/moss_image_base_bf16.safetensors
- bf16 SHA256：`cacd158728a1fb9e57c408a922b54752ec71fceb566b3821269927964e62b41f`（已用 `Get-FileHash` 校验）。
