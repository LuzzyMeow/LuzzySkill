# 01 · AMD 显卡部署 ComfyUI 知识库

> 适用设备：Ryzen 5 7500F / 32GB DDR5 / **RX 6800 XT 16GB（RDNA2, gfx1030）** / Windows 11 23H2。
> 结论先行：**能跑，优先走官方 ComfyUI Windows AMD ROCm 10 多架构包；不要用 DirectML，不建议 WSL2。**

## 1. 为什么 RX 6800 XT 能跑

网上常见“RX 6800 XT 不支持 ROCm”的说法，指的是 **AMD HIP SDK 7.2 的 Windows 支持表**：RX 6800 XT（gfx1030）在表里是 ❌。

但 ComfyUI 现在用的不是 HIP SDK，而是 **ROCm 10.x 多架构 PyTorch 包（TheRock 体系；官方页面写 10.0，当前兼容矩阵已到 10.2.0）**：

- ComfyUI 官方系统要求页明确写：**AMD GPU (Windows) — ROCm 10.0 via AMD multi-architecture PyTorch packages；支持 RDNA 2、RDNA 3、RDNA 3.5、RDNA 4；不需要单独安装 HIP SDK。** 当前 ROCm 兼容矩阵已更新到 10.2.0，见 `09`。
- ComfyUI 官方 README 的 AMD Windows 安装段也明确写：`torch[device-*]` 会自动装 GPU kernels 与匹配的 ROCm runtime，支持架构包含 RDNA 2。
- 对应到本机，正确目标是 **gfx1030**。

所以判断标准不是“HIP SDK 表里有没有 6800 XT”，而是“ROCm 10 多架构包是否包含 gfx1030”。答案是包含。

## 2. 路线对比（2026-11 现状）

| 路线 | 对 RX 6800 XT | 难度 | 性能 | 结论 |
|---|---|---|---|---|
| **官方 ComfyUI Windows + ROCm 10 多架构包** | 支持 RDNA2 | 中 | 好，接近原生 | **首选** |
| comfyui-rocm（patientx-cfz） | 明确支持 RDNA1–4，作者用 RX 6800 | 低-中 | 好，含 INT8/Sage 优化 | 备选，适合折腾 |
| ComfyUI-Zluda | RX 6800+ 可用 | 低-中 | 好，视模型 | 备选 |
| DirectML | 可用 | 低 | 差（约为 ROCm 一半或更低） | 不推荐 |
| WSL2 + ROCm | gfx1030 支持不稳定 | 高 | 中 | 不推荐 |
| 原生 Linux + ROCm | gfx1030 长期支持 | 高（双系统） | 最好 | 重度用户才考虑 |

## 3. 本机部署选择

采用 **官方 ComfyUI v0.44.0 Windows AMD 便携包**：

- 内置 Python 3.13 + ROCm 10 PyTorch，不需要系统 Python；
- 不需要单独装 HIP SDK；
- 与 MOSS-Image 的官方原生支持版本匹配（MOSS T2I 模板要求 ComfyUI ≥ 0.42.0，edit/control 要求 ≥ 0.43.0；0.44.0 全部满足）；
- 便携包路径可控，模型全部放 D 盘。

## 4. 系统与驱动注意

- **Windows 版本**：ROCm 10.x 兼容矩阵（当前 10.2.0）标注 Radeon 的验证系统是 **Windows 11 25H2**。本机是 23H2，通常能跑，但属于未验证配置；遇到 `hipError` / 设备识别问题时，先升级到 25H2。
- **显卡驱动**：当前驱动版本 `32.0.21045.16010`，建议升级到 AMD 官网最新 Adrenalin（以 ROCm 10.x 矩阵列出的版本或更新为准）。
- **虚拟内存**：16GB 显存 + 32GB 内存跑 5B int8 模型足够；若同时开浏览器/Unity，建议把页面文件设为系统管理，至少留 16GB。
- **路径**：ComfyUI 与模型路径不要有中文、空格；本机使用的路径是纯英文。
- **杀毒**：首次解压/启动可能扫描大量 DLL；把 `<PROJECT_ROOT>` 加入排除项可减少卡顿。

## 5. 首次启动与性能

- 首次启动会编译/缓存 kernel，明显慢；第二次开始正常。
- 推荐启动参数：`--use-pytorch-cross-attention`（官方 README 对 ROCm 的建议）。
- 可尝试环境变量 `PYTORCH_TUNABLEOP_ENABLED=1`：可能提速，但首次运行会非常慢（在调优）。
- 16GB 显存建议：MOSS-Image 用 **int8_convrot** 扩散模型 + **qwen3.5_9b_int8_convrot** 文本编码器；不要上 bf16 全家桶。
- 预期性能：RX 6800 XT 在 SDXL/Flux 类工作负载大致是 RTX 3060 Ti–3080 档；MOSS 5B int8 单张 1MP 出图预计几十秒到数分钟，具体取决于步数、分辨率和是否启用 LoRA。

## 6. 常见误区

1. **把 HIP SDK 表当成 ROCm 10 表**：两者不是一回事。
2. **装 DirectML 版 torch**：能跑但慢，且很多新模型算子不支持；本机不采用。
3. **在 WSL2 里硬跑 gfx1030**：社区已有失败案例，且本机虚拟化未开启。
4. **用 `--lowvram` 硬压 16GB 卡**：MOSS int8 显存够，`--lowvram` 反而拖慢；先默认，OOM 再降分辨率/加 `--reserve-vram`。
5. **把模型放 C 盘**：模型 16GB+，本机统一放 D 盘。

## 7. 参考

- ComfyUI 系统要求（AMD Windows：ROCm 10.x，RDNA 2–4）：https://docs.comfy.org/installation/system_requirements
- ComfyUI README（AMD Windows 安装命令与 device-* 说明）：https://github.com/comfyanonymous/ComfyUI
- AMD HIP SDK 7.2 Windows 支持表（RX 6800 XT 标为不支持，用于说明旧栈限制）：https://rocm.docs.amd.com/projects/install-on-windows/en/latest/reference/system-requirements.html
- ROCm 10.2 兼容矩阵（Windows 11 25H2）：https://rocm.docs.amd.com/en/latest/compatibility/compatibility-matrix.html
- comfyui-rocm（RDNA2 实测/优化参考）：https://github.com/patientx-cfz/comfyui-rocm
- ComfyUI-Zluda：https://github.com/patientx/ComfyUI-Zluda
- DirectML vs ROCm 性能测试（ROCm 约快 94–96%）：https://news.mydrivers.com/1/973/973880.htm

## 8. 本机实测修正（2026-11-04）

- 官方 AMD 便携包 v0.44.0 内置 **torch 2.9.1+rocm7.2.1**，在 gfx1030 上 `import torch` 直接 `0xC0000005` 崩溃，不能用它的 `python_embeded`。
- 本机最终用 **系统 Python 3.13 + venv + torch 2.13.0+rocm10.1.0（device-gfx1030）**，设备识别正常。
- int8 扩散模型在 KSampler 报 `HIPBLAS_STATUS_INVALID_VALUE ... hipblasLtMatmulAlgoGetHeuristic`；ROCm 10.0/10.1 的 Windows 包都缺 gfx1030 的 rocBLASLt int8 kernel。
- 实际使用 **bf16 扩散模型**；详见 [06-deployment-record.md](06-deployment-record.md)。
