# -*- coding: utf-8 -*-
"""Audit hitungan, bahasa, dan konsistensi matriks 63 butir."""
import re, csv, json, sys, zipfile
from collections import Counter
from pathlib import Path
import docx

sys.path.insert(0, "/workspace/ajudikasi-cek")
import pembaruan_28des2026 as P

BASE = sys.argv[1] if len(sys.argv) > 1 else "/workspace/ajudikasi-cek/matriks_ajudikasi_gabungan_63_item"
PATTERN = re.compile(
    r"\w*(?:usul|sarankan|gerbang|jembatan|perancis|wajib|harus|kewajiban|"
    r"utamakan|mengutamakan|pengutamaan|dorong|mendorong|dorongan|alihkan|mengalihkan|"
    r"kemas|lengkapi|melengkapi|sajikan|menyajikan|fokuskan|memfokuskan|pending)\w*"
    r"|gastronomi\s+mewah|gastro\s+mewah", re.I)

problems, report = [], []
def check(ok, msg):
    report.append(("OK   " if ok else "GAGAL ") + msg)
    if not ok:
        problems.append(msg)

def hits(text):
    return [text[max(0, m.start()-30):m.end()+30].replace("\n", " ") for m in PATTERN.finditer(text)]

items = json.load(open("/workspace/ajudikasi-cek/_items63.json", encoding="utf-8"))
md = Path(BASE + ".md").read_text(encoding="utf-8")
with open(BASE + ".csv", encoding="utf-8-sig") as f:
    reader = csv.DictReader(f)
    csv_headers = reader.fieldnames
    rows = list(reader)

md_rows = []
md_headers = []
for line in md.splitlines():
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if line.startswith("| No. | Rekomendasi |"):
        md_headers.append(cells)
    if re.match(r"^\| R\d\d( ✚)? \|", line) and len(cells) == 9:
        md_rows.append(cells)

d = docx.Document(BASE + ".docx")
doc_rows = []
for row in d.tables[1].rows:
    seen, cells = [], []
    for c in row.cells:
        if c._tc not in seen:
            seen.append(c._tc)
            cells.append(c.text.strip())
    if len(cells) == 9 and re.fullmatch(r"R\d\d", cells[0]):
        doc_rows.append(cells)

ids = [f"R{i:02d}" for i in range(1, 64)]
check([r[0].replace(" ✚", "") for r in md_rows] == ids, f"MD: {len(md_rows)} baris R01–R63")
check([r["No."] for r in rows] == ids, f"CSV: {len(rows)} baris R01–R63")
check([r[0] for r in doc_rows] == ids, f"DOCX: {len(doc_rows)} baris R01–R63")

for label, vals in [
    ("MD", [r[7] for r in md_rows]),
    ("CSV", [r["Opsi Status"] for r in rows]),
    ("DOCX", [r[7] for r in doc_rows]),
]:
    c = Counter(vals)
    check([c[s] for s in P.STATUSES] == P.EXPECTED and sum(c.values()) == 63,
          f"{label} status: " + ", ".join(f"{s} {c[s]}" for s in P.STATUSES) + f", jumlah {sum(c.values())}")

same = len(md_rows) == len(rows) == len(doc_rows) == 63
if same:
    for i, x in enumerate(items):
        dots = ["●" if s else "" for s in x["src"]]
        expected = [x["no"], x["rek"], *dots, x["nilai"], x["status"], x["rujukan"]]
        m = [md_rows[i][0].replace(" ✚", "")] + md_rows[i][1:]
        c = [rows[i][h] for h in ["No.", "Rekomendasi", "Menpar Apr 2025", "MarkPlus Sep 2025", "Dentsu 2026",
                                  "Pivot Jul 2026", "Penilaian dan Alasan", "Opsi Status", P.REF_HEADER]]
        if not (m == c == doc_rows[i] == expected):
            same = False
            problems.append("Perbedaan isi " + x["no"])
check(same, "Seluruh isi MD, CSV, DOCX, dan JSON konsisten")
check(all(x.get("rujukan", "").startswith("Bab ") for x in items), "Rujukan bab tersedia untuk 63 butir")
check(len(md_headers) == 7 and all(h[-1] == P.REF_HEADER for h in md_headers)
      and P.REF_HEADER in csv_headers and d.tables[1].rows[0].cells[-1].text.strip() == P.REF_HEADER,
      "Judul kolom Rujukan Bab / Subbab tersedia di tiga format")

cards = [c.text.strip().split("\n")[0].strip() for c in d.tables[0].rows[0].cells]
check(cards == ["63"] + [str(v) for v in P.EXPECTED], f"Kartu DOCX: {cards}")
card = re.search(r"\| 63 \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|", md)
check(bool(card) and [int(v) for v in card.groups()] == P.EXPECTED, "Kartu MD sesuai")

z = zipfile.ZipFile(BASE + ".docx")
parts = []
for name in z.namelist():
    if name.startswith("word/") and name.endswith(".xml") or name == "docProps/core.xml":
        import xml.etree.ElementTree as ET
        root = ET.fromstring(z.read(name))
        parts.append("\n".join("".join(p.itertext()) for p in root.iter("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}p"))
                     if name.startswith("word/") else " ".join(root.itertext()))
xml_text = "\n".join(parts)

for label, text in [("MD", md), ("CSV", Path(BASE + ".csv").read_text(encoding="utf-8-sig")), ("DOCX", xml_text)]:
    h = hits(text)
    check(not h, f"{label} temuan kata terlarang: {len(h)}")
    problems.extend(h)

for token in ["26 Desember 2026", "V-38a", "Usulan status"]:
    check(token not in md and token not in xml_text, f"Tidak ada sisa '{token}'")

by = {x["no"]: x for x in items}
expected_status = {
 "R01":"Diterima","R02":"Ditolak","R09":"Ditolak","R10":"Ditolak","R12":"Ditunda","R14":"Diterima bersyarat",
 "R19":"Diterima bersyarat","R31":"Diterima bersyarat","R36":"Ditolak","R41":"Diterima bersyarat",
 "R43":"Diterima bersyarat","R52":"Ditolak","R53":"Diterima bersyarat","R54":"Ditolak","R55":"Ditolak",
 "R57":"Diterima bersyarat","R60":"Diterima bersyarat","R62":"Diterima bersyarat","R63":"Diterima bersyarat"}
check(all(by[k]["status"] == v for k, v in expected_status.items()), "Status sesuai keputusan final")

comp = P.comparison(items)
diff = [k for k in P.K if not k[4]]
check(len(comp) == 26 and sum(r[4] == "Selaras" for r in comp) == 21
      and [k[0] for k in diff] == [2, 3, 11, 12, 13], "Perbandingan Kemenpar: 21 dari 26 selaras, 5 berbeda")

for label, text in [("MD", md), ("DOCX", xml_text)]:
    check(all(p in text for p in P.intro(items)), f"{label}: pengantar Bab V dan catatan rujukan tersedia")
    check(all(all(c in text for c in r) for r in comp), f"{label}: tabel perbandingan Kemenpar tersedia")
    check(all(all(c in text for c in r) for r in P.section_summary(items)), f"{label}: ringkasan per bagian tersedia")

sec = d.sections[0]
check(sec.page_width > sec.page_height, "DOCX berorientasi lanskap")
print("\n".join(report))
print("MASALAH:", problems if problems else "tidak ada")
sys.exit(1 if problems else 0)
