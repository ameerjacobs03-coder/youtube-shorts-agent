# YouTube Shorts robot (mind-blowing facts)

This robot makes and posts **6 different faceless YouTube Shorts every day at 10:00** (South Africa time), for free on GitHub. Topics rotate between facts, gaming, tech and survival.

Every run it:

1. **Writes a new script** with AI (Google Gemini's free tier, or Claude if you add a Claude key): a surprising true fact, a strong hook, about 45 seconds long. It remembers every topic it has done so it never repeats itself.
2. **Records an AI voiceover** with Microsoft's free neural voices (edge-tts).
3. **Downloads matching background clips** from Pixabay or Pexels (free and licensed for commercial use).
4. **Edits the video** with ffmpeg: vertical 1080×1920, clips cut to the voice, big captions where the spoken word lights up yellow.
5. **Reviews it** before posting: automatic checks for frozen picture, black frames, stalled or cut-off voice and sync problems, then an AI reviewer (Gemini) watches the video with sound and scores the hook, the facts, the audio and safety/copyright. Rejected videos are remade (up to 3 tries) and never uploaded. Every verdict is saved in `data/reviews.jsonl`.
6. **Uploads it** to your channel through the official YouTube API, marked as "altered or synthetic content".

👉 **Start here: [SETUP.md](SETUP.md)**. It takes about 30–45 minutes, once.

## Cost

| Thing | Cost |
|---|---|
| GitHub Actions | Free (public repo) or 2,000 free minutes a month (private repo; the daily batch takes about 15–20 min, so roughly 600 min a month) |
| Pixabay / Pexels clips | Free |
| AI voice | Free |
| YouTube API | Free (about 6 uploads a day) |
| Script AI | Free with Gemini. Optional Claude: about US$5–9 a month at 6 a day |

## Change things

All settings are in [`shorts/config.py`](shorts/config.py). The most useful ones can be set without touching code, in **GitHub → Settings → Secrets and variables → Actions → Variables**:

| Variable | What it does | Example |
|---|---|---|
| `NICHE` | `mix` (rotates categories), or one of `facts`, `gaming`, `tech`, `survival`, `stories`, `motivation`, `tips` | `mix` |
| `MIX` | Which categories `mix` rotates through | `facts,gaming,tech,survival` |
| `PRIVACY` | `public`, `unlisted` or `private` (default is `private` until you switch) | `public` |
| `MIN_HOOK_SCORE` / `MIN_RETENTION_SCORE` | Reviewer's pass mark out of 10 | `6` |
| `VIDEOS_PER_RUN` | How many Shorts the 10:00 run makes (keep 6 or less for the free quota) | `6` |

Posting times are in [`.github/workflows/post-shorts.yml`](.github/workflows/post-shorts.yml) (written in UTC; South Africa is UTC+2).

## Run it on your own computer (optional)

You need Python 3.11+ and ffmpeg.

```bash
pip install -r requirements.txt
export GEMINI_API_KEY=...  PIXABAY_API_KEY=...
python -m shorts.main --no-upload     # makes output/<time>/short.mp4 without posting
```
