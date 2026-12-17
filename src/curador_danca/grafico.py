"""grafico.py — deterministic SVG: programme scores by year (demo archive)."""
from xml.sax.saxutils import escape
from .demo import run_demo

def chart_svg():
    r = run_demo(); prog = r["programme"]
    W, row_h = 880, 46
    H = 100 + len(prog) * row_h + 26
    rows = []
    for i, it in enumerate(prog):
        y = 94 + i * row_h
        w = round(it["score"] * 3.4)
        rows.append(f'<text x="28" y="{y+17}" fill="#ffe3ec" font-size="14">{it["year"]} · {escape(it["title"])}</text>')
        rows.append(f'<rect x="320" y="{y}" width="{w}" height="16" rx="8" fill="#ff8fab"/>')
        rows.append(f'<text x="{330+w}" y="{y+14}" fill="#ffd7e0" font-size="12">{it["score"]}/100 · {it["durationMin"]} min</text>')
    return ("<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"%d\" height=\"%d\" viewBox=\"0 0 %d %d\">\n"
            '<rect width="%d" height="%d" fill="#1c0d15"/>\n'
            '<text x="28" y="40" fill="#fff0f4" font-size="22" font-family="sans-serif" font-weight="bold">ARA 1350 · Dance Curator — programme scores</text>\n'
            '<text x="28" y="64" fill="#ffb7c9" font-size="13" font-family="sans-serif">chronological programme · %s of %s target minutes · pointe-pink = curatorial score</text>\n'
            "%s\n</svg>\n") % (W, H, W, H, W, H, r["programmeMinutes"], r["targetMinutes"], "\n".join(rows))
