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

ROOT = Path(__file__).resolve().parent.parent
WIKI = ROOT / "docs" / "wiki"
BUNDLE = ROOT / "BOSS_CONFIG_DOCS.md"
ABILITY_TYPES = ROOT / "core/src/main/java/com/fiw/fiw_bosses/config/AbilityTypes.java"
WIKI_URL = "https://github.com/Fi3w0/Fiw-Bosses/wiki"
ROLES = ["Melee", "Ranged", "Area", "Mobility", "Control", "Defense", "Summons", "Marks", "Special"]
SPECIAL = {"_Sidebar", "_Footer"}
INDEX_START, INDEX_END = "<!-- index:start -->", "<!-- index:end -->"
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
        if page == "Abilities":
            order += abilities()
    return order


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


# ---------------------------------------------------------------- BOSS_CONFIG_DOCS.md bundle

def build_bundle():
    pages = [p for p in page_order() if (WIKI / f"{p}.md").exists()]
    texts = {p: (with_index(read(p)) if p == "Abilities" else read(p)) for p in pages}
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
                if ROLE_LINE.fullmatch(line.strip()):
                    continue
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
    if "Abilities" in files:
        if INDEX_START not in read("Abilities") or INDEX_END not in read("Abilities"):
            errors.append("Abilities.md: index markers missing")
        elif with_index(read("Abilities")) != read("Abilities"):
            errors.append("Abilities.md: index is stale, run python3 scripts/wiki.py")
    if not errors and BUNDLE.read_text() != build_bundle():
        errors.append("BOSS_CONFIG_DOCS.md is stale or hand-edited, run python3 scripts/wiki.py")
    return errors


# ---------------------------------------------------------------- preview and wiki copy

STYLE = """body{margin:0;font:15px/1.6 -apple-system,Segoe UI,Helvetica,Arial,sans-serif;color:#1f2328}
nav{position:fixed;top:0;bottom:0;left:0;width:240px;overflow:auto;padding:20px;border-right:1px solid #d1d9e0;background:#f6f8fa;font-size:14px}
nav ul{padding-left:18px;margin:4px 0 12px}main{margin-left:281px;max-width:900px;padding:24px 40px}
h1,h2{border-bottom:1px solid #d1d9e0;padding-bottom:.3em}a{color:#0969da;text-decoration:none}a:hover{text-decoration:underline}
code{background:#eff1f3;padding:.2em .4em;border-radius:6px;font-size:85%}pre{background:#f6f8fa;padding:16px;border-radius:6px;overflow:auto}
pre code{background:none;padding:0}table{border-collapse:collapse;display:block;overflow:auto}th,td{border:1px solid #d1d9e0;padding:6px 13px}
tr:nth-child(2n){background:#f6f8fa}blockquote{color:#59636e;border-left:4px solid #d1d9e0;margin:0;padding:0 1em}
footer{margin-top:40px;padding-top:12px;border-top:1px solid #d1d9e0;color:#59636e;font-size:13px}"""


def render(text):
    result = subprocess.run(["gh", "api", "markdown", "-f", f"text={text}", "-f", "mode=gfm"],
                            capture_output=True, text=True, check=True)
    out = re.sub(r'id="user-content-', 'id="', result.stdout)
    return re.sub(r'href="([A-Za-z][\w-]*)(#[^"]*)?"', lambda m: f'href="{m.group(1)}.html{m.group(2) or ""}"', out)


def preview(target):
    target.mkdir(parents=True, exist_ok=True)
    side, foot = render(read("_Sidebar")), render(read("_Footer"))
    pages = [p for p in page_order() if (WIKI / f"{p}.md").exists()]
    for i, p in enumerate(pages, 1):
        text = with_index(read(p)) if p == "Abilities" else read(p)
        body = render(text)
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
        text = with_index(page.read_text()) if page.stem == "Abilities" else page.read_text()
        (target / page.name).write_text(text)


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
    if (WIKI / "Abilities.md").exists():
        (WIKI / "Abilities.md").write_text(with_index(read("Abilities")))
    BUNDLE.write_text(build_bundle())
    print("wiki: rebuilt Abilities index and BOSS_CONFIG_DOCS.md")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
