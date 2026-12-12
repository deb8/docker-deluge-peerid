#!/usr/bin/env bash
set -euo pipefail

REPO="deb8/docker-deluge-peerid"
CONTAINER="${1:-deluge}"
API="https://api.github.com/repos/${REPO}/releases/latest"

TMP="$(mktemp)"
trap 'rm -f "$TMP"' EXIT

echo "Checking latest PeerID release..."

URL="$(curl -fsSL "$API" | python3 -c '
import json
import sys

release = json.load(sys.stdin)
assets = release.get("assets", [])

matches = [
    asset["browser_download_url"]
    for asset in assets
    if asset["name"].startswith("PeerID-")
    and asset["name"].endswith("-py3.12.egg")
]

if not matches:
    raise SystemExit("No Python 3.12 PeerID egg found in latest release")

print(matches[0])
')"

FILENAME="${URL##*/}"

echo "Downloading ${FILENAME}..."
curl -fL --retry 3 "$URL" -o "$TMP"

echo "Checking Docker container..."
docker inspect "$CONTAINER" >/dev/null

echo "Creating plugin directory..."
docker exec -u root "$CONTAINER" mkdir -p /config/plugins

echo "Installing plugin..."
docker cp "$TMP" "$CONTAINER:/config/plugins/$FILENAME"

docker exec -u root "$CONTAINER" \
    chown abc:users "/config/plugins/$FILENAME"

echo
echo "PeerID plugin installed successfully."
echo "Installed file: $FILENAME"
echo
echo "Next:"
echo "1. Open Deluge Web."
echo "2. Navigate to Preferences > Plugins."
echo "3. Enable PeerID."
echo "4. Test peerid.peerid_get."
