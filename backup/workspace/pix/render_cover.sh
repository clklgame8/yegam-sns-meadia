#!/bin/bash
# usage: render_cover.sh <video> <key> [outdir] [shorts_start_sec] [shorts_len]
V=$1; K=$2; O=${3:-out}; L=${5:-45}; T=covers3; mkdir -p "$O"
H="$T/${K}_가로틀.png"; S="$T/${K}_세로틀.png"
ffmpeg -v error -y -i "$V" -i "$H" -filter_complex "color=c=black:s=1920x1080[bg];[0:v]scale=1472:828:force_original_aspect_ratio=increase,crop=1472:828[v];[bg][v]overlay=64:64:shortest=1[a];[a][1:v]overlay=0:0" -map 0:a? -c:v libx264 -preset veryfast -crf 20 -c:a aac -b:a 192k "$O/${K}_풀버전_가로.mp4"
ffmpeg -v error -y -i "$V" -i "$S" -filter_complex "color=c=black:s=1080x1920[bg];[0:v]scale=1016:1272:force_original_aspect_ratio=increase,crop=1016:1272[v];[bg][v]overlay=32:248:shortest=1[a];[a][1:v]overlay=0:0" -map 0:a? -c:v libx264 -preset veryfast -crf 20 -c:a aac -b:a 192k "$O/${K}_풀버전_세로.mp4"
ST=${4:-$(python3 pick_peak.py "$V" $L)}
ffmpeg -v error -y -ss $ST -t $L -i "$O/${K}_풀버전_세로.mp4" -af "afade=t=in:d=0.5,afade=t=out:st=$((L-2)):d=2" -c:v libx264 -preset veryfast -crf 20 -c:a aac -b:a 192k "$O/${K}_쇼츠.mp4"
echo "shorts start: $ST"
