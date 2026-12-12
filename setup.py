from setuptools import find_packages, setup

setup(
    name="PeerID",
    version="1.0.0",
    description="Deluge plugin to retrieve the active libtorrent peer ID",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    license="GPL-3.0-or-later",
    packages=find_packages(),
    python_requires=">=3.8",
    entry_points={
        "deluge.plugin.core": [
            "PeerID = deluge_peerid:CorePlugin",
        ],
    },
    zip_safe=True,
    classifiers=[
        "License :: OSI Approved :: GNU General Public License v3 or later (GPLv3+)",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.12",
    ],
)
