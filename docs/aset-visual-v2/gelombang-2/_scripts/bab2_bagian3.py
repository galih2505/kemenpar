#!/usr/bin/env python3
from bab2_dasar import *
from shapely.geometry import shape, box, Point
from shapely.ops import transform

ROUTE_COLORS=[
 "#B91C1C", # 1 DKI Jakarta -> Jawa Barat (crimson)
 "#D97706", # 2 Jawa Barat -> DKI Jakarta (amber-orange)
 "#0F766E", # 3 Banten -> Jawa Barat (deep teal)
 "#7C3AED", # 4 Banten -> DKI Jakarta (violet)
 "#BE185D", # 5 DKI Jakarta -> Banten (magenta-rose)
 "#15803D", # 6 Jawa Barat -> Jawa Tengah (forest green)
 "#C2410C", # 7 Jawa Tengah -> DI Yogyakarta (burnt orange)
 "#0369A1", # 8 Jawa Barat -> Banten (ocean blue)
 "#4338CA", # 9 Jawa Tengah -> Jawa Timur (indigo)
 "#A16207", # 10 DI Yogyakarta -> Jawa Tengah (ochre gold)
 "#9F1239", # 11 Bali -> Jawa Timur (burgundy)
 "#047857", # 12 Riau -> Sum. Barat (emerald)
 "#6D28D9", # 13 Kal. Selatan -> Kal. Tengah (purple)
 "#B45309", # 14 Sulawesi Barat -> Sulawesi Selatan (rust)
 "#1D4ED8", # 15 Maluku Utara -> Sulawesi Utara (royal blue)
 "#334155", # fallback
]

ALIAS={"Daerah Khusus Ibukota Jakarta":"DKI Jakarta","Daerah Istimewa Yogyakarta":"DI Yogyakarta"}

def v13():
 f=Fig("V-13_peta-asal-aliran-wisnus","Sebaran Perjalanan Wisatawan Nusantara menurut Provinsi Asal, 2025",1800,1530)
 g=json.load(open("/workspace/peta-provinsi-indonesia/indonesia-38-provinsi-big-2026-ringan.geojson",encoding="utf-8"))
 prov=DATA["prov"]
 geoms={}
 for ft in g["features"]:
  name=ft["properties"]["nama_prov"];name=ALIAS.get(name,name)
  geoms[name]=shape(ft["geometry"])
 assert set(geoms)==set(prov),(set(geoms)^set(prov))
 bins=[(0,5,PG,"< 5"),(5,20,PB,"5–< 20"),(20,50,"#B5D3EE","20–< 50"),(50,100,BLUE,"50–< 100"),(100,1e9,"#5D94C5","≥ 100")]
 def color(p):
  v=prov[p]["Lampiran 1"]/1e6
  for lo,hi,c,_ in bins:
   if lo<=v<hi:return c
 f.text(56,120,"Perjalanan menurut provinsi asal (juta):",16,600,INK2)
 x=365
 for lo,hi,c,l in bins:
  f.rect(x,107,22,16,c,"#94A3B8",.6);f.text(x+30,120,l,15,400,INK2);x+=30+E.tw(l,15)+28
 f.line(x+10,115,x+55,115,"#9D5874",3);f.arrow(x+10,115,x+60,115,"#9D5874",10)
 f.text(x+70,120,"Aliran antarprovinsi utama (warna berbeda per rute)",15,400,INK2)

 flows=[r for r in DATA["flows"] if r["asal"] in prov and r["tujuan"] in prov]
 top=[r for r in flows[:10]]
 extra=[]
 # Largest flows outside Java, one per island group, to show other corridors.
 group={p:gg for gg,ps in DATA["groups"].items() for p in ps}
 seen=set()
 for r in flows:
  a,b=r["asal"],r["tujuan"]
  if group[a]=="Jawa" and group[b]=="Jawa":continue
  key=tuple(sorted([group[a],group[b]]))
  if key not in seen:
   seen.add(key);extra.append(r)
 shown=top+extra

 def projection(bounds,rect):
  lon0,lat0,lon1,lat1=bounds;x0,y0,x1,y1=rect
  sc=min((x1-x0)/(lon1-lon0),(y1-y0)/(lat1-lat0))
  ox=x0+((x1-x0)-(lon1-lon0)*sc)/2
  oy=y0+((y1-y0)-(lat1-lat0)*sc)/2
  return lambda lon,lat:(ox+(lon-lon0)*sc,oy+(lat1-lat)*sc)

 centers={}
 for p,geom in geoms.items():
  if geom.geom_type=="MultiPolygon":
   main=max(geom.geoms,key=lambda q:q.area)
  else:main=geom
  pt=main.representative_point()
  centers[p]=(pt.x,pt.y)

 def drawmap(P,clipid,rect,tol):
  x0,y0,x1,y1=rect
  f.defs.append(f'<clipPath id="{clipid}"><rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}"/></clipPath>')
  f.add(f'<g clip-path="url(#{clipid})">')
  for p,geom in geoms.items():
   gg=transform(lambda xx,yy,zz=None:P(xx,yy),geom).simplify(tol,preserve_topology=True)
   polys=list(gg.geoms) if gg.geom_type=="MultiPolygon" else [gg]
   ds=[]
   for poly in polys:
    if poly.is_empty or poly.geom_type!="Polygon":continue
    for ring in [poly.exterior,*poly.interiors]:
     co=list(ring.coords)
     ds.append("M "+" L ".join(f"{a:.1f},{b:.1f}" for a,b,*_ in co)+" Z")
   f.path(" ".join(ds),color(p),"#FFFFFF",.8,'fill-rule="evenodd"')
  f.add("</g>")

 def drawflow(P,r,idx,main=False):
  a=P(*centers[r["asal"]]);b=P(*centers[r["tujuan"]])
  dx,dy=b[0]-a[0],b[1]-a[1];dist=math.hypot(dx,dy)
  # curve to the left of direction, separating reciprocal flows
  bend=.22 if main else .20
  cx=(a[0]+b[0])/2-dy*bend
  cy=(a[1]+b[1])/2+dx*bend
  col=ROUTE_COLORS[idx % len(ROUTE_COLORS)]
  sw=1.5+4.0*r["perjalanan"]/flows[0]["perjalanan"]
  f.path(f"M{a[0]:.1f},{a[1]:.1f} Q{cx:.1f},{cy:.1f} {b[0]:.1f},{b[1]:.1f}", "none",col,round(sw,2),'stroke-opacity="0.85" stroke-linecap="round"')
  # shorten arrow slightly? endpoint at center
  tx=b[0]-cx;ty=b[1]-cy
  f.arrow(b[0]-tx*.08,b[1]-ty*.08,b[0],b[1],col,10)
  f.circle(a[0],a[1],3.5,"#FFFFFF",col,1.5)

 rect=(56,145,1744,755)
 P=projection((94.5,-11.3,141.3,6.3),rect)
 drawmap(P,"mainmap",rect,.6)
 # Draw only non-Java flows on main map to avoid clutter; Java flows appear in inset.
 for i,r in enumerate(shown):
  if i>=10:drawflow(P,r,i,True)

 # province numbering follows geographic west-to-east order of geojson
 order=list(geoms)
 nums={p:i+1 for i,p in enumerate(order)}
 # Label provinces on main map with numbers; Java labels go to inset.
 java=set(DATA["groups"]["Jawa"])
 for p in order:
  if p in java:continue
  x,y=P(*centers[p])
  v=prov[p]["Lampiran 1"]/1e6
  f.circle(x,y,12,"#FFFFFF","#64748B",.8)
  f.text(x,y+4.5,str(nums[p]),12.5,600,INK,"middle")

 # Indicate Java area
 j1=P(105.0,-5.7);j2=P(114.8,-8.9)
 f.rect(j1[0],j1[1],j2[0]-j1[0],j2[1]-j1[1],"none","#475569",1.2,'stroke-dasharray="5 4"')
 f.text((j1[0]+j2[0])/2,j2[1]+22,"Jawa: lihat peta sisipan",14.5,500,INK2,"middle",halo=True)

 # bottom left inset
 f.line(56,775,1744,775,RULE,1)
 f.text(56,810,"Peta Sisipan Jawa: Sepuluh Aliran Antarprovinsi Terbesar",20,600)
 ir=(56,830,900,1135)
 J=projection((105.0,-8.95,114.85,-5.75),ir)
 f.rect(ir[0],ir[1],ir[2]-ir[0],ir[3]-ir[1],"#FCFCFD",LIGHT,1)
 drawmap(J,"java",ir,.4)
 f.add('<g clip-path="url(#java)">')
 for i,r in enumerate(top):drawflow(J,r,i,False)
 f.add("</g>")
 # Java labels placed manually around provinces
 jlabels={
 "Banten":(105.85,-5.98),
 "DKI Jakarta":(107.35,-5.98),
 "Jawa Barat":(107.5,-8.65),
 "Jawa Tengah":(110.1,-5.98),
 "DI Yogyakarta":(110.5,-8.65),
 "Jawa Timur":(113.0,-8.65),
 }
 for p,(lon,lat) in jlabels.items():
  x,y=J(lon,lat);cx,cy=J(*centers[p])
  f.line(cx,cy,x,y+(-13 if lat<centers[p][1] else 5),"#64748B",1)
 for p,(lon,lat) in jlabels.items():
  x,y=J(lon,lat)
  f.text(x,y,f"{nums[p]}. {p}",15,600,INK,"middle",halo=True)

 # right: flow table
 f.text(940,810,"Aliran Antarprovinsi yang Ditampilkan",20,600)
 cols=[(940,shown[:8]),(1350,shown[8:])]
 # Use two columns to fit all flows
 for ci,(xx,rr) in enumerate(cols):
  start=0 if ci==0 else 8
  f.text(xx,842,"Asal → tujuan",14.5,600,INK2)
  f.text(xx+385,842,"Juta",14.5,600,INK2,"end")
  f.line(xx,852,xx+385,852,RULE,1)
  for k,r in enumerate(rr):
   i=start+k;y=877+k*32
   col=ROUTE_COLORS[i % len(ROUTE_COLORS)]
   f.line(xx,y-5,xx+18,y-5,col,3.8)
   short={"Kalimantan Selatan":"Kal. Selatan","Kalimantan Tengah":"Kal. Tengah","Sumatera Barat":"Sum. Barat","Sumatera Utara":"Sum. Utara"}
   label=short.get(r["asal"],r["asal"])+" → "+short.get(r["tujuan"],r["tujuan"])
   f.text(xx+24,y,label,14.5,400,INK)
   f.text(xx+385,y,n(r["perjalanan"]/1e6,2),14.5,500,INK,"end")
   f.line(xx,y+9,xx+385,y+9,LIGHT,.8)

 # province index
 f.line(56,1155,1744,1155,RULE,1)
 # This layout may be too cramped; adjust after checking.
 rows=[]
 # We'll place index in 5 columns x 8 rows
 for i,p in enumerate(order):
  ci=i//8;ri=i%8
  xx=56+ci*340;y=1180+ri*25
  f.rect(xx,y-11,12,12,color(p),"#94A3B8",.5)
  f.text(xx+20,y,f"{nums[p]}. {p}",13.5,400,INK)
  f.text(xx+318,y,n(prov[p]["Lampiran 1"]/1e6,2),13.5,600,INK,"end")
  rows.append(dict(jenis="provinsi asal",nomor_peta=nums[p],provinsi_asal=p,provinsi_tujuan="",tahun=2025,jumlah_perjalanan=int(prov[p]["Lampiran 1"]),pangsa_nasional_pct=round(prov[p]["Lampiran 1"]/1200332559*100,2)))
 for r in shown:
  rows.append(dict(jenis="aliran antarprovinsi",nomor_peta="",provinsi_asal=r["asal"],provinsi_tujuan=r["tujuan"],tahun=2025,jumlah_perjalanan=int(r["perjalanan"]),pangsa_nasional_pct=round(r["perjalanan"]/1200332559*100,2)))
 f.save("Daftar bernomor menunjukkan perjalanan menurut provinsi asal (juta). Total nasional 1.200,33 juta perjalanan; 70,99% berlangsung di dalam provinsi asal. Aliran yang ditampilkan terdiri atas sepuluh aliran terbesar serta aliran terpilih dari luar Jawa. Garis menghubungkan titik wakil provinsi, bukan rute perjalanan sebenarnya.",
 "BPS, Statistik Wisatawan Nusantara 2025, Lampiran 1 dan Lampiran 34; Badan Informasi Geospasial (BIG), batas provinsi 2026, diolah.",rows)

def v15():
 f=Fig("V-15_komposisi-skor-4a-13-destinasi","Komposisi Skor Kesiapan 4A pada 13 Destinasi Prioritas",1600,1230)
 comps=[("Daya tarik (attraction)",BLUE),("Amenitas (amenity)",SAGE),("Aksesibilitas (accessibility)",AMBER),("Layanan pendukung (ancillary)",ROSE)]
 f.legend(comps)
 levels=[("Siap Jual","Level 1 – Siap Jual"),("Berkembang","Level 2 – Berkembang"),("Bertumbuh","Level 3 – Bertumbuh / Rintisan")]
 L,R=420,1450
 X=lambda v:L+v/80*(R-L)
 y=150
 rows=[]
 plot=[]
 for lev,title in levels:
  f.text(56,y+18,title,17,700,INK)
  f.line(56,y+29,380,y+29,RULE,1)
  y+=40
  for d in [d for d in DATA["dest"] if d["level"]==lev]:
   plot.append((y,d));y+=57
  y+=12
 B=y-5
 # grid behind bars: insert grid elements before? draw grid only outside is hard.
 # Add grid by inserting at beginning after header.
 before=len(f.e)
 for t in range(0,81,10):
  f.line(X(t),145,X(t),B,LIGHT if t else "#64748B",1)
  f.text(X(t),B+27,str(t),15,400,INK2,"middle")
 grid=f.e[before:];del f.e[before:]
 f.e[2:2]=grid
 f.text(R+48,140,"Skor total",15,600,INK,"middle")
 for y,d in plot:
  name=d["nama"].replace("Borobudur-Yogyakarta-Prambanan","Borobudur–Yogyakarta–Prambanan").replace("Lombok-Gili Tramena","Lombok–Gili Tramena").replace("Bromo-Tengger-Semeru","Bromo–Tengger–Semeru")
  f.text(380,y+27,name,17,500,INK,"end")
  x=L
  for (lab,col),v in zip(comps,d["skor"]):
   w=v/4/80*(R-L)
   f.rect(x,y,w,40,col,"#FFFFFF",1.2)
   f.text(x+w/2,y+26,n(v,1),14.5,500,INK,"middle")
   x+=w
  f.text(x+14,y+27,n(d["total"],1),17,700,INK)
  rows.append(dict(destinasi=name,tingkat_kesiapan=dict(levels)[d["level"]],daya_tarik=d["skor"][0],amenitas=d["skor"][1],aksesibilitas=d["skor"][2],layanan_pendukung=d["skor"][3],skor_total=d["total"]))
 f.text((L+R)/2,B+53,"Skor kesiapan (0–100)",15,400,INK2,"middle")
 f.save("Angka di dalam batang adalah skor setiap aspek (0–100). Skor total merupakan rata-rata keempat aspek dengan bobot masing-masing 25%. Destinasi dikelompokkan menurut tingkat kesiapan.",
 "BPS; Kementerian Pariwisata, Pedoman Strategi Pemasaran Pariwisata 2025; Renstra Kementerian Pariwisata 2025–2029; ulasan daring wisatawan, diolah.",rows)

def v16():
 f=Fig("V-16_kuadran-popularitas-dtw","Kuadran Popularitas Daya Tarik Wisata bagi Wisatawan Mancanegara dan Nusantara",1600,1200)
 d={}
 for r in DATA["pop"]:
  d.setdefault(r["nama"],dict(nama=r["nama"],destinasi=r["destinasi"]))[r["segmen"]]=r
 ds=list(d.values())
 maxa=max(r["Wisman"]["vol"] for r in ds);maxb=max(r["Wisnus"]["vol"] for r in ds)
 for r in ds:
  r["a"]=r["Wisman"]["vol"]/maxa*100
  r["b"]=r["Wisnus"]["vol"]/maxb*100
 L,R,T,B=145,1535,175,1025
 lo,hi=math.log10(.1),math.log10(160)
 X=lambda v:L+(math.log10(v)-lo)/(hi-lo)*(R-L)
 Y=lambda v:B-(math.log10(v)-lo)/(hi-lo)*(B-T)
 f.legend([("Populer bagi kedua pasar",BLUE,"circle"),("Populer hanya bagi wisman",SAGE,"circle"),("Populer hanya bagi wisnus",AMBER,"circle"),("Belum populer bagi kedua pasar",SLATE,"circle")])
 f.rect(X(10),T,R-X(10),Y(10)-T,"#F5F9FD")
 f.rect(L,T,X(10)-L,Y(10)-T,"#F5FBF8")
 f.rect(X(10),Y(10),R-X(10),B-Y(10),"#FFFBF2")
 for t,l in [(.1,"0,1"),(1,"1"),(10,"10"),(100,"100")]:
  f.line(X(t),T,X(t),B,LIGHT,1);f.text(X(t),B+29,l,15,400,INK2,"middle")
  f.line(L,Y(t),R,Y(t),LIGHT,1);f.text(L-14,Y(t)+5,l,15,400,INK2,"end")
 f.line(L,B,R,B,"#64748B");f.line(L,T,L,B,"#64748B")
 f.line(X(10),T,X(10),B,"#475569",1.5,"7 5")
 f.line(L,Y(10),R,Y(10),"#475569",1.5,"7 5")
 f.text((L+R)/2,B+59,"Indeks popularitas pencarian wisatawan nusantara (skala logaritmik)",16,600,INK,"middle")
 f.add(f'<text transform="translate(65 {(T+B)/2}) rotate(-90)" text-anchor="middle" font-family="{E.FAM}" font-size="16" font-weight="600" fill="{INK}">Indeks popularitas pencarian wisatawan mancanegara (skala logaritmik)</text>')
 counts=[0,0,0,0]
 for r in ds:
  k=0 if r["a"]>=10 and r["b"]>=10 else 1 if r["a"]>=10 else 2 if r["b"]>=10 else 3
  r["k"]=k;counts[k]+=1
 names=["Populer bagi kedua pasar","Populer hanya bagi wisman","Populer hanya bagi wisnus","Belum populer bagi kedua pasar"]
 f.text(R-15,T+29,f"{names[0]} ({counts[0]})",16,600,INK2,"end",halo=True)
 f.text(L+15,T+29,f"{names[1]} ({counts[1]})",16,600,INK2,halo=True)
 f.text(R-15,B-16,f"{names[2]} ({counts[2]})",16,600,INK2,"end",halo=True)
 f.text(L+15,B-16,f"{names[3]} ({counts[3]})",16,600,INK2,halo=True)
 cols=[BLUE,SAGE,AMBER,SLATE]
 f.obstacles=[]
 for r in ds:
  x,y=X(r["b"]),Y(r["a"])
  f.circle(x,y,9,cols[r["k"]],"#475569",1.1)
  f.obstacles.append((x-10,y-10,x+10,y+10,r["nama"]))
 short={"Komodo Island / Pulau Komodo":"Pulau Komodo","Gili Islands / Pulau Gili":"Kepulauan Gili"}
 rows=[]
 for r in ds:
  if r["nama"]=="Prambanan":
   f.text(X(r["b"])-16,Y(r["a"])-17,"Prambanan",16,500,INK,"end",halo=True)
  elif r["nama"]=="Kawah Ijen":
   f.text(X(r["b"])+17,Y(r["a"])+17,"Kawah Ijen",16,500,INK,"start",halo=True)
  else:
   f.auto_label(X(r["b"]),Y(r["a"]),short.get(r["nama"],r["nama"]),11,16,500,(L+4,T+4,R-4,B-4))
  rows.append(dict(daya_tarik_wisata=short.get(r["nama"],r["nama"]),destinasi=r["destinasi"],pencarian_bulanan_wisman=r["Wisman"]["vol"],pencarian_bulanan_wisnus=r["Wisnus"]["vol"],indeks_wisman=round(r["a"],2),indeks_wisnus=round(r["b"],2),kelas_wisman=r["Wisman"]["kelas"],kelas_wisnus=r["Wisnus"]["kelas"],kuadran=names[r["k"]]))
 f.save("Indeks = volume pencarian bulanan dibagi volume tertinggi pada pasar yang sama × 100 (wisman: Ubud; wisnus: Dieng). Garis putus-putus pada indeks 10 merupakan ambang kategori Populer. Data wisman mencakup 14 pasar; data wisnus mencakup Indonesia.",
 "Semrush, rata-rata volume pencarian bulanan, diolah.",rows)

def v17():
 f=Fig("V-17_faktor-internal-eksternal-pemasaran","Faktor Internal dan Eksternal Pemasaran Pariwisata Indonesia",1600,1100)
 quads=[
 ("Kekuatan","Faktor internal",SAGE,PS,[
 ("Target volume 2025 terlampaui","Kunjungan wisman 15,39 juta dan perjalanan wisnus 1,20 miliar."),
 ("Daya saing dan sumber daya wisata","Peringkat TTDI naik dari 32 menjadi 22; Indonesia peringkat pertama GMTI."),
 ("Kesadaran merek di pasar nusantara","BAI nusantara 3,80, lebih tinggi daripada BAI mancanegara 2,49."),
 ("Kekuatan Bali","Indonesia menempati peringkat pertama di pasar Australia di antara negara pesaing.")]),
 ("Kelemahan","Faktor internal",ROSE,PR,[
 ("Nilai tambah ekonomi menurun","Kontribusi PDB pariwisata 3,97%; pengeluaran per kunjungan wisman turun 9,0%."),
 ("Kesiapan destinasi belum merata","Hanya tiga destinasi yang masuk Level 1 – Siap Jual, yaitu Bali, Borobudur–Yogyakarta–Prambanan, dan Greater Jakarta."),
 ("Ingatan merek mancanegara rendah","Komponen ingatan merek (recall) mancanegara sebesar 1,54."),
 ("Layanan dan infrastruktur tertinggal","Skor layanan dan infrastruktur pariwisata TTDI 2024 sebesar 1,90.")]),
 ("Peluang","Faktor eksternal",BLUE,PB,[
 ("Pertumbuhan pasar nusantara","Perjalanan wisnus tumbuh 17,55% pada 2025."),
 ("Minat wisata yang meningkat","Wisata bahari, perkotaan, kuliner, dan perdesaan semakin banyak dilakukan wisman."),
 ("Pasar dengan lama tinggal dan belanja tinggi","Wisman Eropa tinggal lama; wisman Korea Selatan dan Jepang berbelanja harian tinggi."),
 ("Pencarian destinasi yang belum banyak dikenal","Sebagian wisatawan mencari destinasi yang lebih tenang dan bernilai sesuai biaya.")]),
 ("Ancaman","Faktor eksternal",AMBER,PA,[
 ("Pertumbuhan pesaing lebih cepat","Pada 2025, kedatangan ke Vietnam tumbuh 20,4% dan Malaysia 11,2%; Indonesia 10,8%."),
 ("Konektivitas udara pesaing","Thailand memiliki hampir dua kali lipat kapasitas kursi penerbangan internasional Indonesia."),
 ("Ketergantungan pada Bali","Bali menjadi tujuan 42,47% kunjungan wisman pada 2025."),
 ("Perlambatan dan ketidakpastian global","Pertumbuhan wisman melambat menjadi 1,65% pada Juni–Oktober 2026; konflik geopolitik menekan perjalanan jarak jauh.")])
 ]
 rows=[]
 W=(1600-112-40)/2
 for i,(title,kind,col,pale,items) in enumerate(quads):
  x=56+(i%2)*(W+40);y=115+(i//2)*445
  f.rect(x,y,W,8,col)
  f.text(x,y+45,title,25,700,INK)
  f.text(x+W,y+43,kind,16,400,INK2,"end")
  f.line(x,y+60,x+W,y+60,RULE,1)
  for j,(h,t) in enumerate(items):
   yy=y+94+j*82
   f.circle(x+6,yy-6,4,col,col,0)
   f.text(x+22,yy,h,18,600,INK)
   f.para(x+22,yy+26,t,W-30,16,400,INK2,1.3)
   rows.append(dict(faktor=title,jenis=kind,temuan=h,uraian=t))
 f.save("TTDI = Indeks Pengembangan Pariwisata; GMTI = Indeks Pariwisata Muslim Global; BAI = Indeks Kesadaran Merek.",
 "BPS, 2024–2026; WEF, Travel & Tourism Development Index 2024; Kementerian Pariwisata, Laporan BAI 2025 dan Pedoman Strategi Pemasaran Pariwisata 2025; UN Tourism; otoritas pariwisata negara pesaing, diolah.",rows)

if __name__=="__main__":
 for code,fn in [("13",v13),("15",v15),("16",v16),("17",v17)]:
  if selected(code):fn()
 finish()
