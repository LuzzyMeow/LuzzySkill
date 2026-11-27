# 11 · ComfyUI API 与代用户操作手册

> 目标：用户只描述需求，Agent 负责启动、提交、轮询、取图、排错、汇报。
> 本文所有路径为相对路径/占位符；示例默认服务在 `http://127.0.0.1:8188`。

---

## 1. 启动与健康检查

### 1.1 启动

```text
cd <PORTABLE_ROOT>
<PYTHON_EXE> -s ComfyUI/main.py --windows-standalone-build --use-pytorch-cross-attention --preview-method auto
```

或运行 `<PROJECT_ROOT>/start_comfyui.bat`（内容应使用 venv Python，见 1.4）。

### 1.2 健康检查

```text
GET http://127.0.0.1:8188/system_stats
```

返回示例（字段随版本变化）：

```json
{
  "system": {
    "os": "win32",
    "comfyui_version": "0.44.0",
    "python_version": "3.13.17",
    "pytorch_version": "2.13.0+rocm10.1.0"
  },
  "devices": [
    {
      "name": "cuda:0 AMD Radeon RX 6800 XT : native",
      "type": "cuda",
      "vram_total": 17163091968,
      "vram_free": 16000000000,
      "torch_vram_total": 0,
      "torch_vram_free": 0
    }
  ]
}
```

判据：

- `devices[0].name` 含 `AMD Radeon RX 6800 XT`；
- `pytorch_version` 含 `rocm`；
- `vram_total` 约 16GB。

### 1.3 节点检查

```text
GET http://127.0.0.1:8188/object_info
GET http://127.0.0.1:8188/object_info/CLIPLoader
```

在 `/object_info` 返回的 JSON 顶层 key 中搜索节点类型。必需：

```text
UNETLoader
CLIPLoader
VAELoader
KSampler
CLIPTextEncode
EmptyLatentImage
VAEDecode
SaveImage
ModelSamplingAuraFlow
CR Prompt Text
JoinStringMulti
LCMOSSLayoutPrompt
LCBoundingBoxes
```

不需要检查：

```text
Fast Groups Bypasser (rgthree)   # 前端虚拟节点
```

官方高级工作流还需要（0.42/0.43+ 核心节点）：

```text
CreateBoundingBoxes
MOSSImageLayoutPrompt
ImagePass
ResolutionSelector
```

### 1.4 `start_comfyui.bat` 模板

```bat
@echo off
setlocal
set "PROJECT_ROOT=<PROJECT_ROOT>"
set "PORTABLE_ROOT=%PROJECT_ROOT%\app\ComfyUI_windows_portable"
set "PYTHON_EXE=%PROJECT_ROOT%\venv\Scripts\python.exe"
set "COMFYUI_ROOT=%PORTABLE_ROOT%\ComfyUI"

if not exist "%PYTHON_EXE%" (
  echo [ERROR] venv Python not found: %PYTHON_EXE%
  exit /b 1
)

cd /d "%PORTABLE_ROOT%"
"%PYTHON_EXE%" -s "%COMFYUI_ROOT%\main.py" --windows-standalone-build --use-pytorch-cross-attention --preview-method auto
```

> 迁移时只改 `PROJECT_ROOT`。不要把这个 bat 写死到其他文档里。

---

## 2. API 基础

### 2.1 两种 JSON：UI 格式 vs API 格式

| 格式 | 结构 | 用途 |
|---|---|---|
| UI 工作流 | `{"nodes":[...],"links":[...],"groups":[...]}` | 前端拖拽、保存 |
| API 工作流 | `{"<id>":{"class_type":"...","inputs":{...}}}` | POST `/prompt` |

**`/prompt` 只接受 API 格式。** 直接提交 UI 工作流会报：

```text
Prompt outputs failed validation
```

### 2.2 从 UI 导出 API 格式

1. ComfyUI 设置 → `Enable Dev mode Options`；
2. 打开工作流；
3. 工具栏出现 `Save (API Format)`；
4. 保存为 `*_api.json`；
5. 提交前检查：
   - 所有 `class_type` 都是后端节点；
   - 前端虚拟节点（`Fast Groups Bypasser`、`Note`）已移除；
   - 被 bypass 的节点不会出现在 API JSON 里；
   - 模型名是相对 `models/<type>` 的路径。

### 2.3 提交任务

```http
POST /prompt
Content-Type: application/json
```

请求体：

```json
{
  "prompt": { ... API 工作流 ... },
  "client_id": "agent",
  "extra_data": {
    "extra_pnginfo": {
      "workflow": { ... 可选，UI 工作流 ... }
    }
  }
}
```

响应：

```json
{
  "prompt_id": "0f3c2a1e-...",
  "number": 0,
  "node_errors": {}
}
```

- `prompt_id` 用于轮询；
- `node_errors` 非空表示提交阶段校验失败（缺模型、连线错、必填项缺失）；
- HTTP 400 时看返回的 `error`/`node_errors`。

### 2.4 轮询历史

```text
GET /history/{prompt_id}
```

完成时返回：

```json
{
  "<prompt_id>": {
    "prompt": [ ... ],
    "outputs": {
      "10": {
        "images": [
          {
            "filename": "moss_api_00001_.png",
            "subfolder": "",
            "type": "output"
          }
        ]
      }
    },
    "status": {
      "status_str": "success",
      "completed": true,
      "messages": [
        ["execution_start", {"prompt_id": "..."}],
        ["execution_cached", {"nodes": []}],
        ["execution_success", {"prompt_id": "..."}]
      ]
    }
  }
}
```

判据：

- `status.completed == true`；
- `status.status_str == "success"`；
- `outputs` 里有 `images`。

失败时：

```json
"status": {
  "status_str": "error",
  "completed": false,
  "messages": [
    ["execution_error", {
      "prompt_id": "...",
      "node_id": "8",
      "node_type": "KSampler",
      "exception_type": "RuntimeError",
      "exception_message": "..."
    }]
  ]
}
```

**汇报时必须带 `node_id`、`node_type`、`exception_type`、`exception_message` 的前 500 字。**

### 2.5 取图

```text
GET /view?filename=moss_api_00001_.png&subfolder=&type=output
```

或直接读 `<COMFYUI_ROOT>/output/moss_api_00001_.png`。

- `type` 可以是 `output` / `input` / `temp`；
- 文件名可能带序号；
- 用 Read 工具实际查看图片，不要只看文件大小。

### 2.6 队列与中断

| 端点 | 方法 | 作用 |
|---|---|---|
| `/queue` | GET | 查看运行中/等待中队列 |
| `/queue` | POST `{"clear":true}` | 清空队列 |
| `/interrupt` | POST | 中断当前任务 |
| `/free` | POST `{"unload_models":true,"free_memory":true}` | 卸载模型/释放显存 |

### 2.7 WebSocket（可选）

```text
ws://127.0.0.1:8188/ws?clientId=<client_id>
```

事件：

- `status`：队列状态；
- `execution_start`：开始；
- `execution_cached`：命中缓存；
- `executing`：当前节点；
- `progress`：采样进度；
- `executed`：节点完成；
- `execution_error`：错误；
- `execution_success`：整体成功。

Agent 不需要 WebSocket 也能工作；长任务用轮询更简单。

---

## 3. 最小 MOSS API 工作流

以下是一个可提交的 T2I 示例（节点 ID 可任意，只要引用一致）：

```json
{
  "1": {
    "class_type": "UNETLoader",
    "inputs": {
      "unet_name": "moss_image_base_bf16.safetensors",
      "weight_dtype": "default"
    }
  },
  "2": {
    "class_type": "CLIPLoader",
    "inputs": {
      "clip_name": "moss/qwen3.5_9b_int8_convrot.safetensors",
      "type": "moss_image"
    }
  },
  "3": {
    "class_type": "VAELoader",
    "inputs": {
      "vae_name": "flux2-vae.safetensors"
    }
  },
  "4": {
    "class_type": "ModelSamplingAuraFlow",
    "inputs": {
      "model": ["1", 0],
      "shift": 5.0
    }
  },
  "5": {
    "class_type": "CLIPTextEncode",
    "inputs": {
      "text": "A cinematic photo of a cat sitting on a rainy cafe window sill, warm light, shallow depth of field, 35mm lens.",
      "clip": ["2", 0]
    }
  },
  "6": {
    "class_type": "CLIPTextEncode",
    "inputs": {
      "text": "worst quality, bad anatomy, watermark, text, jpeg artifact",
      "clip": ["2", 0]
    }
  },
  "7": {
    "class_type": "EmptyLatentImage",
    "inputs": {
      "width": 1024,
      "height": 1024,
      "batch_size": 1
    }
  },
  "8": {
    "class_type": "KSampler",
    "inputs": {
      "model": ["4", 0],
      "positive": ["5", 0],
      "negative": ["6", 0],
      "latent_image": ["7", 0],
      "seed": 42,
      "steps": 25,
      "cfg": 2.5,
      "sampler_name": "er_sde",
      "scheduler": "simple",
      "denoise": 1.0
    }
  },
  "9": {
    "class_type": "VAEDecode",
    "inputs": {
      "samples": ["8", 0],
      "vae": ["3", 0]
    }
  },
  "10": {
    "class_type": "SaveImage",
    "inputs": {
      "images": ["9", 0],
      "filename_prefix": "moss_api"
    }
  }
}
```

说明：

- `weight_dtype` 用 `default`（让 ComfyUI 按模型选择；bf16 模型不要强制 fp16）；
- `seed` 用 0–2^64-1 的整数；
- `sampler_name` 可选 `euler` / `er_sde` / `dpmpp_2m` 等，先按官方；
- `cfg` 2.5–3.0；
- `steps` 25（快速）/ 50（质量）；
- 需要 SLG 时在 `model` 与 `KSampler` 之间加 `SkipLayerGuidanceDiTSimple`（见 3.1）。

### 3.1 加 SLG

```json
"4a": {
  "class_type": "SkipLayerGuidanceDiTSimple",
  "inputs": {
    "model": ["4", 0],
    "double_layers": "",
    "single_layers": "22",
    "start_percent": 0.0,
    "end_percent": 0.5
  }
}
```

然后把 KSampler 的 `model` 从 `["4",0]` 改成 `["4a",0]`。

说明（ComfyUI 0.44 的 `comfy_extras/nodes_slg.py`）：

- `double_layers` / `single_layers` 是逗号分隔的层号字符串；
- 本机工作流把 `"22"` 放在 `single_layers`，`double_layers` 为空；
- `start_percent=0`、`end_percent=0.5` 是本机工作流的值；
- 不同 ComfyUI 版本的输入名可能不同，先用 `/object_info/SkipLayerGuidanceDiTSimple` 查。

### 3.2 加 LoRA

```json
"11": {
  "class_type": "LoraLoaderModelOnly",
  "inputs": {
    "model": ["4", 0],
    "lora_name": "BunnySlop_MOSS.safetensors",
    "strength_model": 0.4
  }
}
```

把 KSampler 的 `model` 指向 `["11",0]`。多个 LoRA 串联即可；总权重不要过高。

### 3.3 加 layout（需要 LC123）

```json
"12": {
  "class_type": "LCBoundingBoxes",
  "inputs": {
    "image_size": "use image size",
    "width": 1024,
    "height": 1024,
    "boxes": "[{\"x\":0.1,\"y\":0.1,\"w\":0.3,\"h\":0.2,\"name\":\"object\",\"kind\":\"change\",\"type\":\"obj\",\"desc\":\"a red apple on the table\",\"text\":\"\",\"to\":null}]",
    "something": false
  }
}
```

> `LCBoundingBoxes` 的输入随版本变化，**不要照抄**；先用 `/object_info/LCBoundingBoxes` 查当前必填项，或用前端导出 API 格式。`boxes` 是 JSON 字符串，不是对象数组。

`LCMOSSLayoutPrompt` 接总提示词/框列表，输出接正向 `CLIPTextEncode` 或直接接 MOSS 的 layout 输入（以节点版本为准）。

---

## 4. 参数配方

### 4.1 快速预览

| 参数 | 值 |
|---|---|
| 分辨率 | 512×512 或 768×768 |
| 步数 | 8–12 |
| CFG | 1.0–2.5 |
| 采样器 | euler / simple |
| 用途 | 构图/颜色试错 |

### 4.2 标准出图

| 参数 | 值 |
|---|---|
| 分辨率 | 1024×1024 / 1344×768 |
| 步数 | 25 |
| CFG | 2.5 |
| 采样器 | er_sde / euler |
| SLG | 22（可选） |
| 用途 | 日常交付 |

### 4.3 质量优先

| 参数 | 值 |
|---|---|
| 分辨率 | 1024×1024 / 1536×1024 |
| 步数 | 50 |
| CFG | 3.0 |
| 采样器 | euler / simple |
| 用途 | 最终图 |

### 4.4 文字/排版

- 用 layout；
- 每个文字框的 `text` 写短词；
- 步数 ≥25；
- CFG 2.5–3.5；
- 生成后检查拼写；错字用局部重绘/后期修。

### 4.5 显存不足时

- 512×512；
- 步数 8–12；
- batch 1；
- 关 SLG；
- 关不必要的 LoRA；
- 启动加 `--reserve-vram 1`。

---

## 5. 批量与命名

### 5.1 批量 seed

```python
for i in range(4):
    wf["8"]["inputs"]["seed"] = base_seed + i
    wf["10"]["inputs"]["filename_prefix"] = f"moss_batch_{i:02d}"
    submit(wf)
```

- 串行提交，避免 16GB 显存被多个任务同时占用；
- 每张图轮询完成后再提交下一张；
- 记录每张的 seed。

### 5.2 输出目录

- 默认：`<COMFYUI_ROOT>/output/`；
- `SaveImage` 的 `filename_prefix` 决定前缀；
- 子目录用 `prefix/sub` 形式（ComfyUI 会创建）；
- 交付时给相对路径，不写绝对路径。

### 5.3 可复现记录

每次至少记录：

```text
model: moss_image_base_bf16.safetensors
clip: moss/qwen3.5_9b_int8_convrot.safetensors
vae: flux2-vae.safetensors
loras: BunnySlop_MOSS 0.4, ...
size: 1024x1024
steps/cfg/sampler/scheduler: 25 / 2.5 / er_sde / simple
seed: 123456789
prompt: ...
negative: ...
```

---

## 6. 错误处理

### 6.1 提交阶段

| 返回 | 含义 | 处理 |
|---|---|---|
| 400 `Prompt outputs failed validation` | API JSON 不合法/缺必填 | 看 `node_errors`，对照 `/object_info` |
| 400 `Value not in list: unet_name` | 模型名不在列表 | 检查 `models/diffusion_models` 文件名/子目录 |
| 400 `Value not in list: clip_name` | 文本编码器路径不对 | 检查 `models/text_encoders/moss/...` |
| 400 `Required input is missing` | 缺参数 | 查该节点的 `/object_info` |
| 500 | 服务内部错误 | 看 ComfyUI 控制台 traceback |

### 6.2 执行阶段

| 错误 | 处理 |
|---|---|
| `HIPBLAS_STATUS_INVALID_VALUE` + `TensileLibrary_lazy_gfx1030.dat` | 用了 int8 扩散模型；换 bf16 |
| `torch.OutOfMemoryError` | 降分辨率/步数/batch；关其他 GPU 程序 |
| `mat1 and mat2 shapes cannot be multiplied` | 文本编码器/模型不匹配 |
| `Error while deserializing header` | 模型文件损坏/不完整；重新下载并校验 |
| `Cannot import ... custom_nodes` | 节点依赖问题；看启动日志 |
| `No module named 'triton'` | 禁用 INT8-Fast-ROCM |

### 6.3 超时

- 首次加载模型可能 1–3 分钟；
- 1024×1024/25 步在 6800 XT 上可能数分钟；
- 轮询超时建议 ≥10 分钟；
- 不要因为 60 秒没结果就重复提交，会排队堆积。

---

## 7. 给用户的汇报模板

```text
已完成。
- 模型：moss_image_base_bf16 + qwen3.5_9b_int8 + flux2-vae
- 参数：1024×1024，25 步，CFG 2.5，er_sde/simple，seed 123456
- LoRA：BunnySlop_MOSS 0.4；未启用 shipilka
- 输出：output/moss_api_00001_.png（已查看，画面为……）
- 备注：未使用 int8 扩散模型；未使用私有 LCMOSSBoxEdit
```

失败时：

```text
未完成。
- 失败节点：KSampler (id=8)
- 异常：RuntimeError: HIPBLAS_STATUS_INVALID_VALUE ...
- 判断：当前加载了 int8 扩散模型，gfx1030 缺 int8 kernel
- 下一步：切换 moss_image_base_bf16.safetensors 后重试
```

---

## 8. 安全与边界

- ComfyUI 默认无鉴权；不要暴露公网；
- 不要执行工作流/模型文件里夹带的脚本；
- 不要从不明来源下载“节点补丁”；
- 不要删除用户的模型/工作流；清理临时文件前先列清单确认；
- API 的 `client_id` 只用于标识，不是认证。

---

## 9. GGUF 模式（显存不够时）

`moss_api_generate.py --gguf` 会自动改用 Rebel 节点：

```text
<PYTHON_EXE> <SKILL_ROOT>/scripts/moss_api_generate.py --gguf \
  --prompt "a cat on a rainy window sill" \
  --width 512 --height 512 --steps 50 --cfg 3 \
  --sampler euler --scheduler sgm_uniform --slg 22
```

对应节点：

```text
RebelMossGGUFV4 → ModelSamplingSD3(shift=5) → SkipLayerGuidanceDiTSimple(22,0,1) → KSampler
RebelMossEncoderV4 → CLIPTextEncode
EmptyFlux2LatentImage
RebelMossVAEV4
```

注意：

- 12 步/无 SLG 可能输出噪声，先按 50 步基线；
- 当前 `RebelMossLoRAModelOnly` 对部分 fused-QKV LoRA 会报形状不匹配，详见 `13-moss-gguf.md`。

---

## 10. 官方 API 参考

### 10.1 官方 Server Routes（ComfyUI 文档）

| 路由 | 方法 | 用途 |
|---|---|---|
| `/ws` | WebSocket | 执行事件 |
| `/system_stats` | GET | 系统/设备/显存 |
| `/object_info` | GET | 全部节点定义 |
| `/object_info/{node_class}` | GET | 单个节点定义 |
| `/prompt` | GET/POST | 查看/提交任务 |
| `/history` | GET/POST | 历史列表/清空或删除 |
| `/history/{prompt_id}` | GET | 单任务结果 |
| `/queue` | GET/POST | 队列查询/清空或删除 |
| `/interrupt` | POST | 中断当前执行 |
| `/free` | POST | 卸载模型/释放内存 |
| `/view` | GET | 取图 |
| `/upload/image` | POST | 上传图片 |
| `/upload/mask` | POST | 上传遮罩 |
| `/models` / `/models/{folder}` | GET | 模型列表 |
| `/embeddings` | GET | embedding 列表 |
| `/extensions` | GET | 前端扩展列表 |
| `/features` | GET | 功能开关 |
| `/workflow_templates` | GET | 模板列表 |
| `/userdata` / `/v2/userdata` | GET | 用户数据 |
| `/userdata/{file}` | GET/POST/DELETE | 用户文件读写/删除/移动 |
| `/users` | GET/POST | 用户列表/创建 |

WebSocket 事件：`status`、`execution_start`、`execution_cached`、`executing`、`progress`、`executed`；执行错误也会通过 WS 推送（另有 `execution_error` / `execution_success`）。

### 10.2 外部参考

- ComfyUI API 示例：`https://github.com/comfyanonymous/ComfyUI/blob/master/script_examples/basic_api_example.py`
- ComfyUI 服务端源码：`https://github.com/comfyanonymous/ComfyUI/blob/master/server.py`
- ComfyUI 前端 API：`https://github.com/Comfy-Org/ComfyUI_frontend`
- 官方 Server Routes 文档：`https://docs.comfy.org/development/comfyui-server/comms_routes`
