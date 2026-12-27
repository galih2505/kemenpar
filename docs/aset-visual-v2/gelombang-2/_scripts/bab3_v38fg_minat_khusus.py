#!/usr/bin/env python3
import sys, os, re, collections
sys.path.insert(0,"/workspace/aset-visual-v2/gelombang-2/_scripts")
sys.path.insert(0,"/workspace/chi175-grafis-minat-khusus")
from bab3_dasar import *
from data import *

BLACK="#000000"
SEGS=["Bahari","Wisata Gastronomi","Kebugaran","Wastra","Seni & Desain"]
UNITS=["DTW","Restoran","Tempat","Tempat","DTW"]
ACC=[PB,PA,PS,PR,"#E8E3F5"]
LINE=[BLUE,AMBER,SAGE,ROSE,"#AAA0D0"]

def P(x):
 p=prov(x)
 if not p and x["dtw_id"]=="DTW-178": return "DI Yogyakarta"
 assert p,x
 return p

EXCL=("DTW-011","DTW-598")
wastra=[x for x in wastra47 if x.get("dtw_id") not in EXCL]
assert not any(x.get("dtw_id") in EXCL for l in (bahari,well,seni) for x in l)

lists=[
 [(x["nama"],P(x)) for x in bahari],
 [(x["nama_restoran"],x["provinsi"]) for x in g],
 [(x["nama"],wp(x)) for x in well],
 [(x["nama_dtw_baku"],x["provinsi"]) for x in wastra],
 [(x["nama"],P(x)) for x in seni],
]
counts=[C(p for _,p in l) for l in lists]
assert [sum(c.values()) for c in counts]==[124,197,85,46,14]
assert not any(x["dtw_id"] in ("DTW-011","DTW-598") for l in (bahari,seni) for x in l)

provs=set().union(*counts)
order=sorted(provs,key=lambda p:(-sum(c[p] for c in counts),p))

def checked(f,x,y,s,size=17,weight=400,fill=INK,anchor="start",maxw=None):
 if maxw is not None and E.tw(str(s),size,weight)>maxw+.5:
  raise ValueError(f"Terlalu lebar: {s!r} {E.tw(str(s),size,weight):.1f} > {maxw:.1f}")
 f.text(x,y,s,size,weight,fill,anchor)

SRC="Kementerian Pariwisata (Indonesia Gourmet Guide 2026); Forbes Travel Guide; Tatler Best Indonesia; Google Maps; inventaris DTW nasional, diolah."

# ---------- V-38f ----------
f=F("V-38f_matriks-sebaran-penyedia-minat-khusus","Sebaran Penyedia Minat Khusus Menurut Provinsi",1600)
colors=["#F3F5F8","#E5F1F3","#C9E5E5","#BBD7F0","#9CC4E6","#7DAEDB"]
cuts=[3,9,19,39]
def shade(v):
 if v==0:return colors[0]
 for i,c in enumerate(cuts):
  if v<=c:return colors[i+1]
 return colors[5]

f.text(56,116,"Jumlah Penyedia",15,600,INK2)
f.legend([("–",colors[0]),("1–3",colors[1]),("4–9",colors[2]),("10–19",colors[3]),("20–39",colors[4]),("≥ 40",colors[5])],x=210,y=116,size=15)

widths=[328,208,208,208,208,208,120]
assert sum(widths)==1488
xs=[56]
for w in widths:xs.append(xs[-1]+w)
y=138; hh=76
f.rect(56,y,widths[0],hh,PG)
f.cell(xs[0],y,widths[0],hh,"Provinsi",18,700,BLACK,"start",pad=16)
for j,s in enumerate(SEGS):
 f.rect(xs[j+1]+2,y,widths[j+1]-4,hh,ACC[j])
 f.text(xs[j+1]+widths[j+1]/2,y+33,s,18,700,BLACK,"middle")
 f.text(xs[j+1]+widths[j+1]/2,y+57,UNITS[j],15,400,INK2,"middle")
f.rect(xs[6]+2,y,widths[6]-2,hh,PG)
f.cell(xs[6],y,widths[6],hh,"Total",18,700,BLACK,"middle")
y+=hh+4

rows=[]
def draw_row(f,y,name,vals,rh,total=False):
 fill=PG if total else "#FFFFFF"
 f.rect(xs[0],y,widths[0],rh,fill)
 f.cell(xs[0],y,widths[0],rh,name,17,700 if total else 500,BLACK,"start",pad=16)
 for j,v in enumerate(vals+[sum(vals)]):
  is_total=total or j==5
  col=PG if is_total else shade(v)
  f.rect(xs[j+1]+2,y+1.5,widths[j+1]-(2 if j==6 else 4),rh-3,col)
  label="–" if v==0 else str(v)
  f.cell(xs[j+1],y,widths[j+1],rh,label,17,700 if (is_total or v>=20) else 500,BLACK if v else MUTED,"middle")
 r={"Provinsi":name}
 for j,s in enumerate(SEGS):r[s]=vals[j]
 r["Total"]=sum(vals)
 rows.append(r)

# Seluruh 18 provinsi yang memiliki penyedia tercatat.
rh=42
for p in order:
 draw_row(f,y,p,[c[p] for c in counts],rh)
 f.line(xs[0],y+rh,xs[1],y+rh,LIGHT,1)
 y+=rh
y+=6
f.line(56,y-3,1544,y-3,INK,1.2)
draw_row(f,y,"Total Terdata",[sum(c.values()) for c in counts],52,total=True)
y+=52
assert rows[-1]["Total"]==sum(r["Total"] for r in rows[:-1])

note_f="– = tidak ada penyedia tercatat. DTW = daya tarik wisata."
f.done(y,note_f,SRC,rows)

# ---------- V-38g ----------
gm={x["nama_restoran"]:x for x in g}
def rest(name,display=None,curation=None):
 x=gm[name]
 rating=x["rating_google_riil"].replace(".",",")
 if "," not in rating:rating+=",0"
 loc="Jakarta" if x["provinsi"]=="DKI Jakarta" else x["provinsi"]
 ctx=f"{loc} · {rating}/5"
 if curation:
  assert curation in x["sumber_kurasi"],(name,curation)
 return (display or name,ctx,curation or "")

examples=[
 [("Pantai Pandawa","Bali",""),("Gili Trawangan","Nusa Tenggara Barat",""),("Pulau Komodo","Nusa Tenggara Timur",""),("Taman Nasional Wakatobi","Sulawesi Tenggara","")],
 [
 rest("Locavore NXT",curation="Tatler Best Indonesia"),
 rest("August",curation="Tatler Best Indonesia"),
 rest("Tom’s by Tom Aikens",curation="Forbes Travel Guide"),
 rest("Gianti Indonesian Fine Dining"),
 ],
 [("INKA Ubud Spa","Bali",""),("Maribaya Natural Hot Spring Resort","Jawa Barat",""),("Plataran Borobudur Resort & Spa","Jawa Tengah",""),("Eska Wellness Spa","Kepulauan Riau","")],
 [("Kampung Batik Laweyan","Jawa Tengah",""),("Kawasan Wisata Batik Trusmi","Jawa Barat",""),("Museum Tekstil","DKI Jakarta",""),("Kampung Ulos Hutaraja","Sumatera Utara","")],
 [("Agung Rai Museum of Art","Bali",""),("Ramayana Ballet at Prambanan","DI Yogyakarta",""),("Galeri Nasional Indonesia","DKI Jakarta",""),("Odhe Handy Craft","Sulawesi Tenggara","")],
]
aliases={"Eska Wellness Spa":"Eska Wellness Spa Massage and Salon","Galeri Nasional Indonesia":"National Gallery of Indonesia"}
for j,ex in enumerate(examples):
 for name,ctx,_ in ex:
  actual=aliases.get(name,name)
  matches=[p for n,p in lists[j] if n==actual]
  assert matches,(j,name)
  loc=ctx.split(" · ")[0]
  assert any(p==loc or (loc=="Jakarta" and p=="DKI Jakarta") for p in matches),(name,loc,matches)

markets=[
 ["Australia","Prancis","Jerman","Wisnus"],
 ["Australia","Singapura","Korea Selatan","Wisnus"],
 ["Australia","Singapura","Korea Selatan","Wisnus"],
 ["Wisnus","Malaysia","India","Amerika Serikat"],
 ["India","Singapura","Belanda","Wisnus"],
]

# Lima panel horizontal: setiap segmen satu baris, dengan empat blok sejajar.
h=F("V-38g_profil-contoh-penyedia-minat-khusus","Profil Penyedia Lima Segmen Minat Khusus",1600)
# Gunakan lima kartu vertikal agar tiap segmen terbaca sebagai profil utuh.
gap=16
cw=(1488-4*gap)/5
top=108
pad=18
iw=cw-2*pad

# Tentukan tinggi baris contoh agar seragam antar kartu.
ex_lines=[]
for j in range(5):
 card=[]
 for name,ctx,cur in examples[j]:
  nl=E.wrap_px(name,iw,17,600)
  cl=E.wrap_px(ctx,iw,15.5,400)
  ul=E.wrap_px(cur,iw,15.5,400) if cur else []
  card.append((nl,cl+ul))
 ex_lines.append(card)

# Tata letak horizontal memberi ruang lebih lega untuk nama penyedia.
# Ganti pendekatan: bangun lima panel baris.
cols=[0,222,420,704,1190,1488]
# Kolom: segmen | penyedia terdata | pusat utama | contoh nyata | opsi pasar
panel_h=190
panel_gap=14
prow=[]
y=106
# Header blok bersama
heads=["Minat Khusus","Penyedia Terdata","Pusat Utama","Contoh Nyata","Opsi Pasar"]
for k,hd in enumerate(heads):
 h.text(56+cols[k]+(18 if k else 20),y+22,hd,17,700,BLACK)
y+=38

for j,s in enumerate(SEGS):
 x0=56
 h.rect(x0,y,1488,panel_h,"#FFFFFF",RULE,1)
 h.rect(x0,y,cols[1],panel_h,ACC[j])
 h.rect(x0,y,6,panel_h,LINE[j])
 seg_lines=E.wrap_px(s,cols[1]-40,23,700)
 sy=y+panel_h/2-(len(seg_lines)-1)*29/2+8
 for i,l in enumerate(seg_lines):
  checked(h,x0+22,sy+i*29,l,23,700,BLACK,maxw=cols[1]-36)

 total=sum(counts[j].values())
 cx=x0+cols[1]+22
 checked(h,cx,y+91,str(total),48,700,BLACK,maxw=cols[2]-cols[1]-30)
 checked(h,cx,y+124,UNITS[j],19,500,INK2,maxw=cols[2]-cols[1]-30)

 centers=sorted(counts[j].items(),key=lambda z:(-z[1],z[0]))[:3]
 px=x0+cols[2]+18
 pw=cols[3]-cols[2]-38
 for i,(p,v) in enumerate(centers):
  yy=y+57+i*39
  checked(h,px,yy,p,17,500,INK,maxw=pw-38)
  checked(h,px+pw,yy,str(v),17,700,BLACK,"end")

 # Empat contoh dalam dua kolom.
 ex0=x0+cols[3]+18
 ew=(cols[4]-cols[3]-36-18)/2
 for i,(name,ctx,cur) in enumerate(examples[j]):
  col=i%2; row=i//2
  ex=ex0+col*(ew+18)
  ey=y+35+row*88
  nl=E.wrap_px(name,ew,16.5,600)
  if len(nl)>2: raise ValueError((name,nl))
  # Nama dan konteks
  for k,l in enumerate(nl):
   checked(h,ex,ey+k*20,l,16.5,600,BLACK,maxw=ew)
  context=ctx
  if cur:
   short={"Tatler Best Indonesia":"Tatler","Forbes Travel Guide":"Forbes"}[cur]
   context=ctx+" · "+short
  cy=ey+len(nl)*20+1
  checked(h,ex,cy,context,15,400,INK2,maxw=ew)

 mx=x0+cols[4]+18
 mw=cols[5]-cols[4]-36
 mk=markets[j]
 # Dua baris atau daftar dua kolom
 for i,m in enumerate(mk):
  col=i%2; row=i//2
  # gunakan satu daftar vertikal jika nama panjang
 # tulis sebagai pasangan baris
 lines_m=[", ".join(mk[:2]),", ".join(mk[2:])]
 # susun manual agar rapi
 rendered=[]
 for m in mk:
  rendered.append(m)
 # dua kolom tidak cukup untuk Amerika Serikat; pakai teks mengalir
 ml=[]
 for i,m in enumerate(mk):
  item=m+("," if i<len(mk)-1 else "")
  if ml and E.tw(ml[-1]+" "+item,17,500)<=mw: ml[-1]+=" "+item
  else: ml.append(item)
 my=y+panel_h/2-(len(ml)-1)*26/2+6
 for i,l in enumerate(ml):
  checked(h,mx,my+i*26,l,17,500,INK,maxw=mw)

 for k in range(2,5):
  h.line(x0+cols[k],y+22,x0+cols[k],y+panel_h-22,LIGHT,1)

 r={"Minat Khusus":s,"Penyedia Terdata":total,"Satuan":UNITS[j],
    "Pusat Utama":"; ".join(f"{p} ({v})" for p,v in centers)}
 for i,(name,ctx,cur) in enumerate(examples[j]):
  r[f"Contoh Nyata {i+1}"]=name+" — "+ctx+(" — "+cur if cur else "")
 r["Opsi Pasar"]=", ".join(mk)
 prow.append(r)
 y+=panel_h+panel_gap

y-=panel_gap
note_g="DTW = daya tarik wisata. Rating restoran berasal dari Google Maps; Tatler = Tatler Best Indonesia; Forbes = Forbes Travel Guide (tingkat hotel induk). Wisnus = wisatawan nusantara."
src_g="Kementerian Pariwisata (Indonesia Gourmet Guide 2026); BPS, Statistik Pengeluaran Wisatawan Mancanegara 2025; Forbes Travel Guide; Tatler Best Indonesia; Google Maps; inventaris DTW nasional, diolah."
h.done(y,note_g,src_g,prow)

for fig in (f,h):
 txt=" ".join(b[4] for b in fig.boxes)
 bad=re.findall(r'\b(?:wajib|harus|usulan|disarankan|gerbang|jembatan|pending|perancis)\b|teable|DTW-\d+|V-38',txt,re.I)
 assert not bad,bad

finish()
