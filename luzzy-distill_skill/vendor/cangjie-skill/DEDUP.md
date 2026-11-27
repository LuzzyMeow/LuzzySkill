# 已去重说明

本目录（`vendor/cangjie-skill/`）经过字节级去重，只保留**运行依赖**。

## 1 · 被移除的内容

下列目录与 `references/upstream/cangjie-skill/` 下同名文件**逐字节相同**（SHA-256 一致），已删除副本：

| 目录 | 文件数 | canonical 位置 |
|---|---|---|
| `methodology/` | 9 | `references/upstream/cangjie-skill/methodology/` |
| `extractors/` | 5 | `references/upstream/cangjie-skill/extractors/` |
| `templates/` | 5 | `references/upstream/cangjie-skill/templates/` |

合计 19 个文件。

## 2 · 为什么可以删

`scripts/` 下的代码**不按路径读取**这些 Markdown 与 `.template` 文件：

- `cangjie.py` 只读 `schemas/`（`SCRIPTS.parent / "schemas"`）
- `compile_single.py`、`compile_pack.py`、`update_flow.py` 仅在注释与提示文本中提到 `methodology/`，不做文件访问

删除后 `python scripts/cangjie.py doctor` 仍然 `PASS`，已验证。

## 3 · 保留了什么

| 目录/文件 | 为什么保留 |
|---|---|
| `scripts/` | 可执行工具本体 |
| `schemas/` | `cangjie.py` 运行时读取，删了 doctor 会 FAIL |
| `LICENSE` | 许可义务 |

## 4 · 怎么读被移除的方法论

直接读 canonical 位置：

- `references/upstream/cangjie-skill/methodology/00-overview.md` — 全流程总览
- `references/upstream/cangjie-skill/methodology/01-stage0-adler.md` — Adler 整书理解
- `references/upstream/cangjie-skill/methodology/02-stage1-parallel-extract.md` — 五路提取
- `references/upstream/cangjie-skill/methodology/03-stage1.5-triple-verify.md` — 三重验证
- `references/upstream/cangjie-skill/methodology/03b-stage1.6-promotion-gate.md` — 晋级门
- `references/upstream/cangjie-skill/methodology/04-stage2-ria-plus.md` — RIA++ 六段卡
- `references/upstream/cangjie-skill/methodology/05-stage3-zettelkasten.md` — 链接
- `references/upstream/cangjie-skill/methodology/06-stage4-pressure-test.md` — 压测
- `references/upstream/cangjie-skill/methodology/07-stage5-deliver.md` — 交付

提取器与模板同理。完整文件清单见 `references/09-source-inventory.md` 第 4 节。

## 5 · 如果要恢复副本

从 canonical 位置复制回来即可，二者内容一致：

```bash
cp -r references/upstream/cangjie-skill/methodology vendor/cangjie-skill/
cp -r references/upstream/cangjie-skill/extractors  vendor/cangjie-skill/
cp -r references/upstream/cangjie-skill/templates   vendor/cangjie-skill/
```

Windows PowerShell:

```powershell
Copy-Item -Recurse references\upstream\cangjie-skill\methodology vendor\cangjie-skill\
Copy-Item -Recurse references\upstream\cangjie-skill\extractors  vendor\cangjie-skill\
Copy-Item -Recurse references\upstream\cangjie-skill\templates   vendor\cangjie-skill\
```
