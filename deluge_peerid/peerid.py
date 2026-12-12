
def peer_id_bytes(peer_id):
    """Convert a libtorrent peer ID into exactly 20 bytes."""

    if isinstance(peer_id, bytes):
        raw = peer_id
    elif isinstance(peer_id, (bytearray, memoryview)):
        raw = bytes(peer_id)
    elif isinstance(peer_id, str):
        if len(peer_id) == 40:
            try:
                raw = bytes.fromhex(peer_id)
            except ValueError:
                raw = peer_id.encode("latin-1")
        else:
            raw = peer_id.encode("latin-1")
    elif hasattr(peer_id, "to_bytes"):
        raw = peer_id.to_bytes()
    else:
        raw = bytes(peer_id)

    if len(raw) != 20:
        raise ValueError(
            f"Invalid BitTorrent peer ID length: "
            f"expected 20 bytes, received {len(raw)}"
        )

    return raw
