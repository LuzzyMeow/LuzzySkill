# 13 · MOSS-Image GGUF Q4 在 gfx1030 上的实测

> 实测日期：2026-11-04。环境：ComfyUI 0.44.0、torch 2.13.0+rocm10.1.0、RX 6800 XT 16GB、gfx1030。
> 结论：**Q4_K_S GGUF 能跑，512×512 可出正常图；但 LoRA 节点在当前版本有 QKV 形状不兼容问题。**

---

## 1. 为什么换 GGUF

bf16 全套：

```text
moss_image_base_bf16.safetensors        9.47GB
qwen3.5_9b_int8_convrot.safetensors     9.08GB
flux2-vae.safetensors                   0.32GB
```

16GB 显存下需要大量卸载，2MP + 多 LoRA 容易触发 `hipErrorLaunchFailure`。

GGUF Q4_K_S：

```text
MOSS-Image-Base-Q4_K_S.gguf             3.46GB
qwen3.5_9b_int8_convrot.safetensors     9.08GB（可放 CPU）
flux2-vae.safetensors                   0.32GB
```

DiT 从 9.47GB 降到 3.46GB，显存压力明显下降。

---

## 2. 文件与校验

| 项目 | 值 |
|---|---|
| 仓库 | `https://huggingface.co/realrebelai/MOSS-Image_GGUFs` |
| 本机文件 | `models/diffusion_models/MOSS-Image-Base-Q4_K_S.gguf` |
| 大小 | `3,464,245,568` bytes（3.23GiB / 3.46GB） |
| SHA256 | `66fc822db2b58be765e69fed1c641ae294eb1b89ab6c0156e2ddfa97838083a2` |
| GGUF 架构 | `moss_image` |
| Tensor 数 | 463 |
| 量化组成 | F16×210、Q5_K×46、Q4_K×206、F32×1 |

下载（示例，路径用占位符）：

```text
curl -L -C - -o <COMFYUI_ROOT>/models/diffusion_models/MOSS-Image-Base-Q4_K_S.gguf \
  "https://huggingface.co/realrebelai/MOSS-Image_GGUFs/resolve/main/MOSS-Image-Base-Q4_K_S.gguf?download=true"
```

校验：

```text
Get-FileHash -Algorithm SHA256 <COMFYUI_ROOT>/models/diffusion_models/MOSS-Image-Base-Q4_K_S.gguf
```

> 仓库里还有 `MOSS-Image-SFT-Q4_K_S.gguf`（同样约 3.46GB）。SFT 是另一套权重，质量/兼容性未在本机验证；先测 Base。

---

## 3. 需要安装的三个节点目录

GGUF 不是官方 ComfyUI 核心功能，需要三层：

```text
<COMFYUI_ROOT>/custom_nodes/
├─ ComfyUI-GGUF/           city96 的 GGUF 后端
├─ moss-image/             OpenMOSS 官方 MOSS 集成（不要改名）
└─ ComfyUI-MOSS-GGUF/      RealRebel 的 MOSS 专用桥接
```

### 3.1 ComfyUI-GGUF

```text
cd <COMFYUI_ROOT>/custom_nodes
git clone https://github.com/city96/ComfyUI-GGUF.git
<PYTHON_EXE> -m pip install gguf
```

`city96/ComfyUI-GGUF` 本身不包含 MOSS 架构；它提供 GGUF 读取/反量化/GGUFModelPatcher。MOSS 架构由桥接层注册。

### 3.2 OpenMOSS 官方 moss-image

```text
cd <COMFYUI_ROOT>/custom_nodes
git clone --depth 1 --filter=blob:none --sparse https://github.com/OpenMOSS/MOSS-Image.git <TEMP_DIR>/MOSS-Image-src
cd <TEMP_DIR>/MOSS-Image-src
git sparse-checkout set comfyui/moss-image
# 把 comfyui/moss-image 整个目录复制为 custom_nodes/moss-image
```

目录名必须是 `moss-image` 或 `moss_image`；桥接按目录名查找 `loaders.py`。

### 3.3 RealRebel 桥接

```text
cd <COMFYUI_ROOT>/custom_nodes
git clone https://github.com/RealRebelAI/ComfyUI-MOSS-GGUF.git
```

安装后重启 ComfyUI，确认 `/object_info` 包含：

```text
RebelMossGGUFV4
RebelMossEncoderV4
RebelMossVAEV4
RebelMossLoRAModelOnly
RebelMossLoRA
MOSSImageUNETLoader
MOSSImageCLIPLoader
```

---

## 4. 实测成功的参数

| 项目 | 值 |
|---|---|
| 扩散模型 | `diffusion_models/MOSS-Image-Base-Q4_K_S.gguf` |
| 加载节点 | `RebelMossGGUFV4`，`compute_precision=bf16` |
| 文本编码器 | `text_encoders/moss/qwen3.5_9b_int8_convrot.safetensors` |
| 编码器节点 | `RebelMossEncoderV4`，`device=default`（CPU 也可） |
| VAE | `vae/flux2-vae.safetensors`，`RebelMossVAEV4` |
| 采样模型节点 | `ModelSamplingSD3`，`shift=5.0` |
| Latent | `EmptyFlux2LatentImage`，512×512 |
| 步数 | 50 |
| CFG | 3.0 |
| 采样器/调度器 | `euler` / `sgm_uniform` |
| SLG | `single_layers="22"`，`start=0`，`end=1` |
| 负提示词 | 空 |
| Seed | 123456789 |
| 输出 | `output/moss_gguf_slg_00001_.png`（512×512，355KB） |
| 耗时 | 50 步约 244 秒（含缓存复用） |

### 4.1 参数坑

- **12 步、CFG 2.5、无 SLG、`ModelSamplingAuraFlow`**：能“成功”但输出纯噪声。
- 换成 **`ModelSamplingSD3` + 50 步 + CFG3 + `sgm_uniform` + SLG 22（end=1）** 后输出正常。
- 这说明 Q4 GGUF 对采样日程比 bf16 更敏感；不要用 12 步冒烟图判断模型坏了。
- 先固定官方基线，再逐步降步数；不要一上来就 8–12 步。

### 4.2 推荐命令

```text
<PYTHON_EXE> <SKILL_ROOT>/scripts/moss_api_generate.py \
  --gguf \
  --prompt "a cozy cafe by a rainy window, soft daylight, a cat on the windowsill" \
  --width 512 --height 512 \
  --steps 50 --cfg 3 \
  --sampler euler --scheduler sgm_uniform \
  --slg 22 \
  --seed 123456789
```

`moss_api_generate.py --gguf` 会自动使用：

```text
RebelMossGGUFV4
RebelMossEncoderV4
RebelMossVAEV4
ModelSamplingSD3
SkipLayerGuidanceDiTSimple
EmptyFlux2LatentImage
```

---

## 5. LoRA 兼容性（重要）

实测用 `RebelMossLoRAModelOnly` 加载：

```text
BunnySlop_MOSS.safetensors，strength 0.4
```

报错：

```text
MOSS QKV LoRA shape mismatch at diffusion_model.layers.0.proj:
B=(9216, 32), A=(32, 3072), model QKV=[3072, 3072, 3072]
```

原因：

- 该 LoRA 是 **fused QKV** 格式，B 矩阵行数 9216 = 3×3072；
- 桥接当前版本按自己的规则拆分/校验，和这张 LoRA 的布局不匹配；
- 不是显存问题，也不是模型加载问题。

当前结论：

- **GGUF + 现有 MOSS LoRA 不能直接保证可用**；至少 `BunnySlop_MOSS` 失败。
- 不要用通用 `LoraLoaderModelOnly` 硬套 fused QKV；桥接 README 明确说通用加载器会静默跳过这些键。
- 需要 LoRA 时：
  1. 用 bf16 主模型 + 原来的 `LoraLoaderModelOnly`（已验证可用）；
  2. 或等桥接更新/换 LoRA 格式；
  3. 或把 LoRA 的 QKV 布局转换成桥接支持的格式（需要额外工具，未验证）。
- 不要因为 LoRA 报错就反复重试；它不会因分辨率/步数改变。

---

## 6. 性能与显存

日志：

```text
MOSS-GGUF loaded 463 tensors from MOSS-Image-Base-Q4_K_S.gguf
loaded completely; 14417.34 MB usable, 3399.73 MB loaded, full load: True
```

- DiT 实际加载约 **3.4GB**；
- 文本编码器约 **8.0GB** staged；
- 512×512 50 步约 **4 分钟**；
- 比 bf16 的“2MP + 8 LoRA 跑 12 分钟并崩溃”轻很多；
- 仍建议文本编码器 `device=cpu` 以进一步省显存（会慢一些）；
- 1024×1024 未在本机实测；按 512 的 4 倍像素估算，时间会明显增加，但 3.4GB DiT + 8GB TE 在 16GB 上理论可行。

---

## 7. 与 bf16 的取舍

| 项目 | bf16 | GGUF Q4_K_S |
|---|---|---|
| DiT 体积 | 9.47GB | 3.46GB |
| 16GB 显存 | 紧张，易崩 | 宽松很多 |
| 画质 | 官方基线 | 可能下降；本机 512 测试可用 |
| LoRA | 已验证可用 | 当前桥接对 fused QKV 失败 |
| 节点复杂度 | 核心节点 | 需 3 个节点目录 |
| 稳定性 | 高（除显存） | 实验性，采样参数敏感 |
| 适用 | 要 LoRA/最高质量 | 只要出图、显存优先 |

---

## 8. 故障排查

| 现象 | 原因 | 处理 |
|---|---|---|
| `Expected MOSS GGUF (moss_image)` | GGUF 不是 MOSS 架构 | 用本仓库的 MOSS GGUF，不要用普通 LLM GGUF |
| `Required plugin module missing: moss/loaders.py` | 没装官方 `moss-image` 或目录名不对 | 目录必须是 `moss-image`/`moss_image` |
| `Required plugin module missing: gguf/loader.py` | 没装 city96 `ComfyUI-GGUF` | 安装并重启 |
| 输出纯噪声 | 步数太低/无 SLG/采样节点不对 | 用 50 步、CFG3、`ModelSamplingSD3`、SLG 22 |
| LoRA QKV shape mismatch | fused QKV 与桥接不兼容 | 用 bf16 跑 LoRA，或等桥接修复 |
| OOM | 编码器 + 模型 + 激活 | `--clip-device cpu`、降分辨率、关 LoRA |
| 节点不在下拉框 | 模型不在 `diffusion_models`/`unet` | 放到对应目录，重启 |

---

## 9. 稳定性

- 启动建议：`--reserve-vram 1.5 --disable-pinned-memory`；
- 不要在同一个 ComfyUI 进程里反复切换分辨率；
- 更完整的 `hipErrorLaunchFailure` / Issue #11781 / W4A8 事实边界见 `14-gfx1030-stability.md`。

---

## 10. 来源

1. RealRebel GGUF 节点：`https://github.com/RealRebelAI/ComfyUI-MOSS-GGUF`
2. GGUF 权重：`https://huggingface.co/realrebelai/MOSS-Image_GGUFs`
3. city96 GGUF 后端：`https://github.com/city96/ComfyUI-GGUF`
4. OpenMOSS 官方集成：`https://github.com/OpenMOSS/MOSS-Image/tree/main/comfyui`
