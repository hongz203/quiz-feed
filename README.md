# quiz_feed

Quiz images for the ESP32-S3-RLCD-4.2 board.

1. Upload a quiz image (png/jpg) into `incoming/` from the GitHub website or mobile app.
2. The `Convert quiz image` Action turns the newest one into `quiz.bin` (400x300, 1-bit).
3. The board polls `https://raw.githubusercontent.com/<user>/<repo>/main/quiz.bin`, flashes the screen and shows it.

Tips
- 4:3 images work best (they are scaled to fit 400x300 and centred).
- Black text on a white background is clearest. Put `photo` in the file name to dither pictures.
- GitHub's raw CDN caches for up to ~5 minutes, so it can take a few minutes to show up.
