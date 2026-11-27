# 12 · 术语表 / FAQ / 迁移检查表

---

## 1. 术语表

| 术语 | 解释 |
|---|---|
| **AMD Radeon** | AMD 的消费级显卡品牌；本机 RX 6800 XT。 |
| **RDNA 2** | AMD GPU 架构代际；RX 6000 系列；gfx1030/1031/1032/1034。 |
| **gfx1030** | RX 6800/6800 XT/6900 XT/6950 XT 的 LLVM target 名。ROCm/HIP 用它选择 kernel。 |
| **ROCm** | AMD 的开源 GPU 计算平台（驱动、编译器、数学库、框架支持）。 |
| **HIP** | AMD 的 GPU 编程接口，类似 CUDA；HIP SDK 是开发工具包。 |
| **hipBLASLt** | HIP 的轻量级矩阵乘库（类似 cuBLASLt）；int8 加速依赖它的 kernel。 |
| **rocBLAS** | ROCm 的基础 BLAS 库；与 hipBLASLt 互补。 |
| **Tensile** | rocBLAS/hipBLASLt 的 kernel 生成/组织系统；缺 `TensileLibrary_lazy_gfx1030.dat` 就会报错。 |
| **.hsaco** | AMD GPU 的预编译代码对象文件；缺 `Kernels.so-000-gfx1030.hsaco` 同样会失败。 |
| **TheRock** | AMD 的新 PyTorch/ROCm 构建体系；提供 `device-gfxXXXX` 多架构 wheel。 |
| **device-gfx1030** | PyTorch 的可选依赖，只安装 gfx1030 所需的 kernel。 |
| **bf16** | Brain Floating Point 16；MOSS 官方推荐精度；比 fp16 动态范围大，适合扩散模型。 |
| **fp16** | 半精度浮点；不是所有模型都适合，MOSS 不要强制 fp16。 |
| **int8** | 8bit 整数量化；需要 int8 matmul kernel；gfx1030 的 hipBLASLt 缺这类 kernel。 |
| **int8_convrot** | MOSS 的 int8 量化格式（带旋转/convrot）；省显存，但对库支持要求高。 |
| **w4a8** | 4bit 权重、8bit 激活的量化；主要用于文本编码器。 |
| **DiT** | Diffusion Transformer；MOSS-Image 是 5B DiT。 |
| **VAE** | Variational Autoencoder；把 latent 解码成像素。MOSS 用 FLUX.2 VAE。 |
| **CLIP** | 文本编码器；MOSS 用 Qwen3.5-9B，不是传统 CLIP。 |
| **CLIPLoader type=moss_image** | ComfyUI 中加载 MOSS 文本编码器的节点类型；type 必须选对。 |
| **LoRA** | Low-Rank Adaptation；小权重微调，放在 `models/loras`。 |
| **LoKr** | LoRA 的一种变体（Kronecker）；用法与 LoRA 类似。 |
| **DMD2** | 蒸馏加速方法；`lodestones-8-steps-dmd2-lora` 用于少步出图。 |
| **SLG** | Skip Layer Guidance；跳过 DiT 某些层，官方层 22。 |
| **shift** | 噪声日程偏移；MOSS 官方 5。 |
| **CFG** | Classifier-Free Guidance；越高越贴提示词，但过高会崩。 |
| **sampler** | 采样器（euler/er_sde/dpmpp 等）。 |
| **scheduler** | 噪声调度器（simple/normal/karras 等）。 |
| **latent** | 扩散模型的工作空间（压缩图像）；`EmptyLatentImage` 生成空 latent。 |
| **layout** | 布局条件；用框 + caption 控制每个区域。 |
| **bbox** | Bounding Box；`x/y/w/h` 归一化坐标。 |
| **caption** | 某个框/区域的描述文字。 |
| **LCMOSS** | LC123 节点包中面向 MOSS 的节点前缀（LayoutPrompt/BoxEdit 等）。 |
| **前端虚拟节点** | 只在前端 JS 注册、后端没有 class 的节点（如 Fast Groups Bypasser）。 |
| **API 格式** | `{id: {class_type, inputs}}`；`/prompt` 接受这种。 |
| **UI 格式** | `{nodes, links, groups}`；前端保存的格式。 |
| **OOM** | Out Of Memory；显存/内存不足。 |
| **HSA_OVERRIDE_GFX_VERSION** | 让 ROCm 把 GPU 当作另一个 gfx 版本的兼容开关；不能补缺失 kernel。 |
| **DirectML** | Windows 的 DirectX 12 计算后端；兼容广但比 ROCm 慢。 |
| **ZLUDA** | 把 CUDA 调用翻译到 AMD GPU 的兼容层。 |
| **WSL2** | Windows Subsystem for Linux 2；可透传 GPU，但 gfx1030 不稳定。 |
| **ComfyUI Manager** | 节点/模型管理器。 |
| **workflow** | 工作流；前端 JSON。 |
| **prompt_id** | 一次 API 任务的 ID；用于轮询历史。 |
| **client_id** | API 客户端标识；不是认证。 |

---

## 2. FAQ

### 2.1 RX 6800 XT 16GB 能跑 ComfyUI 吗？

能。本机已跑通：

- ComfyUI 0.44.0；
- torch 2.13.0+rocm10.1.0；
- MOSS-Image 5B bf16；
- 512×512 冒烟测试成功，1024×1024 可出图（较慢）。

限制：

- int8_convrot 扩散模型不可用（缺 gfx1030 int8 kernel）；
- 16GB 显存需要模型卸载；
- 高分辨率/大批量会 OOM。

### 2.2 A 卡能跑 AI 吗？有没有办法？

能。路线优先级：

1. **ROCm 10.x + PyTorch（Windows 原生）**——本机采用，性能最好；
2. comfyui-rocm 一键脚本——省事；
3. ZLUDA——兼容 CUDA 生态，但稳定性看版本；
4. DirectML——能跑但慢；
5. WSL2——不推荐 gfx1030；
6. CPU——仅调试。

### 2.3 为什么官方 AMD 便携包一启动就崩溃？

官方 v0.44.0 便携包内置 `torch 2.9.1+rocm7.2.1`，gfx1030 上 `import torch` 触发 `0xC0000005`。解决：用 venv + ROCm 10.1 + `device-gfx1030`，不要让便携包的 `python_embeded` 加载 torch。

### 2.4 为什么 int8 模型报 `TensileLibrary_lazy_gfx1030.dat`？

ROCm 10.0/10.1 的 hipBLASLt 没有 gfx1030 的 int8 kernel；运行时找不到 Tensile 库/`.hsaco`。这不是配置问题，换 bf16 扩散模型即可。文本编码器 int8 仍可用。

### 2.5 能不能只换一个环境变量让 int8 跑起来？

不能。已试：

- `TORCH_BLAS_PREFER_HIPBLASLT=0`；
- `torch.backends.cuda.preferred_blas_library("rocblas")`；
- `HSA_OVERRIDE_GFX_VERSION=10.3.0`；
- `torch.mm` int8。

都无效，因为缺的是预编译 kernel，不是调度策略。

### 2.6 16GB 显存够用吗？

- bf16 扩散模型 9.47GB + int8 文本编码器 9.08GB ≈ 18.5GB；
- ComfyUI 会分时加载/卸载，峰值可以压到 16GB 以内；
- 但同时开浏览器大页面、Unity、录屏就会 OOM；
- 建议 1024×1024、batch 1、关闭其他 GPU 程序；
- 需要更稳就上 24GB+ 显卡，或换更小模型。

### 2.7 为什么工作流里有 `LCMOSSBoxEdit` 红节点？

它是 LC123 的私有节点，公开仓库没有。用 `ImagePass` 替代可正常出图；需要完整框编辑就向作者要节点包，或用官方 Edit 模板。

### 2.8 为什么 `/object_info` 里没有 `Fast Groups Bypasser`？

它是前端虚拟节点，由 rgthree 的 JS 注册，后端没有 Python class。前端能显示就正常；API 不需要它。

### 2.9 工作流能直接 POST 到 `/prompt` 吗？

不能。UI 格式（`nodes`/`links`）和 API 格式（`class_type`/`inputs`）不同。用 `Save (API Format)` 导出，或按 `11` 的示例构造。

### 2.10 怎么换模型/加 LoRA？

- 扩散模型：放 `models/diffusion_models`，改 `UNETLoader` 的 `unet_name`；
- 文本编码器：放 `models/text_encoders/moss/`，改 `CLIPLoader` 的 `clip_name`，type 保持 `moss_image`；
- VAE：放 `models/vae`，改 `VAELoader`；
- LoRA：放 `models/loras`，加 `LoraLoaderModelOnly`，`strength_model` 0.3–0.8。

### 2.11 怎么更新 ComfyUI？

- 便携包：`update/update_comfyui.bat`；
- 手动：`git pull` + `pip install -r requirements.txt`；
- 更新前备份 `custom_nodes`、`user/default/workflows`；
- 更新后验证 torch/设备/节点；
- 如果更新破坏 MOSS，回退到上一个 commit。

### 2.12 怎么迁移到另一台机器/另一个目录？

见第 4 节检查表。核心：只改占位符映射，不改模型相对路径；用 `extra_model_paths.yaml` 指向模型库；重新验证 torch 后端。

### 2.13 为什么出图没有文字/文字乱？

- MOSS 的文字渲染不是 100%；
- 用 layout，把文字写进 `text` 字段；
- 文字要短；
- 步数 ≥25；
- 生成后检查拼写，必要时局部重绘/后期修。

### 2.14 为什么图全黑/全白？

- VAE 不匹配（必须 FLUX.2 VAE）；
- 精度错（bf16 模型强制 fp16）；
- CFG 太低/太高；
- 步数太少；
- LoRA 不匹配底模。

### 2.15 首次启动很慢正常吗？

正常。首次要编译/缓存 kernel、扫描模型、加载节点。第二次会快。可设 `PYTORCH_TUNABLEOP_ENABLED=1`，但首次更慢。

### 2.16 端口被占用怎么办？

```text
<PYTHON_EXE> -s <COMFYUI_ROOT>/main.py --port 8189
```

然后访问 `http://127.0.0.1:8189`。

### 2.17 能不能把生图完全交给 Agent？

可以。Agent 负责：

- 启动/健康检查；
- 把需求转成提示词/参数；
- 构造 API JSON、提交、轮询；
- 取图并用视觉检查；
- 按反馈迭代；
- 汇报参数/路径/错误。

用户只需要描述需求和验收。

### 2.18 生成一次要多久？

取决于分辨率/步数/模型：

- 512×512、8–12 步：约几十秒到 1–2 分钟；
- 1024×1024、25 步：约 2–5 分钟；
- 50 步/2MP：更久；
- 首次加载模型额外 1–3 分钟。

以实际日志为准，不要用固定数字承诺。

### 2.19 能不能用 SFT 模型？

可以，如果下载了 `moss_image_sft_bf16.safetensors`。把 `UNETLoader` 换成它；SFT 通常指令跟随/排版更好。LoRA 要选对应 base/sft 版本。

### 2.20 能不能用 `qwen3.5_9b_bf16` 文本编码器？

可以，但约 18GB，16GB 显存基本不可行（会疯狂卸载）。优先 int8/w4a8。int8 文本编码器在本机可用。

---

## 3. 故障速查矩阵

| 现象 | 最可能原因 | 第一动作 |
|---|---|---|
| 启动闪退 | torch/ROCm 不匹配 | 用 venv 验证 `import torch` |
| `0xC0000005` | ROCm 7.2.1 + gfx1030 | 换 ROCm 10.1 |
| `hipErrorNoBinaryForGpu` | wheel 不含 gfx1030 | 装 `device-gfx1030` |
| `HIPBLAS_STATUS_INVALID_VALUE` | int8 模型 + 缺 kernel | 换 bf16 |
| `Torch not compiled with CUDA` | CPU torch | 重装 ROCm wheel |
| 设备显示 CPU | torch 错/驱动错 | 看 `torch.version.hip` |
| 模型下拉框为空 | 放错目录/文件名不符 | 检查 `models/<type>` |
| 节点全红 | 缺节点/版本旧 | 装节点/升级 |
| `LCMOSSBoxEdit` 红 | 私有节点 | 用 `ImagePass` |
| `Fast Groups Bypasser` 查不到 | 前端虚拟节点 | 正常，忽略 |
| OOM | 分辨率/批量太大 | 降 512、batch 1 |
| 全黑 | VAE/精度错 | 换 `flux2-vae`、bf16 |
| API 400 | UI JSON 提交错 | 用 API 格式 |
| 任务一直排队 | 前一个任务没结束 | 看 `/queue` |
| 图片没保存 | `SaveImage` 缺失/断线 | 检查输出节点 |
| 文字错 | 模型限制 | layout + 短文字 + 重绘 |

---

## 4. 迁移检查表

### 4.1 迁移前

- [ ] 备份 `<COMFYUI_ROOT>/models`（至少模型清单+哈希）
- [ ] 备份 `<COMFYUI_ROOT>/custom_nodes`（或记录版本/仓库）
- [ ] 备份 `<COMFYUI_ROOT>/user/default/workflows`
- [ ] 备份 `<PROJECT_ROOT>/workflows`、`start_comfyui.bat`
- [ ] 记录 torch/ROCm/Python 版本
- [ ] 记录驱动版本
- [ ] 记录工作流用到的模型/LoRA 文件名

### 4.2 迁移后

- [ ] 新路径无中文/空格/超长
- [ ] `<PYTHON_EXE>` 能 `import torch`
- [ ] `torch.version.hip` 非空、`cuda.is_available() == True`
- [ ] 设备名正确
- [ ] 模型文件在正确目录，大小/哈希一致
- [ ] `custom_nodes` 能加载，无 import 错误
- [ ] `/object_info` 含必需节点
- [ ] 工作流连线 0 错误
- [ ] 512×512 冒烟测试成功
- [ ] 1024×1024 标准测试成功
- [ ] 输出目录可写、磁盘足够

### 4.3 路径替换表（迁移时用）

| 原占位符 | 新值 |
|---|---|
| `<PROJECT_ROOT>` | 新项目根目录 |
| `<PORTABLE_ROOT>` | 新便携包根目录 |
| `<COMFYUI_ROOT>` | 新 ComfyUI 根目录 |
| `<PYTHON_EXE>` | 新 venv Python |
| `<STAGING_DIR>` | 新临时模型目录 |
| `<SEVEN_ZIP>` | 新 7-Zip 路径 |

> 不要把新盘符写进知识库文档；只改启动脚本/配置。

---

## 5. 术语与文档索引

- 部署：`01-amd-comfyui-deployment.md`
- MOSS：`02-moss-image-model-workflows.md`、`08-official-moss-image.md`
- 文件映射：`03-model-node-mapping.md`
- 排错：`04-validation-troubleshooting.md`
- 来源：`05-sources.md`
- 本机记录：`06-deployment-record.md`
- 官方安装：`07-official-comfyui-installation.md`
- ROCm/AMD：`09-official-rocm-amd.md`
- 节点：`10-custom-nodes.md`
- API：`11-api-and-operations.md`
