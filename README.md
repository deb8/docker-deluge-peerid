Docker Deluge PeerID

!Build ![Latest Release](https://img.shields.io/github/v/release/deb8/docker-deluge-peerid) !License

A lightweight Deluge Core plugin that retrieves the actual 20-byte BitTorrent peer ID from the running libtorrent session.

Features
Reads the existing Deluge libtorrent session.
Retrieves the actual 20-byte peer ID.
Provides hexadecimal and ASCII representations.
Exposes an RPC method: peerid.peerid_get.
Validates the returned peer ID length.
Does not create a separate libtorrent session.
Tested Environment
Component	Version
Deluge	2.2.0
libtorrent	2.0.13
Python	3.12
Docker image	LinuxServer.io
Download

Latest release:

Download PeerID Python 3.12 (.egg)

View all releases

Installation
LinuxServer.io Docker

Download the .egg file from the Releases page and copy it into your Deluge container:

bash
docker cp PeerID-0.2.0-py3.12.egg deluge:/config/plugins/

docker exec -u root deluge chown abc:users \
  /config/plugins/PeerID-0.2.0-py3.12.egg


Then:

Open Deluge Web.
Navigate to Preferences → Plugins.
Enable PeerID.
Verify that the plugin remains enabled after restarting Deluge.
Automated Installation

The repository includes an installation script that downloads the latest release and installs it into your Deluge container.

bash
chmod +x install.sh
./install.sh

RPC API
Method
text
peerid.peerid_get

Example Request
json
{
  "method": "peerid.peerid_get",
  "params": [],
  "id": 3
}

Example Response
json
{
  "result": {
    "peer_id_hex": "2d4445323230732d742d63356a736a79217a6161",
    "peer_id_ascii": "-DE220s-t-c5jsjy!zaa",
    "peer_id_length": 20
  },
  "error": null,
  "id": 3
}

Peer ID Formats
Field	Description
peer_id_hex	40 hexadecimal characters representing the 20-byte peer ID
peer_id_ascii	20-byte ASCII representation
peer_id_length	Peer ID length in bytes (expected: 20)

Using the peer ID in announce requests

Use peer_id_hex when constructing an HTTP announce request that expects the peer ID as 40 hexadecimal characters.

For example:

text
peer_id=2d4445323230732d742d63356a736a79217a6161

Compatibility

Currently tested with:

Deluge 2.2.0
libtorrent 2.0.13
Python 3.12
LinuxServer.io Deluge Docker image

Other versions have not yet been verified.

Security

The plugin exposes peer ID information through Deluge RPC.

Protect your Deluge Web interface and daemon RPC connection with authentication.
Do not expose RPC endpoints publicly.
Never publish authentication credentials, cookies, or private configuration files.
License

GPL-3.0-or-later. See LICENSE.
