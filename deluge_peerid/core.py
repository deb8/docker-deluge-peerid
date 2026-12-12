import logging

from deluge import component
from deluge.core.rpcserver import export
from deluge.plugins.pluginbase import CorePluginBase

from .peerid import peer_id_bytes

log = logging.getLogger(__name__)


class Core(CorePluginBase):

    def enable(self):
        self.core = component.get("Core")
        log.info("PeerID plugin enabled")

    def disable(self):
        log.info("PeerID plugin disabled")

    @export
    def peerid_get(self):
        peer_id = self.core.session.id()
        raw = peer_id_bytes(peer_id)

        return {
            "peer_id_hex": raw.hex(),
            "peer_id_ascii": raw.decode("ascii", errors="replace"),
            "peer_id_length": len(raw),
        }
