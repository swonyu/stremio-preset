"""Validate the portable preset without connecting to a player or server."""
import json
from pathlib import Path


def validate(document):
    if set(document) != {"schema_version", "playback", "fast_profile_reference"}:
        raise ValueError("Unexpected preset sections")
    if type(document["schema_version"]) is not int or document["schema_version"] != 1:
        raise ValueError("Unsupported preset version")
    playback = document["playback"]
    if playback["streaming_server_url"] != "http://localhost:11470/":
        raise ValueError("Use the loopback example in the portable preset")
    if playback["torrent_profile"] != "Fast":
        raise ValueError("The reference values describe the Fast profile")
    if (type(playback["cache_gib"]) is not int or playback["cache_gib"] <= 0
            or type(playback["cache_bytes"]) is not int
            or playback["cache_bytes"] != playback["cache_gib"] * 1024**3):
        raise ValueError("Check the GiB to bytes conversion")
    values = document["fast_profile_reference"]
    if set(values) != {"btDownloadSpeedSoftLimit", "btDownloadSpeedHardLimit",
                       "btMaxConnections", "btMinPeersForStable"}:
        raise ValueError("Check the four Fast profile fields")
    if any(type(value) is not int or value <= 0 for value in values.values()):
        raise ValueError("Profile values must be positive integers")
    if values["btDownloadSpeedSoftLimit"] > values["btDownloadSpeedHardLimit"]:
        raise ValueError("The soft speed limit exceeds the hard limit")
    if values["btMinPeersForStable"] > values["btMaxConnections"]:
        raise ValueError("The peer threshold exceeds the maximum connections")


if __name__ == "__main__":
    validate(json.loads(Path(__file__).with_name("preset.json").read_text(encoding="utf-8")))
    print("Playback preset checks passed.")
