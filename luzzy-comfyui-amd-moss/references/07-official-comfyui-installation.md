# 07 · ComfyUI 官方安装 / 更新 / 桌面版 / 排错（全文整理）

> 整理日期：2026-11-04；官方版本复核 2026-11-25。来源：ComfyUI 官方文档与官方仓库（链接见文末）。
> 本文只描述官方通用流程；本机 gfx1030 的特殊结论见 `01`、`06`、`09`。
> 所有路径均为占位符或相对路径，迁移时不需要改本文。

---

## 1. 官方系统要求

### 1.1 操作系统

| 系统 | 支持情况 |
|---|---|
| Windows 10 / 11（64 位） | 支持 |
| Ubuntu 22.04 / 24.04 | 支持 |
| macOS 13.5+（Apple Silicon） | 支持 |
| 其他 Linux 发行版 | 可运行，但官方只保证 Ubuntu 测试环境 |

### 1.2 Python

- 官方推荐 **Python 3.13**；3.12 作为 fallback 可用。
- 3.14 目前部分自定义节点尚未跟进，默认不要选。
- 便携包自带 Python，不需要系统安装 Python。
- 手动安装建议 3.12/3.13；3.13 的 wheel 覆盖已经完整。
- 不要用 Microsoft Store 的 Python 别名；路径和权限容易出问题。
- 浏览器：官方要求 Chrome 143+（或同代 Chromium 内核）；旧浏览器可能导致前端页面/模板库异常。

### 1.3 硬件

| 项目 | 最低 | 建议 |
|---|---|---|
| 内存 | 8GB | 16GB+（MOSS 建议 32GB） |
| 显存 | 4GB（小模型） | 8GB+；MOSS bf16 建议 16GB |
| 磁盘 | 20GB 可用 | 100GB+（模型动辄几十 GB） |
| GPU | NVIDIA Pascal+ / AMD RDNA2+ / Apple Silicon | 见下方后端表 |

### 1.4 后端支持

| GPU | Windows | Linux |
|---|---|---|
| NVIDIA | CUDA 12.x（官方便携包） | CUDA 12.x |
| AMD Radeon | **ROCm 10.x 多架构 PyTorch**（RDNA2/3/3.5/4） | ROCm 6.x/7.x |
| AMD + DirectML | 可用但慢，不作为首选 | — |
| Apple Silicon | — | MPS |
| CPU | 可运行，极慢 | 可运行，极慢 |

> 官方明确：AMD Windows 现在使用 **ROCm 10.x 多架构 PyTorch**（当前兼容矩阵为 ROCm 10.2.0），不需要安装 HIP SDK，也不需要 WSL。RDNA2（gfx1030）属于支持范围，但不同 ROCm 小版本的实际 kernel 覆盖仍有差异——本机实测见 `09`。

---

## 2. 选择安装方式

| 方式 | 适合谁 | 优点 | 缺点 |
|---|---|---|---|
| **Windows 便携包** | 大多数 Windows 用户 | 解压即用、自带 Python、可整包迁移 | 包大；内置 torch 版本固定 |
| **手动安装（git + venv）** | 需要换 torch/ROCm 版本、装自定义节点 | 完全可控 | 步骤多，依赖冲突要自己处理 |
| **ComfyUI Desktop** | 想要桌面应用、自动更新 | 安装器、模型路径可视化 | 后端版本受桌面版限制；高级自定义不如手动 |
| **ComfyUI Manager** | 已有一个能启动的 ComfyUI | 图形化装节点/模型 | 不能修复底层 torch |

本机（RX 6800 XT）最终采用：**官方 AMD 便携包提供 ComfyUI 本体 + 独立 venv 提供 ROCm 10.1 torch**。这是“便携包 + 手动后端”的混合方案，原因见 `06`。

---

## 3. Windows 便携包（官方 Portable）

### 3.1 下载

官方发布页：

- GitHub Releases：`https://github.com/comfyanonymous/ComfyUI/releases`
- 官方下载页：`https://www.comfy.org/download`

文件名通常为：

- `ComfyUI_windows_portable_nvidia.7z`（NVIDIA）
- `ComfyUI_windows_portable_amd.7z`（AMD）

下载后务必核对 Release 说明里的版本号；不要用来路不明的“整合包”。

### 3.2 解压

- 用 **7-Zip** 解压（Windows 自带解压对 7z/大文件不稳定）。
- 解压到一个**短、纯英文、无空格**的目录，例如 `<PROJECT_ROOT>/app`。
- 不要解压到 `Program Files`、`Desktop` 同步目录、OneDrive 目录；权限和路径长度会出问题。
- 解压后确认存在：
  ```text
  <PORTABLE_ROOT>/
  ├─ ComfyUI/
  │  ├─ main.py
  │  ├─ models/
  │  ├─ custom_nodes/
  │  └─ user/
  ├─ python_embeded/
  │  └─ python.exe
  ├─ run_nvidia_gpu.bat   （NVIDIA 包）
  ├─ run_amd_gpu.bat      （AMD 包）
  └─ update/
     └─ update_comfyui.bat
  ```

### 3.3 首次启动

- NVIDIA：双击 `run_nvidia_gpu.bat`。
- AMD：双击 `run_amd_gpu.bat`。
- 或命令行：
  ```text
  cd <PORTABLE_ROOT>
  python_embeded\python.exe -s ComfyUI\main.py --windows-standalone-build
  ```
- 浏览器打开 `http://127.0.0.1:8188`。
- 首次启动会扫描模型、加载自定义节点，可能较慢；看到 `To see the GUI go to:` 才算启动完成。

### 3.4 目录说明

| 目录 | 用途 |
|---|---|
| `ComfyUI/models/checkpoints` | 完整 checkpoint（UNet+CLIP+VAE） |
| `ComfyUI/models/diffusion_models` | 只含 UNet/DiT 的扩散模型（MOSS 放这里） |
| `ComfyUI/models/text_encoders` | CLIP/T5/Qwen 文本编码器 |
| `ComfyUI/models/vae` | VAE |
| `ComfyUI/models/loras` | LoRA/LoKr |
| `ComfyUI/models/controlnet` | ControlNet |
| `ComfyUI/models/upscale_models` | 放大模型 |
| `ComfyUI/custom_nodes` | 自定义节点 |
| `ComfyUI/user/default/workflows` | 前端工作流 |
| `ComfyUI/input` | 输入图片 |
| `ComfyUI/output` | 生成结果 |
| `ComfyUI/temp` | 临时文件 |

### 3.5 更新便携包

官方提供两种方式：

1. **脚本更新**：运行 `<PORTABLE_ROOT>/update/update_comfyui.bat`。
   - 会 `git pull` ComfyUI 本体并更新 Python 依赖。
   - 模型、工作流、自定义节点不会被删除。
2. **手动更新**：
   ```text
   cd <COMFYUI_ROOT>
   git pull
   <PORTABLE_ROOT>\python_embeded\python.exe -m pip install -r requirements.txt
   ```

更新后必须：

- 重启 ComfyUI；
- 运行一次工作流，确认自定义节点没有因 API 变化失效；
- 如果更新了 torch，重新验证 `torch.cuda.is_available()` 与设备名。

### 3.6 使用外部模型目录

便携包默认把模型放在 `ComfyUI/models`。如果模型在别的盘/目录，用 `extra_model_paths.yaml`：

1. 复制 `ComfyUI/extra_model_paths.yaml.example` 为 `ComfyUI/extra_model_paths.yaml`；
2. 取消注释并改成自己的路径，例如：
   ```yaml
   comfyui:
       base_path: <MODEL_LIBRARY>
       checkpoints: checkpoints
       diffusion_models: diffusion_models
       text_encoders: text_encoders
       vae: vae
       loras: loras
   ```
3. 重启 ComfyUI。

注意：`base_path` 可以用绝对路径，但**本技能文档不记录具体盘符**；迁移时只改这个 yaml。

### 3.7 局域网访问

默认只监听 `127.0.0.1`。需要局域网访问时：

```text
python_embeded\python.exe -s ComfyUI\main.py --listen 0.0.0.0 --port 8188
```

- 放行 Windows 防火墙的 8188 端口；
- 只在新信任的网络使用；ComfyUI 没有内置鉴权，暴露公网等于把 GPU 和文件系统交出去；
- 需要远程时优先用 VPN / SSH 隧道，不要直接端口映射到公网。

### 3.8 给便携包 Python 装包

```text
<PORTABLE_ROOT>\python_embeded\python.exe -m pip install <package>
```

自定义节点的 `requirements.txt`：

```text
<PORTABLE_ROOT>\python_embeded\python.exe -m pip install -r <COMFYUI_ROOT>\custom_nodes\<node_dir>\requirements.txt
```

如果装的是 torch 相关包，注意不要让它把便携包自带的 torch 降级/替换成 CPU 版。

---

## 4. 手动安装（Git + venv）

### 4.1 克隆

```text
git clone https://github.com/comfyanonymous/ComfyUI.git <COMFYUI_ROOT>
cd <COMFYUI_ROOT>
```

### 4.2 创建虚拟环境

```text
python -m venv <PROJECT_ROOT>/venv
<PROJECT_ROOT>/venv/Scripts/python.exe -m pip install --upgrade pip
```

### 4.3 安装 PyTorch

按 GPU 选择官方 wheel index（具体 URL 以 PyTorch/AMD 官方安装页当前给出的为准）：

| 后端 | 命令形态 |
|---|---|
| NVIDIA CUDA | `pip install torch torchvision torchaudio --index-url <CUDA_WHEEL_INDEX>` |
| AMD ROCm（Linux） | `pip install torch torchvision torchaudio --index-url <ROCM_WHEEL_INDEX>` |
| AMD ROCm（Windows） | `pip install torch torchvision torchaudio --index-url <ROCM_WINDOWS_WHEEL_INDEX>`，再安装对应 `torch[device-gfxXXXX]` 多架构包 |
| CPU | `pip install torch torchvision torchaudio --index-url <CPU_WHEEL_INDEX>` |

验证：

```text
<PYTHON_EXE> -c "import torch; print(torch.__version__); print(torch.version.hip); print(torch.cuda.is_available()); print(torch.cuda.get_device_name(0))"
```

- NVIDIA：`torch.version.cuda` 非空，设备名是 NVIDIA GPU；
- AMD：`torch.version.hip` 非空，设备名是 AMD GPU；
- 如果 `torch.cuda.is_available()` 为 `False`，不要继续装 requirements，先解决 torch。

### 4.4 安装 ComfyUI 依赖

```text
<PYTHON_EXE> -m pip install -r <COMFYUI_ROOT>/requirements.txt
```

### 4.5 启动

```text
<PYTHON_EXE> -s <COMFYUI_ROOT>/main.py --windows-standalone-build
```

AMD 常用附加参数：

```text
--use-pytorch-cross-attention
--preview-method auto
--disable-smart-memory
```

### 4.6 手动安装的更新

```text
cd <COMFYUI_ROOT>
git pull
<PYTHON_EXE> -m pip install -r requirements.txt
```

不要直接覆盖 `models/`、`custom_nodes/`、`user/`；这些是用户数据。

---

## 5. ComfyUI Desktop（Windows）

### 5.1 安装

- 官方下载页：`https://www.comfy.org/download`
- 运行安装器，选择安装位置与**模型/工作流的数据目录**。
- 首次启动会引导选择 GPU 后端、安装 Python 环境。
- Desktop 适合不想碰命令行的人；它仍然是 ComfyUI 后端，只是加了 Electron 外壳。

### 5.2 Desktop 的目录

官方安装器会在以下位置写数据（用占位符表示，实际以安装时选择为准）：

| 内容 | 位置 |
|---|---|
| 程序本体 | `<LOCAL_APP_DATA>/Programs/<ComfyUI Desktop 安装目录>` |
| 配置/日志 | `<APP_DATA>/ComfyUI` |
| 模型/工作流/输出 | 安装时选择的 `<COMFYUI_DATA_DIR>` |
| Python 环境 | `<COMFYUI_DATA_DIR>/.venv` 或安装器管理的目录 |

> 具体文件夹名随 Desktop 版本变化；以安装器显示为准。迁移时优先迁移 `<COMFYUI_DATA_DIR>`，程序本体重装即可。

### 5.3 Desktop 更新与卸载

- 更新：应用内检查更新，或重新运行新版安装器。
- 卸载：Windows“设置 → 应用”卸载；卸载器通常会询问是否保留模型/工作流。
- **卸载前先备份** `<COMFYUI_DATA_DIR>/models`、`user/default/workflows`、`output`。
- 卸载后残留的配置目录可以手动删除，但不要误删模型目录。

### 5.4 Desktop 与自定义节点

- Desktop 支持 `custom_nodes`，但部分需要编译的节点（Triton、Flash Attention）在 Desktop 的固定 Python 环境里可能装不上。
- 装节点前先看该节点的 README 是否支持 Desktop；不支持就用便携包/手动安装。
- 本技能的 MOSS 工作流不依赖需要编译的节点，Desktop 理论上可跑；但 gfx1030 的 torch 版本仍需验证。

---

## 6. 命令行参数（官方常用）

| 参数 | 作用 |
|---|---|
| `--listen [IP]` | 监听地址，`0.0.0.0` 允许局域网 |
| `--port <N>` | 端口，默认 8188 |
| `--use-pytorch-cross-attention` | 使用 PyTorch 自带 cross attention（AMD 推荐） |
| `--preview-method auto` | 采样预览 |
| `--lowvram` | 低显存模式，更激进地卸载 |
| `--novram` | 几乎全部放内存，极慢 |
| `--reserve-vram <GB>` | 给系统保留显存 |
| `--vram-headroom <GB>` | 目标空闲显存余量（0.46 新增；与 `--reserve-vram` 都以 `--help` 为准） |
| `--disable-smart-memory` | 关闭智能显存管理，减少碎片 |
| `--disable-pinned-memory` | 关闭 pinned memory（某些驱动/版本更稳） |
| `--cache-ram [GB] [GB]` | RAM 缓存上下限（0.46） |
| `--cache-classic` / `--high-ram` / `--cache-lru N` / `--cache-none` | 缓存策略，彼此互斥 |
| `--enable-dynamic-vram` / `--disable-dynamic-vram` | 动态 VRAM 开关；ROCm 7.14+ 默认开启 |
| `--async-offload [N]` / `--disable-async-offload` | 异步卸载及流数；AMD/NVIDIA 默认开启 |
| `--fast-disk` / `--disable-fast-disk` | 磁盘 mmap 缓存开关 |
| `--mmap-torch-files` / `--disable-mmap` | 模型文件 mmap 开关 |
| `--disable-cuda-graphs` / `--disable-comfy-compiler` | 关闭 CUDA graph / ComfyUI compiler |
| `--enable-triton-backend` / `--disable-triton-backend` | Triton 后端开关 |
| `--fp16-unet` / `--bf16-unet` | 强制 UNet 精度 |
| `--cpu` | 纯 CPU（仅调试） |
| `--verbose` | 详细日志 |
| `--log-stdout` | 日志输出到 stdout |
| `--windows-standalone-build` | 便携包模式（路径/依赖处理） |

### 6.1 0.46 的显存/缓存语义（升级前必看）

- **`--medvram` 在 0.44 和 0.46 都不存在**，加上会 `error: unrecognized arguments: --medvram`；不要照抄旧教程。
- `--lowvram` 在 dynamic VRAM 开启时不起作用；ROCm 7.14+ 默认开启 dynamic VRAM。要它生效，先 `--disable-dynamic-vram`，但通常不建议在 16GB MOSS 场景关闭。
- VRAM 模式 `--gpu-only / --highvram / --lowvram / --novram / --cpu` 互斥，只能选一个。
- 缓存参数 `--cache-ram / --cache-classic / --high-ram / --cache-lru / --cache-none` 互斥；不要同时传。
- 升级 ComfyUI 后先运行 `<PYTHON_EXE> main.py --help`，以本地 `comfy/cli_args.py` 为准核对参数名与默认值。

---

## 7. 官方故障排查（Troubleshooting）全文要点

### 7.1 启动失败 / 闪退

按顺序检查：

1. **看日志**：命令行窗口的最后 50 行；Desktop 看应用内日志/日志文件。
2. **确认 Python 版本**：3.12/3.13；不要用 3.9 以下。
3. **确认 torch 能导入**：
   ```text
   <PYTHON_EXE> -c "import torch; print(torch.__version__)"
   ```
   导入即崩溃，通常是 GPU 后端与架构不匹配（本机 ROCm 7.2.1 + gfx1030 就是这种情况）。
4. **确认依赖完整**：`pip install -r requirements.txt`，看是否有编译失败。
5. **确认路径**：不要有中文、空格、超长路径；Windows 路径长度限制会截断模型文件名。
6. **确认权限**：不要装在 `Program Files`；杀毒软件可能拦截 `custom_nodes` 的 DLL。
7. **确认端口**：8188 被占用时换 `--port 8189`。
8. **确认显卡驱动**：AMD 用当前 Adrenalin；NVIDIA 用 Studio/Game Ready 当前版。

### 7.2 `torch.cuda.is_available()` 为 False

- 装成了 CPU 版 torch：`pip uninstall torch torchvision torchaudio`，再按后端重装。
- AMD 装成了 NVIDIA wheel：`torch.version.hip` 会是 `None`。
- 驱动/ROCm 不匹配：换官方推荐的 ROCm 版本。
- WSL2：需要把 GPU 透传给 WSL，且 gfx1030 支持不稳定；优先原生 Windows。
- 远程桌面/虚拟机：GPU 可能不可见；在物理机或 GPU 直通的虚拟机里跑。

### 7.3 `hipErrorNoBinaryForGpu` / `gfxXXXX not supported`

- 当前 torch 的 device 列表不包含你的 GPU 架构。
- 解决：安装包含该 `gfxXXXX` 的多架构 wheel，或设置 `HSA_OVERRIDE_GFX_VERSION`（仅作兼容尝试）。
- 官方 README 对 RX 6700/6600 的建议是 `HSA_OVERRIDE_GFX_VERSION=10.3.0`；RX 6800/6900 是 gfx1030，理论上不需要 override。
- override 不是万能：int8 kernel 缺失这类问题，override 也解决不了。

### 7.4 显存不足（OOM）

- 降低分辨率/批量/步数；
- 关闭其他 GPU 程序（浏览器硬件加速、游戏、Unity、录屏）；
- 加 `--reserve-vram 1`；`--lowvram` 在 dynamic VRAM 开启时通常无效，不要作为唯一手段；
- 使用更小/更低位宽的模型；
- 不要同时加载多个大模型；ComfyUI 会尽量卸载，但峰值仍可能超。

### 7.5 自定义节点导入失败

- 看日志 `Cannot import <node> ...` 的完整 traceback；
- 缺 Python 包：用**同一个** Python 环境装该节点的 `requirements.txt`；
- 节点与 ComfyUI 版本不兼容：更新节点或回退 ComfyUI；
- 需要编译的节点（Triton/Flash Attention）在 Windows 上经常装不上，可禁用该节点目录（改名为 `.disabled`），不影响其他工作流。

### 7.6 模型不显示 / 加载失败

- 文件必须在正确的 `models/<type>` 子目录；
- 文件名要与节点里保存的完全一致（大小写、空格、子目录）；
- 检查文件大小是否与下载页一致；不完整的 `.safetensors` 会加载失败；
- 刷新页面或重启 ComfyUI；
- 子目录是支持的：`models/text_encoders/moss/xxx.safetensors` 在节点里显示为 `moss/xxx.safetensors`。

### 7.7 工作流打不开 / 节点全红

- 工作流是较新版本导出的，ComfyUI 太旧：升级；
- 缺自定义节点：按 `10` 安装；
- 工作流里含前端虚拟节点（如 `Fast Groups Bypasser`）：只要 rgthree 前端 JS 加载，节点可以正常显示，不一定出现在 `/object_info`；
- 工作流含私有节点：向作者要节点包，或用核心节点替代。

### 7.8 生成结果全黑/全白/噪点

- VAE 不匹配：确认用的是模型要求的 VAE；
- 精度问题：bf16 模型不要强制 fp16；
- CFG 太低/太高、步数太少；
- LoRA 与底模不匹配；
- 采样器/调度器不兼容：先用官方模板的默认值。

### 7.9 更新后坏了

- 回退 ComfyUI：`git log` 找上一个提交，`git checkout <commit>`；
- 回退节点：删除/重命名节点目录，重新装旧版本；
- 回退 torch：重装之前的 wheel；
- 更新前备份 `custom_nodes` 和 `user/default/workflows` 是成本最低的保险。

### 7.10 性能慢

- 确认用的是 GPU 而不是 CPU（日志 `Device: cuda:0 ...`）；
- AMD 用 `--use-pytorch-cross-attention`；
- 首次运行有 kernel 编译/缓存，第二次会快；
- 减少步数、分辨率、批量；
- 不要开 `--novram`；
- 关掉采样预览（`--preview-method none`）可省一点开销。

---

## 8. 官方来源

1. ComfyUI 官方文档 · 系统要求：`https://docs.comfy.org/installation/system_requirements`
2. ComfyUI 官方文档 · Windows 便携版：`https://docs.comfy.org/installation/comfyui_portable_windows`
3. ComfyUI 官方文档 · 手动安装：`https://docs.comfy.org/installation/manual_install`
4. ComfyUI 官方文档 · 更新：`https://docs.comfy.org/installation/update_comfyui`
5. ComfyUI 官方文档 · Windows 桌面版：`https://docs.comfy.org/installation/desktop/windows`
6. ComfyUI 官方文档 · 故障排查：`https://docs.comfy.org/troubleshooting/overview`
7. ComfyUI 官方仓库 README：`https://github.com/comfyanonymous/ComfyUI`
8. ComfyUI Releases：`https://github.com/comfyanonymous/ComfyUI/releases`
