#!/usr/bin/env python3
"""Render naskah bab (Markdown) Laporan Akhir V2 menjadi DOCX bergaya editorial.

Pemakaian:
    python render_bab_docx.py NASKAH.md KELUARAN.docx [--header "Teks header"]

Dapat dipakai ulang untuk Bab I–VI. Elemen Markdown yang didukung:
    ## Judul bab            -> judul bab
    ### Subbab              -> judul subbab (termasuk "Daftar Rujukan")
    > **[RINGKASAN BAB n]** -> kotak Ringkasan (kuning cerah, bilah kiri amber)
    > **[INSIGHT ...]**     -> kotak Insight (biru langit, bilah kiri biru)
    ![alt](path.png)        -> gambar selebar area konten
    **Tabel n.n Judul**     -> judul tabel (di atas tabel)
    **Gambar n.n Judul**    -> keterangan gambar (di bawah gambar)
    Sumber: ...  /  *Sumber: ...*  -> keterangan sumber
    | a | b |               -> tabel
    1. butir                -> daftar bernomor
    [n] ...                 -> entri daftar rujukan (indentasi gantung)
    **tebal**, *miring*     -> format sebaris

Aturan desain: seluruh teks hitam murni (#000000); warna hanya dipakai pada
latar kotak, bilah tepi kotak, latar kepala tabel, dan garis tabel.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Emu, Pt, RGBColor
from PIL import Image

BLACK = RGBColor(0, 0, 0)
FONT = "Calibri"
PAGE_W, PAGE_H = Cm(21.0), Cm(29.7)
MARGIN = Cm(2.5)
CONTENT_W = PAGE_W - 2 * MARGIN          # 16,0 cm
CONTENT_H = PAGE_H - 2 * MARGIN          # 24,7 cm

RINGKASAN_FILL, RINGKASAN_BAR = "FEF3C7", "F59E0B"
INSIGHT_FILL, INSIGHT_BAR = "E0F2FE", "0284C7"
TABLE_HEAD_FILL, TABLE_BORDER = "F3F4F6", "D1D5DB"
HEADER_RULE = "D1D5DB"
BAR_SIZE = "24"                          # 24 eighths of a point = 3 pt

DEFAULT_HEADER = "Strategi Pemasaran Pariwisata Indonesia 2025–2027"


# ---------------------------------------------------------------- utilitas XML
def _set(el, **attrs):
    for k, v in attrs.items():
        el.set(qn("w:" + k), str(v))


def force_black_rpr(rpr):
    """Pastikan properti run berwarna hitam murni tanpa warna tema."""
    for c in rpr.findall(qn("w:color")):
        rpr.remove(c)
    color = OxmlElement("w:color")
    _set(color, val="000000")
    rpr.append(color)


def shade(cell, fill):
    tcpr = cell._tc.get_or_add_tcPr()
    for s in tcpr.findall(qn("w:shd")):
        tcpr.remove(s)
    shd = OxmlElement("w:shd")
    _set(shd, val="clear", color="auto", fill=fill)
    tcpr.append(shd)


def cell_margins(cell, top, bottom, left, right):
    """Margin sel dalam twip (1/20 pt)."""
    tcpr = cell._tc.get_or_add_tcPr()
    for m in tcpr.findall(qn("w:tcMar")):
        tcpr.remove(m)
    mar = OxmlElement("w:tcMar")
    for side, val in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        e = OxmlElement("w:" + side)
        _set(e, w=val, type="dxa")
        mar.append(e)
    tcpr.append(mar)


def cell_borders(cell, **sides):
    """sides: top/left/bottom/right -> (val, size, color)."""
    tcpr = cell._tc.get_or_add_tcPr()
    for b in tcpr.findall(qn("w:tcBorders")):
        tcpr.remove(b)
    borders = OxmlElement("w:tcBorders")
    for side in ("top", "left", "bottom", "right"):
        e = OxmlElement("w:" + side)
        if side in sides:
            val, size, color = sides[side]
            _set(e, val=val, sz=size, space=0, color=color)
        else:
            _set(e, val="nil")
        borders.append(e)
    tcpr.append(borders)


def table_borders(table, color, size="4"):
    tblpr = table._tbl.tblPr
    for b in tblpr.findall(qn("w:tblBorders")):
        tblpr.remove(b)
    borders = OxmlElement("w:tblBorders")
    for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement("w:" + side)
        _set(e, val="single", sz=size, space=0, color=color)
        borders.append(e)
    tblpr.append(borders)


def fixed_layout(table, widths):
    tbl = table._tbl
    tblpr = tbl.tblPr
    for e in tblpr.findall(qn("w:tblLayout")):
        tblpr.remove(e)
    lay = OxmlElement("w:tblLayout")
    _set(lay, type="fixed")
    tblpr.append(lay)
    total = sum(widths)
    tblw = tblpr.find(qn("w:tblW"))
    if tblw is None:
        tblw = OxmlElement("w:tblW")
        tblpr.append(tblw)
    _set(tblw, w=int(total / 635), type="dxa")
    grid = tbl.find(qn("w:tblGrid"))
    if grid is not None:
        for gc, w in zip(grid.findall(qn("w:gridCol")), widths):
            _set(gc, w=int(w / 635))
    for row in table.rows:
        for cell, w in zip(row.cells, widths):
            cell.width = Emu(int(w))


def row_flag(row, tag):
    trpr = row._tr.get_or_add_trPr()
    e = OxmlElement("w:" + tag)
    trpr.append(e)


def keep_with_next(par):
    par.paragraph_format.keep_with_next = True


# ---------------------------------------------------------------- teks sebaris
INLINE = re.compile(r"(\*\*(?:[^*]|\*(?!\*))+?\*\*|\*[^*\s][^*]*\*)")


def add_inline(par, text, size=None, bold=False, italic=False):
    for part in INLINE.split(text):
        if not part:
            continue
        b, i, content = bold, italic, part
        if part.startswith("**") and part.endswith("**") and len(part) > 4:
            b, content = True, part[2:-2]
            if "*" in content:
                add_inline(par, content, size=size, bold=True, italic=italic)
                continue
        elif part.startswith("*") and part.endswith("*") and len(part) > 2:
            i, content = True, part[1:-1]
        run = par.add_run(content)
        run.bold = b or None
        run.italic = i or None
        run.font.name = FONT
        run.font.color.rgb = BLACK
        if size:
            run.font.size = Pt(size)
        rpr = run._r.get_or_add_rPr()
        rfonts = rpr.find(qn("w:rFonts"))
        if rfonts is None:
            rfonts = OxmlElement("w:rFonts")
            rpr.insert(0, rfonts)
        for a in ("ascii", "hAnsi", "cs", "eastAsia"):
            rfonts.set(qn("w:" + a), FONT)
        force_black_rpr(rpr)
    return par


# ---------------------------------------------------------------- dokumen
class Renderer:
    def __init__(self, header_text):
        self.doc = Document()
        self.header_text = header_text
        self._setup_page()
        self._setup_styles()

    def _setup_page(self):
        s = self.doc.sections[0]
        s.page_width, s.page_height = PAGE_W, PAGE_H
        s.left_margin = s.right_margin = MARGIN
        s.top_margin = s.bottom_margin = MARGIN
        s.header_distance = Cm(1.25)
        s.footer_distance = Cm(1.25)

        # Header: teks kecil hitam dengan garis bawah abu-abu tipis.
        hp = s.header.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        hp.paragraph_format.space_after = Pt(2)
        add_inline(hp, self.header_text, size=8.5)
        ppr = hp._p.get_or_add_pPr()
        pbdr = OxmlElement("w:pBdr")
        bottom = OxmlElement("w:bottom")
        _set(bottom, val="single", sz=4, space=3, color=HEADER_RULE)
        pbdr.append(bottom)
        ppr.append(pbdr)

        # Footer: nomor halaman di kanan bawah.
        fp = s.footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        run = fp.add_run()
        run.font.name = FONT
        run.font.size = Pt(9)
        run.font.color.rgb = BLACK
        force_black_rpr(run._r.get_or_add_rPr())
        fld1 = OxmlElement("w:fldChar"); _set(fld1, fldCharType="begin")
        instr = OxmlElement("w:instrText"); instr.set(qn("xml:space"), "preserve"); instr.text = " PAGE "
        fld2 = OxmlElement("w:fldChar"); _set(fld2, fldCharType="end")
        run._r.extend([fld1, instr, fld2])

    def _setup_styles(self):
        styles = self.doc.styles
        normal = styles["Normal"]
        normal.font.name = FONT
        normal.font.size = Pt(11)
        normal.font.color.rgb = BLACK
        rpr = normal.element.get_or_add_rPr()
        rfonts = rpr.find(qn("w:rFonts"))
        if rfonts is None:
            rfonts = OxmlElement("w:rFonts")
            rpr.insert(0, rfonts)
        for a in ("ascii", "hAnsi", "cs", "eastAsia"):
            rfonts.set(qn("w:" + a), FONT)
        force_black_rpr(rpr)
        pf = normal.paragraph_format
        pf.space_after = Pt(8)
        pf.space_before = Pt(0)
        pf.line_spacing = 1.2
        pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

        # Semua gaya lain (Heading, Hyperlink, dll.) dipaksa hitam juga.
        for st in styles:
            try:
                if st.font is not None:
                    st.font.color.rgb = BLACK
                    if st.element.rPr is not None:
                        force_black_rpr(st.element.rPr)
            except (AttributeError, ValueError):
                pass

    # ------------------------------------------------------------ blok
    def chapter_title(self, text):
        p = self.doc.add_paragraph()
        pf = p.paragraph_format
        pf.space_before = Pt(0)
        pf.space_after = Pt(12)
        pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf.keep_with_next = True
        add_inline(p, text, size=22, bold=True)
        ppr = p._p.get_or_add_pPr()
        pbdr = OxmlElement("w:pBdr")
        bottom = OxmlElement("w:bottom")
        _set(bottom, val="single", sz=6, space=4, color="000000")
        pbdr.append(bottom)
        ppr.append(pbdr)

    def heading(self, text, level):
        p = self.doc.add_paragraph()
        pf = p.paragraph_format
        pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf.keep_with_next = True
        pf.keep_together = True
        if level == 3:
            pf.space_before = Pt(18)
            pf.space_after = Pt(8)
            add_inline(p, text, size=14, bold=True)
        elif level == 5:
            pf.space_before = Pt(10)
            pf.space_after = Pt(4)
            add_inline(p, text, size=11.5, bold=True)
        else:
            pf.space_before = Pt(12)
            pf.space_after = Pt(6)
            add_inline(p, text, size=12, bold=True)

    def body(self, text):
        p = self.doc.add_paragraph()
        add_inline(p, text)
        return p

    def list_item(self, number, text):
        p = self.doc.add_paragraph()
        pf = p.paragraph_format
        pf.left_indent = Cm(0.9)
        pf.first_line_indent = Cm(-0.9)
        pf.space_after = Pt(4)
        add_inline(p, f"{number}.\t{text}")
        ppr = p._p.get_or_add_pPr()
        tabs = OxmlElement("w:tabs")
        tab = OxmlElement("w:tab")
        _set(tab, val="left", pos=int(Cm(0.9) / 635))
        tabs.append(tab)
        ppr.append(tabs)
        return p

    def reference(self, text):
        p = self.doc.add_paragraph()
        pf = p.paragraph_format
        pf.left_indent = Cm(1.0)
        pf.first_line_indent = Cm(-1.0)
        pf.space_after = Pt(4)
        pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
        add_inline(p, text, size=10.5)
        return p

    def caption(self, text, kind):
        p = self.doc.add_paragraph()
        pf = p.paragraph_format
        pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
        if kind == "table":
            pf.space_before = Pt(12)
            pf.space_after = Pt(4)
            pf.keep_with_next = True
        else:
            pf.space_before = Pt(4)
            pf.space_after = Pt(2)
            pf.keep_with_next = True
        add_inline(p, text, size=10, bold=True)
        return p

    def source(self, text, keep_next=False):
        p = self.doc.add_paragraph()
        pf = p.paragraph_format
        pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf.space_before = Pt(3)
        pf.space_after = Pt(10)
        pf.keep_with_next = keep_next
        add_inline(p, text, size=9, italic=True)
        return p

    def image(self, path):
        with Image.open(path) as im:
            w_px, h_px = im.size
        width = CONTENT_W
        height = width * h_px / w_px
        max_h = CONTENT_H - Cm(2.2)       # sisakan ruang untuk keterangan
        if height > max_h:
            height = max_h
            width = height * w_px / h_px
        p = self.doc.add_paragraph()
        pf = p.paragraph_format
        pf.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pf.space_before = Pt(6)
        pf.space_after = Pt(4)
        pf.keep_together = True
        run = p.add_run()
        run.add_picture(str(path), width=Emu(int(width)), height=Emu(int(height)))
        return p

    def callout(self, label, text, kind):
        fill, bar = (RINGKASAN_FILL, RINGKASAN_BAR) if kind == "ringkasan" else (INSIGHT_FILL, INSIGHT_BAR)
        table = self.doc.add_table(rows=1, cols=1)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.autofit = False
        fixed_layout(table, [CONTENT_W])
        cell = table.cell(0, 0)
        shade(cell, fill)
        cell_margins(cell, top=150, bottom=150, left=240, right=220)
        thin = ("single", "4", fill)
        cell_borders(cell, left=("single", BAR_SIZE, bar), top=thin, bottom=thin, right=thin)
        row_flag(table.rows[0], "cantSplit")
        p = cell.paragraphs[0]
        pf = p.paragraph_format
        pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf.space_before = Pt(0)
        pf.space_after = Pt(0)
        pf.line_spacing = 1.15
        add_inline(p, label, size=10.5, bold=True)
        p.add_run().add_break()
        add_inline(p, text, size=10.5)
        # Jarak sebelum dan sesudah kotak.
        before = self.doc.add_paragraph()
        before.paragraph_format.space_after = Pt(0)
        before.paragraph_format.space_before = Pt(0)
        before.paragraph_format.line_spacing = Pt(4)
        before.paragraph_format.line_spacing_rule = WD_LINE_SPACING.EXACTLY
        table._tbl.addprevious(before._p)
        after = self.doc.add_paragraph()
        after.paragraph_format.space_after = Pt(0)
        after.paragraph_format.space_before = Pt(0)
        after.paragraph_format.line_spacing = Pt(6)
        after.paragraph_format.line_spacing_rule = WD_LINE_SPACING.EXACTLY
        return table

    def table(self, rows):
        header, body = rows[0], rows[1:]
        ncol = len(header)
        table = self.doc.add_table(rows=len(rows), cols=ncol)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.autofit = False
        table_borders(table, TABLE_BORDER, "4")
        size, pad, widths = fit_table(rows, CONTENT_W)
        fixed_layout(table, widths)
        for r, row in enumerate(rows):
            for c in range(ncol):
                cell = table.cell(r, c)
                text = row[c] if c < len(row) else ""
                cell_margins(cell, top=70, bottom=70, left=pad, right=pad)
                p = cell.paragraphs[0]
                pf = p.paragraph_format
                pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
                pf.space_before = Pt(0)
                pf.space_after = Pt(0)
                pf.line_spacing = 1.08
                add_inline(p, text, size=size, bold=(r == 0))
                if r == 0:
                    shade(cell, TABLE_HEAD_FILL)
            row_flag(table.rows[r], "cantSplit")
        row_flag(table.rows[0], "tblHeader")
        return table

    def save(self, path):
        # Bersihkan paragraf kosong terakhir bila ada.
        self.doc.save(str(path))


# ---------------------------------------------------------------- lebar kolom
_FONT_FILES = {
    False: ("/usr/share/fonts/truetype/crosextra/Carlito-Regular.ttf", "Carlito-Regular.ttf"),
    True: ("/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf", "Carlito-Bold.ttf"),
}
_font_cache = {}


def _font(bold, size_pt):
    """Font Carlito (setara metrik Calibri) untuk mengukur lebar kata."""
    key = (bold, round(size_pt, 2))
    if key not in _font_cache:
        from PIL import ImageFont
        path = None
        for cand in _FONT_FILES[bold]:
            if Path(cand).exists():
                path = cand
                break
        if path is None:
            import subprocess
            name = "Carlito:bold" if bold else "Carlito"
            try:
                path = subprocess.run(["fc-match", "-f", "%{file}", name], capture_output=True, text=True).stdout.strip() or None
            except OSError:
                path = None
        _font_cache[key] = ImageFont.truetype(path, int(round(size_pt * 20))) if path else None
    return _font_cache[key]


def _pieces(word):
    """Pengolah kata memutus baris setelah tanda hubung, tanda pisah, atau garis miring."""
    return [x for x in re.split(r"(?<=[-\u2013\u2014/])", word) if x]


def min_column_widths(rows, size_pt, pad_twip):
    """Lebar minimum tiap kolom (EMU) agar tidak ada kata yang terpotong di tengah."""
    ncol = len(rows[0])
    out = []
    for c in range(ncol):
        widest = 0.0
        for r, row in enumerate(rows):
            text = re.sub(r"[*_]", "", row[c]) if c < len(row) else ""
            f = _font(r == 0, size_pt)
            for w in text.split():
                for piece in _pieces(w):
                    if f is not None:
                        widest = max(widest, f.getlength(piece) / 20)   # pt
                    else:
                        widest = max(widest, len(piece) * size_pt * 0.55)
        # margin kiri+kanan, sedikit ruang aman (4%), dan toleransi pembulatan.
        pt = widest * 1.04 + 2 * pad_twip / 20 + 1.5
        out.append(Pt(pt))
    return out


def fit_table(rows, total):
    """Pilih ukuran huruf dan margin sel tabel, lalu hitung lebar kolom.

    Lebar kolom mengikuti bobot isi, tetapi tidak boleh lebih sempit daripada
    kata terpanjang pada kolom itu. Bila jumlah lebar minimum melebihi lebar
    area konten, ukuran huruf (lalu margin sel) dikecilkan bertahap.
    """
    base = column_widths(rows, total)
    for size, pad in ((9.5, 100), (9, 100), (8.5, 100), (8.5, 60), (8, 60), (7.5, 60), (7, 50)):
        mins = min_column_widths(rows, size, pad)
        if sum(mins) <= total:
            widths = list(base)
            for _ in range(len(widths) + 1):
                short = [i for i, w in enumerate(widths) if w < mins[i]]
                if not short:
                    break
                deficit = sum(mins[i] - widths[i] for i in short)
                for i in short:
                    widths[i] = mins[i]
                donors = [i for i in range(len(widths)) if i not in short and widths[i] > mins[i]]
                surplus = sum(widths[i] - mins[i] for i in donors)
                if not donors or surplus <= 0:
                    break
                for i in donors:
                    widths[i] -= deficit * (widths[i] - mins[i]) / surplus
            return size, pad, widths
    return 7, 50, [total * m / sum(mins) for m in mins]


def column_widths(rows, total):
    ncol = len(rows[0])
    weights = []
    for c in range(ncol):
        vals = [re.sub(r"[*_]", "", r[c]) if c < len(r) else "" for r in rows]
        longest = max(len(v) for v in vals)
        avg = sum(len(v) for v in vals) / max(1, len(vals))
        longest_word = max((len(w) for v in vals for w in v.split()), default=1)
        w = 0.55 * (longest ** 0.6) + 0.45 * (avg ** 0.6)
        weights.append(max(w, longest_word ** 0.6, 2.2))
    s = sum(weights)
    widths = [total * w / s for w in weights]
    # Lebar minimum kolom 1,3 cm; ambil kekurangannya dari kolom terlebar.
    min_w = Cm(1.3)
    for _ in range(ncol):
        for i, w in enumerate(widths):
            if w < min_w:
                deficit = min_w - w
                widths[i] = min_w
                j = max(range(ncol), key=lambda k: widths[k])
                widths[j] -= deficit
    return widths


# ---------------------------------------------------------------- parser
IMG = re.compile(r"^!\[(.*?)\]\((.*?)\)\s*$")
CALLOUT = re.compile(r"^>\s*\*\*\[(RINGKASAN[^\]]*|INSIGHT[^\]]*)\]\*\*\s*(.*)$")
NUM = re.compile(r"^(\d+)\.\s+(.*)$")
REF = re.compile(r"^\[\d+\]\s+")


def split_row(line):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [c.strip() for c in line.split("|")]


def is_sep(line):
    return bool(re.match(r"^\|?\s*:?-{3,}", line.strip()))


def render(md_path: Path, out_path: Path, header_text: str):
    lines = md_path.read_text(encoding="utf-8").splitlines()
    r = Renderer(header_text)
    i = 0
    in_refs = False
    stats = {"ringkasan": 0, "insight": 0, "tabel": 0, "gambar": 0}
    while i < len(lines):
        line = lines[i].rstrip()
        s = line.strip()
        if not s:
            i += 1
            continue
        if s.startswith("## "):
            r.chapter_title(s[3:].strip())
        elif s.startswith("##### "):
            r.heading(s[6:].strip(), 5)
        elif s.startswith("#### "):
            r.heading(s[5:].strip(), 4)
        elif s.startswith("### "):
            title = s[4:].strip()
            in_refs = title.lower().startswith("daftar rujukan") or title.lower().startswith("daftar pustaka")
            r.heading(title, 3)
        elif s.startswith("# "):
            r.chapter_title(s[2:].strip())
        elif (m := IMG.match(s)):
            path = Path(m.group(2))
            if not path.is_absolute():
                path = md_path.parent / path
            r.image(path)
            stats["gambar"] += 1
        elif (m := CALLOUT.match(s)):
            label, text = m.group(1).strip(), m.group(2).strip()
            kind = "ringkasan" if label.upper().startswith("RINGKASAN") else "insight"
            # Gabungkan baris lanjutan kutipan bila ada.
            while i + 1 < len(lines) and lines[i + 1].startswith(">"):
                i += 1
                text += " " + lines[i].lstrip("> ").strip()
            r.callout(label, text, kind)
            stats[kind] += 1
        elif s.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                if not is_sep(lines[i]):
                    rows.append(split_row(lines[i]))
                i += 1
            r.table(rows)
            stats["tabel"] += 1
            continue
        elif (m := re.match(r"^\*\*(Tabel \d+\.\d+[^*]*)\*\*$", s)):
            r.caption(m.group(1), "table")
        elif (m := re.match(r"^\*\*(Gambar \d+\.\d+[^*]*)\*\*$", s)):
            r.caption(m.group(1), "figure")
        elif s.startswith("Sumber:") or re.match(r"^\*Sumber:.*\*$", s):
            r.source(s.strip("*") if s.startswith("*") else s)
        elif (m := NUM.match(s)):
            r.list_item(m.group(1), m.group(2))
        elif in_refs and REF.match(s):
            r.reference(s)
        else:
            r.body(s)
        i += 1
    r.save(out_path)
    return stats


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("markdown")
    ap.add_argument("docx")
    ap.add_argument("--header", default=DEFAULT_HEADER)
    a = ap.parse_args()
    stats = render(Path(a.markdown), Path(a.docx), a.header)
    print("tersimpan", a.docx, stats)


if __name__ == "__main__":
    sys.exit(main())
