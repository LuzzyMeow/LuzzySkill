# REAPER 人声+吉他混音实战（reaper-daw-agent）

> 完整原文：`references/mixing/reaper-daw-agent.md`；上游：`references/upstream/reaper-daw-agent/`。
> 这是真实项目记录（俄语），包含设备、模板、测量、失败与修正，非常有参考价值。

## 1. 信号链

```
ATR2100x-USB ──USB──┐
                    ├── macOS 聚合设备 "guitar and mic" ── REAPER
NUX Mighty Air ─USB─┘
        ↑
  耳机插在麦克风 mini-jack
```

- 聚合设备：4 进 / 4 出，48 kHz。
- 输入 1–2：ATR2100x（麦克风单声道，复制到两通道；项目取单声道输入 1）。
- 输入 3–4：NUX Mighty Air（立体声）。
- 输出 1–2：耳机；输出 3–4：NUX。
- 主时钟 = ATR（监听所在设备）；ATR/NUX 开 drift compensation，主设备关。
- **USB UID 含端口号**：麦克风换 USB 口会变成另一个设备，聚合设备掉输入；固定端口。

## 2. REAPER 设置

```ini
coreaudioindevnew=guitar and mic
coreaudiooutdevnew=guitar and mic
coreaudiosrate=48000
coreaudiosrateuse=1
coreaudioignprojsr=1
coreaudiobs=128
newprojdo=1
newprojtmpl=…/ProjectTemplates/guitar and mic.RPP
```

- 128 样本 ≈ 2.7 ms；两个独立 USB 时钟 + 重采样时 64 会爆。
- 默认模板：`guitar`（立体声 3/4）+ `mic`（单声道 1），48 kHz，录到 `Media/`，带 JSFX 链。
- **用户录干声**：录前 FX 0 关闭链，录后开处理；不要默默“修”。

### 播放速度陷阱

- 加速试听只用 transport 的 play rate，不要改 tempo。
- `TIMELOCKMODE 1`（tempo 绑定 item）时改 tempo 会把 item 拉伸，写入 `PLAYRATE 1.5` 和压缩后的 `POSITION/LENGTH`。
- 模板/工程用 `TIMELOCKMODE 0`：item 跟时间，tempo 不影响。
- 识别：`<ITEM` 块里 `PLAYRATE 1.5`；正常是 1。修复：PLAYRATE=1，POSITION/LENGTH/SNAPOFFS/FADE 第二三字段/MARKER 位置 ×1.5，TEMPO 回 120，SOFFS 不动。

## 3. 工具链

- **Phantom MCP**：`full_diagnostic`、`analyze_masking`、`analyze_loudness`、`compare_to_reference`。
- **Reaper MCP**：桥接实时会话；只有 REAPER 运行时可用。
- **ffmpeg**：切工作段、模拟求和。
- **CLI 渲染**更可靠：`REAPER -renderproject <copy>.rpp`，在副本里写 `RENDER_FILE` 绝对路径、`SAMPLERATE 48000 1 1`、绝对 `FILE` 路径；只开一个 REAPER 实例。
- Phantom 不读 mp3；先转 wav。

## 4. 工程/文件

- 一首歌一个目录 `<Artist> - <Title>/`。
- `.RPP` 在根目录，同名；`RECORD_PATH "Media"` 相对路径。
- 文件名：`<track>-<name>-<YYMMDD>_<HHMM>.wav`；同分钟追加 `-01`。
- 48 kHz/24-bit，吉他立体声约为麦克风两倍大小；约 26 MB/分钟（两轨）。
- 可删：`Media/peaks/`、`Backups/`、手动 `.RPP.bak-*`；**不可删** `Media/*.wav`（唯一原件）。

## 5. 两个真实案例

### 5.1 Princesse Angine - Сиреневая

- 原始：人声 −18.4 LUFS、峰值 0 dBFS、80 样本削波；吉他 −30.8 LUFS、SNR 7.4 dB（麦克风过载、吉他太轻）。
- 处理：吉他 +8 dB trim；软扩展降噪；2 kHz 吉他切 / 2.5 kHz 人声提；人声 −6 dB trim；de-esser 关（无齿音）；ReaVerb 开；总线 `MGA_JSLimiterST` 阈值 −10.5、ceiling −1 dBTP，目标 −14 LUFS。
- 未完成：未听感检查/未渲染；PLR ~19 dB，−14 LUFS 需约 6 dB 峰值削减。

### 5.2 Ольга Арефьева - Мотенька

- 原始：吉他 −19.7 LUFS、峰值 −4.1；人声 −10.7 LUFS、峰值 0、6196 样本最大、86 个削波（3 样本长，分布 80/204 秒）。近距离歌唱导致 125 Hz 与 250 Hz 持平（ proximity effect）。
- 处理：吉他 fader +6→0；吉他 trim −2、人声 −6；人声 HPF 90→100 Hz；人声 `rbj4eq` 250 Hz −3、2.5 kHz +2.5；`presenceeq` 5k→3.6k；吉他 2k −3、2.5k −1.5、6.4k +1.5；压缩阈值 −14；de-esser 关；ReaVerb 开；总线 `MGA_JSLimiterST` 阈值 −2.4、ceiling −1.4 dBTP、release 200、link 75。
- 两版：

| | v1 | v2 |
|---|---|---|
| Integrated | −16.8 LUFS | −13.7 LUFS |
| True peak | −2.9 dBTP | −1.04 dBTP |
| LRA | 2.49 LU | 3.60 LU |
| 动态范围 | 7.5 dB | 10.8 dB |

- v2 stems：吉他 −20.3、人声 −15.8，差 4.5 LU（目标 4–6）。
- 经验：
  - **ffmpeg 模拟求和在链上有压缩时会差几 dB**；第一次后按渲染结果算。
  - **电平用限制器阈值调，不要用 trim 调**：限制器输出 = ceiling − threshold，线性可预测；trim 会改压缩器工作点。
  - **ceiling −1 dBTP 不保证输出 −1 dBTP**：sample clamp 会漏 inter-sample peak；mp3 前用 −1.4。
  - PLR 19 dB 时 −14 LUFS 要削 6 dB；听感扁就抬阈值到 −7…−8，接受更小声。

## 6. Windows 笔记本

- 项目在 `<REAPER_NB_PROJECTS>`，模板 `guitar and mic` 带 `popstas/guitar_noise_gate.jsfx`。
- 无聚合设备：吉他 mono 输入 3，ATR stereo 1/2。
- `reaper-song` 分析器会移植 JSFX DSP，比 ffmpeg 模拟准（“ДДТ - Ветер” 模型 −13.0 vs 渲染 −12.5，ReaVerb 未建模）。

## 7. 可迁移原则

- 先测原始：LUFS、峰值、削波、SNR、频段、掩蔽。
- 麦克风过载/吉他太轻，先修录音，不要用插件硬救。
- 人声与吉他互相让 2–2.5 kHz；不要让两者同频抢。
- 低频 proximity effect 用 HPF + EQ，不要靠压缩。
- 限制器阈值调电平；trim 调音色/工作点。
- 每次渲染后重测；模拟只能粗估。
