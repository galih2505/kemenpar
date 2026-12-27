#!/usr/bin/env python3
import os,re,glob,json,csv,sys,subprocess,tempfile,html
import xml.etree.ElementTree as ET
from PIL import Image

D="/workspace/aset-visual-v2/gelombang-2"
cfg=json.load(open("/workspace/aset-visual-v2/gelombang-1/_arsip/pola-audit.json",encoding="utf-8"))
cfg["tambahan"]=bytes.fromhex("414e2d42327c6b656d5f6261697c5c625446465c62").decode()
cfg["nada_imbuhan"]=bytes.fromhex('5c625c772a283f3a77616a69627c68617275737c7574616d616b616e7c646f726f6e677c6d656e646f726f6e677c6469646f726f6e677c646f726f6e67616e7c6b656d61737c6d656e67656d61737c64696b656d61737c6b656d6173616e7c6c656e676b6170697c6d656c656e676b6170697c64696c656e676b6170697c73616a696b616e7c73616a697c666f6b75736b616e7c6d656d666f6b75736b616e7c6469666f6b75736b616e7c616c69686b616e7c6d656e67616c69686b616e7c6469616c69686b616e295c772a5c62').decode()
cfg["internal_bab3"]=bytes.fromhex('414e2d425b32335d7c44542d49444e7c4454572d5c642b7c6b6c61736966696b6173695f7c5f765b31325d5c627c746561626c657c5c625446465c62').decode()
files=[]
for folder in [D,os.path.join(D,"_scripts")]:
 for p in sorted(glob.glob(os.path.join(folder,"*"))):
  if not os.path.isfile(p):continue
  b=os.path.basename(p)
  if os.path.splitext(p)[1] not in [".svg",".py",".csv",".md"]:continue
  if folder==D and (b.startswith("V-") or b=="MANIFEST.md"):files.append(p)
  elif folder!=D and b.startswith(("bab2_","bab3_")):files.append(p)

total=0
for p in files:
 s=open(p,encoding="utf-8-sig").read()
 for name,pat in cfg.items():
  hits=re.findall(pat,s,re.I)
  if hits:
   total+=len(hits);print("TEXT",os.path.relpath(p,D),name,hits)
print("Text audit:",len(files),"files;",total,"matches")
# Aturan global 27 Des 2026: istilah metafora dan label setengah kalimat tidak digunakan.
istilah_terlarang={
 'jembatan':bytes.fromhex('6a656d626174616e').decode(),
 'hasil yang dipantau':bytes.fromhex('686173696c5c732b79616e675c732b646970616e746175').decode(),
 'gerbang kelayakan':bytes.fromhex('67657262616e675c732b6b656c6179616b616e').decode(),
 '4 gerbang':bytes.fromhex('5c62345c732b67657262616e67').decode(),
 'empat gerbang':bytes.fromhex('656d7061745c732b67657262616e67').decode(),
 'gerbang 1-4':bytes.fromhex('67657262616e675c732a5b312d345d5c62').decode(),
 'gerbang seleksi':bytes.fromhex('67657262616e675c732b73656c656b7369').decode(),
 'usulan/diusulkan':bytes.fromhex('5c772a7573756c616e5c772a7c5c772a64697573756c6b616e5c772a').decode(),
 "subjudul naratif 'Dari ... menuju'":bytes.fromhex('283f3a5e7c5b3e7c5c225d5c732a7c5b412d445d5c2e5c732b29446172695c732b5b5e2e3b7c3c3e5d7b312c36307d3f5c732b6d656e756a755c62').decode(),
}
istilah_files=[q for q in files if os.path.basename(q)!="bab2_audit.py"]
for folder in ["/workspace/aset-visual-v2/gelombang-1","/workspace/aset-visual-v2/gelombang-1/_scripts"]:
 for q in sorted(glob.glob(os.path.join(folder,"*"))):
  if os.path.isfile(q) and os.path.splitext(q)[1] in [".svg",".py",".csv",".md"]:istilah_files.append(q)
istilah_total=0
for p in istilah_files:
 s=open(p,encoding="utf-8-sig").read()
 if p.endswith(".svg"):
  # gabungkan teks SVG per elemen agar subjudul yang terpecah tetap terbaca utuh
  s=s+"\n"+"\n".join(re.sub(r"<[^>]+>","",m) for m in re.findall(r"<text[^>]*>(.*?)</text>",s,re.S))
 for name,pat in istilah_terlarang.items():
  hits=re.findall(pat,s,re.I|re.M)
  if hits:
   istilah_total+=len(hits);print("ISTILAH",os.path.relpath(p,"/workspace/aset-visual-v2"),name,hits)
print("Pemeriksaan istilah global:",len(istilah_files),"files;",istilah_total,"matches")
total+=istilah_total

geo=0
for p in sorted(glob.glob(os.path.join(D,"V-*.svg"))):
 slug=p[:-4]
 svg=open(p,encoding="utf-8").read()
 root=ET.fromstring(svg);W=float(root.get("width"));H=float(root.get("height"))
 texts=list(root.iter("{http://www.w3.org/2000/svg}text"))
 issues=[]
 if texts[0].get("fill")!="#000000":issues.append("title color")
 if not any("".join(t.itertext()).startswith("Sumber:") for t in texts):issues.append("missing source")
 for ext in [".png",".jpg",".csv"]:
  if not os.path.exists(slug+ext):issues.append("missing "+ext)
 for ext in [".png",".jpg"]:
  im=Image.open(slug+ext)
  dpi=im.info.get("dpi",(0,0))
  if abs(dpi[0]-300)>1 or im.size[0]!=3600:issues.append(("format",ext,im.size,dpi))
 with open(slug+".csv",encoding="utf-8-sig") as f:
  if not list(csv.DictReader(f)):issues.append("empty csv")
 doc='''<!DOCTYPE html><html><head><meta charset="utf-8"><style>*{margin:0;padding:0}</style></head><body>'''+svg+'''<pre id="result"></pre><script>
 const boxes=[...document.querySelectorAll('svg text')].map(e=>{const b=e.getBoundingClientRect();return {text:e.textContent,x:b.x,y:b.y,w:b.width,h:b.height}});
 const issues=[];
 for(let i=0;i<boxes.length;i++){const a=boxes[i];
 if(a.x<0||a.y<0||a.x+a.w>'''+str(W)+'''||a.y+a.h>'''+str(H)+''')issues.push(['outside',a.text]);
 for(let j=i+1;j<boxes.length;j++){const b=boxes[j];
 const dx=Math.min(a.x+a.w,b.x+b.w)-Math.max(a.x,b.x);
 const dy=Math.min(a.y+a.h,b.y+b.h)-Math.max(a.y,b.y);
 if(dx>2&&dy>3)issues.push(['overlap',a.text,b.text]);}}
 document.getElementById('result').textContent=JSON.stringify(issues);
 </script></body></html>'''
 with tempfile.NamedTemporaryFile("w",suffix=".html",delete=False,encoding="utf-8") as f:
  f.write(doc);tmp=f.name
 try:
  res=subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--disable-dev-shm-usage",f"--window-size={int(W)+10},{int(H)+10}","--dump-dom","file://"+tmp],capture_output=True,text=True,check=True,timeout=40)
 finally:os.remove(tmp)
 m=re.search(r'<pre id="result">(.*?)</pre>',res.stdout,re.S)
 issues+=json.loads(html.unescape(m.group(1)))
 geo+=len(issues)
 print(os.path.basename(slug),issues)
# Pemeriksaan tambahan Gelombang 2B
extra_issues=0
codes2b=[18,20,21,22,24,25,28,29,31,33,34,35,36,37,38]
for c in codes2b:
 found=glob.glob(os.path.join(D,f"V-{c}_*.svg"))
 if len(found)!=1:
  extra_issues+=1;print("MISSING",c,found);continue
 slug=found[0][:-4]
 root=ET.parse(found[0]).getroot()
 texts=list(root.iter("{http://www.w3.org/2000/svg}text"))
 title="".join(texts[0].itertext())
 issues=[]
 if float(texts[0].get("y"))!=58 or texts[0].get("fill")!="#000000":issues.append("title position/color")
 if c in [21,31,34] and not os.path.exists(slug+".md"):issues.append("missing md")
 manifest=open(os.path.join(D,"MANIFEST.md"),encoding="utf-8").read()
 if os.path.basename(slug) not in manifest:issues.append("missing manifest")
 for t in texts:
  tx="".join(t.itertext())
  if tx.startswith("Sumber:") and re.search(bytes.fromhex('746561626c657c64617461626173657c5c2e6373767c5c2e6a736f6e7c2f776f726b73706163657c414e2d427c44542d49444e').decode(),tx,re.I):issues.append("internal source")
  if t is not texts[0] and float(t.get("y","100"))<100:issues.append(("text above content",tx))
 bg=list(root)[1]
 if bg.tag.split("}")[-1]!="rect" or bg.get("fill")!="#FFFFFF":issues.append("background")
 extra_issues+=len(issues)
 if issues:print("EXTRA",c,issues)

def readcsv(p):
 with open(p,encoding="utf-8-sig") as f:return list(csv.DictReader(f))
ref={r["nama_destinasi"]:r for r in readcsv("/workspace/aset-visual-v2/gelombang-1/V-27_spektrum-kesiapan-destinasi.csv")[:13]}
for c,nk,lk,sk in [(28,"destinasi","tingkat_kesiapan","skor_total"),(29,"destinasi","tingkat_kesiapan","skor_total_4a"),(31,"destinasi","tingkat_kesiapan","skor_4a")]:
 rows=readcsv(glob.glob(os.path.join(D,f"V-{c}_*.csv"))[0])[:13]
 if [r[nk] for r in rows]!=list(ref):
  extra_issues+=1;print("DEST ORDER",c)
 for r in rows:
  q=ref.get(r[nk])
  if not q or r[lk]!=q["status_klasifikasi"] or float(r[sk])!=float(q["skor_4a"]):
   extra_issues+=1;print("DEST MISMATCH",c,r[nk])
print("Gelombang 2B additional issues:",extra_issues)
geo+=extra_issues
# Pemeriksaan menyeluruh Gelombang 2 (2A, 2B, 2C)
all_codes=[4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,24,25,28,29,31,33,34,35,36,37,38,40,42,43,44,45,46,47,48,49,50,52,53,56,57]
all_issues=0
def add_issue(*args):
 global all_issues
 all_issues+=1
 print("ALL",*args)
manifest=open(os.path.join(D,"MANIFEST.md"),encoding="utf-8").read()
expected_slugs=[]
for c in all_codes:
 if c==8 and not glob.glob(os.path.join(D,"V-08_*.svg")):
  archived=os.path.join(D,"_arsip","V-08_perubahan-bai-2024-2025")
  for ext in [".png",".svg",".jpg",".csv"]:
   if not os.path.exists(archived+ext):add_issue("missing archived V-08",ext)
  if "_arsip/V-08_perubahan-bai-2024-2025" not in manifest:add_issue("missing manifest",c)
  print("V-08 digabungkan ke V-07; berkas arsip diperiksa.")
  continue
 found=[os.path.join(D,"tabel-segmentasi-wisatawan-kemenpar.svg")] if c==14 else glob.glob(os.path.join(D,f"V-{c:02d}_*.svg"))
 if len(found)!=1 or not os.path.exists(found[0]):
  add_issue("missing visual",c,found);continue
 slug=found[0][:-4];expected_slugs.append(os.path.basename(slug))
 if os.path.basename(slug) not in manifest:add_issue("missing manifest",c)
 root=ET.parse(found[0]).getroot()
 texts=list(root.iter("{http://www.w3.org/2000/svg}text"))
 if not texts or texts[0].get("fill")!="#000000":add_issue("title",c)
 for ext in [".png",".jpg",".csv",".svg"]:
  if not os.path.exists(slug+ext):add_issue("missing file",c,ext)
 if c in [14,21,31,34,40,43,47,53,56,57] and not os.path.exists(slug+".md"):add_issue("missing md",c)
 if c>=40:
  for ext in [".svg",".csv",".md"]:
   if os.path.exists(slug+ext):
    content=open(slug+ext,encoding="utf-8-sig").read()
    for name,pat in cfg.items():
     hits=re.findall(pat,content,re.I)
     if hits:add_issue("text",c,ext,name,hits)
  for tx in texts:
   value="".join(tx.itertext())
   if tx is not texts[0] and float(tx.get("y","100"))<100:add_issue("text above content",c,value)
   if value.startswith("Sumber:") and re.search(bytes.fromhex("746561626c657c64617461626173657c5c2e6373767c5c2e6a736f6e7c2f776f726b73706163657c414e2d427c44542d4d53477c44542d49444e7c6b657075747573616e5f7c5f7631").decode(),value,re.I):add_issue("source",c,value)
  bg=list(root)[1]
  if bg.tag.split("}")[-1]!="rect" or bg.get("fill")!="#FFFFFF":add_issue("background",c)
for extra in ['V-38a_matriks-kecocokan-negara-destinasi', 'V-38b_tabel-pencocokan-pasar-negara', 'V-38c_tabel-pencocokan-pasar-nusantara', 'V-38d_tabel-fokus-kanal-aktivitas', 'V-38e_matriks-kecocokan-provinsi-destinasi']:
 expected_slugs.append(extra)
 if extra not in manifest:add_issue('missing manifest',extra)
 for ext in ['.png','.svg','.jpg','.csv']:
  if not os.path.exists(os.path.join(D,extra+ext)):add_issue('missing',extra,ext)
actual=[os.path.basename(p)[:-4] for p in glob.glob(os.path.join(D,"V-*.svg"))]+["tabel-segmentasi-wisatawan-kemenpar"]
if sorted(actual)!=sorted(expected_slugs):add_issue("inventory mismatch",set(actual)^set(expected_slugs))

# Tabel segmentasi tidak memakai awalan V-, sehingga diperiksa terpisah.
seg=os.path.join(D,"tabel-segmentasi-wisatawan-kemenpar")
for ext in [".svg",".csv",".md"]:
 content=open(seg+ext,encoding="utf-8-sig").read()
 for name,pat in cfg.items():
  hits=re.findall(pat,content,re.I)
  if hits:add_issue("segmentation text",ext,name,hits)
for ext in [".png",".jpg"]:
 im=Image.open(seg+ext)
 if abs(im.info.get("dpi",(0,0))[0]-300)>1 or im.size[0]!=3600:add_issue("segmentation format",ext)

print("Pemeriksaan seluruh Gelombang 2:",len(expected_slugs),"visual;",all_issues,"temuan")
geo+=all_issues
print("Geometry/format issues:",geo)
sys.exit(1 if total or geo else 0)
