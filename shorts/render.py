"""Step 4: build the final 9:16 video with ffmpeg.

Clips are cropped to vertical, cut to fit the voiceover, joined together, and
big word-by-word captions are burned in (most Shorts are watched muted at first).
"""
import json
import subprocess
from pathlib import Path

from . import config


def _duration(path: Path) -> float:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", str(path)],
        capture_output=True, text=True, check=True).stdout
    return float(json.loads(out)["format"]["duration"])


def _ass_time(t: float) -> str:
    h, rem = divmod(max(t, 0), 3600)
    m, s = divmod(rem, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def write_captions(words: list[dict], path: Path, words_per_line: int = 3) -> None:
    header = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {config.WIDTH}
PlayResY: {config.HEIGHT}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,DejaVu Sans,84,&H00FFFFFF,&H0000FFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,7,3,5,80,80,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    lines = []
    for i in range(0, len(words), words_per_line):
        group = words[i:i + words_per_line]
        nxt = words[i + words_per_line]["start"] if i + words_per_line < len(words) else group[-1]["end"] + 0.4
        for j, w in enumerate(group):
            # the word being spoken right now is yellow, the rest white
            text = " ".join(
                ("{\\c&H00E5FF&}" + g["text"].upper() + "{\\c&HFFFFFF&}") if k == j else g["text"].upper()
                for k, g in enumerate(group))
            end = group[j + 1]["start"] if j + 1 < len(group) else nxt
            lines.append(f"Dialogue: 0,{_ass_time(w['start'])},{_ass_time(end)},Cap,,0,0,0,,{text}")
    path.write_text(header + "\n".join(lines) + "\n", encoding="utf-8")


def render(clips: list[Path], audio: Path, captions: Path, out: Path) -> float:
    total = min(_duration(audio) + 0.6, config.MAX_SECONDS)
    seg = total / len(clips)
    W, H = config.WIDTH, config.HEIGHT

    cmd = ["ffmpeg", "-y", "-loglevel", "error"]
    for c in clips:
        cmd += ["-stream_loop", "-1", "-t", f"{seg:.3f}", "-i", str(c)]
    cmd += ["-i", str(audio)]

    parts = []
    for i in range(len(clips)):
        parts.append(
            f"[{i}:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
            f"fps={config.FPS},setsar=1,trim=duration={seg:.3f},setpts=PTS-STARTPTS[v{i}]")
    joined = "".join(f"[v{i}]" for i in range(len(clips)))
    subs = str(captions).replace("\\", "/").replace(":", "\\:")
    parts.append(f"{joined}concat=n={len(clips)}:v=1:a=0,"
                 f"eq=brightness=-0.06:saturation=1.1,subtitles='{subs}'[vout]")

    cmd += ["-filter_complex", ";".join(parts),
            "-map", "[vout]", "-map", f"{len(clips)}:a",
            "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.3f}", "-movflags", "+faststart",
            str(out)]
    subprocess.run(cmd, check=True)
    return total
