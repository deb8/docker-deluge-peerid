
import logging

from deluge.plugins.pluginbase import CorePluginBase
from deluge.core.rpcserver import export
from deluge import component

log = logging.getLogger(__name__)


class CorePlugin(CorePluginBase):

    def enable(self):
        self.core = component.get("Core")
        log.info("PeerID plugin enabled")

    def disable(self):
        log.info("PeerID plugin disabled")

    @export
    def peerid_get(self):
        pid = self.core.session.id()

        if hasattr(pid, "to_bytes"):
            raw = pid.to_bytes()
        elif isinstance(pid, bytes):
            raw = pid
        else:
            raw = bytes(str(pid), "latin-1")

        return {
            "peer_id_hex": raw.hex(),
            "peer_id_ascii": raw.decode("ascii", errors="replace"),
            "peer_id_length": len(raw),
        }
