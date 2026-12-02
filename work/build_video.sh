#!/bin/bash
# Assemble video.mp4 for the Neon Dodge entry. All sources were made in this session.
set -euo pipefail
E=~/workspace/makefun/entries/post-x-the-agent-builds-a-game-from-20261202-0800
W=$E/work; S=$W/slides
cd "$W"
FPS=30
# 1. Hook (3s) + prompt (5s), slow zoom to keep it moving
ffmpeg -y -v error -loop 1 -i "$S/hook.png" -vf "scale=2160:3840,zoompan=z='min(zoom+0.0006,1.09)':d=90:s=1080x1920:fps=$FPS,format=yuv420p" -t 3 -c:v libx264 -pix_fmt yuv420p seg_hook.mp4
ffmpeg -y -v error -loop 1 -i "$S/prompt.png" -vf "scale=2160:3840,zoompan=z='min(zoom+0.0004,1.06)':d=150:s=1080x1920:fps=$FPS,format=yuv420p" -t 5 -c:v libx264 -pix_fmt yuv420p seg_prompt.mp4
# 2. Code typing reveal: 4 frames x 1.25s
ffmpeg -y -v error -framerate 0.8 -i "$S/code%d.png" -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,format=yuv420p,fps=$FPS" -c:v libx264 -pix_fmt yuv420p seg_code.mp4
# 3. Terminal build log (2.5s)
ffmpeg -y -v error -loop 1 -i "$S/terminal.png" -vf "scale=1080:1920,format=yuv420p,fps=$FPS" -t 2.5 -c:v libx264 -pix_fmt yuv420p seg_term.mp4
# 4. Real gameplay: 130 frames captured live from the running game at 10fps
ffmpeg -y -v error -framerate 10 -i "$W/frames/f%04d.png" -vf "scale=1080:1920:flags=lanczos,format=yuv420p,fps=$FPS" -c:v libx264 -pix_fmt yuv420p seg_game.mp4
# 5. End card: last gameplay frame held 2.5s, card webm overlaid, code typed in the field.
#    Manifest (9:16): field x=153 y=1174 w=774 h=194; code box x=210 y=1232, size 62px, #191419.
#    Card settles in ~1.43s of its 2.5s, so the code appears from t=1.1s to the end.
ffmpeg -y -v error -loop 1 -i "$W/frames/f0129.png" -i "$W/endcard-9x16.webm" \
  -filter_complex "[0:v]scale=1080:1920,format=yuv420p[bg];[1:v]format=yuva420p[card];[bg][card]overlay=0:0,drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf:text='6vamqe3w':fontsize=62:fontcolor=0x191419:x=210:y=1232:enable='between(t,1.1,2.5)',format=yuv420p,fps=$FPS" \
  -t 2.5 -c:v libx264 -pix_fmt yuv420p seg_card.mp4
# 6. Concat everything
cat > concat.txt <<EOF
file 'seg_hook.mp4'
file 'seg_prompt.mp4'
file 'seg_code.mp4'
file 'seg_term.mp4'
file 'seg_game.mp4'
file 'seg_card.mp4'
EOF
ffmpeg -y -v error -f concat -safe 0 -i concat.txt -c:v libx264 -pix_fmt yuv420p -r $FPS -movflags +faststart "$E/video.mp4"
ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height,r_frame_rate -of default=nw=1 "$E/video.mp4"
ls -la "$E/video.mp4"
