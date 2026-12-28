#!/usr/bin/env python3
import os, sys, csv, json, math, re, subprocess, tempfile
sys.path.insert(0, "/workspace/aset-visual-v2/gelombang-2/_scripts")
import bab2_dasar as B
import bab3_dasar as C
from bab2_dasar import *

OUT = "/workspace/aset-visual-v2/gelombang-3"
B.OUT = OUT
C.OUT = OUT
E = B.E
DARK = "#1E293B"
PED = "Kementerian Pariwisata, Pedoman Strategi Pemasaran Pariwisata 2025"
REN = "Renstra Kementerian Pariwisata 2025–2029"
REND = "Renstra Deputi Bidang Pemasaran 2025–2029"
RPJMN = "Peraturan Presiden Nomor 12 Tahun 2025 tentang RPJMN 2025–2029"
BPSW = "BPS, Statistik Kunjungan Wisatawan Mancanegara 2025"
BPSN = "BPS, Statistik Wisatawan Nusantara 2025"

FOREIGN = re.compile(r"\b(?:marketing funnel|funnel|V-Model|famtrip|co-branding|retargeting|lead capture|baseline|travel advisory|early warning system|recall|buyer|white paper|flagship)\b", re.I)

def md(s):
    return FOREIGN.sub(lambda m: "*" + m.group(0) + "*", str(s))

class G(C.F):
    def __init__(self, slug, title, w=1600, h=900):
        super().__init__(slug, title, w, h)
        self.containers = []

    def text(self, x, y, s, size=16, weight=400, fill=INK, anchor="start", halo=False, rotate=None):
        s = str(s)
        super().text(x, y, s, size, weight, fill, anchor, halo, rotate)
        if FOREIGN.search(s):
            parts = []
            last = 0
            for m in FOREIGN.finditer(s):
                parts.append(E.esc(s[last:m.start()]))
                parts.append('<tspan font-style="italic">' + E.esc(m.group(0)) + "</tspan>")
                last = m.end()
            parts.append(E.esc(s[last:]))
            t = self.e[-1]
            self.e[-1] = re.sub(r">(.*)</text>", lambda m: ">" + "".join(parts) + "</text>", t, flags=re.S)

    def cell(self, x, y, w, h, s, size=16, weight=400, fill=INK, align="start", pad=12, lh=1.28):
        start = len(self.boxes)
        count = super().cell(x, y, w, h, s, size, weight, fill, align, pad, lh)
        self.containers.append((x, y, w, h, start, len(self.boxes)))
        return count

    def block(self, x, y, w, h, fill, title, body="", size=19, tsize=22, align="start", pad=22, stroke="none"):
        self.rect(x, y, w, h, fill, stroke)
        tl = E.wrap_px(title, w - 2 * pad, tsize, 700) if title else []
        bl = E.wrap_px(body, w - 2 * pad, size, 400) if body else []
        gap = 10 if tl and bl else 0
        total = len(tl) * tsize * 1.25 + gap + len(bl) * size * 1.35
        top = y + (h - total) / 2
        tx = x + pad if align == "start" else x + w / 2
        start = len(self.boxes)
        cur = top
        for l in tl:
            self.text(tx, cur + tsize * .95, l, tsize, 700, INK, align)
            cur += tsize * 1.25
        cur += gap
        for l in bl:
            self.text(tx, cur + size * .95, l, size, 400, DARK, align)
            cur += size * 1.35
        self.containers.append((x, y, w, h, start, len(self.boxes)))

    def finish_fig(self, y, note, source, headers, rows, fixed=False):
        if fixed:
            self.save(note, source, [dict(zip(headers, r)) for r in rows])
        else:
            self.done(y, note, source, [dict(zip(headers, r)) for r in rows])
        p = os.path.join(OUT, self.slug)
        svg = open(p + ".svg", encoding="utf-8").read()
        meta = []
        for x0, y0, w, h, a, b in self.containers:
            meta.append({"box": [x0, y0, w, h], "text": [a, b]})
        # Store container geometry as SVG metadata for the audit.
        svg = svg.replace("</defs>", "</defs><metadata>" + E.esc(json.dumps({"containers": meta}, ensure_ascii=False)) + "</metadata>", 1)
        with open(p + ".svg", "w", encoding="utf-8") as f:
            f.write(svg)
        lines = ["# " + md(self.title), "", "| " + " | ".join(md(h) for h in headers) + " |",
                 "| " + " | ".join("---" for _ in headers) + " |"]
        for r in rows:
            lines.append("| " + " | ".join(md(c).replace("|", "/").replace("\n", " ") for c in r) + " |")
        lines += ["", "Catatan: " + md(note), "", "Sumber: " + md(source), ""]
        with open(p + ".md", "w", encoding="utf-8") as f:
            f.write("\n".join(lines))

    def tbl(self, y, widths, headers, rows, **kw):
        return C.table(self, y, widths, headers, rows, **kw)

def run(ns):
    for k, fn in list(ns.items()):
        if re.fullmatch(r"v\d+", k) and callable(fn) and selected(k[1:]):
            fn()
    B.finish()
