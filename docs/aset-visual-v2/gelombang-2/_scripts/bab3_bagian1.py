#!/usr/bin/env python3
from bab3_dasar import *

def v18():
 f=F("V-18_kerangka-formulasi-strategi-v2","Kerangka Formulasi Strategi Pemasaran Pariwisata",1600)
 # top analysis
 f.rect(56,110,1488,62,PG)
 f.cell(56,110,1488,62,"Analisis Situasi Pemasaran Pariwisata",21,700,INK,"middle")
 f.line(800,172,800,192,INK2,1.4)
 f.line(428,192,1172,192,INK2,1.4)
 f.arrowline(428,192,428,212);f.arrowline(1172,192,1172,212)
 branches=[
 ("Wisatawan Mancanegara",BLUE,PB,[
 ("Fokus Pasar","15 negara fokus: 7 Pasar Utama dan 8 Pasar Potensial"),
 ("Fokus Minat","5 Minat Utama dan 9 Minat Potensial")]),
 ("Pasar Nusantara",AMBER,PA,[
 ("Fokus Pasar","38 provinsi asal: 5 Pasar Utama dan 33 Pasar Potensial"),
 ("Fokus Minat","4 Minat Utama, dengan kuliner sebagai minat pendamping dan edukasi sebagai minat bawaan")])]
 for i,(title,col,pale,items) in enumerate(branches):
  x=56+i*764
  f.rect(x,214,724,190,"#FFFFFF",RULE)
  f.rect(x,214,724,48,pale)
  f.cell(x,214,724,48,title,20,700,INK,"middle")
  for j,(a,b) in enumerate(items):
   yy=278+j*60
   f.text(x+22,yy+22,a,17,700)
   f.para(x+180,yy+22,b,520,17,400,INK2,1.25)
 f.line(428,404,428,426,INK2,1.4);f.line(1172,404,1172,426,INK2,1.4)
 f.line(428,426,1172,426,INK2,1.4);f.arrowline(800,426,800,448)
 f.rect(56,450,1488,132,"#FFFFFF",RULE)
 f.rect(56,450,250,132,PS)
 f.cell(56,450,250,132,"Fokus Produk",21,700,INK,"middle")
 prods=[("13 Destinasi Prioritas","Kesiapan 4A: Level 1 – Siap Jual, Level 2 – Berkembang, dan Level 3 – Bertumbuh / Rintisan"),
 ("Destinasi Alternatif","5 destinasi alternatif dan 8 kota populer non-prioritas"),
 ("Daya Tarik Wisata","Popularitas: Populer, Dikenal, dan Tumbuh")]
 for j,(a,b) in enumerate(prods):
  x=330+j*404
  f.text(x,486,a,18,700)
  f.para(x,514,b,370,16,400,INK2,1.3)
 f.arrowline(800,582,800,608)
 f.rect(56,610,1488,46,PG)
 f.cell(56,610,1488,46,"Empat Langkah Perumusan Strategi Pemasaran",20,700,INK,"middle")
 steps=["Pencocokan Produk dan Pasar","Aktivitas Pemasaran menurut Tahap Funnel","Kanal Promosi","Kanal Distribusi"]
 w=(1488-3*42)/4
 for j,s in enumerate(steps):
  x=56+j*(w+42)
  f.rect(x,668,w,76,"#FFFFFF",RULE)
  f.circle(x+32,706,16,PB,"#2B5F8A",1)
  f.text(x+32,712,str(j+1),16,700,INK,"middle")
  f.cell(x+50,668,w-54,76,s,17,600)
  if j<3:f.arrowline(x+w+7,706,x+w+35,706)
 for j in range(4):
  cx=56+j*(w+42)+w/2
  f.line(cx,744,cx,756,INK2,1.4)
 f.line(56+w/2,756,56+3*(w+42)+w/2,756,INK2,1.4)
 f.arrowline(800,756,800,770)
 f.rect(56,772,1488,62,PR)
 f.cell(56,772,1488,62,"Rangkuman Strategi Pemasaran per Negara dan per Kelompok Pasar Nusantara",20,700,INK,"middle")
 rows=[
 dict(tahap="Analisis situasi",pasar="Kedua pasar",uraian="Analisis situasi pemasaran pariwisata"),
 dict(tahap="Fokus pasar dan minat",pasar="Wisatawan mancanegara",uraian="15 negara fokus: 7 Pasar Utama dan 8 Pasar Potensial; 5 Minat Utama dan 9 Minat Potensial"),
 dict(tahap="Fokus pasar dan minat",pasar="Pasar Nusantara",uraian="38 provinsi asal: 5 Pasar Utama dan 33 Pasar Potensial; 4 Minat Utama; kuliner sebagai minat pendamping; edukasi sebagai minat bawaan"),
 dict(tahap="Fokus produk",pasar="Kedua pasar",uraian="13 destinasi prioritas, 5 destinasi alternatif, 8 kota populer non-prioritas, dan daya tarik wisata"),
 *[dict(tahap=f"Langkah {i+1}",pasar="Kedua pasar",uraian=s) for i,s in enumerate(steps)],
 dict(tahap="Rangkuman",pasar="Kedua pasar",uraian="Rangkuman strategi pemasaran per negara dan per kelompok Pasar Nusantara")]
 f.done(834,"Kerangka ini merupakan opsi alur perumusan strategi bagi wisatawan mancanegara dan wisatawan nusantara. Promosi bagi pasar Rusia dapat dipertimbangkan bagi wisatawan liburan murni.",
 PED+"; "+REN+", diolah.",rows)

def v20():
 f=F("V-20_pangsa-nilai-belanja-15-negara","Pangsa Nilai Belanja 15 Negara Wisatawan Mancanegara, 2025",1600)
 d=sorted(rd(G1+"/V-19_pembagian-15-negara-fokus.csv"),key=lambda r:-float(r["pangsa_nilai_nasional_pct"]))
 f.legend([("Pasar Utama (7 negara)",BLUE),("Pasar Potensial (8 negara)",AMBER),("Ambang 5%",INK2,"dash")])
 L,R=300,1230;X=lambda v:L+v/18*(R-L)
 T=180;rh=47;B=T+15*rh
 f.text(1390,T-20,"Nilai belanja (USD juta)",15,600,INK,"end")
 f.text(1544,T-20,"Kunjungan",15,600,INK,"end")
 for t in [0,2,4,6,8,10,12,14,16,18]:
  f.line(X(t),T-4,X(t),B,LIGHT if t else "#64748B")
  f.text(X(t),B+27,f"{t}%",15,400,INK2,"middle")
 rows=[]
 for i,r in enumerate(d):
  y=T+i*rh;v=float(r["pangsa_nilai_nasional_pct"]);main=r["kelompok_pasar"]=="Utama"
  name=r["negara"]+(" (liburan murni)" if r["negara"]=="Rusia" else "")
  f.text(L-18,y+29,name,16 if r["negara"]!="Rusia" else 15,500,INK,"end")
  f.rect(L,y+9,X(v)-L,29,BLUE if main else AMBER)
  # place label outside; if crossing threshold, put after threshold
  lx=X(v)+10
  if v<5 and X(v)+10+65>X(5):lx=X(5)+10
  f.text(lx,y+30,n(v,2)+"%",16,600,INK,halo=True)
  f.text(1390,y+30,n(float(r["nilai_pasar_usd_juta"]),2),16,400,INK2,"end")
  f.text(1544,y+30,n(int(r["kunjungan_2025"])),16,400,INK2,"end")
  rows.append(dict(peringkat=i+1,negara=r["negara"],kelompok_pasar="Pasar "+r["kelompok_pasar"],kunjungan_2025=int(r["kunjungan_2025"]),nilai_belanja_2025_usd_juta=float(r["nilai_pasar_usd_juta"]),pangsa_nilai_nasional_pct=v))
 f.line(X(5),T-8,X(5),B,INK2,1.6,"7 5")
 f.text(X(5),T-16,"Ambang 5%",15,600,INK,"middle")
 f.text((L+R)/2,B+55,"Pangsa terhadap total nilai belanja wisatawan mancanegara di Indonesia",16,600,INK,"middle")
 y=B+80
 for i,(lab,col,pale) in enumerate([("Utama",BLUE,PB),("Potensial",AMBER,PA)]):
  rr=[r for r in rows if r["kelompok_pasar"]=="Pasar "+lab]
  x=56+i*754
  f.rect(x,y,734,64,pale)
  f.text(x+20,y+39,f"Pasar {lab}",18,700)
  f.text(x+714,y+39,f"{n(sum(r['pangsa_nilai_nasional_pct'] for r in rr),2)}%  |  USD {n(sum(r['nilai_belanja_2025_usd_juta'] for r in rr),2)} juta",18,600,INK,"end")
 f.done(y+64,"Pasar Utama memiliki pangsa nilai belanja sekurang-kurangnya 5% dari total nilai belanja wisatawan mancanegara pada 2025. Jumlah pangsa kelompok dihitung dari angka yang telah dibulatkan. Promosi bagi Rusia dapat dipertimbangkan bagi wisatawan liburan murni.",
 "BPS, Statistik Kunjungan Wisatawan Mancanegara 2025 dan Statistik Pengeluaran Wisatawan Mancanegara 2025, diolah.",rows)

def v21():
 f=F("V-21_profil-klasifikasi-15-negara","Profil dan Klasifikasi 15 Negara Wisatawan Mancanegara",1600)
 bai={("Inggris" if r["negara"]=="Inggris Raya" else r["negara"]):r for r in js("bai")}
 fun={("Inggris" if r["nama_negara"]=="Inggris Raya" else r["nama_negara"]):r for r in js("funnel")}
 v19={r["negara"]:r for r in rd(G1+"/V-19_pembagian-15-negara-fokus.csv")}
 regions={"Manca I":"Manca I — ASEAN, Asia Tengah, dan Asia Selatan","Manca II":"Manca II — Asia Timur, Australia, dan Oseania","Manca III":"Manca III — Eropa, Timur Tengah, Amerika, dan Afrika"}
 headers=["Negara","Status Pasar","Kunjungan 2025","Pangsa Nilai Belanja 2025","BAI 2025","Rute Langsung 2025","Kondisi Rute Langsung"]
 widths=[260,180,180,230,130,180,328]
 vals=[];rows=[];groups={}
 for g,title in regions.items():
  groups[len(vals)]=(title,PG)
  for c in ORDER:
   if fun[c]["kelompok_pasar_kemenpar"]!=g:continue
   main=c in MAIN;b=bai.get(c);r=fun[c];v=v19[c]
   nr=int(r["jumlah_rute_langsung"])
   cond="Memadai" if r.get("konteks_konektivitas")=="Rute langsung memadai" else "Terbatas" if r.get("konteks_konektivitas")=="Rute langsung tipis" else "Terutama melalui hub"
   if nr==0:cond="Tidak tercatat; melalui hub"
   vals.append([c+(" (liburan murni)" if c=="Rusia" else ""),"Pasar Utama" if main else "Pasar Potensial",n(int(v["kunjungan_2025"])),n(float(v["pangsa_nilai_nasional_pct"]),2)+"%",n(float(b["bai_skor"]),2) if b else "—",n(nr),cond])
   rows.append(dict(negara=c,kelompok_pasar_kemenpar=title,status_pasar="Pasar Utama" if main else "Pasar Potensial",kunjungan_2025=int(v["kunjungan_2025"]),pangsa_nilai_belanja_2025_pct=float(v["pangsa_nilai_nasional_pct"]),bai_2025=b["bai_skor"] if b else "",rute_langsung_2025=nr,kondisi_rute_langsung=cond,catatan="Promosi dapat dipertimbangkan bagi wisatawan liburan murni" if c=="Rusia" else ""))
 def fill(i,j):
  if j==1:return PB if vals[i][1]=="Pasar Utama" else PA
 y=table(f,112,widths,headers,vals,16,["start","middle","end","end","middle","middle","start"],fill,groups,minh=47,headh=64)
 f.done(y,"BAI = Indeks Kesadaran Merek; rata-rata wisatawan mancanegara 2,49. Tanda — berarti BAI 2025 Rusia tidak tersedia; BAI Uni Emirat Arab berasal dari 121 responden. Angka rute langsung merupakan jumlah rute tercatat pada data 2025. Konektivitas merupakan bahan pertimbangan dan tidak mengubah status pasar.",
 "BPS, 2025; Kementerian Pariwisata, Laporan BAI 2025; Kementerian Perhubungan, Statistik Angkutan Udara 2025; "+REN+", diolah.",rows,(headers,vals))

def v22():
 f=F("V-22_minat-wisatawan-mancanegara","Minat Wisatawan Mancanegara, 2025",1600)
 d=[r for r in js("minat") if r["segmen_pasar"]=="Wisman"]
 f.legend([("Minat Utama (5 minat)",BLUE),("Minat Potensial (9 minat)",AMBER),("Ambang 30%",INK2,"dash")])
 L,R=330,1510;X=lambda v:L+v/70*(R-L)
 T=166;rh=47;B=T+len(d)*rh
 for t in range(0,71,10):
  f.line(X(t),T-5,X(t),B,LIGHT if t else "#64748B")
  f.text(X(t),B+28,f"{t}%",15,400,INK2,"middle")
 f.line(X(30),T-8,X(30),B,INK2,1.6,"7 5")
 f.text(X(30),T-16,"Ambang 30%",15,600,INK,"middle")
 rows=[]
 for i,r in enumerate(d):
  name="Kuliner" if r["nama_entitas"].lower().startswith("gastro") else r["nama_entitas"]
  v=float(re.search(r"PES 2025 \((\d+,\d+)%\)",r["alasan"]).group(1).replace(",","."))
  main=r["status_klasifikasi"]=="Utama";y=T+i*rh
  label=name+(" (pendamping)" if name=="Kuliner" else "")
  f.text(L-18,y+30,label,17,500,INK,"end")
  f.rect(L,y+8,X(v)-L,31,BLUE if main else AMBER)
  lx=X(v)+10
  if v<30 and lx+E.tw(n(v,2)+"%",16,600)>X(30)-4:lx=X(30)+10
  f.text(lx,y+30,n(v,2)+"%",16,600,INK,halo=True)
  rows.append(dict(peringkat=i+1,minat=name,klasifikasi="Minat Utama" if main else "Minat Potensial",persentase_2025=v,keterangan="Minat pendamping" if name=="Kuliner" else ""))
 f.text((L+R)/2,B+56,"Persentase wisatawan mancanegara yang melakukan kegiatan wisata",16,600,INK,"middle")
 f.done(B+56,"Minat Utama adalah kegiatan dengan proporsi di atas 30%. Responden dapat memilih lebih dari satu kegiatan. Kuliner (58,34%) juga berperan sebagai minat pendamping. Lima ceruk Pariwisata Naik Kelas Kementerian Pariwisata: kuliner mewah dan eksklusif, bahari, kebugaran (wellness), wastra, serta seni dan desain.",
 "BPS, Statistik Pengeluaran Wisatawan Mancanegara 2025, Lampiran 7; "+PED+", diolah.",rows)

def v24():
 f=F("V-24_perjalanan-vs-populasi-38-provinsi","Perjalanan Wisatawan Nusantara dan Jumlah Penduduk menurut Provinsi Asal, 2025",1600)
 f.legend([("Perjalanan wisnus — Pasar Utama",BLUE,"circle"),("Perjalanan wisnus — Pasar Potensial",SAGE,"circle"),("Jumlah penduduk",AMBER,"square")])
 # Use consistent marker outlines
 T=218;rh=34;B=T+38*rh
 A0,A1=330,790;P0,P1=900,1300
 XA=lambda v:A0+v/240*(A1-A0)
 XP=lambda v:P0+v/60*(P1-P0)
 f.text(56,T-48,"Peringkat dan Provinsi Asal",16,700)
 f.text(A0,T-48,"Perjalanan wisatawan nusantara (juta)",16,700)
 f.text(P0,T-48,"Jumlah penduduk (juta)",16,700)
 f.cell(1320,T-72,100,62,"Peringkat Penduduk",15,700,INK,"middle",pad=4)
 f.cell(1425,T-72,119,62,"Perjalanan per Penduduk",15,700,INK,"middle",pad=4)
 for t in [0,60,120,180,240]:
  f.line(XA(t),T-8,XA(t),B,LIGHT if t else "#64748B")
  f.text(XA(t),B+25,str(t),14,400,INK2,"middle")
 for t in [0,15,30,45,60]:
  f.line(XP(t),T-8,XP(t),B,LIGHT if t else "#64748B")
  f.text(XP(t),B+25,str(t),14,400,INK2,"middle")
 rows=[]
 for i,r in enumerate(PROV):
  y=T+i*rh+rh/2
  trips=int(r["perjalanan_wisnus_2025"]);pop=int(r["penduduk_2025_jiwa"])
  main=i<5;col=BLUE if main else SAGE
  if main:f.rect(56,y-rh/2,262,rh,"#F5F9FD")
  f.text(60,y+5,str(i+1),15,600 if main else 400,INK2)
  f.text(96,y+5,r["provinsi_asal"],16,600 if main else 400,INK)
  xa=XA(trips/1e6);xp=XP(pop/1e6)
  f.line(A0,y,xa,y,col,2.2)
  f.circle(xa,y,6.5,col,"#2B5F8A" if main else "#347F68",1.1)
  f.text(xa+13,y+5,n(trips/1e6,2),14.5,500,INK,halo=True)
  f.line(P0,y,xp,y,AMBER,2.2)
  f.square(xp,y,5.8,AMBER,"#8A6728",1.1)
  f.text(xp+13,y+5,n(pop/1e6,2),14.5,500,INK,halo=True)
  f.text(1370,y+5,r["peringkat_penduduk"],15,400,INK2,"middle")
  f.text(1484,y+5,n(trips/pop,2),15,500,INK,"middle")
  if i==4:f.line(56,y+rh/2,1544,y+rh/2,RULE,1)
  rows.append(dict(peringkat_perjalanan=i+1,provinsi_asal=r["provinsi_asal"],kelompok_pasar="Pasar Utama" if main else "Pasar Potensial",perjalanan_wisnus_2025=trips,penduduk_2025_jiwa=pop,peringkat_penduduk=int(r["peringkat_penduduk"]),pangsa_perjalanan_pct=round(trips/1200332559*100,2),pangsa_penduduk_pct=round(pop/284438800*100,2),perjalanan_per_penduduk=round(trips/pop,2)))
 f.done(B+28,"Provinsi diurutkan menurut jumlah perjalanan wisatawan nusantara; lima provinsi teratas merupakan Pasar Utama. Kedua grafik menggunakan skala masing-masing. Jumlah penduduk merupakan proyeksi pertengahan tahun 2025. Rata-rata nasional 4,22 perjalanan per penduduk; rasio ini bukan persentase penduduk yang bepergian.",
 "BPS, Statistik Wisatawan Nusantara 2025; BPS, Statistik Indonesia 2026, Tabel 3.1.1, diolah.",rows)

def v25():
 f=F("V-25_posisi-minat-utama-kuliner-edukasi-wisnus","Posisi Minat Wisatawan Nusantara, 2025",1600)
 f.rect(56,112,1488,46,PB)
 f.cell(56,112,1488,46,"Empat Minat Utama",21,700,INK,"middle")
 main=[("Perkotaan",18.33),("Pegunungan",16.20),("Olahraga dan Kesenian",14.76),("Pedesaan",14.36)]
 w=(1488-3*24)/4
 for i,(name,v) in enumerate(main):
  x=56+i*(w+24)
  f.rect(x,158,w,236,"#FFFFFF",RULE)
  cx=x+w/2;cy=222
  st="#2B5F8A"
  if i==0:
   f.path(f"M{cx-42},{cy+30} V{cy-12} H{cx-16} V{cy+30} M{cx-16},{cy+30} V{cy-34} H{cx+16} V{cy+30} M{cx+16},{cy+30} V{cy-4} H{cx+42} V{cy+30} M{cx-52},{cy+30} H{cx+52}",PB,st,2)
   for dx in [-6,6]:
    for dy in [-20,-6,8]:f.line(cx+dx-2,cy+dy,cx+dx+2,cy+dy,st,2)
  elif i==1:
   f.path(f"M{cx-52},{cy+30} L{cx-12},{cy-32} L{cx+12},{cy+3} L{cx+28},{cy-16} L{cx+54},{cy+30} Z",PB,st,2)
   f.path(f"M{cx-25},{cy-12} L{cx-12},{cy-32} L{cx+1},{cy-12} L{cx-10},{cy-16} L{cx-17},{cy-9} Z","#FFFFFF",st,1.5)
  elif i==2:
   f.circle(cx-20,cy+4,25,PB,st,2)
   f.path(f"M{cx-45},{cy+4} H{cx+5} M{cx-20},{cy-21} C{cx-36},{cy-5} {cx-36},{cy+13} {cx-20},{cy+29} M{cx-20},{cy-21} C{cx-4},{cy-5} {cx-4},{cy+13} {cx-20},{cy+29}","none",st,1.5)
   f.path(f"M{cx+22},{cy+20} V{cy-27} L{cx+49},{cy-34} V{cy+12}", "none",st,2)
   f.circle(cx+16,cy+22,7,PB,st,2);f.circle(cx+43,cy+14,7,PB,st,2)
  else:
   f.path(f"M{cx-48},{cy-2} L{cx-12},{cy-32} L{cx+24},{cy-2} M{cx-38},{cy-8} V{cy+30} H{cx+14} V{cy-8}",PB,st,2)
   f.path(f"M{cx-19},{cy+30} V{cy+8} H{cx-5} V{cy+30}","#FFFFFF",st,1.5)
   f.line(cx+39,cy+30,cx+39,cy-4,st,2);f.circle(cx+39,cy-14,15,PB,st,2)
   f.line(cx-54,cy+30,cx+54,cy+30,st,2)
  f.text(cx,296,name,21,700,INK,"middle")
  f.text(cx,350,n(v,2)+"%",38,700,INK,"middle")
  f.line(cx,394,cx,430,"#64748B",1.3)
 f.line(56+w/2,430,1544-w/2,430,"#64748B",1.3)
 f.line(428,430,428,458,"#64748B",1.3);f.line(1172,430,1172,458,"#64748B",1.3)
 comps=[
 ("Wisata Kuliner","Minat pendamping",43.60,PS,SAGE,"Kuliner paling sering dilakukan dan umumnya menyertai minat lain. Kegiatan kuliner dapat dipertimbangkan sebagai bagian dari berbagai paket wisata."),
 ("Wisata Edukasi","Minat bawaan",3.89,PR,ROSE,"Unsur edukasi melekat pada kunjungan ke daya tarik budaya, seni, alam, dan petualangan. Unsur ini dapat disertakan dalam kegiatan wisata lainnya.")]
 for i,(name,role,v,pale,col,desc) in enumerate(comps):
  x=56+i*764
  f.rect(x,458,724,190,pale)
  f.text(x+26,496,role,17,600,INK2)
  f.text(x+26,538,name,26,700)
  f.text(x+698,530,n(v,2)+"%",42,700,INK,"end")
  f.para(x+26,580,desc,670,17,400,INK2,1.35)
 f.text(56,694,"Minat Potensial",19,700)
 pot=[("Petualangan",11.79),("Bisnis (MICE)",11.72),("Bahari",9.31),("Ekowisata",8.39),("Kesehatan dan Kebugaran",5.37)]
 pw=(1488-4*16)/5
 for i,(name,v) in enumerate(pot):
  x=56+i*(pw+16)
  f.rect(x,712,pw,78,PG)
  f.text(x+pw/2,742,name,16,600,INK,"middle")
  f.text(x+pw/2,772,n(v,2)+"%",19,700,INK,"middle")
 rows=[dict(minat=a,posisi="Minat Utama",persentase_2025=b) for a,b in main]
 rows += [dict(minat="Wisata Kuliner",posisi="Minat pendamping",persentase_2025=43.60),dict(minat="Wisata Edukasi",posisi="Minat bawaan",persentase_2025=3.89)]
 rows += [dict(minat=a,posisi="Minat Potensial",persentase_2025=b) for a,b in pot]
 f.done(790,"Persentase menunjukkan perjalanan wisatawan nusantara yang melakukan setiap kegiatan. Satu perjalanan dapat mencakup lebih dari satu kegiatan. MICE = pertemuan, perjalanan insentif, konferensi, dan pameran.",
 "BPS, Statistik Wisatawan Nusantara 2025, diolah.",rows)

if __name__=="__main__":run(globals())
