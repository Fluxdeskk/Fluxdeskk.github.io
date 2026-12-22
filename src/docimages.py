"""Make the web versions of the documentation pictures. Run it again only when one changes.

python src/docimages.py SHOTS    SHOTS holds NAME-light.png and NAME-dark.png, captured at double size.
"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets/docs"
# What a search engine reads is the file name, so it says what the picture shows.
NAMES = {
    "connect": "connect-to-remote-computer", "recent-computers": "recent-computers-online-status",
    "share": "share-screen-remote-control-settings", "share-more": "privacy-mode-permission",
    "invitation": "private-invitation-link", "approve": "six-digit-code-approve-connection",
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
    "console-members": "team-server-web-console", "console-support": "support-queue-web-console",
}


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
    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.iterdir():
        old.unlink()
    jobs = [(shots / f"{file}-{tone}.png", name, tone) for file, name in NAMES.items() for tone in ("light", "dark")]
    with ProcessPoolExecutor(5) as pool:
        manifest = dict(pool.map(convert, jobs))
    (ROOT / "src/docimages.json").write_text(json.dumps(manifest, indent=1, sort_keys=True) + "\n", encoding="utf8")
    print(len(jobs), "pictures,", sum(f.stat().st_size for f in OUT.iterdir()) // 1024, "KB")
