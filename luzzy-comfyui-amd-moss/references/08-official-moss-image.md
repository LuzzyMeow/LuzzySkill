# 08 · MOSS-Image 官方资料全文整理（ComfyUI / OpenMOSS / Hugging Face）

> 整理日期：2026-11-25。来源：ComfyUI 官方 MOSS-Image 教程、ComfyUI 内置节点文档、OpenMOSS/MOSS-Image 仓库、Comfy-Org/MOSS-Image 权重库、MOSS-Image USERGUIDE。
> 本文保留官方文档的结构和关键细节；链接见文末。所有路径均为相对路径或占位符。

---

## 1. 模型概览

MOSS-Image 是 OpenMOSS 发布的图像生成/编辑模型，ComfyUI 已原生支持（不是通过自定义节点）。

| 项目 | 内容 |
|---|---|
| 模型规模 | 5B 参数单流 DiT（Diffusion Transformer） |
| 文本编码器 | Qwen3.5-9B |
| VAE | FLUX.2 VAE（官方模板用 `flux2-vae_small.safetensors`） |
| 输入 | 文本提示词；可选参考图 + 布局框 |
| 输出 | RGB 图像（无音频） |
| 任务 | 文生图（T2I）、Layout-Guided T2I、图像编辑（Edit）、Color & Depth Control |
| 检查点 | SFT（指令微调，模板默认，排版/文字更稳）与 Base（无后训练/CFG 蒸馏，适合社区 LoRA） |
| 原生 ComfyUI 支持 | 2026-10-16 合并（commit `e087d8f6`） |
| 最低 ComfyUI | T2I ≥ 0.42.0；Edit 与 Color & Depth ≥ 0.43.0 |
| 许可 | Apache 2.0（模型卡另有条款时以模型卡为准） |

### 1.1 官方模型结构

Comfy-Org/MOSS-Image 仓库（官方模板的目录约定）：

```text
MOSS-Image/
├─ diffusion_models/
│  ├─ moss_image_base_bf16.safetensors
│  ├─ moss_image_base_int8_convrot.safetensors
│  ├─ moss_image_sft_bf16.safetensors
│  └─ moss_image_sft_int8_convrot.safetensors
├─ text_encoders/
│  ├─ qwen3.5_9b_int8_convrot.safetensors
│  └─ qwen3.5_9b_w4a8_gptq.safetensors
├─ vae/
│  └─ flux2-vae_small.safetensors
├─ loras/
│  ├─ moss_image_edit_lora_rank_64_bf16.safetensors
│  └─ moss_image_color_depth_control.safetensors
└─ geometry_estimation/
   └─ moge_3_vitg_fp16.safetensors

Comfy-Org/MoGe/
└─ geometry_estimation/
   └─ moge_3_vitg_fp16.safetensors
```

> 本机沿用旧布局：文本编码器放在 `models/text_encoders/moss/`，VAE 用全量 `flux2-vae.safetensors`。这两点是本机实测可用值，不要直接按官方模板文件名覆盖；换文件时同步改工作流/API 里的名字。

### 1.2 文件大小与用途（本机已下载的部分）

| 文件 | 大小（约） | 用途 | 本机状态 |
|---|---|---|---|
| `moss_image_base_bf16.safetensors` | 9.47GB | Base 文生图，bf16 | ✅ 使用中 |
| `moss_image_base_int8_convrot.safetensors` | 5.04GB | Base 文生图，int8_convrot | ⚠️ 保留但 gfx1030 不可用 |
| `moss_image_sft_bf16.safetensors` | 约 9.47GB | SFT 版，排版/指令跟随更好 | 未下载 |
| `moss_image_sft_int8_convrot.safetensors` | 约 5.04GB | SFT int8，官方模板默认 | 未下载 |
| `qwen3.5_9b_int8_convrot.safetensors` | 9.08GB | 文本编码器 int8 | ✅ 使用中 |
| `qwen3.5_9b_bf16.safetensors` | 约 18GB | 文本编码器 bf16 | 未下载 |
| `qwen3.5_9b_w4a8_gptq.safetensors` | 约 5–6GB | 官方 T2I/Edit 模板默认文本编码器（4bit GPTQ） | 未下载 |
| `flux2-vae.safetensors` | 0.32GB | 本机使用的 FLUX.2 VAE 全量版 | ✅ 使用中 |
| `flux2-vae_small.safetensors` | 约 0.1–0.3GB | 官方模板默认小 VAE | 未下载 |
| `moss_image_edit_lora_rank_64_bf16.safetensors` | 297MB | Image Edit 专用 LoRA（rank 64） | 未下载 |
| `moss_image_color_depth_control.safetensors` | 313MB | Color & Depth Control 控制适配器 LoRA | 未下载 |
| `moge_3_vitg_fp16.safetensors` | 2.50GB | MoGe 3 几何估计器，放在 `models/geometry_estimation/` | 未下载 |

> **int8_convrot 不是“量化后一定更快”**：它依赖 rocBLASLt/hipBLASLt 的 int8 kernel。gfx1030 缺 kernel 时直接报错，详见 `09`。
>
> **bf16 的显存账**：扩散模型 9.47GB + 文本编码器 9.08GB ≈ 18.5GB，16GB 显卡必须依赖 ComfyUI 的模型卸载/分时加载。不要同时把两个 bf16 大模型都常驻。

### 1.3 官方下载

- 权重库：`https://huggingface.co/Comfy-Org/MOSS-Image`
- 模型卡/说明：`https://huggingface.co/OpenMOSS/MOSS-Image`
- 仓库：`https://github.com/OpenMOSS/MOSS-Image`
- ComfyUI 说明：`https://github.com/OpenMOSS/MOSS-Image/blob/main/comfyui/README.md`

下载方式（任选）：

```text
# huggingface-cli（需先登录/配置镜像时自行处理）
huggingface-cli download Comfy-Org/MOSS-Image --local-dir <STAGING_DIR>/MOSS-Image

# 或 git lfs
git lfs install
git clone https://huggingface.co/Comfy-Org/MOSS-Image <STAGING_DIR>/MOSS-Image
```

本机 bf16 扩散模型的 SHA256（已校验）：

```text
cacd158728a1fb9e57c408a922b54752ec71fceb566b3821269927964e62b41f
```

校验命令（Windows）：

```text
Get-FileHash -Algorithm SHA256 <COMFYUI_ROOT>/models/diffusion_models/moss_image_base_bf16.safetensors
```

---

## 2. ComfyUI 官方教程要点（MOSS-Image）

### 2.1 版本要求

- ComfyUI **≥ 0.42.0** 才包含 MOSS-Image 文生图节点/模型支持。
- 图像编辑（Edit）需要 **≥ 0.43.0**。
- 本机 0.44.0 满足要求。
- 四个 T2I 官方模板都用 **Subgraph**：先双击进入子图，才能看到/修改扩散模型、文本编码器、VAE、采样器和画布尺寸。
- 如果工作流里节点全红，先升级 ComfyUI，而不是先怀疑模型。

### 2.2 需要加载的三个核心文件

| 节点 | 官方模板默认值 | 本机可用替换 |
|---|---|---|
| `Load Diffusion Model` / `UNETLoader` | `moss_image_sft_int8_convrot.safetensors`（SFT，模板默认；Base 模板用 `moss_image_base_int8_convrot`） | `moss_image_base_bf16.safetensors`（gfx1030 必须用 bf16；SFT 需求则用 `moss_image_sft_bf16`） |
| `CLIPLoader` | `qwen3.5_9b_w4a8_gptq.safetensors`，type = `moss_image` | `moss/qwen3.5_9b_int8_convrot.safetensors`，type = `moss_image` |
| `Load VAE` / `VAELoader` | `flux2-vae_small.safetensors` | `flux2-vae.safetensors`（全量；不要混用文件名） |

> `CLIPLoader` 的 type 必须选 `moss_image`；子目录 `moss/` 要保留。`CheckpointLoaderSimple` 不适用于 MOSS 单文件检查点。

### 2.3 官方文生图参数

官方模型卡给出的 Base 推理基线：

| 参数 | 官方值 |
|---|---|
| 步数（steps） | 50 |
| CFG | 3.0 |
| 采样器 | `euler` |
| 调度器 | `simple` |
| 模型 shift | 5 |
| 分辨率 | 宽高均为 16 的倍数；1–2MP 最佳 |
| 精度 | bf16（官方推荐） |
| 文本编码器 | Qwen3.5-9B |

ComfyUI 官方模板给出的快速基线：

| 参数 | 模板值 |
|---|---|
| 步数 | 25 |
| CFG | 2.5 |
| 采样器 | `er_sde` |
| 调度器 | 默认 |
| SLG（Skip Layer Guidance） | 层 22 |
| 分辨率 | 1024×1024 或同面积 |

> 两套参数不矛盾：50 步/CFG 3 是质量优先，25 步/CFG 2.5 是速度优先。短提示词、风格化 LoRA 可把 CFG 提到 3–6；CFG 太高会过饱和/崩坏。

### 2.4 分辨率规则

- 宽、高都必须是 **16 的倍数**。
- 官方推荐总像素 **1–2MP**：
  - 1024×1024 = 1.05MP
  - 1344×768 ≈ 1.03MP
  - 1536×1024 ≈ 1.57MP
  - 2048×1024 ≈ 2.10MP（接近上限）
- 0.25MP（如 512×512）可跑，但细节/文字差。
- 4MP 是外推上限，不保证质量；不要直接生成 4K/8K。
- 超过 2MP 的正确做法：先生成 1–2MP，再放大 + 图生图（VAEEncode → KSampler denoise≈0.6），而不是直接开大分辨率。

### 2.5 文本提示词

官方建议：

- 用**自然语言**描述，不要只堆关键词；MOSS 的文本编码器是 Qwen3.5-9B，长句理解能力好。
- 结构建议：主体 → 外观/服装 → 动作/姿态 → 环境/光线 → 镜头/构图 → 风格/画质。
- 要生成的文字用引号括起来，例如 `a sign that says "OPEN"`。
- 需要精确排版时用 layout（见 2.7），把每块文字写进对应 box 的 caption。
- 负面提示词不是 MOSS 的强项；官方模板仍保留 `worst quality, bad anatomy, watermark...`，但不要指望它像 SD 一样强力。
- 提示词语言：英文最稳；中文可理解，但复杂排版建议英文。

### 2.6 图像编辑（Image Edit）

官方在 ComfyUI 里用独立模板 `MOSS-Image: Image Edit`（模板库直接搜这个名字），要求 ComfyUI ≥ 0.43.0。

- **底模**：SFT 检查点，官方模板默认 int8；gfx1030 换成 `moss_image_sft_bf16.safetensors`。
- **编辑 LoRA**：`moss_image_edit_lora_rank_64_bf16.safetensors`（297MB），放 `models/loras/`。
- **输入图**：`Load Image` 载入；工作流会把图缩放到约 1.0MP，保持宽高比。
- **文本编码**：正向指令和源图一起编码；`edit_format` 必须在两个编码节点都设为 `Moss-Image-Edit`。值不对仍会出图，但身份、构图和细节会漂移。
- **CFG 保持 4.0**：官方明确负向分支对该 LoRA 有意义；降低 CFG 可能凭空加项链、配饰等源图没有的东西。
- **参考图最多 4 个**：编码节点会随连接增加槽位；在提示词里说明每个参考图分别控制什么（服装、脸、道具）。
- **推荐句式**：`Change only the X to Y. Keep the character, face, hair, pose, background and composition unchanged.` 不要写 “improve it” 这类模糊指令。
- **能保持**：脸、发型、姿势、构图、景别；适合换颜色、材质、服装、背景。

本机说明：`快速出图.json` / `精修.json` 里的 `LCMOSSBoxEdit` 是 LC123 的私有节点，公开仓库没有；已用 `ImagePass` 替代，保留了图像分支但**不等于完整 Edit 功能**。需要真正的图像编辑时，使用官方 Edit 模板；不要声称本地文生图工作流具备完整编辑能力。

### 2.7 Layout-Guided T2I（官方原生节点）

官方 Layout 模板不依赖 LC123，核心链路是：

```text
Create Bounding Boxes → MOSS-Image Layout Prompt → CLIPTextEncode（正向）
```

模板：`MOSS-Image: Layout-Guided Text to Image`（SFT）与 `MOSS-Image Base: Layout-Guided Text to Image`（Base），要求 ComfyUI ≥ 0.42.0。

操作顺序：

1. 打开模板，进入 Subgraph，先设检查点和 `ResolutionSelector`（1–2MP、16 倍数）。
2. `Create Bounding Boxes`：**背景框先画，前景框后画**；输出按绘制顺序，后画的覆盖先画的。
3. 每个元素画一个框并写 caption；要渲染文字的框必须把类型设为 `text` 并填写文字。
4. `character_boxes` 填人物框编号（模板默认 SFT=2、Base=1，必须按自己的框核对；文字框编号填了也不起作用）。
5. `MOSS-Image Layout Prompt` 的 `prompt` 写整图描述，它会成为 layout 的 `summary.caption`；`width`/`height` 必须等于最终生成尺寸。
6. 把 `MOSS-Image Layout Prompt` 的 `prompt` 输出接到正向 `CLIPTextEncode`；负向保持官方短负面词。
7. 布局模板默认 `enable_prompt_enhancer=false`，保证 JSON 原样进入采样器；开启增强可能改写 caption 并丢框。

`Create Bounding Boxes` 关键参数（官方节点文档）：

| 参数 | 类型 | 说明 |
|---|---|---|
| `background` | IMAGE（可选） | 画布背景图；不接则空白画布 |
| `bboxes` | BOUNDING_BOX / ARRAY / STRING（可选） | 用上游框初始化画布；上游值变化才重置，画布编辑优先 |
| `width` / `height` | INT，必填，默认 1024 | 范围 64–16384，步长 16；必须与生成尺寸一致 |
| `editor_state` | BOUNDING_BOXES，必填 | 画框、设类型、文字、描述、配色 |
| `last_incoming` | BOUNDING_BOX（内部） | 记录上游初始化值，通常不用手填 |

`MOSS-Image Layout Prompt` 关键参数：

| 参数 | 类型 | 说明 |
|---|---|---|
| `prompt` | STRING，必填 | 整图描述，成为 layout 的 caption |
| `element` | ARRAY，必填 | 来自 `Create Bounding Boxes` 的 `elements` |
| `width` / `height` | INT，必填，默认 1024 | 范围 16–16384，步长 16；换算框的像素网格 |
| `character_boxes` | STRING，必填，默认空 | 要标为 character 的框编号，如 `1, 3`；任意分隔符 |

输出是一个 JSON 字符串，结构如下（数值为示例）：

```json
{
  "summary": {
    "meta": ["poster"],
    "canvas": "single",
    "caption": "整图描述"
  },
  "items": [
    {
      "label": "text",
      "caption": "标题文字",
      "text": "EXPLORE",
      "bbox": [-416, -384, -288, 384]
    }
  ],
  "bbox_coord_space": "abs_centralized",
  "bbox_format": "yxyx"
}
```

坐标规则：

- `Create Bounding Boxes` 内部把框存为 **0–1000 归一化坐标**；
- `MOSS-Image Layout Prompt` 输出为**画布中心原点**的像素坐标，`yxyx` = `[y_min, x_min, y_max, x_max]`，x 向右、y 向下；
- `width`/`height` 必须与实际生成尺寸一致，否则框会整体偏移；
- 改画布尺寸不会自动缩放已有框。

与 LC123 路径的区别：

- 官方原生：`Create Bounding Boxes` + `MOSS-Image Layout Prompt`，框数据 `elements` 为 0–1000 归一化，输出 `abs_centralized` + `yxyx`。
- LC123 第三方：`LCBoundingBoxes` + `LCMOSSLayoutPrompt`，框字段是 `x/y/w/h` 的 0–1 归一化加 `name/kind/type/desc/text/to`；本机 `快速出图.json` 用的是这一套。
- 两套 schema 不通用，不要把 LC123 的框对象直接喂给官方节点。

### 2.8 SLG（Skip Layer Guidance）

官方模板使用 `SkipLayerGuidanceDiTSimple`：

- 跳过 DiT 的某些层，减少过拟合/提升结构；
- 官方推荐层 **22**；
- 步数太低时 SLG 效果不明显；25 步以上再开；
- 不同 LoRA/风格可以试 18–24，但不是越大越好。

节点通用参数：`double_layers` / `single_layers` 默认都是 `"7, 8, 9"`，`start_percent=0.0`、`end_percent=1.0`。MOSS-Image 是单流 DiT，官方模板把 `double_layers` 留空、`single_layers` 设为 `22`；这是 MOSS 专用配置，不要按通用节点默认值改回 7/8/9。若把两个列表都清空，节点会原样返回模型（等于关闭 SLG）。

> 注意：`SkipLayerGuidanceDiTSimple` 的通用节点文档写“double_layers 与 single_layers 都含有效索引才应用”，但 OpenMOSS 官方 ComfyUI 模板与 README 明确使用 `double_layers=""` + `single_layers="22"`。以 MOSS 专用模板为准；如果发现 SLG 实际未生效，先核对 ComfyUI 版本与节点实现，不要直接把 `double_layers` 填成 7/8/9。

### 2.9 模型采样 shift

`ModelSamplingAuraFlow`：

- 本机工作流值：`shift = 5`，`flow`；
- 官方原生模型 shift 5；
- 节点默认 `shift=1.73`，**不能直接用默认值跑 MOSS**；
- shift 影响噪声日程；不要随意改成 SD 的 1.0/3.0；
- 如果换 SFT/其他变体，先按模型卡给的值。

### 2.10 Color & Depth Control

官方模板 `MOSS-Image: Color & Depth Control`，要求 ComfyUI ≥ 0.43.0。

- 底模：SFT 检查点（官方模板默认 int8；gfx1030 换 `moss_image_sft_bf16.safetensors`）。
- 控制 LoRA：`moss_image_color_depth_control.safetensors`（313MB），强度 1.0，必须接在控制节点之前；没有它控制节点不起作用。
- 几何估计：`moge_3_vitg_fp16.safetensors`（2.50GB），放 `models/geometry_estimation/`，来自 `Comfy-Org/MoGe`。
- `Render MoGe Geometry` 默认用 `mask`，只控制轮廓；改成 `depth` 后，脸部侧面、肩线和背景衰减也跟随参考图，姿势更紧、提示词自由度更小。
- `end_percent` 控制几何保持时长：`0.6` 时最后几步自由渲染表面和光照；`1.0` 时几何锁到最终步。
- `Painter` 已在图中，可手绘 depth map 接到 `depth_map`：白色近、黑色远。
- `color_map` 默认不连接；每个区域一个纯色，尺寸必须与输出一致。

### 2.11 Prompt Enhancer（提示词增强器）

- 文生图模板自带 Prompt Enhancer，用同一个 Qwen3.5 文本编码器，通过 `Generate Text` 把短请求改写成完整 caption；`max_length` 在模板里是 4096 token。
- `enable_prompt_enhancer=false`：原始提示词直接进模型；`true`：先改写再采样。
- `prompt_enhancer_seed` 控制改写结果，可复现同一个 caption；`Preview Any` 显示实际送入采样器的文本。
- 子图的 `ref_image (for llm)` 只影响 Prompt Enhancer 写出的 caption，不影响扩散模型；MOSS-Image 本身没有图像输入，不能靠它“参考”一张图。
- Layout 模板默认关闭增强；开启后 caption 可能被改写，导致布局框丢失或错位，除非你确认改写结果。

### 2.12 超过 2MP 的两阶段放大

官方推荐 1–2MP 输出，模型可外推到约 4MP。更大尺寸不要一次开大画布，按下面做：

1. 先在 1MP 或 2MP 生成第一遍；
2. 解码后，在**像素空间**用 `Upscale Image` 放大，再用 `VAE Encode` 编码；不要直接放大 latent，会丢细节；
3. 把编码后的 latent 接到采样器，替换 `Empty Flux 2 Latent`，`denoise` 设约 `0.6`（约 1.5 倍步进）；
4. 重复“放大→编码→重采样”，不要从 2MP 一步跳到 8K；
5. 8K 画布需要 `VAE Decode (Tiled)`。

### 2.13 模板与文件选择表

| 任务 | 官方模板 | 检查点（gfx1030 用 bf16） | 文本编码器 | VAE | 额外文件 |
|---|---|---|---|---|---|
| SFT 文生图 | `MOSS-Image: Text to Image` | `moss_image_sft_bf16.safetensors` | `qwen3.5_9b_w4a8_gptq` 或本机 `moss/qwen3.5_9b_int8_convrot` | `flux2-vae_small` 或本机 `flux2-vae` | 无 |
| Base 文生图 | `MOSS-Image Base: Text to Image` | `moss_image_base_bf16.safetensors` | 同上 | 同上 | 无 |
| SFT 布局 | `MOSS-Image: Layout-Guided Text to Image` | `moss_image_sft_bf16.safetensors` | 同上 | 同上 | 无（核心节点） |
| Base 布局 | `MOSS-Image Base: Layout-Guided Text to Image` | `moss_image_base_bf16.safetensors` | 同上 | 同上 | 无（核心节点） |
| 图像编辑 | `MOSS-Image: Image Edit` | `moss_image_sft_bf16.safetensors` | `qwen3.5_9b_w4a8_gptq` 或本机 int8 | `flux2-vae_small` 或本机 `flux2-vae` | `moss_image_edit_lora_rank_64_bf16` |
| 色彩/深度控制 | `MOSS-Image: Color & Depth Control` | `moss_image_sft_bf16.safetensors` | `qwen3.5_9b_int8_convrot`（官方模板） | `flux2-vae_small` | `moss_image_color_depth_control` + `moge_3_vitg_fp16` |

> 上表是“官方模板默认值 → 本机可用值”的对照。官方模板默认 int8 扩散模型，在 gfx1030 上会触发 hipBLASLt int8 错误；必须换 bf16。文本编码器 int8 在本机已验证可用；w4a8 GPTQ 未在本机验证，首次使用前先单独加载测试。

---

## 3. OpenMOSS `comfyui/README.md` 全文要点

### 3.1 原生支持

- MOSS-Image 已合并进 ComfyUI 主仓库（2026-10-16，commit `e087d8f6`）。
- 不需要安装 OpenMOSS 的自定义节点；用核心节点即可。
- ComfyUI v0.41.3 及更早版本**不包含**该支持。

### 3.2 模型放置

```text
<COMFYUI_ROOT>/models/diffusion_models/moss_image_base_bf16.safetensors
<COMFYUI_ROOT>/models/text_encoders/moss/qwen3.5_9b_int8_convrot.safetensors
<COMFYUI_ROOT>/models/vae/flux2-vae.safetensors
```

### 3.3 节点连接（文生图）

```text
UNETLoader (moss_image_base_bf16)
        │
        ▼
ModelSamplingAuraFlow (shift=5)
        │
        ▼
KSampler ◄── CLIPTextEncode ◄── CLIPLoader (type=moss_image)
   │
   ▼
VAEDecode ◄── VAELoader (flux2-vae)
   │
   ▼
SaveImage
```

空 latent 使用 `EmptyLatentImage`（本机工作流已验证 1024×1024 可用）；宽高必须是 16 的倍数。

### 3.4 官方模板

ComfyUI 工作流模板仓库：

- 文生图：`https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_moss_image_t2i.json`
- 图像编辑：`https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_moss_image_edit.json`

在 ComfyUI 前端：`Workflow → Browse Templates → Image → MOSS-Image`。

### 3.5 常见错误（官方 README）

| 错误 | 原因 | 解决 |
|---|---|---|
| `CLIPLoader` 没有 `moss_image` 类型 | ComfyUI 太旧 | 升级 ≥0.42.0 |
| 模型加载失败 | 文件不完整/放错目录 | 核对 SHA256、放 `diffusion_models` |
| `mat1 and mat2 shapes cannot be multiplied` | 文本编码器与模型不匹配 | 用 Qwen3.5-9B，不要用其他 CLIP |
| 出图全黑 | VAE 错/精度错 | 用 `flux2-vae`，bf16 |
| 编辑工作流红节点 | 版本 <0.43.0 | 升级或用 T2I |

### 3.6 高级设置与从插件工作流迁移

OpenMOSS README 补充的进阶事实：

- **不要混用插件节点**：OpenMOSS 早期插件工作流用 `MOSSImageUNETLoader` / `MOSSImageCLIPLoader` 等自定义节点；ComfyUI 原生版用 `Load Diffusion Model` + `CLIPLoader` + `Load VAE`。切换时不要只换模型 loader，整个工作流要换成原生模板，否则时间步设置会对不上。
- **时间步乘数不同**：原生模型自带正确的 timestep multiplier，不要把插件工作流里的 `ModelSamplingSD3` 原样搬过来；要调 shift 用 `ModelSamplingAuraFlow`（multiplier 1），MOSS 官方 shift=5。
- **SLG 的两种写法**：官方模板用 `SkipLayerGuidanceDiTSimple`（`double_layers=""`、`single_layers="22"`）。如果改用标准 `SkipLayerGuidanceDiT`，参数是 scale 3、start 0.01、end 1、rescaling 0、`double_layers` 空；`ModelSamplingSD3` 要保持在该节点之前。SLG 的区间按 sigma 计算。
- **加载器细节**：原生 loader 直接读本地单文件/分片 safetensors，不依赖 Hub 下载；`weight_dtype` 控制 DiT 精度，`text_device` 控制文本编码器设备，VAE 默认 FP32。
- **文本长度**：文本编码上限 4096 token；超长提示词会被截断。
- **LoRA**：key 匹配的常规 LoRA 可直接用内置 LoRA loader；SLG/block patch 类节点需要 eager execution，和 `TorchCompileModel` 的 transformer-option guard 可能冲突。
- **插件本地脚本**（仅在使用 OpenMOSS 插件时需要）：`comfyui/local/setup.sh`、`comfyui/local/run.sh`，环境变量 `MOSS_PYTHON`、`UV_INDEX_URL`、`COMFYUI_ROOT`、`COMFY_HOST`、`COMFY_PORT`、`CUDA_VISIBLE_DEVICES`。

---

## 4. Hugging Face 模型卡（MOSS-Image）全文要点

### 4.1 简介

MOSS-Image 是面向**高保真图像生成与编辑**的 5B DiT 模型，使用 Qwen3.5-9B 作为文本编码器、FLUX.2 VAE 作为解码器。支持：

- 文生图；
- 指令式图像编辑；
- 布局/文字控制；
- 多风格 LoRA。

### 4.2 推理建议（模型卡）

| 项目 | 建议 |
|---|---|
| 精度 | bf16 |
| 步数 | 50（质量）；25（快速） |
| CFG | 3.0（质量）；2.5（快速） |
| 采样器 | euler / er_sde |
| 分辨率 | 1–2MP，16 的倍数 |
| 文本编码器 | Qwen3.5-9B |
| VAE | FLUX.2 VAE |
| 显存 | bf16 全套约 20GB+；16GB 需卸载/量化 |

### 4.3 量化说明

- `int8_convrot`：int8 量化 + convrot 旋转，需要硬件/库支持 int8 matmul；
- `w4a8`：4bit 权重、8bit 激活，主要用于文本编码器，进一步省显存；
- 量化版不是所有 GPU 都能跑；AMD gfx1030 的 int8 限制见 `09`；
- 先用 bf16 确认质量和流程，再考虑量化。

### 4.4 局限

- 文字渲染不是 100% 准确，复杂排版需要 layout + 多次采样；
- 手部/脚部/细长物体仍可能出错；
- 高分辨率（>2MP）是外推，可能出现重复结构；
- 提示词中的否定句可能被忽略；
- 不生成音频。

---

## 5. MOSS-Image USERGUIDE 全文要点

### 5.1 安装

```text
git clone https://github.com/OpenMOSS/MOSS-Image.git
cd MOSS-Image
pip install -r requirements.txt
```

ComfyUI 用户不需要装 Python 包；直接用 ComfyUI 原生节点。

### 5.2 快速推理（Diffusers/原生）

官方示例的核心参数：

```python
pipe(
    prompt=prompt,
    num_inference_steps=50,
    guidance_scale=3.0,
    width=1024,
    height=1024,
    generator=torch.Generator(device="cuda").manual_seed(seed),
)
```

- `guidance_scale` 对应 CFG；
- 宽高 16 的倍数；
- bf16 + CUDA（AMD 上用 ROCm 的 `cuda` 兼容层）。

### 5.3 提示词写法

官方推荐“电影式描述”：

```text
A young woman in a yellow raincoat stands in a neon-lit alley at night,
rain droplets on her face, shallow depth of field, 35mm lens,
cinematic lighting, muted teal and orange palette, highly detailed.
```

不要：

```text
woman, rain, neon, best quality, 8k, masterpiece
```

原因：Qwen3.5-9B 对完整句子理解更好；关键词堆叠会丢失空间关系。

### 5.4 文字渲染

- 要显示的文字用引号：
  ```text
  a vintage poster with the words "GRAND OPENING" in bold red letters
  ```
- 文字越长，越容易错；建议短词/短句；
- 精确位置用 layout，把文字放到 `text` 字段；
- 生成后检查拼写，必要时局部重绘。

### 5.5 图像编辑

- 输入图 + 指令：
  ```text
  Change the jacket to a black leather jacket, keep the face and background unchanged.
  ```
- 保持不动的部分要明确写出来；
- 需要局部修改时，提供 mask/box；
- 编辑强度过高会改变身份/背景，先从低 denoise 试。

### 5.6 批量与种子

- 固定 seed 可复现；
- 批量生成时每次 seed+1；
- 同一提示词不同 seed 用于挑构图；
- 固定 seed 后微调提示词，便于比较。

### 5.7 训练/LoRA（官方仓库）

官方仓库提供训练脚本/LoRA 说明；ComfyUI 用户只需把训练好的 `.safetensors` 放到 `models/loras`，用 `LoraLoaderModelOnly` 加载。

注意：

- LoRA 有底模版本（base/sft）之分，混用会掉质量；
- 多个 LoRA 叠加时总权重不要过高（建议单个 0.3–0.8，总和不建议 >2.0）；
- 滑块 LoRA（age/weight/breast 等）用负值/0/正值控制方向，按模型卡说明使用。

---

## 6. 官方模板与本机工作流的差异

| 项目 | 官方模板 | 本机 `快速出图.json` |
|---|---|---|
| 扩散模型 | `moss_image_sft_int8_convrot`（模板默认；gfx1030 换成 `moss_image_sft_bf16`） | `moss_image_base_bf16` |
| 文本编码器 | `qwen3.5_9b_w4a8_gptq`（T2I/Edit）或 `qwen3.5_9b_int8_convrot`（Color/Depth） | `moss/qwen3.5_9b_int8_convrot` |
| VAE | `flux2-vae_small` | `flux2-vae`（全量） |
| 步数/CFG | 25 / 2.5 | 主 KSampler 12 / 1（加速 LoRA 链路）；旁路 50 / 3.5 |
| 采样器 | `er_sde` | `euler` / `simple` |
| shift | 5 | 5 |
| SLG | 层 22 | `SkipLayerGuidanceDiTSimple` |
| 布局 | 官方 `Create Bounding Boxes` + `MOSS-Image Layout Prompt` | `LCBoundingBoxes` + `LCMOSSLayoutPrompt` |
| 编辑 | 官方 `MOSS-Image: Image Edit`（SFT + edit LoRA） | `LCMOSSBoxEdit` 私有节点 → 已换 `ImagePass`（非完整 Edit） |
| LoRA | 按模板（Edit/Control 专用） | 17 个节点，8 个启用（含 shipilka） |

> 本机工作流是“朋友给的 shipilka 专用流”，默认启用了 `moss base_copy.safetensors`（权重 0.9）和 8 步 DMD LoRA。用它出图时提示词必须包含 `shipilka`；否则改用官方模板或禁用该 LoRA。

---

## 7. 官方来源

1. ComfyUI 官方教程 · MOSS-Image：`https://docs.comfy.org/tutorials/image/moss-image/moss-image`
2. OpenMOSS/MOSS-Image：`https://github.com/OpenMOSS/MOSS-Image`
3. OpenMOSS ComfyUI 说明：`https://github.com/OpenMOSS/MOSS-Image/blob/main/comfyui/README.md`
4. Comfy-Org 权重库：`https://huggingface.co/Comfy-Org/MOSS-Image`
5. MOSS-Image 模型卡：`https://huggingface.co/OpenMOSS/MOSS-Image`
6. MOSS-Image USERGUIDE：`https://github.com/OpenMOSS/MOSS-Image/blob/main/USERGUIDE.md`
7. ComfyUI 工作流模板：`https://github.com/Comfy-Org/workflow_templates`
8. `Create Bounding Boxes` 节点文档：`https://docs.comfy.org/built-in-nodes/CreateBoundingBoxes`
9. `MOSS-Image Layout Prompt` 节点文档：`https://docs.comfy.org/built-in-nodes/MOSSImageLayoutPrompt`
10. `SkipLayerGuidanceDiTSimple` 节点文档：`https://docs.comfy.org/built-in-nodes/SkipLayerGuidanceDiTSimple`
11. `ModelSamplingAuraFlow` 节点文档：`https://docs.comfy.org/built-in-nodes/ModelSamplingAuraFlow`
12. MoGe 3 几何估计权重：`https://huggingface.co/Comfy-Org/MoGe`
13. OpenMOSS Prompt Enhancer skill：`https://github.com/OpenMOSS/MOSS-Image/tree/main/skills/moss-image-prompt-enhancer`

> 显存不足时的 GGUF Q4 方案、实测参数和 LoRA 限制，见 `13-moss-gguf.md`。
