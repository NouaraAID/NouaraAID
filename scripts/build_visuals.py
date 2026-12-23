#!/usr/bin/env python3
"""Draw the banner and the project cards of this profile as SVG files.

Usage:  python scripts/build_visuals.py
Needs:  Python 3.9 or later, standard library only.

The cards come from projects/projects.json: edit that file, run the script and
commit the result. The palette is the four colours that genome browsers use for
the four bases, so changing BASE_COLOUR changes the whole identity.
"""

import json
import random
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME = "NOUARA AID"
DISPLAY_NAME = "Nouara Aid"
ROLE = ["Bioinformatician", "Computational Biology", "Genomics & Metagenomics"]

BG, LINE, TEXT, MUTED = "#11181A", "#34423F", "#ECE7DB", "#A3AFAC"
BASE_COLOUR = {"A": "#7FB069", "C": "#6FA3C7", "G": "#D9A441", "T": "#DB6E54"}
GREEN, BLUE, OCHRE, CLAY = BASE_COLOUR.values()
SANS = "'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"


# ---------------------------------------------------------------- primitives

def text(x, y, s, size, fill=TEXT, weight=400, anchor="start", font=SANS):
    return (f'<text x="{x:g}" y="{y:g}" font-family="{font}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{escape(s)}</text>')


def rect(x, y, w, h, fill="none", stroke="none", rx=2, extra=""):
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" '
            f'fill="{fill}" stroke="{stroke}" {extra}/>')


def line(x1, y1, x2, y2, stroke=LINE, width=2, extra=""):
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{stroke}" stroke-width="{width}" {extra}/>')


def circle(x, y, r, fill="none", stroke="none", width=2):
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{width}"/>')


def path(d, stroke, width=3, dash=None):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{width}" '
            f'stroke-linecap="round" stroke-linejoin="round"{extra}/>')


def svg(w, h, title, body, style=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
            f'width="{w}" height="{h}" role="img" aria-label="{escape(title)}">'
            f"<title>{escape(title)}</title>{style}"
            f'{rect(0, 0, w, h, BG, rx=14)}{"".join(body)}</svg>\n')


# -------------------------------------------------------------------- banner

def encode(s):
    """Write ASCII text as DNA, two bits per base: A=00, C=01, G=10, T=11."""
    bits = "".join(f"{ord(c):08b}" for c in s)
    return "".join("ACGT"[int(bits[i:i + 2], 2)] for i in range(0, len(bits), 2))


def pack(reads):
    """Place (start, end) reads on as few rows as possible, as a browser does."""
    rows = []
    for start, end in sorted(reads):
        for row in rows:
            if row[-1][1] < start:
                row.append((start, end))
                break
        else:
            rows.append([(start, end)])
    return rows


def tracks(name, x, y, cell, seed):
    """Reference, coverage and aligned reads. Coverage is counted from the reads."""
    seq = encode(name)
    n = len(seq)
    rng = random.Random(seed)
    short = [(s, s + 4) for s in (rng.randrange(0, n - 4) for _ in range(int(n * 0.55)))]
    long_ = [(0, int(n * 0.62)), (int(n * 0.3), n - 1)]
    depth = [sum(s <= i <= e for s, e in short + long_) for i in range(n)]
    out, y0 = [], y

    for i, letter in enumerate(name):
        left = x + i * 4 * cell
        out.append(line(left, y + 6, left, y + 20))
        out.append(text(left + 2 * cell, y + 16, letter, 20, MUTED, anchor="middle", font=MONO))
    y += 26
    marks = {"reference": y + 21}
    for i, base in enumerate(seq):
        out.append(rect(x + i * cell + 1, y, cell - 2, 30, BASE_COLOUR[base]))
        out.append(text(x + (i + .5) * cell, y + 22, base, 19, BG, 700, "middle", MONO))
    y += 42

    height, top = 56, max(depth)
    marks["coverage"] = y + 34
    for i, d in enumerate(depth):
        h = height * d / top
        out.append(rect(x + i * cell + 1, y + height - h, cell - 2, h, MUTED, rx=0))
    y += height + 14

    order = 0
    for label, reads, colour, thick in (("short reads", short, BLUE, 11),
                                        ("long reads", long_, OCHRE, 15)):
        rows = pack(reads)
        marks[label] = y + len(rows) * (thick + 5) / 2 + 4
        for row in rows:
            for s, e in row:
                x1, x2, mid, tip = x + s * cell + 2, x + (e + 1) * cell - 2, y + thick / 2, 7
                out.append(f'<path class="r" style="animation-delay:{order * 35}ms" fill="{colour}" '
                           f'd="M{x1:.1f} {y}H{x2 - tip:.1f}L{x2:.1f} {mid}L{x2 - tip:.1f} {y + thick}H{x1:.1f}Z"/>')
                order += 1
            y += thick + 5
        y += 8
    return out, marks, y - y0


STYLE = ("<style>.r{animation:in .5s ease-out both}"
         "@keyframes in{from{opacity:0;transform:translateX(-14px)}}"
         "@media (prefers-reduced-motion:reduce){.r{animation:none}}</style>")


def banner():
    title = f"{DISPLAY_NAME}. {' | '.join(ROLE)}"
    body = [text(56, 112, DISPLAY_NAME, 78, weight=700),
            text(58, 160, " | ".join(ROLE), 28, MUTED)]
    drawn, marks, h = tracks(NAME, 200, 200, 25.6, seed=4)
    body += drawn + [text(58, y, label, 20, MUTED) for label, y in marks.items()]
    return svg(1280, round(200 + h + 24), title, body, STYLE)


def banner_mobile():
    title = f"{DISPLAY_NAME}. {' | '.join(ROLE)}"
    body = [text(32, 92, DISPLAY_NAME, 76, weight=700)]
    body += [text(34, 146 + 40 * i, r, 32, MUTED) for i, r in enumerate(ROLE)]
    drawn, _, h = tracks(NAME.split()[0], 32, 262, 24, seed=1)
    return svg(640, round(262 + h + 20), title, body + drawn, STYLE)


# --------------------------------------------------------------------- cards
# A motif draws inside x 32-608, y 84-272. Motifs are schematics, never results.

def motif_rhizosphere():
    """The four conditions. Every pot gets the same microbes on purpose."""
    out = [line(32, 172, 608, 172, CLAY, 3)]
    rng = random.Random(3)
    dots = [(rng.uniform(-56, 56), rng.uniform(186, 236)) for _ in range(13)]
    for i, name in enumerate(("Bare soil", "Col-0", "gKO", "sKO")):
        cx = 104 + i * 144
        out += [circle(cx + dx, dy, 4, OCHRE) for dx, dy in dots]
        if i:
            out += [path(f"M{cx} 172V112", GREEN, 4),
                    path(f"M{cx} 150C{cx-34} 150 {cx-42} 130 {cx-44} 118C{cx-20} 118 {cx-6} 132 {cx} 150", GREEN),
                    path(f"M{cx} 136C{cx+30} 136 {cx+38} 116 {cx+40} 104C{cx+18} 104 {cx+6} 118 {cx} 136", GREEN),
                    path(f"M{cx} 172C{cx} 200 {cx-4} 214 {cx+2} 238M{cx} 184C{cx-14} 198 {cx-28} 202 {cx-34} 224"
                         f"M{cx} 188C{cx+14} 200 {cx+26} 206 {cx+34} 226", TEXT, 2.5)]
        out.append(text(cx, 270, name, 22, MUTED, anchor="middle"))
    return out


def motif_kmer():
    """A read cut into k-mers, then a presence/absence table across samples."""
    seq, out = "GATTACAGC", []
    for i, b in enumerate(seq):
        out.append(rect(32 + i * 30, 96, 27, 32, BASE_COLOUR[b]))
        out.append(text(45.5 + i * 30, 119, b, 20, BG, 700, "middle", MONO))
    for k in range(4):
        for j in range(5):
            b = seq[k + j]
            out.append(rect(32 + (k + j) * 30, 146 + k * 26, 27, 18, BASE_COLOUR[b]))
    out.append(text(32, 270, "k-mers", 22, MUTED))
    out.append(path("M326 176H362M352 166L362 176L352 186", MUTED))
    rng = random.Random(8)
    for r in range(5):
        for c in range(7):
            on = rng.random() < .5
            out.append(rect(394 + c * 30, 96 + r * 30, 24, 24, BLUE if on else "none", BLUE, 3, 'stroke-width="2"'))
    out.append(text(394, 270, "present / absent", 22, MUTED))
    return out


def motif_skin():
    out = [path("M32 150C90 134 130 160 190 148S300 140 330 152S450 138 500 150S580 146 608 144", CLAY, 3, "9 8"),
           path("M32 196C90 184 140 208 200 194S330 206 400 192S540 204 608 190", CLAY, 3, "9 8"),
           path("M300 146C304 190 306 214 318 238C332 214 332 190 336 150M318 230V96", TEXT, 2.5, "9 8")]
    rng = random.Random(4)
    out += [circle(40 + i * 28 + rng.uniform(-6, 6), rng.uniform(104, 130), 6, "none", OCHRE) for i in range(21) if i != 10]
    out.append(text(32, 270, "community on the skin surface", 22, MUTED))
    return out


def motif_gut():
    d = "M32 232" + "".join(f"C{x+8} 232 {x+6} 132 {x+36} 132S{x+64} 232 {x+72} 232" for x in range(32, 608, 72))
    rng = random.Random(6)
    out = [path(d, CLAY, 3, "9 8")]
    out += [circle(44 + i * 27 + rng.uniform(-6, 6), rng.uniform(92, 118), 6, "none", GREEN) for i in range(21)]
    out.append(text(32, 270, "community along the gut lining", 22, MUTED))
    return out


def motif_agent():
    out, w = [], 120
    for i, (name, colour) in enumerate((("Question", BLUE), ("Design", BLUE), ("Workflow", GREEN), ("Report", GREEN))):
        x = 32 + i * 152
        out.append(rect(x, 122, w, 60, BG, colour, 6, 'stroke-width="3"'))
        out.append(text(x + w / 2, 160, name, 23, anchor="middle"))
        if i:
            out.append(path(f"M{x-28} 152H{x-6}M{x-13} 145L{x-6} 152L{x-13} 159", MUTED, 2.5))
    out += [line(320, 164, 320, 214, OCHRE, 3), circle(320, 226, 13, OCHRE),
            path("M314 226L319 231L327 221", BG, 3),
            text(320, 266, "approved by a person", 22, MUTED, anchor="middle")]
    return out


def motif_reads():
    """General-purpose motif for new projects."""
    rng, out = random.Random(9), []
    for r in range(6):
        x = 32 + rng.uniform(0, 60)
        while x < 520:
            w = rng.uniform(60, 130)
            out.append(rect(x, 96 + r * 24, min(w, 608 - x), 13, [BLUE, OCHRE, GREEN][r % 3]))
            x += w + rng.uniform(14, 50)
    return out


def status_glyph(status, right, y):
    """Gene-model glyph: filled = completed, half = ongoing, open = planned."""
    word = status.capitalize()
    x = right - 13 * len(word) - 74
    out = [line(x - 6, y - 7, x + 60, y - 7, TEXT, 2)]
    for i in range(3):
        full = status == "completed" or (status == "ongoing" and i == 0)
        out.append(rect(x + i * 20, y - 15, 14, 16, TEXT if full else BG, TEXT, 1, 'stroke-width="2"'))
    return out + [text(right, y, word, 23, anchor="end")]


def card(p):
    if p["status"] not in ("completed", "ongoing", "planned"):
        raise SystemExit(f'{p["id"]}: status must be completed, ongoing or planned')
    draw = globals().get("motif_" + p.get("motif", "reads"))
    if draw is None:
        raise SystemExit(f'{p["id"]}: unknown motif "{p["motif"]}"')
    if len(p["title"]) > 2 or max(map(len, p["title"])) > 28 or len(p["line"]) > 48:
        raise SystemExit(f'{p["id"]}: title is 2 lines of 28 characters at most, line is 48 at most')
    body = [text(32, 50, p["category"], 23, MUTED), *status_glyph(p["status"], 608, 50),
            line(32, 68, 608, 68), *draw()]
    body += [text(32, 326 + 42 * i, t, 37, weight=700) for i, t in enumerate(p["title"])]
    body.append(text(32, 408, p["line"], 24, MUTED))
    return svg(640, 436, f'{" ".join(p["title"])}. {p["status"].capitalize()}. {p["line"]}', body)


PLACEHOLDERS = {"stats.svg": "GitHub activity", "top-langs.svg": "Languages in public repositories"}


def placeholder(label):
    """Shown until the GitHub Actions workflow has produced the real card."""
    note = "Filled in by the first workflow run"
    return svg(450, 170, f"{label}. {note}",
               [text(25, 42, label, 19, weight=700), text(25, 92, note, 16, MUTED)])


def main():
    out = ROOT / "assets"
    (out / "cards").mkdir(parents=True, exist_ok=True)
    (out / "banner.svg").write_text(banner(), encoding="utf-8")
    (out / "banner-mobile.svg").write_text(banner_mobile(), encoding="utf-8")
    projects = json.loads((ROOT / "projects" / "projects.json").read_text(encoding="utf-8"))
    for p in projects:
        (out / "cards" / f'{p["id"]}.svg').write_text(card(p), encoding="utf-8")
    (ROOT / "profile").mkdir(exist_ok=True)
    for name, label in PLACEHOLDERS.items():
        target = ROOT / "profile" / name
        if not target.exists():  # never overwrite a real card
            target.write_text(placeholder(label), encoding="utf-8")
    print(f"Wrote 2 banners and {len(projects)} cards to {out}")


if __name__ == "__main__":
    main()
