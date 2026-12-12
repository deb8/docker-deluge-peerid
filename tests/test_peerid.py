import importlib.util
import pathlib
import unittest

module_path = (
    pathlib.Path(__file__).parent.parent
    / "deluge_peerid"
    / "peerid.py"
)

spec = importlib.util.spec_from_file_location(
    "peerid_module", module_path
)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

peer_id_bytes = module.peer_id_bytes


class PeerIDTests(unittest.TestCase):

    def setUp(self):
        self.peer_id = b"-DE220s-t-c5jsjy!zaa"

    def test_bytes(self):
        self.assertEqual(peer_id_bytes(self.peer_id), self.peer_id)

    def test_bytearray(self):
        self.assertEqual(
            peer_id_bytes(bytearray(self.peer_id)),
            self.peer_id,
        )

    def test_hex_string(self):
        self.assertEqual(
            peer_id_bytes(self.peer_id.hex()),
            self.peer_id,
        )

    def test_length(self):
        self.assertEqual(len(peer_id_bytes(self.peer_id)), 20)

    def test_invalid_length(self):
        with self.assertRaises(ValueError):
            peer_id_bytes(b"invalid")

    def test_ascii_conversion(self):
        self.assertEqual(
            peer_id_bytes(self.peer_id).decode("ascii"),
            "-DE220s-t-c5jsjy!zaa",
        )


if __name__ == "__main__":
    unittest.main()
