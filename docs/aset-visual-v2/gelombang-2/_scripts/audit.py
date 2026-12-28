import sys,re,os,html
sys.path.insert(0,"/workspace/aset-visual-v2/gelombang-1/_scripts")
import editorial_utils as E
from PIL import Image
import xml.etree.ElementTree as ET
D="/workspace/aset-visual-v2/gelombang-2"
pat=re.compile(r"pending|perancis|gastronomi\w*|\w*wajib\w*|\w*harus\w*|\w*utamak\w*|mengutama\w*|diutama\w*|\w*dorong\w*|mendorong|didorong|\w*alihkan\w*|mengalih\w*|dialih\w*|\w*kemas\w*|mengemas|dikemas|\w*lengkapi\w*|melengkapi|dilengkapi|\w*sajikan\w*|menyaji\w*|disaji\w*|\w*fokuskan\w*|memfokus\w*|difokus\w*|teable|\bV-\d+|\bAN-B\d+|\bDT-[A-Z]+|\.xlsx|\.csv",re.I)
for f in sorted(os.listdir(D)):
 p=os.path.join(D,f)
 if not os.path.isfile(p):continue
 if f.endswith((".png",".jpg")):
  im=Image.open(p);print(f,im.size,im.info.get("dpi"));continue
 t=open(p,encoding="utf-8-sig").read()
 if f.endswith(".svg"):
  root=ET.fromstring(t)
  t="\n".join("".join(e.itertext()) for e in root.iter("{http://www.w3.org/2000/svg}text"))
 hits=[(m.group(),t[max(0,m.start()-60):m.end()+60].replace("\n"," ")) for m in pat.finditer(t)]
 print(f,"hits:",hits,"strict:",E.FORBIDDEN_RE.findall(t))

# Check SVG text bounds and overlaps
root=ET.parse(D+"/tabel-segmentasi-wisatawan-kemenpar.svg").getroot()
W=float(root.attrib["width"]);H=float(root.attrib["height"])
boxes=[]
for e in root.iter("{http://www.w3.org/2000/svg}text"):
 x=float(e.attrib["x"]);y=float(e.attrib["y"]);s=float(e.attrib["font-size"]);wt=int(e.attrib["font-weight"])
 w=E.tw(e.text or "",s,wt)
 boxes.append((x,y-s*.8,x+w,y+s*.2,e.text))
for b in boxes:
 if b[0]<0 or b[1]<0 or b[2]>W or b[3]>H: print("OUT",b)
for i,a in enumerate(boxes):
 for b in boxes[i+1:]:
  if min(a[2],b[2])-max(a[0],b[0])>1 and min(a[3],b[3])-max(a[1],b[1])>1:
   print("OVERLAP",a,b)
print("text elements",len(boxes))
