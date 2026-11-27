# Waves 官方支持与插件知识

> 官方支持中心：https://www.waves.com/support
> 插件目录：https://www.waves.com/plugins
> 本技能归档：249 份官方 PDF（`references/plugin-docs/waves/pdfs/`）+ 254 个插件的目录（`catalog.md`）。

## 1. 支持中心的结构

Waves 支持中心按主题组织，不是 PDF 手册库。主要分区：

| 分区 | 内容 | 官方入口 |
|---|---|---|
| 技术规格 | 系统要求、支持宿主、Apple Silicon、采样率、平台 | `/support/tech-specs/system-requirements`、`/supported-hosts`、`/sample-rate-support` |
| 安装与激活 | Waves Central、离线安装、升级、旧系统、授权迁移 | `/support` 下安装/激活文章 |
| 排障 | Demo 模式、安装失败、设备掉线、Waves Central 错误、COSMOS 问题 | `/support` 下 Troubleshooting |
| 在 DAW 中找插件 | Ableton Live、FL Studio、Logic Pro、Pro Tools、REAPER、Studio One | `/support` 下 DAW-specific 指南 |
| 设置技巧 | 预设、MIDI 控制、CPU 性能、Sync Vx 等 | `/support` 下 Setup Tips |
| 产品专属 | OVox、eMotion LV1、SuperRack、SoundGrid、Nx、Online Mastering | 各自知识库 |

**重要**：Waves 没有统一的公开 PDF 手册目录；`waves.com/support/manuals` 返回 404。每份 User Guide 以 `https://www.waves.com/1lib/pdf/plugins/<slug>.pdf` 形式提供。

已归档：`tech-specs_system-requirements.md`、`tech-specs_supported-hosts.md`（官方页面原文）。

## 2. 安装与激活

### 2.1 正常流程

1. 注册/登录 Waves 账号。
2. 下载 **Waves Central**（官方唯一安装器）。
3. 在 Waves Central 登录，进入 `Install Products`。
4. 选择插件/套装与版本（V14/V15 等），选择 VST3/AU/AAX。
5. 安装后重启 DAW，重新扫描插件。
6. 授权：本机授权或 iLok（视产品）。

### 2.2 常见问题

| 现象 | 原因 | 处理 |
|---|---|---|
| 插件显示 Demo 模式 | 未激活/授权未同步/设备变更 | 在 Waves Central 重新激活；检查 iLok/设备 |
| 安装失败 | 权限/磁盘/杀软/旧版本残留 | 以管理员运行、清理旧版、查 Waves Central 日志 |
| DAW 里找不到插件 | 扫描路径/格式不匹配 | 确认 VST3/AU/AAX 路径，重启并重扫 |
| 电脑显示为断开设备 | 设备指纹变化/授权迁移 | 在 Waves Central 重新授权 |
| CPU 过高 | 插件实例过多/高过采样 | 冻结/打印、降低过采样、增加缓冲 |
| 44.1/48 kHz 问题 | 工程采样率与插件支持不匹配 | 查 sample-rate-support；统一工程采样率 |
| 4K 显示问题 | HiDPI 缩放 | 查 “Waves Plugins on 4K Displays” |

### 2.3 试用

- 安装后可在 Demo 模式试用，音频会周期性静音（所有插件同步）。
- 试用不需要单独申请；通过 Waves Central 安装即可。
- 正式授权后 Demo 静音消失。

## 3. 插件分类（按混音角色）

254 个插件覆盖以下角色（完整名称见 `catalog.md`）：

| 角色 | 代表插件 | 用途 |
|---|---|---|
| 通道条 | Scheps Omni Channel、SSL E/G、API 2500/550、Abbey Road TG | 一体式 EQ/压缩/染色 |
| EQ | F6、H-EQ、RS56、GEQ、Linear Phase EQ | 修正/塑形/动态 EQ |
| 压缩 | CLA-2A/3A/76、API 2500、SSL G-Master、H-Comp、R-Comp | 人声/鼓/总线 |
| 限制/母带 | L1/L2/L3/L4、MaxxVolume、MV2 | 峰值/响度 |
| 混响 | H-Reverb、TrueVerb、RVerb、IR-L、Abbey Road Chambers/Plates | 空间 |
| 延迟 | H-Delay、SuperTap、Doubler | 节奏/厚度 |
| 调制 | Enigma、MetaFlanger、MondoMod、Rotor | 创意 |
| 失真/饱和 | Abbey Road Saturator、J37、Kramer Tape、Redd | 染色 |
| 人声 | CLA Vocals、OVox、Waves Tune、Silk Vocal、Vocal Rider | 人声链 |
| 修复 | Clarity Vx、NS1、X-Noise、X-Crackle、X-Click | 降噪/修复 |
| 低频 | MaxxBass、Renaissance Bass、Submarine | 低频增强 |
| 立体声 | S1 Stereo Imager、PS22、Center | 宽度/相位 |
| 现场/SoundGrid | eMotion LV1、SuperRack、MultiRack | 现场/低延迟 |
| 乐器 | Codex、Electric Grand、Grand Rhapsody 等 | 音源 |

## 4. 典型混音链（Waves 视角）

### 4.1 人声

```
HPF (F6/H-EQ) → DeEsser/Sibilance → CLA-2A 或 R-Vox → EQ 修正
→ 压缩（CLA-76 可选）→ 饱和（Abbey Road Saturator 轻量）
→ 发送：H-Reverb / H-Delay
```

### 4.2 鼓组

```
Kick: API 2500/CLA-76 → EQ → 饱和
Snare: CLA-76 → EQ → 混响 send
Drum bus: SSL G-Master 轻压缩 → Kramer Tape 轻染色
```

### 4.3 总线/母带

```
SSL G-Master（1.5:1–2:1，1–2 dB GR）
→ 轻 EQ（LinEQ/RS56）
→ L2/L3/L4 限制（ceiling −1 dBTP）
→ 计量（WLM/Insight 等）
```

### 4.4 低频

```
Kick 与 Bass 分轨；MaxxBass 只给 Bass 的高次谐波
侧链：kick→bass 3–6 dB，attack 1–5 ms，release 80–150 ms
低频单声道 <120 Hz
```

## 5. 参数与 MCP

- Waves 插件在 DAW 中通常暴露参数名（Frequency、Threshold、Ratio、Attack、Release、Makeup、Mix 等）。
- `live_plugin_params` 对第三方插件可能无法枚举全部参数；先读，读不到就按 PDF 手册给用户手动设置步骤。
- 设置时优先用显示文本（如 `"2.0:1"`、`"-3.0 dB"`）。
- 需要 A/B：`live_plugin_snapshot` 保存/恢复；或旁路 `live_bypass_insert`。

## 6. 官方 PDF 使用

1. 在 `catalog.md` 找插件名 → slug。
2. 打开 `pdfs/<slug>.pdf`。
3. 查：信号流、参数范围、默认值、侧链、Meter、预设。
4. 把参数写进 DAW 时，一次只改一个插件，改完读回。

## 7. 注意

- Waves 版本更新快；PDF 可能对应旧版，参数名/范围以当前插件为准。
- 插件授权/安装问题不在 MCP 范围内；先让用户在 Waves Central 处理。
- SoundGrid/现场产品与 Studio One 的集成方式不同，查对应产品知识库。
