"""Build the FluxDesk website.

    python src/build.py            write the pages
    python src/build.py --serve    write them, then open http://localhost:8000/
    python src/build.py --release --partial  the same while packages of it are still
                                   being built. The page says that they follow.
    python src/build.py --release  read the newest GitHub release first, so the
                                   Download page links straight to its files

Pages live in src/pages. Each starts with its settings as JSON, then a line of
dashes, then HTML. The documentation in src/docs is the same with Markdown. The
long guides come from the FluxDesk repository beside this one, or from the folder
in the environment variable FLUXDESK.
"""
import hashlib, html, json, os, re, shutil, sys
from datetime import date
from pathlib import Path
from xml.sax.saxutils import escape

SRC = Path(__file__).resolve().parent
ROOT = SRC.parent
APP = Path(os.environ.get("FLUXDESK") or ROOT.parent / "fluxdesk")
SITE = json.loads((SRC / "site.json").read_text(encoding="utf8"))
BASE = SITE["base"].rstrip("/") + "/"
PREFIX = re.sub(r"^https?://[^/]+", "", BASE)
IMAGES = json.loads((SRC / "images.json").read_text(encoding="utf8"))
SHOTS = json.loads((SRC / "docimages.json").read_text(encoding="utf8"))
REPO = SITE["repository"]
DATES = SRC / "dates.json"
RELEASE = SRC / "release.json"
API = REPO.replace("https://github.com/", "https://api.github.com/repos/") + "/releases/latest"
PACKAGES = json.loads((SRC / "packages.json").read_text(encoding="utf8"))
PROCESSORS = {"windows": [("x64", "Intel or AMD"), ("arm64", "ARM, such as Snapdragon")],
              "macos": [("arm64", "Apple silicon, M1 or newer"), ("x64", "Intel")],
              "linux": [("x64", "Intel or AMD"), ("arm64", "ARM")]}
EDITIONS = {False: {"full": "Full", "lite": "Lite"},
            True: {"flatpak": "Flatpak, for any distribution", "full": "Tarball, Full", "lite": "Tarball, Lite"}}


def fingerprint(source, name):
    """Copy a file under a name that changes with its contents, as caches require."""
    data = source.read_bytes()
    stem, suffix = name.rsplit(".", 1)
    if suffix == "css":
        text = re.sub(r"/\*.*?\*/", "", data.decode("utf8"), flags=re.S)
        data = re.sub(r"\s*([{};])\s*", r"\1", re.sub(r"(?<=[:,])\s+|\s*\n\s*", "", text)).encode("utf8")
    target = f"{stem}.{hashlib.sha256(data).hexdigest()[:8]}.{suffix}"
    for old in (ROOT / "assets").glob(f"{stem}.????????.{suffix}"):
        if old.name != target:
            old.unlink()
    (ROOT / "assets" / target).write_bytes(data)
    return f"{PREFIX}assets/{target}"


def icon(name):
    return f'<svg class="i" aria-hidden="true"><use href="{ICONS}#{name}"/></svg>'


def picture(name, alt, sizes, *flags):
    """A responsive picture. `eager` is for what people see first, `tone` pairs a dark and a light version."""
    def one(key, extra=""):
        entry = IMAGES[key]
        small, (width, height) = entry["sizes"], entry["sizes"][-1]
        def urls(kind):
            return ", ".join(f"{PREFIX}assets/img/{key}-{w}.{kind} {w}w" for w, _ in small)
        middle = small[min(1, len(small) - 1)][0]
        load = ('fetchpriority="high"' if "first" in flags else "") if "eager" in flags or "first" in flags else 'loading="lazy" decoding="async"'
        avif = f'<source type="image/avif" srcset="{urls("avif")}" sizes="{sizes}">' if entry["avif"] else ""
        return (f'<picture{extra}>{avif}<img src="{PREFIX}assets/img/{key}-{middle}.webp" srcset="{urls("webp")}" '
                f'sizes="{sizes}" width="{width}" height="{height}" alt="{html.escape(alt, quote=True)}" {load}></picture>')
    if "tone" in flags:
        day, night = ("day", "night") if f"{name}-day" in IMAGES else ("light", "dark")
        return one(f"{name}-{day}", ' class="by-day"') + one(f"{name}-{night}", ' class="by-night"')
    return one(name)


def screenshot(name, alt, caption, first=False):
    """A picture of the app in the documentation, by day and by night. A click opens it in full size."""
    column, out = 760, ""
    for tone, css in (("light", "by-day"), ("dark", "by-night")):
        entry = SHOTS[f"{name}-{tone}"]
        url = lambda width, kind: f"{PREFIX}assets/docs/{name}-{tone}-{width}.{kind}"
        width, height = entry["sizes"][-1]
        wide = min(column, entry["natural"])
        sizes = f"(max-width: {wide + 60}px) 92vw, {wide}px"
        load = 'fetchpriority="high"' if first and tone == "light" else 'loading="lazy" decoding="async"'
        out += (f'<a class="{css}" href="{url(width, "avif")}"><picture><source type="image/avif" srcset="'
                + ", ".join(f"{url(w, 'avif')} {w}w" for w, _ in entry["sizes"]) + f'" sizes="{sizes}">'
                f'<img src="{url(entry["webp"], "webp")}" width="{width}" height="{height}" alt="{html.escape(alt, quote=True)}" {load}></picture></a>')
    return f'<figure class="shot" style="max-width:{wide}px">{out}<figcaption>{caption}</figcaption></figure>'


def fetch_release():
    """Keep what GitHub says about the newest release. It must have every package under the name the app and this site look for."""
    import urllib.request
    shared = APP / "packaging/release-packages.json"
    if shared.is_file() and json.loads(shared.read_text(encoding="utf8"))["packages"] != PACKAGES:
        sys.exit("src/packages.json differs from packaging/release-packages.json in the FluxDesk repository.")
    with urllib.request.urlopen(urllib.request.Request(API, headers={"User-Agent": "website-build"}), timeout=30) as reply:
        data = json.load(reply)
    version, assets, found, missing = data["tag_name"].removeprefix("v"), {item["name"]: item for item in data["assets"]}, {}, []
    for key, names in PACKAGES.items():
        item = next((assets[name] for name in (one.replace("{version}", version) for one in names) if name in assets), None)
        digest = re.fullmatch(r"sha256:([0-9a-f]{64})", (item or {}).get("digest") or "")
        if digest:
            found[key] = {"name": item["name"], "bytes": item["size"], "sha256": digest[1]}
        else:
            missing.append(key)
    if missing and "--partial" not in sys.argv:
        sys.exit(f"Release {version} has no package for {', '.join(missing)}. The site stays as it is.")
    # Without bytes it has a name but no link yet. site.js adds the link once the release is complete.
    found = {key: found.get(key) or {"name": PACKAGES[key][-1].replace("{version}", version), "bytes": 0, "sha256": ""} for key in PACKAGES}
    RELEASE.write_text(json.dumps({"version": version, "date": data["published_at"][:10], "packages": found}, indent=1) + "\n", encoding="utf8", newline="\n")
    print("Release", version, "with", len(found) - len(missing), "packages, to follow:", ", ".join(missing) or "none")


def downloads(part):
    """The Download page. site.js picks the package for the visitor's computer and looks for a newer release."""
    data = json.loads(RELEASE.read_text(encoding="utf8"))
    word, _, key = part.partition(" ")
    link = lambda key: f'{REPO}/releases/download/v{data["version"]}/{data["packages"][key]["name"]}'
    size = lambda key: f'{data["packages"][key]["bytes"] / 1e6:.0f} MB' if data["packages"][key]["bytes"] else "follows shortly"
    day = lambda: f'{date.fromisoformat(data["date"]):%-d %B %Y}' if sys.platform != "win32" else f'{date.fromisoformat(data["date"]):%#d %B %Y}'
    if word == "version":
        return f'Version <span data-version>{data["version"]}</span>, <span data-date>{day()}</span>'
    if word == "size":
        return f'<span data-size="{key}">{size(key)}</span>'
    if word == "name":
        return f'<span data-name="{key}">{data["packages"][key]["name"]}</span>'
    if word == "data":
        known = {"version": data["version"], "date": data["date"], "api": API, "files": f"{REPO}/releases/download/v",
                 "names": PACKAGES, "packages": data["packages"]}
        words = json.dumps(known, separators=(",", ":")).replace("</", "<\\/")
        return f'<script type="application/json" id="packages">{words}</script>'
    if word == "checksums":
        return "".join(f'<tr><th scope="row" data-name="{key}">{data["packages"][key]["name"]}</th><td><code data-sum="{key}">{data["packages"][key]["sha256"] or "follows shortly"}</code></td></tr>' for key in PACKAGES)
    rows = []
    for processor, label in PROCESSORS[word]:
        rows.append(f"<p>{label}</p>")
        for key in PACKAGES:
            system, chip, edition = key.split("-")
            if (system, chip) == (word, processor):
                there = f' href="{link(key)}"' if data["packages"][key]["bytes"] else ""
                rows.append(f'<a data-package="{key}"{there}>{EDITIONS[system == "linux"][edition]}<small data-size="{key}">{size(key)}</small></a>')
    return f'<div class="files">{"".join(rows)}</div>'


def command(words):
    return (f'<div class="command"><pre tabindex="0"><code>{words}</code></pre><button type="button" aria-label="Copy" '
            f'data-copy="{ICONS}#copy" data-done="{ICONS}#check">{icon("copy")}</button></div>')


def expand(text, page):
    """Fill in {{icon x}}, {{img …}}, {{url /x/}}, {{repo path}} and {{setting}}."""
    def fill(match):
        word, _, rest = match[1].partition(" ")
        if word == "icon":
            return icon(rest)
        if word == "img":
            name, alt, sizes, *flags = [part.strip() for part in rest.split("|")]
            return picture(name, alt, sizes, *flags)
        if word == "url":
            return PREFIX + rest.lstrip("/")
        if word == "repo":
            return REPO + ("/" + rest if rest else "")
        if word == "downloads":
            return downloads(rest)
        if word == "command":
            # <<windows-x64-full>> stands for the file name of a package.
            words = re.sub(r"&lt;&lt;(.+?)&gt;&gt;", lambda found: downloads("name " + found[1]), html.escape(rest))
            return command(words)
        if word == "bars":
            name, before, worst, now, slowest = [part.strip() for part in rest.split("|")]
            row = lambda kind, value: (f'<div class="{kind}"><i style="--v:{100 * int(value) / 14572:.2f}"></i><b>{int(value):,}</b></div>')
            tip = f'<p class="tip">Slowest 5%: {int(worst):,} before, {int(slowest):,} now</p>'
            return (f'<div class="pair" tabindex="0"><h3>{name}</h3>{row("was", before)}{row("now", now)}{tip}</div>')
        if word == "docs":
            return overview()
        if word == "part":
            return expand((SRC / "parts" / f"{rest}.html").read_text(encoding="utf8"), page)
        return str(page.get(word, SITE.get(word, "")))
    return re.sub(r"\{\{(.+?)\}\}", fill, text, flags=re.S)


# ---------------------------------------------------------------- guides

def slug(text):
    text = re.sub(r"<[^>]+>|[`*]", "", html.unescape(text))
    return re.sub(r"[^\w\- ]", "", text.strip().lower()).replace(" ", "-")


GUIDE_LINKS = {"desktop.md": "guides/desktop/", "teams.md": "guides/teams/", "distribution.md": "guides/install/"}


def inline(text):
    """The small part of Markdown the guides use inside a line."""
    keep = []
    def hold(value):
        keep.append(value)
        return f"\0{len(keep) - 1}\0"
    text = re.sub(r"`([^`]+)`", lambda m: hold(f"<code>{html.escape(m[1])}</code>"), text)
    def link(m):
        label, target = m[1], m[2]
        if target.startswith("http://127.0.0.1"):
            return label  # Only means something on the reader's own computer.
        name, _, anchor = target.partition("#")
        if name.startswith("/"):
            name = PREFIX + name[1:]
        elif not name.startswith("http") and name:
            name = name.removeprefix("guides/").removeprefix("./")
            name = PREFIX + GUIDE_LINKS[name] if name in GUIDE_LINKS else f"{REPO}/blob/main/{name.removeprefix('../')}"
        return hold(f'<a href="{html.escape(name + ("#" + anchor if anchor else ""), quote=True)}">') + label + hold("</a>")
    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, text)
    text = html.escape(text, quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*([^*\s][^*]*?)\*(?![\w*])", r"<em>\1</em>", text)
    return re.sub(r"\0(\d+)\0", lambda m: keep[int(m[1])], text)


NUM, COL = ' class="num"', ' scope="col"'


def markdown(text, copy=False):
    """Convert a guide or a page of the documentation. Returns its HTML and its section headings."""
    lines, out, heads, i, tables = text.replace("\r\n", "\n").split("\n"), [], [], 0, 0
    def starts(line):
        return bool(re.match(r"(#{1,6} |```|\||[-*] |\d+\. |!\[|> )", line))
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
        elif line.startswith("```"):
            kind, body, i = line[3:].strip(), [], i + 1
            while not lines[i].startswith("```"):
                body.append(lines[i]); i += 1
            i += 1
            words = html.escape("\n".join(body))
            out.append(command(words) if copy else f'<pre tabindex="0"><code>{words}</code></pre>')
        elif match := re.fullmatch(r'!\[(.+?)\]\(([\w-]+) "(.+)"\)', line):
            out.append(screenshot(match[2], match[1], inline(match[3]), first=not any("<figure" in part for part in out)))
            i += 1
        elif line.startswith("> "):
            out.append(f'<p class="note">{inline(line[2:])}</p>')
            i += 1
        elif match := re.match(r"(#{1,6}) (.+)", line):
            level, label = len(match[1]), inline(match[2])
            if level > 1:
                heads.append((level, slug(label), re.sub(r"<[^>]+>", "", label)))
                out.append(f'<h{level} id="{slug(label)}">{label}</h{level}>')
            i += 1
        elif line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([cell.strip() for cell in re.split(r"(?<!\\)\|", lines[i].strip().strip("|"))]); i += 1
            head, align, body = rows[0], rows[1], rows[2:]
            right = [cell.endswith(":") for cell in align]
            cells = lambda row, tag: "".join(
                f'<{tag}{NUM if right[n] else ""}{COL if tag == "th" else ""}>{inline(cell)}</{tag}>' for n, cell in enumerate(row))
            tables += 1
            name = html.escape(f"{heads[-1][2] if heads else 'Overview'}, table {tables}", quote=True)
            out.append(f'<div class="table" tabindex="0" role="region" aria-label="{name}"><table><thead><tr>' + cells(head, "th") + "</tr></thead><tbody>" +
                       "".join(f"<tr>{cells(row, 'td')}</tr>" for row in body) + "</tbody></table></div>")
        elif match := re.match(r"([-*]|\d+\.) ", line):
            tag = "ul" if match[1] in "-*" else "ol"
            items = []
            while i < len(lines) and (lines[i].strip() or (i + 1 < len(lines) and re.match(r"([-*]|\d+\.) ", lines[i + 1]))):
                item = re.match(r"([-*]|\d+\.) (.*)", lines[i])
                if item:
                    items.append(item[2])
                elif lines[i].strip():
                    items[-1] += " " + lines[i].strip()
                i += 1
            out.append(f"<{tag}>" + "".join(f"<li>{inline(item)}</li>" for item in items) + f"</{tag}>")
        else:
            block = []
            while i < len(lines) and lines[i].strip() and not (block and starts(lines[i])):
                block.append(lines[i].strip()); i += 1
            out.append(f"<p>{inline(' '.join(block))}</p>")
    return "\n".join(out), heads


# ---------------------------------------------------------------- pages

def parents(page):
    """The pages above this one. The long guides belong to the documentation, although their address doesn't say so."""
    parts = page["path"].strip("/").split("/")
    return [page["parent"]] if page.get("parent") else ["/".join(parts[:n]) + "/" for n in range(1, len(parts))]


def structured(page):
    """What the page says, for machines. Only facts that are visible on the page."""
    url = BASE + page["path"]
    site, owner = BASE + "#website", BASE + "#organization"
    picture_url = page["shareurl"]
    graph = []
    if page["path"] == "":
        logo = BASE + "assets/fluxdesk-logo.png"
        graph += [
            {"@type": "WebSite", "@id": site, "name": "FluxDesk", "alternateName": ["FluxDesk remote desktop", re.sub(r"^https?://|/.*$", "", BASE)],
             "url": BASE, "inLanguage": "en", "publisher": {"@id": owner}},
            {"@type": "Organization", "@id": owner, "name": "FluxDesk", "url": BASE, "logo": logo,
             "description": "The open-source project behind the FluxDesk remote desktop app.",
             "sameAs": [SITE["organization"], REPO]},
            {"@type": "SoftwareApplication", "@id": BASE + "#app", "name": "FluxDesk", "url": BASE,
             "description": page["description"], "applicationCategory": "UtilitiesApplication",
             "operatingSystem": "Windows 10, Windows 11, macOS, Linux", "isAccessibleForFree": True,
             "offers": {"@type": "Offer", "price": 0, "priceCurrency": "USD"},
             "license": REPO + "/blob/main/LICENSE", "downloadUrl": BASE + "download/",
             "screenshot": BASE + "assets/img/remote-session-menu-dark-1800.webp", "author": {"@id": owner}}]
    graph.append({"@type": "WebPage", "@id": url, "url": url, "name": page["title"], "description": page["description"],
                  "inLanguage": "en", "isPartOf": {"@id": site}, "primaryImageOfPage": picture_url, "dateModified": page["modified"]})
    if page.get("doc") or page.get("guide"):
        graph.append({"@type": "TechArticle", "@id": url + "#article", "headline": page["heading"], "description": page["description"],
                      "image": [BASE + one for one in page["pictures"]] or picture_url, "datePublished": page["published"], "dateModified": page["modified"], "inLanguage": "en",
                      "mainEntityOfPage": {"@id": url}, "about": {"@id": BASE + "#app"},
                      "author": {"@type": "Organization", "name": "The FluxDesk authors", "url": SITE["organization"]}, "publisher": {"@id": owner}})
    if page["path"]:
        trail = [("Home", BASE)] + [(CRUMBS[parent], BASE + parent) for parent in parents(page)] + [(page["crumb"], None)]
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": n, "name": name, **({"item": link} if link else {})} for n, (name, link) in enumerate(trail, 1)]})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def crumbs(page):
    if not page["path"]:
        return ""
    links = [f'<a href="{PREFIX}">Home</a>'] + [f'<a href="{PREFIX}{parent}">{CRUMBS[parent]}</a>' for parent in parents(page)]
    return '<nav class="crumbs" aria-label="Breadcrumb">' + "<span>/</span>".join(links) + f'<span>/</span><span aria-current="page">{page["crumb"]}</span></nav>'


def navigation(page):
    links = []
    for path, label in SITE["navigation"]:
        here = ' aria-current="page"' if page["path"] == path else ' class="within"' if path in parents(page) else ""
        links.append(f'<a href="{PREFIX}{path}"{here}>{label}</a>')
    return "".join(links)


def load_docs():
    """The documentation, in the order of its file names."""
    release, docs = json.loads(RELEASE.read_text(encoding="utf8")), []
    for file in sorted((SRC / "docs").glob("*.md")):
        head, text = file.read_text(encoding="utf8").split("\n---\n", 1)
        page = json.loads(head)
        text = re.sub(r"<<(.+?)>>", lambda m: release["version"] if m[1] == "version" else release["packages"][m[1]]["name"], text)
        body, heads = markdown(text, copy=True)
        first = re.search(r'^!\[.+?\]\(([\w-]+) ', text, re.M)
        docs.append({**page, "doc": True, "text": body, "heads": heads, "words": page["heading"] + page["lead"] + text,
                     "share": f"assets/docs/{first[1]}-1600.jpg" if first else "fluxdesk-session-1600.jpg",
                     "pictures": list(dict.fromkeys(f"assets/docs/{name}-1600.jpg" for name in re.findall(r'^!\[.+?\]\(([\w-]+) ', text, re.M)))})
    return docs


def groups():
    found = {}
    for page in DOCS:
        found.setdefault(page["group"], []).append(page)
    return found


def overview():
    """The start page of the documentation: every page, in groups."""
    parts = []
    for name, pages in groups().items():
        cards = "".join(f'<a class="card" href="{PREFIX}{page["path"]}">{icon(page["icon"])}<b>{page["crumb"]}</b><span>{page["lead"]}</span></a>' for page in pages)
        parts.append(f'<section class="group"><h2 id="{slug(name)}">{name}</h2><div class="cards">{cards}</div></section>')
    return "".join(parts)


def doc_body(page):
    """A page of the documentation: all pages on the left, the text, and its sections on the right."""
    side = ""
    for name, pages in groups().items():
        links = "".join(f'<a href="{PREFIX}{one["path"]}"' + (' aria-current="page"' if one is page else "") + f'>{one["crumb"]}</a>' for one in pages)
        side += f"<p>{name}</p>{links}"
    side += "<p>Full reference</p>" + "".join(f'<a href="{PREFIX}{guide["path"]}">{guide["crumb"]}</a>' for guide in SITE["guides"])
    contents = "".join(f'<a href="#{key}">{label}</a>' for level, key, label in page["heads"] if level == 2)
    known = {one["path"]: one for one in DOCS}
    related = "".join(f'<a class="card" href="{PREFIX}{path}">{icon(known[path]["icon"])}<b>{known[path]["crumb"]}</b><span>{known[path]["lead"]}</span></a>'
                      for path in page["related"] if path in known)
    version = json.loads(RELEASE.read_text(encoding="utf8"))["version"]
    return (f'<div class="wrap docs"><nav class="docnav" aria-label="Documentation"><a class="home" href="{PREFIX}docs/">{{{{icon list}}}}All documentation</a>{side}</nav>'
            f'<article class="doc"><header>{{{{crumbs}}}}<h1>{page["heading"]}</h1><p class="lead">{page["lead"]}</p></header>'
            f'<div class="prose">\0{page["text"]}</div>'
            f'<p class="stamp">Written for FluxDesk {version} by <a href="{REPO}/graphs/contributors">the FluxDesk authors</a>. Updated on <time datetime="{page["modified"]}">{page["updated"]}</time>. '
            f'<a href="{REPO}/issues">Report a mistake</a></p>'
            f'<section class="next-docs" aria-labelledby="next-docs"><h2 id="next-docs">Read next</h2><div class="cards">{related}</div></section></article>'
            f'<nav class="contents" aria-label="On this page"><p>On this page</p>{contents}</nav></div>')


def load_pages():
    pages = list(DOCS)
    for file in sorted((SRC / "pages").glob("*.html")):
        head, body = file.read_text(encoding="utf8").split("\n---\n", 1)
        pages.append({**json.loads(head), "body": body})
    for guide in SITE["guides"]:
        source = (APP / "guides" / guide["source"]).read_text(encoding="utf8")
        source = re.sub(r"\A# .+\n", "", source)
        body, heads = markdown(source)
        contents = "".join(f'<a href="#{key}">{label}</a>' for level, key, label in heads if level == 2)
        pages.append({**guide, "guide": True, "parent": "docs/", "pictures": [], "body":
            f'<div class="wrap page-head">{{{{crumbs}}}}<h1>{guide["heading"]}</h1><p class="lead">{guide["lead"]}</p></div>'
            f'<div class="wrap guide"><nav class="contents" aria-label="On this page"><p>On this page</p>{contents}</nav>'
            f'<article class="prose">\0{body}</article></div>'})
    return pages


def main():
    global ICONS, CRUMBS, DOCS
    ICONS = fingerprint(SRC / "icons.svg", "icons.svg")
    DOCS = load_docs()
    layout = (SRC / "layout.html").read_text(encoding="utf8")
    pages = load_pages()
    CRUMBS = {page["path"]: page["crumb"] for page in pages if page.get("crumb")}
    shared = {"css": fingerprint(SRC / "style.css", "style.css"), "js": fingerprint(SRC / "site.js", "site.js")}
    dates = json.loads(DATES.read_text()) if DATES.exists() else {}
    order = SITE["order"][:]
    order[order.index("docs/") + 1:order.index("docs/") + 1] = [page["path"] for page in DOCS]
    for folder in {page["path"].split("/")[0] for page in pages if page["path"] and not page.get("file")}:
        shutil.rmtree(ROOT / folder, ignore_errors=True)
    for page in pages:
        key = page["path"] or "/"
        # A page is "updated" only when its own words change, not when the design does.
        words = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", page["title"] + page["description"] + (page.get("words") or page["body"])))
        mark = hashlib.sha256(words.encode()).hexdigest()[:16]
        old = dates.get(key, [None, date.today().isoformat()])
        if old[0] != mark:
            dates[key] = [mark, date.today().isoformat(), old[-1]]
        page["modified"], page["published"] = dates[key][1], dates[key][-1]
        page["updated"] = "{0.day} {0:%B %Y}".format(date.fromisoformat(page["modified"]))
        page.setdefault("share", "fluxdesk-day-and-night-1600.jpg")
        page["icons"] = ICONS
        page["crumbs"], page["navigation"] = crumbs(page), navigation(page)
        page["canonical"], page["shareurl"] = BASE + page["path"], BASE + ("" if "/" in page["share"] else "assets/img/") + page["share"]
        if page.get("doc"):
            page["body"] = doc_body(page)
        page["schema"] = "" if page.get("file") else f'<script type="application/ld+json">{structured(page)}</script>'
        page["index"] = "noindex" if page.get("file") else "max-image-preview:large"
        page["verify"] = f'<meta name="google-site-verification" content="{SITE["google_verification"]}">' if SITE["google_verification"] and not page["path"] else ""
        # Guide text is finished HTML. Only the parts around it hold placeholders.
        first, mark_, rest = page["body"].partition("\0")
        page["main"] = expand(first, page) + rest
        text = expand(layout.replace("{{main}}", "\1"), {**shared, **page}).replace("\1", page["main"])
        target = ROOT / (page.get("file") or page["path"] + "index.html")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf8", newline="\n")
        page["html"] = text
    DATES.write_text(json.dumps(dates, indent=1, sort_keys=True) + "\n", encoding="utf8", newline="\n")
    listed = [page for page in pages if not page.get("file")]
    listed.sort(key=lambda page: order.index(page["path"]))
    rows = []
    for page in listed:
        shown = dict.fromkeys(re.findall(r'<img src="([^"]+)"', page["html"]))
        found = "".join(f"<image:image><image:loc>{escape(BASE + src.removeprefix(PREFIX))}</image:loc></image:image>" for src in shown)
        rows.append(f'  <url><loc>{escape(BASE + page["path"])}</loc><lastmod>{page["modified"]}</lastmod>{found}</url>')
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' + "\n".join(rows) + "\n</urlset>\n", encoding="utf8", newline="\n")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: {PREFIX}src/\n\nSitemap: {BASE}sitemap.xml\n", encoding="utf8", newline="\n")
    (ROOT / "llms.txt").write_text(f"# FluxDesk\n\n> {pages[[p['path'] for p in pages].index('')]['description']}\n\n## Pages\n\n" +
        "\n".join(f'- [{p.get("heading") or p["crumb"]}]({BASE}{p["path"]}): {p["description"]}' for p in listed if p["path"]) +
        f"\n\n## Source\n\n- [Source code]({REPO}): AGPL-3.0\n", encoding="utf8", newline="\n")
    # Addresses that moved. Search engines treat an instant refresh as a permanent redirect.
    for source, target in SITE["moved"].items():
        (ROOT / source).mkdir(parents=True, exist_ok=True)
        (ROOT / source / "index.html").write_text(f'<!doctype html>\n<html lang="en">\n<meta charset="utf-8">\n<title>Moved</title>\n<link rel="canonical" href="{BASE}{target}">\n'
            f'<meta http-equiv="refresh" content="0; url={PREFIX}{target}">\n<p>This page moved to <a href="{PREFIX}{target}">{BASE}{target}</a>.</p>\n</html>\n', encoding="utf8", newline="\n")
    (ROOT / ".nojekyll").touch()
    check(pages)
    print(len(pages), "pages written for", BASE)


def check(pages):
    """Stop when something a visitor or a search engine relies on is wrong."""
    problems, ids = [], {}
    for page in pages:
        ids[page["path"]] = set(re.findall(r'\sid="([^"]+)"', page["html"]))
    seen = {}
    for page in pages:
        name, text = page["path"] or "/", page["html"]
        say = lambda message: problems.append(f"{name}: {message}")
        for field in ("title", "description"):
            if page[field] in seen:
                say(f"same {field} as {seen[page[field]]}")
            seen[page[field]] = name
        if page.get("doc"):
            if not page["pictures"]: say("a page of the documentation needs a picture")
            for path in page["related"]:
                if path not in ids: say(f"unknown related page {path}")
        if len(page["title"]) > 65: say(f"title has {len(page['title'])} characters")
        if not 70 <= len(page["description"]) <= 160 and not page.get("file"): say(f"description has {len(page['description'])} characters")
        if len(re.findall(r"<h1[\s>]", text)) != 1: say("needs exactly one h1")
        if "{{" in text or "\0" in text: say("a placeholder was left over")
        if re.search(r"<img(?![^>]*\salt=)", text): say("an image has no alt")
        if re.search(r"<(iframe|img)", text.split("</head>")[0]): say("invalid element in head")
        for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', text, re.S): json.loads(block)
        for anchor in re.finditer(r"<a ([^>]*)>(.*?)</a>", text, re.S):
            label = re.sub(r"<[^>]+>", "", anchor[2]).strip() or re.search(r'alt="[^"]+"', anchor[2]) or "aria-label" in anchor[1]
            if not label: say(f"link without text: {anchor[0][:90]}")
            href = re.search(r'href="([^"]*)"', anchor[1])
            if not href and 'data-package="' in anchor[1] and "follows shortly" in anchor[2]: continue # See fetch_release().
            if not href: say(f"link without href: {anchor[0][:90]}"); continue
            link, _, part = html.unescape(href[1]).partition("#")
            if link.startswith(("http", "mailto:")): continue
            path = link.removeprefix(PREFIX) if link else page["path"]
            if path in ids:
                if part and part not in ids[path]: say(f"no section {part} on {path or '/'}")
            elif not (ROOT / path).is_file(): say(f"broken link {link}")
        for source in re.findall(r'(?:src|srcset|href)="([^"]+)"', text):
            for one in re.findall(re.escape(PREFIX) + r"assets/[^\s,#]+", source):
                if not (ROOT / one.removeprefix(PREFIX)).is_file(): say(f"missing file {one}")
    if problems:
        print("\n".join(sorted(set(problems))))
        sys.exit(1)


if __name__ == "__main__":
    if "--release" in sys.argv:
        fetch_release()
    main()
    if "--serve" in sys.argv:
        from functools import partial
        from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
        class Handler(SimpleHTTPRequestHandler):
            def translate_path(self, path):
                return super().translate_path("/" + path.removeprefix(PREFIX))
            def send_error(self, code, *rest):
                if code != 404: return super().send_error(code, *rest)
                body = (ROOT / "404.html").read_bytes()
                self.send_response(404); self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)
            def log_message(self, *_): pass
        print(f"http://localhost:8000{PREFIX}")
        ThreadingHTTPServer(("127.0.0.1", 8000), partial(Handler, directory=str(ROOT))).serve_forever()
