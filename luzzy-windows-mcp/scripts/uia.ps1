param(
  [Parameter(Mandatory = $true)][ValidateSet('list-windows','foreground','dump','find','invoke','focus','text','value','click-xy')][string]$Action,
  [string]$Title = '',
  [string]$Name = '',
  [string]$Value = '',
  [int]$Max = 150,
  [int]$X = 0,
  [int]$Y = 0,
  [ValidateSet('left','right')][string]$Button = 'left'
)
# uia.ps1 — 用 Windows UI Automation 快速看/点窗口。为什么需要它：
#   windows-mcp 0.8.5 的 Snapshot{use_ui_tree:true} 在本机全桌面遍历约 250 秒；
#   本脚本只遍历指定窗口，通常 1 秒内返回，并给出元素中心坐标。
# 用法：powershell -NoProfile -ExecutionPolicy Bypass -File uia.ps1 -Action dump -Title "ALCOM"
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName UIAutomationClient
Add-Type -AssemblyName UIAutomationTypes
Add-Type -Namespace Win32 -Name Native -MemberDefinition @'
[DllImport("user32.dll")] public static extern System.IntPtr GetForegroundWindow();
[DllImport("user32.dll", CharSet = CharSet.Unicode)] public static extern int GetWindowTextW(System.IntPtr hWnd, System.Text.StringBuilder text, int count);
[DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(System.IntPtr hWnd, out uint pid);
[DllImport("user32.dll")] public static extern bool SetForegroundWindow(System.IntPtr hWnd);
[DllImport("user32.dll")] public static extern bool ShowWindow(System.IntPtr hWnd, int nCmdShow);
[DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
'@
[void][Win32.Native]::SetProcessDPIAware()
$AE = [System.Windows.Automation.AutomationElement]
$TS = [System.Windows.Automation.TreeScope]
$CT = [System.Windows.Automation.ControlType]

function N($v) {
  # 有些顶层窗口（如 DWM/Program Manager）的 BoundingRectangle 是 ±∞ 或 NaN，直接 [int] 会抛异常
  $d = [double]$v
  if ([double]::IsNaN($d) -or [double]::IsInfinity($d)) { return 0 }
  if ($d -gt 2147483647) { return 2147483647 }
  if ($d -lt -2147483648) { return -2147483648 }
  return [int]$d
}

function Get-TopWindows {
  $cond = New-Object System.Windows.Automation.PropertyCondition($AE::ControlTypeProperty, $CT::Window)
  return $AE::RootElement.FindAll($TS::Children, $cond)
}

function Get-ProcName($w) {
  try { return (Get-Process -Id $w.Current.ProcessId -ErrorAction Stop).ProcessName } catch { return '' }
}

function Find-Window([string]$t) {
  $wins = Get-TopWindows
  if (-not $t) {
    $h = [int][Win32.Native]::GetForegroundWindow()
    foreach ($w in $wins) { if ($w.Current.NativeWindowHandle -eq $h) { return $w } }
    throw 'no window title given and foreground window not found in UIA list'
  }
  $hits = New-Object System.Collections.ArrayList
  # 1) 先按窗口标题匹配（更精确）
  foreach ($w in $wins) { if ($w.Current.Name -like ('*' + $t + '*')) { [void]$hits.Add($w) } }
  # 2) 标题没命中就按进程名匹配；有些窗口标题为空或只显示动态内容
  if ($hits.Count -eq 0) {
    foreach ($w in $wins) { if ((Get-ProcName $w) -like ('*' + $t + '*')) { [void]$hits.Add($w) } }
  }
  if ($hits.Count -eq 0) { throw ('no window matching: ' + $t) }
  if ($hits.Count -eq 1) { return $hits.Item(0) }
  $labels = foreach ($w in $hits) { 'pid={0} title="{1}"' -f $w.Current.ProcessId, $w.Current.Name }
  throw ('ambiguous window matching "' + $t + '": ' + ($labels -join '; '))
}

function Get-UniqueElement($els, [string]$filter) {
  if ($els.Count -eq 0) { throw ('no element matching: ' + $filter) }
  if ($els.Count -eq 1) { return $els.Item(0) }
  $labels = foreach ($e in $els) { 'type={0} name="{1}" id="{2}"' -f $e.Current.ControlType.ProgrammaticName, $e.Current.Name, $e.Current.AutomationId }
  throw ('ambiguous element matching "' + $filter + '": ' + ($labels -join '; '))
}

function Assert-Actionable($e) {
  if (-not $e.Current.IsEnabled) { throw ('element is disabled: ' + $e.Current.Name) }
  if ($e.Current.IsOffscreen) { throw ('element is offscreen; scroll or expand and re-query: ' + $e.Current.Name) }
}

function Format-El($e, $i) {
  $r = $e.Current.BoundingRectangle
  $cx = N ($r.X + $r.Width / 2); $cy = N ($r.Y + $r.Height / 2)
  $en = if ($e.Current.IsEnabled) { 'on' } else { 'off' }
  $off = if ($e.Current.IsOffscreen) { ' offscreen' } else { '' }
  return ('{0,3} | {1} | {2} | center={3},{4} | {5}x{6} | {7}{8}' -f $i, $e.Current.ControlType.ProgrammaticName.Replace('ControlType.', ''), $e.Current.Name, $cx, $cy, (N $r.Width), (N $r.Height), $en, $off)
}

function Get-Elements($win, [string]$filter) {
  $all = $win.FindAll($TS::Descendants, [System.Windows.Automation.Condition]::TrueCondition)
  $want = @('Button','Edit','MenuItem','TabItem','ListItem','TreeItem','CheckBox','RadioButton','ComboBox','Hyperlink','Document','SplitButton','Text','ToolBar','Window','Custom')
  $res = New-Object System.Collections.ArrayList
  for ($i = 0; $i -lt $all.Count; $i++) {
    $e = $all.Item($i)
    $t = $e.Current.ControlType.ProgrammaticName.Replace('ControlType.', '')
    if ($want -notcontains $t) { continue }
    $n = $e.Current.Name
    if ($t -eq 'Custom' -or $t -eq 'Window' -or $t -eq 'ToolBar') { if (-not $n) { continue } }
    if ($t -eq 'Text' -and (-not $n -or $n.Length -gt 90)) { continue }
    if ($filter -and ($n -notlike ('*' + $filter + '*')) -and ($e.Current.AutomationId -notlike ('*' + $filter + '*'))) { continue }
    [void]$res.Add($e)
  }
  return ,$res
}

switch ($Action) {
  'list-windows' {
    'proc | title | pid | state | rect'
    $h = [int][Win32.Native]::GetForegroundWindow()
    foreach ($w in Get-TopWindows) {
      $r = $w.Current.BoundingRectangle
      $procId = $w.Current.ProcessId
      $pname = Get-ProcName $w
      $fg = if ($w.Current.NativeWindowHandle -eq $h) { ' <== FOREGROUND' } else { '' }
      $p = $null; $state = 'Unknown'
      if ($w.TryGetCurrentPattern([System.Windows.Automation.WindowPattern]::Pattern, [ref]$p)) { $state = $p.Current.WindowVisualState.ToString() }
      $empty = if ((N $r.Width) -eq 0 -or (N $r.Height) -eq 0) { ' (rect empty)' } else { '' }
      'proc={0} | title="{1}" | pid={2} | state={3} | rect={4},{5} {6}x{7}{8}{9}' -f $pname, $w.Current.Name, $procId, $state, (N $r.X), (N $r.Y), (N $r.Width), (N $r.Height), $fg, $empty
    }
  }
  'foreground' {
    $h = [Win32.Native]::GetForegroundWindow()
    $sb = New-Object System.Text.StringBuilder 512
    [void][Win32.Native]::GetWindowTextW($h, $sb, 512)
    [uint32]$wpid = 0
    [void][Win32.Native]::GetWindowThreadProcessId($h, [ref]$wpid)
    $pname = try { (Get-Process -Id $wpid -ErrorAction Stop).ProcessName } catch { '?' }
    'foreground: "{0}" | pid={1} | {2}' -f $sb.ToString(), $wpid, $pname
  }
  'focus' {
    $w = Find-Window $Title
    $h = [System.IntPtr]$w.Current.NativeWindowHandle
    $p = $null; $state = [System.Windows.Automation.WindowVisualState]::Normal
    if ($w.TryGetCurrentPattern([System.Windows.Automation.WindowPattern]::Pattern, [ref]$p)) { $state = $p.Current.WindowVisualState }
    if ($state -eq [System.Windows.Automation.WindowVisualState]::Minimized) {
      [void][Win32.Native]::ShowWindow($h, 9)
    }
    [void][Win32.Native]::SetForegroundWindow($h)
    Start-Sleep -Milliseconds 400
    $fg = [Win32.Native]::GetForegroundWindow()
    if ($fg -ne $h) { throw ('failed to bring target to foreground; current foreground=' + $fg + ', target=' + $h) }
    & $PSCommandPath -Action foreground
  }
  { $_ -eq 'dump' -or $_ -eq 'find' } {
    $w = Find-Window $Title
    $els = Get-Elements $w $Name
    'window: "{0}" | elements: {1}' -f $w.Current.Name, $els.Count
    $n = 0
    foreach ($e in $els) { if ($n -ge $Max) { '... (truncated at ' + $Max + ')' ; break }; $n++; Format-El $e $n }
  }
  'invoke' {
    $w = Find-Window $Title
    $els = Get-Elements $w $Name
    $e = Get-UniqueElement $els $Name
    Assert-Actionable $e
    $done = $false
    $p = $null
    if ($e.TryGetCurrentPattern([System.Windows.Automation.InvokePattern]::Pattern, [ref]$p)) { $p.Invoke(); $done = $true }
    elseif ($e.TryGetCurrentPattern([System.Windows.Automation.SelectionItemPattern]::Pattern, [ref]$p)) { $p.Select(); $done = $true }
    elseif ($e.TryGetCurrentPattern([System.Windows.Automation.TogglePattern]::Pattern, [ref]$p)) { $p.Toggle(); $done = $true }
    elseif ($e.TryGetCurrentPattern([System.Windows.Automation.ExpandCollapsePattern]::Pattern, [ref]$p)) { $p.Expand(); $done = $true }
    'invoked: {0} | {1} | matched "{2}"' -f $e.Current.ControlType.ProgrammaticName, $(if ($done) { 'ok' } else { 'NO PATTERN (用 Click 工具点坐标)' }), $e.Current.Name
    if ($done) { 'note: 这是「调用控件」而不是点坐标，通常比 Click 更稳；但如果界面是自绘的（Tauri/Electron 内容区），元素树可能为空，那就改用 Screenshot + Click。' }
  }
  'text' {
    $w = Find-Window $Title
    $els = Get-Elements $w ''
    $printed = $false
    foreach ($e in $els) {
      if ($e.Current.IsPassword) { continue }
      $n = $e.Current.Name
      if ($e.Current.ControlType -eq $CT::Document -or $e.Current.ControlType -eq $CT::Edit) {
        $p = $null
        if ($e.TryGetCurrentPattern([System.Windows.Automation.TextPattern]::Pattern, [ref]$p)) {
          '[' + $e.Current.ControlType.ProgrammaticName + ' "' + $n + '"]'; $p.DocumentRange.GetText($Max * 20); $printed = $true
        } elseif ($e.TryGetCurrentPattern([System.Windows.Automation.ValuePattern]::Pattern, [ref]$p)) {
          '[' + $e.Current.ControlType.ProgrammaticName + ' "' + $n + '"]'; $p.Current.Value; $printed = $true
        }
      }
    }
    if (-not $printed) { 'no text-bearing element found; 用 Screenshot 看图或 Scrape 读网页' }
  }
  'value' {
    if (-not $PSBoundParameters.ContainsKey('Value')) { throw '-Value is required for value action' }
    $w = Find-Window $Title
    $els = Get-Elements $w $Name
    $e = Get-UniqueElement $els $Name
    Assert-Actionable $e
    if ($e.Current.IsPassword) { throw 'refusing to read or set a password field' }
    $p = $null
    if (-not $e.TryGetCurrentPattern([System.Windows.Automation.ValuePattern]::Pattern, [ref]$p)) { throw ('element has no ValuePattern: ' + $e.Current.Name) }
    $p.SetValue($Value); 'set value on: "' + $e.Current.Name + '" (value not echoed)'
  }
  'click-xy' {
    if (-not $Title) { throw '-Title is required for click-xy' }
    $w = Find-Window $Title
    $target = [System.IntPtr]$w.Current.NativeWindowHandle
    & $PSCommandPath -Action focus -Title $Title
    if ([Win32.Native]::GetForegroundWindow() -ne $target) { throw 'target window changed before click' }
    $r = $w.Current.BoundingRectangle
    $rx = N $r.X; $ry = N $r.Y; $rw = N $r.Width; $rh = N $r.Height
    if ($rw -le 0 -or $rh -le 0) { throw 'target window has an empty bounding rectangle' }
    if ($X -lt $rx -or $Y -lt $ry -or $X -ge ($rx + $rw) -or $Y -ge ($ry + $rh)) {
      throw ('click coordinates are outside target window: point=' + $X + ',' + $Y + ', rect=' + $rx + ',' + $ry + ' ' + $rw + 'x' + $rh)
    }
    Add-Type -AssemblyName System.Windows.Forms
    [System.Windows.Forms.Cursor]::Position = New-Object System.Drawing.Point($X, $Y)
    Start-Sleep -Milliseconds 120
    if ([Win32.Native]::GetForegroundWindow() -ne $target) { throw 'foreground window changed before click' }
    Add-Type -Namespace Win32 -Name Mouse -MemberDefinition @'
[DllImport("user32.dll")] public static extern void mouse_event(uint f, uint dx, uint dy, uint d, System.IntPtr e);
'@
    $down = 2; $up = 4
    if ($Button -ne 'left') { $down = 8; $up = 16 }
    [Win32.Mouse]::mouse_event($down, 0, 0, 0, [System.IntPtr]::Zero)
    Start-Sleep -Milliseconds 60
    [Win32.Mouse]::mouse_event($up, 0, 0, 0, [System.IntPtr]::Zero)
    'clicked at ' + $X + ',' + $Y
  }
  default { throw ('unknown action: ' + $Action) }
}
