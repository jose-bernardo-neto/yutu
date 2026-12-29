# Builds build\installer\Yutu-Setup-VERSION.exe. Needs Inno Setup 6.7+ and, in tools\, the programs that go along:
# yt-dlp.exe, node.exe, ffmpeg.exe, ffprobe.exe and vcruntime140.dll. -Fast makes a
# bigger one in build\installer-test, to try things out.
param([switch]$Fast, [switch]$SkipBuild)
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
foreach ($file in 'yt-dlp.exe', 'node.exe', 'ffmpeg.exe', 'ffprobe.exe', 'vcruntime140.dll') {
    if (-not (Test-Path "tools\$file")) { throw "Missing tools\$file" }
}
# A small ffmpeg.exe is a launcher left by a package manager, which would not work elsewhere.
if ((Get-Item tools\ffmpeg.exe).Length -lt 10MB) { throw 'tools\ffmpeg.exe is not the real program' }
$inno = "$env:LOCALAPPDATA\Programs\Inno Setup 6\ISCC.exe", "${env:ProgramFiles(x86)}\Inno Setup 6\ISCC.exe" | Where-Object { Test-Path $_ } | Select-Object -First 1
if (-not $inno) { throw 'Inno Setup 6 not found: winget install JRSoftware.InnoSetup' }
if (-not $SkipBuild) { & .\build.ps1; if ($LASTEXITCODE) { exit $LASTEXITCODE } }
$version = [regex]::Match((Get-Content package.blood -Raw), 'version: "([\d.]+)"').Groups[1].Value
# Stronger levels need over 1 GB of free memory with the dictionary set in yutu.iss.
$packing = if ($Fast) { 'zip/1' } else { 'lzma2/fast' }
$folder = if ($Fast) { 'build\installer-test' } else { 'build\installer' }
& $inno /Qp "/DFolder=$folder" "/DVersion=$version" "/DPacking=$packing" installer\yutu.iss
exit $LASTEXITCODE
