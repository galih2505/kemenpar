# -*- coding: utf-8 -*-
"""Keputusan final 28 Desember 2026, rujukan bab, dan perbandingan dengan Kemenpar."""
from collections import Counter

DB = "Diterima bersyarat"
U = {}
def put(n, status, nilai, rek=None):
    U[f"R{n:02d}"] = (status, nilai, rek)

put(1, "Diterima",
 "Arah nilai tambah ekonomi dan keberlanjutan ini sejalan dengan visi Rencana Strategis (Renstra) 2025–2029, “Pariwisata yang Berkualitas dan Berkelanjutan”, yang menggeser orientasi dari jumlah kunjungan ke nilai tambah ekonomi. Rumusannya dilebur ke dalam pernyataan strategis 2025–2027 yang sejalan dengan visi Renstra tersebut agar tidak ada dua rumusan arah.")
put(2, "Ditolak",
 "Pedoman Penyusunan Strategi Pemasaran (Desember 2025) sudah menetapkan nomenklatur “Strategi Pemasaran Pariwisata” dengan empat tahap: analisis situasi, formulasi, penetapan, dan evaluasi. Nama baru berisiko menimbulkan istilah ganda di lingkungan Deputi Bidang Pemasaran, sehingga nama Strategi Pemasaran Pariwisata sebaiknya dipertahankan.")
put(9, "Ditolak",
 "Komunikasi sebaiknya tetap berfokus pada merek induk Wonderful Indonesia tanpa tambahan tagline (semboyan merek). Kesadaran merek diukur melalui Brand Awareness Index (BAI) atas merek Wonderful Indonesia, bukan atas narasi turunannya. Klaim Brand Monitoring 2024 tentang ingatan slogan (75%) juga belum dapat diverifikasi.")
put(10, "Ditolak",
 "Pengelompokan berbasis data sudah tersedia, yaitu 7 Pasar Utama dengan pangsa nilai belanja ≥ 5% dan 8 Pasar Potensial, yang dibagi ke wilayah kerja Manca 1–3 serta dibedakan menurut matriks volume–nilai dan tahap funnel. Lapisan Tier akan menambah klasifikasi ketiga tanpa dasar ukur baru, sehingga pengelompokan yang ada sebaiknya dipertahankan.")
put(12, "Ditunda",
 "Pembukaan pasar baru direkomendasikan untuk ditunda. Lima belas negara fokus Renstra Deputi menyumbang 80,30% nilai belanja wisatawan mancanegara (wisman) pada 2025, sedangkan pagu promosi terbatas. "
 "Data Badan Pusat Statistik (BPS) dan Survei Pengeluaran Wisatawan Mancanegara (Passenger Exit Survey/PES) tahun 2025 mencatat Italia 146.360 kunjungan (+11,60%), belanja per kunjungan US$1.892,78, dan lama tinggal 13,90 malam; Spanyol 140.245 kunjungan (−0,82%), US$1.924,56, dan 15,06 malam; Kanada 97.558 kunjungan (+11,01%), US$1.666,83, dan 13,37 malam; serta Swiss 60.616 kunjungan (+4,28%), US$2.090,18, dan 17,43 malam. "
 "Data negara Nordik (Swedia, Norwegia, Denmark, dan Finlandia) serta Turki juga tersedia dalam tabel dasar BPS/PES, tetapi belum diolah menjadi profil segmen. Vatikan tidak dirinci sebagai negara asal tersendiri sehingga kurang relevan diperlakukan sebagai pasar terpisah. "
 "Sebagai pembanding, terdapat pasar lain di luar 15 negara sasaran, sebagian dengan volume kunjungan yang setara atau lebih tinggi, yaitu Filipina 246.728 kunjungan dan Selandia Baru 181.081 kunjungan pada 2025, serta Taiwan 183.341 kunjungan dan Hong Kong 56.302 kunjungan pada 2024 (angka awal; tidak dirinci dalam publikasi BPS 2025). Perbandingan ini menunjukkan bahwa opsi pasar pengamatan lebih luas daripada daftar pasar baru tersebut. "
 "Data dasar ini belum mencukupi sebagai pijakan pembukaan promosi aktif karena belum tersedia kajian segmen, BAI, data pencarian, dan data perilaku kanal. Pasar-pasar alternatif sebaiknya dipantau secara berkala, selaras dengan V-57, tanpa anggaran promosi aktif di luar 15 pasar sasaran.")
put(14, DB,
 "Pertumbuhan wisman melambat menjadi 1,65% pada Juni–Oktober 2026 dan konflik Timur Tengah menekan pasar jarak jauh. Penyesuaian alokasi promosi sebaiknya dilakukan melalui evaluasi triwulanan berdasarkan pemicu konektivitas, bukan ditetapkan tetap untuk setahun. Penyesuaian ini selaras dengan penggunaan koridor hub Asia pada R62 dan tidak berarti meninggalkan pasar jarak jauh secara permanen.")
put(19, DB,
 "Acara lintas perbatasan (cross-border event) dapat dipertimbangkan secara terintegrasi dengan paket pasar tetangga (R15) dan Karisma Event Nusantara (KEN). Pelaksanaannya sebaiknya terbatas pada koridor perbatasan yang siap, seperti Kepulauan Riau–Singapura/Malaysia. Data pelintas harian di Indonesia belum dipisahkan dari kunjungan lain. Oleh karena itu, direkomendasikan penggunaan indikator kinerja utama (key performance indicator/KPI) tersendiri agar kunjungan harian (one-day tour), misalnya dari Singapura ke Batam atau Bintan dan kembali pada hari yang sama, tercatat secara jelas. Pencatatan tersebut sebaiknya dipisahkan dari KPI utama perpanjangan lama tinggal.")
put(31, DB,
 "Desa wisata dapat dipertimbangkan secara selektif sebagai pelengkap paket wisata dengan membedakan dua konteks. Pertama, di Bali dan destinasi berbasis wisman, pengunjung menginap di pusat akomodasi seperti Kuta dan Ubud serta mencari pengalaman autentik tambahan. Promosi di wilayah ini sebaiknya menampilkan daya tarik wisata di dalam desa, bukan label desa yang bersifat umum. Kedua, di luar Bali, khususnya Jawa, kunjungan didominasi wisata sekolah wisatawan nusantara (wisnus), seperti study tour, field trip, dan field study (kunjungan belajar). Untuk konteks kedua, direkomendasikan koordinasi lintas kementerian dengan Kementerian Pendidikan Dasar dan Menengah (Kemendikdasmen), bukan penjualan komersial massal setiap desa melalui agen perjalanan daring (online travel agency/OTA).")
put(36, "Ditolak",
 "Tema komunikasi tambahan berisiko memecah fokus merek induk Wonderful Indonesia, terutama karena ingatan merek masih lemah di sejumlah pasar. Komunikasi sebaiknya tetap berfokus pada Wonderful Indonesia. Unsur keautentikan dapat diwujudkan melalui isi cerita tentang produk dan pengalaman wisata sesuai minat tiap pasar.")
put(41, DB,
 "Keep the Wonder dan Gerakan Wisata Bersih dapat dipertimbangkan sebagai muatan pesan keberlanjutan di bawah merek induk Wonderful Indonesia, bukan sebagai kampanye terpisah. Pesan ini sebaiknya hanya digunakan pada destinasi yang kebersihan dan daya dukungnya memadai. Daya dukung Raja Ampat, Wakatobi, Morotai, dan Bali sebaiknya diperiksa sebelum promosi ditingkatkan. Perbaikan fisik destinasi dapat dijalankan melalui koordinasi lintas kementerian dan lembaga (K/L).")
put(43, DB,
 "Konsistensi merek Wonderful Indonesia sebaiknya tetap dijaga karena BAI 2024–2025 bergerak berbeda antarpasar (India 2,38 → 3,08; Australia 2,11 → 2,03). Narasi keamanan, termasuk isi tagar #SafeDestinationatSereneArchipelago dari Paparan Pivot, dapat dimasukkan ke dalam informasi perjalanan praktis tanpa kampanye atau tagar tersendiri.")
put(52, "Ditolak",
 "Transaksi wisman sudah berjalan melalui OTA, maskapai, dan agen perjalanan. Situs pemesanan milik kementerian berisiko menyaingi mitra penjualan dan memerlukan biaya pembangunan serta pemeliharaan. Situs indonesia.travel sebaiknya berperan sebagai pengarah trafik melalui tautan pelacakan yang terukur ke OTA dan operator mitra.")
put(53, DB,
 "Daripada menggunakan satu duta global (Global Ambassador), direkomendasikan penggunaan kreator atau tokoh lokal yang relevan di tiap pasar sasaran, dengan KPI yang jelas. Contohnya adalah kreator muslim bagi Malaysia serta kreator dan perencana pernikahan bagi India pada tahap Advokasi. Satu duta global sulit menjangkau pasar dengan minat yang berbeda.")
put(54, "Ditolak",
 "Belum tersedia kajian atau pendataan mengenai film maupun musik yang benar-benar menggerakkan kunjungan ke Indonesia. Contoh domestik yang tumbuh secara organik dengan biaya rendah, seperti Ada Apa dengan Cinta? 2, bersifat sangat rentan, sedangkan konsumsi film telah bergeser ke platform streaming berbayar seperti Netflix. Tanpa skala besar seperti The Lord of the Rings di Selandia Baru, pendekatan ini sebaiknya dibiarkan tumbuh secara organik. Integrasinya ke dalam promosi dengan tema yang berdekatan dapat dipertimbangkan apabila muncul momentum.")
put(55, "Ditolak",
 "Integrasi sistem miles (poin penerbangan) atau program loyalitas berada di luar kewenangan langsung kementerian dan memerlukan perjanjian komersial dengan maskapai. Kerja sama strategis dengan maskapai tetap dapat dijalankan secara aktif melalui kerja sama terpadu dengan OTA, agen perjalanan, dan maskapai (R48), co-branding dan kemitraan pemerintah–swasta (R56), serta promosi rute bersama pemerintah daerah (R61).")
put(57, DB,
 "Peran fasilitasi Perwakilan Republik Indonesia dan Kementerian Luar Negeri (Kemlu) diakui sesuai Undang-Undang Nomor 18 Tahun 2025, Pasal 11M, 17T, dan 17U. Segmen minat khusus, seperti petualang Jerman dan Prancis, sebaiknya tetap dijangkau melalui operator spesialis dan bursa pariwisata. Diaspora Indonesia, termasuk generasi kedua dan ketiga seperti diaspora Jawa di Belanda hingga Suriname yang memiliki ikatan budaya, serta diaspora di Malaysia yang rutin mengunjungi keluarga, belum dijadikan kanal resmi utama. Segmen ini layak didata dan dapat dipertimbangkan untuk difasilitasi secara bertahap.")
put(60, DB,
 "AI Command Centre dan Smart Tourism Hub dapat dikembangkan secara bertahap dan modular, menyerupai dasbor data terpadu. Tahap awal dapat menggunakan data publik BPS dan data internal Kementerian Pariwisata yang tersedia tanpa biaya sehingga pemantauan pemicu dapat segera dimulai. Data tersebut dapat diperkaya dengan langganan data komersial di luar institusi pemerintah, yaitu data pencarian digital, kapasitas penerbangan, tren OTA, dan pemantauan media sosial (social listening), sesuai ketersediaan anggaran, untuk memperoleh sinyal pemicu yang cepat. Sementara itu, berbagi data operasional lintas K/L sebaiknya tetap dikoordinasikan.")
put(62, DB,
 "Pembukaan rute langsung berada pada kewenangan Kementerian Perhubungan (Kemenhub) dan keputusan komersial maskapai. Peran Kementerian Pariwisata sebaiknya terbatas pada dukungan koordinasi dan advokasi lintas K/L bersama Kemenhub dan maskapai untuk mengurangi ketergantungan pada satu koridor transit, selaras dengan R61. Promosi aktif pada 2026–2027 sebaiknya tetap bertumpu pada koridor hub Asia dan paket multidestinasi 10–14 malam.")
put(63, DB,
 "Penyesuaian anggaran promosi dapat dipertimbangkan berdasarkan kesenjangan antara pagu Rp210,1 miliar dan proyeksi Renstra Rp484,8 miliar pada 2026, serta hasil evaluasi kinerja terukur. Perbandingan rasio anggaran antarnegara ASEAN belum tepat dijadikan dasar karena datanya belum setara.",
 "Peningkatan anggaran promosi")

S = {
 "1.3": ("I", "Maksud dan Tujuan"),
 "1.7": ("I", "Kerangka Penyusunan"),
 "2.1.2": ("II", "Renstra Kementerian Pariwisata dan Deputi Bidang Pemasaran"),
 "2.1.3": ("II", "Target Kinerja Lima Tahunan"),
 "2.1.6": ("II", "Alokasi Anggaran"),
 "2.1.7": ("II", "Realisme Target 2029"),
 "2.3.1": ("II", "Wisatawan Mancanegara"),
 "2.3.2": ("II", "Wisatawan Nusantara"),
 "3.1": ("III", "Penentuan Fokus Pasar"),
 "3.1.1": ("III", "Pasar Utama dan Pasar Potensial"),
 "3.1.2": ("III", "Penetapan Fokus Pasar"),
 "3.1.3": ("III", "Fokus Minat"),
 "3.2.1": ("III", "Tingkat Kesiapan Destinasi"),
 "3.2.2": ("III", "Fokus Destinasi"),
 "3.2.4": ("III", "Fokus Daya Tarik"),
 "3.3": ("III", "Strategi Pemasaran"),
 "3.3.1": ("III", "Pencocokan Produk dan Pasar"),
 "3.3.1.6": ("III", "Produk dan Destinasi Prioritas per Negara"),
 "3.3.2": ("III", "Aktivitas Pemasaran menurut Posisi Pasar dalam Marketing Funnel"),
 "3.3.3": ("III", "Kanal Promosi"),
 "3.3.3.3": ("III", "Rekomendasi Pesan Kunci dan Penerapan Through the Line"),
 "3.3.4": ("III", "Kanal Distribusi"),
 "3.3.4.3": ("III", "Indikator Kinerja dan Kebutuhan Data"),
 "3.4": ("III", "Rangkuman Strategi Pemasaran per Negara"),
 "4.2": ("IV", "Evaluasi Triwulanan"),
 "4.3": ("IV", "Evaluasi Tahunan"),
 "4.4": ("IV", "Indikator, Nilai Dasar, dan Target"),
 "5.5": ("V", "Ajudikasi Materi dan Strategic Statement"),
}
M = [
 "1.3,5.5", "1.7", "1.7,3.3", "3.3.2", "2.1.3,4.4", "2.1.7", "3.4,4.4", "4.4", "3.3.3.3",
 "3.1.1", "3.1.2", "3.1.2,3.4", "3.1.2,4.2", "3.1.2,4.2", "3.1.2,3.3.1", "2.3.1,3.3.1", "2.3.1,3.1",
 "3.4", "3.3.1,4.4", "3.3.2", "3.1.3", "3.1.3",
 "3.2.2", "3.1.3", "3.1.3", "3.3.1.6", "3.3.1.6", "3.3.1.6", "3.4", "3.1.3", "3.2.4,3.3.1", "3.3",
 "3.3.3.3", "3.3.3.3", "3.3.3.3", "3.3.3.3", "3.3.3.3", "3.3.3.3", "3.3.3.3", "3.3.3.3",
 "3.2.1,3.3.3.3", "3.3.2", "3.3.3.3", "2.3.2,3.3.3.3", "2.3.2,3.3",
 "3.3.2,3.3.3", "3.3.3", "3.3.4", "3.3.3", "3.3.3", "3.3.4", "3.3.4", "3.3.3", "3.3.3.3",
 "3.3.4", "3.3.4,3.4", "3.3.4,3.4", "3.3.3.3",
 "3.3.3", "3.3.4.3,4.2",
 "3.3.4,3.4", "3.3.4,3.4", "2.1.6,4.3",
]
assert len(M) == 63

def ref(spec):
    groups = []
    for code in spec.split(","):
        ch, name = S[code]
        if groups and groups[-1][0] == ch:
            groups[-1][1].append(f"{code} {name}")
        else:
            groups.append((ch, [f"{code} {name}"]))
    return "; ".join(f"Bab {ch} (" + "; ".join(parts) + ")" for ch, parts in groups)

# No. Kemenpar, rekomendasi, status Kemenpar, butir matriks, selaras, keterangan
K = [
 (1, "North Star pemasaran pariwisata", "Diterima", [1], True, "Arah nilai tambah ekonomi dan keberlanjutan sama."),
 (2, "Ganti nama menjadi Marketing Plan", "Diterima bersyarat", [2], False, "Nama Strategi Pemasaran Pariwisata dipertahankan sesuai Pedoman."),
 (3, "Pengelompokan pasar dalam 3 Tier", "Diterima", [10], False, "Pengelompokan Pasar Utama dan Pasar Potensial, Manca 1–3, serta matriks volume–nilai dipertahankan."),
 (4, "Tiongkok bukan fokus utama", "Ditolak", [11], True, "Tiongkok tetap menjadi Pasar Utama."),
 (5, "Pasar baru", "Ditunda", [12], True, "Pasar baru dicatat sebagai daftar pengamatan."),
 (6, "Green storytelling, smart tourism hub, dan desa wisata", "Diterima", [31, 41, 60], True, "Ketiga arah diterima dengan penyesuaian pelaksanaan."),
 (7, "Sub-brand Indonesia IP Series", "Ditolak", [33], True, "Sub-brand baru tidak digunakan."),
 (8, "Taste Indonesia dan Blue Escape", "Ditolak", [39], True, "Nama kampanye baru tidak digunakan."),
 (9, "Optimalisasi reguler", "Diterima", [47, 48, 50], True, "Pameran, kerja sama OTA, dan retargeting dilanjutkan."),
 (10, "Optimalisasi taktikal", "Diterima", [27, 51], True, "Paket lanjutan dan promosi musim sepi dilanjutkan dengan penyesuaian."),
 (11, "Booking microsite hub dan Global Ambassador ber-KPI", "Ditunda", [52, 53], False, "R52 tidak digunakan; R53 diterima bersyarat untuk kreator lokal per pasar."),
 (12, "Music dan film-induced tourism", "Ditunda", [54], False, "Belum tersedia bukti dampak terhadap kunjungan."),
 (13, "Tema Authentically Indonesia", "Perlu keputusan", [36], False, "Komunikasi tetap berfokus pada Wonderful Indonesia."),
 (14, "Arsitektur program dan kampanye taktikal-kontekstual", "Diterima", [34, 38, 40, 44], True, "Merek induk dan kampanye tematik utama dipertahankan; sebagian program tidak digunakan secara terpisah (R33, R37)."),
 (15, "Skema matriks KPI A/B berbasis awareness", "Diterima bersyarat", [20], True, "BAI digunakan untuk menentukan tahap funnel."),
 (16, "Fokus ke 7 pasar Asia Pasifik", "Diterima", [13], True, "Tujuh pasar menjadi prioritas sementara saat krisis."),
 (17, "Penetrasi pasar tetangga dan cross-border event", "Diterima", [15, 19], True, "Paket pasar tetangga dan acara lintas perbatasan diintegrasikan."),
 (18, "Tagar #SafeDestinationatSereneArchipelago", "Ditunda", [43], True, "Tagar tersendiri tidak digunakan; informasi keamanan masuk ke informasi perjalanan."),
 (19, "Perluasan Bebas Visa Kunjungan", "Diterima (advokasi)", [61], True, "Dilanjutkan sebagai koordinasi lintas K/L."),
 (20, "Insentif konektivitas", "Diterima (advokasi)", [61], True, "Dilanjutkan sebagai koordinasi lintas K/L."),
 (21, "Tambahan anggaran promosi", "Diterima", [63], True, "Penyesuaian anggaran dipertimbangkan berdasarkan kesenjangan pagu dan evaluasi kinerja."),
 (22, "Kerja sama terpadu dan co-branding Mayapada", "Diterima", [56], True, "Kemitraan dilanjutkan dengan perincian lingkup dan indikator."),
 (23, "Penerbangan langsung dari Eropa dan Amerika", "Diterima", [62], True, "Dilanjutkan sebagai koordinasi dan advokasi lintas K/L."),
 (24, "Peran Perwakilan RI dalam pemasaran", "Diterima", [57], True, "Peran fasilitasi Perwakilan RI dan Kemlu diakui."),
 (25, "Misi ASPA atau pertumbuhan jumlah wisatawan", "Ditunda", [5], True, "Logika volume dan nilai dipertahankan; angka sasaran perlu diperbarui."),
 (26, "AI Indonesia.travel", "Diterima", [59, 60], True, "Pengembangan dilakukan secara bertahap."),
]

STATUSES = ["Diterima", "Diterima bersyarat", "Ditunda", "Ditolak"]
EXPECTED = [6, 39, 1, 17]
TITLE = "Matriks Ajudikasi Rekomendasi Gabungan (63 Butir) — Bab V"
REF_HEADER = "Rujukan Bab / Subbab"
REF_NOTE = ("Kolom Rujukan Bab / Subbab disiapkan agar tim Kementerian Pariwisata dapat langsung menelusuri paparan tiap butir "
            "dalam Laporan Versi 2. Nomor halaman akan ditambahkan pada tahap tata letak akhir dokumen.")
COMP_NOTE = ("Keselarasan dinilai berdasarkan arah substantif. Status Diterima bersyarat dihitung selaras dengan Diterima "
             "apabila arah programnya sama. Penomoran Kemenpar mengikuti presentasi sintesis 22 Oktober 2026 dan berbeda dari penomoran matriks ini.")

def apply(items):
    by = {x["no"]: x for x in items}
    for k, (st, nilai, rek) in U.items():
        by[k]["status"] = st
        by[k]["nilai"] = nilai
        if rek:
            by[k]["rek"] = rek
    by["R59"]["nilai"] = by["R59"]["nilai"].replace(
        "pada baris ini dan pada pusat data pariwisata nasional.",
        "pada baris ini dan pada pusat data pariwisata nasional (R60).")
    by["R04"]["nilai"] = by["R04"]["nilai"].replace(
        "dengan tahap final 15 negara telah ditetapkan sesuai data terbaru.",
        "sedangkan tahap final 15 negara telah ditetapkan sesuai data terbaru.")
    for i, x in enumerate(items):
        x["rujukan"] = ref(M[i])
    cnt = Counter(x["status"] for x in items)
    assert [cnt[s] for s in STATUSES] == EXPECTED, cnt
    return items

def comparison(items):
    by = {x["no"]: x for x in items}
    rows = []
    for n, name, ks, ids, aligned, note in K:
        ours = "; ".join(f"R{i:02d}: {by[f'R{i:02d}']['status']}" for i in ids)
        rows.append([f"R{n:02d}", name, ks, ours, "Selaras" if aligned else "Berbeda", note])
    return rows

def section_summary(items):
    rows = []
    for sec in dict.fromkeys(x["bagian"] for x in items):
        c = Counter(x["status"] for x in items if x["bagian"] == sec)
        rows.append([sec] + [str(c[s]) for s in STATUSES] + [str(sum(c.values()))])
    c = Counter(x["status"] for x in items)
    rows.append(["Jumlah"] + [str(c[s]) for s in STATUSES] + [str(len(items))])
    return rows

def intro(items):
    c = Counter(x["status"] for x in items)
    a = sum(1 for k in K if k[4])
    return [
        f"Matriks ini ditempatkan pada Bab V, subbab 5.5 Ajudikasi Materi dan Strategic Statement, Laporan Versi 2. "
        f"Matriks menggabungkan 57 butir ajudikasi rekomendasi dengan 6 butir tambahan dari tabel ajudikasi materi strategi sebelumnya (V-64). "
        f"Pembaruan ini mencatat keputusan 28 Desember 2026.",
        f"Dari 63 butir, {c['Diterima']} butir berstatus Diterima, {c['Diterima bersyarat']} butir Diterima bersyarat, "
        f"{c['Ditunda']} butir Ditunda (R12), dan {c['Ditolak']} butir Ditolak. "
        f"Dibandingkan dengan 26 butir sintesis Kementerian Pariwisata tanggal 22 Oktober 2026, {a} butir selaras dan "
        f"{len(K)-a} butir berbeda, yaitu R02, R10, R36, R52, dan R54.",
        REF_NOTE,
    ]

COMP_HEADERS = ["No. Kemenpar", "Rekomendasi", "Status Kemenpar", "Opsi Status Matriks", "Keselarasan", "Keterangan"]
SUM_HEADERS = ["Bagian", *STATUSES, "Jumlah"]
