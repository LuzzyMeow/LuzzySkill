# 14 · gfx1030 稳定性：`hipErrorLaunchFailure` 与启动参数

> 针对 RX 6800 XT / gfx1030 在 ComfyUI 下“跑着跑着 GPU 崩掉”的问题。
> 结论：**既不能简单归因于“显存不足”，也不能把某个 Linux issue 直接当成 Windows 定论。**
> 先看日志类型，再决定是降负载还是改启动参数。

---

## 1. 两种完全不同的“炸”

| 类型 | 典型日志 | 能否被 Python 捕获 | 含义 |
|---|---|---|---|
| **OOM** | `torch.OutOfMemoryError` / `HIP out of memory` | 能 | 分配失败，任务可失败但进程还在 |
| **GPU fault** | `hipErrorLaunchFailure` / `Memory access fault by GPU node` / `Page not present` | 不能 | GPU 上下文损坏，后续所有 CUDA 调用都失败，必须重启进程 |

本机 2MP + 8 LoRA 崩溃的日志是第二种：

```text
torch.AcceleratorError: CUDA error: unspecified launch failure
hipErrorLaunchFailure
```

之后连 `/system_stats` 都 500，说明 GPU 上下文已经坏了——这不是普通 OOM。

**但“不是 OOM”不等于“和显存无关”**：显存压力、模型卸载/换入换出、LoRA patch、分辨率切换都可能触发驱动层 bug。更准确的说法是：

> 高负载/高换入换出是触发器，`hipErrorLaunchFailure` 是驱动层表现。降负载能降低触发概率，但不保证根治。

---

## 2. ComfyUI Issue #11781 的事实边界

Issue：`https://github.com/Comfy-Org/ComfyUI/issues/11781`

原文环境：

```text
OS: Arch Linux
GPU: AMD RX 6800 XT (gfx1030, 16GB)
ComfyUI: 0.8.2
PyTorch: 2.11.0.dev + ROCm 7.1
Model: sdxl_turbo_fp16
Resolutions: 512×512, 768×768, 1024×1024
```

原文现象：

```text
Memory access fault by GPU node-1 ...
ComfyUI runs fast, but reliably crashes the GPU with a memory access fault
after repeated generations, especially when switching resolutions.
After this, GPU execution is broken until ComfyUI is restarted.
```

后续关键信息：

- 有人在 Ubuntu 24.04 上复现不到，怀疑与 Arch 内核/VRAM 管理有关；
- 有人用 `--use-quad-cross-attention --disable-smart-memory --cache-none` 缓解；
- 有人用 `--gpu-only` 缓解；
- 多人反馈 `--disable-pinned-memory` 有效；
- **发帖人最后发现是 GPU 超频导致，关闭/降低超频后稳定**；
- 该 issue 是 Linux/Arch 环境，不是 Windows ROCm 10.1 的直接证据。

所以：

- 把它当成“A 卡驱动层已知问题”有一定道理；
- 但不能说“Windows 上一定是这个 issue”；
- 更不能说“换分辨率必崩，降分辨率没用”。

---

## 3. `--medvram` 是无效建议（0.44 与 0.46 都没有）

ComfyUI 0.44 的 `comfy/cli_args.py` 里**没有 `--medvram`**；0.46 的官方 Startup Flags 列表里也没有。加上会直接：

```text
error: unrecognized arguments: --medvram
```

0.44/0.46 相关参数：

| 参数 | 作用 | 是否建议 |
|---|---|---|
| `--reserve-vram <GB>` | 给系统/其他程序保留显存 | ✅ 建议 1.0–1.5 |
| `--vram-headroom <GB>` | 0.46 新增，目标空闲显存余量；具体语义以 `--help` 为准 | ✅ 可试 |
| `--disable-pinned-memory` | 关闭 pinned memory；Issue #11781 多人反馈有效 | ✅ 建议先加 |
| `--disable-smart-memory` | 更激进地把模型卸载到内存 | ⚠️ 更慢，卡死时再试 |
| `--cache-none` | 每次重跑节点，省 RAM/VRAM | ⚠️ 更慢，卡死时再试 |
| `--gpu-only` | 全部放 GPU | ❌ 16GB 跑 MOSS 不现实 |
| `--lowvram` | 文本编码器放 CPU；**dynamic VRAM 开启时无效** | ⚠️ 需先 `--disable-dynamic-vram`，一般不建议 |
| `--novram` | 几乎全放内存 | ❌ 极慢 |

> 0.46 起 ROCm 7.14+ 默认开启 dynamic VRAM，`--lowvram` 不再自动生效；`--medvram` 依旧不存在。升级后先跑 `python main.py --help` 对照本地参数，不要凭旧记忆加参数。

### 3.1 本机已采用的启动参数

```text
--windows-standalone-build
--use-pytorch-cross-attention
--preview-method auto
--reserve-vram 1.5
--disable-pinned-memory
```

`start_comfyui.bat` 已更新为这组参数。

---

## 4. 分辨率：用总像素 + 16 倍数，不要写死 512×512

`ResolutionSelector` 的 `megapixels` 是总像素，`aspect_ratio` 是比例，`multiple` 是最接近的倍数。

如果失败任务原本是：

```text
2.0MP / 9:16 / multiple=8
```

实际会算到约 `1088×1928`，其中 **1928 不是 16 的倍数**。MOSS 要求宽高为 16 的倍数，这会增加 VAE/MIOpen 的异常风险。

建议：

| 目标 | 参数 | 实际尺寸 |
|---|---|---|
| 0.8MP 竖图 | `0.8MP / 9:16 / multiple=16` | 约 `672×1200` |
| 1.0MP 方图 | `1.0MP / 1:1 / multiple=16` | `1024×1024` |
| 1.0MP 横图 | `1.0MP / 16:9 / multiple=16` | 约 `1360×768` |
| 快速测试 | 手动 `512×512` | 0.25MP，细节有限 |

不要为了“保比例”直接写 `512×512`；如果用户要 9:16，应该用 0.8MP 的竖图尺寸。

---

## 5. 换分辨率后的操作

如果确实遇到“切换分辨率后崩”：

1. 换尺寸前先清一次队列；
2. 调用 `/free` 卸载模型/释放显存：
   ```json
   {"unload_models": true, "free_memory": true}
   ```
3. 或者直接重启 ComfyUI 进程；
4. 不要在同一进程里连续从 512 切到 2MP、再切回 512；
5. 记录崩溃前的分辨率、LoRA 数量、步数，便于判断是负载还是驱动。

---

## 6. W4A8 不是“无脑更好”

`WaveCut/MOSS-Image-SFT-OrbitQuant-W4A8` 的模型卡写得很清楚：

- **Use Linux, Python 3.12 and an NVIDIA GPU with compute capability 8.0 or newer**；
- 测试卡是 RTX 5090；
- 需要 `ComfyUI-OrbitQuant` 节点，不是 ComfyUI 核心；
- `9.9 GiB` 是 **NVIDIA + model-offload** 的峰值，不是 gfx1030 的保证；
- 4-bit 权重 + 8-bit 激活仍需 int8 算子，gfx1030 的 int8 支持本来就不完整；
- 画质相对 BF16 有 LPIPS 0.19 左右差距，稀有文字更容易错。

所以：

- 它不是“比 GGUF 更稳、也不用实验节点”的方案；
- 在 RX 6800 XT 上属于**未验证**，不能替代已实测的 GGUF Q4；
- 如果以后要试，先确认 `ComfyUI-OrbitQuant` 是否支持 ROCm/gfx1030，再下载 8.8GB。

---

## 7. 目前最稳的实践顺序

1. 启动加 `--reserve-vram 1.5 --disable-pinned-memory`；
2. 分辨率用 0.8–1.0MP、宽高 16 倍数；
3. LoRA 控制在 1–2 个；
4. 不在同一进程里反复切分辨率；
5. 崩一次就重启进程，不要继续点；
6. 如果仍崩，再试 `--disable-smart-memory` / `--cache-none`；
7. 检查 GPU 是否有超频/降压（Issue #11781 的最终原因之一）；
8. 需要 LoRA 时用 bf16；不需要 LoRA 时 GGUF Q4 是当前已验证的省显存路线。
