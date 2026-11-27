# 03 · 文件映射与安装清单

## 1. 源文件（<STAGING_DIR>）

| 源路径 | 大小 | 说明 |
|---|---|---|
| `moss_image_base_int8_convrot.safetensors\moss_image_base_int8_convrot.safetensors` | 5.04GB | 注意：外层是**同名文件夹**，真正模型在里层 |
| `moss\qwen3.5_9b_int8_convrot.safetensors` | 9.08GB | Qwen3.5-9B 文本编码器 |
| `flux2-vae.safetensors` | 320.64MB | FLUX.2 VAE |
| `BunnySlop_MOSS.safetensors` | 123.04MB | LoRA |
| `ChenbinStyleAnimaKrea2_v10MossImage.safetensors` | 596.08MB | LoRA |
| `cunnyfunky_moss_v1_lokr.safetensors` | 138.46MB | LoRA |
| `kzmynon-moss-v1_comfyui.safetensors` | 141.81MB | LoRA |
| `lodestones-8-steps-dmd2-lora.safetensors` | 1134.09MB | LoRA（8 步加速） |
| `moss base_copy.safetensors` | 138.43MB | shipilka LoRA；提示词要加 `shipilka` |
| `moss_age_silder_rank2.safetensors` | 8.94MB | 年龄滑块 LoRA |
| `moss_anima_pure_text_slider_rank16.safetensors` | 70.95MB | 画风滑块 LoRA |
| `快速出图.json` | 62.30KB | 工作流 |
| `精修.json` | 66.85KB | 工作流 |

## 2. 目标位置（ComfyUI\models）

| 源 | 目标 |
|---|---|
| `...\moss_image_base_int8_convrot.safetensors`（里层文件） | `ComfyUI\models\diffusion_models\moss_image_base_int8_convrot.safetensors` |
| `moss\qwen3.5_9b_int8_convrot.safetensors` | `ComfyUI\models\text_encoders\moss\qwen3.5_9b_int8_convrot.safetensors` |
| `flux2-vae.safetensors` | `ComfyUI\models\vae\flux2-vae.safetensors` |
| 8 个启用 LoRA | `ComfyUI\models\loras\`（保持原文件名） |
| `快速出图.json`、`精修.json` | `ComfyUI\user\default\workflows\`，同时备份到 `<PROJECT_ROOT>\workflows\` |

> **为什么文本编码器要保留 `moss\` 子目录**：工作流里 `CLIPLoader` 的值是 `moss\qwen3.5_9b_int8_convrot.safetensors`。ComfyUI 支持 `text_encoders` 下的子目录，保留即可直接匹配。

## 3. 9 个缺失的可选 LoRA（默认被绕过，不影响出图）

如果以后拿到文件，按工作流里的路径放：

| 目标路径 | 强度 |
|---|---|
| `ComfyUI\models\loras\moss\[MOSS] ningenmame (にんげんまめ) style\ningen_mame_moss_base_v2.safetensors` | 0.7 |
| `ComfyUI\models\loras\moss\Anireal  MOSS Image 的动漫写实风格\anireal_moss_lora_v1.safetensors` | 0.5 |
| `ComfyUI\models\loras\moss\Silvana Style Lora\silvana-s-style-moss-image-sft-epoch-07.safetensors` | 0.7 |
| `ComfyUI\models\loras\moss\鬼针草\ChenbinStyleAnimaKrea2_v10MossImage.safetensors` | 0.4 |
| `ComfyUI\models\loras\moss\赛璐珞动画艺术风格\style-moss-image-base-epoch-10.safetensors` | 0.5 |
| `ComfyUI\models\loras\moss\胸部尺寸滑块-3 5\breast_size_slider-moss-alpha.safetensors` | 1.0 |
| `ComfyUI\models\loras\moss\艺术家：しおん  shionnn_k style [Moss]\@style_shionnnk-000850.safetensors` | 0.2 |
| `ComfyUI\models\loras\moss\重量滑块-3  3\weight_slider_moss_v5_100.safetensors` | 1.0 |
| `ComfyUI\models\loras\MOSS-HOCF_000001925.safetensors` | 0.7 |

> 注意：工作流里这些节点的 `mode=4`（绕过），所以 ComfyUI 不会去加载它们；需要用时把节点 mode 改回 0，并确保文件存在。

## 4. 自定义节点清单

| 节点包 | 仓库 | 用途 |
|---|---|---|
| ComfyUI-Manager | `Comfy-Org/ComfyUI-Manager` | 后续安装/更新节点 |
| ComfyUI_Comfyroll_CustomNodes | `Suzie1/ComfyUI_Comfyroll_CustomNodes` | `CR Prompt Text` |
| ComfyUI-KJNodes | `kijai/ComfyUI-KJNodes` | `JoinStringMulti` |
| rgthree-comfy | `rgthree/rgthree-comfy` | `Fast Groups Bypasser (rgthree)` |
| ComfyUI_LC123_nodes | `lonecatone23/ComfyUI_LC123_nodes` | `LCMOSSLayoutPrompt`、`LCMOSSBoxEdit`、`LCBoundingBoxes`、`LCBatchImageComparer` |
| ComfyUI-INT8-Fast-ROCM | `patientx/ComfyUI-INT8-Fast-ROCM` | AMD INT8 推理加速（可选，先装后测） |

## 5. 安装步骤（脚本化）

1. 解压 ComfyUI AMD 便携包到 `<PROJECT_ROOT>\app`。
2. 运行 `scripts\01_install_models.ps1`：把上面 12 个文件复制/移动到 `ComfyUI\models` 对应目录。
3. 运行 `scripts\02_install_nodes.ps1`：解压节点 zip 到 `ComfyUI\custom_nodes`，并用便携包 Python 安装各自 `requirements.txt`。
4. 复制工作流到 `ComfyUI\user\default\workflows`。
5. 双击 `start_comfyui.bat` 启动。
6. 按 `docs\04-验证与故障排查.md` 验证。

## 6. 磁盘占用估算

| 项目 | 大小 |
|---|---|
| ComfyUI AMD 便携包（解压后） | 约 4–6GB |
| MOSS base int8 | 5.04GB |
| Qwen3.5-9B int8 | 9.08GB |
| VAE | 0.32GB |
| 8 个 LoRA | 约 2.35GB |
| **合计** | **约 21–24GB** |

D 盘当前剩余约 560GB，充足。

## 7. 本机实际使用（bf16）

- 新增 `moss_image_base_bf16.safetensors`（9.47GB）到 `diffusion_models`；工作流的 `UNETLoader` 已切到它。
- `moss_image_base_int8_convrot.safetensors` 保留但不使用；原因见 [06-deployment-record.md](06-deployment-record.md)。
- `ComfyUI-INT8-Fast-ROCM` 已重命名为 `.disabled`（缺 triton，导入失败）。
- `LCMOSSBoxEdit` 已替换为 `ImagePass`；原版工作流备份在 `workflows\original\`。
- 冒烟测试输出：`ComfyUI\output\moss_bf16_smoke_00001_.png`。

## 8. 官方高级工作流新增文件（可选）

想跑官方 Layout / Image Edit / Color & Depth 模板时，再补这些文件（未下载不影响现有 T2I）：

| 文件 | 目标目录 | 大小 | 用途 |
|---|---|---|---|
| `moss_image_sft_bf16.safetensors` | `ComfyUI\models\diffusion_models\` | 约 9.47GB | SFT 检查点；Edit / Color & Depth 的底模 |
| `moss_image_edit_lora_rank_64_bf16.safetensors` | `ComfyUI\models\loras\` | 297MB | Image Edit 专用 LoRA |
| `moss_image_color_depth_control.safetensors` | `ComfyUI\models\loras\` | 313MB | Color & Depth 控制适配器，强度 1.0 |
| `moge_3_vitg_fp16.safetensors` | `ComfyUI\models\geometry_estimation\` | 2.50GB | MoGe 3 几何估计 |
| `flux2-vae_small.safetensors` | `ComfyUI\models\vae\` | 约 0.1–0.3GB | 官方模板默认小 VAE（本机现有全量 `flux2-vae` 可继续用） |
| `qwen3.5_9b_w4a8_gptq.safetensors` | `ComfyUI\models\text_encoders\` | 约 5–6GB | 官方 T2I/Edit 模板默认文本编码器（本机 int8 已验证，w4a8 未验证） |

> 这些文件都是可选的；没有对应文件时不要假装能跑 Edit/Control。先按 `08-official-moss-image.md` §2.13 的模板表核对，再下载。
