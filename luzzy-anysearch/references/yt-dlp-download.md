# 用 yt-dlp 下载 B站 视频（补充路线）

> 本文件是 `scripts/bili.mjs download` 之外的**第二条平行下载路线**。两条都走 B站 官方 `playurl` 接口，不是破解；会员档位一样需要登录态。
> 适用场景：想看完整档位表、想按格式 id 精确挑选、要大会员档位、要批量/合集/断点续传，或机器上已有 yt-dlp 顺手用。

## 1. 命令

```powershell
# 列出全部可用档位（带 FPS、码率、预估体积）
yt-dlp --no-warnings -F "<BV号或 https://www.bilibili.com/video/BVxxxx>"

# 按格式 id 精确下载（30080 = 1080P 视频，30280 = 最高码率音频）
yt-dlp -f "30080+30280" --merge-output-format mp4 -o "out.mp4" "<URL>"

# 只下视频、不要音轨（做二创/换音轨时常用）
yt-dlp -f 30080 --merge-output-format mp4 -o "v1080.mp4" "<URL>"

# 带登录态（大会员档位）
yt-dlp --cookies-from-browser edge -F "<URL>"
```

- 实测环境：yt-dlp **2026.08.19**。`-F` 输出里的 `FPS` 列就是真实帧率，`FILESIZE` 是预估值，`ID` 是 B站 的流 id。
- **格式 id = 30000 + qn**：`30064`=720P(64)、`30080`=1080P(80)、`30077`=1080P HEVC、`30016`=360P(16)；音频固定 `30216`(34k)/`30232`(72k)/`30280`(123k)，都是 m4a(mp4a)。与 `references/api.md` §6 的 qn 表一一对应。
- 每个视频档位都是 **video-only（DASH）**，必须自己配 audio id，否则下载结果**没有声音**。合并需要 ffmpeg（本机已装 Gyan.FFmpeg）。
- 不确定选哪个时看 `TBR` 列，别只看分辨率（见 §3）。

## 2. 档位清单长什么样（2026-11-01 实测，未登录）

样本 `BV11asheUELH`（门尼《红绣花（Red）》，稿件 dimension 3840x2160、时长 235s）：

| ID | 分辨率 | FPS | 码率 | 编码 | 备注 |
| --- | --- | --- | --- | --- | --- |
| 30080 | 1920x1080 | 25 | 977k | avc1.640032 (H.264) | 未登录可下的最高档 |
| 30077 | 1920x1080 | 25 | 379k | hev1.1.6.L150 (HEVC) | 码率反而更低 |
| 100026 | 1920x1080 | 25 | 327k | av01.0.00M.10 (AV1) | 码率最低 |
| 30064 | 1280x720 | 25 | 457k | avc1.640028 | 720P |
| 30280 | audio only | — | 123k | mp4a.40.2 | 配上面任一档位 |

未登录时终端会先打一行提示：

```
Format(s) 4K 超高清, 1080P 高码率 are missing; you have to become a premium member to download them.
```

意思是这两个档位**根本不出现在列表里**（不是下载失败），要登录且账号是大会员才可见。

## 3. 三个反直觉的坑（都实测过）

1. **1080P 三档码率倒挂**：H.264 977k > HEVC 379k > AV1 327k。
   低播放量/非会员稿件的新编码档会被压得更狠，**不要默认选 HEVC/AV1**，也不要相信"新编码=更清晰"。先看 `TBR`。
2. **B站 没有"插帧档"**：档位 FPS 跟随源帧率。源是 25fps 拍摄/制作，则**所有档位（含会员的 4K、1080P 高码率）都是 25fps**。看到"这个视频有没有 60fps 版"的答案通常是"没有"，只能后期转（§5）。
3. **文件名和网页标签会骗人**：真实案例——名为「xxx（原唱官方MV）.mp4」的文件，ffprobe 出来是 1280x720 / 25fps / 455kbps / `Packed by Bilibili XCoder`，其实就是网页版 720P 转码。**先 `-F`，下载后 `ffprobe`**。

## 4. 下载后必做的三项复核

```powershell
# ① 真实参数（分辨率/帧率/码率/编码，别信文件名）
ffprobe -v error -select_streams v:0 -show_entries stream=codec_name,profile,width,height,r_frame_rate,bit_rate,pix_fmt -of default=nw=1 out.mp4

# ② 抽帧看水印 / 看是不是"假高清"（同时间点把 720p、1080p 并排比）
ffmpeg -v error -y -ss 120 -i out.mp4 -frames:v 1 f1080.png
ffmpeg -v error -y -ss 120 -i old720.mp4 -frames:v 1 f720.png
ffmpeg -v error -y -i f720.png -i f1080.png -filter_complex hstack cmp.png

# ③ 全片解码自检（有坏帧/截断会报错）
ffmpeg -v error -i out.mp4 -f null -
```

网页版 1080P 一般**无水印**；搬运稿、录屏稿、带平台 logo 的转码稿则可能有，抽帧确认最稳。

## 5. 源没有 60fps 档时怎么办（≥60fps 交付要求）

```powershell
# 帧复制：25 -> 60，每帧重复约 2.4 次（PowerShell 续行用反引号，cmd 里才是 ^）
ffmpeg -i v1080.mp4 -vf "fps=60" -c:v libx264 -preset slow -crf 14 `
  -profile:v high -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 `
  out60.mov
```

- **不要默认上 minterpolate**：实测同样 6s 片段，`fps=60` 帧复制 4.6s，`minterpolate(mci+aobmc+bidir+vsbmc)` 168.4s（慢约 36 倍，全片要一个多小时），且对低码率成片/动画素材容易糊边、抖动。只有当素材本身是高码率实拍、且用户明确要"真实 60fps 观感"时才考虑。
- 帧复制能满足交付参数（`r_frame_rate=60/1`），但**画面真实动态仍是源帧率**——交付说明里要写清楚，别让用户误以为是原生 60fps。
- 帧复制后码率上升；对"本身已是低码率转码"的源，CRF 14~16 + preset slow 基本不引入可见损失。25→60 的全片开销参考：1080p、16 核，约 1.5~2 分钟/4 分钟素材。

## 6. 登录态与大会员档位

- `--cookies-from-browser edge|chrome|firefox`（yt-dlp 自带 v10/v11 解密，不用自己写）。
- **先确认浏览器里到底有没有登录，再折腾解密**：
  - 实测反例：Edge 的 Cookies 库里 bilibili.com 有 18 条 cookie，但全是 v20 匿名态（`buvid3`/`buvid4`/`_uuid`/`b_nut`…），**没有 `SESSDATA`、`DedeUserID`、`bili_jct`** → 说明该浏览器根本没登录 B站，`--cookies-from-browser` 也拿不到会员档。
  - 快速判断：解出 cookie 后看有没有 `SESSDATA`；更简单的是直接看浏览器右上角是否已登录。
- 浏览器正在运行时 Cookies 库被独占（`The process cannot access the file ... because it is being used by another process`）：
  - `--cookies-from-browser` 是复制到临时目录再读的，通常能绕过；仍失败就**退出浏览器**再跑。
  - 不想退出：用 WMI 建 VSS 快照再读（`Get-WmiObject Win32_ShadowCopy` / `wmic shadowcopy call create Volume='C:'`），从 `\\?\GLOBALROOT\Device\HarddiskVolumeShadowCopyN\...` 取 `Cookies` + `Local State`。本机 2026-11 实测可行（脚本见当时的一次性工具，不必复用）。
- 拿不到大会员档位时**如实告知用户**："4K/1080P 高码率需要大会员登录态"，不要用插值/拉伸伪装成高清。

## 7. 和 `bili.mjs download` 的分工

| 场景 | 用 |
| --- | --- |
| 顺手下一个能看的视频（脚本一把梭，自动挑最高码率） | `node scripts/bili.mjs download <BV> --qn 80` |
| 只要 AI 字幕 / 评论 / 元数据 | `bili.mjs`（yt-dlp 只给 UP 主上传的 CC 字幕，拿不到 B站 AI 字幕） |
| 想看完整档位表、精确指定格式 id、做二创素材 | `yt-dlp -F` + `-f <id>` |
| 批量 / 合集 / 断点续传 / 只要音轨 | `yt-dlp`（`--playlist-items`、`-x --audio-format wav` 等） |

> `bili.mjs download` 内部按 `bandwidth` 降序取流，因此同样会选中 977k 的 H.264 而不是 HEVC/AV1，与本文件 §3 的结论一致。
