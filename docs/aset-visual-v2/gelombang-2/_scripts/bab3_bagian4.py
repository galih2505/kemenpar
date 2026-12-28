#!/usr/bin/env python3
import sys
sys.path.insert(0,"/workspace/aset-visual-v2/gelombang-2/_scripts")
from bab3_dasar import *

IP="Inspirasi & Pertimbangan"
PK="Pertimbangan & Konversi"
KA="Konversi & Advokasi"
FC={IP:PB,PK:PA,KA:PS}
FUN={("Inggris" if r["nama_negara"]=="Inggris Raya" else r["nama_negara"]):r for r in json.load(open("/workspace/gelombang-2c-kerja/funnel.json"))}

def mk(f,y,widths,headers,rows,note,source,groups=None,fills=None,size=16,minh=46,align=None,extra=None):
 assert sum(widths)==f.w-112,(f.slug,sum(widths),f.w-112)
 end=table(f,y,widths,headers,rows,size=size,align=align,fills=fills,groups=groups,minh=minh)
 data=[dict(zip(headers,[str(c).replace("\n"," ") for c in r])) for r in rows]
 f.done(end,note,source,extra or data,md=(headers,rows))

def box(f,x,y,w,h,title,body="",fill=PG,ts=19,bs=16,center=False,stroke=RULE):
 f.rect(x,y,w,h,fill,stroke,1)
 pad=18
 tl=E.wrap_px(title,w-2*pad,ts,600) if title else []
 bl=E.wrap_px(body,w-2*pad,bs,400) if body else []
 gap=10 if tl and bl else 0
 total=len(tl)*ts*1.25+gap+len(bl)*bs*1.35
 if total>h-12:print("BOX OVERFLOW",f.slug,title,round(total),h)
 yy=y+(h-total)/2
 xx=x+w/2 if center else x+pad
 an="middle" if center else "start"
 for l in tl:
  f.text(xx,yy+ts*.95,l,ts,600,INK,an);yy+=ts*1.25
 yy+=gap
 for l in bl:
  f.text(xx,yy+bs*.95,l,bs,400,INK2,an);yy+=bs*1.35

def poly(f,pts,color=INK2,width=1.4,dash=None,arrow=True):
 d="M "+" L ".join(f"{x:.1f},{y:.1f}" for x,y in pts)
 f.path(d,"none",color,width,f'stroke-dasharray="{dash}"' if dash else "")
 if arrow:f.arrow(*pts[-2],*pts[-1],color,9)

def v40():
 f=F("V-40_tabel-tahap-funnel-15-negara-wisnus","Tahap Marketing Funnel Final 15 Negara dan Pasar Nusantara",1700)
 data=[
 ("Malaysia",KA,"Kunjungan terbesar (2,64 juta pada 2025); ingatan merek dan persepsi kuat.","Paket akhir pekan keluarga dan kuliner halal.","Kunjungan ulang ke destinasi baru; kreator muslim."),
 ("Singapura",KA+" (fokus utama)","Pasar jarak dekat; lama tinggal memendek menjadi 3,29 malam pada 2025.","Penawaran akhir pekan dan paket menginap 2–3 malam di Batam–Bintan.","Kunjungan ulang ke Bali, Jakarta–Bandung, Padang, dan Labuan Bajo."),
 ("Australia",KA,"Nilai pasar terbesar pada 2025; kunjungan terpusat di Bali.","Paket Bali dan destinasi lanjutan, selancar, serta selam.","Advokasi wisatawan berulang dan konten buatan wisatawan."),
 ("India",KA,"BAI tertinggi (3,08); niat berkunjung 85%.","Paket bulan madu, pernikahan, dan perpanjangan perjalanan bisnis.","Kreator dan perencana pernikahan; ulasan pengalaman."),
 ("Jepang",PK,"Minat budaya dan perjalanan bisnis; agen perjalanan berperan besar.","Pengenalan klaster destinasi yang sesuai bagi wisatawan Jepang.","Paket nyaman bagi senior dan perjalanan bisnis bersama H.I.S. dan JTB."),
 ("Arab Saudi",PK,"Niat berkunjung 79%; 52%–62% pemesanan melalui agen perjalanan.","Panduan liburan keluarga ramah muslim berbahasa Arab.","Paket keluarga bersama Almosafer, agen spesialis, dan maskapai."),
 ("Uni Emirat Arab",PK,"Persepsi merek tertinggi; kunjungan tumbuh 24,95% pada 2025.","Konten bahasa Arab dan Inggris tentang liburan keluarga dan kebugaran.","Paket keluarga premium bersama Emirates Holidays dan mitra lainnya."),
 ("Jerman — petualang",PK,"Wisatawan petualang umumnya telah mengetahui pengalaman yang dicari.","Panduan rute alam aktif di Rinjani, Komodo, dan geopark.","Paket petualangan melalui bursa pariwisata dan operator spesialis."),
 ("Prancis — petualang",PK,"Wisatawan petualang umumnya telah mengetahui pengalaman yang dicari.","Panduan penyelaman dan wisata alam.","Paket petualangan dan penyelaman melalui operator spesialis."),
 ("Tiongkok",IP,"Pangsa Indonesia di ASEAN 7,13%; pencarian berlangsung di platform lokal.","Konten visual di Xiaohongshu dan Douyin (media sosial dan video pendek Tiongkok).","Paket lanjutan perjalanan dari Kuala Lumpur atau Singapura."),
 ("Korea Selatan",IP,"Ingatan merek dan persepsi masih lemah; 18% menyebut kurangnya informasi.","Konten premium di Naver (portal dan mesin pencari Korea Selatan), YouTube, dan Instagram.","Panduan Bali dan destinasi lanjutan, Manado–Likupang, serta golf."),
 ("Inggris",IP,"Ingatan merek lemah; niat berkunjung 38%; seluruh akses melalui transit.","Pengenalan perjalanan multidestinasi 10–14 malam.","Panduan rute berbahasa Inggris yang mudah ditemukan mesin pencari."),
 ("Belanda",IP,"Kunjungan turun 18,68% pada 2025; niat berkunjung 39%.","Cerita wisata sejarah dan jejak leluhur Belanda.","Paket perjalanan pulang-pergi 18–21 malam dengan pemandu sejarah."),
 ("Amerika Serikat",IP,"Kunjungan turun 0,91% pada 2025; seluruh akses melalui transit.","Cerita budaya dan alam di luar Bali.","Rencana perjalanan 10–14 hari dan paket dua destinasi."),
 ("Rusia — liburan murni",IP,"BAI belum tersedia; terdapat irisan dengan kunjungan usaha dan tinggal lama.","Pengenalan Indonesia sebagai destinasi liburan tropis.","Panduan berbahasa Rusia tentang paket hotel dan resor di Bali dan Lombok–Gili."),
 ("Jerman — non-petualang",IP,"Ingatan merek lemah; niat berkunjung 45%.","Konten berbasis riset berbahasa Jerman.","Paket perjalanan lintas pulau 12–18 malam."),
 ("Prancis — non-petualang",IP,"59% responden tidak mengingat merek; minat bahari 70,14%.","Konten berbasis riset berbahasa Prancis.","Rencana perjalanan lintas pulau 14–18 malam bersama pemandu berbahasa Prancis."),
 ]
 dom=[
 ("5 Pasar Utama — Jalur A",PK,"Destinasi koridor Jawa–Bali sudah sangat dikenal; banyak perjalanan masih berupa perjalanan harian.","Panduan rute, penginapan, dan harga.","Paket menginap 2–3 malam di luar musim puncak melalui OTA dan kereta api."),
 ("5 Pasar Utama — Jalur B",IP,"Hanya 2,76% perjalanan dari 5 Pasar Utama menuju luar Jawa, termasuk Bali.","Pengenalan destinasi luar Jawa serta informasi akses dan harga.","Konversi terarah pada penerbangan langsung; promosi gabungan untuk satu kali transit."),
 ("10 Pasar Potensial penopang",PK,"73–88% perjalanan berlangsung di dalam provinsi asal.","Informasi destinasi prioritas dan provinsi tetangga.","Kunjungan berbayar atau menginap; advokasi khusus di DI Yogyakarta dan Bali."),
 ("23 Pasar Potensial berkembang",IP,"Menyumbang 13,3% perjalanan; banyak wilayah bergantung pada pesawat dan kapal.","Pengenalan daya tarik wilayah sendiri dan antarpulau serta akses laut dan udara.","Konversi pada kantong berdaya beli sangat tinggi melalui maskapai atau OTA."),
 ]
 rows=[list(r) for r in data+dom]
 groups={0:("Konversi & Advokasi — 4 negara",PG),4:("Pertimbangan & Konversi — 3 negara dan 2 segmen petualang",PG),9:("Inspirasi & Pertimbangan — 6 negara dan 2 segmen non-petualang",PG),17:("Pasar Nusantara — 38 provinsi",PG)}
 headers=["Pasar","Tahap funnel final","Dasar penentuan","Tahap pertama","Tahap kedua atau lanjutan"]
 def fill(i,j):
  if j==1:
   for k,v in FC.items():
    if rows[i][1].startswith(k):return v
 mk(f,108,[230,235,405,395,323],headers,rows,
 "Setiap tahap dapat menyasar segmen yang berbeda. Jerman dan Prancis memiliki dua jalur terpisah. Promosi di Rusia dapat dipertimbangkan untuk wisatawan liburan murni. BAI = indeks kesadaran merek; OTA = agen perjalanan daring.",
 "BPS 2025; Kementerian Pariwisata, Laporan BAI 2025 dan Pedoman Strategi Pemasaran Pariwisata 2025, diolah.",
 groups=groups,fills=fill,size=15.5,minh=58)

def v43():
 f=F("V-43_tabel-kelayakan-ooh-15-negara","Kelayakan Media Luar Ruang (OOH) pada 15 Negara Wisatawan Mancanegara",1700)
 src={r["Negara"]:r for r in rd("/workspace/analisis-bab3-strategi/matriks_dtw_flagship_kelayakan_ooh_15_negara.csv")}
 # country, flagship, gate1, gate2, gate3, gate4, result, reason
 d=[
 ["Belanda","Borobudur (4.400); pendamping Prambanan (1.300)","Lolos","Lolos","Lolos","Lolos","Layak selektif","Sejarah dan jejak leluhur sangat sesuai dengan Borobudur; pasangan paling kuat."],
 ["Inggris","Kepulauan Gili (5.400); Pulau Komodo (4.400)","Lolos","Lolos","Lolos","Lolos","Layak selektif","Sesuai dengan minat bahari dan petualangan multidestinasi."],
 ["Jerman","Nusa Penida (8.100); Kepulauan Gili (3.600); Pulau Komodo (2.900)","Lolos (non-petualang)","Lolos","Lolos","Lolos","Layak selektif","Khusus non-petualang dengan minat bahari; segmen petualang tidak memerlukan OOH."],
 ["Prancis","Nusa Penida (8.100); Kepulauan Gili (2.900)","Lolos (non-petualang)","Lolos","Lolos","Lolos","Layak selektif","Khusus non-petualang; minat bahari 70,14%."],
 ["Amerika Serikat","Pulau Komodo (8.100); Borobudur (6.600)","Lolos","Lolos","Lolos","Lolos","Layak selektif","Sesuai dengan minat bahari, petualangan, dan budaya."],
 ["Malaysia","Ubud dan Nusa Penida (masing-masing 5.400)","Tidak lolos","–","–","–","Belum sesuai","Sudah pada tahap Konversi & Advokasi; destinasi utamanya belum memiliki daya tarik unggulan terverifikasi."],
 ["Singapura","Ubud (6.600)","Tidak lolos","–","–","–","Belum sesuai","Konversi dan advokasi lebih sesuai melalui kanal digital dan agen perjalanan daring."],
 ["Australia","Uluwatu dan Ubud (masing-masing 18.100)","Tidak lolos","–","–","–","Belum sesuai","Pasar matang; kemitraan maskapai, agen perjalanan daring, dan konten digital lebih sesuai."],
 ["India","Ubud (40.500)","Tidak lolos","–","–","–","Belum sesuai","Pencarian sudah tinggi; konversi lebih sesuai melalui kanal digital."],
 ["Jepang","Canggu (2.900); Borobudur (1.900)","Tidak lolos","–","–","–","Belum sesuai","Pertimbangan lebih efektif dibangun melalui agen perjalanan dan konten digital."],
 ["Arab Saudi","Ubud (1.300)","Tidak lolos","–","–","–","Belum sesuai","Berada pada Pertimbangan & Konversi; minat alam sejuk belum memiliki data pencarian daya tarik."],
 ["Uni Emirat Arab","Ubud (2.400)","Tidak lolos","–","–","–","Belum sesuai","Pesan premium lebih terukur melalui video pendek dan paket operator perjalanan."],
 ["Tiongkok","Tidak tersedia di Semrush","Lolos","Tidak dapat diverifikasi","Tidak lolos","–","Belum sesuai","Pencarian berlangsung di Xiaohongshu dan Douyin (media sosial dan video pendek Tiongkok)."],
 ["Korea Selatan","Ubud (720)","Lolos","Lolos","Tidak lolos","–","Belum sesuai","Volume pencarian Google kecil; pencarian dominan di Naver (mesin pencari Korea Selatan)."],
 ["Rusia","Nusa Penida (210)","Lolos","Lolos","Tidak lolos","–","Belum sesuai","Volume pencarian Google sangat kecil; konten digital dan penyedia paket bagi wisatawan liburan murni dapat dipertimbangkan."],
 ]
 headers=["Negara","Daya tarik unggulan dan pencarian bulanan","Kriteria 1: tahap funnel","Kriteria 2: daya tarik unggulan","Kriteria 3: volume pencarian","Kriteria 4: kesesuaian minat","Penilaian","Alasan"]
 def fill(i,j):
  if 2<=j<=6:
   v=d[i][j]
   if v.startswith("Lolos") or v=="Layak selektif":return PS
   if v=="Tidak lolos":return PR
   if v=="Belum sesuai":return PG
   if v=="–":return "#F8FAFC"
 groups={0:("Layak secara selektif — 5 negara",PS),5:("Belum sesuai — 10 negara",PG)}
 extra=[]
 for r in d:
  x=dict(zip(headers,r));x["tahap_funnel_final"]=src[r[0]]["Tahap funnel final"];extra.append(x)
 mk(f,108,[150,300,140,130,125,125,135,483],headers,d,
 "Angka dalam kurung adalah volume pencarian bulanan Semrush di negara tersebut. Tanda – berarti kriteria tidak dinilai karena negara telah berhenti pada kriteria sebelumnya. Penilaian belum memperhitungkan biaya sewa media. Pada OOH selektif, penggunaan kode QR atau tautan pelacakan dapat dipertimbangkan.",
 "Semrush, data pencarian 12 Desember 2026; Kementerian Pariwisata, Pedoman Strategi Pemasaran Pariwisata 2025, diolah.",
 groups=groups,fills=fill,size=15,minh=52,align=["start","start","middle","middle","middle","middle","start","start"],extra=extra)

def v47():
 f=F("V-47_tabel-platform-pesan-newsletter-optin","Platform Pesan, Buletin, dan Ketentuan Opt-In pada 15 Negara dan Pasar Nusantara",1700)
 d=[
 ["Malaysia","WhatsApp 84,4%; Telegram 56,1%","WhatsApp Business Platform; Telegram sebagai pelengkap","Buletin surel sebagai kanal dasar; persetujuan terpisah untuk surel dan WhatsApp","PDPA 2010: pemasaran langsung dan hak penghentian pemasaran"],
 ["Singapura","WhatsApp 84,8%; Telegram 50,2%","WhatsApp Business Platform; Telegram sebagai pelengkap","Buletin surel sesuai; 80,6% pengguna internet memakai surel setiap bulan","PDPA dan daftar Do Not Call untuk pesan pemasaran ke nomor telepon"],
 ["Australia","Messenger 61,5%; WhatsApp 50,7%","Pesan pemasaran Messenger; WhatsApp Business Platform; SMS pelengkap","Buletin surel sesuai","Spam Act 2003: persetujuan, identitas pengirim, dan cara berhenti berlangganan"],
 ["Tiongkok","WeChat 88,8%; QQ 53,9%","Akun resmi atau akun layanan WeChat, hanya untuk pengikut akun","Buletin surel kurang lazim; halaman pendaftaran dapat menuju akun resmi WeChat","PIPL: persetujuan pemrosesan data pribadi"],
 ["India","WhatsApp 87,7%; Telegram 52,6%","WhatsApp Business Platform; Telegram sebagai pelengkap","Buletin surel sebagai kanal dasar","DPDP Act 2023 dan DPDP Rules 2025 berlaku bertahap; ketentuan pemberitahuan dan persetujuan berlaku penuh 13 Mei 2027"],
 ["Jepang","LINE 78,9%; iMessage 11,7%","LINE Official Account untuk pengguna yang menambahkan akun","Buletin surel, dapat dipadukan dengan siaran LINE berbahasa Jepang","Pemasaran surel pada dasarnya memerlukan persetujuan menurut UU Surel Elektronik Tertentu"],
 ["Korea Selatan","KakaoTalk 83,1%; iMessage 14,7%","KakaoTalk Channel untuk pengguna yang menambahkan kanal","Buletin surel sebagai kanal dasar","UU Jaringan Informasi dan Komunikasi; label iklan, identitas pengirim, opsi berhenti; iklan tidak dikirim pukul 21.00–08.00"],
 ["Inggris","WhatsApp 82,8%; Messenger 55,1%","WhatsApp Business Platform; Messenger sebagai pelengkap","Buletin surel sesuai","UK GDPR dan PECR: umumnya persetujuan, identitas pengirim, dan opsi berhenti"],
 ["Jerman","WhatsApp 86,3%; Messenger 30,9%","WhatsApp Business Platform","Buletin surel sesuai","GDPR dan aturan privasi elektronik nasional: umumnya persetujuan tegas"],
 ["Belanda","WhatsApp 83,0%; Messenger 34,1%","WhatsApp Business Platform","Buletin surel sesuai","GDPR dan aturan privasi elektronik nasional: umumnya persetujuan tegas"],
 ["Prancis","WhatsApp 67,9%; Messenger 49,3%","WhatsApp Business Platform; Messenger sebagai pelengkap","Buletin surel sesuai","GDPR dan aturan privasi elektronik nasional: umumnya persetujuan tegas"],
 ["Amerika Serikat","Messenger 56,2%; iMessage 42,2%","Surel, SMS/RCS, dan pesan pemasaran Messenger; WhatsApp kurang sesuai","Buletin surel sangat sesuai","CAN-SPAM untuk surel: identitas pengirim dan opsi berhenti; TCPA: persetujuan tertulis sebelumnya untuk SMS pemasaran otomatis"],
 ["Arab Saudi","WhatsApp 86,7%; Telegram 62,6%","WhatsApp Business Platform; Telegram sebagai pelengkap","Buletin surel sesuai","PDPL Pasal 25: persetujuan sebelumnya dan mekanisme berhenti yang jelas"],
 ["Uni Emirat Arab","WhatsApp 84,1%; Messenger 57,3%","WhatsApp Business Platform; Messenger sebagai pelengkap","Buletin surel sesuai","PDPL (Federal Decree-Law No. 45/2021) dan kebijakan TDRA; persetujuan dan opsi berhenti dapat dipertimbangkan"],
 ["Rusia — liburan murni","MAX 86,3 juta; Telegram 65,5 juta pengguna bulanan","Kanal atau bot Telegram; MAX hanya melalui mitra berbadan hukum di Rusia","Buletin surel dapat dipertimbangkan dengan kehati-hatian","UU 152-FZ dan UU Periklanan 38-FZ: persetujuan penerima sebelumnya"],
 ["Pasar Nusantara","WhatsApp digunakan sembilan dari sepuluh orang setiap bulan","WhatsApp Business Platform; Saluran WhatsApp dan Saluran Siaran Instagram","Buletin surel menurut provinsi asal, minat, dan jenis perjalanan","UU No. 27 Tahun 2022 Pasal 20–22: persetujuan eksplisit untuk tujuan tertentu, tertulis atau terekam"],
 ]
 headers=["Pasar","Platform pesan dominan","Opsi kanal pesan","Buletin","Ketentuan persetujuan (opt-in)"]
 def fill(i,j):
  if j==0:return PB if d[i][0] in MAIN else PA if i<15 else PS
 mk(f,108,[155,260,320,345,508],headers,d,
 "Persentase menunjukkan pengguna internet berusia 16 tahun ke atas yang memakai aplikasi dalam sebulan terakhir. WeChat dan QQ adalah aplikasi pesan di Tiongkok; LINE di Jepang; KakaoTalk di Korea Selatan; MAX di Rusia. WhatsApp diblokir di Tiongkok daratan dan di Rusia (sejak Februari 2026). Warna kolom pasar: biru = Pasar Utama, kuning = Pasar Potensial, hijau = Pasar Nusantara.",
 "DataReportal Digital 2027 (GWI); Mediascope 2026; We Are Social dan Meltwater, Digital 2026: Indonesia; UU No. 27 Tahun 2022 tentang Pelindungan Data Pribadi serta peraturan pelindungan data dan pemasaran elektronik masing-masing negara.",
 groups={0:("Wisatawan mancanegara",PG),15:("Wisatawan nusantara",PG)},fills=fill,size=15,minh=58)

def v53():
 f=F("V-53_tabel-jendela-promosi-wisnus","Opsi Jendela Waktu Promosi Pasar Nusantara menurut Jenis Perjalanan",1700)
 d=[
 ["Liburan singkat dan akhir pekan di koridor Jawa–Bali","Jalur A 5 Pasar Utama; DI Yogyakarta dan Bali","Akhir pekan dan akhir pekan panjang","1–2 minggu sebelumnya; untuk akhir pekan panjang 2–3 minggu sebelumnya","43% wisatawan mulai merencanakan perjalanan paling lama dua minggu sebelumnya; 64,09% perjalanan memakai kendaraan pribadi."],
 ["Libur panjang Idulfitri","Semua kelompok; perjalanan keluarga","2026: 18–24 Maret; 2027: 9–15 Maret","Persiapan mitra 2–3 bulan sebelumnya; kampanye konsumen 6–7 minggu sebelumnya; penawaran pemesanan 1–2 minggu sebelumnya","Puncak perjalanan nasional terjadi pada April 2025 (10,71%). Tiket kereta dibuka 45 hari sebelumnya dan tiket penyeberangan 60 hari sebelumnya."],
 ["Libur sekolah Juni–Juli","Keluarga dengan anak di semua kelompok","Sekitar 20 Juni–11 Juli 2026 di 5 Pasar Utama","4–6 minggu sebelum awal libur; pengingat 1–2 minggu sebelumnya","Juni 2025 merupakan puncak ketiga (8,76%); pemesanan akomodasi non-hotel (vila) tumbuh 44% pada 2025."],
 ["Natal dan Tahun Baru","Semua kelompok","24–27 Desember 2026; awal Januari 2027","4–6 minggu sebelumnya (sekitar November–awal Desember); penawaran pemesanan 1–2 minggu sebelumnya","Desember 2025 merupakan puncak kedua (8,83%)."],
 ["Perjalanan udara antarpulau, langsung atau satu kali transit","Jalur B 5 Pasar Utama; kantong berdaya beli tinggi; Pasar Potensial","Mengikuti libur panjang dan acara daerah","6–10 minggu sebelumnya untuk libur panjang; 3–4 minggu sebelumnya di luar musim puncak","Tiket transportasi cenderung dipesan lebih awal; rute satu kali transit memerlukan perencanaan sambungan."],
 ["Perjalanan pada bulan yang lebih sepi","5 Pasar Utama, terutama DKI Jakarta","Februari–Maret (di luar Idulfitri); Agustus–September","Sekitar 3–4 minggu sebelum bulan sasaran","Februari, Maret, Agustus, dan September 2025 mencatat pangsa perjalanan yang relatif rendah."],
 ]
 headers=["Jenis Perjalanan","Kelompok Pasar","Periode Perjalanan","Opsi Jendela Promosi","Dasar Pertimbangan"]
 mk(f,108,[265,265,270,390,398],headers,d,
 "Jendela waktu merupakan opsi karena data waktu tunggu pemesanan per jenis perjalanan belum tersedia. Kalender promosi sebaiknya dihitung mundur dari tanggal libur tahun berjalan. Persiapan mitra dapat dipertimbangkan untuk mendahului kampanye konsumen.",
 "BPS, Statistik Wisatawan Nusantara 2025; tiket.com dan Lokadata, Tourism Outlook 2026 dan 2027; PT KAI; PT ASDP Indonesia Ferry; SKB 3 Menteri 2026 dan 2027; kalender pendidikan 2025/2026, diolah.",
 fills=lambda i,j:PB if j==3 else None,size=16,minh=88)

def v56():
 f=F("V-56_tabel-koordinasi-lintas-kl","Strategi Pemasaran dan Koordinasi Lintas Kementerian dan Lembaga",1700)
 d=[
 ["Pembenahan fisik dan tata kelola daya dukung destinasi","Wisman dan wisnus","Kualitas fisik dan daya dukung destinasi memengaruhi pengalaman wisata; penanganannya berada di luar instrumen pemasaran.","Kementerian terkait, pemerintah daerah, Badan Pelaksana Otorita, dan pengelola destinasi","Koordinasi untuk menyelaraskan promosi dengan kondisi dan daya dukung destinasi."],
 ["Harga tiket pesawat domestik","Wisnus","Memengaruhi keterjangkauan perjalanan dari Jawa ke luar Jawa dan perjalanan antarpulau.","Kementerian Perhubungan, maskapai, dan regulator","Promosi bersama maskapai dan paket gabungan transportasi serta akomodasi dapat dipertimbangkan."],
 ["Akses darat, laut, dan udara, termasuk rute pengumpan dan penyeberangan","Wisman dan wisnus","Menentukan jumlah transit dan kemudahan mencapai destinasi, terutama destinasi kepulauan.","Kementerian Perhubungan, operator transportasi, pemerintah daerah","Informasi akses dan jadwal sambungan sebaiknya disusun bersama operator."],
 ["Konektivitas antardaerah bagi perjalanan ke luar Jawa","Wisnus","Optimalisasi konektivitas antardaerah memerlukan koordinasi dengan pihak lain.","Kementerian Perhubungan, pemerintah daerah, maskapai","Paket langsung dan paket satu kali transit dapat dikembangkan bersama daerah dan maskapai."],
 ["Keimigrasian serta izin usaha, investasi, dan ketenagakerjaan di Bali","Wisman, terutama Rusia","Kunjungan wisata beririsan dengan penanaman modal asing dan tinggal lama; penegakan aturan berada di luar kewenangan langsung Kemenpar.","Kementerian Luar Negeri, Direktorat Jenderal Imigrasi, kementerian yang menangani investasi, pemerintah daerah","Promosi dapat dipertimbangkan untuk menyasar wisatawan liburan murni, dengan koordinasi bersama instansi terkait."],
 ["Keterbatasan pembayaran kartu perbankan Rusia","Wisman Rusia","Memengaruhi kemudahan transaksi wisatawan liburan murni dari Rusia.","Bank Indonesia, kementerian atau lembaga sektor keuangan, perbankan, dan penyedia paket perjalanan","Penyediaan informasi pembayaran dan paket melalui penyedia perjalanan dapat dibahas bersama mitra."],
 ["Legalitas akomodasi alternatif","Wisman dan wisnus","Akomodasi alternatif memerlukan Nomor Induk Berusaha melalui OSS serta sertifikat standar dan sertifikat laik sehat.","Pemerintah daerah, pengelola OSS, kementerian terkait, platform akomodasi","Pertimbangkan untuk mempromosikan akomodasi yang dapat menunjukkan legalitas usahanya."],
 ["Data waktu tunggu pemesanan dan data segmentasi wisatawan","Wisman dan wisnus","Data waktu tunggu pemesanan wisnus per jenis perjalanan dan sebagian data segmentasi belum tersedia secara seragam.","BPS, agen perjalanan daring, operator transportasi","Permintaan data kepada mitra dapat dipertimbangkan untuk meninjau kembali jendela promosi dan segmentasi."],
 ["Pengiriman pesan kepada wisatawan yang pernah berkunjung","Wisman dan wisnus","Penggunaan data kontak memerlukan persetujuan penerima dan kepatuhan pada pelindungan data pribadi.","Operator telekomunikasi, mitra platform pesan, kementerian yang menangani komunikasi dan digital","Kerja sama dapat dipertimbangkan hanya untuk penerima yang telah memberikan persetujuan."],
 ]
 headers=["Butir Strategi","Pasar Terkait","Keterangan","Pihak Terkait","Opsi Tindak Lanjut"]
 mk(f,108,[310,170,420,365,323],headers,d,
 "Butir-butir di atas berada di luar kewenangan langsung Kementerian Pariwisata. Optimalisasi atau perbaikannya memerlukan koordinasi dengan pihak lain. OSS = sistem perizinan berusaha terintegrasi secara elektronik.",
 "Renstra Kementerian Pariwisata 2025–2029; Kementerian Pariwisata, Pedoman Strategi Pemasaran Pariwisata 2025; Kementerian Perhubungan; BPS; UU No. 27 Tahun 2022 tentang Pelindungan Data Pribadi, diolah.",
 fills=lambda i,j:PB if j==3 else None,size=16,minh=76)

def v57():
 f=F("V-57_tabel-rangkuman-strategi-negara-v2","Rangkuman Strategi Pemasaran per Negara dan Catatan Pasar Alternatif",1800)
 d=[
 ["Malaysia",KA,"Belanja, kuliner, keluarga, ramah muslim","Jakarta–Bandung, Bali, Kepulauan Riau, Medan–Toba, DI Yogyakarta","Digital terukur; perjalanan media dan kreator; WhatsApp dan surel","3–8 minggu sebelum libur sekolah, Hari Raya, dan akhir pekan panjang"],
 ["Singapura",KA+" (fokus utama)","Akhir pekan, bahari, kuliner, kebugaran, golf","Kepulauan Riau, Bali, Jakarta–Bandung, DI Yogyakarta, Lombok","Digital terukur; kemitraan agen perjalanan daring dan maskapai; WhatsApp dan surel","3–6 minggu sebelum libur sekolah, akhir pekan panjang, dan akhir tahun"],
 ["Australia",KA,"Bahari, selancar, keluarga, kebugaran","Bali, Lombok–Gili, Labuan Bajo, Mentawai, Sumba","Digital terukur; aplikasi selancar dan selam; Messenger, WhatsApp, dan surel","2–4 bulan sebelum musim dingin (Juni–Agustus) dan libur akhir tahun"],
 ["Tiongkok",IP,"Bahari, alam, kuliner, budaya, belanja","Bali, Jakarta–Bandung, Manado–Likupang, Bromo–Ijen, Labuan Bajo","Xiaohongshu dan Douyin (media sosial Tiongkok); WeChat; Ctrip/Trip.com dan Fliggy (agen perjalanan daring Tiongkok)","Persiapan 2–3 bulan dan kampanye 3–6 minggu sebelum Imlek, libur Mei, musim panas, dan libur Oktober"],
 ["India",KA,"Bulan madu, keluarga, pernikahan, pertemuan dan insentif","Bali, Jakarta–Bandung, DI Yogyakarta, Labuan Bajo","Digital terukur; kunjungan pengenalan bagi agen pernikahan dan pertemuan; WhatsApp dan surel","2–3 bulan sebelum musim panas (April–Juni), Diwali, dan akhir tahun"],
 ["Jepang",PK,"Budaya, kebugaran, bahari, kuliner","Bali, DI Yogyakarta, Jakarta, Labuan Bajo, Manado","Kunjungan pengenalan prioritas tinggi bagi agen perjalanan; LINE (aplikasi pesan Jepang) dan surel","3–4 bulan sebelum libur April–Mei, Agustus, September, dan Tahun Baru"],
 ["Korea Selatan",IP,"Bulan madu, bahari, golf, kebugaran, alam","Bali, Manado, Labuan Bajo, Lombok, DI Yogyakarta","Naver (portal dan mesin pencari Korea Selatan); kreator Korea; KakaoTalk (aplikasi pesan Korea Selatan) dan surel","2–4 bulan sebelum musim panas, Chuseok (September–Oktober), dan musim dingin"],
 ["Inggris",IP,"Alam, satwa, budaya, bahari, multidestinasi","Bali, Lombok–Gili, Labuan Bajo, DI Yogyakarta, Sumatera, Kalimantan","Media luar ruang selektif; kunjungan pengenalan untuk ceruk; WhatsApp, Messenger, dan surel","4–6 bulan sebelum musim panas dan libur musim dingin serta Paskah"],
 ["Jerman","Non-petualang: "+IP+"\nPetualang: "+PK,"Alam, ekowisata, budaya, selam, lintas pulau","Bali, DI Yogyakarta, Lombok–Gili, Labuan Bajo, Sumatera, Sulawesi, Raja Ampat","Media luar ruang selektif bagi non-petualang; kunjungan pengenalan prioritas tinggi bagi agen perjalanan; WhatsApp dan surel","4–6 bulan sebelum musim panas dan libur musim gugur serta musim dingin"],
 ["Belanda",IP,"Sejarah, budaya, alam, kuliner, lintas pulau","DI Yogyakarta, Jakarta–Bandung, Bali, Lombok, Sumatera","Media luar ruang selektif (Borobudur); kunjungan pengenalan prioritas tinggi bagi agen perjalanan; WhatsApp dan surel","4–6 bulan sebelum musim panas dan libur musim semi serta musim gugur"],
 ["Prancis","Non-petualang: "+IP+"\nPetualang: "+PK,"Destinasi di luar jalur ramai, budaya, alam, bahari","Bali, Jawa, Lombok–Gili, Labuan Bajo, Sulawesi, Raja Ampat","Media luar ruang selektif bagi non-petualang; kunjungan pengenalan untuk ceruk; WhatsApp, Messenger, dan surel","4–6 bulan sebelum musim panas, libur musim semi, dan akhir tahun"],
 ["Amerika Serikat",IP,"Alam ikonik, budaya, kebugaran kelas atas, bahari","Bali, Labuan Bajo, DI Yogyakarta, Raja Ampat, Sumba","Media luar ruang selektif; perjalanan media dan kreator; surel, SMS, dan Messenger","4–6 bulan sebelum musim panas dan libur November–Januari"],
 ["Arab Saudi",PK,"Keluarga kelas atas, alam sejuk, belanja, ramah muslim","Puncak–Jakarta–Bandung, Bali, Lombok, DI Yogyakarta","Kunjungan pengenalan prioritas tinggi bagi agen perjalanan; kemitraan maskapai; WhatsApp, Telegram, dan surel","2–4 bulan sebelum musim panas, Idulfitri, dan Iduladha"],
 ["Uni Emirat Arab",PK,"Resor, keluarga, alam tropis, kuliner","Bali, Jakarta–Bandung, Lombok, Labuan Bajo","Kunjungan pengenalan prioritas tinggi bagi agen perjalanan; kemitraan Emirates dan Etihad; WhatsApp, Messenger, dan surel","2–4 bulan sebelum musim panas, Idulfitri, Iduladha, dan akhir tahun"],
 ["Rusia",IP+" (liburan murni)","Paket liburan hotel dan resor, bahari, kebugaran, kuliner","Bali; lanjutan ke Lombok–Gili dan destinasi lain di luar Bali","Video digital tertarget; enam penyedia paket perjalanan; Telegram dan buletin surel","4–6 bulan sebelum musim dingin dan Tahun Baru; 3–4 bulan sebelum libur Mei"],
 ]
 headers=["Negara","Tahap funnel","Produk wisata","Destinasi","Opsi kanal","Waktu promosi"]
 widths=[165,205,285,330,423,280]
 assert sum(widths)==f.w-112
 def fill(i,j):
  if j==0:return PB if d[i][0] in MAIN else PA
  if j==1:
   for k,v in FC.items():
    if d[i][1].startswith(k):return v
 y=table(f,108,widths,headers,d,size=15.5,fills=fill,minh=58)
 y+=42
 f.text(56,y,"Kandidat pasar alternatif di luar 15 negara",23,700,"#000000")
 alt=[
 ["Taiwan","Asia","Tidak dirinci BPS 2025 (2024 awal: 183.341)","–","–","–"],
 ["Filipina","ASEAN","246.728","+3,49%","1.002,01","6,49"],
 ["Hong Kong","Asia","Tidak dirinci BPS 2025 (2024 awal: 56.302)","–","–","–"],
 ["Kanada","Amerika","97.558","+11,01%","1.666,83","13,37"],
 ["Italia","Eropa","146.360","+11,60%","1.892,78","13,90"],
 ["Spanyol","Eropa","140.245","−0,82%","1.924,56","15,06"],
 ["Swiss","Eropa","60.616","+4,28%","2.090,18","17,43"],
 ]
 ah=["Kandidat pasar","Kawasan","Kunjungan 2025","Pertumbuhan 2024–2025","Belanja per kunjungan (USD)","Lama tinggal (malam)"]
 aw=[230,200,438,260,300,260]
 y=table(f,y+18,aw,ah,alt,size=15.5,minh=40,headh=48,align=["start","start","middle","middle","middle","middle"],fills=lambda i,j:PR if j==0 else None)
 y+=30
 y=f.para(56,y+8,"Ketujuh kandidat tersebut dapat dipertimbangkan pada peninjauan pasar berikutnya karena banyak melakukan perjalanan ke ASEAN dan memiliki potensi wisata liburan murni. Kandidat ini belum ditetapkan sebagai pasar fokus.",f.w-112,16,400,INK2)
 rows=[dict(kelompok="15 negara fokus",pasar=r[0],rincian=" | ".join(h+": "+c.replace("\n","; ") for h,c in zip(headers[1:],r[1:]))) for r in d]
 rows += [dict(kelompok="Kandidat pasar alternatif",pasar=r[0],rincian=" | ".join(h+": "+c for h,c in zip(ah[1:],r[1:]))) for r in alt]
 note="Warna kolom negara: biru = Pasar Utama; kuning = Pasar Potensial. Konten yang mudah ditemukan mesin pencari dan layanan kecerdasan buatan dapat dipertimbangkan untuk seluruh 15 negara. Promosi di Rusia dapat dipertimbangkan untuk wisatawan liburan murni."
 source="BPS, Statistik Kunjungan Wisatawan Mancanegara 2025 dan Statistik Pengeluaran Wisatawan Mancanegara 2025; Kementerian Pariwisata, Pedoman Strategi Pemasaran Pariwisata 2025; DataReportal Digital 2027, diolah."
 f.done(y,note,source,rows,md=(headers,d))
 with open(os.path.join(OUT,f.slug+".md"),"a",encoding="utf-8") as o:
  o.write("\n## Kandidat pasar alternatif di luar 15 negara\n\n| "+" | ".join(ah)+" |\n| "+" | ".join(["---"]*len(ah))+" |\n")
  for r in alt:o.write("| "+" | ".join(r)+" |\n")
  o.write("\nKandidat pasar alternatif dapat dipertimbangkan pada peninjauan berikutnya dan belum ditetapkan sebagai pasar fokus.\n")

if __name__=="__main__":run(globals())
