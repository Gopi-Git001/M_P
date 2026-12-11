$ErrorActionPreference = "Stop"

$EpDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$Clip1 = Join-Path $EpDir "clips\ep02_seg_01_v3_tight.mp4"
$Clip2 = Join-Path $EpDir "clips\ep02_seg_02_v3.mp4"
$AssFile = Join-Path $EpDir "final\ep02_subtitles.ass"
$StitchedTmp = Join-Path $EpDir "final\_stitched_raw.mp4"
$FinalOut = Join-Path $EpDir "final\ep02_final.mp4"

# Escape Windows path for ffmpeg libass filter
$AssEscaped = ($AssFile -replace '\\', '/') -replace ':', '\:'

# Step 1: Zero-lag stitch seg_01_v3_tight (12.10s) + seg_02_v3 (0.15s -> 15.04s = 14.89s) => ~26.99s
# TP=-2.0 headroom ensures post-AAC true peak stays strictly <= -1.5 dBTP
$FilterComplex = @"
[0:v]trim=start=0.00:end=12.10,setpts=PTS-STARTPTS,fps=24,scale=1080:1920:flags=lanczos,setsar=1[v0];
[1:v]trim=start=0.15:end=15.04,setpts=PTS-STARTPTS,fps=24,scale=1080:1920:flags=lanczos,setsar=1[v1];
[0:a]atrim=start=0.00:end=12.10,asetpts=PTS-STARTPTS,aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,afade=t=in:st=0:d=0.015,afade=t=out:st=12.065:d=0.035[a0];
[1:a]atrim=start=0.15:end=15.04,asetpts=PTS-STARTPTS,aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,afade=t=in:st=0:d=0.035,afade=t=out:st=14.85:d=0.04[a1];
[v0][a0][v1][a1]concat=n=2:v=1:a=1[vcat][acat];
[acat]loudnorm=I=-14:TP=-2.0:LRA=11[anorm]
"@

Write-Host "Stitching and loudness-normalizing clips..."
& ffmpeg -y -i $Clip1 -i $Clip2 -filter_complex $FilterComplex -map "[vcat]" -map "[anorm]" -c:v libx264 -profile:v high -level:v 4.1 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -crf 15 -c:a aac -b:a 192k -ar 48000 -ac 2 $StitchedTmp
if ($LASTEXITCODE -ne 0) { throw "Stitching failed" }

Write-Host "Burning Telugu subtitles and top-left brand pill..."
& ffmpeg -y -i $StitchedTmp -vf "ass='$AssEscaped'" -c:v libx264 -profile:v high -level:v 4.1 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -b:v 9M -maxrate 10M -bufsize 18M -movflags +faststart -c:a copy $FinalOut
if ($LASTEXITCODE -ne 0) { throw "ASS burn-in failed" }

Remove-Item -Force $StitchedTmp -ErrorAction SilentlyContinue
Write-Host "Done: $FinalOut"
