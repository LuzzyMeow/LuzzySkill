# 插件文档层

> 三个厂商的官方文档入口、本地归档与使用协议。

## 1. 目录

| 厂商 | 目录 | 内容 |
|---|---|---|
| Waves | `waves/` | `catalog.md`（254 个）、`support.md`、`tech-specs_*.md`、`pdfs/`（249 份官方 PDF） |
| FabFilter | `fabfilter/` | `catalog.md`（14 个）、`help/`（14 个在线帮助页）、`pdfs/`（14 份官方 PDF） |
| iZotope | `izotope/` | `catalog.md`、`articles-index.md`（482）、`articles/`（正文）、`slugs.txt` |

## 2. 查询协议

```
1. 确定厂商
2. 打开对应 catalog.md
3. 找插件名/产品名 → 本地 PDF/文章
4. 在 DAW 用 live_plugins 确认实际名称
5. live_plugin_params 读参数；读不到按手册给用户手动步骤
6. live_set_plugin_param 设置；改后读回
```

## 3. 版本/版权

- Waves/FabFilter/iZotope 官方文档版权归厂商，供本地学习/检索，不构成再授权。
- 版本以抓取日期（2026-11-13）为准；新版请按 `README.md` 的增量更新规范替换。
- 插件参数名/范围以当前插件与官方手册为准；本目录不保证跨版本完全一致。

## 4. 缺失/受限

- iZotope `help.izotope.com` 对自动化 403；产品 PDF 手册需浏览器/插件内打开。
- iZotope Learn 有速率限制；`articles-index.md` 保留全部 URL，可增量补抓。
- Waves 支持中心没有统一 PDF 目录；本目录按 `1lib/pdf/plugins/<slug>.pdf` 归档。
