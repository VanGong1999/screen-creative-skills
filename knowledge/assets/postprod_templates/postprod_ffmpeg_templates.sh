#!/usr/bin/env bash
# ==============================================================================
# FrameWeave AI Video Post-Production FFmpeg Templates
# Production-ready functions for Rec.709 tagging, 3D LUT grading, film grain
# unification, -14 LUFS two-pass loudness, voice-ducked BGM mixing & mastering.
# ==============================================================================
set -euo pipefail

# 1. Conform mixed AI footage to exact 24fps + Rec.709 color tags (ProRes 422 HQ mezzanine)
fw_conform_24fps_prores() {
  local input="$1"
  local output="$2"
  ffmpeg -y -i "$input" \
    -r 24000/1001 -vf "scale=1920:1080:flags=lanczos,setsar=1" \
    -c:v prores_ks -profile:v 3 -pix_fmt yuv422p10le \
    -color_primaries bt709 -color_trc bt709 -colorspace bt709 \
    -c:a pcm_s24le -ar 48000 "$output"
}

# 2. Apply 3D LUT (.cube) + subtle unified film grain + Rec.709 H.264 delivery
fw_apply_lut_and_grain() {
  local input="$1"
  local lut_cube="$2"
  local output="$3"
  ffmpeg -y -i "$input" \
    -vf "lut3d=file='${lut_cube}',noise=alls=7:allf=t+u,format=yuv420p" \
    -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p \
    -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart \
    -c:a aac -b:a 192k -ar 48000 "$output"
}

# 3. Mix Dialogue + BGM with automatic Sidechain Ducking (-6dB to -8dB under voice)
fw_mix_voice_ducking_bgm() {
  local voice_wav="$1"
  local bgm_wav="$2"
  local out_wav="$3"
  ffmpeg -y -i "$voice_wav" -i "$bgm_wav" \
    -filter_complex "[0:a]highpass=f=80,acompressor=threshold=-18dB:ratio=3:attack=10:release=120,asplit=2[v_out][v_sc];[1:a]volume=0.35[bgm_lvl];[bgm_lvl][v_sc]sidechaincompress=threshold=0.02:ratio=6:attack=20:release=350[bgm_ducked];[v_out][bgm_ducked]amix=inputs=2:duration=first:dropout_transition=2,alimiter=limit=-1.0dB[mix]" \
    -map "[mix]" -c:a pcm_s24le -ar 48000 "$out_wav"
}

# 4. EBU R128 / Web -14 LUFS Two-Pass Loudness Normalization (True Peak -1.0 dBTP)
fw_loudnorm_web_14lufs() {
  local input="$1"
  local output="$2"
  local stats
  stats=$(ffmpeg -hide_banner -i "$input" -af "loudnorm=I=-14:TP=-1.0:LRA=11:print_format=json" -f null - 2>&1 | awk '/^\{/,/^\}/')
  local mi mtp mlra mth off
  mi=$(printf '%s' "$stats" | python3 -c "import sys,json; print(json.load(sys.stdin)['input_i'])")
  mtp=$(printf '%s' "$stats" | python3 -c "import sys,json; print(json.load(sys.stdin)['input_tp'])")
  mlra=$(printf '%s' "$stats" | python3 -c "import sys,json; print(json.load(sys.stdin)['input_lra'])")
  mth=$(printf '%s' "$stats" | python3 -c "import sys,json; print(json.load(sys.stdin)['input_thresh'])")
  off=$(printf '%s' "$stats" | python3 -c "import sys,json; print(json.load(sys.stdin)['target_offset'])")
  ffmpeg -y -i "$input" -c:v copy \
    -af "loudnorm=I=-14:TP=-1.0:LRA=11:measured_I=${mi}:measured_TP=${mtp}:measured_LRA=${mlra}:measured_thresh=${mth}:offset=${off}:linear=true" \
    -c:a aac -b:a 192k -ar 48000 -movflags +faststart "$output"
}

# 5. Center-crop 16:9 Cinema Master -> 9:16 Vertical Short-Drama (1080x1920)
fw_reframe_16x9_to_9x16_center() {
  local input="$1"
  local output="$2"
  ffmpeg -y -i "$input" \
    -vf "crop=ih*9/16:ih,scale=1080:1920:flags=lanczos,format=yuv420p" \
    -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p \
    -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart \
    -c:a copy "$output"
}

# 6. Concatenate uniform clip list with zero re-encode loss
fw_concat_list() {
  local list_txt="$1"
  local output="$2"
  ffmpeg -y -f concat -safe 0 -i "$list_txt" -c copy -movflags +faststart "$output"
}

# 7. Green-screen Chromakey Composite onto background plate
fw_chromakey_composite() {
  local fg_greenscreen="$1"
  local bg_plate="$2"
  local output="$3"
  local key_hex="${4:-0x00b140}"
  ffmpeg -y -i "$bg_plate" -i "$fg_greenscreen" \
    -filter_complex "[1:v]chromakey=${key_hex}:0.18:0.08,despill=green[fg];[0:v][fg]overlay=shortest=1:format=auto,format=yuv420p[out]" \
    -map "[out]" -map 1:a? -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p \
    -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart \
    -c:a aac -b:a 192k "$output"
}

# 8. Audio-Video Sync Offset Calibration (e.g. +0.120 or -0.080 seconds)
fw_av_sync_offset() {
  local input="$1"
  local audio_offset_sec="$2"
  local output="$3"
  ffmpeg -y -i "$input" -itsoffset "$audio_offset_sec" -i "$input" \
    -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart "$output"
}

# 9. Burn-in Styled Bilingual ASS Subtitles with Rec.709 tags
fw_burn_ass_subtitles() {
  local input="$1"
  local ass_file="$2"
  local output="$3"
  ffmpeg -y -i "$input" \
    -vf "ass='${ass_file}',format=yuv420p" \
    -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p \
    -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart \
    -c:a copy "$output"
}

# 10. Side-by-Side Dual Model A/B Comparison Split Screen (with labels)
fw_compare_side_by_side() {
  local clip_a="$1"
  local clip_b="$2"
  local label_a="$3"
  local label_b="$4"
  local output="$5"
  ffmpeg -y -i "$clip_a" -i "$clip_b" \
    -filter_complex "[0:v]scale=960:540:force_original_aspect_ratio=decrease,pad=960:540:(ow-iw)/2:(oh-ih)/2,drawtext=text='${label_a}':x=20:y=20:fontsize=28:fontcolor=white:box=1:boxcolor=black@0.6[v0];[1:v]scale=960:540:force_original_aspect_ratio=decrease,pad=960:540:(ow-iw)/2:(oh-ih)/2,drawtext=text='${label_b}':x=20:y=20:fontsize=28:fontcolor=white:box=1:boxcolor=black@0.6[v1];[v0][v1]hstack=inputs=2[out]" \
    -map "[out]" -c:v libx264 -preset fast -crf 18 -pix_fmt yuv420p -movflags +faststart "$output"
}

# 11. 2x2 Quad Model Comparison Grid (4 models simultaneously)
fw_compare_quad_2x2() {
  local c1="$1" c2="$2" c3="$3" c4="$4" output="$5"
  ffmpeg -y -i "$c1" -i "$c2" -i "$c3" -i "$c4" \
    -filter_complex "[0:v]scale=960:540[v0];[1:v]scale=960:540[v1];[2:v]scale=960:540[v2];[3:v]scale=960:540[v3];[v0][v1]hstack=inputs=2[top];[v2][v3]hstack=inputs=2[bot];[top][bot]vstack=inputs=2[out]" \
    -map "[out]" -c:v libx264 -preset fast -crf 18 -pix_fmt yuv420p -movflags +faststart "$output"
}

# 12. Automated Video QC Audit (Black frames, Audio silence, Stream Bitrate/FPS)
fw_qc_audit_video() {
  local input="$1"
  echo "=== [QC 1/3] Stream Metadata (ffprobe) ==="
  ffprobe -v error -select_streams v:0 -show_entries stream=codec_name,width,height,r_frame_rate,bit_rate,color_space -of default=noprint_wrappers=1 "$input"
  echo "=== [QC 2/3] Black Frame Detection (d>=0.2s) ==="
  ffmpeg -hide_banner -i "$input" -vf "blackdetect=d=0.2:pix_th=0.10" -an -f null - 2>&1 | grep "blackdetect" || echo "No black frames detected."
  echo "=== [QC 3/3] Silence Detection (<-50dB for >=1.5s) ==="
  ffmpeg -hide_banner -i "$input" -af "silencedetect=noise=-50dB:d=1.5" -vn -f null - 2>&1 | grep "silencedetect" || echo "No extended silence detected."
}
