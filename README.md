# quiz_feed

Quiz images for the ESP32-S3-RLCD-4.2 board.

1. Easiest: open https://hongz203.github.io/quiz-feed/ on a phone (add it to the home screen), pick a photo, check the 400x300 black/white preview, tap send. It uploads a ready-made 400x300 PNG to `incoming/` through the GitHub API (needs a fine-grained token limited to this repo with Contents: read/write, saved once in the phone's browser).
   Or upload any png/jpg into `incoming/` from the GitHub website.
2. The `Convert quiz image` Action turns the newest one into `quiz.bin` (400x300, 1-bit).
3. The board polls `https://raw.githubusercontent.com/<user>/<repo>/main/quiz.bin`, flashes the screen and shows it.

Tips
- 4:3 images work best (they are scaled to fit 400x300 and centred).
- Black text on a white background is clearest. Put `photo` in the file name to dither pictures.
- GitHub's raw CDN caches for up to ~5 minutes, so it can take a few minutes to show up.
