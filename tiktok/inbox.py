"""Send a finished video to Ameer's TikTok inbox as a draft (TikTok Content Posting API, "upload").

Needs three GitHub secrets, made once with tools/tiktok_get_token.py (see TIKTOK_SETUP.md):
TIKTOK_CLIENT_KEY, TIKTOK_CLIENT_SECRET, TIKTOK_REFRESH_TOKEN.

TikTok then shows a notification in the app; Ameer taps it, adds the caption and posts.
Limits from TikTok: 6 upload starts per minute, at most 5 drafts waiting per 24 hours.
"""
import os
import time
from pathlib import Path

import requests

API = "https://open.tiktokapis.com/v2"
_token: str | None = None


def access_token() -> str:
    global _token
    if _token:
        return _token
    r = requests.post(f"{API}/oauth/token/", timeout=30, data={
        "client_key": os.environ["TIKTOK_CLIENT_KEY"], "client_secret": os.environ["TIKTOK_CLIENT_SECRET"],
        "grant_type": "refresh_token", "refresh_token": os.environ["TIKTOK_REFRESH_TOKEN"]},
        headers={"Content-Type": "application/x-www-form-urlencoded"})
    body = r.json()
    if r.status_code != 200 or "access_token" not in body:
        raise RuntimeError(f"TikTok sign-in failed ({r.status_code}): {body}. Run tools/tiktok_get_token.py again.")
    if body.get("refresh_token") and body["refresh_token"] != os.environ["TIKTOK_REFRESH_TOKEN"]:
        print("    note: TikTok issued a new refresh token; the old one keeps working until it expires "
              f"({body.get('refresh_expires_in', '?')}s). Update the TIKTOK_REFRESH_TOKEN secret when convenient.")
    _token = body["access_token"]
    return _token


def send_draft(video: Path) -> str:
    size = video.stat().st_size
    if size > 64 * 1024 * 1024:
        raise RuntimeError("video over 64 MB: single-chunk upload not allowed")
    hdr = {"Authorization": f"Bearer {access_token()}", "Content-Type": "application/json; charset=UTF-8"}
    r = requests.post(f"{API}/post/publish/inbox/video/init/", timeout=30, headers=hdr, json={
        "source_info": {"source": "FILE_UPLOAD", "video_size": size, "chunk_size": size, "total_chunk_count": 1}})
    body = r.json()
    if r.status_code != 200 or body.get("error", {}).get("code") not in (None, "ok"):
        raise RuntimeError(f"TikTok upload start failed ({r.status_code}): {body.get('error')}")
    pid, url = body["data"]["publish_id"], body["data"]["upload_url"]
    with open(video, "rb") as f:
        up = requests.put(url, data=f.read(), timeout=300, headers={
            "Content-Type": "video/mp4", "Content-Length": str(size), "Content-Range": f"bytes 0-{size - 1}/{size}"})
    if up.status_code not in (200, 201):
        raise RuntimeError(f"TikTok upload failed ({up.status_code}): {up.text[:300]}")
    for _ in range(12):
        time.sleep(5)
        s = requests.post(f"{API}/post/publish/status/fetch/", timeout=30, headers=hdr, json={"publish_id": pid}).json()
        status = s.get("data", {}).get("status")
        if status in ("SEND_TO_USER_INBOX", "PUBLISH_COMPLETE"):
            print(f"    sent to the TikTok inbox ({pid})")
            return pid
        if status == "FAILED":
            raise RuntimeError(f"TikTok processing failed: {s['data'].get('fail_reason')}")
    print(f"    TikTok still processing {pid}; it should reach the inbox shortly")
    return pid
