#!/usr/bin/env python3
"""The wiki pages in docs/wiki/ are the only docs source. This script checks them and builds
everything made from them.

  python3 scripts/wiki.py               rebuild the Abilities index and BOSS_CONFIG_DOCS.md
  python3 scripts/wiki.py --check       fail if a page is broken or a generated file is stale
  python3 scripts/wiki.py --preview DIR render the wiki to HTML in DIR (uses `gh api markdown`)
  python3 scripts/wiki.py --out DIR     copy the pages GitHub's wiki repo needs into DIR
"""
import html
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import wiki_diagrams  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
WIKI = ROOT / "docs" / "wiki"
IMAGES = WIKI / "images"
BUNDLE = ROOT / "BOSS_CONFIG_DOCS.md"
ABILITY_TYPES = ROOT / "core/src/main/java/com/fiw/fiw_bosses/config/AbilityTypes.java"
WIKI_URL = "https://github.com/Fi3w0/Fiw-Bosses/wiki"
ROLES = ["Melee", "Ranged", "Area", "Mobility", "Control", "Defense", "Summons", "Marks", "Special"]
SPECIAL = {"_Sidebar", "_Footer"}
INDEX_START, INDEX_END = "<!-- index:start -->", "<!-- index:end -->"
SIDE_START, SIDE_END = "<!-- abilities:start -->", "<!-- abilities:end -->"
ROLE_LINE = re.compile(r"<!-- role: (\w+) \| summary: (.+?) -->")
LINK = re.compile(r"(?<!!)\[([^\]]*)\]\(([^)\s]+)\)")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})")


def abilities():
    text = ABILITY_TYPES.read_text()
    block = text[text.index("KNOWN"):text.index(");", text.index("KNOWN"))]
    return re.findall(r'"([a-z_]+)"', block)


def sidebar_pages():
    return [t.split("#")[0] for _, t in LINK.findall((WIKI / "_Sidebar.md").read_text())]


def title(page):
    return f"`{page}`" if page in abilities() else page.replace("-", " ")


def page_order():
    order = []
    for page in sidebar_pages():
        if page not in order:
            order.append(page)
    missing = [a for a in abilities() if a not in order]
    at = order.index("Abilities") + 1 if "Abilities" in order else len(order)
    return order[:at] + missing + order[at:]


def lines_outside_fences(text):
    """Yield (line, in_fence) so headings and links inside code blocks are left alone."""
    fence = None
    for line in text.split("\n"):
        m = FENCE.match(line)
        if m:
            mark = m.group(1)[0] * 3
            if fence is None:
                fence = mark
                yield line, True
                continue
            if mark == fence:
                fence = None
                yield line, True
                continue
        yield line, fence is not None


def slug(heading):
    text = LINK.sub(r"\1", heading).strip().lower()
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


class Slugger:
    def __init__(self):
        self.seen = {}

    def __call__(self, heading):
        base = slug(heading)
        n = self.seen.get(base, 0)
        self.seen[base] = n + 1
        return base if n == 0 else f"{base}-{n}"


def headings(text):
    return [(len(m.group(1)), m.group(2)) for line, fenced in lines_outside_fences(text)
            if not fenced and (m := re.match(r"^(#{1,6})\s+(.*?)\s*#*\s*$", line))]


def local_anchors(text):
    s = Slugger()
    return [s(h) for _, h in headings(text)]


def read(page):
    return (WIKI / f"{page}.md").read_text()


# ---------------------------------------------------------------- Abilities index

def ability_meta(page):
    m = ROLE_LINE.search(read(page))
    return (m.group(1), m.group(2).strip()) if m else (None, None)


def build_index():
    rows = {role: [] for role in ROLES}
    for ability in abilities():
        if (WIKI / f"{ability}.md").exists():
            role, summary = ability_meta(ability)
            if role in rows:
                rows[role].append(f"| [{ability}]({ability}) | {summary} |")
    out = [INDEX_START, ""]
    for role in ROLES:
        if rows[role]:
            out += [f"### {role}", "", "| Ability | What it does |", "|---------|--------------|",
                    *rows[role], ""]
    out.append(INDEX_END)
    return "\n".join(out)


def with_index(text):
    start, end = text.index(INDEX_START), text.index(INDEX_END) + len(INDEX_END)
    return text[:start] + build_index() + text[end:]


def build_sidebar_block():
    out = [SIDE_START]
    for role in ROLES:
        pages = [a for a in abilities() if (WIKI / f"{a}.md").exists() and ability_meta(a)[0] == role]
        if pages:
            out += [f"<details><summary>{role} ({len(pages)})</summary>", "",
                    *[f"- [{a}]({a})" for a in pages], "", "</details>"]
    out.append(SIDE_END)
    return "\n".join(out)


def with_sidebar(text):
    start, end = text.index(SIDE_START), text.index(SIDE_END) + len(SIDE_END)
    return text[:start] + build_sidebar_block() + text[end:]


GENERATED = {"Abilities": with_index, "_Sidebar": with_sidebar}

# ---------------------------------------------------------------- pixel art (assets/wiki-art/build.py)

ART = IMAGES / "art"
SECTION_ART = {"Start": "start", "Build a boss": "build", "Abilities": "abilities",
               "Run the fight": "fight", "Server": "server"}


def page_sections():
    """{page: top-level sidebar section}."""
    sections, depth, top = {}, 0, None
    for line in current("_Sidebar").splitlines():
        m = re.match(r"<details[^>]*><summary>(.+?)</summary>", line)
        if m:
            depth += 1
            if depth == 1:
                top = m.group(1)
        elif line.strip() == "</details>":
            depth -= 1
        elif depth and (link := re.match(r"- \[[^\]]+\]\(([\w-]+)\)", line)):
            sections[link.group(1)] = top
    return sections


def art(name, width, alt):
    return f'<img src="images/art/{name}.png" width="{width}" alt="{alt}">'


def decorate(page, text):
    """Adds the pixel art to a page as it is published. The source pages and the bundle stay plain."""
    role = ability_meta(page)[0] if page in abilities() else None
    if page == "_Sidebar":
        return text.replace("**[FIW Bosses wiki](Home)**",
                            f'<p align="center"><a href="Home">{art("icon", 64, "")}</a><br>'
                            f'<a href="Home"><b>FIW Bosses wiki</b></a></p>', 1)
    if page == "Home":
        return f'<p align="center">{art("icon", 160, "FIW Bosses")}</p>\n\n' + text
    if role:
        return re.sub(r"^(!\[role:)", art(f"role-{role.lower()}", 32, role) + r" \1", text, count=1, flags=re.M)
    if page == "Abilities":
        text = re.sub(r"^### (\w+)$", lambda m: f"### {m.group(1)}\n\n{art('role-' + m.group(1).lower(), 48, m.group(1))}"
                      if m.group(1) in ROLES else m.group(0), text, flags=re.M)
    section = page_sections().get(page)
    if section in SECTION_ART:
        text = f'{art("banner-" + SECTION_ART[section], 720, section)}\n\n' + text
    return text


def published(page):
    return decorate(page, current(page))


def current(page):
    """A page's text with its generated blocks filled in."""
    return GENERATED.get(page, lambda t: t)(read(page))


def all_images():
    out = {}
    for path in sorted(WIKI.glob("*.md")):
        out.update(wiki_diagrams.render_page(path.stem, path.read_text()))
    return out


# ---------------------------------------------------------------- BOSS_CONFIG_DOCS.md bundle

def build_bundle():
    pages = [p for p in page_order() if (WIKI / f"{p}.md").exists()]
    texts = {p: current(p) for p in pages}
    bundle_slug, anchors = Slugger(), {}
    bundle_slug("FIW Bosses config reference")
    bundle_slug("Contents")
    for p in pages:
        top = bundle_slug(title(p))
        anchors[(p, "")] = top
        for (_, h), local in zip(headings(texts[p]), local_anchors(texts[p])):
            anchors[(p, local)] = bundle_slug(h)

    def relink(match):
        label, target = match.groups()
        page, _, frag = target.partition("#")
        if (page, frag) in anchors:
            return f"[{label}](#{anchors[(page, frag)]})"
        return match.group(0)

    out = ["# FIW Bosses config reference", "",
           f"> Generated from [`docs/wiki/`](docs/wiki) by `scripts/wiki.py`. Do not edit this file:",
           f"> edit the wiki pages. Easier to read online: [the wiki]({WIKI_URL}).", "",
           "## Contents", ""]
    out += [f"{'  ' if p in abilities() else ''}- [{title(p)}](#{anchors[(p, '')]})" for p in pages]
    for p in pages:
        depth = 3 if p in abilities() else 2
        out += ["", "#" * depth + " " + title(p), ""]
        for line, fenced in lines_outside_fences(texts[p].strip("\n")):
            if not fenced:
                if ROLE_LINE.fullmatch(line.strip()) or wiki_diagrams.SPEC.fullmatch(line.strip()):
                    continue
                line = line.replace("](images/", "](docs/wiki/images/")
                line = re.sub(r"^(#{1,6})(\s)", lambda m: "#" * min(6, len(m.group(1)) + depth - 1) + m.group(2), line)
                line = LINK.sub(relink, line)
            out.append(line)
    return "\n".join(out).rstrip() + "\n"


# ---------------------------------------------------------------- checks

def check():
    errors = []
    files = {p.stem for p in WIKI.glob("*.md")} - SPECIAL
    known, side = abilities(), sidebar_pages()
    for p in side:
        if p not in files:
            errors.append(f"_Sidebar.md links to missing page {p}")
    for p in sorted(files - set(side) - set(known)):
        errors.append(f"{p}.md is not in _Sidebar.md")
    for a in known:
        if a not in files:
            errors.append(f"ability {a} has no page {a}.md")
        else:
            role, summary = ability_meta(a)
            if role not in ROLES or not summary:
                errors.append(f"{a}.md: first line must be <!-- role: <{'|'.join(ROLES)}> | summary: ... -->")
    anchors = {p: set(local_anchors(read(p))) | {""} for p in files | SPECIAL if (WIKI / f"{p}.md").exists()}
    for p in sorted(files | SPECIAL):
        text = read(p)
        if "—" in text:
            errors.append(f"{p}.md: em dash")
        block, lang = None, None
        for n, (line, fenced) in enumerate(lines_outside_fences(text), 1):
            if fenced and FENCE.match(line):
                if block is None:
                    block, lang = [], line.strip().lstrip("`~").strip()
                else:
                    if lang == "json":
                        try:
                            json.loads("\n".join(block))
                        except ValueError as e:
                            errors.append(f"{p}.md:{n}: invalid json block ({e})")
                    block = None
                continue
            if block is not None:
                block.append(line)
                continue
            if re.match(r"^#\s", line):
                errors.append(f"{p}.md:{n}: no '# ' title lines (the wiki shows the page name)")
            for _, target in LINK.findall(line):
                if re.match(r"^(https?:|mailto:)", target):
                    continue
                page, _, frag = target.partition("#")
                page = page or p
                if page not in anchors:
                    errors.append(f"{p}.md:{n}: link to unknown page '{target}'")
                elif frag not in anchors[page]:
                    errors.append(f"{p}.md:{n}: link to unknown heading '{target}'")
    for page, (start, end) in {"Abilities": (INDEX_START, INDEX_END), "_Sidebar": (SIDE_START, SIDE_END)}.items():
        if start not in read(page) or end not in read(page):
            errors.append(f"{page}.md: generated block markers missing")
        elif current(page) != read(page):
            errors.append(f"{page}.md: generated block is stale, run python3 scripts/wiki.py")
    try:
        images = all_images()
    except ValueError as e:
        errors.append(f"diagram: {e}")
        images = {}
    on_disk = {p.name for p in IMAGES.glob("*.svg")} if IMAGES.exists() else set()
    for name, svg in images.items():
        if not (IMAGES / name).exists() or (IMAGES / name).read_text() != svg:
            errors.append(f"images/{name} is stale or missing, run python3 scripts/wiki.py")
    used_art = set()
    for p in [*page_order(), "_Sidebar"]:
        if (WIKI / f"{p}.md").exists():
            for ref in re.findall(r'src="images/art/([^"]+)"', published(p)):
                used_art.add(ref)
                if not (ART / ref).exists():
                    errors.append(f"{p}: images/art/{ref} is missing, run python3 assets/wiki-art/build.py")
    for f in sorted(ART.glob("*.png")) if ART.exists() else []:
        if f.name not in used_art:
            errors.append(f"images/art/{f.name} is not used by any page")
    for name in sorted(on_disk - set(images)):
        errors.append(f"images/{name} is not made by any page, delete it")
    for p in sorted(files):
        for ref in re.findall(r"!\[[^\]]*\]\(images/([^)\s]+)\)", read(p)):
            if ref not in images:
                errors.append(f"{p}.md: image images/{ref} has no diagram or timeline comment")
    if not errors and BUNDLE.read_text() != build_bundle():
        errors.append("BOSS_CONFIG_DOCS.md is stale or hand-edited, run python3 scripts/wiki.py")
    return errors


# ---------------------------------------------------------------- preview and wiki copy

STYLE = """body{margin:0;font:15px/1.6 -apple-system,Segoe UI,Helvetica,Arial,sans-serif;color:#e6edf3;background:#0d1117}
nav{position:fixed;top:0;bottom:0;left:0;width:240px;overflow:auto;padding:20px;border-right:1px solid #3d444d;background:#010409;font-size:14px}
nav ul{padding-left:18px;margin:4px 0 12px}main{margin-left:281px;max-width:900px;padding:24px 40px}img{max-width:100%;image-rendering:pixelated}
h1,h2{border-bottom:1px solid #3d444d;padding-bottom:.3em}a{color:#4493f8;text-decoration:none}a:hover{text-decoration:underline}
code{background:#656c7633;padding:.2em .4em;border-radius:6px;font-size:85%}pre{background:#151b23;padding:16px;border-radius:6px;overflow:auto}
pre code{background:none;padding:0}table{border-collapse:collapse;display:block;overflow:auto}th,td{border:1px solid #3d444d;padding:6px 13px}
tr:nth-child(2n){background:#151b23}blockquote{color:#9198a1;border-left:4px solid #3d444d;margin:0;padding:0 1em}
nav details>summary{cursor:pointer;font-weight:600;margin:6px 0}nav details details>summary{font-weight:400}
.markdown-alert{padding:8px 16px;margin:16px 0;border-left:4px solid #1f6feb}.markdown-alert-note .markdown-alert-title{color:#4493f8}
.markdown-alert-tip{border-color:#238636}.markdown-alert-tip .markdown-alert-title{color:#3fb950}
.markdown-alert-warning{border-color:#9e6a03}.markdown-alert-warning .markdown-alert-title{color:#d29922}
.markdown-alert-important{border-color:#8957e5}.markdown-alert-important .markdown-alert-title{color:#ab7df8}
.markdown-alert-caution{border-color:#da3633}.markdown-alert-caution .markdown-alert-title{color:#f85149}
.markdown-alert-title{font-weight:600;display:flex;gap:6px;align-items:center}
.markdown-alert svg{fill:currentColor}footer{margin-top:40px;padding-top:12px;border-top:1px solid #3d444d;color:#9198a1;font-size:13px}"""


def render(text):
    result = subprocess.run(["gh", "api", "markdown", "-f", f"text={text}", "-f", "mode=gfm"],
                            capture_output=True, text=True, check=True)
    out = re.sub(r'id="user-content-', 'id="', result.stdout)
    return re.sub(r'href="([A-Za-z][\w-]*)(#[^"]*)?"', lambda m: f'href="{m.group(1)}.html{m.group(2) or ""}"', out)


def preview(target):
    target.mkdir(parents=True, exist_ok=True)
    side, foot = render(published("_Sidebar")), render(read("_Footer"))
    if IMAGES.exists():
        shutil.copytree(IMAGES, target / "images", dirs_exist_ok=True)
    pages = [p for p in page_order() if (WIKI / f"{p}.md").exists()]
    for i, p in enumerate(pages, 1):
        body = render(published(p))
        (target / f"{p}.html").write_text(
            f"<!doctype html><meta charset=utf-8><title>{html.escape(title(p).strip('`'))} - FIW Bosses wiki</title>"
            f"<style>{STYLE}</style><nav>{side}</nav><main><h1>{html.escape(title(p).strip('`'))}</h1>"
            f"{body}<footer>{foot}</footer></main>")
        print(f"\r{i}/{len(pages)} pages", end="", flush=True)
    shutil.copy(target / "Home.html", target / "index.html")
    print(f"\nopen {target / 'index.html'}")


def copy_out(target):
    target.mkdir(parents=True, exist_ok=True)
    for page in WIKI.glob("*.md"):
        (target / page.name).write_text(published(page.stem))
    if IMAGES.exists():
        shutil.copytree(IMAGES, target / "images", dirs_exist_ok=True)


def main(argv):
    if argv[:1] == ["--check"]:
        errors = check()
        for e in errors:
            print(e)
        print(f"wiki: {'ok' if not errors else f'{len(errors)} problem(s)'}")
        return 1 if errors else 0
    if argv[:1] == ["--preview"] and len(argv) == 2:
        preview(Path(argv[1]))
        return 0
    if argv[:1] == ["--out"] and len(argv) == 2:
        copy_out(Path(argv[1]))
        return 0
    if argv:
        print(__doc__)
        return 2
    for page in GENERATED:
        if (WIKI / f"{page}.md").exists():
            (WIKI / f"{page}.md").write_text(current(page))
    images = all_images()
    IMAGES.mkdir(exist_ok=True)
    for old in IMAGES.glob("*.svg"):
        if old.name not in images:
            old.unlink()
    for name, svg in images.items():
        (IMAGES / name).write_text(svg)
    BUNDLE.write_text(build_bundle())
    print(f"wiki: rebuilt the generated blocks, {len(images)} diagrams and BOSS_CONFIG_DOCS.md")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
