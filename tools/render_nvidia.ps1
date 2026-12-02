# Render a HyperFrames project on the NVIDIA GPU, never on the AMD integrated GPU or in software.
#
#   powershell -ExecutionPolicy Bypass -File render_nvidia.ps1 -Project <video dir> -Out <file.mp4> [-Start 0 -End 5]
#   (-Out may be relative to -Project; the folder is created; the log goes to %TEMP%/hf_render_*.log)
#
# Why: this laptop has an AMD Radeon iGPU plus an RTX 2060. Left on "auto", HyperFrames' Chrome lands on the AMD chip,
# finds it slow and drops to software rendering (25 min for a 69 s video). This script:
#   1. tells Windows to run every HyperFrames Chrome build on the high-performance GPU (per-app preference, HKCU only);
#   2. forces --browser-gpu so there is no software fallback;
#   3. adds --gpu (NVENC encoding) only when h264_nvenc really works. Otherwise HyperFrames would pick AMD's h264_amf,
#      so the encode stays on libx264 (CPU, about a second, best quality). NVENC needs NVIDIA driver 610 or newer;
#   4. reads the render log and fails if the frames were not drawn on the NVIDIA card.
param(
  [Parameter(Mandatory = $true)][string]$Project,
  [Parameter(Mandatory = $true)][string]$Out,
  [double]$Start = -1,
  [double]$End = -1,
  [int]$Fps = 60,
  [string]$Version = "0.10.4"
)
$ErrorActionPreference = "Stop"

# 0. Absolute paths. A relative -Out is taken relative to -Project. The PowerShell process's own working directory
#    (which cmd and npx inherit) can differ from Set-Location, so never rely on it.
$Project = (Resolve-Path -LiteralPath $Project).Path
if (-not (Test-Path -LiteralPath (Join-Path $Project "index.html"))) { throw "No index.html in $Project (run build.py first)." }
if (-not [IO.Path]::IsPathRooted($Out)) { $Out = Join-Path $Project $Out }
$Out = [IO.Path]::GetFullPath($Out)
$outDir = Split-Path -Parent $Out
if (-not (Test-Path -LiteralPath $outDir)) { New-Item -ItemType Directory -Force -Path $outDir | Out-Null }
if ($Out.Length -gt 230) { throw "Output path is $($Out.Length) characters; Windows tools fail near 260. Use a shorter -Out name or folder: $Out" }

# 1. High-performance GPU for every HyperFrames Chrome binary (a Chrome update gets a new path, so set all of them)
$prefKey = "HKCU:\Software\Microsoft\DirectX\UserGpuPreferences"
if (-not (Test-Path $prefKey)) { New-Item -Path $prefKey -Force | Out-Null }
$chromes = Get-ChildItem "$env:USERPROFILE\.cache\hyperframes\chrome" -Recurse -Include chrome-headless-shell.exe, chrome.exe -ErrorAction SilentlyContinue
foreach ($c in $chromes) { Set-ItemProperty -Path $prefKey -Name $c.FullName -Value "GpuPreference=2;" }
if ($env:HYPERFRAMES_BROWSER_PATH) { Set-ItemProperty -Path $prefKey -Name $env:HYPERFRAMES_BROWSER_PATH -Value "GpuPreference=2;" }
Write-Host "NVIDIA preference set for $($chromes.Count) HyperFrames Chrome build(s)."

# 3. NVENC only if it truly opens
$nvencArgs = @()
$probe = Start-Process ffmpeg -ArgumentList "-hide_banner -loglevel error -f lavfi -i color=size=320x240:rate=1:duration=1 -frames:v 1 -an -c:v h264_nvenc -f null -" -NoNewWindow -Wait -PassThru -RedirectStandardError "$env:TEMP\nvenc_probe.txt"
if ($probe.ExitCode -eq 0) { $nvencArgs = @("--gpu"); Write-Host "Encoder: h264_nvenc (NVIDIA)." }
else { Write-Host "Encoder: libx264 (CPU). NVENC needs a newer NVIDIA driver (610+); AMD's encoder is never used." }

# 2. Render with the browser GPU forced on
$hfArgs = @("--yes", "hyperframes@$Version", "render", "--fps", "$Fps", "--browser-gpu") + $nvencArgs + @("-o", $Out)
if ($Start -ge 0) { $hfArgs += @("--start", "$Start") }
if ($End -ge 0) { $hfArgs += @("--end", "$End") }
# The log lives in TEMP under a short name: next to a deep project path it can pass 260 characters, and then cmd
# cannot create it ("The system cannot find the path specified").
$log = Join-Path $env:TEMP ("hf_render_{0:yyyyMMdd_HHmmss}.log" -f (Get-Date))
$prevCwd = [Environment]::CurrentDirectory
Push-Location $Project
[Environment]::CurrentDirectory = $Project
try {
  $sw = [Diagnostics.Stopwatch]::StartNew()
  # cmd does the redirect: Windows PowerShell 5.1 turns native stderr (progress lines) into terminating errors
  $line = "npx " + (($hfArgs | ForEach-Object { '"' + $_ + '"' }) -join " ") + " > `"$log`" 2>&1"
  cmd /c $line
  $code = $LASTEXITCODE
  $sw.Stop()
} finally { Pop-Location; [Environment]::CurrentDirectory = $prevCwd }

# 4. Prove it ran on NVIDIA
if (-not (Test-Path -LiteralPath $log)) { throw "No render log was written ($log); cmd could not start npx (exit $code)." }
$text = Get-Content -LiteralPath $log -Raw
if (-not (Test-Path -LiteralPath $Out)) { Write-Host (Get-Content -LiteralPath $log -Tail 40 | Out-String); throw "Render produced no file at $Out. Log: $log" }
$probeLine = ($text -split "`n" | Where-Object { $_ -match "browserGpuMode probe" } | Select-Object -First 1)
if ($probeLine) { Write-Host ($probeLine.Trim()) }
if ($code -ne 0) { Write-Host (Get-Content -LiteralPath $log -Tail 40 | Out-String); throw "Render failed (exit $code). Log: $log" }
if ($text -notmatch 'renderer="ANGLE \(NVIDIA' -or $text -match "rendering in software|software gpu") {
  throw "Frames were NOT drawn on the NVIDIA GPU. Log: $log"
}
Write-Host ("Done on NVIDIA in {0:mm\:ss}: {1}" -f $sw.Elapsed, $Out)
