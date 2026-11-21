"""Step 4: build the final 9:16 video with ffmpeg, tuned for retention.

* A new shot (video clip or photo) every ~1-2 seconds, each with a slow pan/zoom so the picture never sits still
* A huge hook line on screen for the first ~2 seconds
* Big pop-in captions, 1-2 words at a time; the spoken word is yellow, key words are green
* A thin progress bar along the bottom (people like to see the end coming)
* A soft whoosh on every cut (made by ffmpeg itself, so there is no copyright issue)
"""
import json
import random
import re
import subprocess
from pathlib import Path

from . import config

YELLOW = "&H0000D4FF&"  # ASS colours are BGR
GREEN = "&H00B0FF3D&"
WHITE = "&H00FFFFFF&"


def _duration(path: Path) -> float:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", str(path)],
        capture_output=True, text=True, check=True).stdout
    return float(json.loads(out)["format"]["duration"])


def _ass_time(t: float) -> str:
    h, rem = divmod(max(t, 0), 3600)
    m, s = divmod(rem, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def _clean(word: str) -> str:
    return re.sub(r"[^\w']", "", word).lower()


def _esc(text: str) -> str:
    return text.replace("\\", "").replace("{", "(").replace("}", ")")


def write_captions(words: list[dict], path: Path, hook_text: str = "",
                   highlight: list[str] | None = None, words_per_line: int = 2) -> None:
    keys = {_clean(w) for w in (highlight or [])}
    W, H = config.WIDTH, config.HEIGHT
    header = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,DejaVu Sans,108,&H00FFFFFF,&H0000FFFF,&H00000000,&H96000000,-1,0,0,0,100,100,1,0,1,9,5,5,70,70,0,1
Style: Hook,DejaVu Sans,112,&H00000000,&H0000FFFF,&H0000D4FF,&H0000D4FF,-1,0,0,0,100,100,1,0,3,22,0,8,90,90,330,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    lines = []
    if hook_text:
        hook_end = min(2.4, words[-1]["end"]) if words else 2.4
        lines.append(f"Dialogue: 1,{_ass_time(0)},{_ass_time(hook_end)},Hook,,0,0,0,,"
                     "{\\fscx60\\fscy60\\t(0,140,\\fscx108\\fscy108)\\t(140,240,\\fscx100\\fscy100)\\fad(0,180)}"
                     + _esc(hook_text.upper()))
    pop = "{\\fscx75\\fscy75\\t(0,90,\\fscx108\\fscy108)\\t(90,160,\\fscx100\\fscy100)}"
    for i in range(0, len(words), words_per_line):
        group = words[i:i + words_per_line]
        nxt = words[i + words_per_line]["start"] if i + words_per_line < len(words) else group[-1]["end"] + 0.5
        for j, w in enumerate(group):
            parts = []
            for k, g in enumerate(group):
                colour = YELLOW if k == j else GREEN if _clean(g["text"]) in keys else WHITE
                parts.append("{\\c" + colour + "}" + _esc(g["text"].upper()))
            end = group[j + 1]["start"] if j + 1 < len(group) else nxt
            lines.append(f"Dialogue: 0,{_ass_time(w['start'])},{_ass_time(end)},Cap,,0,0,0,,"
                         + (pop if j == 0 else "") + " ".join(parts))
    path.write_text(header + "\n".join(lines) + "\n", encoding="utf-8")


def _plan_cuts(total: float) -> list[float]:
    """Lengths of each shot: quick at the start, never longer than ~2.6s."""
    cuts, t = [], 0.0
    while t < total - 0.01:
        length = random.uniform(1.0, 1.5) if t < 4 else random.uniform(1.3, 2.2)
        length = min(length, total - t)
        if total - t - length < 0.8:  # don't leave a tiny last shot
            length = total - t
        cuts.append(length)
        t += length
    return cuts


def _whoosh(path: Path) -> None:
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i",
                    "anoisesrc=d=0.35:c=pink:a=0.6", "-af",
                    "highpass=f=400,lowpass=f=5000,afade=t=in:d=0.12,afade=t=out:st=0.12:d=0.23,volume=0.18",
                    str(path)], check=True)


def render(clips: list[Path], audio: Path, captions: Path, out: Path) -> float:
    total = min(_duration(audio) + 0.3, config.MAX_SECONDS)
    W, H = config.WIDTH, config.HEIGHT
    cuts = _plan_cuts(total)
    n = len(clips)
    is_photo = [c.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp") for c in clips]
    lens = [600.0 if ph else _duration(c) for c, ph in zip(clips, is_photo)]

    # which clip and where in it each shot comes from
    shots, used = [], [0.0] * n
    for k, length in enumerate(cuts):
        i = k % n
        start = 0.0 if is_photo[i] else (used[i] % max(lens[i] - length, 0.1) if lens[i] > length else 0.0)
        used[i] += length + 0.5
        shots.append((i, start, length))

    # Pass 1: cut every shot into its own small file. Seeking with -ss before -i
    # jumps straight to the right moment, so this is fast even for 4K stock clips.
    zw, zh = int(W * 1.18) // 2 * 2, int(H * 1.18) // 2 * 2
    shot_dir = out.parent / "shots"
    shot_dir.mkdir(exist_ok=True)
    shot_files = []
    for k, (i, start, length) in enumerate(shots):
        d = f"{length:.3f}"
        frames = max(int(round(length * config.FPS)), 1)
        # alternate pan directions; slow drift = "Ken Burns" feel
        xs = [f"(iw-ow)*t/{d}", f"(iw-ow)*(1-t/{d})", "(iw-ow)/2", "(iw-ow)/2"][k % 4]
        ys = ["(ih-oh)/2", "(ih-oh)/2", f"(ih-oh)*t/{d}", f"(ih-oh)*(1-t/{d})"][k % 4]
        shot = shot_dir / f"shot_{k:03d}.mp4"
        if is_photo[i]:
            # photos get a clear zoom-in so they never look frozen
            zin = k % 2 == 0
            z = f"1+0.22*on/{frames}" if zin else f"1.22-0.22*on/{frames}"
            src = ["-loop", "1", "-i", str(clips[i])]
            vf = (f"scale={W * 2}:{H * 2}:force_original_aspect_ratio=increase,crop={W * 2}:{H * 2},"
                  f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={config.FPS}")
        else:
            src = ["-ss", f"{start:.3f}", "-i", str(clips[i])]
            vf = (f"fps={config.FPS},scale={zw}:{zh}:force_original_aspect_ratio=increase,crop={zw}:{zh},"
                  f"crop={W}:{H}:x='{xs}':y='{ys}'")
        # tpad makes sure every shot is exactly the planned length even if the source is short
        vf += f",setsar=1,format=yuv420p,tpad=stop_mode=clone:stop_duration={d}"
        for attempt in range(2):
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *src, "-an", "-vf", vf,
                            "-frames:v", str(frames), "-r", str(config.FPS),
                            "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", str(shot)], check=True)
            got = _frame_count(shot)
            if got >= frames - 1 or is_photo[i]:
                break
            print(f"    shot {k}: only {got}/{frames} frames from {clips[i].name} at {start:.1f}s, retrying from 0s")
            src = ["-i", str(clips[i])]
        shot_files.append(shot)

    # Pass 2: join the shots, add effects, captions, progress bar and sound
    cmd = ["ffmpeg", "-y", "-loglevel", "error"]
    for sf in shot_files:
        cmd += ["-i", str(sf)]
    ns = len(shot_files)
    whoosh = out.parent / "whoosh.wav"
    if config.WHOOSH:
        _whoosh(whoosh)
        cmd += ["-i", str(whoosh)]
    cmd += ["-i", str(audio)]
    n = ns  # index of the whoosh input
    audio_idx = ns + (1 if config.WHOOSH else 0)

    f = []
    subs = str(captions).replace("\\", "/").replace(":", "\\:")
    f.append("".join(f"[{k}:v]" for k in range(ns)) + f"concat=n={ns}:v=1:a=0,setpts=N/{config.FPS}/TB,"
             "eq=brightness=-0.05:saturation=1.15:contrast=1.05[base]")
    f.append(f"color=c=0xFFD400:s={W}x14:r={config.FPS}:d={total:.3f}[bar]")
    f.append(f"[base][bar]overlay=x='-w+w*t/{total:.3f}':y=H-14:shortest=1,subtitles='{subs}'[vout]")

    if config.WHOOSH:
        times = [sum(cuts[:k]) for k in range(1, len(cuts))]
        f.append(f"[{n}:a]asplit={len(times) + 1}" + "".join(f"[w{k}]" for k in range(len(times) + 1)))
        f.append(f"[w{len(times)}]anull,volume=0[wz]")
        for k, t in enumerate(times):
            ms = int(max(t - 0.12, 0) * 1000)
            f.append(f"[w{k}]adelay={ms}|{ms}[d{k}]")
        mix = "".join(f"[d{k}]" for k in range(len(times))) + "[wz]"
        f.append(f"{mix}amix=inputs={len(times) + 1}:normalize=0[fx]")
        f.append(f"[{audio_idx}:a]aformat=channel_layouts=stereo,volume=1.0[vo]")
        f.append("[vo][fx]amix=inputs=2:normalize=0:duration=first[aout]")
        amap = "[aout]"
    else:
        amap = f"{audio_idx}:a"

    cmd += ["-filter_complex", ";".join(f), "-map", "[vout]", "-map", amap,
            "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.3f}", "-movflags", "+faststart", str(out)]
    subprocess.run(cmd, check=True)
    _check(out, total)
    return total


def _frame_count(path: Path) -> int:
    out = subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0",
                          "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", str(path)],
                         capture_output=True, text=True).stdout.strip()
    return int(out) if out.isdigit() else 0


def _check(path: Path, total: float) -> None:
    """Fail loudly if the picture freezes, instead of uploading a broken Short."""
    v = float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                              "stream=duration", "-of", "csv=p=0", str(path)],
                             capture_output=True, text=True).stdout.strip() or 0)
    if v < total - 0.5:
        raise RuntimeError(f"Video track is only {v:.1f}s but the voice is {total:.1f}s")
    # look at the top strip of the picture (no captions there after the hook) for still frames
    log = subprocess.run(["ffmpeg", "-hide_banner", "-ss", "2.5", "-i", str(path), "-an", "-vf",
                          f"crop={config.WIDTH}:300:0:0,freezedetect=n=-55dB:d=2.5", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    freezes = [f"{float(l.split('freeze_start:')[1]) + 2.5:.1f}" for l in log.splitlines() if "freeze_start" in l]
    if freezes:
        raise RuntimeError(f"Picture freezes at {', '.join(freezes)}s")
    print(f"    check: video {v:.1f}s, no freezes")
