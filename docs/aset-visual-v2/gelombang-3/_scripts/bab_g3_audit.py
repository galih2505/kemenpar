#!/usr/bin/env python3
"""Audit otomatis seluruh visual Gelombang 3."""
import os, re, glob, json, csv, sys, subprocess, tempfile, html
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from PIL import Image

D = "/workspace/aset-visual-v2/gelombang-3"
NS = "{http://www.w3.org/2000/svg}"
CODES = [1, 2, 3, 58, 59, 60, 61, 62, 63, 64, 65]

RULES = {
    "nada imperatif": r"\b\w*(?:wajib|harus|utamakan|dorong|alihkan|pengalihan|kemas|lengkapi|sajikan|fokuskan)\w*\b",
    "istilah saran": r"\b(?:tidak\s+)?(?:di)?sarankan\b|\bmenyarankan\b",
    "istilah usul": r"\b\w*usul\w*\b",
    "metafora": r"\b\w*(?:gerbang|jembatan)\w*\b",
    "istilah baku": r"gastronomi\w*|perancis",
    "status tertunda": r"\bpending\b|\bdata\s+pending\b",
    "label naratif": r"\bhasil yang dipantau\b|(?:^|[\n>])\s*dari\s+[^.\n]{1,60}?\s+menuju\b",
    "judul bertele-tele": r"alasan perlunya|pihak yang dapat diajak|yang dapat dipertimbangkan",
    "rujukan internal": r"\bteable\b|\bTFF\b|\bAN-B[23]\b|\bDT-(?:IDN|MSG)\b|klasifikasi_\w+|\b\w+_v[123]\b|/workspace|\bdatabase\b|basis data internal",
    "emoji": r"[\U0001F300-\U0001FAFF\u2600-\u27BF]",
}
# Judul dan kolom diperiksa lebih ketat terhadap frasa bertele-tele.
HEADING = re.compile(r"\b(?:yang dapat|yang perlu|alasan perlunya|pihak yang|dipertimbangkan|disarankan)\b", re.I)
INTERNAL_SOURCE = re.compile(r"teable|database|\.csv|\.json|/workspace|AN-B|DT-IDN|laporan strategi pemasaran pariwisata indonesia|laporan versi [12]|dokumen ini", re.I)

findings = []
def add(file, kind, detail):
    findings.append((os.path.basename(file), kind, str(detail)))

def read(p):
    with open(p, encoding="utf-8-sig") as f:
        return f.read()

def check_text(p, s):
    for name, pat in RULES.items():
        for m in re.finditer(pat, s, re.I | re.M):
            add(p, name, m.group(0))

svgs = sorted(glob.glob(os.path.join(D, "V-*.svg")))
for c in CODES:
    found = glob.glob(os.path.join(D, f"V-{c:02d}_*.svg"))
    expected = 2 if c == 1 else 1
    if len(found) != expected:
        add(D, "inventaris", f"V-{c:02d}: {len(found)} berkas, seharusnya {expected}")
for p in svgs:
    m = re.match(r"V-(\d+)_", os.path.basename(p))
    if not m or int(m.group(1)) not in CODES:
        add(p, "inventaris", "visual di luar cakupan")

manifest_path = os.path.join(D, "MANIFEST.md")
notes_path = os.path.join(D, "CATATAN_TEKS_PENDAMPING_G3.md")
for p in [manifest_path, notes_path]:
    if not os.path.exists(p):
        add(p, "berkas", "tidak ditemukan")
manifest = read(manifest_path) if os.path.exists(manifest_path) else ""
notes = read(notes_path) if os.path.exists(notes_path) else ""
for p, s in [(manifest_path, manifest), (notes_path, notes)]:
    check_text(p, s)

def browser_geometry(p):
    svg = read(p)
    root = ET.fromstring(svg)
    W, H = float(root.get("width")), float(root.get("height"))
    meta = root.find(NS + "metadata")
    containers = json.loads(meta.text)["containers"] if meta is not None and meta.text else []
    doc = """<!DOCTYPE html><html><head><meta charset="utf-8"><style>*{margin:0;padding:0}</style></head><body>""" + svg + """<pre id="result"></pre><script>
const W=""" + str(W) + """, H=""" + str(H) + """;
const containers=""" + json.dumps(containers) + """;
const boxes=[...document.querySelectorAll('svg text')].map(e=>{const b=e.getBoundingClientRect();return {text:e.textContent,x:b.x,y:b.y,w:b.width,h:b.height}});
const issues=[];
for(let i=0;i<boxes.length;i++){
 const a=boxes[i];
 if(a.x<40||a.y<20||a.x+a.w>W-40||a.y+a.h>H-15) issues.push(['margin',a.text]);
 for(let j=i+1;j<boxes.length;j++){
  const b=boxes[j];
  const dx=Math.min(a.x+a.w,b.x+b.w)-Math.max(a.x,b.x);
  const dy=Math.min(a.y+a.h,b.y+b.h)-Math.max(a.y,b.y);
  if(dx>2&&dy>3) issues.push(['overlap',a.text,b.text]);
 }
}
for(const c of containers){
 const [x,y,w,h]=c.box;
 if(x<0||y<0||x+w>W+1||y+h>H+1) issues.push(['container outside',c.box]);
 for(let i=c.text[0];i<c.text[1];i++){
  const a=boxes[i];
  if(!a){issues.push(['missing text',i]);continue;}
  if(a.x<x+3||a.x+a.w>x+w-3||a.y<y-2||a.y+a.h>y+h+3) issues.push(['container overflow',a.text]);
 }
}
document.getElementById('result').textContent=JSON.stringify(issues);
</script></body></html>"""
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
        f.write(doc)
        tmp = f.name
    try:
        res = subprocess.run(
            ["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--disable-dev-shm-usage",
             f"--window-size={int(W)+10},{int(H)+10}", "--dump-dom", "file://" + tmp],
            capture_output=True, text=True, check=True, timeout=40)
        m = re.search(r'<pre id="result">(.*?)</pre>', res.stdout, re.S)
        if not m:
            return p, [["browser", "hasil pemeriksaan tidak ditemukan"]]
        return p, json.loads(html.unescape(m.group(1)))
    except Exception as e:
        return p, [["browser", str(e)]]
    finally:
        os.remove(tmp)

for p in svgs:
    slug = p[:-4]
    base = os.path.basename(slug)
    code = base[:4]
    root = ET.parse(p).getroot()
    texts = list(root.iter(NS + "text"))
    values = ["".join(t.itertext()) for t in texts]
    check_text(p, "\n".join(values))

    for ext in [".svg", ".png", ".jpg", ".csv", ".md"]:
        if not os.path.exists(slug + ext):
            add(p, "berkas", "tidak ditemukan " + ext)
    if base not in manifest:
        add(p, "manifes", "tidak tercantum")
    if not re.search(r"^## " + code + r"\b", notes, re.M):
        add(p, "catatan pendamping", "tidak tercantum")

    if not texts:
        add(p, "judul", "tidak ada teks")
        continue
    title_count = 2 if code == "V-01" else 1
    for t in texts[:title_count]:
        if t.get("fill", "").upper() != "#000000":
            add(p, "judul", "warna judul bukan hitam")
    if code != "V-01":
        if float(texts[0].get("y", "0")) != 58:
            add(p, "judul", "posisi judul tidak sesuai")
        for t, v in zip(texts[1:], values[1:]):
            if float(t.get("y", "100")) < 100:
                add(p, "subjudul/kicker", v)
    for h in [" ".join(values[:title_count])]:
        if HEADING.search(h):
            add(p, "judul bertele-tele", h)

    bg = next((el for el in list(root) if el.tag == NS + "rect"), None)
    if bg is None or bg.get("fill", "").upper() != "#FFFFFF":
        add(p, "latar", "bukan putih")
    if list(root.iter(NS + "linearGradient")) or list(root.iter(NS + "radialGradient")):
        add(p, "desain", "gradasi")

    source_idx = [i for i, v in enumerate(values) if v.startswith("Sumber:")]
    if not source_idx:
        add(p, "sumber", "sumber tidak ditemukan")
    else:
        si = source_idx[0]
        source = " ".join(values[si:])
        if INTERNAL_SOURCE.search(source):
            add(p, "sumber", source)
        footer_y = float(texts[si].get("y"))
        note_idx = [i for i, v in enumerate(values) if v.startswith("Catatan:")]
        if note_idx:
            footer_y = min(footer_y, float(texts[note_idx[0]].get("y")))
        start_footer = note_idx[0] if note_idx else si
        for t, v in zip(texts[:start_footer], values[:start_footer]):
            if float(t.get("y", "0")) >= footer_y - 20:
                add(p, "footer", v)

    for t in texts:
        # Foreign terms must be italicized.
        if t.text and re.search(r"\bfunnel\b|\bV-Model\b|\bfamtrip\b", t.text, re.I):
            add(p, "huruf miring", "".join(t.itertext()))
        for child in t:
            if child.tail and re.search(r"\bfunnel\b|\bV-Model\b|\bfamtrip\b", child.tail, re.I):
                add(p, "huruf miring", "".join(t.itertext()))

    dims = {}
    for ext in [".png", ".jpg"]:
        fp = slug + ext
        if not os.path.exists(fp):
            continue
        with Image.open(fp) as im:
            dims[ext] = im.size
            dpi = im.info.get("dpi", (0, 0))
            if im.size[0] != 3600:
                add(fp, "resolusi", im.size)
            expected_h = float(root.get("height")) * 3600 / float(root.get("width"))
            if abs(im.size[1] - expected_h) > 3:
                add(fp, "rasio", (im.size, expected_h))
            if abs(float(dpi[0]) - 300) > 1:
                add(fp, "DPI", dpi)
            rgb = im.convert("RGB")
            if rgb.getpixel((5, 5)) != (255, 255, 255):
                add(fp, "latar", rgb.getpixel((5, 5)))
    if len(dims) == 2 and dims[".png"] != dims[".jpg"]:
        add(p, "format", "dimensi PNG dan JPG berbeda")

    cp, mp = slug + ".csv", slug + ".md"
    if os.path.exists(cp):
        check_text(cp, read(cp))
        with open(cp, encoding="utf-8-sig") as f:
            rows = list(csv.reader(f))
        if len(rows) < 2:
            add(cp, "CSV", "kosong")
        else:
            for h in rows[0]:
                if HEADING.search(h):
                    add(cp, "judul kolom", h)
            for i, row in enumerate(rows[1:], 2):
                if len(row) != len(rows[0]):
                    add(cp, "CSV", f"jumlah kolom baris {i}")
    if os.path.exists(mp):
        s = read(mp)
        check_text(mp, s)
        lines = s.splitlines()
        for i, line in enumerate(lines):
            if line.startswith("#") or (line.startswith("|") and i + 1 < len(lines) and re.match(r"^\|\s*---", lines[i + 1])):
                if HEADING.search(line):
                    add(mp, "judul kolom", line)

with ThreadPoolExecutor(max_workers=1) as ex:
    for p, issues in ex.map(browser_geometry, svgs):
        for issue in issues:
            add(p, "geometri", issue)

# Pemeriksaan konsistensi data utama.
def csvdata(code):
    paths = glob.glob(os.path.join(D, f"V-{code:02d}_*.csv"))
    with open(paths[0], encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

try:
    if "13.886.678" not in read(glob.glob(os.path.join(D, "V-60_*.csv"))[0]):
        add(D, "data", "nilai dasar 2024 tidak ditemukan pada V-60")
    adj = csvdata(64)
    counts = {}
    for r in adj:
        counts[r["Opsi Status"]] = counts.get(r["Opsi Status"], 0) + 1
    if len(adj) != 63 or counts != {"Diterima": 6, "Diterima bersyarat": 39, "Ditunda": 1, "Ditolak": 17}:
        add(D, "data", counts)
    fin = csvdata(65)
    for cur in ["IDR", "USD"]:
        detail = sum(float(r["Jumlah"]) for r in fin if r["Mata Uang"] == cur and r["No."])
        total = sum(float(r["Jumlah"]) for r in fin if r["Mata Uang"] == cur and not r["No."])
        if abs(detail - total) > 0.001:
            add(D, "data", f"jumlah keuangan {cur}: {detail} != {total}")
    summary = read(glob.glob(os.path.join(D, "V-62_*.csv"))[0])
    for country in ["Malaysia", "Singapura", "Australia", "Tiongkok", "India", "Jepang", "Korea Selatan", "Inggris", "Jerman", "Belanda", "Prancis", "Amerika Serikat", "Arab Saudi", "Uni Emirat Arab", "Rusia"]:
        if country not in summary:
            add(D, "data", "V-62 tidak memuat " + country)
except Exception as e:
    add(D, "data", repr(e))

for f in findings:
    print("TEMUAN", *f, sep=" | ")
print(f"Audit Gelombang 3: {len(CODES)} visual, {len(svgs)} berkas SVG; {len(findings)} temuan.")
sys.exit(1 if findings else 0)
