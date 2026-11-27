# 混音知识层总览

> 覆盖用户列出的全部混音来源，并与插件文档、DAW MCP 打通。

## 1. 来源地图

| 来源 | 类型 | 主要贡献 | 本技能位置 |
|---|---|---|---|
| iZotope Learn（482 篇） | 厂商教程 | 增益分级、EQ、压缩、空间、母带、响度、修复 | `plugin-docs/izotope/` |
| Waves Support + 254 份 PDF | 厂商支持/手册 | 插件参数、安装激活、DAW 集成、插件链 | `plugin-docs/waves/` |
| arrrnmp/motion-design | Agent Skill | 可测量的混音/母带规则、`mix_report.py`、交付检查 | `motion-design-mixing.md` + `upstream/motion-design/` |
| rashee1997/music-generator | Agent Skill + Python 引擎 | 生成→混音→母带→心理声学门禁的完整管线 | `music-generator.md` + `upstream/music-generator/` |
| vezril/claude-toolkit（cubase-13） | Agent Skill | Cubase 混音台、路由、响度、导出、母带链 | `cubase-13-mixing.md` + `upstream/claude-toolkit/` |
| ibrokhimel/claude-music-skills | 7 个 Agent Skills | FL Studio 混音/母带、和声、旋律、鼓、808、编曲 | `claude-music-skills.md` + `upstream/claude-music-skills/` |
| JefroB/Electronic-Music-Genre-Skills | 28 组流派知识 | 流派 BPM、编曲、能量、混音基准、音色 | `genre-catalog.md` + `upstream/genre-skills/` |
| popstas/reaper-daw-agent | REAPER 实战 | 人声+吉他录音/混音、JSFX、响度、渲染 | `reaper-daw-agent.md` + `upstream/reaper-daw-agent/` |
| 人声编辑综合 | Agent 工作流 | comping、人声音准修复、Melodyne 音高工具、人声节奏/时值修复、Melodyne Timing | `vocal-editing-agent.md` |
| 本技能综合 | 跨来源 | 统一原则、起手值、检查清单 | `00-principles.md` |

## 2. 怎么读

```
先读 00-principles.md        # 建立统一心智模型
再按来源深入：
  iZotope → plugin-docs/izotope/catalog.md + articles/
  Waves   → plugin-docs/waves/catalog.md + PDF
  具体 DAW → cubase-13-mixing.md / reaper-daw-agent.md（本技能不含 DAW/MCP 控制面）
  具体流派 → genre-catalog.md
  自动化混音 → music-generator.md + motion-design-mixing.md
```

## 3. 重要原则

- **没有分轨只能母带，不能混音。**
- **先静态平衡，再 EQ/压缩。**
- **低频单声道，宽度留给高频。**
- **混响/延迟放 send，不插干声/总线。**
- **响度是交付设置，不是质量。**
- **测量用数字，判断用耳朵；两者都要。**

## 4. 文件清单

| 文件 | 内容 |
|---|---|
| `00-principles.md` | 跨来源混音/母带核心原则 |
| `00-index.md` | 本文件 |
| `motion-design-mixing.md` | Motion Design 的完整混音/母带原文 |
| `music-generator.md` | 生成式音乐管线与质量门 |
| `music-generator-readme.md` | 上游 README 原文 |
| `music-generator-agents.md` | 上游 AGENTS 规则原文 |
| `cubase-13-mixing.md` | Cubase 13 混音/母带原文 |
| `claude-music-mix-master.md` | FL Studio 混音/母带 Skill 原文 |
| `claude-music-skills.md` | 7 个音乐 Skill 索引 |
| `genre-catalog.md` | 28 组电子乐流派目录 |
| `reaper-daw-agent.md` | REAPER 人声+吉他实战原文 |
| `vocal-editing-agent.md` | Agent 人声调音与节奏修复工作流；链接 Celemony/iZotope/DAW 官方文档、Wiki 和专业教程 |
