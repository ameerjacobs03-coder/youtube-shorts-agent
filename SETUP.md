# Setup guide (for beginners)

You do this **once**. After that the robot posts by itself. Take it slowly; every step is just clicking and copying.

You will collect **5 secret values** and paste them into GitHub:

| Secret name | Where it comes from |
|---|---|
| `GEMINI_API_KEY` (free) or `ANTHROPIC_API_KEY` | Step 1 (AI that writes the scripts) |
| `PIXABAY_API_KEY` (or `PEXELS_API_KEY`) | Step 2 (free video clips) |
| `YOUTUBE_CLIENT_ID` | Step 3 and 4 (permission to upload) |
| `YOUTUBE_CLIENT_SECRET` | Step 3 and 4 |
| `YOUTUBE_REFRESH_TOKEN` | Step 4 |

> 🔒 Never post these values anywhere, never put them in a file in the repo, and never send them in a chat. They only go into GitHub secrets.

---

## Step 0: Make your YouTube channel

1. Go to <https://www.youtube.com> and sign in with a Google account.
2. Click your profile picture → **Create a channel**. Pick a name that fits facts, e.g. "Mind Blown Facts".
3. Go to <https://www.youtube.com/verify> and verify with your phone number. (Without this YouTube limits uploads.)

## Step 1: Script-writing AI key (free: Google Gemini)

1. Go to <https://aistudio.google.com/apikey> and sign in with your Google account.
2. Accept the terms if asked, then click **Create API key** (pick your `shorts-robot` project if it asks).
3. Copy the key. This is `GEMINI_API_KEY`. The free tier is plenty for 6 scripts a day.

> Prefer Claude? Create a key at <https://platform.claude.com> (needs about US$5 of credit) and save it as `ANTHROPIC_API_KEY`. When that secret exists the robot uses Claude; otherwise it uses Gemini.

## Step 2: Free video clips key (Pixabay)

1. Go to <https://pixabay.com/accounts/register/> and make a free account (confirm your email).
2. Go to <https://pixabay.com/api/docs/> while signed in. Your key is shown in green near the top, under **Parameters → key**.
3. Copy it. This is `PIXABAY_API_KEY`.

> Already have a Pexels API key? You can add it as `PEXELS_API_KEY` instead; the robot uses Pexels when that key exists. (Pexels paused new API keys in November 2026.)

## Step 3: Google Cloud project (lets the robot upload)

1. Go to <https://console.cloud.google.com> and sign in with **the same Google account as your channel**.
2. At the top click the project picker → **New project**, name it `shorts-robot`, **Create**, then make sure it is selected.
3. Go to <https://console.cloud.google.com/apis/library/youtube.googleapis.com> and click **Enable** (YouTube Data API v3).
4. Go to **APIs & Services → OAuth consent screen** (sometimes called **Google Auth Platform**) → **Get started**:
   - App name: `shorts-robot`, support email: your email.
   - Audience: **External**.
   - Contact email: your email → **Create**.
5. Still there, open **Audience** and:
   - Click **Publish app** → **Confirm** (status becomes "In production").
     *Why:* while the app is in "Testing", Google expires your permission every 7 days and the robot stops. Publishing fixes that. Google will say the app is unverified; that's fine because only you use it.
6. Open **Clients** (or **Credentials → Create credentials → OAuth client ID**):
   - Application type: **Desktop app**, name `shorts-robot` → **Create**.
   - Click **Download JSON**. Save it as `client_secret.json` somewhere safe (not inside the repo).

## Step 4: Get your YouTube refresh token (on your computer)

You need Python on your computer. On Windows get it from <https://www.python.org/downloads/> (tick **"Add Python to PATH"** while installing).

1. Download this repo: on GitHub click **Code → Download ZIP** and unzip it.
2. Open a terminal (Windows: search "cmd") inside the unzipped folder and run:

   ```bash
   pip install google-auth-oauthlib
   python tools/get_refresh_token.py C:\path\to\client_secret.json
   ```

3. A browser opens. Pick **your channel's** Google account. If you see "Google hasn't verified this app", click **Advanced → Go to shorts-robot (unsafe)**. It's your own app, so this is safe. Click **Continue / Allow**.
4. The terminal prints `YOUTUBE_CLIENT_ID`, `YOUTUBE_CLIENT_SECRET` and `YOUTUBE_REFRESH_TOKEN`. Keep that window open for the next step.

## Step 5: Put the secrets in GitHub

1. Open your repo on GitHub → **Settings** → **Secrets and variables** → **Actions**.
2. Click **New repository secret** five times, one for each name in the table at the top. Names must match exactly.
3. (Optional) Open the **Variables** tab → **New repository variable**: name `PRIVACY`, value `private`. Your first videos will then be private so you can check them. Delete this variable later to go public.

## Step 6: Test it

1. In your repo click **Actions**. If asked, click **I understand my workflows, go ahead and enable them**.
2. Click **Post a YouTube Short** → **Run workflow** → set *Upload* to **no** → **Run workflow**.
3. Wait 3–5 minutes. Open the finished run, scroll to **Artifacts**, download `test-short` and watch your video. 🎉
4. Happy? Run it again with *Upload* = **yes**. Check YouTube Studio for the new Short.

From now on it posts **6 different Shorts by itself every day at 10:00** South Africa time (it takes about 15–20 minutes to make them all). (GitHub can run scheduled jobs a few minutes late; that's normal.)

> ⚠️ GitHub pauses scheduled robots in repos with no activity for 60 days. The robot saves its history after every post, which counts as activity, so this shouldn't happen while it's working.

## Let the robot learn from its views (one new login, about 5 minutes)

Since 30 Nov 2026 the robot can read how many views each Short gets, make more of the kinds that
work, and put every scary story series into its own playlist. Your first login only allowed
uploads, so you need to log in once more:

1. On your computer, download the latest version of this repo (**Code → Download ZIP**) and unzip it.
2. In that folder, open a terminal and run the same command as Step 4:

   ```bash
   python tools/get_refresh_token.py C:\path\to\client_secret.json
   ```

3. Allow everything it asks (upload videos **and** manage your YouTube account). It never deletes videos.
4. In GitHub → **Settings → Secrets and variables → Actions**, click the pencil next to
   **YOUTUBE_REFRESH_TOKEN** and paste the new value. The other two stay the same.

Until you do this, the robot keeps posting exactly as before and just skips the views and playlists.

---

## Making money: what YouTube needs (read this!)

To earn from Shorts you must join the **YouTube Partner Program**: **1,000 subscribers** plus **10 million Shorts views in 90 days** (or 4,000 watch hours on long videos). Ads money from Shorts is low per view, so it's a volume and patience game. Most channels take months.

YouTube **rejects channels with "inauthentic" content**: mass-produced, repetitive, or reused videos. This robot is built to avoid that (a new topic, new script, and different clips every time), but you should also:

- **Watch your videos** every few days. Delete anything wrong or boring.
- **Check the facts** now and then. The AI is told to only use true facts, but a wrong fact hurts trust.
- **Add your own touch**: reply to comments, make the occasional video yourself, design a channel banner and logo.
- **Don't** upload other people's clips, TV, films or music. Pixabay and Pexels clips are licensed; random YouTube or TikTok clips are not.
- The robot ticks YouTube's **"altered or synthetic content"** box, and the description says the voice is AI. Keep that on; YouTube requires disclosure for realistic AI content.

### Why only 6 a day?

YouTube gives each Google Cloud project **10,000 API "units" per day**, and one upload costs about **1,600 units**, so roughly **6 uploads a day**. Posting more often usually doesn't help anyway: quality and watch time matter more than volume. If you later want more, you can ask Google for a quota increase in the Cloud Console (they review your app).

---

## Something broke?

Open **Actions**, click the red ❌ run and read the last lines.

| Error says | Fix |
|---|---|
| `invalid_grant` | Your YouTube permission expired. Make sure the app is **Published** (Step 3.5), then redo Step 4 and update `YOUTUBE_REFRESH_TOKEN`. |
| `quotaExceeded` | You hit the daily YouTube limit. It resets at midnight Pacific time (09:00/10:00 SA time). |
| `uploadLimitExceeded` | Verify your channel (Step 0.3) or wait a day. New channels have a lower limit. |
| `Gemini error 400/403` | Check `GEMINI_API_KEY`. |
| `Gemini error 429` | Free daily limit hit; it resets the next day. |
| `authentication_error` / `credit balance` | Check `ANTHROPIC_API_KEY` and add Claude credit (only if you use Claude). |
| `401`/`400` from Pixabay or Pexels | Check `PIXABAY_API_KEY` / `PEXELS_API_KEY`. |
| `KeyError: 'YOUTUBE_REFRESH_TOKEN'`, `No clip source` etc. | A secret is missing or its name is misspelled. |
