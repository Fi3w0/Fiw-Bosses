"""SVG diagrams for the wiki, drawn from one-line specs in a page.

A page asks for a diagram with a hidden comment directly above the image line:

  <!-- diagram: line length=16 width=3 label="crack" -->
  ![Hit area](images/earthquake-area.svg)

  <!-- timeline: Stomp 2 | Crack 2 | cooldown=16 -->
  ![Timeline](images/earthquake-timeline.svg)

Diagram kinds (sizes in blocks, angles in degrees):
  line       length width          a strip from the boss toward the target
  cone       radius angle          a cone in front of the boss (angle = full width)
  circle     radius [at=target]    an area around the boss, or around the target
  ring       radius waves          rings that grow out from the boss
  zone       radius                an area dropped on the target (rain, fields)
  projectile range blast           a shot from the boss that bursts at the end
  marks      radius count          players picked inside a radius, each marked
  self                             something the boss does to itself
  dash       count                 hops or teleports toward the target
  tether     radius count          links from the boss to players
  hpbar      thresholds=100,66,33  phases along the boss health bar

Every kind takes an optional label="...".
"""
import html
import math
import re

W, H = 560, 230
PAD = 18
# Dark navy cards that match the wiki's pixel art; they read on GitHub's light and dark themes.
INK, MUTED, LINE, BG = "#e6edf3", "#8b9bb0", "#2a3a50", "#0d1422"
DANGER, BOSS, PLAYER, SAFE, WARN = "#ff6b5e", "#a371f7", "#58a6ff", "#3fb950", "#e3b341"
ON_COLOUR = "#0d1422"  # text drawn on a bright bar
FONT = 'font-family="-apple-system,Segoe UI,Helvetica,Arial,sans-serif" font-size="13"'
SPEC = re.compile(r"<!-- (diagram|timeline): (.+?) -->")
PHASE_COLOURS = ["#e3b341", "#ff6b5e", "#a371f7", "#58a6ff", "#3fb950"]


def parse_args(text):
    args, words = {}, []
    for m in re.finditer(r'(\w+)=("([^"]*)"|\S+)|(\S+)', text):
        if m.group(1):
            args[m.group(1)] = m.group(3) if m.group(3) is not None else m.group(2)
        else:
            words.append(m.group(4))
    return words, args


def num(args, key, default):
    try:
        return float(args.get(key, default))
    except ValueError:
        raise ValueError(f"{key} must be a number, got {args.get(key)!r}")


def frame(title, body, height=H):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{height}" '
            f'viewBox="0 0 {W} {height}" {FONT}>'
            f'<rect x="0.5" y="0.5" width="{W - 1}" height="{height - 1}" rx="8" fill="{BG}" stroke="{LINE}"/>'
            f'<text x="{PAD}" y="26" font-weight="600" fill="{INK}">{html.escape(title)}</text>'
            f"{body}</svg>\n")


def text(x, y, s, fill=MUTED, anchor="middle", weight="400"):
    return (f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{fill}" '
            f'font-weight="{weight}">{html.escape(s)}</text>')


def boss(x, y):
    return (f'<circle cx="{x:.0f}" cy="{y:.0f}" r="15" fill="{BOSS}"/>'
            + text(x, y + 5, "B", "#fff", weight="700") + text(x, y + 34, "boss"))


def player(x, y, label=None, fill=PLAYER):
    out = f'<circle cx="{x:.0f}" cy="{y:.0f}" r="8" fill="{fill}"/>'
    return out + (text(x, y + 26, label) if label else "")


def scale(blocks, room):
    return room / max(blocks, 1.0)


def d_line(a):
    length, width = num(a, "length", 16), num(a, "width", 3)
    k = scale(length, 380)
    bx, by, x2 = 70, 125, 70 + length * k
    band = max(width * k, 6)
    return (f'<rect x="{bx + 18}" y="{by - band / 2:.0f}" width="{x2 - bx - 18:.0f}" height="{band:.0f}" fill="{DANGER}" opacity="0.18"/>'
            f'<line x1="{bx + 18}" y1="{by}" x2="{x2:.0f}" y2="{by}" stroke="{DANGER}" stroke-width="3" stroke-dasharray="9 6"/>'
            f'<polygon points="{x2:.0f},{by} {x2 - 13:.0f},{by - 7} {x2 - 13:.0f},{by + 7}" fill="{DANGER}"/>'
            + boss(bx, by) + player(x2 - 40, by, "target")
            + player((bx + x2) / 2, by - band / 2 - 28, None, SAFE)
            + text((bx + x2) / 2, by - band / 2 - 44, "safe: off the line", SAFE)
            + f'<line x1="{bx + 18}" y1="200" x2="{x2:.0f}" y2="200" stroke="{MUTED}"/>'
            + text((bx + x2) / 2, 218, f"{a.get('label', 'length')} {length:g} blocks")
            + text(x2 + 8, by + 4, f"width {width:g}", anchor="start"))


def d_cone(a):
    radius, angle = num(a, "radius", 5), num(a, "angle", 90)
    k, bx, by = scale(radius, 150), 140, 125
    r, half = radius * k, math.radians(min(angle, 359) / 2)
    pts = " ".join(f"{bx + r * math.cos(t):.0f},{by + r * math.sin(t):.0f}"
                   for t in [(-half + i * 2 * half / 24) for i in range(25)])
    return (f'<polygon points="{bx},{by} {pts}" fill="{DANGER}" opacity="0.22" stroke="{DANGER}"/>'
            + boss(bx, by) + player(bx + r * 0.7, by, "hit")
            + player(bx - 60, by - 50, "safe", SAFE)
            + text(400, 110, f"{angle:g} degree cone", INK, weight="600")
            + text(400, 132, f"reaches {radius:g} blocks"))


def d_circle(a):
    radius = num(a, "radius", 5)
    k = scale(radius, 85)
    cx, cy, r = 280, 125, radius * k
    centre = boss(cx, cy) if a.get("at", "boss") == "boss" else player(cx, cy, "target")
    return (f'<circle cx="{cx}" cy="{cy}" r="{r:.0f}" fill="{DANGER}" opacity="0.18" stroke="{DANGER}" stroke-dasharray="6 5"/>'
            + centre + player(cx + r * 0.6, cy - r * 0.45, None)
            + player(cx + r + 40, cy - 30, "safe", SAFE)
            + text(cx - r - 12, cy + 4, f"radius {radius:g}", anchor="end"))


def d_ring(a):
    radius, waves = num(a, "radius", 12), int(num(a, "waves", 3))
    k = scale(radius, 95)
    out = "".join(f'<circle cx="280" cy="125" r="{radius * k * (i + 1) / waves:.0f}" fill="none" '
                  f'stroke="{DANGER}" stroke-width="3" opacity="{0.9 - 0.5 * i / max(waves, 1):.2f}"/>'
                  for i in range(waves))
    return out + boss(280, 125) + text(430, 120, f"{waves} rings out to {radius:g} blocks", INK, "start", "600") \
        + text(430, 140, "jump while a ring passes", MUTED, "start")


def d_zone(a):
    radius = num(a, "radius", 5)
    k = scale(radius, 80)
    cx, cy, r = 360, 125, radius * k
    dots = "".join(player(cx + r * 0.75 * math.cos(t), cy + r * 0.75 * math.sin(t) * 0.9, None, DANGER)
                   .replace('r="8"', 'r="3"') for t in [i * 0.9 for i in range(7)])
    return (f'<circle cx="{cx}" cy="{cy}" r="{r:.0f}" fill="{DANGER}" opacity="0.15" stroke="{DANGER}" stroke-dasharray="6 5"/>'
            + dots + player(cx, cy, "target") + boss(90, 125)
            + f'<line x1="108" y1="125" x2="{cx - r - 6:.0f}" y2="125" stroke="{MUTED}" stroke-dasharray="3 5"/>'
            + text(cx, cy - r - 10, f"{a.get('label', 'zone')} radius {radius:g}"))


def d_projectile(a):
    rng, blast = num(a, "range", 20), num(a, "blast", 3)
    k = scale(rng + blast, 400)
    x2, r = 80 + rng * k, max(blast * k, 8)
    return (f'<line x1="98" y1="125" x2="{x2:.0f}" y2="125" stroke="{DANGER}" stroke-width="3" stroke-dasharray="2 8" stroke-linecap="round"/>'
            f'<circle cx="{x2:.0f}" cy="125" r="{r:.0f}" fill="{DANGER}" opacity="0.22" stroke="{DANGER}"/>'
            + boss(80, 125) + player(x2, 125, None)
            + text((80 + x2) / 2, 110, f"{a.get('label', 'shot')} up to {rng:g} blocks")
            + text(x2, 125 + r + 18, f"burst radius {blast:g}"))


def d_marks(a):
    radius, count = num(a, "radius", 16), int(num(a, "count", 2))
    k = scale(radius, 90)
    r = radius * k
    out = f'<circle cx="280" cy="125" r="{r:.0f}" fill="none" stroke="{MUTED}" stroke-dasharray="6 5"/>' + boss(280, 125)
    for i in range(count):
        t = -0.6 + i * 1.3
        x, y = 280 + r * 0.7 * math.cos(t), 125 + r * 0.7 * math.sin(t)
        out += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="15" fill="none" stroke="{DANGER}" stroke-width="2.5"/>' + player(x, y, None)
    return out + player(280 + r + 30, 160, "out of range", SAFE) + text(280, 125 - r - 8, f"radius {radius:g}")


def d_self(a):
    return (f'<circle cx="280" cy="125" r="48" fill="{BOSS}" opacity="0.12" stroke="{BOSS}" stroke-dasharray="5 5"/>'
            f'<circle cx="280" cy="125" r="30" fill="none" stroke="{BOSS}" opacity="0.5"/>' + boss(280, 125)
            + text(280, 198, a.get("label", "affects only the boss"), INK, weight="600"))


def d_dash(a):
    count = max(1, int(num(a, "count", 3)))
    xs = [90 + i * 380 / count for i in range(count + 1)]
    ys = [125 + (40 if i % 2 else -40) * (0 < i < count) for i in range(count + 1)]
    path = " ".join(f"{x:.0f},{y:.0f}" for x, y in zip(xs, ys))
    hits = "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="18" fill="{DANGER}" opacity="0.2"/>' for x, y in zip(xs[1:], ys[1:]))
    return (f'<polyline points="{path}" fill="none" stroke="{DANGER}" stroke-width="3" stroke-dasharray="9 6"/>'
            + hits + boss(xs[0], ys[0]) + player(xs[-1], ys[-1], "target")
            + text(280, 210, f"{count} {a.get('label', 'dashes')}, damage where it lands"))


def d_tether(a):
    radius, count = num(a, "radius", 16), int(num(a, "count", 2))
    k = scale(radius, 90)
    out = f'<circle cx="280" cy="125" r="{radius * k:.0f}" fill="none" stroke="{MUTED}" stroke-dasharray="6 5"/>'
    for i in range(count):
        t = -0.5 + i * 1.6
        x, y = 280 + radius * k * 0.75 * math.cos(t), 125 + radius * k * 0.75 * math.sin(t)
        out += f'<line x1="280" y1="125" x2="{x:.0f}" y2="{y:.0f}" stroke="{BOSS}" stroke-width="2.5"/>' + player(x, y, None)
    return out + boss(280, 125) + text(280, 125 - radius * k - 8, f"{a.get('label', 'tether')} range {radius:g}")


def d_hpbar(a):
    marks = [float(x) for x in a.get("thresholds", "100,66,33").split(",")]
    x0, x1 = 40, 520
    out = f'<rect x="{x0}" y="100" width="{x1 - x0}" height="30" rx="4" fill="{LINE}"/>'
    for i, m in enumerate(marks):
        end = marks[i + 1] if i + 1 < len(marks) else 0
        xa, xb = x1 - (x1 - x0) * m / 100, x1 - (x1 - x0) * end / 100
        out += f'<rect x="{xa:.0f}" y="100" width="{xb - xa:.0f}" height="30" fill="{PHASE_COLOURS[i % 5]}" opacity="0.85"/>'
        out += text((xa + xb) / 2, 120, f"phase {i + 1}", ON_COLOUR, weight="700") + text(xa, 152, f"{m:g}%")
    return out + text(x1, 152, "0%") + text(280, 190, "health drops from left to right")


KINDS = {"line": d_line, "cone": d_cone, "circle": d_circle, "ring": d_ring, "zone": d_zone,
         "projectile": d_projectile, "marks": d_marks, "self": d_self, "dash": d_dash,
         "tether": d_tether, "hpbar": d_hpbar}
TITLES = {"hpbar": "Phases on the health bar"}


def diagram(spec):
    words, args = parse_args(spec)
    if not words or words[0] not in KINDS:
        raise ValueError(f"unknown diagram kind {words[:1]}, use one of {', '.join(KINDS)}")
    return frame(TITLES.get(words[0], "Seen from above"), KINDS[words[0]](args))


def timeline(spec):
    parts = [p.strip() for p in spec.split("|") if p.strip()]
    phases, cooldown = [], None
    for p in parts:
        if p.startswith("cooldown="):
            cooldown = float(p.split("=", 1)[1])
            continue
        m = re.fullmatch(r"(.+?)\s+([\d.]+)", p)
        if not m:
            raise ValueError(f"timeline part {p!r} must be 'Name seconds'")
        phases.append((m.group(1), float(m.group(2))))
    total = sum(s for _, s in phases) + (cooldown or 0)
    k = (W - 2 * PAD) / max(total, 0.1)
    x, out, t = PAD, "", 0.0
    for i, (name, secs) in enumerate(phases):
        w = secs * k
        out += f'<rect x="{x:.0f}" y="40" width="{max(w - 2, 2):.0f}" height="28" rx="4" fill="{PHASE_COLOURS[i % 5]}"/>'
        if w > 60:
            out += text(x + w / 2, 59, f"{name} {secs:g} s", ON_COLOUR, weight="700")
        out += text(x, 88, f"{t:g} s", anchor="start")
        x, t = x + w, t + secs
    if cooldown:
        w = cooldown * k
        out += f'<rect x="{x:.0f}" y="40" width="{w:.0f}" height="28" rx="4" fill="{LINE}"/>'
        out += text(x + w / 2, 59, f"cooldown about {cooldown:g} s")
        out += text(x, 88, f"{t:g} s", anchor="start")
    out += text(W - PAD, 88, f"{total:g} s", anchor="end")
    lx = PAD
    for i, (name, secs) in enumerate(phases):
        if secs * k <= 60:
            out += f'<rect x="{lx}" y="98" width="10" height="10" rx="2" fill="{PHASE_COLOURS[i % 5]}"/>'
            out += text(lx + 15, 107, f"{name} {secs:g} s", INK, "start")
            lx += 22 + 7 * len(f"{name} {secs:g} s")
    return frame("Cast at the default settings", out, 120)


def specs(page_text):
    """(kind, spec) for every diagram request on a page, in order."""
    return [(m.group(1), m.group(2)) for m in SPEC.finditer(page_text)]


def render_page(page, page_text):
    """{file name: svg} for one page. One diagram and one timeline per page at most."""
    out = {}
    for kind, spec in specs(page_text):
        name = f"{page}-{'area' if kind == 'diagram' else 'timeline'}.svg"
        if name in out:
            raise ValueError(f"{page}: more than one {kind}")
        out[name] = diagram(spec) if kind == "diagram" else timeline(spec)
    return out
