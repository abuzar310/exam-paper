# Media backup (branch `backup/media`)

This branch is separate from `main` and holds only big files, so the site and normal clones stay light.
Fetch it only when it's needed: `git fetch origin backup/media && git worktree add ../media-backup backup/media`.

- `video-1080p/`: the lesson videos in 1080p (Full HD), the same files that were uploaded to the YouTube channel.
  The 720p copies the website plays are in `papers/*/videos/` on `main`.
- `voice/<lesson id>/`: every voice line of the 18 animated lessons (Hindi plays, Hindi essays and translation, English),
  lossless FLAC, with the `.say` text that the cache checks. `python3 restore_voice.py OUTDIR` puts them back as WAV,
  then `tools/hindi-course/animate.py OUTDIR plays.<module>` re-renders a lesson without new voice credits
  (frames at RENDER_SCALE 1.5 = 1080p by default).

Made by Abuzar.
