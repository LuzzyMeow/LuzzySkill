# 10 · 自定义节点与工作流兼容性

> 本机 ComfyUI 0.44.0，MOSS 工作流依赖的自定义节点如下。路径均为 `<COMFYUI_ROOT>/custom_nodes/...`，不写死盘符。

---

## 1. 必装节点包

| 节点包 | 仓库 | 提供的 MOSS 相关节点 | 是否必需 |
|---|---|---|---|
| **ComfyUI-Manager** | `https://github.com/Comfy-Org/ComfyUI-Manager` | 管理器（装/更新其他节点） | 强烈建议 |
| **ComfyUI_Comfyroll_CustomNodes** | `https://github.com/Suzie1/ComfyUI_Comfyroll_CustomNodes` | `CR Prompt Text` | 必需（工作流用了 2 个） |
| **ComfyUI-KJNodes** | `https://github.com/kijai/ComfyUI-KJNodes` | `JoinStringMulti`、`ImagePass` 等 | 必需 |
| **rgthree-comfy** | `https://github.com/rgthree/rgthree-comfy` | `Fast Groups Bypasser (rgthree)`（前端虚拟节点） | 必需（工作流 UI 依赖） |
| **ComfyUI_LC123_nodes** | `https://github.com/lonecatone23/ComfyUI_LC123_nodes` | `LCMOSSLayoutPrompt`、`LCBoundingBoxes`、`LCBatchImageComparer`；`LCMOSSBoxEdit`（私有，公开版没有） | 必需（layout/编辑流） |
| ComfyUI-INT8-Fast-ROCM | `https://github.com/patientx/ComfyUI-INT8-Fast-ROCM` | AMD INT8 加速 | 可选；本机因缺 triton 已禁用 |

---

## 2. 安装方式

### 2.1 用 ComfyUI-Manager（推荐给用户）

1. 先把 Manager 装进 `custom_nodes`（见 2.2 或官方安装器）；
2. 重启 ComfyUI；
3. 前端右侧出现 `Manager` 按钮；
4. `Manager → Install Custom Nodes`，搜索包名，点 Install；
5. 装完重启 ComfyUI；
6. 缺依赖时用 Manager 的 `Install Missing Custom Nodes` / `Install Missing Dependencies`。

注意：Manager 只能装“它索引里有的”节点；私有节点、已下架仓库、需要编译的节点，Manager 也装不了。

### 2.2 手动 git clone（推荐给 Agent）

```text
cd <COMFYUI_ROOT>/custom_nodes
git clone https://github.com/Suzie1/ComfyUI_Comfyroll_CustomNodes
git clone https://github.com/kijai/ComfyUI-KJNodes
git clone https://github.com/rgthree/rgthree-comfy
git clone https://github.com/lonecatone23/ComfyUI_LC123_nodes
```

安装依赖（每个包如果有 `requirements.txt`）：

```text
<PYTHON_EXE> -m pip install -r <COMFYUI_ROOT>/custom_nodes/ComfyUI_Comfyroll_CustomNodes/requirements.txt
<PYTHON_EXE> -m pip install -r <COMFYUI_ROOT>/custom_nodes/ComfyUI-KJNodes/requirements.txt
<PYTHON_EXE> -m pip install -r <COMFYUI_ROOT>/custom_nodes/rgthree-comfy/requirements.txt
<PYTHON_EXE> -m pip install -r <COMFYUI_ROOT>/custom_nodes/ComfyUI_LC123_nodes/requirements.txt
```

`requirements.txt` 不存在就跳过，不要报错停下。

### 2.3 用 zip 包

1. 用 7-Zip 解压；
2. 确认解压后是**一层**节点目录（里面有 `__init__.py`），而不是 `包名/包名/...`；
3. 整个目录放到 `<COMFYUI_ROOT>/custom_nodes/`；
4. 用同一个 Python 装 `requirements.txt`；
5. 重启。

### 2.4 安装后验证

- 启动日志中不应有 `Cannot import ... custom_nodes/<包名>`；
- 前端节点菜单能搜到对应节点；
- `/object_info` 包含：
  ```text
  CR Prompt Text
  JoinStringMulti
  LCMOSSLayoutPrompt
  LCBoundingBoxes
  LCBatchImageComparer
  ```
- `Fast Groups Bypasser (rgthree)` **可能不在** `/object_info`，见第 5 节。

---

## 3. 各节点包详解

### 3.1 ComfyUI-Manager

- 作用：节点/模型/工作流管理，缺依赖提示；
- 安装：`git clone https://github.com/Comfy-Org/ComfyUI-Manager` 到 `custom_nodes`；
- 重启后前端出现 Manager；
- 常用：
  - `Install Custom Nodes`：搜索安装；
  - `Install Missing Custom Nodes`：打开工作流后修复红节点；
  - `Install Missing Dependencies`：补 Python 包；
  - `Update All`：批量更新（有风险，更新前备份 `custom_nodes`）。
- 限制：
  - 不修复 torch/ROCm 底层；
  - 不安装私有节点；
  - 某些包需要重启两次。

### 3.2 ComfyUI_Comfyroll_CustomNodes

- 作者：Suzie1；
- 提供大量 CR 系列节点；
- 本工作流使用：
  - `CR Prompt Text`：多行提示词输入，输出 STRING；
  - 可能还有 `CR Seed`、`CR Resolution` 等（不同版本名字略有差异）。
- 典型用途：把正面/负面提示词分开管理，接 `CLIPTextEncode`。
- 安装后节点在 `Comfyroll` 分类下。

### 3.3 ComfyUI-KJNodes

- 作者：kijai；
- 提供工具/图像/文本节点；
- 本工作流使用：
  - `JoinStringMulti`：把多段字符串拼成一个 prompt；本机设置 2 段、分隔符为空格、`False`（不修剪？以节点为准）；
  - `ImagePass`：图像直通，用于替代缺失的 `LCMOSSBoxEdit`，保留图像分支；
  - 可能还有 `SetNode`/`GetNode`、`ImageResizeKJ` 等。
- KJNodes 依赖较多，装完务必装 `requirements.txt`；缺 `torch`/`numpy` 版本冲突时，优先保证 ComfyUI 的 torch 不被降级。

### 3.4 rgthree-comfy

- 作者：rgthree；
- 提供 `Fast Groups Bypasser (rgthree)`、`Fast Muter`、`Context`、`Seed` 等；
- `Fast Groups Bypasser` 是**前端虚拟节点**：
  - 它由 rgthree 的 JS 在前端注册；
  - 用于一键 bypass/mute 一组节点；
  - 不一定出现在后端 `/object_info`；
  - 如果工作流里显示红节点，检查 rgthree 是否装好、浏览器缓存是否清、ComfyUI 是否重启。
- 该节点不影响 API 执行；API 工作流里不需要它。

### 3.5 ComfyUI_LC123_nodes

- 作者：lonecatone23；
- 仓库包含大量 LC 系列节点（图像、文本、布局、批处理）；
- 本工作流使用：
  - `LCMOSSLayoutPrompt`：MOSS 布局提示词编码；
  - `LCBoundingBoxes`：可视化框选，输出布局 JSON；
  - `LCBatchImageComparer`：批量图像对比（可选）；
  - `LCMOSSBoxEdit`：MOSS 框编辑（**公开仓库没有**，见第 4 节）。
- 安装后节点在 `LC123` 分类下；
- 版本差异大：不同 commit 的端口/控件可能不同；工作流打不开时，优先用作者同版本节点。

### 3.6 ComfyUI-INT8-Fast-ROCM（可选）

- 作者：patientx；
- 为 AMD 提供 INT8 推理加速；
- 依赖 `triton`；
- Windows 上 triton 安装困难，本机导入失败：
  ```text
  ModuleNotFoundError: No module named 'triton'
  ```
- 已把目录改名为 `ComfyUI-INT8-Fast-ROCM.disabled`，ComfyUI 不再加载；
- MOSS 的 bf16 流程不需要它；
- 不要为了它去装不兼容的 triton，除非你明确知道自己在做什么。

---

## 4. `LCMOSSBoxEdit` 私有节点问题

### 4.1 事实

- 工作流 `快速出图.json` / `精修.json` 含 `LCMOSSBoxEdit`；
- LC123 公开仓库 v1.55.4 及历史提交中**没有**这个节点；
- 它来自朋友的私有/本地节点包，或者某个未公开分支；
- 因此公开环境打开工作流会显示红节点。

### 4.2 本机处理

- 用 `ImagePass` 替换 `LCMOSSBoxEdit`：
  - 保留图像输入/输出；
  - 不执行框编辑逻辑；
  - 工作流其余部分（layout、LoRA、采样）不受影响；
- 原版工作流备份在 `<PROJECT_ROOT>/workflows/original/`；
- 可运行副本在 `<PROJECT_ROOT>/workflows/`，并复制到 `<COMFYUI_ROOT>/user/default/workflows/`。

### 4.3 如果需要完整 box-edit

按优先级：

1. 向工作流作者要 `LCMOSSBoxEdit` 的节点包/仓库；
2. 用官方 MOSS Edit 模板（ComfyUI ≥0.43.0）替代；
3. 用 `LCBoundingBoxes` + 标准图像编辑节点自己搭；
4. 不要从不明来源下载“补节点包”，有供应链风险。

### 4.4 替换后的影响

- 文生图、layout、LoRA、采样：不受影响；
- 框编辑/局部重绘：缺失；
- 工作流里与 `LCMOSSBoxEdit` 相连的线如果断开，用 `ImagePass` 重新连；
- 如果只是出图，不需要恢复该节点。

---

## 5. `Fast Groups Bypasser (rgthree)` 为什么在 `/object_info` 里没有

- 它是**前端扩展节点**，由 rgthree 的 JavaScript 注册；
- 后端 Python 没有同名 class；
- 所以：
  - `/object_info` 查不到是正常的；
  - API 工作流不需要它；
  - 前端能显示、能点，就说明安装成功；
- 如果前端也显示红：
  - 确认 `custom_nodes/rgthree-comfy` 存在；
  - 清浏览器缓存/硬刷新；
  - 重启 ComfyUI；
  - 看浏览器 Console 是否有 JS 报错。

---

## 6. 节点安装常见错误

| 错误 | 原因 | 解决 |
|---|---|---|
| `Cannot import ... custom_nodes/xxx` | 缺依赖/版本不兼容 | 看完整 traceback，装 requirements，或禁用该节点 |
| `ModuleNotFoundError: No module named 'triton'` | Windows 无 triton wheel | 禁用 INT8-Fast-ROCM；不要强行装 |
| 节点目录多了一层 | 解压后 `pkg/pkg/__init__.py` | 把内层目录移到 `custom_nodes` |
| 节点显示但控件对不上 | 工作流与节点版本不一致 | 用同版本节点，或让 ComfyUI 自动迁移 |
| 装完启动变慢 | 节点扫描/依赖导入 | 正常；禁用不需要的节点 |
| Manager 装完没有按钮 | 浏览器缓存/未重启 | 硬刷新、重启、看日志 |
| `pip` 装到了系统 Python | 用错解释器 | 始终用 `<PYTHON_EXE> -m pip` |
| 更新后所有节点红 | ComfyUI API 变更 | 回退 ComfyUI 或更新节点 |

---

## 7. 节点与工作流的对应关系（本机 `快速出图.json`）

| 节点类型 | 数量 | 来源 | 作用 |
|---|---:|---|---|
| `LoraLoaderModelOnly` | 17 | 核心 | LoRA 链；8 个启用 |
| `SaveImage` | 3 | 核心 | 保存结果 |
| `KSampler` | 2 | 核心 | 主采样/精修 |
| `VAEDecode` | 2 | 核心 | 解码 |
| `CR Prompt Text` | 2 | Comfyroll | 正/负提示词 |
| `CLIPTextEncode` | 2 | 核心 | 文本编码 |
| `SeedNode` | 1 | 辅助节点 | 种子 |
| `JoinStringMulti` | 1 | KJNodes | 拼接提示词 |
| `LoadImage` | 1 | 核心 | 参考图 |
| `SkipLayerGuidanceDiTSimple` | 1 | 核心 | SLG |
| `LCMOSSLayoutPrompt` | 1 | LC123 | 布局提示词 |
| `ImagePass` | 1 | KJNodes/核心 | 替代私有 box-edit |
| `LCBoundingBoxes` | 1 | LC123 | 布局框 |
| `ResolutionSelector` | 1 | 辅助节点 | 分辨率选择 |
| `EmptyLatentImage` | 1 | 核心 | 空 latent |
| `VAELoader` | 1 | 核心 | VAE |
| `UNETLoader` | 1 | 核心 | 扩散模型 |
| `Fast Groups Bypasser (rgthree)` | 1 | rgthree | 前端分组 bypass |
| `ModelSamplingAuraFlow` | 1 | 核心 | shift=5 |
| `CLIPLoader` | 1 | 核心 | 文本编码器，type=`moss_image` |

> 如果 `SeedNode`/`ResolutionSelector` 缺失，可用核心 `Primitive`/`INT` 节点替代，或让 ComfyUI 自动转换；它们不参与模型计算。

---

## 8. 来源

1. ComfyUI-Manager：`https://github.com/Comfy-Org/ComfyUI-Manager`
2. Comfyroll：`https://github.com/Suzie1/ComfyUI_Comfyroll_CustomNodes`
3. KJNodes：`https://github.com/kijai/ComfyUI-KJNodes`
4. rgthree：`https://github.com/rgthree/rgthree-comfy`
5. LC123：`https://github.com/lonecatone23/ComfyUI_LC123_nodes`
6. INT8-Fast-ROCM：`https://github.com/patientx/ComfyUI-INT8-Fast-ROCM`
