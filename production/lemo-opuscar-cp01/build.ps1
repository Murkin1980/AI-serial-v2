$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$repo = Split-Path -Parent (Split-Path -Parent $root)
$lib = 'C:\Projects\lemo-opuscar'
$ffmpeg = Join-Path $root 'node_modules\ffmpeg-static\ffmpeg.exe'
$ffprobe = Join-Path $root 'node_modules\ffprobe-static\bin\win32\x64\ffprobe.exe'
if (-not (Test-Path $ffmpeg)) { throw "Local ffmpeg-static missing: $ffmpeg" }
if (-not (Test-Path (Join-Path $lib 'core\render\video.mjs'))) { throw "Lemo library missing: $lib" }
$out = Join-Path $root 'out'; $logs = Join-Path $root 'logs'; $controls = Join-Path $out 'controls'
New-Item -ItemType Directory -Force -Path $out,$logs,$controls | Out-Null
$env:PATH = "$(Split-Path $ffmpeg);$env:PATH"
$started = Get-Date
$master = Join-Path $repo 'production\characters\arman_seitov\ARMAN_SEITOV_MASTER_CHARACTER_SHEET.jpg'
$localMaster = Join-Path $root 'assets\ARMAN_SEITOV_MASTER_CHARACTER_SHEET.jpg'
New-Item -ItemType Directory -Force -Path (Split-Path $localMaster) | Out-Null
if (-not (Test-Path $localMaster)) { Copy-Item -LiteralPath $master -Destination $localMaster }
Get-FileHash -Algorithm SHA256 $master | ForEach-Object { "$($_.Hash)  $master`n$($_.Hash)  $localMaster" } | Set-Content (Join-Path $logs 'reference-sha256.txt')

$video = Join-Path $out 'video.mp4'
node (Join-Path $lib 'core\render\video.mjs') $root --fps 24 --workers 2 --out $video --size 832x480 2>&1 | Tee-Object (Join-Path $logs 'render.log')
python (Join-Path $root 'mix.py') 2>&1 | Tee-Object (Join-Path $logs 'audio.log')
$final = Join-Path $out 'AI-SERIAL-LEMO-CP01.mp4'
& $ffmpeg -y -loglevel error -i $video -i (Join-Path $out 'mix.wav') -map 0:v:0 -map 1:a:0 -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -r 24 -c:a aac -b:a 160k -t 5.0 -movflags +faststart $final 2>&1 | Tee-Object (Join-Path $logs 'mux.log')

node (Join-Path $lib 'core\render\still.mjs') $root 0 2.5 4.958333 --out (Join-Path $out 'stills') --size 832x480 2>&1 | Tee-Object (Join-Path $logs 'stills.log')
foreach ($pair in @(@('0','first.png'),@('2.5','middle.png'),@('4.958333','last.png'))) {
  $jpg = Join-Path $out "stills\t_$($pair[0]).jpg"
  $png = Join-Path $controls $pair[1]
  if (-not (Test-Path $jpg)) { throw "Missing still: $jpg" }
  & $ffmpeg -y -loglevel error -i $jpg -frames:v 1 $png
  if ($LASTEXITCODE -ne 0 -or -not (Test-Path $png)) { throw "Could not create control PNG: $png" }
}
$elapsed = ((Get-Date)-$started).TotalSeconds
"production_seconds=$([math]::Round($elapsed,2))`nframes=120`nfps=24`nsize=832x480`ncodec=H.264`nffmpeg=$ffmpeg" | Set-Content (Join-Path $logs 'performance.txt')
& $ffmpeg -hide_banner -i $final 2>&1 | Set-Content (Join-Path $logs 'ffmpeg-inspect.txt')
Write-Output "DONE $final ($([math]::Round($elapsed,2))s)"
