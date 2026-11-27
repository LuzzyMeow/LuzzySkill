# 09 · AMD / ROCm / HIP 官方资料与 gfx1030 实测结论

> 整理日期：2026-11-04。来源：AMD ROCm 官方文档、AMD HIP SDK 系统要求、ComfyUI 官方系统要求/博客、AMD PyTorch（TheRock）、社区项目。
> 本文区分「官方支持矩阵」与「本机实测」；两者冲突时，以本机实测决定能不能跑，以官方矩阵决定是否被保证。

---

## 1. 先认识你的 GPU：RX 6800 XT

| 项目 | 值 |
|---|---|
| 架构 | RDNA 2 |
| LLVM target | `gfx1030` |
| 计算单元 | 72 CU |
| 流处理器 | 4608 |
| 显存 | 16GB GDDR6 |
| 显存带宽 | 512GB/s |
| FP32 | 约 20.7 TFLOPS |
| FP16 | 约 41.5 TFLOPS（理论） |
| 发布 | 2020-11 |

gfx1030 是 ROCm 的“老架构但仍有基础支持”的典型：

- 基础 HIP kernel 通常可用；
- 新特性（尤其是 **int8 hipBLASLt/rocBLASLt**、部分 Triton/Flash Attention kernel）经常缺；
- 官方“支持”不等于每个算子都有预编译 kernel。

### 1.1 gfx 型号速查

| GPU | gfx | 架构 |
|---|---|---|
| RX 7900 XTX / XT / GRE | gfx1100 | RDNA3 |
| RX 7800 XT / 7700 XT | gfx1101 | RDNA3 |
| RX 7600 | gfx1102 | RDNA3 |
| RX 9070 XT / 9070 | gfx1201 | RDNA4 |
| RX 9060 XT | gfx1200 | RDNA4 |
| RX 6950 XT / 6900 XT / 6800 XT / 6800 | gfx1030 | RDNA2 |
| RX 6750 XT / 6700 XT / 6700 | gfx1031 | RDNA2 |
| RX 6650 XT / 6600 XT / 6600 | gfx1032 | RDNA2 |
| RX 6500 XT / 6400 | gfx1034 | RDNA2 |

> `HSA_OVERRIDE_GFX_VERSION` 只能“骗”过架构检查，不能凭空生成缺失的 kernel。对 gfx1030 的 int8 问题无效。

---

## 2. AMD HIP SDK 7.2 Windows 支持表（官方）

AMD HIP SDK 的 Windows 系统要求页会列出“官方测试/支持”的 GPU。**HIP SDK 7.2 的 Windows 表主要覆盖 RDNA3/RDNA4 及部分专业卡；RX 6800 XT（gfx1030）不在该表中。**

这意味着：

- 用 HIP SDK 7.2 自己编译/运行 HIP 程序，gfx1030 不被官方保证；
- 但 ComfyUI 的 ROCm 10.x 多架构 PyTorch 是另一条路线，不走“安装 HIP SDK”的方式；
- 不要因为 HIP SDK 表里没有 gfx1030，就断定“A 卡不能跑 AI”——本机已经用 ROCm 10.1 跑通 bf16 MOSS。

官方页面：

- `https://rocm.docs.amd.com/projects/install-on-windows/en/latest/reference/system-requirements.html`

### 2.1 HIP SDK 与 ROCm 的关系

- **HIP**：AMD 的 GPU 编程接口（类似 CUDA）；
- **HIP SDK**：在 Windows 上开发/编译 HIP 程序的工具包；
- **ROCm**：完整的开源 GPU 计算平台（驱动、库、编译器、框架）；
- **PyTorch ROCm wheel**：已经编译好的 PyTorch，自带所需 ROCm 运行库，**普通用户不需要安装 HIP SDK**。

ComfyUI 官方明确：AMD Windows 使用 ROCm 10.x 多架构 PyTorch，**无需 HIP SDK**。本机也是 venv + wheel，没有装 HIP SDK。

---

## 3. ROCm 10.x Windows 兼容矩阵（官方）

AMD ROCm 兼容矩阵会列出：

- 支持的 OS 版本（Windows 10/11，具体 build）；
- 支持的 Radeon 显卡；
- 推荐/最低 Adrenalin 驱动；
- HIP SDK 版本；
- PyTorch/TensorFlow/JAX 支持状态。

截至 2026-11 的公开信息（页面日期 2026-08-26）：

| 项目 | 内容 |
|---|---|
| 最新稳定 ROCm | **10.2.0**（Windows/Linux） |
| Windows 验证版本 | Windows 11 25H2 |
| Radeon 支持 | RDNA2/3/3.5/4 多架构包；矩阵列 Radeon PRO W6800/V620（gfx1030），消费级 RX 6800 XT 未单列 |
| LLVM target | 列表含 `gfx1201/gfx1200/gfx1100/gfx1101/gfx1102/gfx1030` |
| 驱动 | 当前 AMD Adrenalin 26.x 或更新（不要用很旧的 OEM 驱动） |
| Python | 3.13 推荐 |
| PyTorch | 官方安装页提供 2.15.0/2.14.0/2.13.0/2.12.0 与 ROCm 10.2.0/10.1.0/10.0 的组合；本机是 2.13.0+rocm10.1.0 |
| HIP SDK | 可选；PyTorch wheel 不需要 |
| 核心组件 | HIP 7.17.0、hipBLASLt 1.5.0、rocBLAS 5.8.0、MIOpen 3.6.2、LLVM 24.0.0 |

官方页面：

- `https://rocm.docs.amd.com/en/latest/compatibility/compatibility-matrix.html`
- `https://rocm.docs.amd.com/projects/install-on-windows/en/latest/`
- `https://rocm.docs.amd.com/projects/ai-ecosystem/en/latest/frameworks/pytorch/install.html`

支持边界（容易误读）：

- Windows **HIP SDK 7.2** 系统要求页把 gfx1030 的桌面卡（RX 6950 XT / 6900 XT / 6800 XT / 6800）和 Radeon PRO W6800 / V620 的 Runtime、HIP SDK、Debugger 全标为 ❌。这是 **HIP SDK 7.2 旧表**，不等于 TheRock/ROCm 10.x 的 PyTorch wheel 不可用；本机正是 venv + `device-gfx1030` wheel，没装 HIP SDK。
- ROCm 10.x 矩阵是“官方验证过”的列表，不是“只能跑”的列表。gfx1030 未以 RX 6800 XT 名义单列，但 LLVM target 和 `device-gfx1030` 包存在；实际算子覆盖仍以本机测试为准（见 §8）。
- 不要把 legacy Radeon/Ryzen PyTorch 页（ROCm ≤7.2.1、Python 3.12、torch 2.9.1+rocm7.2.1）当作 gfx1030 的 10.x 方案；该页只适用于旧路线。

---

## 4. ComfyUI 官方 AMD Windows 说明

### 4.1 官方系统要求页的原文要点

- AMD GPU（Windows）使用 **ROCm 10.x 多架构 PyTorch**；
- 支持 **RDNA 2 / 3 / 3.5 / 4**；
- **不需要 HIP SDK**；
- 推荐 **Python 3.13**；
- 需要当前 AMD 驱动；
- 官方提供 AMD 专用便携包 `ComfyUI_windows_portable_amd.7z`。

### 4.2 官方 README 的 AMD 安装命令（形态）

```text
# 1) 创建/进入 Python 3.13 环境
python -m venv <PROJECT_ROOT>/venv
<PROJECT_ROOT>/venv/Scripts/python.exe -m pip install --upgrade pip

# 2) 安装 ROCm 版 PyTorch（wheel index 以官方安装页当前给出的为准）
<PROJECT_ROOT>/venv/Scripts/python.exe -m pip install torch torchvision torchaudio --index-url <ROCM_WINDOWS_WHEEL_INDEX>

# 3) 安装对应架构的 device 包（二选一）
#    多架构（体积大，兼容多张卡）
<PROJECT_ROOT>/venv/Scripts/python.exe -m pip install "torch[device-all]"
#    单架构（体积小，本机用这个）
<PROJECT_ROOT>/venv/Scripts/python.exe -m pip install "torch[device-gfx1030]"

# 4) 安装 ComfyUI 依赖
<PROJECT_ROOT>/venv/Scripts/python.exe -m pip install -r <COMFYUI_ROOT>/requirements.txt

# 5) 启动
<PROJECT_ROOT>/venv/Scripts/python.exe -s <COMFYUI_ROOT>/main.py --windows-standalone-build --use-pytorch-cross-attention
```

### 4.3 官方 README 的 AMD 注意事项

- `HSA_OVERRIDE_GFX_VERSION=10.3.0`：官方对 RX 6700/6600 等 gfx1031/1032 的建议；RX 6800/6900（gfx1030）通常不需要。
- `PYTORCH_TUNABLEOP_ENABLED=1`：启用 TunableOp，首次运行会 autotune，可能更慢，之后可能更快；不是必需。
- `--use-pytorch-cross-attention`：AMD 上通常比默认 attention 稳。
- 如果遇到 `hipErrorNoBinaryForGpu`，先确认装的是包含 gfx1030 的 wheel，而不是只装 `device-all` 之外的单架构包。
- 官方不做 Windows 上的 int8 加速承诺；量化支持取决于 ROCm 库。

---

## 5. AMD PyTorch（TheRock）与 device 包

AMD 现在的 Windows PyTorch 走 **TheRock** 构建体系：

- 提供多架构 wheel；
- 通过 extras 选择目标架构：
  - `torch[device-gfx1030]`
  - `torch[device-gfx1100]`
  - `torch[device-gfx1101]`
  - `torch[device-gfx1200]`
  - `torch[device-all]`
- `device-all` 包含所有架构的 kernel，体积巨大；
- 单架构包只带目标 GPU 的 kernel，体积小、加载快；
- 版本号形如 `2.13.0+rocm10.1.0`。

### 5.1 本机安装结果

```text
torch 2.13.0+rocm10.1.0
torch.version.hip = 7.16.26385   # HIP runtime 版本号；构建仍是 ROCm 10.1
torch.cuda.is_available() = True
device = AMD Radeon RX 6800 XT : native
```

### 5.2 为什么不用官方 AMD 便携包自带的 torch

官方 `ComfyUI_windows_portable_amd.7z` v0.44.0 内置：

```text
torch 2.9.1+rocm7.2.1
```

在 gfx1030 上 `import torch` 直接 `0xC0000005`（访问冲突）。这不是 ComfyUI 的问题，是 ROCm 7.2.1 的 gfx1030 支持问题。

解决：

- 保留便携包的 ComfyUI 本体和 `python_embeded`（仅作为启动器/备用）；
- 另建 `<PROJECT_ROOT>/venv`，装 ROCm 10.1 + `device-gfx1030`；
- 用 venv 的 Python 启动 `ComfyUI/main.py`；
- 启动脚本固定用 venv Python。

---

## 6. ComfyUI 官方博客：AMD ROCm on Windows

ComfyUI 官方博客曾宣布 Windows 原生 AMD ROCm 支持：

- 起始版本：ComfyUI v0.7.0 左右；
- 初始 ROCm：7.1.1；
- 支持 RDNA3/RDNA4（后续扩展到 RDNA2）；
- 性能接近 Linux ROCm，明显优于 DirectML；
- 安装方式：AMD 专用便携包，或手动装 ROCm 版 PyTorch；
- 不需要 HIP SDK，不需要 WSL。

后续版本（0.44.0）把 ROCm 升到 7.2.1，但 gfx1030 反而出现兼容问题——说明“版本越新”不等于“老卡越稳”。本机因此回退到 ROCm 10.1（新主版本，多架构 kernel 更完整）。

官方博客：

- `https://blog.comfy.org/p/comfyui-now-supports-amd-radeon-gpus-on-windows-native`

---

## 7. 社区路线对比

| 路线 | 原理 | 优点 | 缺点 | 是否推荐 |
|---|---|---|---|---|
| **ROCm 10.x + venv** | 原生 HIP | 性能最好、生态正统 | 版本/架构匹配麻烦 | ✅ 本机采用 |
| 官方 AMD 便携包 | 内置 ROCm 7.2.1 | 解压即用 | gfx1030 崩溃 | ❌ 本机不可用 |
| **comfyui-rocm**（patientx-cfz） | 自动装 ROCm/PyTorch，含 Triton/Sage/Flash/INT8 | 对 RDNA1–4 友好，脚本省事 | 第三方脚本，需审阅 | ✅ 备选 |
| **ComfyUI-Zluda**（patientx） | ZLUDA 把 CUDA 调用翻译到 HIP | 兼容 CUDA 生态 | 杀软误报、性能/稳定性看版本 | ⚠️ 备选 |
| **DirectML** | Windows DirectX 12 后端 | 安装简单、兼容广 | 比 ROCm 慢很多（测试约慢一倍） | ❌ 不推荐 |
| **WSL2 + ROCm** | Linux ROCm 跑在 WSL | 可用 Linux 生态 | gfx1030 透传不稳定、显存/驱动问题 | ⚠️ 不推荐 |
| CPU | 纯 CPU | 一定能跑 | 极慢 | 仅调试 |

### 7.1 comfyui-rocm 的关键点

- 作者用 RX 6800 实测；
- 支持 RDNA1–4；
- 自动安装 AMD ROCm/PyTorch；
- 附带 Triton、Sage Attention、Flash Attention、INT8 Fast ROCm；
- 提供 `install.ps1` / 启动脚本；
- 适合不想手动配 ROCm 的用户；
- 但第三方脚本会改环境，先看脚本内容，别直接管理员运行。

仓库：`https://github.com/patientx-cfz/comfyui-rocm`

### 7.2 ComfyUI-Zluda 的关键点

- 通过 ZLUDA 在 AMD 上跑 CUDA 二进制；
- 支持 RX 6800+；
- 安装脚本会下载 ZLUDA、替换 torch 的 CUDA 库；
- 杀毒软件常报误报（因为替换 DLL）；
- 性能和兼容性随 ZLUDA 版本波动；
- 只作为 ROCm 实在跑不通时的备选。

仓库：`https://github.com/patientx/ComfyUI-Zluda`

### 7.3 DirectML 的性能结论

公开测试（RX 7900 XT/XTX）显示：

- Linux ROCm 比 Windows DirectML 快约 **94–96%**；
- 也就是 DirectML 大约只有 ROCm 的一半性能；
- DirectML 对 int8/attention 优化更少；
- 所以 Windows 上优先 ROCm，不要因为“DirectML 安装简单”而选它。

### 7.4 WSL2 的问题

- WSL2 的 GPU 透传依赖 Windows 驱动 + `/dev/dxg`；
- gfx1030 在 WSL2 下报告的支持不稳定；
- 显存管理/休眠恢复容易出问题；
- ComfyUI 官方推荐原生 Windows，不推荐 WSL2。

参考讨论：`https://github.com/ROCm/TheRock/discussions/8046`

---

## 8. 本机实测：gfx1030 的 int8 死路

### 8.1 现象

使用 `moss_image_base_int8_convrot.safetensors` 跑 KSampler：

```text
HIPBLAS_STATUS_INVALID_VALUE
hipblasLtMatmulAlgoGetHeuristic failed
TensileLibrary_lazy_gfx1030.dat: No such file or directory
Kernels.so-000-gfx1030.hsaco: No such file or directory
```

### 8.2 原因

- int8 矩阵乘走 hipBLASLt/rocBLASLt；
- ROCm 10.0/10.1 的预编译包没有 gfx1030 的 int8 Tensile kernel；
- 运行时找不到 `TensileLibrary_lazy_gfx1030.dat` 和对应 `.hsaco`；
- 这不是“设置不对”，是**库文件根本没提供**。

### 8.3 已尝试且无效的方案

| 尝试 | 结果 |
|---|---|
| `TORCH_BLAS_PREFER_HIPBLASLT=0` | 仍然走 rocBLASLt，报错 |
| `torch.backends.cuda.preferred_blas_library("rocblas")` | Windows 上不支持/无效 |
| `torch.mm` int8 | 未实现 |
| `HSA_OVERRIDE_GFX_VERSION=10.3.0` | 不生成缺失的 int8 kernel |
| 换 ROCm 10.0 | 同样缺 gfx1030 int8 kernel |
| 换 ROCm 10.1 | 同样缺 |

### 8.4 有效方案

**改用 bf16 扩散模型**：

```text
moss_image_base_bf16.safetensors (9.47GB)
```

- 文本编码器可以继续用 int8（它走的是不同的量化路径，本机可加载）；
- bf16 扩散模型在 gfx1030 上正常出图；
- 代价是显存占用高，需要 ComfyUI 卸载/分时加载；
- 冒烟测试：512×512、12 步、Euler/simple，成功。

### 8.5 结论

- gfx1030 可以跑 MOSS-Image，但**必须用 bf16 扩散模型**；
- 不要买/下载 int8_convrot 扩散模型指望在 6800 XT 上加速；
- 如果以后 ROCm 补了 gfx1030 int8 kernel，再重新评估；
- 文本编码器 int8 可用，不代表扩散模型 int8 可用——两者走的库/算子不同。

---

## 9. 驱动与系统建议

1. **升级 Adrenalin 到当前版本**：老 OEM 驱动可能缺 ROCm 需要的组件。
2. **不要装 HIP SDK**：PyTorch wheel 自带运行库；装 HIP SDK 反而可能污染 PATH。
3. **Windows 11 23H2 可用**：官方矩阵可能写 25H2，但 23H2 实测可用；升级前先备份。
4. **关闭 Windows 快速启动**：避免驱动状态异常（可选）。
5. **电源计划**：高性能/平衡均可；不要用节能限制 GPU。
6. **显存**：16GB 是硬上限；关闭浏览器硬件加速、Unity、录屏。
7. **杀毒软件**：把 `<PROJECT_ROOT>` 加入排除项，避免扫描大模型和 DLL 导致卡顿/误报。
8. **页面文件**：32GB 内存 + 大模型加载，建议保留系统管理的页面文件，不要完全关闭。

---

## 10. 官方来源

1. AMD ROCm 兼容矩阵：`https://rocm.docs.amd.com/en/latest/compatibility/compatibility-matrix.html`
2. AMD HIP SDK Windows 系统要求：`https://rocm.docs.amd.com/projects/install-on-windows/en/latest/reference/system-requirements.html`
3. AMD ROCm Windows 安装：`https://rocm.docs.amd.com/projects/install-on-windows/en/latest/`
4. ComfyUI 系统要求：`https://docs.comfy.org/installation/system_requirements`
5. ComfyUI README（AMD 安装）：`https://github.com/comfyanonymous/ComfyUI`
6. ComfyUI 博客 · AMD ROCm Windows：`https://blog.comfy.org/p/comfyui-now-supports-amd-radeon-gpus-on-windows-native`
7. AMD PyTorch / TheRock：`https://github.com/ROCm/TheRock`
8. comfyui-rocm：`https://github.com/patientx-cfz/comfyui-rocm`
9. ComfyUI-Zluda：`https://github.com/patientx/ComfyUI-Zluda`
10. WSL2 gfx1030 讨论：`https://github.com/ROCm/TheRock/discussions/8046`
