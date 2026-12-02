"""Step 5: upload the video to YouTube with the official YouTube Data API.

Uses a refresh token you create once on your own computer with
tools/get_refresh_token.py, so the robot never needs your Google password.
"""
import os
from pathlib import Path

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

from . import config

# No scopes are requested on refresh: the access token simply gets whatever the login allowed.
# The original login allows uploads only; a new login with tools/get_refresh_token.py also lets
# the robot read view counts and manage playlists (see shorts/stats.py).


def _youtube():
    creds = Credentials(
        token=None,
        refresh_token=os.environ["YOUTUBE_REFRESH_TOKEN"],
        client_id=os.environ["YOUTUBE_CLIENT_ID"],
        client_secret=os.environ["YOUTUBE_CLIENT_SECRET"],
        token_uri="https://oauth2.googleapis.com/token",
    )
    return build("youtube", "v3", credentials=creds, cache_discovery=False)


def _publish_at() -> str | None:
    """Today's PUBLISH_AT_UTC (e.g. "07:00" = 09:00 SAST) if it is still at least 15 minutes away."""
    hhmm = os.getenv("PUBLISH_AT_UTC", "").strip()
    if not hhmm or config.PRIVACY != "public":
        return None
    from datetime import datetime, timedelta, timezone
    now = datetime.now(timezone.utc)
    h, m = (int(x) for x in hhmm.split(":"))
    at = now.replace(hour=h, minute=m, second=0, microsecond=0)
    return at.strftime("%Y-%m-%dT%H:%M:%SZ") if at - now >= timedelta(minutes=15) else None


def upload(video: Path, title: str, description: str, tags: list[str]) -> str:
    publish_at = _publish_at()
    body = {
        "snippet": {
            "title": title[:100],
            "description": description[:5000],
            "tags": tags[:15],
            "categoryId": config.CATEGORY_ID,
        },
        "status": {
            "privacyStatus": config.PRIVACY,
            "selfDeclaredMadeForKids": False,
            # YouTube's "altered or synthetic content" disclosure
            "containsSyntheticMedia": config.DECLARE_SYNTHETIC,
        },
    }
    if publish_at:  # uploaded private, YouTube makes it public at the set time
        body["status"]["privacyStatus"] = "private"
        body["status"]["publishAt"] = publish_at
        print(f"    scheduled to go public at {publish_at}")
    request = _youtube().videos().insert(
        part="snippet,status", body=body,
        media_body=MediaFileUpload(str(video), mimetype="video/mp4", resumable=True, chunksize=8 << 20),
    )
    response = None
    while response is None:
        _, response = request.next_chunk()
    return response["id"]
