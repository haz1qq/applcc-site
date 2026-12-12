# APPLCC landing page

The page the APPLCC QR code opens: https://haz1qq.github.io/applcc-site/

- `index.html` is the whole page; `assets/` holds the intro video, screenshots and logo.
- `qr/make_qr.py URL` rebuilds the QR code (`qr/applcc-qr.svg` for print, `qr/applcc-qr.png`, and `assets/qr.svg` for the page). Needs `pip install segno` and ffmpeg.
