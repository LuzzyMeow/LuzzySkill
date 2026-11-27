# luzzy-comfyui-amd-moss

> ComfyUI 在 AMD Radeon（重点 RX 6800 XT / gfx1030）Windows 上的部署、运维与 MOSS-Image 出图知识库。
> 本目录可整体复制；所有文档使用占位符，不绑定盘符或用户名。

## 这是什么

这套技能解决三类问题：

1. **把 ComfyUI 跑起来**：官方 AMD 便携包、ROCm 10.x 多架构 PyTorch、Python venv、`device-gfx1030`、启动参数与故障排查。
2. **用 MOSS-Image 出图**：5B 单流 DiT、Qwen3.5-9B 文本编码器、FLUX.2 VAE、SFT/Base 双检查点、LoRA、采样参数、分辨率与显存策略。
3. **跑官方高级工作流**：Layout-Guided T2I、Image Edit、Color & Depth Control、Prompt Enhancer、大于 2MP 的两阶段放大。

适用硬件：AMD Radeon RX 6000/7000/9000 系列，Windows 10/11。RX 6800 XT（gfx1030）是本机实测基线。

## 目录结构

```
luzzy-comfyui-amd-moss/
├── SKILL.md                       ← Agent 入口：前置条件、硬规则、操作流程、排错
├── README.md                      ← 本文件（给人看）
├── notice-source.md               ← 上游来源、版本、许可证登记
├── references/
│   ├── 00-quickstart.md
│   ├── 01-amd-comfyui-deployment.md
│   ├── 02-moss-image-model-workflows.md
│   ├── 03-model-node-mapping.md
│   ├── 04-validation-troubleshooting.md
│   ├── 05-sources.md
│   ├── 06-deployment-record.md
│   ├── 07-official-comfyui-installation.md
│   ├── 08-official-moss-image.md
│   ├── 09-official-rocm-amd.md
│   ├── 10-custom-nodes.md
│   ├── 11-api-and-operations.md
│   ├── 12-faq-glossary.md
│   ├── 13-moss-gguf.md
│   └── 14-gfx1030-stability.md
└── scripts/
    ├── check_workflow_nodes.py
    ├── moss_api_generate.py
    └── verify_environment.py
```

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

安装命令与版本对应见 `references/07-official-comfyui-installation.md`；本机实测组合见 `references/06-deployment-record.md`。获取方式：ComfyUI 用官方便携包或 `git clone`（`references/07` §2–§3）；Python/torch 用 `references/06` 的 venv 与 `torch[device-gfx1030]` 命令；模型从 `Comfy-Org/MOSS-Image` 下载（`references/08` §1.2）；自定义节点用 ComfyUI-Manager 或 `git clone`（`references/10`）；7-Zip 用 `winget install 7zip.7zip`。

## 快速开始

1. 先读 `SKILL.md` 的「前置条件」和「路径约定」，把 `<COMFYUI_ROOT>`、`<PYTHON_EXE>`、`<PROJECT_ROOT>` 映射到当前机器。
2. 跑环境自检：

```powershell
python scripts/verify_environment.py --comfy-root <COMFYUI_ROOT> --python-exe <PYTHON_EXE>
```

3. 检查工作流节点：

```powershell
python scripts/check_workflow_nodes.py --workflow <WORKFLOW_JSON> --base-url http://127.0.0.1:8188
```

4. 需要 API 出图时，按 `references/11-api-and-operations.md` 的 API 格式 JSON 提交；不要直接用 UI 格式。

## 已验证与未验证

**已在本机实测（Windows 11 + RX 6800 XT 16GB）**：

- ComfyUI v0.44.0 + Python 3.13.17 + torch 2.13.0+rocm10.1.0（`device-gfx1030`）。
- `moss_image_base_bf16.safetensors` 512×512、12 步、CFG 2.5、Euler/simple 可出图。
- LCMOSSBoxEdit 缺失时用 `ImagePass` 直通替代。

**未实测（标注 NOT_RUN）**：

- 官方 Image Edit、Color & Depth Control、Prompt Enhancer 的完整模板。
- SFT bf16 检查点、w4a8 GPTQ 文本编码器、`flux2-vae_small`。
- ComfyUI 0.46.x + ROCm 10.2.0 组合。
- GGUF Q4 路线（见 `references/13-moss-gguf.md`，有社区记录但未在本机复跑）。

## 维护与更新

- 上游清单、版本、许可证与改动记录统一在 `notice-source.md`。
- 升级 ComfyUI 或 ROCm 前，先读 `SKILL.md` 的「版本边界」，并用 `python main.py --help` 核对本地参数。
- 新增参考资料时放进 `references/`，文件名保持 `NN-slug.md`；脚本放 `scripts/`。
