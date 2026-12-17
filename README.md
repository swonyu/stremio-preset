# Stremio playback preset

A settings reference for a desktop player with hardware decoding, English audio and subtitles, and a 10 GiB cache. The [JSON file](preset.json) keeps the values together so you can compare them with another installation.

## Apply it manually

1. In the player settings, enable hardware decoding. Leave the external player, surround sound and transcoding disabled.
2. Set the preferred audio and subtitle languages to English. Use 100% white subtitles with a transparent background and black outline. Enable ASS subtitle styling.
3. Enable automatic playback of the next episode. Set the prompt to 35 seconds.
4. If you use a local streaming server and have enough free storage, select **Fast** and a 10 GiB cache. The example address uses the same computer. Keep your own server address private.

Menu labels and available options vary by release. The JSON is a reference for manual setup. It has no automatic import step. The four low-level Fast values record the reference profile in bytes per second and connection or peer counts. The speed thresholds in your installed version can differ.

## Check the numbers

Run `python3 check.py` from this directory with Python 3.10 or later. The check reads the JSON, confirms the size conversion, checks the local server address and validates the Fast profile thresholds. It runs offline and leaves your player settings alone.

Only playback values are included. Add-ons, account configuration, device records and watch history stay separate. Stremio is a third-party project. This repository contains no player, streams or media.
