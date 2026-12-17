# Stremio playback preset

Use [preset.json](preset.json) to match playback settings across two computers. The preset uses hardware decoding, English audio and subtitles, and a 10 GiB cache. Enter the values by hand. The file has no import step and [the checker](check.py) never opens Stremio or contacts a server.

## Apply it manually

1. Enable hardware decoding. Leave the external player, surround sound and transcoding disabled.
2. Choose English for audio and subtitles. Set subtitles to 100% size with white text, a transparent background and a black outline. Enable ASS styling.
3. Turn on autoplay for the next episode and set the prompt to 35 seconds.
4. If you run a local streaming server and have room for the cache, select **Fast** and **10 GiB**. The example address `http://localhost:11470/` points to the same computer. Keep your own server details private.

Menu labels and Fast defaults vary by version. The four values under `fast_profile_reference` record the speed limits in bytes per second and the connection and peer counts. You can compare them even if your player only shows a profile name.

## Check the numbers

From the repository root, run this offline check with Python 3.10 or later.

```sh
python3 check.py
```

Expect `Playback preset checks passed.` The checker validates the schema version, loopback address, Fast profile and cache arithmetic. It cannot tell which options your player supports or whether you applied them.

If you see `Check the GiB to bytes conversion`, update both cache fields in your copy. For example, 10 GiB is `10 × 1024³` bytes, so `cache_gib` is `10` and `cache_bytes` is `10737418240`. For 5 GiB, use `5` and `5368709120`. Run the check again.

Stremio is a third-party project. This repository contains no player, add-ons, accounts, device records, watch history, streams or media.
