# UU Remote CLI quick check: version, main-app communication, login status, devices.
# Usage: powershell -NoProfile -ExecutionPolicy Bypass -File scripts/uu-status.ps1
$ErrorActionPreference = 'Stop'

$findScript = Join-Path $PSScriptRoot 'find-uuyc.ps1'
$cli = & powershell -NoProfile -ExecutionPolicy Bypass -File $findScript
if (-not $cli) {
    Write-Error 'Could not locate uuyc-cli.exe'
    exit 1
}

Write-Output "CLI: $cli"
Write-Output ''
Write-Output '== version =='
& $cli version
Write-Output ''
Write-Output '== echo =='
& $cli echo
Write-Output ''
Write-Output '== status --json =='
& $cli status --json
Write-Output ''
Write-Output '== device list --json =='
& $cli device list --json
