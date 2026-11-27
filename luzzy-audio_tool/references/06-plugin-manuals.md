# 06 · 插件官方手册路由

> 版权归各厂商，仅供本地学习/检索，不构成再授权（见 `notice-source.md` 第 5 节）。
> 手册是**查参数**用的，不是「照着调就一定好听」的配方。

## 1 规模（本机实测）

| 厂商 | 文件 | 体积 | 形态 |
|---|---|---|---|
| Waves | 253 | 288.8 MB | 254 个插件目录、249 份官方 PDF + 目录/支持文档 |
| FabFilter | 29 | 26.9 MB | 14 份 PDF + 14 个在线帮助页 |
| iZotope | 485 | 13.2 MB | 482 篇 Learn 文章索引 + 已抓正文 + 产品目录 |

## 2 查询协议

```
插件名/厂商
  → plugin-docs/<vendor>/catalog.md      # 定位 slug 与官方入口
  → plugin-docs/<vendor>/pdfs/<slug>.pdf # 或 help/ 、articles/
  → 查参数名、范围、默认值、单位
```

## 3 三家入口

| 厂商 | 目录 | 备注 |
|---|---|---|
| Waves | `plugin-docs/waves/catalog.md` | 249 份 PDF；同族插件（如 OneKnob 7 个、IR 3 个）PDF 内容相同属正常 |
| FabFilter | `plugin-docs/fabfilter/catalog.md` | `pdfs/` + `help/`；常用 Pro-Q 4、Pro-C 3、Pro-L 2、Pro-R 2、Pro-MB、Pro-DS、Pro-G、Saturn 2 |
| iZotope | `plugin-docs/izotope/catalog.md` | `articles-index.md` 482 行 + `articles/` 正文；官方帮助中心 403 对自动化，手册要在浏览器/插件内看 |

## 4 硬规则

- **以手册为准**，不要凭记忆写参数范围。
- 手册里的默认值通常是厂商的「保守起点」，不是针对你素材的最优值。
- 插件不同版本参数名会变；回答时标注按哪个版本的手册。
- 手册不含 DAW 里的实际值 —— 本项目无 DAW 控制能力，实际参数需用户自己在插件里读。

## 5 响度分析的一条替代路径

`plugin-docs/izotope/catalog.md` 里提到用 `fender-studio-mcp` 的 `audio_analyze` 测响度 —— **该能力已不在本技能内**。
本地替代：`python scripts/audio/audio_cli.py loudness <file>`（BS.1770-4，见 `04-audio-cli.md`）。
