"""Make the web versions of the documentation pictures. Run it again only when one changes.

python src/docimages.py SHOTS PHONES    SHOTS holds NAME-light.png and NAME-dark.png at double size, PHONES the screens of the phone app.
"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets/docs"
# What a search engine reads is the file name, so it says what the picture shows.
NAMES = {
    "home": "connect-to-remote-computer", "recent-computers": "recent-computers-online-status",
    "share": "share-screen-remote-control-settings", "share-more": "privacy-mode-permission",
    "code": "share-code-12-digits", "sharing": "stop-sharing-switch-to-only-watching",
    "guide": "mac-screen-recording-accessibility-permission", "check": "check-remote-connection",
    "settings-general": "app-language-dark-mode-settings", "approve": "six-digit-code-approve-connection",
    "approve-always": "always-allow-device-unattended-access", "allowed-devices": "allowed-devices-remove-access",
    "startup": "start-at-sign-in-login-window-access", "settings": "video-mode-picture-quality-settings",
    "session-menu": "remote-session-controls", "displays-menu": "add-virtual-screen-menu",
    "virtual-screen": "virtual-second-monitor-remote-desktop", "resolution-menu": "change-remote-resolution",
    "sessions-menu": "session-tools-privacy-power-menu", "video-settings": "fit-fill-actual-pixels",
    "performance": "remote-desktop-latency-graph", "files": "remote-file-transfer",
    "session-options": "session-options-limits-watermark", "computers": "saved-computers-wake-on-lan-vnc",
    "vnc": "vnc-viewer-remote-desktop", "ai-agents": "mcp-server-ai-agents-setup", "quick-find": "quick-find-tools",
    "help": "offline-help-search", "team-join": "join-team-workspace", "team-members": "team-members-roles",
    "team-policy": "team-policy-rules", "viewers": "invite-more-viewers",
    "ssh": "ssh-client-saved-computers", "ssh-terminal": "ssh-terminal", "ssh-files": "ssh-sftp-file-browser",
    "arrange": "arrange-remote-displays", "update": "update-remote-desktop-app",
    "phone-join": "android-connect-with-code", "phone-home": "android-saved-computers",
    "phone-session": "android-remote-session", "phone-menu": "android-session-menu",
    "console-members": "team-server-web-console", "console-support": "support-queue-web-console",
}


# Screens of the phone app, side by side, in the light theme the app starts with.
PHONES = {"phone-join": ("join", "digits"), "phone-home": ("home", "settings"), "phone-session": ("session-wide",), "phone-menu": ("menu-tall", "session-tall")}
# The pictures of the app on the other pages. They keep their names and sizes.
PAGES = {"session-menu": ("remote-session-menu", (800, 1200, 1800, 2400)), "home": ("fluxdesk-connect", (800, 1120, 1680, 2240)), "share": ("fluxdesk-share", (800, 1120, 1680, 2240))}


def prepare(shots, phones):
    """Make the captures that come from more than one picture."""
    for tone, ground, edge in (("light", "#dfe5ee", "#0a1628"), ("dark", "#0a0a0c", "#4a4a52")):
        for name, screens in PHONES.items():
            wide, images = len(screens) == 1, []
            for screen in screens:
                image = Image.open(phones / f"{screen}.png").convert("RGB")
                images.append(ImageOps.expand(image, 14, edge))
            gap, height = 110, max(i.height for i in images) + 160
            card = Image.new("RGB", (max(1520, sum(i.width for i in images) + gap * (len(images) - 1) + 160), height), ground)
            x = (card.width - sum(i.width for i in images) - gap * (len(images) - 1)) // 2
            for image in images:
                card.paste(image, (x, (height - image.height) // 2)); x += image.width + gap
            card.save(shots / f"{name}-{tone}.png")
        cards = Image.open(shots / f"home-{tone}.png")
        cards.crop((440, 480, 2240, 850)).save(shots / f"recent-computers-{tone}.png")


def page_picture(job):
    source, name, tone, width = job
    image = Image.open(source).convert("RGB")
    small = image.resize((width, round(image.height * width / image.width)), Image.LANCZOS)
    small.save(ROOT / f"assets/img/{name}-{tone}-{width}.avif", quality=58, speed=5)
    small.save(ROOT / f"assets/img/{name}-{tone}-{width}.webp", quality=80, method=5)


def convert(job):
    source, name, tone = job
    image = Image.open(source).convert("RGB")
    # Dialogs stay small. Windows fill the text column, also on displays with twice the pixels.
    widths = [w for w in (720, 1120, 1520) if w < image.width * .9] if image.width > 1500 else []
    widths = widths or sorted({round(image.width / 2), image.width})
    sizes = []
    for width in widths:
        small = image.resize((width, round(image.height * width / image.width)), Image.LANCZOS) if width != image.width else image
        small.save(OUT / f"{name}-{tone}-{width}.avif", quality=60, speed=5)
        if width == widths[min(1, len(widths) - 1)]:
            small.save(OUT / f"{name}-{tone}-{width}.webp", quality=82, method=5)
        sizes.append([width, small.height])
    if tone == "dark":  # The picture for shared links: 16:9 and at least 1200 pixels wide.
        card = Image.new("RGB", (1600, 900), "#0a0a0c")
        if image.width > 1500:
            full = image.resize((1600, round(image.height * 1600 / image.width)), Image.LANCZOS)
            card.paste(full, (0, 0 if full.height >= 900 else (900 - full.height) // 2))
        else:
            scale = min(780 / image.height, 1400 / image.width)
            full = image.resize((round(image.width * scale), round(image.height * scale)), Image.LANCZOS)
            card.paste(full, ((1600 - full.width) // 2, (900 - full.height) // 2))
        card.save(OUT / f"{name}-1600.jpg", quality=84, optimize=True, progressive=True)
    return f"{name}-{tone}", {"sizes": sizes, "webp": widths[min(1, len(widths) - 1)], "natural": image.width // 2}


if __name__ == "__main__":
    shots = Path(sys.argv[1])
    prepare(shots, Path(sys.argv[2]))
    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.iterdir():
        old.unlink()
    jobs = [(shots / f"{file}-{tone}.png", name, tone) for file, name in NAMES.items() for tone in ("light", "dark")]
    with ProcessPoolExecutor(5) as pool:
        manifest = dict(pool.map(convert, jobs))
        list(pool.map(page_picture, [(shots / f"{file}-{tone}.png", name, tone, width) for file, (name, widths) in PAGES.items() for tone in ("light", "dark") for width in widths]))
    for file, name in (("session-menu", "fluxdesk-session"), ("share", "fluxdesk-share")):
        image = Image.open(shots / f"{file}-dark.png").convert("RGB")
        image.crop((0, 0, image.width, image.width * 9 // 16)).resize((1600, 900), Image.LANCZOS).save(ROOT / f"assets/img/{name}-1600.jpg", quality=86, optimize=True, progressive=True)
    (ROOT / "src/docimages.json").write_text(json.dumps(manifest, indent=1, sort_keys=True) + "\n", encoding="utf8")
    print(len(jobs), "pictures,", sum(f.stat().st_size for f in OUT.iterdir()) // 1024, "KB")
