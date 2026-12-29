# Builds the app into build\. Needs Blood 0.0.25 and Clang 16+.
param([switch]$Dev)
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
if (-not $env:BLOOD_CC) { $env:BLOOD_CC = "$env:ProgramFiles\LLVM\bin\clang.exe" }
New-Item -ItemType Directory -Force build\tools | Out-Null
$mode = @(if ($Dev) { '--dev' } else { '--release' })
blood build yutu.main @mode -o build\Yutu.exe
if ($LASTEXITCODE) { exit $LASTEXITCODE }
Copy-Item tools\yt-dlp.exe build\tools\ -Force
New-Item -ItemType Directory -Force build\assets\fonts | Out-Null
Copy-Item assets\*.rgba build\assets\ -Force
Copy-Item assets\fonts\* build\assets\fonts\ -Force
