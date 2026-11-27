param(
  [Parameter(Mandatory = $true)][string]$In,
  [Parameter(Mandatory = $true)][string]$Out,
  [int]$X = 0, [int]$Y = 0, [int]$W = 0, [int]$H = 0,
  [double]$Scale = 2
)
# crop.ps1 — 裁剪 + 放大截图里的某个区域，用来看清小字/乱码/图标含义。
# 只看整屏截图往往看不清界面细节；放大局部再让模型读图，识别率会高很多。
# 用法：powershell -NoProfile -ExecutionPolicy Bypass -File crop.ps1 -In shot.png -Out zoom.png -X 800 -Y 400 -W 500 -H 300 -Scale 3
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
$img = [System.Drawing.Image]::FromFile((Resolve-Path $In))
try {
  if ($W -le 0) { $W = $img.Width - $X }
  if ($H -le 0) { $H = $img.Height - $Y }
  if ($X + $W -gt $img.Width) { $W = $img.Width - $X }
  if ($Y + $H -gt $img.Height) { $H = $img.Height - $Y }
  $ow = [int]($W * $Scale); $oh = [int]($H * $Scale)
  $bmp = New-Object System.Drawing.Bitmap($ow, $oh)
  $g = [System.Drawing.Graphics]::FromImage($bmp)
  $g.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
  $g.DrawImage($img, (New-Object System.Drawing.Rectangle(0, 0, $ow, $oh)), (New-Object System.Drawing.Rectangle($X, $Y, $W, $H)), [System.Drawing.GraphicsUnit]::Pixel)
  $g.Dispose()
  $bmp.Save($Out, [System.Drawing.Imaging.ImageFormat]::Png)
  $bmp.Dispose()
  'wrote {0} ({1}x{2}, source region {3},{4} {5}x{6} scaled x{7})' -f $Out, $ow, $oh, $X, $Y, $W, $H, $Scale
} finally { $img.Dispose() }
