#!/usr/bin/env python3
from bab3_bagian4 import *

def rows_of(items):
 return [dict(bagian=a,unsur=b,uraian=c.replace("\n"," ")) for a,b,c in items]

def v42():
 f=F("V-42_diagram-atl-ttl-4-gerbang-ooh","Arsitektur Promosi ATL ke TTL dan Empat Kriteria Seleksi Media Luar Ruang",1600)
 f.text(56,124,"A. Alur Promosi Luas – Terpadu",22,700,INK)
 xs=[56,456,856,1256];w=288
 # use 4 columns spanning 1488
 w=342;gap=40;xs=[56+i*(w+gap) for i in range(4)]
 top=[
 ("Promosi luas (ATL)","Iklan televisi konvensional belum sesuai. Media cetak dan media luar ruang digunakan sangat selektif.",PG),
 ("Promosi terpadu (TTL)","Video promosi berbayar yang tertarget dan media luar ruang selektif, sesuai minat segmen.",PB),
 ("Tautan Pelacakan","Kode QR, tautan pelacakan, halaman kampanye, atau titik pemesanan mitra.",PA),
 ("Indikator Capaian","Keterlibatan audiens, pendaftaran surel, dan konversi penjualan.",PS),
 ]
 for i,(t,b,c) in enumerate(top):
  box(f,xs[i],146,w,150,t,b,c)
  if i<3:f.arrowline(xs[i]+w+5,221,xs[i+1]-5,221)
 f.line(56,326,1544,326,LIGHT)
 f.text(56,366,"B. Empat Kriteria Seleksi Media Luar Ruang (OOH)",22,700,INK)
 f.rect(56,390,1488,48,PG,RULE)
 f.text(800,420,"15 negara wisatawan mancanegara",18,600,INK,"middle")
 gates=[
 ("Kriteria 1","Tahap marketing funnel","Pasar yang masih memerlukan tahap Inspirasi.","8 negara lanjut",PB),
 ("Kriteria 2","Daya tarik unggulan","Volume pencarian paling sedikit 10% dari daya tarik teratas: 8 daya tarik unggulan.","8 negara lanjut",PB),
 ("Kriteria 3","Pencarian di negara sasaran","Informasi daring sudah berlimpah berdasarkan pencarian di negara tersebut.","5 negara lanjut",PB),
 ("Kriteria 4","Kesesuaian minat","Daya tarik sangat sesuai dengan minat khusus segmen sasaran.","5 negara layak selektif",PS),
 ]
 for i,(g,t,b,r,c) in enumerate(gates):
  x=xs[i];y=470
  f.rect(x,y,w,230,c,RULE)
  f.text(x+18,y+32,g,15,600,INK2)
  yy=f.para(x+18,y+66,t,w-36,20,600,INK,1.25)
  f.para(x+18,y+124,b,w-36,16,400,INK2,1.35)
  f.line(x+18,y+188,x+w-18,y+188,"#94A3B8")
  f.text(x+18,y+214,r,16,600,INK)
  if i<3:f.arrowline(x+w+5,y+100,xs[i+1]-5,y+100)
 poly(f,[(xs[0]+w/2,438),(xs[0]+w/2,470)])
 y=730
 f.text(56,y+8,"Hasil seleksi",22,700,INK)
 y+=30
 leftw=900
 f.rect(56,y,leftw,300,"#FFFFFF",RULE)
 f.rect(56,y,leftw,48,PS,RULE)
 f.text(74,y+31,"5 negara layak secara selektif",19,700,INK)
 res=[("Belanda","Borobudur"),("Inggris","Kepulauan Gili dan Pulau Komodo"),("Jerman — non-petualang","Nusa Penida, Kepulauan Gili, dan Pulau Komodo"),("Prancis — non-petualang","Nusa Penida dan Kepulauan Gili"),("Amerika Serikat","Pulau Komodo dan Borobudur")]
 for i,(a,b) in enumerate(res):
  yy=y+48+i*50
  f.text(74,yy+31,a,16.5,600)
  f.text(340,yy+31,b,16.5,400,INK2)
  if i<4:f.line(56,yy+50,56+leftw,yy+50,LIGHT)
 rx=980;rw=564
 f.rect(rx,y,rw,300,"#FFFFFF",RULE)
 f.rect(rx,y,rw,48,PG,RULE)
 f.text(rx+18,y+31,"10 negara belum sesuai",19,700,INK)
 f.para(rx+18,y+80,"Kriteria 1 (7 negara): Malaysia, Singapura, Australia, India, Jepang, Arab Saudi, dan Uni Emirat Arab.",rw-36,16,400,INK,1.4)
 f.para(rx+18,y+151,"Kriteria 3 (3 negara): Tiongkok, Korea Selatan, dan Rusia.",rw-36,16,400,INK,1.4)
 f.para(rx+18,y+222,"Kanal digital tertarget, agen perjalanan daring, maskapai, atau agen perjalanan dapat dipertimbangkan sebagai alternatif.",rw-36,16,400,INK2,1.4)
 data=rows_of([("Arsitektur",t,b) for t,b,c in top]+[("Seleksi OOH",g+" — "+t,b+" "+r) for g,t,b,r,c in gates]+[("Layak selektif",a,b) for a,b in res]+[("Belum sesuai","Kriteria 1","Malaysia, Singapura, Australia, India, Jepang, Arab Saudi, Uni Emirat Arab"),("Belum sesuai","Kriteria 3","Tiongkok, Korea Selatan, Rusia")])
 f.done(y+300,"ATL = promosi kepada audiens luas; TTL = promosi terpadu yang menghubungkan jangkauan luas dengan tindakan yang dapat diukur; OOH = media luar ruang. Penilaian kelayakan belum memperhitungkan biaya sewa media.",
 "Semrush, data pencarian 12 Desember 2026; Kementerian Pariwisata, Pedoman Strategi Pemasaran Pariwisata 2025, diolah.",data)

def v44():
 f=F("V-44_diagram-landing-page-email-pesan","Contoh Alur TTL dan BTL: Landing Page, Surel, Buletin, dan Pesan",1600)
 w=330;gap=56;xs=[56+i*(w+gap) for i in range(4)]
 top=[
 ("Kanal promosi","Kode QR, tautan kreator, media sosial, dan situs resmi Kemenpar.",PG),
 ("Landing page","Halaman kampanye berisi panduan perjalanan dan formulir pendaftaran.",PB),
 ("Persetujuan (opt-in)","Persetujuan terpisah untuk surel dan platform pesan, sesuai ketentuan tiap pasar.",PA),
 ("Daftar kontak","Pengelompokan menurut negara atau provinsi asal, minat, dan jenis perjalanan.",PS),
 ]
 for i,(t,b,c) in enumerate(top):
  box(f,xs[i],112,w,142,t,b,c)
  if i<3:f.arrowline(xs[i]+w+6,183,xs[i+1]-6,183)
 # branch connector
 cx=xs[3]+w/2
 f.line(cx,254,cx,282,INK2,1.4)
 # two outputs
 lw=420
 f.line(56+lw/2,282,cx,282,INK2,1.4)
 f.arrowline(56+lw/2,282,56+lw/2,312)
 rx=506;rw=1038
 f.arrowline(rx+rw/2,282,rx+rw/2,312)
 f.rect(56,312,lw,52,PB,RULE);f.text(56+lw/2,345,"Buletin surel berkala",20,700,INK,"middle")
 f.rect(rx,312,rw,52,PS,RULE);f.text(rx+rw/2,345,"Platform pesan sesuai pasar",20,700,INK,"middle")
 f.rect(56,364,lw,432,"#FFFFFF",RULE)
 items=[
 ("Isi buletin","Potensi destinasi dan daya tarik wisata, kalender acara, serta penawaran sesuai minat."),
 ("Pasar Nusantara","Pengelompokan menurut provinsi asal, minat, dan jenis perjalanan."),
 ("Tiongkok","Buletin surel kurang lazim; akun resmi WeChat dapat dipertimbangkan sebagai kanal utama."),
 ("Kunjungan ulang","Pesan 3–6 bulan sebelum bulan kunjungan tahun sebelumnya, dengan tawaran destinasi yang sama atau destinasi lain."),
 ]
 yy=394
 for t,b in items:
  f.text(76,yy,t,17,600);yy=f.para(76,yy+27,b,lw-40,16,400,INK2,1.35)+22
 print("V44 left end",yy)
 plats=[
 ("WhatsApp","Malaysia, Singapura, India, Inggris, Jerman, Belanda, Prancis, Arab Saudi, Uni Emirat Arab, dan Pasar Nusantara; pelengkap di Australia.",PS),
 ("WeChat","Aplikasi pesan utama di Tiongkok. Siaran melalui akun resmi atau akun layanan kepada pengikut.",PB),
 ("LINE","Aplikasi pesan dominan di Jepang. Siaran melalui akun resmi kepada pengguna yang menambahkan akun.",PB),
 ("KakaoTalk","Aplikasi pesan dominan di Korea Selatan. Pesan melalui kanal yang diikuti pengguna.",PB),
 ("Messenger","Australia dan Amerika Serikat; pelengkap di Inggris, Prancis, dan Uni Emirat Arab.",PA),
 ("Telegram","Rusia, khusus wisatawan liburan murni; pelengkap di Malaysia, Singapura, India, dan Arab Saudi.",PR),
 ]
 pw=(rw-2*16)/3
 for i,(t,b,c) in enumerate(plats):
  col=i%3;row=i//3
  x=rx+col*(pw+16);y=380+row*212
  box(f,x,y,pw,196,t,b,c,ts=20,bs=16)
 # bottom
 y=828
 box(f,56,y,720,88,"Tindak lanjut ke pemesanan","Tautan pelacakan menuju agen perjalanan daring, maskapai, atau operator mitra.",PG,ts=18,bs=15.5)
 box(f,800,y,744,88,"Kendali penerima","Penerima dapat berhenti berlangganan. Wisatawan yang tidak memberi persetujuan tidak dimasukkan ke daftar pengiriman.",PG,ts=18,bs=15.5)
 data=rows_of([("Alur",t,b) for t,b,c in top]+[("Buletin",t,b) for t,b in items]+[("Platform pesan",t,b) for t,b,c in plats])
 f.done(y+88,"Contoh fokus alur TTL dan BTL yang dapat dikembangkan atau disesuaikan dengan kebutuhan tim Kementerian Pariwisata. Landing page = halaman tujuan kampanye; opt-in = persetujuan penerima untuk memperoleh pesan. Di Amerika Serikat, surel dan SMS juga dapat dipertimbangkan. WhatsApp belum sesuai di Tiongkok, Rusia, dan Amerika Serikat.",
 "DataReportal Digital 2027; Mediascope 2026; We Are Social dan Meltwater, Digital 2026: Indonesia; UU No. 27 Tahun 2022 tentang Pelindungan Data Pribadi; Kementerian Pariwisata, Pedoman Strategi Pemasaran Pariwisata 2025, diolah.",data)

def v45():
 f=F("V-45_diagram-jalur-konversi-btl-evaluasi","Jalur Konversi Aktivasi Luring (BTL) dan Evaluasi Pameran",1600)
 f.text(56,124,"A. Jalur konversi aktivasi luring",22,700,INK)
 cols=[56,456,856,1256]
 # 4 columns
 w=342;gap=40;xs=[56+i*(w+gap) for i in range(4)]
 heads=["Persiapan bersama mitra","Aktivasi luring (BTL)","Tautan Pelacakan","Pemesanan dan kunjungan"]
 bodies=[
 ["Kerja sama dengan operator perjalanan lokal Indonesia yang tepercaya.","Paket operator dan paket 13 destinasi prioritas Kemenpar."],
 ["Pameran dan bursa pariwisata, misi penjualan, serta bursa perjalanan domestik.","Kunjungan pengenalan, kreator, dan dukungan acara."],
 ["Tautan pelacakan ke halaman kampanye atau daftar surel.","Kode promo, tautan afiliasi, dan pencatatan penjualan oleh mitra."],
 ["Pemesanan melalui operator, agen perjalanan daring, maskapai, atau kereta api.","Kunjungan wisatawan dan peluang kunjungan ulang."],
 ]
 colors=[PG,PB,PA,PS]
 for i in range(4):
  x=xs[i]
  f.rect(x,146,w,250,"#FFFFFF",RULE)
  f.rect(x,146,w,52,colors[i],RULE)
  f.text(x+18,179,heads[i],19,700)
  yy=230
  for b in bodies[i]:
   yy=f.para(x+18,yy,b,w-36,16.5,400,INK,1.4)+20
  if i<3:f.arrowline(x+w+5,271,xs[i+1]-5,271)
 f.line(56,428,1544,428,LIGHT)
 f.text(56,468,"B. Evaluasi pameran berdasarkan pembelian aktual",22,700,INK)
 # timeline
 stages=[
 ("3 bulan","Pencatatan awal","Jumlah transaksi dan nilai pembelian aktual.","Pemantauan berkala"),
 ("6 bulan","Pemantauan lanjutan","Perkembangan transaksi dan nilai pembelian aktual.","Pemantauan berkala"),
 ("9 bulan","Pemantauan lanjutan","Perkembangan transaksi dan nilai pembelian aktual.","Pemantauan berkala"),
 ("12 bulan","Tinjauan tahun pertama","Penilaian efektivitas kemitraan dan paket wisata.","Keputusan pengembangan"),
 ("Hingga 5 tahun","Evaluasi pertumbuhan","Pemantauan pertumbuhan kemitraan dan paket yang terbukti efektif.","Evaluasi jangka panjang"),
 ]
 n5=5;g5=22;w5=(1488-g5*4)/5
 ly=520
 f.line(56+w5/2,ly,1544-w5/2,ly,"#64748B",2)
 for i,(t,h,b,k) in enumerate(stages):
  x=56+i*(w5+g5);cx=x+w5/2
  f.circle(cx,ly,12,[BLUE,BLUE,BLUE,AMBER,SAGE][i],INK2,1.2)
  f.rect(x,552,w5,220,[PB,PB,PB,PA,PS][i],RULE)
  f.text(cx,590,t,23,700,INK,"middle")
  f.text(cx,624,h,17,600,INK,"middle")
  f.para(x+18,660,b,w5-36,16,400,INK2,1.4)
 y=800
 f.rect(56,y,1488,112,PG,RULE)
 f.text(76,y+34,"Indikator Evaluasi",18,700)
 metrics=[("Jumlah transaksi aktual",76),("Nilai pembelian aktual",430),("Destinasi prioritas yang diminati",780),("Destinasi prioritas yang terjual",1170)]
 for t,x in metrics:
  f.circle(x+5,y+73,5,INK2,INK2,1);f.text(x+20,y+79,t,16.5,400,INK)
 data=rows_of([("Jalur konversi",heads[i]," ".join(bodies[i])) for i in range(4)]+[("Evaluasi",t+" — "+h,b) for t,h,b,k in stages]+[("Ukuran",t,"Dicatat berdasarkan pembelian aktual") for t,x in metrics])
 f.done(y+112,"BTL = promosi yang menjangkau segmen tertentu secara langsung. Evaluasi berlaku bagi pameran internasional, misi penjualan, dan bursa perjalanan domestik. Pengukuran dapat dipertimbangkan memakai pembelian aktual, bukan potensi transaksi.",
 "Kementerian Pariwisata, Pedoman Strategi Pemasaran Pariwisata 2025; Renstra Kementerian Pariwisata 2025–2029, diolah.",data)

def v46():
 f=F("V-46_spektrum-ketergantungan-tato-famtrip","Spektrum Ketergantungan pada Agen Perjalanan untuk Famtrip di 15 Negara",1600)
 groups=[
 ("Prioritas tinggi","6 negara","Ketergantungan tinggi pada agen perjalanan dan operator tur",PB,BLUE,[
 ("Arab Saudi","52%–62% pemesanan melalui agen perjalanan; Almosafer dan agen spesialis."),
 ("Jepang","Agen perjalanan tradisional, seperti H.I.S. dan JTB, berperan kuat."),
 ("Uni Emirat Arab","33% melalui agen perjalanan dan operator tur."),
 ("Rusia — liburan murni","Bergantung pada enam operator tur paket besar untuk paket hotel dan resor."),
 ("Jerman","Bergantung pada operator tur untuk paket lintas pulau."),
 ("Belanda","Bergantung pada operator tur untuk paket perjalanan lintas pulau."),
 ]),
 ("Selektif untuk ceruk","4 negara","Agen perjalanan berperan pada segmen atau minat tertentu",PA,AMBER,[
 ("Korea Selatan","34,2% memilih Hanatour, terutama untuk bulan madu, liburan premium, dan rute Incheon–Manado."),
 ("Prancis","Operator spesialis untuk paket petualangan atau destinasi di luar jalur ramai."),
 ("Inggris","Operator spesialis untuk paket petualangan atau destinasi di luar jalur ramai."),
 ("India","Operator perjalanan pertemuan, insentif, konferensi, dan pameran (MICE), serta pernikahan di destinasi."),
 ]),
 ("Bukan prioritas utama","5 negara","Didominasi wisatawan mandiri",PS,SAGE,[
 ("Singapura","10% melalui agen perjalanan."),
 ("Australia","12% melalui agen perjalanan."),
 ("Malaysia","60,2% mengandalkan referensi pribadi."),
 ("Tiongkok","46% wisatawan mandiri; 60%–71% menggunakan Ctrip (agen perjalanan daring Tiongkok)."),
 ("Amerika Serikat","Didominasi agen perjalanan daring dan wisatawan mandiri."),
 ]),
 ]
 gap=24;w=(1488-2*gap)/3
 f.text(56,122,"Ketergantungan lebih tinggi",16,600,INK2)
 f.text(1544,122,"Ketergantungan lebih rendah",16,600,INK2,"end")
 for i,c in enumerate([BLUE,AMBER,SAGE]):
  f.rect(56+i*(w+gap),136,w,10,c)
 bottoms=[]
 for i,(title,count,desc,fill,accent,items) in enumerate(groups):
  x=56+i*(w+gap)
  f.rect(x,160,w,112,fill,RULE)
  f.text(x+20,198,title,23,700)
  f.text(x+w-20,198,count,18,600,INK,"end")
  f.para(x+20,232,desc,w-40,16,400,INK2)
  y=272
  totalh=6*88
  f.rect(x,y,w,totalh,"#FFFFFF",RULE)
  ih=totalh/len(items)
  for j,(a,b) in enumerate(items):
   yy=y+j*ih
   ls=E.wrap_px(b,w-40,16)
   block=22+8+len(ls)*21.6
   start=yy+(ih-block)/2
   f.text(x+20,start+17,a,17.5,600)
   for k,l in enumerate(ls):f.text(x+20,start+22+8+16+k*21.6,l,16,400,INK2)
   if j<len(items)-1:f.line(x,yy+ih,x+w,yy+ih,LIGHT)
  y+=totalh
  rec=[
   "Famtrip bagi agen perjalanan dan operator tur dapat dipertimbangkan sebagai pilihan utama.",
   "Famtrip dapat dipertimbangkan untuk operator yang melayani ceruk tertentu.",
   "Perjalanan bagi media dan kerja sama dengan kreator konten dapat dipertimbangkan.",
  ][i]
  box(f,x,y+16,w,88,"",rec,fill,bs=16.5)
  bottoms.append(y+104)
 data=[]
 for title,count,desc,fill,accent,items in groups:
  for a,b in items:data.append(dict(tingkat=title,negara=a,dasar=b))
 f.done(max(bottoms),"Famtrip = perjalanan pengenalan destinasi bagi mitra. Ukuran pada tiap negara berasal dari indikator yang berbeda sehingga dibaca sebagai gambaran, bukan perbandingan langsung. Promosi di Rusia dapat dipertimbangkan untuk wisatawan liburan murni.",
 "BPS, Statistik Pengeluaran Wisatawan Mancanegara 2025; Kementerian Pariwisata, Laporan BAI 2025 dan Pedoman Strategi Pemasaran Pariwisata 2025; data publik agen perjalanan dan operator tur, diolah.",data)

def v48():
 f=F("V-48_diagram-kanal-distribusi-wisman-wisnus","Struktur Kanal Distribusi Langsung dan Tidak Langsung bagi Wisman dan Wisnus",1600)
 box(f,56,110,1488,70,"Wisatawan mancanegara (wisman) dan wisatawan nusantara (wisnus)","",PG,ts=21,center=True)
 # split
 f.line(800,180,800,202,INK2,1.4)
 lw=430;rx=510;rw=1034
 lc=56+lw/2;rc=rx+rw/2
 f.line(lc,202,rc,202,INK2,1.4)
 f.arrowline(lc,202,lc,226);f.arrowline(rc,202,rc,226)
 f.rect(56,226,lw,62,PS,RULE)
 f.text(lc,253,"Kanal langsung",20,700,INK,"middle")
 f.text(lc,276,"Dimiliki atau dikoordinasikan langsung oleh Kemenpar",14.5,400,INK2,"middle")
 f.rect(rx,226,rw,62,PB,RULE)
 f.text(rc,253,"Kanal tidak langsung",20,700,INK,"middle")
 f.text(rc,276,"Dimiliki oleh mitra penjualan",14.5,400,INK2,"middle")

 direct=[
 ("Situs dan media sosial resmi Kemenpar","Halaman kampanye untuk wisman dan wisnus, pengumpulan daftar surel, serta penerusan ke mitra pemesanan."),
 ("Badan Pelaksana Otorita","Borobudur, Labuan Bajo Flores, dan Danau Toba: tiket kawasan dan paket resmi bagi wisman dan wisnus."),
 ("Pencatatan konversi","Data pendaftaran dan pemesanan dari kanal langsung dapat digunakan untuk menilai hasil promosi."),
 ]
 y=304
 for t,b in direct:
  box(f,56,y,lw,170,t,b,"#FFFFFF",ts=18,bs=16)
  y+=186
 # indirect two columns
 cw=(rw-20)/2
 f.rect(rx,304,cw,44,PB,RULE);f.text(rx+cw/2,333,"Wisatawan mancanegara",18,700,INK,"middle")
 f.rect(rx+cw+20,304,cw,44,PA,RULE);f.text(rx+cw+20+cw/2,333,"Wisatawan nusantara",18,700,INK,"middle")
 wis=[
 ("Agen perjalanan daring","Traveloka, Agoda, Booking.com, Expedia; MakeMyTrip (India); Ctrip/Trip.com (Tiongkok); Klook (Singapura); airasia MOVE (Malaysia)."),
 ("Agen perjalanan dan operator tur","H.I.S. dan JTB (Jepang); TUI dan mitra Eropa; Almosafer (Arab Saudi); Emirates Holidays (Uni Emirat Arab); enam penyedia paket liburan murni (Rusia)."),
 ("Maskapai dan platform minat khusus","Situs maskapai dan promosi bersama; aplikasi selancar, selam, dan perencanaan perjalanan; akomodasi alternatif yang legal."),
 ]
 nus=[
 ("Agen perjalanan daring domestik","Traveloka (45%) dan tiket.com (39%) pada survei Ramadan 2025; Agoda dan Booking.com untuk akomodasi."),
 ("Kanal transportasi resmi","Access by KAI untuk kereta api; Whoosh untuk Jakarta–Bandung; Ferizy (ASDP) untuk penyeberangan; situs dan aplikasi maskapai domestik."),
 ("Agen perjalanan lokal dan minat khusus","Paket grup, korporat, dan sekolah; aplikasi minat khusus; akomodasi alternatif yang legal."),
 ]
 for c,arr in enumerate([wis,nus]):
  for j,(t,b) in enumerate(arr):
   x=rx+c*(cw+20);yy=360+j*164
   box(f,x,yy,cw,152,t,b,"#FFFFFF",ts=17.5,bs=15.5)
 bottom=850
 box(f,56,bottom,1488,78,"Pemesanan dan pembelian produk pariwisata","Setiap kanal dapat dipertimbangkan untuk memiliki tautan atau pencatatan pemesanan agar hasil penjualan dapat diukur.",PG,ts=19,bs=16,center=True)
 data=rows_of([("Langsung — wisman dan wisnus",t,b) for t,b in direct]+[("Tidak langsung — wisman",t,b) for t,b in wis]+[("Tidak langsung — wisnus",t,b) for t,b in nus])
 f.done(bottom+78,"MakeMyTrip, Ctrip/Trip.com, Klook, dan airasia MOVE adalah platform pemesanan perjalanan di pasar masing-masing. Akomodasi alternatif yang dipromosikan sebaiknya memiliki Nomor Induk Berusaha dan sertifikat yang sesuai.",
 "Kementerian Pariwisata, Pedoman Strategi Pemasaran Pariwisata 2025; YouGov Indonesia 2025 (Bisnis.com); PT KAI; PT ASDP Indonesia Ferry; KCIC, diolah.",data)

if __name__=="__main__":run({k:v for k,v in list(globals().items()) if k in ["v42","v44","v45","v46","v48"]})
