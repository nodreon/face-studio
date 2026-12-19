$ErrorActionPreference='Stop'
Set-Location $PSScriptRoot
if(!(Test-Path runtime.json)){& "$PSScriptRoot\setup.ps1"; exit}
$c=Get-Content runtime.json -Raw | ConvertFrom-Json
if(!(Test-Path $c.python) -or !(Test-Path $c.ffmpeg) -or !(Test-Path $c.rhubarb)){& "$PSScriptRoot\setup.ps1"; exit}
$env:FACESTUDIO_FFMPEG=$c.ffmpeg
$env:FACESTUDIO_RHUBARB=$c.rhubarb
& $c.python server.py
