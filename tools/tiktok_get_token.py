"""One-time: get the TikTok refresh token that lets the robot send drafts to your inbox.

Run on your PC:  python tools/tiktok_get_token.py
It asks for your TikTok app's Client key and Client secret, opens TikTok's sign-in page, and
after you approve, asks you to paste the address your browser lands on. It then prints the
TIKTOK_REFRESH_TOKEN to paste into GitHub (Settings > Secrets and variables > Actions).
"""
import secrets
import urllib.parse
import webbrowser

import requests

REDIRECT = "https://ascendlab.co.za/"  # must match the Redirect URI in your TikTok app's Login Kit settings


def main() -> None:
    key = input("Client key: ").strip()
    secret = input("Client secret: ").strip()
    state = secrets.token_urlsafe(12)
    url = "https://www.tiktok.com/v2/auth/authorize/?" + urllib.parse.urlencode({
        "client_key": key, "scope": "user.info.basic,video.upload", "response_type": "code",
        "redirect_uri": REDIRECT, "state": state})
    print("\nOpening TikTok. Sign in with the AscendLab TikTok account and tap Authorize.\n" + url)
    webbrowser.open(url)
    back = input("\nPaste the full address your browser landed on (starts with https://ascendlab.co.za/?code=): ").strip()
    q = urllib.parse.parse_qs(urllib.parse.urlparse(back).query)
    if q.get("state", [""])[0] != state or "code" not in q:
        raise SystemExit("That address has no valid code. Try again.")
    r = requests.post("https://open.tiktokapis.com/v2/oauth/token/", timeout=30, data={
        "client_key": key, "client_secret": secret, "code": q["code"][0],
        "grant_type": "authorization_code", "redirect_uri": REDIRECT},
        headers={"Content-Type": "application/x-www-form-urlencoded"}).json()
    if "refresh_token" not in r:
        raise SystemExit(f"TikTok said: {r}")
    print("\nAdd these three GitHub secrets:\n"
          f"  TIKTOK_CLIENT_KEY     = {key}\n  TIKTOK_CLIENT_SECRET  = (the secret you typed)\n"
          f"  TIKTOK_REFRESH_TOKEN  = {r['refresh_token']}\n"
          f"(the refresh token lasts about {int(r.get('refresh_expires_in', 0)) // 86400} days)")


if __name__ == "__main__":
    main()
