from setuptools import setup, find_packages

setup(
    name="PeerID",
    version="0.2.0",
    packages=find_packages(),
    entry_points={
        "deluge.plugin.core": [
            "PeerID = deluge_peerid:CorePlugin",
        ],
    },
    zip_safe=True,
)
