# Locate uuyc-cli.exe and print its full path.
# Usage: powershell -NoProfile -ExecutionPolicy Bypass -File scripts/find-uuyc.ps1
$ErrorActionPreference = 'Stop'

if ($env:UUYC_CLI) {
    if (Test-Path -LiteralPath $env:UUYC_CLI -PathType Leaf) {
        Write-Output (Resolve-Path -LiteralPath $env:UUYC_CLI).Path
        exit 0
    }
    Write-Warning "UUYC_CLI points to a missing file: $env:UUYC_CLI"
}

$cmd = Get-Command uuyc-cli.exe -ErrorAction SilentlyContinue
if (-not $cmd) { $cmd = Get-Command uuyc-cli -ErrorAction SilentlyContinue }
if ($cmd) {
    Write-Output $cmd.Source
    exit 0
}

try {
    $instDir = (Get-ItemProperty -Path 'HKLM:\SOFTWARE\Netease\GameViewerSetup' -Name instDir -ErrorAction Stop).instDir
    $candidate = Join-Path $instDir 'bin\uuyc-cli.exe'
    if (Test-Path -LiteralPath $candidate -PathType Leaf) {
        Write-Output (Resolve-Path -LiteralPath $candidate).Path
        exit 0
    }
} catch {
    # Registry key missing; continue with common install locations.
}

$bases = @(
    $env:ProgramFiles,
    ${env:ProgramFiles(x86)},
    $env:LOCALAPPDATA
) | Where-Object { $_ }

foreach ($base in $bases) {
    foreach ($relative in @('NetEase\GameViewer\bin\uuyc-cli.exe', 'UU Desktop\GameViewer\bin\uuyc-cli.exe', 'Programs\NetEase\GameViewer\bin\uuyc-cli.exe')) {
        $candidate = Join-Path $base $relative
        if (Test-Path -LiteralPath $candidate -PathType Leaf) {
            Write-Output (Resolve-Path -LiteralPath $candidate).Path
            exit 0
        }
    }
}

Write-Error 'uuyc-cli.exe not found. Install and start UU Remote, or set UUYC_CLI to its full path.'
exit 1
