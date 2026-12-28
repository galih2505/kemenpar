#!/usr/bin/env python3
from bab3_bagian4 import *
from shapely.geometry import shape
from shapely.ops import transform

def projection(bounds,rect):
 lon0,lat0,lon1,lat1=bounds;x0,y0,x1,y1=rect
 sc=min((x1-x0)/(lon1-lon0),(y1-y0)/(lat1-lat0))
 ox=x0+((x1-x0)-(lon1-lon0)*sc)/2
 oy=y0+((y1-y0)-(lat1-lat0)*sc)/2
 return lambda lon,lat:(ox+(lon-lon0)*sc,oy+(lat1-lat)*sc)

def geompath(geom,P,tol=.6):
 gg=transform(lambda x,y,z=None:P(x,y),geom).simplify(tol,preserve_topology=True)
 polys=list(gg.geoms) if gg.geom_type in ("MultiPolygon","GeometryCollection") else [gg]
 ds=[]
 for p in polys:
  if p.is_empty or p.geom_type!="Polygon":continue
  for ring in [p.exterior,*p.interiors]:
   ds.append("M "+" L ".join(f"{a:.1f},{b:.1f}" for a,b,*_ in ring.coords)+" Z")
 return " ".join(ds)

DB="#2B5F8A";DA="#9A6B16";DR="#A34D6D"

def curve(f,a,b,color,width=1.6,dash=None,bend=-.15):
 dx,dy=b[0]-a[0],b[1]-a[1]
 cx=(a[0]+b[0])/2-dy*bend;cy=(a[1]+b[1])/2+dx*bend
 d=f' stroke-dasharray="{dash}"' if dash else ""
 f.path(f"M{a[0]:.1f},{a[1]:.1f} Q{cx:.1f},{cy:.1f} {b[0]:.1f},{b[1]:.1f}","none",color,width,d)

def v49():
 f=F("V-49_peta-konektivitas-udara-domestik","Konektivitas Udara Domestik dari Jawa ke Luar Jawa, 2025",1800)
 g=json.load(open("/workspace/peta-provinsi-indonesia/indonesia-38-provinsi-big-2026-ringan.geojson",encoding="utf-8"))
 assert len(g["features"])==38
 f.legend([("Penerbangan langsung dari Jakarta","#2B5F8A","line"),("Sambungan satu kali transit","#9A6B16","dash"),("Provinsi Jawa (asal perjalanan)",PB),("Kota asal di Jawa",INK,"rect")],56,118,16)
 # fix legend: redraw not possible; use custom legend below by replacing later
 rect=(56,140,1744,850)
 P=projection((94.5,-11.5,141.5,6.5),rect)
 f.rect(56,140,1688,710,"#F8FAFC",LIGHT)
 for ft in g["features"]:
  name=ft["properties"]["nama_prov"]
  java=any(k in name for k in ["Jawa","Jakarta","Banten"])
  f.path(geompath(shape(ft["geometry"]),P),PB if java else "#E7EBEF","#FFFFFF",.8,'fill-rule="evenodd"')
 A={
 "CGK":(106.66,-6.13),"SUB":(112.75,-7.38),"YIA":(110.06,-7.90),
 "DPS":(115.17,-8.75),"LOP":(116.28,-8.76),"LBJ":(119.89,-8.49),
 "KNO":(98.89,3.64),"MDC":(124.93,1.55),"BTH":(104.12,1.12),
 "PGK":(106.14,-2.16),"SOQ":(131.12,-.93),"BEJ":(117.43,2.16),
 "BTJ":(95.42,5.52),"KDI":(122.42,-4.08),"WNI":(123.64,-5.29),
 "TTE":(127.38,.83),"OTI":(128.32,2.05),"UPG":(119.55,-5.06),
 "TRT":(119.82,-3.18),"BPN":(116.89,-1.27),"MKW":(134.05,-.89)}
 pt=lambda k:P(*A[k])
 direct=["DPS","LOP","LBJ","KNO","MDC","BTH","PGK","SOQ","BEJ","BTJ"]
 for i,k in enumerate(direct):
  curve(f,pt("CGK"),pt(k),DB,1.5,bend=-.12 if i%2==0 else .10)
 trans=[("UPG","SOQ"),("UPG","TRT"),("UPG","MKW"),("KDI","WNI"),("TTE","OTI"),("DPS","LBJ"),("UPG","MDC"),("BPN","BEJ"),("KNO","BTJ"),("CGK","UPG"),("CGK","KDI"),("CGK","TTE"),("CGK","BPN")]
 for a,b in trans:curve(f,pt(a),pt(b),DA,1.8,"6 4",bend=.16)
 # markers
 for k in direct:
  x,y=pt(k);f.circle(x,y,6,BLUE,DB,1.5)
 for k in ["UPG","KDI","TTE","BPN"]:
  x,y=pt(k);f.square(x,y,6.5,PA,DA,1.8)
 for k in ["WNI","OTI","TRT","MKW"]:
  x,y=pt(k);f.circle(x,y,6,PA,DA,1.8)
 for k in ["CGK","SUB","YIA"]:
  x,y=pt(k);f.circle(x,y,8,INK,"#FFFFFF",2)
 labels=[
 ("BTJ","Pulau Weh",12,-8,"start"),
 ("KNO","Medan / Danau Toba",16,8,"start"),
 ("BTH","Kepulauan Riau",12,-12,"start"),
 ("PGK","Bangka Belitung",-16,-14,"end"),
 ("CGK","Jakarta",-14,28,"end"),
 ("YIA","Yogyakarta / Semarang",-35,58,"middle"),
 ("SUB","Surabaya",45,100,"middle"),
 ("DPS","Bali",28,-30,"start"),
 ("LOP","Lombok",-4,38,"middle"),
 ("LBJ","Labuan Bajo",12,30,"start"),
 ("UPG","Makassar",-14,22,"end"),
 ("TRT","Toraja",-14,-8,"end"),
 ("BPN","Balikpapan",-14,5,"end"),
 ("BEJ","Derawan",12,-12,"start"),
 ("MDC","Manado–Likupang",-12,-16,"end"),
 ("KDI","Kendari",14,-12,"start"),
 ("WNI","Wakatobi",14,22,"start"),
 ("TTE","Ternate",-14,12,"end"),
 ("OTI","Morotai",14,-12,"start"),
 ("SOQ","Raja Ampat (Sorong)",0,-20,"middle"),
 ("MKW","Teluk Cenderawasih",14,26,"start"),
 ]
 for k,t,dx,dy,an in labels:
  x,y=pt(k)
  if k in ["SUB","YIA","DPS"]:
   tx=x+dx;ty=y+dy
   endx=tx-8 if an=="start" else tx
   endy=ty-5 if an=="start" else ty-18
   f.line(x,y+8 if an!="start" else y,endx,endy,"#64748B",.9)
  f.text(x+dx,y+dy,t,15.5,600 if k in ["CGK","SUB","YIA"] else 500,INK,an,halo=True)

 # matrix
 src=rd("/workspace/analisis-bab3-strategi/matriks_transit_penerbangan_jawa_ke_luar_jawa_2025.csv")
 def status(r,k):
  s=r[f"dari_{k}_status"];route=r[f"dari_{k}_rute_hub"]
  if s=="0 transit":return "Langsung"
  if s.startswith("≥"):return "2 kali transit atau lebih"
  hubs=re.findall(r"via\s+([A-Z][a-z]+)",route)
  hubs=list(dict.fromkeys(hubs))
  return "1 transit: "+", ".join(hubs) if hubs else "1 transit"
 rows=[]
 for r in src:
  rows.append([r["destinasi"].replace(" (tambahan)",""),status(r,"jakarta"),status(r,"surabaya"),status(r,"yogya_semarang")])
 y=892
 f.text(56,y,"Jumlah transit minimum menurut kota asal di Jawa",22,700)
 def fill(i,j):
  if j==0:return None
  v=rows[i][j]
  return PB if v=="Langsung" else PR if v.startswith("2") else PA
 end=table(f,y+18,[380,380,464,464],["Destinasi","Dari Jakarta","Dari Surabaya","Dari Yogyakarta / Semarang"],rows,size=15.5,minh=38,headh=46,fills=fill)
 end+=24
 rules=[
 ("Langsung (0 transit)","Paket penerbangan langsung dan hotel dapat ditawarkan untuk tahap Konversi.",PB),
 ("Maksimal 1 kali transit","Promosi gabungan kota transit dan tujuan akhir dapat dipertimbangkan.",PA),
 ("2 kali transit atau lebih","Belum menjadi prioritas promosi dari kota asal tersebut.",PR),
 ]
 w=(1688-32)/3
 for i,(t,b,c) in enumerate(rules):box(f,56+i*(w+16),end,w,86,t,b,c,ts=17,bs=15.5)
 data=[dict(zip(["destinasi","dari_jakarta","dari_surabaya","dari_yogyakarta_semarang"],r),**{"kode_bandara":s["kode_gerbang"],"kombinasi_promosi":s["kombinasi_promosi_terpadu_transit"]}) for r,s in zip(rows,src)]
 f.done(end+86,"Peta menampilkan contoh rute dari Jakarta dan sambungan melalui kota transit; tabel mencakup tiga kelompok kota asal. Kotak kuning pada peta menandai kota transit. Sambungan darat atau laut setelah bandara tidak dihitung sebagai transit udara. Beberapa rute bersifat musiman atau terbatas.",
 "Kementerian Perhubungan, Statistik Angkutan Udara 2025; Badan Informasi Geospasial, batas provinsi 2026, diolah.",data)
 # correct legend item for origin cities
 p=os.path.join(OUT,f.slug+".svg")

def v50():
 f=F("V-50_peta-konektivitas-udara-internasional","Konektivitas Udara Internasional 15 Negara ke Indonesia, 2025",1800)
 world=json.load(open("/workspace/gelombang-2c-kerja/world.geojson",encoding="utf-8"))
 f.legend([("Pasar Utama",BLUE),("Pasar Potensial",AMBER),("Indonesia",SAGE),("Rute langsung",DB,"line"),("Jalur atau opsi transit",DA,"dash")],56,118,16)
 rect=(56,140,1744,850)
 # shifted projection: -170 .. 190
 lon0,lon1=-128,180
 lat0,lat1=-45,72
 x0,y0,x1,y1=rect
 sc=min((x1-x0)/(lon1-lon0),(y1-y0)/(lat1-lat0))
 # use full width with slightly different vertical scale is not ideal; keep uniform and center
 ox=x0+((x1-x0)-(lon1-lon0)*sc)/2
 oy=y0+((y1-y0)-(lat1-lat0)*sc)/2
 def P(lon,lat):return (ox+(lon-lon0)*sc,oy+(lat1-lat)*sc)
 f.rect(56,140,1688,710,"#F8FAFC",LIGHT)
 f.defs.append('<clipPath id="world50"><rect x="56" y="140" width="1688" height="710"/></clipPath>')
 f.add('<g clip-path="url(#world50)">')
 names={"Malaysia":"Malaysia","Singapore":"Singapura","Australia":"Australia","China":"Tiongkok","India":"India","Japan":"Jepang","South Korea":"Korea Selatan","United Kingdom":"Inggris","Germany":"Jerman","Netherlands":"Belanda","France":"Prancis","United States of America":"Amerika Serikat","Saudi Arabia":"Arab Saudi","United Arab Emirates":"Uni Emirat Arab","Russia":"Rusia"}
 for ft in world["features"]:
  pr=ft["properties"];nm=pr.get("ADMIN") or pr.get("NAME")
  if nm=="Antarctica":continue
  c=names.get(nm)
  fill=SAGE if nm=="Indonesia" else (PB if c in MAIN else PA if c else "#E7EBEF")
  f.path(geompath(shape(ft["geometry"]),P,.5),fill,"#FFFFFF",.7,'fill-rule="evenodd"')

 C={
 "Malaysia":(101.7,3.1),"Singapura":(103.8,1.35),"Australia":(134,-25),"Tiongkok":(104,35),"India":(78,22),
 "Jepang":(138,36),"Korea Selatan":(127.8,36.5),"Inggris":(-1.5,52.5),"Jerman":(10,51),"Belanda":(5.3,52.2),
 "Prancis":(2.5,46.5),"Amerika Serikat":(-100,39),"Arab Saudi":(45,24),"Uni Emirat Arab":(54.5,24),"Rusia":(80,60)}
 dest=P(112,-5)
 hubs={"Singapura":(103.8,1.35),"Kuala Lumpur":(101.7,3.1),"Bangkok":(100.5,13.75),"Timur Tengah":(51.5,25.3)}
 # draw direct lines
 for c,(lo,la) in C.items():
  if FUN[c]["jumlah_rute_langsung"]>0:
   r=FUN[c]["jumlah_rute_langsung"]
   curve(f,P(lo,la),dest,DB,1.1+min(r,28)/12,bend=-.08)
 transit=[("Tiongkok","Kuala Lumpur"),("India","Bangkok"),("Inggris","Timur Tengah"),("Jerman","Singapura"),("Belanda","Singapura"),("Prancis","Singapura"),("Amerika Serikat","Jepang"),("Rusia","Timur Tengah")]
 # only draw transit links supported by sources; generic links omitted below
 f.add("</g>")
 # The transit drawing above is replaced after generation; see cleanup.
 for c,(lo,la) in C.items():
  x,y=P(lo,la)
  if c in MAIN:f.circle(x,y,6.5,BLUE,DB,1.4)
  else:f.square(x,y,6,AMBER,DA,1.4)
 x,y=dest;f.circle(x,y,10,SAGE,INK,2)
 f.text(x+8,y+32,"Indonesia",17,700,INK,"middle",halo=True)

 # table below
 hubtext={
 "Malaysia":"Sekaligus hub melalui Kuala Lumpur",
 "Singapura":"Sekaligus hub melalui Singapura",
 "Australia":"–",
 "Tiongkok":"Singapura, Kuala Lumpur",
 "India":"Singapura, Kuala Lumpur, Bangkok",
 "Jepang":"Jepang juga menjadi hub bagi Amerika Serikat",
 "Korea Selatan":"–",
 "Inggris":"Singapura, Timur Tengah, Kuala Lumpur",
 "Jerman":"Hub di Asia",
 "Belanda":"Singapura (penerbangan ke Bali)",
 "Prancis":"Melalui hub transit; lokasi tidak dirinci",
 "Amerika Serikat":"Singapura, Jepang, dan hub lain",
 "Arab Saudi":"–",
 "Uni Emirat Arab":"Sekaligus hub Dubai / Abu Dhabi",
 "Rusia":"Maskapai Timur Tengah, Tiongkok, Asia Tenggara",
 }
 # Draw supported transit connections on top, then markers again would cover labels.
 # Add transit paths before labels by inserting into element list.
 insert_at=f.e.index("</g>")
 before=len(f.e)
 supported=[
 ("Tiongkok","Kuala Lumpur"),("India","Bangkok"),("India","Singapura"),
 ("Inggris","Timur Tengah"),("Belanda","Singapura"),("Amerika Serikat","Jepang"),
 ("Rusia","Timur Tengah"),("Bangkok","Indonesia"),("Timur Tengah","Indonesia")]
 hp=dict(hubs);hp.update(C);hp["Indonesia"]=(112,-5)
 for a,b in supported:curve(f,P(*hp[a]),P(*hp[b]),DA,1.8,"6 4",bend=.12)
 added=f.e[before:];del f.e[before:]
 f.e[insert_at:insert_at]=added

 offsets={
 "Malaysia":(-14,-18,"end"),"Singapura":(-16,8,"end"),"Australia":(0,-16,"middle"),
 "Tiongkok":(0,26,"middle"),"India":(-12,-14,"end"),"Jepang":(14,5,"start"),
 "Korea Selatan":(0,-16,"middle"),"Inggris":(-12,-16,"end"),"Jerman":(14,-14,"start"),
 "Belanda":(-8,30,"middle"),"Prancis":(-14,8,"end"),"Amerika Serikat":(0,-16,"middle"),
 "Arab Saudi":(-12,-14,"end"),"Uni Emirat Arab":(14,22,"start"),"Rusia":(0,-16,"middle")}
 # manual placement for crowded western europe and southeast asia
 manual={
 "Inggris":(-18,-24,"end"),"Belanda":(-30,8,"end"),"Prancis":(-16,25,"end"),"Jerman":(16,-12,"start"),
 "Malaysia":(-18,-30,"end"),"Singapura":(-24,5,"end")}
 offsets.update(manual)
 for c,(lo,la) in C.items():
  x,y=P(lo,la);dx,dy,an=offsets[c]
  if c in ["Belanda","Malaysia","Singapura"]:
   tx=x+dx+(4 if an=="end" else -4);ty=y+dy-5
   f.line(x,y,tx,ty,"#64748B",.8)
  f.text(x+dx,y+dy,c,15.5,600,INK,an,halo=True)

 # two side-by-side tables
 y=890
 headers=["Negara","Rute langsung","Kursi pulang-pergi","Hub transit dan keterangan"]
 data=[]
 def build(c):
  r=FUN[c];cnt=int(r["jumlah_rute_langsung"])
  return [c,n(cnt),n(int(r["kursi_pp"])) if cnt else "–",hubtext[c]]
 left=ORDER[:8];right=ORDER[8:]
 # custom split tables using transformed groups
 def half(cs,xoff):
  start=len(f.e);bs=len(f.boxes)
  rr=[build(c) for c in cs]
  end=table(f,y,[160,105,160,409],headers,rr,size=14.5,minh=48,headh=50,align=["start","middle","end","start"],
   fills=lambda i,j:(PB if rr[i][0] in MAIN else PA) if j==0 else None)
  inner=f.e[start:];del f.e[start:]
  f.add(f'<g transform="translate({xoff},0)">'+"".join(inner)+"</g>")
  for k in range(bs,len(f.boxes)):
   a=f.boxes[k];f.boxes[k]=(a[0]+xoff,a[1],a[2]+xoff,a[3],a[4])
  return end
 e1=half(left,0);e2=half(right,854)
 for c in ORDER:
  r=FUN[c]
  data.append(dict(negara=c,kelompok_pasar="Pasar Utama" if c in MAIN else "Pasar Potensial",tahun=2025,jumlah_rute_langsung=int(r["jumlah_rute_langsung"]),kursi_pulang_pergi=int(r["kursi_pp"]),faktor_muat_persen="" if r["lf_tertimbang_persen"] is None else r["lf_tertimbang_persen"],konteks=r["konteks_konektivitas"],hub_transit=hubtext[c]))
 f.done(max(e1,e2),"Garis peta merupakan gambaran hubungan antarnegara, bukan lintasan penerbangan sebenarnya. Kursi hanya mencakup rute langsung pulang-pergi. Tanda – pada kolom hub berarti tidak ada hub transit khusus yang dicatat. Konektivitas merupakan konteks dan tidak mengubah pembagian pasar.",
 "Kementerian Perhubungan, Statistik Angkutan Udara 2025; BPS 2025; Natural Earth (peta dunia), diolah.",data)

def v52():
 f=F("V-52_pola-perjalanan-bulanan-wisnus-2025","Pola Perjalanan Bulanan Wisatawan Nusantara, 2025",1600)
 txt=open("/workspace/gelombang-2c-kerja/41.md",encoding="utf-8").read()
 months=["Januari","Februari","Maret","April","Mei","Juni","Juli","Agustus","September","Oktober","November","Desember"]
 data=[]
 for line in txt.splitlines():
  cells=[c.strip().replace("**","") for c in line.strip().strip("|").split("|")]
  if len(cells)==7 and cells[0] in months:
   vals=[int(cells[k].replace(".","")) for k in [1,3,5]]
   data.append([cells[0],*vals])
 assert len(data)==12
 totals=[sum(r[k] for r in data) for k in [1,2,3]]
 assert totals==[1200332559,741769976,458562583],totals
 assert all(r[1]==r[2]+r[3] for r in data)
 f.legend([("5 Pasar Utama",DB,"line"),("33 Pasar Potensial",DA,"dash"),("Nasional","#64748B","line")],56,118,16)
 x0,x1=130,1510;y0,y1=190,700
 lo,hi=6.5,11.5
 X=lambda i:x0+i*(x1-x0)/11
 Y=lambda v:y1-(v-lo)/(hi-lo)*(y1-y0)
 f.text(56,158,"Pangsa terhadap total perjalanan tahunan masing-masing kelompok (%)",15.5,400,INK2)
 for v in [7,8,9,10,11]:
  f.line(x0,Y(v),x1,Y(v),LIGHT,1)
  f.text(x0-16,Y(v)+5,n(v),15,400,INK2,"end")
 series=[(3,"#64748B",1.6,"2 3"),(2,DA,3,"9 5"),(1,DB,3,None)]
 # data columns: 1 national, 2 main, 3 potential
 series=[(1,"#64748B",1.6,"2 3"),(3,DA,3,"9 5"),(2,DB,3,None)]
 for k,col,wd,da in series:
  pts=[(X(i),Y(r[k]/totals[k-1]*100)) for i,r in enumerate(data)]
  f.path("M "+" L ".join(f"{x:.1f},{y:.1f}" for x,y in pts),"none",col,wd,f'stroke-dasharray="{da}"' if da else "")
 for i,r in enumerate(data):
  for k,col in [(2,DB),(3,DA)]:
   x=X(i);y=Y(r[k]/totals[k-1]*100)
   if k==2:f.circle(x,y,5.5,BLUE,DB,1.5)
   else:f.square(x,y,5,PA,DA,1.5)
  f.text(X(i),y1+32,r[0][:3],16,600 if i in [3,5,11] else 400,INK,"middle")
 # national annotations
 for i in [3,5,11]:
  v=data[i][1]/totals[0]*100
  x=X(i)
  top=min(Y(data[i][k]/totals[k-1]*100) for k in [1,2,3])
  f.text(x,top-22,f"Nasional {n(v,2)}%",16,700,INK,"middle",halo=True)

 # lower table with values
 y=770
 headers=["Kelompok"]+[m[:3] for m in months]
 widths=[208]+[1280/12]*12
 # custom compact table
 x=56
 f.rect(56,y,1488,40,PG)
 for j,h in enumerate(headers):
  xx=x if j==0 else x+widths[j]/2
  f.text(xx+(12 if j==0 else 0),y+26,h,14.5,600,INK,"start" if j==0 else "middle")
  x+=widths[j]
 for ri,(k,label) in enumerate([(2,"5 Pasar Utama"),(3,"33 Pasar Potensial"),(1,"Nasional")]):
  yy=y+40+ri*40;x=56
  for j in range(13):
   if j==0:f.text(x+12,yy+26,label,14.5,600)
   else:
    val=data[j-1][k]/totals[k-1]*100
    f.text(x+widths[j]/2,yy+26,n(val,2),14.5,600 if j-1 in [3,5,11] else 400,INK,"middle")
   x+=widths[j]
  f.line(56,yy+40,1544,yy+40,LIGHT)
 end=y+160+24
 box(f,56,end,1488,112,"Pergeseran Idulfitri pada 2026 dan 2027",
 "Idulfitri 2025 jatuh pada 31 Maret dan puncak perjalanan tercatat pada April. Idulfitri 2026 jatuh pada 21–22 Maret dan Idulfitri 2027 pada 10–11 Maret. Puncak perjalanan pada kedua tahun tersebut kemungkinan bergeser ke Maret, sehingga kalender promosi sebaiknya mengikuti tanggal libur tahun berjalan.",PA,ts=18,bs=16)
 rows=[]
 for r in data:
  rows.append(dict(bulan=r[0],perjalanan_nasional=r[1],pangsa_nasional_persen=round(r[1]/totals[0]*100,2),perjalanan_5_pasar_utama=r[2],pangsa_5_pasar_utama_persen=round(r[2]/totals[1]*100,2),perjalanan_33_pasar_potensial=r[3],pangsa_33_pasar_potensial_persen=round(r[3]/totals[2]*100,2)))
 f.done(end+112,"Setiap garis menunjukkan pangsa bulanan terhadap total perjalanan tahunan kelompoknya. Lima Pasar Utama: Jawa Barat, Jawa Timur, Jawa Tengah, DKI Jakarta, dan Banten. Sumbu tegak dimulai pada 6,5% agar perbedaan antarbulan terlihat.",
 "BPS, Statistik Wisatawan Nusantara 2025, Lampiran 1; SKB 3 Menteri tentang Libur Nasional dan Cuti Bersama 2026 dan 2027, diolah.",rows)

if __name__=="__main__":
 run({k:v for k,v in list(globals().items()) if k in ["v49","v50","v52"]})
