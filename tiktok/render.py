"""Build one 9:16 AscendLab TikTok with ffmpeg.

Look: the shop's dark slate, cream text, Anton headings, gold for the spoken word, a red "ascendlab.co.za"
pill on the end card. Product photos sit as a cream-framed card over a blurred, darkened copy of
themselves, with a slow zoom. Text stays out of TikTok's own buttons (right side, bottom caption area).
"""
import json
import random
import re
import subprocess
from pathlib import Path

from shorts.render import _ass_time, _whoosh

from . import brand

W, H, FPS = 1080, 1920, 30
END = 2.6  # seconds of end card after the voice
FONTS = str(Path(__file__).resolve().parent.parent / "assets" / "fonts").replace("\\", "/").replace(":", "\\:")
STILL = (".jpg", ".jpeg", ".png", ".webp")


def _bgr(hexrgb: str, alpha: str = "00") -> str:
    return f"&H{alpha}{hexrgb[4:6]}{hexrgb[2:4]}{hexrgb[0:2]}"


CREAM, GOLD, SLATE, RED, STEEL = (_bgr(c) for c in (brand.CREAM, brand.GOLD, brand.SLATE, brand.RED, brand.STEEL))
SOFTRED = _bgr("F08A7E")  # the shop's red, lifted so it reads on dark video


def duration(path: Path) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", str(path)],
                         capture_output=True, text=True, check=True).stdout
    return float(json.loads(out)["format"]["duration"])


def _esc(t: str) -> str:
    return t.replace("\\", "").replace("{", "(").replace("}", ")").replace("\n", " ")


def _key(w: str) -> str:
    return re.sub(r"[^\w']", "", w).lower()


def write_ass(path: Path, words: list[dict], data: dict, product: dict, voice_end: float, total: float,
              offset: float) -> None:
    keys = {_key(w) for w in data.get("highlight_words", [])}
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Mark,Anton,58,{CREAM}&,{CREAM}&,&H00000000&,&H80000000&,0,0,0,0,100,100,10,0,1,0,3,8,60,60,150,1
Style: Tag,Inter SemiBold,40,{STEEL}&,{STEEL}&,&H00000000&,&H80000000&,0,0,0,0,100,100,6,0,1,0,2,8,60,60,232,1
Style: Hook,Anton,136,{CREAM}&,{CREAM}&,{_bgr(brand.SLATE, '18')}&,&H00000000&,0,0,0,0,100,100,2,0,3,28,0,8,100,140,360,1
Style: Cap,Anton,112,{CREAM}&,{CREAM}&,&H00000000&,&HA0000000&,0,0,0,0,100,100,2,0,1,8,5,2,90,150,600,1
Style: Brand,Anton,150,{CREAM}&,{CREAM}&,&H00000000&,&H80000000&,0,0,0,0,100,100,12,0,1,0,4,5,60,60,0,1
Style: Line,Inter SemiBold,58,{CREAM}&,{CREAM}&,&H00000000&,&H80000000&,0,0,0,0,100,100,1,0,1,0,3,5,60,60,0,1
Style: Url,Anton,76,{CREAM}&,{CREAM}&,{RED}&,&H00000000&,0,0,0,0,100,100,4,0,3,22,0,5,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    def add(layer, a, b, style, text):
        ev.append(f"Dialogue: {layer},{_ass_time(a)},{_ass_time(b)},{style},,0,0,0,,{text}")

    hook_end = min(2.3, voice_end)
    add(2, 0, voice_end, "Mark", "{\\c" + CREAM + "&}ASCEND{\\c" + STEEL + "&}LAB")
    add(2, hook_end, voice_end, "Tag", "{\\fad(250,0)}" + _esc(product["short"].upper()))
    hook = " ".join(("{\\c" + GOLD + "&}" + _esc(w.upper()) + "{\\c" + CREAM + "&}") if _key(w) in keys else _esc(w.upper())
                    for w in data["on_screen_hook"].split())
    add(3, 0, hook_end, "Hook", "{\\fscx70\\fscy70\\t(0,140,\\fscx106\\fscy106)\\t(140,230,\\fscx100\\fscy100)\\fad(0,160)}" + hook)

    pop = "{\\fscx78\\fscy78\\t(0,80,\\fscx106\\fscy106)\\t(80,150,\\fscx100\\fscy100)}"
    n = 2
    for i in range(0, len(words), n):
        grp = words[i:i + n]
        nxt = words[i + n]["start"] + offset if i + n < len(words) else min(grp[-1]["end"] + offset + 0.4, voice_end)
        for j, w in enumerate(grp):
            a = max(w["start"] + offset, 0)
            if a < hook_end - 0.05:  # the hook card is on screen: captions start after it
                a = hook_end if (grp[-1]["end"] + offset) > hook_end else None
                if a is None:
                    continue
            b = grp[j + 1]["start"] + offset if j + 1 < len(grp) else nxt
            if b <= a:
                continue
            parts = []
            for k, g in enumerate(grp):
                col = GOLD if k == j else SOFTRED if _key(g["text"]) in keys else CREAM
                parts.append("{\\c" + col + "&}" + _esc(g["text"].upper()))
            add(0, a, b, "Cap", (pop if j == 0 else "") + " ".join(parts))

    # end card
    e0 = voice_end
    fade = "{\\fad(220,0)"
    add(4, e0, total, "Brand", fade + "\\pos(540,1150)\\fscx85\\fscy85\\t(0,200,\\fscx100\\fscy100)}"
        "{\\c" + CREAM + "&}ASCEND{\\c" + STEEL + "&}LAB")
    add(4, e0 + 0.15, total, "Line", fade + "\\pos(540,1268)}" + _esc(data.get("end_line", "Max your skin.")))
    add(4, e0 + 0.3, total, "Url", fade + "\\pos(540,1405)}" + brand.SITE.upper())
    path.write_text(head + "\n".join(ev) + "\n", encoding="utf-8")


def _cuts(span: float) -> list[float]:
    cuts, t = [], 0.0
    while t < span - 0.01:
        L = random.uniform(0.9, 1.3) if t < 3 else random.uniform(1.3, 1.9)
        L = min(L, span - t)
        if span - t - L < 0.7:
            L = span - t
        cuts.append(L)
        t += L
    return cuts


def _shot(src: Path, length: float, out: Path, k: int, start: float = 0.0, end_card: bool = False) -> None:
    frames = max(int(round(length * FPS)), 1)
    if src.suffix.lower() in STILL or end_card:
        amt = 0.06 if end_card else 0.12
        z = f"1+{amt}*on/{frames}" if k % 2 == 0 or end_card else f"{1 + amt}-{amt}*on/{frames}"
        fw, fh, fy = (620, 760, -330) if end_card else (880, 1120, -60)
        dark, tint = (-0.2, 0.8) if end_card else (-0.1, 0.62)  # the shop's slate over a soft blur
        fc = (f"[0]split[a][b];[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=30:2,"
              f"eq=brightness={dark}:saturation=0.8,drawbox=c=0x{brand.SLATE}@{tint}:t=fill,vignette=PI/4[bg];"
              f"[b]scale={fw}:{fh}:force_original_aspect_ratio=decrease,pad=iw+14:ih+14:7:7:color=0x{brand.CREAM}[fg];"
              f"[bg][fg]overlay=(W-w)/2:(H-h)/2+({fy}),scale={W * 2}:{H * 2},"
              f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS},setsar=1,format=yuv420p[v]")
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", str(src), "-filter_complex", fc, "-map", "[v]"]
    else:
        d = f"{length:.3f}"
        zw, zh = int(W * 1.14) // 2 * 2, int(H * 1.14) // 2 * 2
        xs = [f"(iw-ow)*t/{d}", f"(iw-ow)*(1-t/{d})", "(iw-ow)/2", "(iw-ow)/2"][k % 4]
        ys = ["(ih-oh)/2", "(ih-oh)/2", f"(ih-oh)*t/{d}", f"(ih-oh)*(1-t/{d})"][k % 4]
        vf = (f"fps={FPS},scale={zw}:{zh}:force_original_aspect_ratio=increase,crop={zw}:{zh},crop={W}:{H}:x='{xs}':y='{ys}',"
              f"eq=brightness=-0.04:saturation=1.08:contrast=1.06,setsar=1,format=yuv420p,tpad=stop_mode=clone:stop_duration={d}")
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{start:.2f}", "-i", str(src), "-an", "-vf", vf]
    subprocess.run(cmd + ["-frames:v", str(frames), "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast",
                          "-crf", "16", str(out)], check=True)


def _bed(path: Path, seconds: float) -> None:
    """Soft, warm pad made by ffmpeg itself (no music copyright). Ameer can add a TikTok sound on top."""
    s = f"{seconds:.2f}"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error",
                    "-f", "lavfi", "-i", f"sine=f=196:d={s}", "-f", "lavfi", "-i", f"sine=f=293.66:d={s}",
                    "-f", "lavfi", "-i", f"sine=f=392:d={s}", "-f", "lavfi", "-i", f"anoisesrc=d={s}:c=pink:a=0.25",
                    "-filter_complex", "[0][1][2][3]amix=inputs=4:normalize=0,lowpass=f=1200,tremolo=f=0.4:d=0.35,"
                    f"afade=t=in:d=0.6,afade=t=out:st={max(seconds - 1.2, 0):.2f}:d=1.2,volume=0.05",
                    "-ac", "2", "-ar", "44100", str(path)], check=True)


def render(media: list[Path], end_image: Path | None, audio: Path, words: list[dict], data: dict,
           product: dict, out: Path) -> float:
    work = out.parent
    offset = 0.12
    voice_end = duration(audio) + offset + 0.25
    total = voice_end + END
    cuts = _cuts(voice_end)
    lens = [600.0 if m.suffix.lower() in STILL else duration(m) for m in media]
    used = [0.0] * len(media)
    shots = []
    for k, L in enumerate(cuts):
        i = k % len(media)
        st = 0.0 if lens[i] >= 600 else (used[i] % max(lens[i] - L, 0.1) if lens[i] > L + 0.2 else 0.0)
        used[i] += L + 0.4
        f = work / f"shot_{k:02d}.mp4"
        _shot(media[i], L, f, k, st)
        shots.append(f)
    endf = work / "shot_end.mp4"
    if end_image:
        _shot(end_image, END, endf, 0, end_card=True)
    else:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i",
                        f"color=c=0x{brand.SLATE}:s={W}x{H}:r={FPS}:d={END:.2f}", "-vf", "vignette=PI/4,format=yuv420p",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", str(endf)], check=True)
    shots.append(endf)

    ass = work / "captions.ass"
    write_ass(ass, words, data, product, voice_end, total, offset)
    bed, whoosh = work / "bed.wav", work / "whoosh.wav"
    _bed(bed, total)
    _whoosh(whoosh)

    cmd = ["ffmpeg", "-y", "-loglevel", "error"]
    for s in shots:
        cmd += ["-i", str(s)]
    ns = len(shots)
    cmd += ["-i", str(audio), "-i", str(bed), "-i", str(whoosh)]
    va, ba, wa = ns, ns + 1, ns + 2
    subs = str(ass).replace("\\", "/").replace(":", "\\:")
    times = [sum(cuts[:k]) for k in range(1, len(cuts) + 1)]  # every cut incl. into the end card
    f = ["".join(f"[{k}:v]" for k in range(ns)) + f"concat=n={ns}:v=1:a=0,setpts=N/{FPS}/TB,"
         f"unsharp=5:5:0.5,vignette=PI/5,subtitles='{subs}':fontsdir='{FONTS}'[vout]"]
    f.append(f"[{wa}:a]asplit={len(times)}" + "".join(f"[w{k}]" for k in range(len(times))))
    for k, t in enumerate(times):
        ms = int(max(t - 0.12, 0) * 1000)
        f.append(f"[w{k}]adelay={ms}|{ms}[d{k}]")
    ms = int(offset * 1000)
    f.append(f"[{va}:a]aformat=channel_layouts=stereo,aresample=44100,adelay={ms}|{ms},loudnorm=I=-14:TP=-1.5:LRA=11[vo]")
    f.append("[vo][" + f"{ba}:a]" + "".join(f"[d{k}]" for k in range(len(times)))
             + f"amix=inputs={len(times) + 2}:normalize=0:duration=longest,apad[aout]")
    cmd += ["-filter_complex", ";".join(f), "-map", "[vout]", "-map", "[aout]", "-c:v", "libx264", "-preset", "medium",
            "-crf", "18", "-profile:v", "high", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
            "-t", f"{total:.3f}", "-movflags", "+faststart", str(out)]
    subprocess.run(cmd, check=True)
    return total
