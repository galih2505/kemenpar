# -*- coding: utf-8 -*-
import json, copy
import docx
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

SRC = "/home/box/agent-data/agents/1d31ac6e-c35b-4bce-a746-a5b742b167d4/attachments/1772e26fb80942861018e314be54fb551395fc58261fa463e6ce7e7f698a2a47.docx"
OUT = "/workspace/ajudikasi-cek/matriks_ajudikasi_gabungan_63_item.docx"
items = json.load(open("/workspace/ajudikasi-cek/_items63.json"))

d = docx.Document(SRC)

DOT_RUN = None

def set_text(p_el, text):
    """Set text of first run, drop other runs."""
    runs = p_el.findall(qn("w:r"))
    if not runs:
        p_el.append(copy.deepcopy(DOT_RUN))
        runs = p_el.findall(qn("w:r"))
    first = runs[0]
    for r in runs[1:]:
        p_el.remove(r)
    ts = first.findall(qn("w:t"))
    for t in ts[1:]:
        first.remove(t)
    if ts:
        ts[0].text = text
        ts[0].set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
    else:
        t = OxmlElement("w:t"); t.text = text; first.append(t)

def shade(tc, fill):
    tcPr = tc.find(qn("w:tcPr"))
    shd = tcPr.find(qn("w:shd"))
    if fill is None:
        if shd is not None:
            tcPr.remove(shd)
        return
    if shd is None:
        shd = OxmlElement("w:shd")
        # insert before tcMar if present
        mar = tcPr.find(qn("w:tcMar"))
        if mar is not None:
            mar.addprevious(shd)
        else:
            tcPr.append(shd)
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)

def color_run(p_el, color):
    r = p_el.findall(qn("w:r"))[0]
    rPr = r.find(qn("w:rPr"))
    c = rPr.find(qn("w:color"))
    if c is None:
        c = OxmlElement("w:color"); rPr.append(c)
    c.set(qn("w:val"), color)

# Title
title_p = d.paragraphs[0]
set_text(title_p._p, "MATRIKS AJUDIKASI REKOMENDASI GABUNGAN")

# Summary cards
from collections import Counter
cnt = Counter(x["status"] for x in items)
card = d.tables[0]
vals = ["63", str(cnt["Diterima"]), str(cnt["Diterima bersyarat"]), str(cnt["Ditunda"]), str(cnt["Ditolak"])]
for c, v in zip(card.rows[0].cells, vals):
    p = c.paragraphs[0]._p
    set_text(p, v)

# Main table
t = d.tables[1]
tbl = t._tbl
rows = tbl.findall(qn("w:tr"))
hdr = rows[:2]
sec_tpl = copy.deepcopy(rows[2])
plain_tpl = copy.deepcopy(rows[3])   # white row
for tc in rows[3].findall(qn("w:tc")):
    for r in tc.iter(qn("w:r")):
        if "●" in "".join(t.text or "" for t in r.findall(qn("w:t"))):
            DOT_RUN = copy.deepcopy(r)
assert DOT_RUN is not None
zebra_tpl = copy.deepcopy(rows[4])   # shaded row

# header status label
for hr in hdr:
    tcs = hr.findall(qn("w:tc"))
    last = tcs[-1]
    txt = "".join(last.itertext())
    if "Usulan" in txt or "status" in txt.lower():
        set_text(last.find(qn("w:p")), "Opsi Status")

for r in rows[2:]:
    tbl.remove(r)

STATUS = {
    "Diterima": ("E8F5E9", "2E7D32"),
    "Diterima bersyarat": ("E0F2F1", "00897B"),
    "Ditunda": ("FFF8E1", "C58A00"),
    "Ditolak": ("FFEBEE", "C62828"),
}

cur = None
idx = 0
for x in items:
    if x["bagian"] != cur:
        cur = x["bagian"]
        sr = copy.deepcopy(sec_tpl)
        tc = sr.findall(qn("w:tc"))[0]
        set_text(tc.find(qn("w:p")), cur)
        tbl.append(sr)
        idx = 0
    zebra = idx % 2 == 1
    tr = copy.deepcopy(zebra_tpl if zebra else plain_tpl)
    tcs = tr.findall(qn("w:tc"))
    assert len(tcs) == 8
    base = "F7F9FC" if zebra else None
    # new items: pale lavender tint so they stand out, still soft
    if x["baru"]:
        base = "EDE7F6"
    for tc in tcs:
        shade(tc, base)
    set_text(tcs[0].find(qn("w:p")), x["no"])
    set_text(tcs[1].find(qn("w:p")), x["rek"])
    for j in range(4):
        p = tcs[2 + j].find(qn("w:p"))
        if x["src"][j]:
            set_text(p, "●")
            shade(tcs[2 + j], "E3EBF6")
        else:
            # clear runs text
            for r in p.findall(qn("w:r")):
                p.remove(r)
    set_text(tcs[6].find(qn("w:p")), x["nilai"])
    fill, col = STATUS[x["status"]]
    shade(tcs[7], fill)
    set_text(tcs[7].find(qn("w:p")), x["status"])
    color_run(tcs[7].find(qn("w:p")), col)
    tbl.append(tr)
    idx += 1

# Keterangan paragraph: append note about marker
ket = None
for p in d.paragraphs:
    if p.text.startswith("Keterangan:"):
        ket = p
if ket is not None:
    run = ket.add_run(". Latar ungu muda menandai 6 butir tambahan dari tabel ajudikasi materi strategi (V-64): "
                      + ", ".join(x["no"] for x in items if x["baru"]) + ".")
    src_run = ket.runs[0]
    if src_run._r.rPr is not None:
        run._r.insert(0, copy.deepcopy(src_run._r.rPr))

# footer text
for p in d.sections[0].footer.paragraphs:
    for r in p.runs:
        if "Matriks Ajudikasi" in r.text:
            r.text = r.text.replace("Matriks Ajudikasi Rekomendasi Strategi", "Matriks Ajudikasi Rekomendasi Gabungan Strategi")

d.core_properties.title = "Matriks Ajudikasi Rekomendasi Gabungan (63 Butir)"
d.save(OUT)
print("saved", OUT)

# ---------- Pembaruan 28 Desember 2026: rujukan bab, pengantar, dan perbandingan ----------
import sys
sys.path.insert(0, "/workspace/ajudikasi-cek")
import pembaruan_28des2026 as P
from docx.shared import Pt, Twips, RGBColor

d = docx.Document(OUT)
t = d.tables[1]
tbl = t._tbl
grid = tbl.tblGrid
widths = [580, 2450, 900, 900, 900, 900, 4800, 1200, 1990]
assert sum(widths) == 14620, sum(widths)

def set_width(tc, w):
    tcPr = tc.get_or_add_tcPr()
    tcW = tcPr.find(qn("w:tcW"))
    if tcW is None:
        tcW = OxmlElement("w:tcW")
        tcPr.insert(0, tcW)
    tcW.set(qn("w:w"), str(w))
    tcW.set(qn("w:type"), "dxa")

def replace_cell_text(tc, text):
    ps = tc.findall(qn("w:p"))
    for extra in ps[1:]:
        tc.remove(extra)
    p = ps[0]
    for br in list(p.iter(qn("w:br"))):
        br.getparent().remove(br)
    set_text(p, text)

item_iter = iter(items)
for ri, tr in enumerate(tbl.findall(qn("w:tr"))):
    tcs = tr.findall(qn("w:tc"))
    if len(tcs) == 1:
        span = tcs[0].tcPr.find(qn("w:gridSpan"))
        assert span is not None
        span.set(qn("w:val"), "9")
        set_width(tcs[0], sum(widths))
        continue
    new = copy.deepcopy(tcs[-1])
    tr.append(new)
    if ri < 2:
        replace_cell_text(new, P.REF_HEADER if ri == 0 else "")
        # header penilaian dan alasan
        for tc in tcs:
            tx = "".join(x.text or "" for x in tc.iter(qn("w:t")))
            if tx.strip().lower() == "penilaian dan alasan keputusan":
                replace_cell_text(tc, "Penilaian dan Alasan")
    else:
        x = next(item_iter)
        replace_cell_text(new, x["rujukan"])
        shade(new, "EDE7F6" if x["baru"] else None)
        # samakan dengan warna dasar kolom rekomendasi
        base_shd = tcs[1].tcPr.find(qn("w:shd"))
        shade(new, base_shd.get(qn("w:fill")) if base_shd is not None else None)
        color_run(new.find(qn("w:p")), "000000")
        from docx.enum.text import WD_ALIGN_PARAGRAPH
        from docx.text.paragraph import Paragraph
        Paragraph(new.find(qn("w:p")), d._body).alignment = WD_ALIGN_PARAGRAPH.LEFT
        for r in new.iter(qn("w:r")):
            rPr = r.find(qn("w:rPr"))
            if rPr is not None:
                for tag in ("w:b", "w:bCs"):
                    for el in rPr.findall(qn(tag)):
                        rPr.remove(el)
    tcs = tr.findall(qn("w:tc"))
    pos = 0
    for tc in tcs:
        span = tc.tcPr.find(qn("w:gridSpan"))
        n = int(span.get(qn("w:val"))) if span is not None else 1
        set_width(tc, sum(widths[pos:pos+n]))
        pos += n
    assert pos == 9, (ri, pos)
    if ri >= 2:
        trPr = tr.get_or_add_trPr()
        # R12 memuat uraian panjang; biarkan terbelah antarhalaman bila perlu.
        first = "".join(x.text or "" for x in tcs[0].iter(qn("w:t")))
        if first == "R12":
            for el in trPr.findall(qn("w:cantSplit")):
                trPr.remove(el)

for g in list(grid):
    grid.remove(g)
for w in widths:
    g = OxmlElement("w:gridCol")
    g.set(qn("w:w"), str(w))
    grid.append(g)

def para(text, bold=False, size=10, before=None):
    p = d.add_paragraph()
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(size)
    r.bold = bold
    r.font.color.rgb = RGBColor(0, 0, 0)
    p.paragraph_format.space_after = Pt(4)
    if bold:
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.keep_with_next = True
    if before is not None:
        before.addprevious(p._p)
    return p

title = d.paragraphs[0]
set_text(title._p, "MATRIKS AJUDIKASI REKOMENDASI GABUNGAN — BAB V")
card = d.tables[0]._tbl
for text in P.intro(items):
    para(text, before=card)

def add_table(headers, rows, widths):
    tb = d.add_table(rows=1, cols=len(headers))
    tb.autofit = False
    tblPr = tb._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement("w:" + edge)
        e.set(qn("w:val"), "single")
        e.set(qn("w:sz"), "4")
        e.set(qn("w:space"), "0")
        e.set(qn("w:color"), "BFC9D9")
        borders.append(e)
    tblPr.append(borders)
    for j, w in enumerate(widths):
        tb.columns[j].width = Twips(w)
    for i, row in enumerate([headers] + rows):
        cells = tb.rows[0].cells if i == 0 else tb.add_row().cells
        trPr = tb.rows[i]._tr.get_or_add_trPr()
        cs = OxmlElement("w:cantSplit")
        trPr.append(cs)
        if i == 0:
            trPr.append(OxmlElement("w:tblHeader"))
        for j, val in enumerate(row):
            c = cells[j]
            c.width = Twips(widths[j])
            p = c.paragraphs[0]
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.space_before = Pt(2)
            r = p.add_run(str(val))
            r.font.name = "Times New Roman"
            r.font.size = Pt(9)
            if i == 0:
                r.bold = True
                r.font.color.rgb = RGBColor(255, 255, 255)
                shade(c._tc, "0B2A5B")
            elif row[0] == "Jumlah":
                r.bold = True
                shade(c._tc, "EEF2F6")
    return tb

para("Ringkasan Status", bold=True, size=12)
add_table(P.SUM_HEADERS, P.section_summary(items), [5620, 1700, 2200, 1700, 1700, 1700])
para("Perbandingan dengan Kemenpar", bold=True, size=12)
para(P.COMP_NOTE)
add_table(P.COMP_HEADERS, P.comparison(items), [1100, 2900, 1600, 3100, 1200, 4720])

for p in d.paragraphs:
    if p.text.startswith("Keterangan:"):
        for r in p.runs:
            r.text = r.text.replace("tabel ajudikasi materi strategi (V-64)", "tabel ajudikasi materi strategi sebelumnya (V-64)")

d.core_properties.title = P.TITLE
d.core_properties.subject = "Bab V — Laporan Versi 2"
d.save(OUT)
print("saved updated", OUT)
