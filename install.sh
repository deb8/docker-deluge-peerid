
#!/usr/bin/env bash
set -euo pipefail

REPO="deb8/deluge-peerid"
CONTAINER="${1:-deluge}"
VERSION="0.2.0"
FILENAME="PeerID-${VERSION}-py3.12.egg"

URL="https://github.com/${REPO}/releases/latest/download/${FILENAME}"
TMP="$(mktemp)"

cleanup() {
    rm -f "$TMP"
}
trap cleanup EXIT

echo "Downloading Deluge PeerID ${VERSION}..."

curl -fL --retry 3 "$URL" -o "$TMP"

echo "Checking Docker container..."
docker inspect "$CONTAINER" >/dev/null

echo "Creating plugin directory..."
docker exec -u root "$CONTAINER" \
    mkdir -p /config/plugins

echo "Installing plugin..."
docker cp "$TMP" "$CONTAINER:/config/plugins/$FILENAME"

docker exec -u root "$CONTAINER" \
    chown abc:users "/config/plugins/$FILENAME"

echo
echo "PeerID plugin installed successfully."
echo
echo "Next:"
echo "1. Open Deluge Web."
echo "2. Go to Preferences > Plugins."
echo "3. Enable PeerID."
echo "4. Query peerid.peerid_get through RPC."
echo
echo "No container restart is requested."
