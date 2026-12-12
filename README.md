# Docker Deluge PeerID

![Build](https://github.com/deb8/docker-deluge-peerid/actions/workflows/build-plugin.yml/badge.svg)
[![Latest Release](https://img.shields.io/github/v/release/deb8/docker-deluge-peerid)](https://github.com/deb8/docker-deluge-peerid/releases/latest)
![License](https://img.shields.io/badge/license-GPL--3.0-blue.svg)

A lightweight Deluge Core plugin that retrieves the actual 20-byte BitTorrent peer ID from the running libtorrent session.

## Features

- Reads the existing Deluge libtorrent session.
- Retrieves the actual 20-byte peer ID.
- Provides hexadecimal and ASCII representations.
- Exposes the RPC method `peerid.peerid_get`.
- Validates that the peer ID is exactly 20 bytes.
- Does not create a separate libtorrent session.

## Tested Environment

| Component | Version |
|---|---|
| Deluge | 2.2.0 |
| libtorrent | 2.0.13 |
| Python | 3.12 |
| Docker image | LinuxServer.io |

These are the target environment versions. Other combinations have not been verified.

## Download

Download the Python 3.12 plugin:

[**PeerID-1.0.0-py3.12.egg**](https://github.com/deb8/docker-deluge-peerid/releases/latest/download/PeerID-1.0.0-py3.12.egg)

[View all releases](https://github.com/deb8/docker-deluge-peerid/releases)

## Installation

### LinuxServer.io Docker

Download the `.egg` from Releases.

Copy it into your Deluge container:

```bash
docker cp PeerID-1.0.0-py3.12.egg deluge:/config/plugins/

docker exec -u root deluge chown abc:users \
  /config/plugins/PeerID-1.0.0-py3.12.egg
```

Then:

1. Open Deluge Web.
2. Navigate to Preferences > Plugins.
3. Enable PeerID.
4. Verify that PeerID remains enabled after restarting Deluge.

### Automated Installation

The included installer automatically discovers the latest GitHub release and downloads its Python 3.12 egg.

```bash
chmod +x install.sh
./install.sh
```

Specify another Docker container name if necessary:

```bash
./install.sh my-deluge-container
```

The installer copies the plugin but does not automatically enable it.

## RPC API

The plugin exposes the `peerid.peerid_get` method through the Deluge Web JSON API.

### Authentication

First, authenticate with Deluge Web and save the session cookie:

```bash
curl -s -c /tmp/deluge-cookies \
  -H 'Content-Type: application/json' \
  -d '{
    "method": "auth.login",
    "params": ["YOUR_DELUGE_WEB_PASSWORD"],
    "id": 1
  }' \
  http://127.0.0.1:8112/json
```

Replace YOUR_DELUGE_WEB_PASSWORD with your Deluge Web password.

A successful response contains:

```json
{"result": true, "error": null, "id": 1}
```

### Retrieve the peer ID

Execute the plugin RPC method using the authenticated session:

```bash
curl -s -b /tmp/deluge-cookies \
  -H 'Content-Type: application/json' \
  -d '{
    "method": "peerid.peerid_get",
    "params": [],
    "id": 3
  }' \
  http://127.0.0.1:8112/json
```

Replace the URL with your Deluge Web address if accessing it remotely.

### Example response

```json
{
  "result": {
    "peer_id_hex": "2d4445323230732d742d63356a736a79217a6161",
    "peer_id_ascii": "-DE220s-t-c5jsjy!zaa",
    "peer_id_length": 20
  },
  "error": null,
  "id": 3
}
```

### Response fields

| Field | Description |
|---|---|
| `peer_id_hex` | 40 hexadecimal characters representing the 20-byte peer ID |
| `peer_id_ascii` | ASCII representation of the peer ID |
| `peer_id_length` | Peer ID length in bytes (expected: 20) |

### Using the peer ID in an announce request

Use `peer_id_hex` when constructing an HTTP announce request that expects the peer ID as 40 hexadecimal characters.

For example:

```text
peer_id=2d4445323230732d742d63356a736a79217a6161
```

The hexadecimal representation encodes the original 20-byte peer ID.

## Compatibility

Currently targeted at:

- Deluge 2.2.0
- libtorrent 2.0.13
- Python 3.12
- LinuxServer.io Deluge Docker image

Other versions have not yet been verified.

## Development

Run the unit tests:

```bash
python3 -m unittest discover -s tests -v
```

Build the plugin:

```bash
python3 -m pip install setuptools wheel
python3 setup.py bdist_egg
```

The resulting `.egg` is placed in `dist/`.

## GitHub Releases

Push a version tag beginning with `v` to trigger an automated build and GitHub Release.

For example:

```bash
git tag v1.0.0
git push origin v1.0.0
```

GitHub Actions will:

1. Set up Python 3.12.
2. Run the unit tests.
3. Build the Deluge `.egg`.
4. Verify the package.
5. Upload the build artifact.
6. Publish the `.egg` as a GitHub Release asset.

## Security

The plugin exposes peer ID information through Deluge RPC.

- Protect the Deluge Web interface and daemon RPC connection with authentication.
- Do not expose RPC endpoints publicly.
- Never publish authentication credentials, cookies, or private configuration files.

## License

GPL-3.0-or-later. See [LICENSE](LICENSE).
