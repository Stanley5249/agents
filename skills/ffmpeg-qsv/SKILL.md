---
name: ffmpeg-qsv
description: Use when encoding or transcoding video with FFmpeg and Intel Quick Sync Video (QSV) on Windows.
disable-model-invocation: true
---

# FFmpeg with QSV on Windows

## Hardware

- Check `ffmpeg -encoders` for the required encoder, such as `av1_qsv`, `hevc_qsv`, or `h264_qsv`.
- Verify hardware support with a short test encode.

## AV1 and Opus

Start with these settings for a 1080p video with stereo audio:

```sh
ffmpeg -n -hwaccel qsv -hwaccel_output_format qsv -i input.mp4 -c:v av1_qsv -preset:v fast -global_quality:v 28 -g:v 120 -c:a libopus -vbr:a on -b:a 96k output.mkv
```

- Start with `-global_quality:v` at 26 for 4K and 28 for 1080p. Try 30, 32, or 34 for smaller sources down to 480p. Lower values favor quality.
- Start with 48k per audio channel. Increase the bitrate for music.
- Test `-extbrc:v`, `-look_ahead_depth:v`, `-adaptive_i:v`, and `-adaptive_b:v` on the source before changing the defaults.
- Enable `-extbrc:v 1` when setting `-look_ahead_depth:v`.
- Use Matroska or WebM unless the player supports AV1 and Opus in another container.

## Scripts

- Use `-hide_banner -nostdin -loglevel error -nostats` for scripted calls.
- Add `-progress pipe:1` for machine-readable progress.
- Write to a new file and verify the output with `ffprobe`.

## Windows paths

If `Test-Path` succeeds but `ffprobe` reports "No such file or directory", check the filename for unpaired UTF-16 surrogates. Use the 8.3 path from `GetShortPathNameW` or create a temporary hard link with an ASCII name.
