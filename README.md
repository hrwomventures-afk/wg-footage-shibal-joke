# wg-footage-shibal-joke

A 14-second vertical video (1080x1920, no audio) for Warong Gepuk: "In 2027 I'm going full SHIBAL".

- `WG_2027_SHIBAL.mp4`: the current cut
- `make_video.py`: draws the text and edits the clips with ffmpeg

## Rebuild

The raw footage is not in this repository. From the Dropbox folder `/Teetage/WG`, download these clips into a `dl/` folder, replacing spaces, commas and hyphens in each name with `_`:

- `Video 02-10-2026, 18 46 37.mov`
- `Video 02-10-2026, 6 04 46 PM.mov`
- `Video 02-10-2026, 19 14 52.mov`
- `Video 02-10-2026, 6 08 23 PM.mov`
- `Video 02-10-2026, 7 07 49 PM.mov`

Then run `python3 make_video.py` from the folder that holds `dl/`. It needs ffmpeg, Pillow and the Inter Display Bold font, and writes `WG_2027_SHIBAL_v2.mp4`.

## Edit rules

- No audio.
- Every shot starts already in action.
- The first 3 seconds use an uncluttered background so the text reads.
