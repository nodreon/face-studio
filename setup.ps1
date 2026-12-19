$ErrorActionPreference='Stop'
Set-Location $PSScriptRoot
# Native stderr is normal for failed dependency probes on Windows PowerShell 5.1.
function Test-Native($exe, [string[]]$arguments) {
 $ErrorActionPreference = 'Continue'
 & $exe @arguments 2>$null | Out-Null
 return ($LASTEXITCODE -eq 0)
}
function Invoke-NativeChecked($exe, [string[]]$arguments) {
 $ErrorActionPreference = 'Continue'
 & $exe @arguments
 if ($LASTEXITCODE -ne 0) { throw "Native command failed (exit $LASTEXITCODE): $exe $arguments" }
}
$shared=Join-Path $env:LOCALAPPDATA 'FaceStudio\shared'
New-Item -ItemType Directory -Force $shared | Out-Null
$roots=@($shared,$PSScriptRoot)
$parent=Split-Path $PSScriptRoot -Parent
$roots+=@(Get-ChildItem $parent -Directory | Where-Object {Test-Path (Join-Path $_.FullName 'server.py')} | ForEach-Object {$_.FullName})
$roots=@($roots | Select-Object -Unique)
function Test-Python($exe) {
 if (!(Test-Path $exe)) {return $false}
 return (Test-Native $exe @('-c','import sys, numpy, faster_whisper; assert sys.version_info >= (3,10)'))
}
$python=$null
foreach($r in $roots){$candidate=Join-Path $r '.venv\Scripts\python.exe'; if(Test-Python $candidate){$python=$candidate;break}}
if(!$python){
 $launcher=Get-Command py -ErrorAction SilentlyContinue
 if(!$launcher){$launcher=Get-Command python -ErrorAction SilentlyContinue}
 if(!$launcher){
  if(!(Get-Command winget -ErrorAction SilentlyContinue)){throw 'Python veya winget gerekli.'}
  winget install --id Python.Python.3.11 -e --accept-package-agreements --accept-source-agreements
  if($LASTEXITCODE -ne 0){throw 'Python kurulamadı'}
  $base=Join-Path $env:LOCALAPPDATA 'Programs\Python\Python311\python.exe'
 } else {$base=$launcher.Source}
 if((Split-Path $base -Leaf) -eq 'py.exe'){& $base -3 -m venv (Join-Path $shared '.venv')}else{& $base -m venv (Join-Path $shared '.venv')}
 if($LASTEXITCODE -ne 0){throw 'Python ortamı oluşturulamadı'}
 $python=Join-Path $shared '.venv\Scripts\python.exe'
 & $python -m pip install faster-whisper numpy
 if(!(Test-Python $python)){throw 'Python paketleri kullanılamıyor'}
}
function Find-Tool($name){
 $cmd=Get-Command "$name.exe" -ErrorAction SilentlyContinue
 $candidates=@(); if($cmd){$candidates+= $cmd.Source}
 $wingetRoot=Join-Path $env:LOCALAPPDATA 'Microsoft\WinGet\Packages'
 if(Test-Path $wingetRoot){$candidates+=@(Get-ChildItem $wingetRoot -Directory | Where-Object {$_.Name -match 'FFmpeg|Rhubarb'} | ForEach-Object {Get-ChildItem $_.FullName -Recurse -Filter "$name.exe" -File -ErrorAction SilentlyContinue} | ForEach-Object {$_.FullName})}
 foreach($r in $roots){$dir=Join-Path $r 'tools'; if(Test-Path $dir){$candidates+=@(Get-ChildItem $dir -Recurse -Filter "$name.exe" -File | ForEach-Object {$_.FullName})}}
 foreach($c in $candidates){if($name -eq 'ffmpeg'){& $c -version 2>$null | Out-Null}else{& $c --version 2>$null | Out-Null};if($LASTEXITCODE -eq 0){return $c}}
}
$tools=Join-Path $shared 'tools'; New-Item -ItemType Directory -Force $tools | Out-Null
$ffmpeg=Find-Tool 'ffmpeg'
if(!$ffmpeg){$zip=Join-Path $tools 'ffmpeg.zip'; Invoke-WebRequest 'https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip' -OutFile $zip; Expand-Archive $zip (Join-Path $tools 'ffmpeg') -Force; Remove-Item $zip; $ffmpeg=Find-Tool 'ffmpeg'}
$rhubarb=Find-Tool 'rhubarb'
if(!$rhubarb){$zip=Join-Path $tools 'rhubarb.zip'; Invoke-WebRequest 'https://github.com/DanielSWolf/rhubarb-lip-sync/releases/download/v1.14.0/Rhubarb-Lip-Sync-1.14.0-Windows.zip' -OutFile $zip; Expand-Archive $zip (Join-Path $tools 'rhubarb') -Force; Remove-Item $zip; $rhubarb=Find-Tool 'rhubarb'}
if(!$ffmpeg -or !$rhubarb){throw 'Ses araçları bulunamadı'}
Write-Host "Python: $python`nFFmpeg: $ffmpeg`nRhubarb: $rhubarb"
if (!(Test-Native $python @('-c',"from faster_whisper import WhisperModel; WhisperModel('small',device='cpu',compute_type='int8',local_files_only=True)"))) {
 Invoke-NativeChecked $python @('-c',"from faster_whisper import WhisperModel; WhisperModel('small',device='cpu',compute_type='int8')")
}
@{python=$python;ffmpeg=$ffmpeg;rhubarb=$rhubarb} | ConvertTo-Json | Set-Content -Encoding UTF8 (Join-Path $PSScriptRoot 'runtime.json')

# Test actual model classes, not just package imports.
try {
 if (!(Test-Native $python @('-c','import torch'))) {
  Invoke-NativeChecked $python @('-m','pip','install','torch','--index-url','https://download.pytorch.org/whl/cpu')
 }
 if (!(Test-Native $python @('-c','from transformers.models.deberta_v2.modeling_deberta_v2 import DebertaV2ForSequenceClassification; from transformers.models.wav2vec2.modeling_wav2vec2 import Wav2Vec2ForSequenceClassification; import sentencepiece'))) {
  Invoke-NativeChecked $python @('-m','pip','install','transformers==4.48.3','sentencepiece')
 }
 Invoke-NativeChecked $python @((Join-Path $PSScriptRoot 'emotion_ai.py'))
} catch { Write-Warning "Emotion setup incomplete: $_. Manual mode and lip sync remain available." }
Write-Host "Setup complete. Reusing existing compatible components."
& "$PSScriptRoot\start.ps1"
