#!/usr/bin/env python3
import os, sys, csv, json, math, statistics, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,"/workspace/aset-visual-v2/gelombang-1/_scripts")
import editorial_utils as E
from PIL import Image

OUT="/workspace/aset-visual-v2/gelombang-2"
sys.path.insert(0,OUT+"/_scripts")
DATA=json.load(open(OUT+"/_data/bab2-terverifikasi.json",encoding="utf-8"))
INK="#0F172A"; INK2="#334155"; MUTED="#475569"; RULE="#CBD5E1"; LIGHT="#E2E8F0"
BLUE="#7DAEDB"; SAGE="#6BB99F"; AMBER="#D9A94C"; ROSE="#D38FA9"; SLATE="#B8C4CE"
PB="#DCEBFA"; PS="#D5F2E8"; PA="#FDECC8"; PR="#F9DFE9"; PG="#EEF2F6"
MAIN={"Australia","Tiongkok","Malaysia","Singapura","India","Korea Selatan","Amerika Serikat"}
ORDER=["Malaysia","Singapura","Australia","Tiongkok","India","Jepang","Korea Selatan","Inggris","Jerman","Belanda","Prancis","Amerika Serikat","Arab Saudi","Uni Emirat Arab","Rusia"]

def n(v,d=0):
 s=f"{v:,.{d}f}"
 return s.replace(",","X").replace(".",",").replace("X",".").replace("-","−")

def signed(v,d=1):
 return ("+" if v>0 else "")+n(v,d)

class Fig:
 def __init__(self,slug,title,w=1600,h=1100):
  self.slug=slug;self.w=w;self.h=h;self.title=title;self.e=[];self.boxes=[];self.defs=[]
  self.text(56,58,title,30,700,"#000000")
  self.line(56,80,w-56,80,INK,1.2)
 def add(self,s): self.e.append(s)
 def text(self,x,y,s,size=16,weight=400,fill=INK,anchor="start",halo=False,rotate=None):
  s=str(s);w=E.tw(s,size,weight)
  x0=x if anchor=="start" else x-w if anchor=="end" else x-w/2
  if rotate is None:self.boxes.append((x0,y-size*.78,x0+w,y+size*.2,s))
  t=E.T(x,y,s,size,str(weight),fill,anchor)
  if halo:
   t=t.replace("<text ",'<text stroke="#FFFFFF" stroke-width="4" stroke-linejoin="round" paint-order="stroke" ',1)
  if rotate is not None:
   t=f'<g transform="rotate({rotate} {x:.1f} {y:.1f})">{t}</g>'
  self.add(t)
 def para(self,x,y,s,width,size=16,weight=400,fill=INK,lh=1.4):
  ls=E.wrap_px(s,width,size,weight)
  for i,l in enumerate(ls):self.text(x,y+i*size*lh,l,size,weight,fill)
  return y+len(ls)*size*lh
 def line(self,x1,y1,x2,y2,color=RULE,width=1,dash=None,extra=""):
  d=f' stroke-dasharray="{dash}"' if dash else ""
  self.add(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{color}" stroke-width="{width}"{d} {extra}/>')
 def rect(self,x,y,w,h,fill,stroke="none",sw=1,extra=""):
  self.add(f'<rect x="{x:.2f}" y="{y:.2f}" width="{max(w,0):.2f}" height="{max(h,0):.2f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')
 def circle(self,x,y,r,fill,stroke="#FFFFFF",sw=1.5,extra=""):
  self.add(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')
 def square(self,x,y,r,fill,stroke="#FFFFFF",sw=1.5):
  self.rect(x-r,y-r,2*r,2*r,fill,stroke,sw)
 def marker(self,x,y,r,country):
  if country in MAIN:self.circle(x,y,r,BLUE,"#2B5F8A",1.2)
  else:self.square(x,y,r*.9,AMBER,"#8A6728")
 def path(self,d,fill="none",stroke="none",sw=1,extra=""):
  self.add(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')
 def arrow(self,x1,y1,x2,y2,color=INK2,size=9):
  a=math.atan2(y2-y1,x2-x1)
  p1=(x2-size*math.cos(a-.45),y2-size*math.sin(a-.45))
  p2=(x2-size*math.cos(a+.45),y2-size*math.sin(a+.45))
  self.path(f"M{x2:.2f},{y2:.2f} L{p1[0]:.2f},{p1[1]:.2f} L{p2[0]:.2f},{p2[1]:.2f} Z",color)
 def legend(self,items,x=56,y=116,size=16):
  for it in items:
   label,color=it[0],it[1];kind=it[2] if len(it)>2 else "rect"
   if kind=="rect":self.rect(x,y-12,20,15,color)
   elif kind=="line":self.line(x,y-5,x+26,y-5,color,3);self.circle(x+13,y-5,5,color,color,1)
   elif kind=="dash":self.line(x,y-5,x+26,y-5,color,2,"6 4")
   elif kind=="circle":self.circle(x+10,y-5,7,color,"#2B5F8A",1.2)
   elif kind=="square":self.square(x+10,y-5,6.5,color,"#8A6728")
   off=34 if kind in ("line","dash") else 29
   self.text(x+off,y,label,size,400,INK2)
   x+=off+E.tw(label,size,400)+30
 def auto_label(self,x,y,label,r=10,size=16,weight=500,bounds=None,prefer=None):
  w=E.tw(label,size,weight);h=size
  candidates=[]
  dirs=[(1,0),(-1,0),(0,-1),(0,1),(1,-1),(1,1),(-1,-1),(-1,1)]
  if prefer:
   dirs=[prefer]+[d for d in dirs if d!=prefer]
  for dist in [r+7,r+18,r+32,r+48,r+66,r+88]:
   for dx,dy in dirs:
    if dx>0: lx=x+dist; anchor="start"; x0=lx
    elif dx<0: lx=x-dist;anchor="end";x0=lx-w
    else:lx=x;anchor="middle";x0=lx-w/2
    if dy<0: base=y-dist*.65-3
    elif dy>0:base=y+dist*.65+h*.8+2
    else:base=y+h*.34
    if dx==0:
     base=y-dist-3 if dy<0 else y+dist+h*.8
    box=(x0-2,base-h*.82-2,x0+w+2,base+h*.22+2)
    candidates.append((lx,base,anchor,box,dist))
  best=None
  obstacles=getattr(self,"obstacles",[])
  for idx,(lx,base,anchor,b,dist) in enumerate(candidates):
   score=idx*.15
   if bounds and (b[0]<bounds[0] or b[1]<bounds[1] or b[2]>bounds[2] or b[3]>bounds[3]):score+=10000
   for o in self.boxes+obstacles:
    dx=min(b[2],o[2])-max(b[0],o[0]);dy=min(b[3],o[3])-max(b[1],o[1])
    if dx>0 and dy>0:score+=1000+dx*dy
   if best is None or score<best[0]:best=(score,lx,base,anchor,b,dist)
  _,lx,base,anchor,b,dist=best
  if dist>r+8:
   cx=min(max(x,b[0]),b[2]);cy=min(max(y,b[1]),b[3])
   self.line(x,y,cx,cy,"#64748B",1)
  self.text(lx,base,label,size,weight,INK,anchor,halo=True)
 def save(self,note,source,rows,render=True):
  nl=E.wrap_px("Catatan: "+note,self.w-112,14.5) if note else []
  sl=E.wrap_px("Sumber: "+source,self.w-112,14.5)
  total=len(nl)+len(sl)
  start=self.h-30-(total-1)*21
  self.line(56,start-25,self.w-56,start-25,RULE,1)
  for i,l in enumerate(nl+sl):self.text(56,start+i*21,l,14.5,400,INK2)
  self.footer_top=start-25
  issues=[]
  for i,a in enumerate(self.boxes):
   if a[0]<20 or a[1]<10 or a[2]>self.w-20 or a[3]>self.h-10:issues.append(("outside",a[4]))
   if i<len(self.boxes)-total and a[3]>self.footer_top-4:issues.append(("footer",a[4]))
   for b in self.boxes[i+1:]:
    dx=min(a[2],b[2])-max(a[0],b[0]);dy=min(a[3],b[3])-max(a[1],b[1])
    if dx>1 and dy>2:issues.append(("overlap",a[4],b[4]))
  svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}"><defs>{"".join(self.defs)}</defs><rect width="{self.w}" height="{self.h}" fill="#FFFFFF"/>'+ "\n".join(self.e)+"</svg>"
  p=os.path.join(OUT,self.slug)
  with open(p+".svg","w",encoding="utf-8") as f:f.write(svg)
  with open(p+".csv","w",encoding="utf-8-sig",newline="") as f:
   wr=csv.DictWriter(f,fieldnames=list(rows[0].keys()));wr.writeheader();wr.writerows(rows)
  print(self.slug,"issues:",issues,flush=True)
  if render:FIGS.append(self)

FIGS=[]
def render(f):
 p=os.path.join(OUT,f.slug)
 svg=open(p+".svg",encoding="utf-8").read()
 doc=f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>*{{margin:0;padding:0}}html,body{{width:{f.w}px;height:{f.h}px;overflow:hidden;background:white}}svg{{display:block}}</style></head><body>{svg}</body></html>'
 with tempfile.TemporaryDirectory() as td:
  hp=os.path.join(td,"a.html");open(hp,"w",encoding="utf-8").write(doc)
  scale=3600/f.w
  subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--disable-dev-shm-usage","--hide-scrollbars",f"--window-size={f.w},{f.h}",f"--force-device-scale-factor={scale}",f"--screenshot={p}.png","file://"+hp],check=True,timeout=40,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 im=Image.open(p+".png").convert("RGB")
 im.save(p+".png","PNG",dpi=(300,300))
 im.save(p+".jpg","JPEG",quality=94,optimize=True,dpi=(300,300))
 print("rendered",f.slug,im.size,flush=True)

def finish():
 if "--no-render" not in sys.argv:
  with ThreadPoolExecutor(max_workers=1) as ex:list(ex.map(render,FIGS))

def selected(code):
 args=[a for a in sys.argv[1:] if not a.startswith("--")]
 return not args or code in args

def countries():
 from combined import vis,C
 rev={v:k for k,v in C.items()}
 out=[]
 for p in DATA["portfolio"]:
  name=p["negara"];code=rev[name]
  los=9.69 if name=="Uni Emirat Arab" else float(p["lama_tinggal_l12_2025_malam"])
  v=int(p["kunjungan_2025"]);s=float(p["belanja_per_kunjungan_2025_usd"])
  v24=int(vis[("2024",code)]);s24=float(p["belanja_per_kunjungan_2024_usd"])
  out.append(dict(negara=name,kelompok="Pasar Utama" if name in MAIN else "Pasar Potensial",v=v,s=s,los=los,night=s/los,value=v*s,v24=v24,s24=s24))
 out.sort(key=lambda r:ORDER.index(r["negara"]))
 return out
