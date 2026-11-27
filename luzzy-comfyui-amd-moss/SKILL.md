---
name: luzzy-comfyui-amd-moss
description: ComfyUI 在 AMD Radeon（RX 6800 XT / gfx1030）Windows 上的部署、运维与 MOSS-Image 出图知识库：ROCm 10.x、Python venv、ComfyUI 0.44–0.46、MOSS-Image 5B（SFT/Base）、文生图/布局/图像编辑/色彩深度控制、Prompt Enhancer、API 与排障。用户提到 ComfyUI、AMD 本地绘图、MOSS-Image、gfx1030、ROCm、LCMOSS 或要在本机生成/修改图片时必须使用。Use when the user mentions ComfyUI on AMD, MOSS-Image, ROCm, gfx1030, RX 6800 XT, local image generation, or ComfyUI workflows.
---

# ComfyUI × AMD × MOSS-Image 知识库

## 前置条件

| 依赖 | 必需性 | 检查方式 | 缺失时的可观察症状 |
|---|---|---|---|
| ComfyUI 0.42+（Edit/Color & Depth 需 0.43+） | 必需 | `<COMFYUI_ROOT>/main.py` 存在，`/system_stats` 返回版本 | 无 MOSS 节点、节点全红、`/object_info` 无 `MOSSImageLayoutPrompt` |
| Python 3.13/3.12 + torch ROCm 10.x（`device-gfx1030`） | 必需 | `<PYTHON_EXE> -c "import torch; print(torch.__version__, torch.version.hip, torch.cuda.is_available())"` | `2.9.1+rocm7.2.1` 或 `cuda False`，`import torch` 退出码 `0xC0000005` |
| 扩散模型 `moss_image_base_bf16.safetensors` | 必需（T2I） | `models/diffusion_models/` 中存在 | UNETLoader 下拉框找不到该文件 |
| 文本编码器 `text_encoders/moss/qwen3.5_9b_int8_convrot.safetensors` | 必需 | 文件存在且 CLIPLoader type=`moss_image` | CLIPLoader 报路径不存在或类型错误 |
| VAE `vae/flux2-vae.safetensors`（官方模板为 `flux2-vae_small`） | 必需 | 文件存在 | VAELoader 下拉框缺失 |
| Comfyroll、KJNodes、rgthree、LC123 | 本地工作流必需 | `/object_info` 有 `CR Prompt Text`、`JoinStringMulti`、`LCMOSSLayoutPrompt`、`LCBoundingBoxes` | 节点红色、提示缺节点 |
| SFT 检查点 + edit LoRA + control LoRA + MoGe 3 | 仅 Edit/Color & Depth | 见 `references/03-model-node-mapping.md` §8 | 对应模板加载后报模型缺失 |
| 7-Zip / 解压工具 | 安装时必需 | 命令行可调用 | 便携包或节点压缩包无法解压 |

依赖的安装命令、版本对应与故障表现见 `references/07-official-comfyui-installation.md`；本机已验证组合见 `references/06-deployment-record.md`。获取方式：ComfyUI 用官方便携包或 `git clone`（`references/07` §2–§3）；Python/torch 用 `references/06` 的 venv 与 `torch[device-gfx1030]` 命令；模型从 `Comfy-Org/MOSS-Image` 下载（`references/08` §1.2）；自定义节点用 ComfyUI-Manager 或 `git clone`（`references/10`）；7-Zip 用 `winget install 7zip.7zip`。

## 0. 路径约定（先读这一节）

本技能面向**可迁移**环境，所有文档和脚本都不写死盘符、用户名或绝对路径。执行时按下面的占位符定位：

| 占位符 | 含义 | 如何定位 |
|---|---|---|
| `<SKILL_ROOT>` | 本技能目录 | 当前 `SKILL.md` 所在目录 |
| `<COMFYUI_ROOT>` | ComfyUI 根目录（含 `main.py`、`models/`、`custom_nodes/`） | 在当前工作区搜索 `ComfyUI/main.py` 或 `main.py` + `models/`；优先使用用户指定的 ComfyUI 目录 |
| `<PORTABLE_ROOT>` | 便携包根目录（含 `ComfyUI/` 与 `python_embeded/`） | `<COMFYUI_ROOT>` 的父目录 |
| `<PROJECT_ROOT>` | 本项目的部署根目录（含 `venv/`、`docs/`、`workflows/`） | 由用户指定；通常是 `<PORTABLE_ROOT>` 的父目录 |
| `<STAGING_DIR>` | 用户临时放置模型/工作流的目录 | 由用户指定，不要假设盘符 |
| `<PYTHON_EXE>` | 实际运行 ComfyUI 的 Python | 优先 `<PROJECT_ROOT>/venv/Scripts/python.exe`；其次便携包的 `python_embeded/python.exe`，但必须先验证 torch 后端 |
| `<SEVEN_ZIP>` | 7-Zip 可执行文件 | 由用户环境提供；找不到时用系统解压工具 |

**硬规则：文档、脚本、示例、命令里禁止出现盘符开头的路径，以及 macOS/Linux 用户主目录的绝对路径。** 迁移项目时只改占位符映射，不改知识内容。

> **版本边界（2026-11）**：本机基线是 ComfyUI v0.44.0 + torch 2.13.0+rocm10.1.0；官方当前稳定线已到 ComfyUI 0.46.x + ROCm 10.2.0。MOSS-Image 文生图模板要求 ≥0.42.0，Edit 与 Color/Depth 模板要求 ≥0.43.0。升级前用 `python main.py --help` 对照本地 `comfy/cli_args.py`，不要照抄旧教程里的 `--medvram`（0.44 和 0.46 都没有这个参数）。

---

## 1. 这个技能解决什么

它把“AMD 显卡在 Windows 上跑 ComfyUI + MOSS-Image”的完整经验固化下来，覆盖：

- 官方 ComfyUI 便携包、手动安装、venv、ROCm 10.x、`device-gfx1030`；
- MOSS-Image 5B 的模型、文本编码器、VAE、LoRA、采样参数、layout；
- MOSS-Image 官方高级工作流：SFT/Base 双检查点、Layout-Guided T2I（`Create Bounding Boxes` + `MOSS-Image Layout Prompt`）、Image Edit（edit LoRA）、Color & Depth Control（MoGe 3 + control LoRA）、Prompt Enhancer；
- ComfyUI 的模型目录、自定义节点、工作流 JSON、API 出图；
- 典型故障：ROCm 7.2.1 崩溃、hipBLASLt 缺 int8 kernel、节点缺失、OOM、模型路径不匹配；
- 显存不够时的 GGUF Q4 路线（实测可用，但 LoRA 需注意兼容性）；
- 从“用户描述需求”到“Agent 操作 ComfyUI、取图、迭代”的协作流程。

适用硬件：AMD Radeon RX 6000/7000/9000（重点 RX 6800 XT / gfx1030 / RDNA2），Windows 10/11。其他 AMD 卡可按同一流程调整 `device-gfx*` 与性能预期。

---

## 2. 先判断：这套环境能不能直接用

按顺序检查，不要直接开始生成：

1. **找 `<COMFYUI_ROOT>`**：确认存在 `main.py`、`models/diffusion_models`、`custom_nodes`。
2. **确认 Python/torch**：
   ```text
   <PYTHON_EXE> -c "import torch; print(torch.__version__); print(getattr(torch.version,'hip',None)); print(torch.cuda.is_available()); print(torch.cuda.get_device_name(0))"
   ```
   期望：`2.13.0+rocm10.x`、`hip` 非空、`True`、`AMD Radeon RX 6800 XT`。
   - 如果是 `2.9.1+rocm7.2.1`：**官方 AMD 便携包自带的 ROCm 7.2.1 在 gfx1030 上会 `0xC0000005` 崩溃，不要用它的 `python_embeded`**。按 `references/01` 重建 venv + ROCm 10.x。
3. **确认模型**：`moss_image_base_bf16.safetensors`、`text_encoders/moss/qwen3.5_9b_int8_convrot.safetensors`、`vae/flux2-vae.safetensors` 是否存在。
4. **确认节点**：`custom_nodes` 下是否有 Comfyroll、KJNodes、rgthree、LC123；用 `/object_info` 检查 `LCMOSSLayoutPrompt`、`LCBoundingBoxes`、`CR Prompt Text`、`JoinStringMulti` 等。
5. **启动服务**：优先 `start_comfyui.bat` 或 `<PYTHON_EXE> -s ComfyUI/main.py --windows-standalone-build --use-pytorch-cross-attention`；等到日志出现 `To see the GUI go to: http://127.0.0.1:8188`。

任何一步不通过，先读 `references/04-validation-troubleshooting.md`，不要靠猜。

---

## 3. 十一条硬规则（踩过的坑）

1. **官方 AMD 便携包不等于 gfx1030 可用**：v0.44.0 便携包内置 torch 2.9.1+rocm7.2.1，RX 6800 XT 上 `import torch` 直接崩溃。必须用 ROCm 10.x + `device-gfx1030` 的 venv。
2. **int8_convrot 扩散模型在 gfx1030 上不可用**：hipBLASLt 缺 `TensileLibrary_lazy_gfx1030.dat` / `Kernels.so-000-gfx1030.hsaco`，KSampler 必报 `HIPBLAS_STATUS_INVALID_VALUE`。换 **bf16** 扩散模型；不要浪费时间试 `TORCH_BLAS_PREFER_HIPBLASLT=0`、`preferred_blas_library` 或 `torch.mm` int8。
3. **MOSS 的 CLIPLoader 类型必须是 `moss_image`**；文本编码器路径保留 `moss/` 子目录（工作流值通常是 `moss/qwen3.5_9b_int8_convrot.safetensors`）。
4. **分辨率宽高必须是 16 的倍数**；推荐 1–2MP，0.25MP 可跑，4MP 是外推上限。超过 2MP 用“生成→放大→VAEEncode→二次采样（denoise≈0.6）”，不要直接开 8K。
5. **MOSS 采样基线**：模板 25 步、CFG 2.5、`er_sde`；Base 官方 50 步、CFG 3、`euler`；SLG 官方层 22。短提示词可把 CFG 提到 3–6。**SFT 检查点是模板默认值，排版/指令跟随更好；Base 没做后训练/CFG 蒸馏，适合社区 LoRA。** 官方模板用 `flux2-vae_small.safetensors`，本机可用 `flux2-vae.safetensors`，文件名不要混用。
6. **`LCMOSSBoxEdit` 不是公开节点**：LC123 v1.55.4 及历史里都没有，属于私有/本地节点。标准工作流里可用核心 `ImagePass` 直通替代；`Fast Groups Bypasser (rgthree)` 是**前端虚拟节点**，不会出现在 `/object_info`，不要误判为缺失。
7. **ComfyUI API 只接受 API 格式 JSON**：UI 工作流 JSON（`nodes`/`links`）不能直接 POST 到 `/prompt`；要按 `references/11` 的 API 示例构造，或先用前端 `graphToPrompt` 转成 API 格式。
8. **16GB 显存要留余量**：bf16 模型约 9.47GB + int8 文本编码器约 9.08GB，靠 ComfyUI 异步卸载；关掉浏览器大页面、Unity、录屏。OOM 先降分辨率/步数，再考虑 `--reserve-vram`。
9. **`moss base_copy.safetensors` 是 shipilka 专用 LoRA**，提示词必须包含 `shipilka`；否则不要启用它。
10. **路径要可迁移**：模型用 `ComfyUI/models/...` 相对路径；工作流里用 `moss/xxx` 子目录；脚本用 `--comfy-root` / `--base-url` 参数，不写死盘符。
11. **官方高级工作流不要用旧自定义节点思路硬套**：Layout 用核心 `Create Bounding Boxes` + `MOSS-Image Layout Prompt`（`width`/`height` 必须等于生成尺寸，框输出为画布中心原点、`yxyx`），Edit 用 SFT + `moss_image_edit_lora_rank_64_bf16.safetensors` 且两个文本编码节点都保持 `edit_format=Moss-Image-Edit`、CFG 4.0，Color/Depth 必须先接 `moss_image_color_depth_control.safetensors` LoRA 再进控制节点；三者都要求 ComfyUI ≥0.43.0。细节见 `references/08` §2.6–§2.13。

> 如果日志是 `hipErrorLaunchFailure` / `Memory access fault`（不是 Python OOM），不要只降分辨率：先读 `references/14-gfx1030-stability.md`。启动加 `--reserve-vram 1.5 --disable-pinned-memory`；**不要加 `--medvram`，ComfyUI 0.44 没有这个参数**。

---

## 4. 标准操作流程（Agent 代用户操作）

### 4.1 用户只描述需求时

1. 把需求拆成：主体、风格、构图/镜头、比例、分辨率、数量、文字、参考图、禁止项。
2. 选择模型：默认 `moss_image_base_bf16`；需要更强排版可用 SFT bf16（若已安装）。
3. 选择 LoRA：默认启用工作流中的 8 个；需要特定风格再启用对应 LoRA。没有的 LoRA 不要伪造，直接告诉用户缺文件。
4. 选参数：默认 512×512 或 1MP、12–25 步、CFG 2.5–3、Euler/simple；需要文字/排版时参考 `references/02`。
5. 构造 API JSON（参考 `references/11`），POST `/prompt`，轮询 `/history/{prompt_id}`。
6. 从 `/view` 或 `ComfyUI/output` 取图，**用 Read 工具实际看图**，再向用户汇报。
7. 用户反馈后，只改必要参数（seed/提示词/LoRA 权重/分辨率），保留可复现记录。

### 4.2 服务没启动时

```text
cd <PORTABLE_ROOT>
<PYTHON_EXE> -s ComfyUI/main.py --windows-standalone-build --use-pytorch-cross-attention --preview-method auto --reserve-vram 1.5 --disable-pinned-memory
```

或双击 `<PROJECT_ROOT>/start_comfyui.bat`。等到 `To see the GUI go to` 再提交任务。

### 4.3 用户要拖工作流时

- 可运行副本在 `<PROJECT_ROOT>/workflows/`，并已复制到 `<COMFYUI_ROOT>/user/default/workflows/`。
- 原版备份在 `<PROJECT_ROOT>/workflows/original/`。
- 当前副本把 `LCMOSSBoxEdit` 替换为 `ImagePass`，`UNETLoader` 指向 bf16；如果用户需要原始 box-edit，向用户要私有节点包。

### 4.4 用户要编辑、排版或控姿势时

先按需求选官方模板，不要拿文生图工作流硬套：

| 需求 | 官方模板 | 最低版本 | 额外模型 | 关键参数 |
|---|---|---|---|---|
| 指定每个元素/文字的位置 | `MOSS-Image: Layout-Guided Text to Image` 或 Base 版 | 0.42.0 | 无（用核心节点） | `Create Bounding Boxes` → `MOSS-Image Layout Prompt`；`width`/`height` 与生成尺寸一致；背景框先画、前景后画；文字框标 `text`；`character_boxes` 填人物框编号 |
| 改一张照片的颜色/材质/服装/背景 | `MOSS-Image: Image Edit` | 0.43.0 | `moss_image_edit_lora_rank_64_bf16.safetensors`（297MB） | SFT 检查点；两个编码节点 `edit_format=Moss-Image-Edit`；CFG 4.0；输入缩到 1.0MP 保持比例；最多 4 个 reference |
| 换姿势/风格但锁住几何 | `MOSS-Image: Color & Depth Control` | 0.43.0 | `moss_image_color_depth_control.safetensors`（313MB）+ `moge_3_vitg_fp16.safetensors`（2.50GB） | control LoRA 接在控制节点前；`Render MoGe Geometry` 默认 mask，改 `depth` 可锁脸/肩/背景；`end_percent` 0.6–1.0 |

操作要点：

1. 官方模板都放在 Template Library，按名称搜索；四个 T2I 模板在 Subgraph 里，先打开子图再改 loader/采样器。
2. 模型文件按 `references/08` §1.2 和 §2.13 放置；官方模板默认 int8 检查点，gfx1030 必须换成 bf16 检查点。
3. 布局模板默认关闭 Prompt Enhancer，避免改写后的 caption 丢框；需要增强时先在 `Preview Any` 检查实际 caption。
4. 编辑/控图模板的输入图会被缩放到约 1.0MP；不要用 4K 原图直接喂。
5. 需要 API 调用时，先在前端把模板导出为 API 格式；Subgraph 会展开成普通节点，节点 ID 以导出结果为准。

---

## 5. 快速排错

| 现象 | 根因 | 处理 |
|---|---|---|
| `import torch` 崩溃 `0xC0000005` | 便携包 ROCm 7.2.1 不支持 gfx1030 | 用 venv + ROCm 10.x（`references/01`） |
| KSampler `HIPBLAS_STATUS_INVALID_VALUE` / `TensileLibrary_lazy_gfx1030.dat` | hipBLASLt 缺 gfx1030 int8 kernel | 换 bf16 模型；不要用 int8_convrot |
| `Torch not compiled with CUDA enabled` | 装了 CPU 版 torch | 重装 `torch[device-gfx1030]==2.13.0+rocm10.x` |
| `CLIPLoader` 找不到 `moss/...` | 文本编码器放错目录 | 放到 `models/text_encoders/moss/` |
| 工作流红节点 `LCMOSSBoxEdit` | 私有节点缺失 | 用 `ImagePass` 替代，或向用户要节点包 |
| `Fast Groups Bypasser` 在 `/object_info` 里没有 | 前端虚拟节点 | 正常；rgthree JS 加载即可 |
| OOM | 分辨率/批量太大或显存被占 | 降 512×512、步数、batch；关其他 GPU 程序 |
| 工作流节点全红 | ComfyUI 版本太旧 | 升级到 ≥0.42.0（MOSS T2I）/≥0.43.0（edit） |
| 输出没声音/文字 | 未加载对应 VAE / layout | 检查 `flux2-vae`；MOSS 本身无音频；文字用 layout/caption |
| Layout 框错位/文字没渲染 | `MOSS-Image Layout Prompt` 的宽高与生成尺寸不一致；文字框没标 `text` | 宽高改成实际生成尺寸；在 `Create Bounding Boxes` 里把文字框类型设为 text |
| Edit 后脸/构图漂移，或多出配饰 | `edit_format` 不是 `Moss-Image-Edit`，或 CFG < 4.0 | 两个编码节点都设 `Moss-Image-Edit`；CFG 保持 4.0 |
| Color & Depth 完全没效果 | control LoRA 没接在控制节点前，或 MoGe 模型缺失 | 先接 `moss_image_color_depth_control` LoRA，再接控制节点；补 `moge_3_vitg_fp16` |
| 模板库找不到 MOSS 模板 | ComfyUI 版本低于模板要求 | T2I 升到 ≥0.42.0；Edit/Color & Depth 升到 ≥0.43.0 |
| API 400 `Prompt outputs failed validation` | 提交了 UI JSON 而非 API JSON | 按 `references/11` 构造 API 格式 |

---

## 6. 参考文档索引

按需读取，不要一次全部塞进上下文：

| 文件 | 内容 | 何时读 |
|---|---|---|
| `references/00-quickstart.md` | 目录结构、启动、模型位置、工作流 | 第一次接手 |
| `references/01-amd-comfyui-deployment.md` | AMD 路线、ROCm/系统/驱动、性能与坑 | 部署/换卡/升级 |
| `references/02-moss-image-model-workflows.md` | MOSS 模型、参数、LoRA、两个工作流 | 调 MOSS/改工作流 |
| `references/03-model-node-mapping.md` | 文件→目录映射、缺失 LoRA、节点清单 | 放模型/装节点 |
| `references/04-validation-troubleshooting.md` | 启动验证、OOM、节点/模型/API 排错 | 出问题时 |
| `references/05-sources.md` | 全部来源与链接 | 核对事实 |
| `references/06-deployment-record.md` | 本机真实部署记录、报错原文、冒烟测试 | 复盘/迁移 |
| `references/07-official-comfyui-installation.md` | 官方便携版、手动安装、更新、桌面版、troubleshooting 全文 | 按官方流程重装/升级 |
| `references/08-official-moss-image.md` | 官方 MOSS 教程、OpenMOSS README、HF README、USERGUIDE 全文；SFT/Base、Layout、Edit、Color & Depth、Prompt Enhancer、>2MP 放大 | 查 MOSS 官方参数/文件/高级工作流 |
| `references/09-official-rocm-amd.md` | HIP SDK 表、ROCm 10.2 矩阵、AMD PyTorch、社区路线 | 判断显卡/驱动/ROCm 支持 |
| `references/10-custom-nodes.md` | Comfyroll/KJNodes/rgthree/LC123、私有节点处理 | 装节点/修红节点 |
| `references/11-api-and-operations.md` | ComfyUI API 端点、API 工作流示例、批量/取图/汇报 | Agent 代操作 |
| `references/12-faq-glossary.md` | 术语表、FAQ、迁移检查表 | 快速解释/交接 |
| `references/13-moss-gguf.md` | MOSS GGUF Q4 安装、实测参数、LoRA 限制 | 显存不够/想换量化 |
| `references/14-gfx1030-stability.md` | `hipErrorLaunchFailure`、Issue #11781、有效/无效启动参数、W4A8 事实边界 | GPU 崩溃/稳定性 |

`scripts/`：

- `verify_environment.py`：检查 torch/ROCm/GPU、模型、节点、服务；
- `moss_api_generate.py`：最小 MOSS API 出图脚本；
- `check_workflow_nodes.py`：检查 UI 工作流节点是否齐全。

---

## 7. 交付与验收

每次代用户出图，至少报告：

1. 使用的模型/LoRA/分辨率/步数/CFG/seed；
2. 输出文件相对路径（`ComfyUI/output/...`）；
3. 如果用了高级工作流，额外报告：工作流类型（T2I/Layout/Edit/Color & Depth）、检查点（SFT/Base）、布局框数量或参考图数量、`edit_format`/`end_percent` 等关键设置；
4. 失败时的完整错误（`execution_error` 的 `exception_type` + `exception_message`）；
5. 是否触碰了已知限制（int8、私有节点、缺失 LoRA）。

验收顺序：

- 环境：`torch.cuda.is_available() == True`、设备名正确；
- 服务：`/system_stats` 返回设备与版本；
- 节点：`/object_info` 含所需类型；
- 工作流：连线 0 错误、模型/LoRA 文件存在；
- 出图：状态 `success`，图片可读且内容与提示词一致。
