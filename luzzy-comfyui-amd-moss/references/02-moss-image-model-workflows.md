# 02 · MOSS-Image 模型与工作流

## 1. 模型是什么

MOSS-Image 是 OpenMOSS 开源的 **5B 单流 DiT 文生图模型**，使用：

- **Qwen3.5-9B** 作为文本编码器；
- **FLUX.2 VAE**（small / 常规两个版本）；
- Apache 2.0 权重；
- 强项：中英文文字渲染、复杂排版、JSON layout 指定每个元素/文字的位置；
- 两个 checkpoint：**SFT**（指令微调，排版更干净，模板默认）和 **Base**（适合 LoRA/微调）。

ComfyUI 原生支持于 **2026-10-16** 合并（commit `e087d8f6`），MOSS 文生图模板要求 **ComfyUI ≥ 0.42.0**，图像编辑/颜色深度控制要求 **≥ 0.43.0**。本机使用 **v0.44.0**，满足。

## 2. 模型文件与放置

| 文件 | 作用 | 放置 |
|---|---|---|
| `moss_image_base_bf16.safetensors` | **本机实际使用的 Base 扩散模型（bf16，9.47GB）** | `models/diffusion_models/` |
| `moss_image_base_int8_convrot.safetensors` | Base 扩散模型（int8 量化，约 5.04GB）；gfx1030 上不可用，保留备份 | `models/diffusion_models/` |
| `moss_image_sft_int8_convrot.safetensors`（官方模板默认，本机暂未提供） | SFT 扩散模型（约 5.04GB） | `models/diffusion_models/` |
| `moss_image_sft_bf16.safetensors`（可选） | SFT 扩散模型 bf16（约 9.47GB），排版/编辑用 | `models/diffusion_models/` |
| `qwen3.5_9b_int8_convrot.safetensors` | Qwen3.5-9B 文本编码器（约 9.08GB） | `models/text_encoders/moss/` |
| `flux2-vae.safetensors` | FLUX.2 VAE（约 320MB） | `models/vae/` |
| 工作流启用的 8 个 LoRA | 风格/滑块 | `models/loras/` |

> 官方模板的 T2I 默认文本编码器是 `qwen3.5_9b_w4a8_gptq.safetensors`；本机朋友给的是 `qwen3.5_9b_int8_convrot.safetensors`，更重但可用，CLIPLoader 类型仍然是 `moss_image`。

## 3. 加载器设置

| 节点 | 设置 |
|---|---|
| `UNETLoader` / Load Diffusion Model | `moss_image_base_bf16.safetensors`，weight_dtype `default`（原工作流是 int8，见 §11） |
| `CLIPLoader` | `moss\qwen3.5_9b_int8_convrot.safetensors`，type **`moss_image`**，device `default` |
| `VAELoader` | `flux2-vae.safetensors` |
| `ModelSamplingAuraFlow` | shift 5（原生模型默认） |
| `SkipLayerGuidanceDiTSimple` | 官方层 22 |

## 4. 采样与分辨率

- 模板默认：**25 步、CFG 2.5、`er_sde` 采样器**。
- 官方 Base 推荐：**50 步、CFG 3、`euler`**；短提示词可把 CFG 提到 3.0–6.0。
- 分辨率：宽高必须是 **16 的倍数**；推荐 **1–2MP**，模型可从约 0.25MP 外推到约 4MP。
- 超过 2MP 建议两段式：先生成 1–2MP → 像素空间放大 → VAEEncode → 二次采样（denoise 约 0.6）。
- 负面提示词保持短：`nsfw, worst quality, bad anatomy, watermark, jpeg artifact`。

## 5. 两个工作流的结构

### 快速出图.json（42 节点）

核心链路：

```text
UNETLoader + CLIPLoader(moss_image) + VAELoader
  → LoraLoaderModelOnly × 8（启用）
  → ModelSamplingAuraFlow
  → SkipLayerGuidanceDiTSimple
  → CLIPTextEncode × 2
  → EmptyLatentImage + ResolutionSelector
  → KSampler → VAEDecode → SaveImage
```

辅助节点：`CR Prompt Text` × 2、`JoinStringMulti`、`SeedNode`、`LCMOSSLayoutPrompt`、`LCMOSSBoxEdit`、`LCBoundingBoxes`、`Fast Groups Bypasser (rgthree)`。

### 精修.json（45 节点）

在快速出图基础上增加：

- `LoadImage` × 2
- `VAEEncode`
- 第二组 `KSampler` / `VAEDecode` / `SaveImage`
- `LCBatchImageComparer`（前后对比）

适合“先生成、再图生图精修”的两段式流程。

## 6. 启用中的 LoRA（全部已在本地）

| LoRA | 强度 |
|---|---|
| `BunnySlop_MOSS.safetensors` | 0.4 |
| `ChenbinStyleAnimaKrea2_v10MossImage.safetensors` | 0.3 |
| `cunnyfunky_moss_v1_lokr.safetensors` | 0.3 |
| `kzmynon-moss-v1_comfyui.safetensors` | 0.4 |
| `lodestones-8-steps-dmd2-lora.safetensors` | 0.7 |
| `moss base_copy.safetensors` | 0.9 |
| `moss_age_silder_rank2.safetensors` | -1（反向滑块） |
| `moss_anima_pure_text_slider_rank16.safetensors` | 0.4 |

> **shipilka 备注**：`moss base_copy.safetensors` 是画 shipilka 用的，提示词必须加上 `shipilka`。

## 7. 被绕过（mode=4）的 9 个 LoRA

这些默认不参与计算，缺失不影响出图；需要时再补文件并把节点 mode 改回 0：

| 工作流路径 | 强度 |
|---|---|
| `moss\[MOSS] ningenmame (にんげんまめ) style\ningen_mame_moss_base_v2.safetensors` | 0.7 |
| `moss\Anireal  MOSS Image 的动漫写实风格\anireal_moss_lora_v1.safetensors` | 0.5 |
| `moss\Silvana Style Lora\silvana-s-style-moss-image-sft-epoch-07.safetensors` | 0.7 |
| `moss\鬼针草\ChenbinStyleAnimaKrea2_v10MossImage.safetensors` | 0.4 |
| `moss\赛璐珞动画艺术风格\style-moss-image-base-epoch-10.safetensors` | 0.5 |
| `moss\胸部尺寸滑块-3 5\breast_size_slider-moss-alpha.safetensors` | 1.0 |
| `moss\艺术家：しおん  shionnn_k style [Moss]\@style_shionnnk-000850.safetensors` | 0.2 |
| `moss\重量滑块-3  3\weight_slider_moss_v5_100.safetensors` | 1.0 |
| `MOSS-HOCF_000001925.safetensors` | 0.7 |

## 8. 工作流需要的自定义节点

| 节点类型 | 节点包 |
|---|---|
| `CR Prompt Text` | `Suzie1/ComfyUI_Comfyroll_CustomNodes` |
| `JoinStringMulti` | `kijai/ComfyUI-KJNodes` |
| `Fast Groups Bypasser (rgthree)` | `rgthree/rgthree-comfy` |
| `LCMOSSLayoutPrompt`、`LCMOSSBoxEdit`、`LCBoundingBoxes`、`LCBatchImageComparer` | `lonecatone23/ComfyUI_LC123_nodes` |
| INT8 加速（可选） | `patientx/ComfyUI-INT8-Fast-ROCM` |

`SeedNode`、`ResolutionSelector`、`SkipLayerGuidanceDiTSimple`、`ModelSamplingAuraFlow`、`UNETLoader`、`CLIPLoader`、`VAELoader`、`LoraLoaderModelOnly` 均为 **ComfyUI core**（0.41/0.42+），不需要额外节点包。

## 9. 提示词要点

- 描述“最终画面”，不要写“帮我画一个……”这类请求。
- 文字排版需求：直接把要渲染的文字写进提示词，必要时用换行或 `\n` 控制断行。
- 需要精确位置时用 layout 工作流，给每个 box 写 caption；先画背景框，再画前景。
- Base 支持标签序列：quality, score, meta, year, character, series, artist, general tags。
- 关闭 prompt enhancer 可以完全控制提示词；开启时可用 `prompt_enhancer_seed` 复现改写结果。

## 10. 参考

- ComfyUI MOSS-Image 官方教程（模型下载、模板、参数、layout、编辑）：https://docs.comfy.org/tutorials/image/moss-image/moss-image
- OpenMOSS/MOSS-Image 仓库：https://github.com/OpenMOSS/MOSS-Image
- ComfyUI 原生支持说明（comfyui/README.md）：https://github.com/OpenMOSS/MOSS-Image/blob/main/comfyui/README.md
- Comfy-Org/MOSS-Image 权重：https://huggingface.co/Comfy-Org/MOSS-Image
- ComfyUI 版本要求：T2I ≥ 0.42.0，edit/control ≥ 0.43.0

## 11. 本机实测修正（2026-11-04）

- 实际使用 **`moss_image_base_bf16.safetensors`（9.47GB）**，不是 int8；int8 在 gfx1030 上因 hipBLASLt 缺 kernel 不可用。
- 文本编码器仍用 `qwen3.5_9b_int8_convrot.safetensors`（9.08GB），编码正常。
- 工作流副本已把 `UNETLoader` 切到 bf16；原版在 `workflows\original\`。
- `LCMOSSBoxEdit` 是朋友私有的节点，公开的 LC123 v1.55.4/历史里都没有；已用核心 `ImagePass` 直通替代，详见 [06-deployment-record.md](06-deployment-record.md)。
