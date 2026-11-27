# 路径变量表（软编码）

本目录内所有脚本、配置和文档**不再写死盘符或用户名**，统一使用下列占位符。
迁移整个 `Tool` 文件夹后，只需按本表重新设置环境变量，无需改任何文件。

## 变量定义

| 占位符 | 含义 | 默认解析方式 | 可覆盖的环境变量 |
|---|---|---|---|
| `<TOOL_ROOT>` | 本工具集根目录 | 脚本按自身位置推导；`paths.ps1` 自动设置 | `LUZZY_TOOL_ROOT` |
| `<TEMP_ROOT>` | 默认工作区 | `<TOOL_ROOT>` 的上一级 `Temp` | `LUZZY_TEMP_ROOT` |
| `<ART_WORKSPACE>` | PhotoCraft 读写沙箱 | `<TOOL_ROOT>\ArtCraft-Workspace` | `LUZZY_ART_WORKSPACE` |
| `<USERPROFILE>` | 当前用户目录 | `%USERPROFILE%` | — |
| `<PYTHON_HOME>` / `<PYTHON_EXE>` | Python 安装目录 / 解释器 | 无默认值 | `PYTHON_HOME` / `PYTHON_EXE` |
| `<VRCHAT_ROOT>` | VRChat 工作区（历史资料用） | 无默认值 | `VRCHAT_ROOT` |
| `<ASTRBOT_HOME>` | AstrBot 安装目录 | 无默认值 | `ASTRBOT_HOME` |
| `<ASTRBOT_ROOT>` | AstrBot 数据目录 | 无默认值 | `ASTRBOT_ROOT` |
| `<NAPCAT_HOME>` | NapCat 目录 | 无默认值 | `NAPCAT_HOME` |
| `<QQ_HOME>` | QQ 客户端目录 | 无默认值 | `QQ_HOME` |
| `<BACKUP_ROOT>` | 备份输出目录 | 无默认值 | `BACKUP_ROOT` |

## 用法

**PowerShell**（先加载一次，当前会话有效）：

```powershell
. <TOOL_ROOT>\paths.ps1
$env:LUZZY_TOOL_ROOT
$env:LUZZY_TEMP_ROOT
```

**cmd / 批处理**：

```bat
call <TOOL_ROOT>\paths.cmd
echo %LUZZY_TOOL_ROOT%
```

**脚本内部**：Python 用 `os.path.dirname(os.path.abspath(__file__))`，Node 用
`path.dirname(fileURLToPath(import.meta.url))`，批处理用 `%~dp0`，均不需要盘符。

## 迁移检查

```powershell
# 应无输出（vendor 第三方原样拷贝除外）
Select-String -Path <TOOL_ROOT>\* -Recurse -Pattern 'F:[\\/](Tool|VRChat)'
```
