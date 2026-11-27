# 07 · 传播与换机

> 目标：整个文件夹拷出去就能用，别人拿到能看懂、能跑、能更新。

## 一、这个包里有什么

| 内容 | 体积量级 | 是否进 git |
|---|---|---|
| `SKILL.md` + `README.md` + `references/` | 几百 KB | **是** |
| `vendor/upstream/*`（7 个浅克隆） | ~300 MB | **否**（各自有 .git，且含大量源码） |
| 7 个工具目录（exe + 字体 + 模型） | ~1.33 GB | **否** |
| `_update/old/`（旧版备份） | ~1.27 GB | **否** |
| `ArtCraft-Workspace/`（个人素材） | 视情况 | **否** |

所以仓库本身很轻（就是"说明书 + 脚本 + 源码镜像清单"），大件靠 release zip / 网盘分发。

## 二、三种传播方式

### A. 只给"技能 + 源码镜像"（最小）

```powershell
git clone <本仓库地址> luzzy-craft
cd luzzy-craft\vendor\upstream
git clone --depth 1 https://gh-proxy.com/https://github.com/storytold/gridcraft.git
# 其余 6 个同理，见 05-updating.md §4
# 需要能跑的程序时，再按 05-updating.md §3 下载 7 个便携 zip
```

适合：想读文档、想改 SKILL、想跟上游源码，但自己已经装过工具的人。

### B. 给完整可用包（推荐）

```powershell
# 打包（排除 git 与个人素材）
Compress-Archive -Path @(
  'SKILL.md','README.md','PATHS.md','UPSTREAM-README.md',
  'references','tools',
  'PhotoCraft','PdfCraft','FilmCraft','SoundCraft','WordCraft','GridCraft','DeckCraft'
) -DestinationPath luzzy-craft-full.zip
```

接收方解压后：

```powershell
# 自检：版本 + 签名 + 握手
foreach ($t in 'PhotoCraft','PdfCraft','FilmCraft','SoundCraft','WordCraft','GridCraft','DeckCraft') {
  '{0,-12} {1}' -f $t, (& ".\$t\$($t.ToLower())-cli.exe" --version 2>&1 | Select-Object -First 1)
}
python _update\mcp_handshake.py ".\GridCraft\gridcraft-cli.exe" mcp

# 若也用 magpie：按 SKILL.md §5 重登记
```

### C. 全量克隆（含旧版备份）

连同 `_update/`、`vendor/`、`ArtCraft-Workspace/` 一起拷（U 盘 / 网盘同步）。
**注意**：`_update/old/` 有 1.27 GB，只在需要回滚时才有价值。

## 三、换机 / 换盘符后必须做

路径变了，只有**绝对路径**会失效。文档和脚本都是相对写法，要更新的只有外部登记：

```powershell
$M = 'D:\magpie\magpie.exe'

# 1) 看哪几条还指向旧位置
foreach ($n in 'photocraft','pdfcraft','filmcraft','soundcraft','wordcraft','gridcraft','deckcraft') {
  '{0,-11} {1}' -f $n, (& $M library mcp show $n | Out-String | ConvertFrom-Json).command
}

# 2) 备份配置后再重登记（rm + add，带回原 agents）
Copy-Item "$env:USERPROFILE\.config\magpie\library.json" ".\_update\magpie-backup\library.json.bak" -Force
#    完整 7 条命令见 SKILL.md §5

# 3) 写进各 Agent 并重启
& $M library sync
```

## 四、给别人时的注意事项

### 许可

- 每个工具目录里有 `LICENSE-APACHE`、`LICENSE-MIT`、`NOTICE`、`OFL-*.txt`（字体）、
  PdfCraft 的 `models\*.LICENCE.txt`。**全部保留**。
- `vendor/upstream/*` 各有 `LICENSE-*`、`NOTICE`、`ATTRIBUTION.md`。**全部保留**。
- 本项目胶水层（`SKILL.md`/`README.md`/`references/`）为 MIT。
- 上游 `AGENTS.md` 已改名 `AGENTS.upstream.md`（内容未改），避免它们的贡献规则影响本工作区；
  分发时也保持这个改名。

### 隐私

`ArtCraft-Workspace/` 里可能有个人素材（封面、立绘、工程）。给出去之前先估体积：

```powershell
Get-ChildItem ArtCraft-Workspace -Recurse | Measure-Object Length -Sum |
  Select-Object @{n='MB';e={[math]::Round($_.Sum/1MB,1)}}, Count
```

要么清空，要么明确告知对方里面有什么。

### 不要带出去的东西

- `%APPDATA%\<ToolName>\`、`*Data\`（含个人设置与恢复文件）
- `_update/cache/`（下载缓存）
- 任何含 token 的桥接脚本（`PHOTOCRAFT_CONTROL_TOKEN`、`WORDCRAFT_CONTROL_KEY`）

## 五、新机器上手清单

```powershell
# 0) 依赖
git --version                       # 需要 git
python --version                    # 仅 MCP 握手脚本用，可省
# 不需要 Rust / cargo

# 1) 解压/克隆到任意路径（不必是 D:）
cd <你放的位置>\luzzy-craft

# 2) 全检：7 个版本 + 签名 + 一次握手
foreach ($t in 'PhotoCraft','PdfCraft','FilmCraft','SoundCraft','WordCraft','GridCraft','DeckCraft') {
  $cli = ".\$t\$($t.ToLower())-cli.exe"
  '{0,-12} {1,-40} sig={2}' -f $t, (& $cli --version), (Get-AuthenticodeSignature ".\$t\$t.exe").Status
}
python _update\mcp_handshake.py ".\GridCraft\gridcraft-cli.exe" mcp

# 3) 试一台
.\GridCraft\gridcraft-cli.exe eval "=SUM(1,2,3)"

# 4) 接 MCP：按 SKILL.md §5 登记；或在客户端里照
#    references/03-mcp.md §八 的清单填「可执行文件 + 参数」

# 5) 更新（可选）：references/05-updating.md §3（二进制）/ §4（源码）
```

## 六、仓库怎么初始化（已做，供参考）

```powershell
cd D:\.Luzzy\Tool\.skills\luzzy-craft
git init
git add .
git commit -m "luzzy-craft 1.0.0: 7 个 Craft 工具 + SKILL + 上游源码镜像"
git remote add origin <你的仓库>
git push -u origin main
```

`.gitignore` 已排除：`*.exe`、`models/`、`*Data/`、`ArtCraft-Workspace/` 内容、`_update/cache/`、
`_update/staging/`、`_update/old/`、`vendor/upstream/*`（作为外部引用）。

> 若想**连二进制一起**用 git 管，需要 Git LFS，且仓库会变得很大（>2.6 GB）。
> 通常不值得：二进制有官方 release，重下即可。

## 七、版本标记

`SKILL.md` 的 `metadata.version` 是**本工作区**的版本（不是工具版本）。
工具版本以 `*-cli.exe --version` 为准。发布新版本时同步更新：

1. `SKILL.md` 的 `metadata.version` / `app_versions`
2. `README.md` 的版本表
3. `references/05-updating.md` 的版本核对表
