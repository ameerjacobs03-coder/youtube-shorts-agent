# AscendLab TikTok robot: setup

Every day the robot makes **6 AscendLab TikToks** (10-15 seconds, product close-ups, AI voice, AscendLab
look, `ascendlab.co.za` end card) in two batches of 3: about **06:45** and **14:45** South Africa time.

Each batch:

1. Sends the 3 videos to your **TikTok inbox as drafts** (once step B below is done). TikTok allows at most
   5 drafts waiting at once, which is why there are two batches.
2. Puts the videos on GitHub as a backup download (Releases, `tiktok-<date>`).
3. Opens a GitHub issue **"TikTok drafts <date>"** with the caption + hashtags for each video, ready to copy.
   GitHub emails you when it appears.

**You:** open TikTok, tap the inbox notification, paste the caption, optionally add a sound, tap Post.
Spread the posts out over the day (e.g. 8am, 11am, 1pm, 4pm, 6pm, 8pm).

## Keeping videos safe on TikTok

* Scripts only use cosmetic wording ("smoother-looking", "hydrated"): no treat/cure/heal, no conditions,
  no promised results, no before-and-afters, no health claims for the gummies. Every script is checked twice
  (a banned-word list and a separate Gemini check) and rewritten or dropped if it fails.
* Footage is your own product photos from ascendlab.co.za plus free-for-commercial-use Pixabay/Pexels clips.
  Gemini looks at every clip and rejects anything off-brand, with text/logos, or before-and-after style.
* The background sound is made by the robot itself (no copyright). If you add a TikTok sound and your
  account is a **Business** account, pick from the **Commercial Music Library** only.
* When you post, turn on **"AI-generated content"** under More options (the voice is AI), and tick
  **"Disclose post content > Your brand"** because it promotes your own products.

## A. Nothing to set up for the videos

The robot uses the same GitHub secrets as the YouTube robot (Gemini, Pixabay). It works from day one: until
step B is done, use the GitHub issue + release to download and upload by hand.

## B. Let the robot send drafts to your TikTok inbox (about 20 minutes, once)

1. Go to <https://developers.tiktok.com>, log in with the **AscendLab TikTok account**, and register as a developer.
2. **Manage apps > Connect an app.** Name: `AscendLab Drafts`. Fill in the description
   ("Sends AscendLab's own product videos to our TikTok inbox as drafts"), category, an icon (your logo),
   Terms of Service URL and Privacy Policy URL (your site's policy page), platform **Web**, website
   `https://ascendlab.co.za`. TikTok asks you to verify the website: send Claude the file or TXT record it gives you.
3. **Add products:** *Login Kit* (Redirect URI: `https://ascendlab.co.za/`) and *Content Posting API*.
   Leave "Direct Post" **off**. Scopes: `user.info.basic`, `video.upload`.
4. Top of the app page: switch to **Sandbox**, create one, and under *Target users* add your TikTok account.
   Copy the sandbox **Client key** and **Client secret**.
5. On your PC: `python tools/tiktok_get_token.py`, paste the key and secret, approve in the browser, then
   paste back the address you land on (it starts with `https://ascendlab.co.za/?code=`).
6. Add the three lines it prints as GitHub secrets (repo > Settings > Secrets and variables > Actions):
   `TIKTOK_CLIENT_KEY`, `TIKTOK_CLIENT_SECRET`, `TIKTOK_REFRESH_TOKEN`.

If TikTok refuses inbox uploads from the sandbox, click **Submit for review** for the `video.upload` scope
(this is a much lighter review than the one for automatic public posting). Until then the daily videos keep
coming through the GitHub issue.

## Running it by hand

GitHub > Actions > **AscendLab TikTok drafts** > Run workflow. Choose how many, whether to send to the inbox,
and optionally the products (`ghk_cu_serum, bounce_serum, retinol_serum, eye_patches, hydration_mist,
body_lotion, stem_cell_scalp, rosemary_root, gummies`) and ideas (`spotlight, ingredient, tip, routine, myth, pov`).

Products, taglines and the allowed facts live in `tiktok/brand.py`: update it when the shop changes.
