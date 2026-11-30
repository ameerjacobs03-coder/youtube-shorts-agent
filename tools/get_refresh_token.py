"""Run this ONCE on your own computer to let the robot upload to your channel.

    pip install google-auth-oauthlib
    python tools/get_refresh_token.py path/to/client_secret.json

A browser window opens, you sign in with the Google account that owns your
YouTube channel, and click Allow. The script then prints three values to paste
into GitHub secrets. Never share them with anyone.
"""
import json
import sys

from google_auth_oauthlib.flow import InstalledAppFlow

# upload: post Shorts. youtube: read each Short's views and put story parts in playlists,
# so the robot can learn what works (it never deletes videos).
SCOPES = ["https://www.googleapis.com/auth/youtube.upload", "https://www.googleapis.com/auth/youtube"]

if len(sys.argv) != 2:
    sys.exit("Usage: python tools/get_refresh_token.py client_secret.json")

flow = InstalledAppFlow.from_client_secrets_file(sys.argv[1], SCOPES)
creds = flow.run_local_server(port=0, access_type="offline", prompt="consent")
info = json.load(open(sys.argv[1]))
client = info.get("installed") or info.get("web")

print("\nPaste these into GitHub > Settings > Secrets and variables > Actions:\n")
print(f"YOUTUBE_CLIENT_ID      = {client['client_id']}")
print(f"YOUTUBE_CLIENT_SECRET  = {client['client_secret']}")
print(f"YOUTUBE_REFRESH_TOKEN  = {creds.refresh_token}")
