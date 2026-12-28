#!/usr/bin/env python3
from bab2_dasar import *
import re

G1="/workspace/aset-visual-v2/gelombang-1"
def js(name): return json.load(open(OUT+"/_data/b3-"+name+".json",encoding="utf-8"))
def rd(path):
 with open(path,encoding="utf-8-sig") as f:return list(csv.DictReader(f))
def norm(s):
 return s.replace("Borobudur-Yogyakarta-Prambanan","Borobudur–Yogyakarta–Prambanan").replace("Lombok-Gili Tramena","Lombok–Gili Tramena").replace("Bromo-Tengger-Semeru","Bromo–Tengger–Semeru").replace("Manado-Likupang","Manado–Likupang").replace("Puncak-Bogor-Bandung","Puncak–Bogor–Bandung")
SHORT={"Borobudur–Yogyakarta–Prambanan":"Borobudur–Yogyakarta–Prambanan"}
DEST=rd(G1+"/V-27_spektrum-kesiapan-destinasi.csv")
PRI=DEST[:13]
DTW=rd(G1+"/V-32_popularitas-18-dtw-semrush.csv")
LV=["Level 1 – Siap Jual","Level 2 – Berkembang","Level 3 – Bertumbuh / Rintisan"]
LC={LV[0]:(SAGE,PS),LV[1]:(BLUE,PB),LV[2]:(AMBER,PA)}
PC={"Populer":(BLUE,PB),"Dikenal":(SAGE,PS),"Tumbuh":(AMBER,PA)}
DTWN={"Komodo Island / Pulau Komodo":"Pulau Komodo","Gili Islands / Pulau Gili":"Kepulauan Gili"}
PROV=rd("/workspace/strategi-pemasaran-pariwisata-repo/docs/arsip-analisis/perbandingan_populasi_vs_perjalanan_wisnus_38_provinsi.csv")
PED="Kementerian Pariwisata, Pedoman Strategi Pemasaran Pariwisata 2025"
REN="Renstra Kementerian Pariwisata 2025–2029"

class F(Fig):
 def arrowline(self,x1,y1,x2,y2,color=INK2,width=1.4,size=9):
  self.line(x1,y1,x2,y2,color,width);self.arrow(x1,y1,x2,y2,color,size)
 def cell(self,x,y,w,h,s,size=16,weight=400,fill=INK,align="start",pad=12,lh=1.28):
  ls=E.wrap_px(str(s),w-2*pad,size,weight)
  step=size*lh
  first=y+h/2-(len(ls)-1)*step/2+size*.32
  tx=x+pad if align=="start" else x+w-pad if align=="end" else x+w/2
  for i,l in enumerate(ls):self.text(tx,first+i*step,l,size,weight,fill,align)
  return len(ls)
 def done(self,y,note,source,rows,md=None):
  nl=E.wrap_px("Catatan: "+note,self.w-112,14.5) if note else []
  sl=E.wrap_px("Sumber: "+source,self.w-112,14.5)
  total=len(nl)+len(sl)
  self.h=int(math.ceil(y+30+25+(total-1)*21+30))
  self.save(note,source,rows)
  if md:
   headers,values=md
   lines=["# "+self.title,"","| "+" | ".join(headers)+" |","| "+" | ".join(["---"]*len(headers))+" |"]
   for v in values:lines.append("| "+" | ".join(str(c).replace("|","/").replace("\n"," ") for c in v)+" |")
   lines+=["","Catatan: "+note,"","Sumber: "+source,""]
   with open(os.path.join(OUT,self.slug+".md"),"w",encoding="utf-8") as f:f.write("\n".join(lines))

def table(f,y,widths,headers,rows,size=16,align=None,fills=None,groups=None,minh=46,headh=58,boldcols=(0,)):
 # groups: mapping row index -> (label, fill), inserted before that row
 x0=56;xs=[x0]
 for w in widths:xs.append(xs[-1]+w)
 align=align or ["start"]*len(widths)
 f.rect(x0,y,sum(widths),headh,PG)
 for j,h in enumerate(headers):f.cell(xs[j],y,widths[j],headh,h,size,700,INK,align[j])
 y+=headh
 for i,row in enumerate(rows):
  if groups and i in groups:
   lab,col=groups[i]
   f.rect(x0,y,sum(widths),38,col)
   f.cell(x0,y,sum(widths),38,lab,size,700,INK)
   y+=38
  counts=[len(E.wrap_px(str(c),widths[j]-24,size,600 if j in boldcols else 400)) for j,c in enumerate(row)]
  h=max(minh,max(counts)*size*1.28+20)
  for j,c in enumerate(row):
   col=fills(i,j) if fills else None
   if col:f.rect(xs[j]+1,y+1,widths[j]-2,h-2,col)
   f.cell(xs[j],y,widths[j],h,c,size,600 if j in boldcols else 400,INK,align[j])
  y+=h
  f.line(x0,y,xs[-1],y,LIGHT,1)
 return y

def run(ns):
 for k,fn in list(ns.items()):
  if re.fullmatch(r"v\d+",k) and callable(fn) and selected(k[1:]):fn()
 finish()
