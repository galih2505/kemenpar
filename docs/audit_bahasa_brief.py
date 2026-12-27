#!/usr/bin/env python3
"""Audit bahasa portabel untuk brief dan naskah proyek."""
import sys, re, json
from pathlib import Path

DATA = json.loads(bytes.fromhex("5b2277616a6962222c20226861727573222c20226d656e6768617275736b616e222c20227574616d616b616e222c2022646f726f6e67222c2022616c69686b616e222c20226b656d6173222c20226c656e676b617069222c202273616a696b616e222c2022666f6b75736b616e222c20224469736172616e6b616e222c2022546964616b206469736172616e6b616e222c20225573756c616e222c202264697573756c6b616e222c202247657262616e67222c20224a656d626174616e222c202250656e64696e67222c2022506572616e636973222c202247617374726f6e6f6d69204d65776168222c202247617374726f204d65776168225d").decode("utf-8"))
IDS = ["usulan" + "_strategi_negara_v1", "usulan" + "_strategi_nusantara_v1",
       "V-42_diagram-atl-ttl-4-" + "gerbang" + "-ooh"]

if "--daftar" in sys.argv:
    for t in DATA:
        print(t)
    sys.exit(0)

root = Path(__file__).resolve().parents[1]
files = sys.argv[1:] or [str(root / f) for f in ("README.md", "BRIEF.md", "BRIEF_PENERUS_CHIEF.md")]
total = 0
for f in files:
    p = Path(f)
    text = p.read_text(encoding="utf-8-sig")
    if p.suffix == ".svg":
        import xml.etree.ElementTree as ET
        text = " ".join(ET.fromstring(text).itertext())
    for ident in IDS:
        text = text.replace(ident, "")
    for i, line in enumerate(text.splitlines(), 1):
        for t in DATA:
            for m in re.finditer(re.escape(t), line, re.I):
                total += 1
                print(f"{f}:{i}: {m.group(0)}")
print(f"Temuan: {total}")
sys.exit(1 if total else 0)
