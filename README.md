Deluge PeerID

![Build](https://github.com/deb8/docker-deluge-peerid/actions/workflows/build-plugin.yml/badge.svg) ![Latest Release](https://img.shields.io/github/v/release/deb8/docker-deluge-peerid) ![License](https://img.shields.io/badge/license-GPL--3.0-blue.svg)

A lightweight Deluge Core plugin that retrieves the actual 20-byte BitTorrent peer ID from the running libtorrent session.

Features
Reads the existing Deluge session.
Returns the full 20-byte peer ID.
Provides hexadecimal and ASCII representations.
Exposes an RPC method: peerid.peerid_get.
Validates the returned peer ID length.
No separate libtorrent session is created.
Tested environment
Component	Version
Deluge	2.2.0
libtorrent	2.0.13
Python	3.12
Docker image	LinuxServer.io
Download

Download the latest plugin:

Download PeerID Python 3.12 egg

All releases:
https://github.com/deb8/docker-deluge-peerid/releases

Installation
LinuxServer.io Docker

Download the .egg from Releases and run:

bash
docker cp PeerID-0.2.0-py3.12.egg deluge:/config/plugins/
docker exec -u root deluge chown abc:users /config/plugins/PeerID-0.2.0-py3.12.egg


Then:

Open Deluge Web.
Open Preferences.
Select Plugins.
Enable PeerID.
Automated installation
bash
chmod +x install.sh
./install.sh


The installer downloads the latest release and copies it into the Deluge container.

RPC API

Method:

text
peerid.peerid_get


Example request:

json
{
  "method": "peerid.peerid_get",
  "params": [],
  "id": 3
}


Example response:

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

Peer ID formats
Field	Description
peer_id_hex	40 hexadecimal characters
peer_id_ascii	20-byte ASCII representation
peer_id_length	Expected value: 20

Use the hexadecimal representation when constructing an announce request that expects hex-encoded peer ID data.

Compatibility

Currently tested with Deluge 2.2.0, libtorrent 2.0.13 and Python 3.12.

Other versions are not yet verified.

Security

The plugin exposes peer ID information through Deluge RPC.

Protect your Deluge Web interface and daemon RPC connection with authentication. Do not expose RPC endpoints publicly.

Never publish authentication credentials, cookies or private configuration files.

License

GPL-3.0-or-later.
