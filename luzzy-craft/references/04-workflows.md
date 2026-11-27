# 04 · 端到端配方

> 下面每条都在 2026-11-15 用本工作区的二进制实跑过（命令行 + 产物大小）。
> 路径统一用 `$R = D:\.Luzzy\Tool\.skills\luzzy-craft`。

```powershell
$R = "D:\.Luzzy\Tool\.skills\luzzy-craft"
$W = "$R\ArtCraft-Workspace\work"      # 临时产物放这里（PhotoCraft 也在这类目录里）
New-Item -ItemType Directory -Force $W | Out-Null
```

## Word 文档（docx）

### 从模板批量出稿（推荐：脚本）

`job.json`（相对路径按**脚本所在目录**解析）：

```json
{
  "template": "sample",
  "commands": [
    { "command": "select.text", "params": { "text": "Membership" } },
    { "command": "format.bold" },
    "caret.docEnd",
    { "command": "text.insert", "params": { "text": "\n\n附：本段由 Agent 追加。" } }
  ],
  "save": ["out.docx", "out.pdf"]
}
```

```powershell
.\WordCraft\wordcraft-cli.exe run --script $W\job.json
.\WordCraft\wordcraft-cli.exe text $W\out.docx        # 回读校验
.\WordCraft\wordcraft-cli.exe info $W\out.docx
```

实测：`.docx` 10,648 B + `.pdf` 75,988 B，`text` 回读中文/英文无损。

**模板名**：`blank` / `sample` / `letter` / `resume` / `report`（MCP `new_document` 同名单）。

### 已有文档改后导出

```powershell
.\WordCraft\wordcraft-cli.exe run --file $W\in.docx `
  --cmd 'review.trackChanges={"value":true}' `
  --cmd 'select.text={"text":"旧标题","occurrence":1}' `
  --cmd 'text.delete' `
  --cmd 'text.insert={"text":"新标题"}' `
  --author "Agent (copyedit)" `
  --cmd 'file.saveAs={"path":"D:/work/out.docx"}' `
  --cmd 'file.exportPdf={"path":"D:/work/out.pdf"}'
```

两个坑（都实测过）：

- `select.text` 只移动选区，**不删内容**；`text.insert` 只在光标处插入。要替换就配 `text.delete`。
- `--save` **只认最后一次**（给两次只写后一个）。一次跑出 docx + pdf 用
  `file.saveAs` + `file.exportPdf` 两条命令，或改用 `--script` 的 `"save": [out.docx, out.pdf]`。

注意：`review.trackChanges` **不给 `value` 就是切换**——在已开启修订的文档里会把它关掉。

### 转 PDF / 出图质量闸门

```powershell
.\WordCraft\wordcraft-cli.exe convert in.docx out.pdf
.\WordCraft\wordcraft-cli.exe convert in.docx page.png            # PNG 只出第一页
.\WordCraft\wordcraft-cli.exe render in.docx page.png --page 2 --scale 2   # 指定页用 render
.\WordCraft\wordcraft-cli.exe convert in.docx out.pdf --strict    # 有画不出的字符 → 不写文件，退出 3
```

### MCP 路数

```text
new_document {kind:"sample"}            → 拿 id
type_text {text:"...", paragraphs:true} → 一个撤销步
get_text {}                             → 回读
save_document {path:".../out.docx"}     → 保存
save_document {path:".../out.pdf"}      → 另存 PDF
```

## 表格（xlsx）

### 建表 + 公式 + 回读

```powershell
.\GridCraft\gridcraft-cli.exe run --sample budget `
  --cmd 'cell.set={"cell":"A1","input":"名称"}' `
  --cmd 'cell.set={"cell":"A2","input":123}' `
  --cmd 'cell.set={"cell":"A3","input":456}' `
  --cmd 'cell.set={"cell":"A4","input":"=SUM(A2:A3)"}' `
  --out $W\t.xlsx --print A1:A4
```

### 样式 + 填充 + 图表

```powershell
.\GridCraft\gridcraft-cli.exe run --in $W\t.xlsx `
  --cmd 'home.bold={"range":"A1:C1"}' `
  --cmd 'cell.set={"cell":"B2","input":"=A2*2"}' `
  --cmd 'edit.fillDown={"range":"B2:B20"}' `
  --cmd 'insert.chart={"range":"A1:B4","type":"column","title":"Test","at":"D2"}' `
  --out $W\t.xlsx --print A1:D10
```

### 读表 / 转格式 / 校验

```powershell
.\GridCraft\gridcraft-cli.exe cat $W\t.xlsx --range A1:D20 --csv
.\GridCraft\gridcraft-cli.exe info $W\t.xlsx
.\GridCraft\gridcraft-cli.exe convert $W\t.xlsx $W\t.csv --sheet Sheet1
.\GridCraft\gridcraft-cli.exe check $W\t.xlsx          # 计算 oracle + 往返保真，有差异退出 1
.\GridCraft\gridcraft-cli.exe eval "=PMT(5%/12,360,-300000)"
```

**坑**：`range.setValues` 默认会把长得像数字/日期的字符串转类型；要原样保留文本就 `parse:false`。
导入 `.xls/.xlsb/.ods` 只拿数据，需另存 `.xlsx`。

## 演示文稿（pptx）

### 从零做几页

```powershell
.\DeckCraft\deckcraft-cli.exe run `
  --cmd 'slide.new={"layout":"title","title":"Q3 汇报","body":"2026 Q3"}' `
  --cmd 'slide.new={"layout":"titleAndContent","title":"关键指标","body":"收入 +18%\n成本 -4%"}' `
  --save $W\deck.deckcraft
```

`layout` 可写版式名或类型名：`title`、`titleAndContent`、`sectionHeader`、`twoContent`、
`comparison`、`titleOnly`、`blank`、`contentWithCaption`、`pictureWithCaption`。
（也可用 `info` 里 `layouts[].name` 的完整名，如 `Title Slide`。）

### 看结构 / 出预览图

```powershell
.\DeckCraft\deckcraft-cli.exe info $W\deck.deckcraft
.\DeckCraft\deckcraft-cli.exe render $W\deck.deckcraft --all --scale 1 $W\slides\    # 每页 slide-01.png…
.\DeckCraft\deckcraft-cli.exe render $W\deck.deckcraft --slide 2 $W\s3.png            # 单页（索引从 0 起）
.\DeckCraft\deckcraft-cli.exe describe slide.new
```

`render` 的 `--scale` 是**每点像素数**，默认 2（960×540 的页 → 1920×1080）。

**版式名**用 `info` 里的 `layouts[].name`（内置 11 个，如 `Title Slide`、`Title and Content`、`Section Header`）。
`.pptx` 往返有特性损失，原生 `.deckcraft` 是无损的。

### 出 PDF / GIF

```powershell
# 扩名决定格式：.deckcraft .pptx .pdf .txt/.md(大纲) .png/.jpg(首屏) .gif(逐页一帧)
.\DeckCraft\deckcraft-cli.exe convert $W\deck.deckcraft $W\deck.pdf
.\DeckCraft\deckcraft-cli.exe convert $W\deck.deckcraft $W\deck.pptx
.\DeckCraft\deckcraft-cli.exe convert $W\deck.deckcraft $W\deck.gif

# 或走命令通道（可指定 PDF 版式、GIF 参数）
.\DeckCraft\deckcraft-cli.exe run --cmd 'file.export={"path":"D:/x/deck.pdf"}' --save $W\deck.deckcraft
```

## PDF

```powershell
$P = ".\PdfCraft\pdfcraft-cli.exe"

& $P info   $W\doc.pdf                          # 页数、加密、表单、书签、PDF/A 级别
& $P text   $W\doc.pdf                          # 抽文本
& $P render $W\doc.pdf --page 1 --dpi 150 --out $W\p1.png

& $P combine a.pdf b.pdf --out $W\all.pdf
& $P extract $W\all.pdf --pages 1,3,5-8 --out $W\sel.pdf
& $P split   $W\all.pdf --every 1 --out-dir $W\pages\
& $P edit    $W\all.pdf --out $W\rot.pdf --rotate 1:90 --delete 2 --move 5:1

& $P audit  $W\doc.pdf        # 找假涂黑（有就退出 1）
& $P check  $W\            # 批量健康检查
& $P batch  $W\scans\ --steps ocr,optimize --out-dir $W\ocr\ --language chi_sim --ocr-all-pages
```

`edit` 的选项**按顺序执行**，页号指执行到该选项时的文档。

### 复杂操作走工具通道

`run` 每次调用都是**独立进程**，文档不会跨调用保留（`run doc_info doc=1` 单独跑会报
`no open document with id 1`）。多步必须写成脚本，一次进程内跑完：

```json
[
  {"tool": "doc_open",    "args": {"path": "job-out.pdf"}},
  {"tool": "redact_mark", "args": {"doc": 1, "page": 1, "rects": [[10,10,200,60]], "code_set": ["(b)(6)"]}},
  {"tool": "redact_apply","args": {"doc": 1}},
  {"tool": "doc_save",    "args": {"doc": 1, "path": "redacted.pdf"}}
]
```

```powershell
& $P run --script $W\steps.json --root $W --report     # 相对路径按 --root 解析
```

单步调试可以一次跑一条（每次自包含，自己带 `doc_open`）：

```powershell
& $P tools                                   # 208 个工具 + JSON Schema（找工具名与参数）

& $P run doc_open path="$W/doc.pdf" --root $W            # → {"doc": 1, "pages": …}
& $P run redact_mark doc=1 page=1 rects='[[10,10,200,60]]' code_set='["(b)(6)"]' --root $W
& $P run redact_apply doc=1 --root $W
& $P run doc_save doc=1 path="$W/redacted.pdf" --root $W
```

参数名写错会直接告诉你可用的名字：`doc_info: unknown argument "file" (expected: doc)`。

## 图片

```powershell
$I = ".\PhotoCraft\photocraft-cli.exe"

# 读结构（尺寸/模式/位深/图层树）
& $I info $W\art.psd

# 格式转换
& $I convert $W\art.psd $W\art.png
& $I convert $W\art.png  $W\art.webp

# 多步：新建 → 填充 → 导出（--cmd 与 --params 成对，按顺序出现）
& $I run --new '{"width":1920,"height":1080,"mode":"rgb","background":"white"}' `
  --cmd edit.fill --params '{"color":"#101014"}' `
  --out $W\bg.png

# 批量：对目录里每张图套同一动作列表
& $I batch --actions actions.json --in $W\in --out $W\out
& $I batch --actions set.atn --action "Resize 2000" --in $W\in --out $W\out
```

`--new` 的 `mode` 只认 `rgb` / `gray` / `grayscale` / `cmyk` / `lab`（写 `rgb8` 会报错）。
`actions.json` 形状：`{"actions":[{"name":"…","steps":[{"command":"edit.fill","params":{"color":"#101014"}}]}]}`，
也可直接是 `[{"command":…}]` 列表或 droplet 文件。

**MCP/Agent 场景必须走沙箱**：文件放 `ArtCraft-Workspace/`，路径用 `/`。

## 视频

```powershell
$F = ".\FilmCraft\filmcraft-cli.exe"

& $F probe $W\clip.mp4                     # 媒体信息（时长/帧率/编码/MXF 细节）
& $F --project $W\proj.fcproj inspect      # 工程树 / 活动序列
& $F import $W\a.mp4 $W\b.mp4              # 导入素材（配合 --project 持久化）
& $F export $W\out.mp4 --format h264 --quality 80
& $F export --list-presets                 # 列预设
& $F exec file.newSequence '{"name":"Reel1"}'
```

**关键坑（实测）**：`exec` 每次调用都是**独立会话**，跑完就丢。
要把改动留下必须 `--project <p.fcproj>` 且加 `--save` / `--save-as`：

```powershell
& $F exec file.newProject '{"name":"Persist"}' --save-as $W\proj.fcproj
& $F --project $W\proj.fcproj inspect project      # name = "Persist"
```

多步批量用 `run script.jsonl`（一个进程内顺序执行，`file.exportMedia` 会等文件写完）：

```text
# steps.jsonl
{"id":"file.newSequence","params":{"name":"Reel1"}}
{"id":"file.importMedia","params":{"path":"D:/media/a.mp4"}}
{"id":"file.exportMedia","params":{"path":"D:/out/a.mp4","format":"h264"}}
```

## 音频

```powershell
$S = ".\SoundCraft\soundcraft-cli.exe"

& $S info $W\song.wav                      # 采样率/位深/声道/时长
& $S convert $W\a.wav $W\a48.wav           # 重采样/改位深/归一化
& $S plugins                                # 30 个内置插件 id

& $S run --demo `
  --cmd 'mix.volume={"track":"Kick","db":-6}' `
  --save $W\mix.scraft --bounce $W\mix.wav
```

实测：`--demo` 5 轨 11 个片段，`.scraft` 保存成功。

加插件、自动化、导入 MIDI 都走 `execute`/`run --cmd`：

```powershell
& $S describe file.bounce_mix      # 看参数：{path, format?: wav|aiff|flac, bit_depth?, start?, end?, normalize?, dither?, fold_down?}
& $S run --in $W\mix.scraft --cmd 'file.bounce_mix={"path":"' + ($W -replace '\\','/') + '/mix.wav","format":"wav","bit_depth":24}'
```

## 跨工具流水线

### 数据 → 文档 → PDF

```powershell
# 1) GridCraft 出表
.\GridCraft\gridcraft-cli.exe run --sample sales --cmd 'home.bold={"range":"A1:C1"}' --out $W\data.xlsx
# 2) WordCraft 建报告（表格数据可由 Agent 先 cat 出来再插）
.\WordCraft\wordcraft-cli.exe run --template report --cmd 'text.insert={"text":"季度小结"}' --save $W\report.docx --save $W\report.pdf
# 3) PdfCraft 收尾：合并附录
.\PdfCraft\pdfcraft-cli.exe combine $W\report.pdf $W\appendix.pdf --out $W\final.pdf
```

### 图片 → 演示

```powershell
.\PhotoCraft\photocraft-cli.exe convert $W\hero.psd $W\hero.png
.\DeckCraft\deckcraft-cli.exe run `
  --cmd 'slide.new={"layout":"title","title":"封面"}' `
  --cmd 'insert.picture={"path":"D:/x/hero.png","rect":[100,200,800,450]}' `
  --save $W\deck.deckcraft
```

`insert.picture` 的参数是 `path`（或 `data` base64）+ 可选 `name`、`rect: [x,y,w,h]`。

### 视频 + 音频成片

```powershell
.\SoundCraft\soundcraft-cli.exe run --in $W\mix.scraft --bounce $W\mix.wav
# FilmCraft 里把 mix.wav 作为配乐轨导入，再导出
.\FilmCraft\filmcraft-cli.exe --project $W\proj.fcproj run steps.jsonl --save
```

## 验证清单（每次交付前）

```powershell
# 1) 文件真的存在且大小合理
Get-ChildItem $W\out.* | Select-Object Name,Length

# 2) 回读内容
.\WordCraft\wordcraft-cli.exe text  $W\out.docx | Select-Object -First 5
.\GridCraft\gridcraft-cli.exe cat   $W\out.xlsx --range A1:D10
.\PdfCraft\pdfcraft-cli.exe text    $W\out.pdf | Select-Object -First 5

# 3) 视觉确认
.\PdfCraft\pdfcraft-cli.exe render $W\out.pdf --page 1 --dpi 96 --out $W\preview.png

# 4) 结构/保真
.\GridCraft\gridcraft-cli.exe check $W\out.xlsx
.\PdfCraft\pdfcraft-cli.exe audit  $W\out.pdf
```
