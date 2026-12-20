"""Make the web versions of the pictures. Run it again only when a picture changes.

python src/images.py SHOTS CODEC    SHOTS holds the 2x app captures, CODEC the two frames of the codec comparison.
"""
import json, sys
from pathlib import Path
from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets/img"
ART = ROOT.parent / "fluxdesk/src/assets"
shots, codec = map(Path, sys.argv[1:3])
manifest = {}

def save(name, image, widths, quality=58, lossless=False):
    image = image.convert("RGB")
    sizes = []
    for width in widths:
        height = round(image.height * width / image.width)
        small = image if width == image.width else image.resize((width, height), Image.LANCZOS)
        small.save(OUT / f"{name}-{width}.webp", quality=quality + 22, method=6, lossless=lossless)
        if not lossless:
            small.save(OUT / f"{name}-{width}.avif", quality=quality, speed=3)
        sizes.append([width, height])
    manifest[name] = {"sizes": sizes, "avif": not lossless}
    print(name, [(w, (OUT / f"{name}-{w}.{'webp' if lossless else 'avif'}").stat().st_size // 1024) for w in widths], "KB")

OUT.mkdir(parents=True, exist_ok=True)
for old in OUT.glob("*.*"):
    if old.suffix in (".webp", ".avif"):
        old.unlink()
for name, file in (("day", "alpine"), ("night", "alpine-night")):
    # The artwork is 1254 pixels wide. A careful enlargement looks better on large screens than the browser's own.
    art = Image.open(ART / f"{file}.png").convert("RGB").resize((1920, 1920), Image.LANCZOS)
    art = art.filter(ImageFilter.UnsharpMask(radius=1.8, percent=70, threshold=2))
    save(f"mountain-cable-car-{name}", art, [640, 960, 1280, 1920], 50)
for tone in ("dark", "light"):
    save(f"remote-session-menu-{tone}", Image.open(shots / f"session-menu-{tone}.png"), [800, 1200, 1800, 2400], 55)
    for page in ("share", "connect"):
        save(f"fluxdesk-{page}-{tone}", Image.open(shots / f"{page}-{tone}.png"), [800, 1120, 1680, 2240], 58)
# The same piece of the same frame, enlarged without smoothing.
box = (60, 316, 60 + 232, 316 + 131)
for name, file in (("text-h264", "h264-2M.png"), ("text-weave", "weave.png")):
    crop = Image.open(codec / file).convert("RGB").crop(box)
    save(name, crop.resize((crop.width * 5, crop.height * 5), Image.NEAREST), [crop.width * 5], lossless=True)
(ROOT / "src/images.json").write_text(json.dumps(manifest, indent=1) + "\n", encoding="utf8")

# Pictures for shared links and large search previews, 16:9 and at least 1200 pixels wide.
def share(name, image):
    image.convert("RGB").save(OUT / f"{name}-1600.jpg", quality=86, optimize=True, progressive=True)

share("fluxdesk-session", Image.open(shots / "session-menu-dark.png").resize((1600, 900), Image.LANCZOS))
share("fluxdesk-share", Image.open(shots / "share-dark.png").crop((0, 0, 2240, 1260)).resize((1600, 900), Image.LANCZOS))
if (shots / "day-and-night.png").exists():
    share("fluxdesk-day-and-night", Image.open(shots / "day-and-night.png").resize((1600, 900), Image.LANCZOS))
