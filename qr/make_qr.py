"""Makes the APPLCC QR code: qr/applcc-qr.svg (for print) and qr/applcc-qr.png
(2400 px), plus assets/qr.svg for the page. Usage: python make_qr.py URL"""
import base64, os, subprocess, sys
import segno

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
TEAL = "#005C55"
url = sys.argv[1]
qr = segno.make(url, error="h", boost_error=False)  # H: survives the logo
rows = [list(r) for r in qr.matrix]
n, q = len(rows), 4  # modules, quiet zone
size = n + 2 * q
logo_w = round(n * 0.22)  # logo pad covers ~5% of the modules, H allows 30%
pad = logo_w + 2
lo = (size - pad) / 2

path = "".join(f"M{x + q},{y + q}h1v1h-1z" for y, r in enumerate(rows)
               for x, v in enumerate(r) if v)
with open(os.path.join(ROOT, "assets", "logo-mark.png"), "rb") as f:
    logo = base64.b64encode(f.read()).decode()
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" '
       f'shape-rendering="crispEdges"><title>QR code: {url}</title>'
       f'<rect width="{size}" height="{size}" fill="#fff"/>'
       f'<path fill="{TEAL}" d="{path}"/>'
       f'<rect x="{lo}" y="{lo}" width="{pad}" height="{pad}" rx="1.2" fill="#fff"/>'
       f'<image x="{lo + 1}" y="{lo + 1}" width="{logo_w}" height="{logo_w}" '
       f'href="data:image/png;base64,{logo}"/></svg>')
for p in (os.path.join(HERE, "applcc-qr.svg"), os.path.join(ROOT, "assets", "qr.svg")):
    open(p, "w", encoding="utf-8").write(svg)

# PNG: segno draws the code, ffmpeg adds the white pad and the logo.
scale = 2400 // size
raw = os.path.join(HERE, "_raw.png")
qr.save(raw, scale=scale, border=q, dark=TEAL, light="#ffffff")
px, lp = size * scale, logo_w * scale
x0 = round(lo * scale)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-i",
                os.path.join(ROOT, "assets", "logo-mark.png"), "-filter_complex",
                f"[0:v]format=rgba,drawbox=x={x0}:y={x0}:w={pad * scale}:h={pad * scale}:color=white:t=fill[b];"
                f"[1:v]scale={lp}:{lp}[l];[b][l]overlay={x0 + scale}:{x0 + scale}",
                os.path.join(HERE, "applcc-qr.png")], check=True)
os.remove(raw)
print(f"{url}: version {qr.version}, {n}x{n} modules, {px}px PNG")
