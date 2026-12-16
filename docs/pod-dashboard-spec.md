# Spesifikasi Dashboard Performance POD

Dokumen ini menerjemahkan sketsa catatan "POD" menjadi aturan yang bisa diimplementasikan.
Semua keputusan untuk bagian yang ambigu ditandai **[ASUMSI]**. Asumsi ini perlu divalidasi
oleh tim operasional/POD sebelum go-live. Nilai yang bisa berubah ada di `config/pod.php`.

## 1. Tujuan

- Memantau **POD yang wajib kembali (POD Balik)**: berapa yang sudah kembali, berapa yang belum, dan sudah berapa lama.
- Menunjukkan **siapa yang harus ditindaklanjuti**: cabang/perwakilan tujuan dan customer dengan backlog atau overdue terbesar.
- Mengukur **performa pengembalian**: return rate, rata-rata lead time, dan persentase on-time terhadap SLA.
- Setiap angka bisa **di-drill sampai level AWB** dan **diekspor ke Excel**.

## 2. Hierarki angka (acuan user, 30 Nov 2026)

Setiap angka mengikuti urutan ini (tanpa kode singkatan; di layar kelompok ditandai garis warna — lihat `docs/design.md` v26):

```
Semua kiriman
├── Terkirim                          delivered_at terisi
│   ├── POD Balik                     pod_required = true   ← dasar semua persentase & target POD
│   │   ├── Sudah Balik               POD fisik kembali
│   │   │   ├── Balik di M+0          M = month (bulan) kirim/POS; bulan kembali = bulan POS
│   │   │   ├── Balik di M+1
│   │   │   ├── Balik di M+2
│   │   │   └── Balik > M+2
│   │   │   (+ checkpoint yang sudah dilewati: POD → PODR → PODS → PODP → Arsip, urutan dari config)
│   │   └── Belum Balik               warna umur relatif SLA
│   │       ├── Masih di Pelanggan
│   │       ├── PODC
│   │       ├── Redoc
│   │       └── Upload
│   └── Bukan POD Balik               pod_required = false
└── Belum Terkirim                    delivered_at kosong (wajib POD balik maupun tidak) — di luar kinerja POD
```

- **M+n** = selisih bulan kalender antara tanggal POD kembali dan tanggal POS.
- **Checkpoint** (`config/pod.php` → `checkpoints`) bersifat dinamis: daftar & urutan diatur di satu tempat; "sudah melewati X" = AWB punya tanggal checkpoint X. Menukar urutan tidak mengubah jumlah. PODR = **Proof of Delivery Receive**, PODS = **Proof of Delivery Send** (dikonfirmasi 14 Des 2026); STPOD tetap disimpan sebagai nomor dokumen dan bisa dijadikan checkpoint dengan menambah satu baris config.
- Warna umur hanya untuk **Belum Balik**. Belum terkirim menampilkan umur sejak POS tanpa warna.
- Implikasi data: tanggal per checkpoint per AWB (tabel `pod_checkpoints(awb, code, at)` atau kolom per kode) — entitas baru, perlu keputusan arsitektur.

### Pohon status lama (sketsa awal, digantikan oleh hierarki di atas)

```
POD
├── Tidak Balik                  pod_required = false
└── Balik                        pod_required = true
    ├── Belum Balik
    │   ├── Not Yet Delivered    NOT_DELIVERED
    │   └── Delivered            (paket terkirim, POD fisik belum kembali)
    │       ├── Masih di Pelanggan   MASIH_DI_PELANGGAN
    │       ├── PODC                 PODC
    │       ├── Redoc                REDOC
    │       └── Upload               UPLOAD
    └── Sudah Balik
        ├── STPOD                STPOD
        ├── PODP                 PODP
        └── Arsip                ARSIP
```

**Intracity / Domestik** di sketsa digambar bersilangan ke Belum Balik dan Sudah Balik.
Artinya keduanya **dimensi pemisah**, bukan level hierarki. Di dashboard, keduanya tampil sebagai
kolom pada pohon status dan sebagai filter.

**Arti status** (✅ = dikonfirmasi user bisnis 25 Nov 2026):

| Kode | Arti |
|---|---|
| Masih di Pelanggan | [ASUMSI] POD fisik masih ditahan penerima (menunggu cap/tanda tangan) |
| PODC ✅ | Proof of Delivery Centralize: POD diurus secara tersentralisasi |
| Redoc ✅ | Redocumentation: POD didokumentasikan ulang |
| Upload | [ASUMSI] Soft copy POD sudah di-upload, fisik belum diserahterimakan |
| STPOD ✅ | Serah Terima Proof of Delivery |
| PODP ✅ | Nomor resi yang memuat banyak POD untuk dikirim ke pelanggan (satu PODP → banyak AWB) |
| Arsip | [ASUMSI] POD sudah diarsipkan |

Implikasi data: tabel kanonik perlu kolom `stpod_no` dan `podp_no` supaya satu resi PODP bisa ditelusuri ke AWB-AWB di dalamnya.

## 3. Aturan aging

| Kondisi | Umur dihitung dari | Makna |
|---|---|---|
| Belum Balik, Not Yet Delivered | `as_of − shipment_date` | umur kiriman yang belum terkirim |
| Belum Balik, Delivered (4 status) | `as_of − delivered_at` | umur POD outstanding sejak paket diterima |
| Sudah Balik | `pod_returned_at − delivered_at` | lead time pengembalian POD |
| Tidak Balik | – | tidak di-aging |

- Satuan: **hari kerja (HK)** ✅. Hari kirim/delivered = hari ke-0. **[ASUMSI]** Hari kerja Senin–Jumat (prototype punya pilihan Senin–Sabtu); libur nasional belum diperhitungkan dan perlu tabel kalender libur.
- **Bucket "per 5 hari × 6":** 0–5, 6–10, 11–15, 16–20, 21–25, 26–30, ditambah **>30** supaya tidak ada data yang hilang.
- **Warna severity relatif terhadap SLA customer** ✅ (s = 6 atau 7 HK):

| Warna | Arti | Rumus | SLA 6 HK | SLA 7 HK |
|---|---|---|---|---|
| Hitam | Aman | 0 … s−3 | 0–3 | 0–4 |
| Oranye | Mendekati SLA | s−2 … s−1 | 4–5 | 5–6 |
| Merah | Lewat SLA | s … s+3 | 6–9 | 7–10 |
| Ungu | Eskalasi (≥ 4 HK lewat SLA; dulu "Kritis") | ≥ s+4 | ≥10 | ≥11 |

  Untuk SLA 6 HK hasilnya sama dengan catatan asli (gap hari ke-9 masuk merah).
- **"Sort"** di sketsa diterjemahkan sebagai urutan default daftar detail: **umur terlama di atas**. Semua kolom utama bisa diurutkan ulang.

## 4. KPI dan SLA

| KPI | Rumus |
|---|---|
| Total POD Balik | COUNT(pod_required = true) |
| Return rate | Sudah Balik / POD Balik |
| Belum Balik | Not Yet Delivered + Delivered |
| Overdue | Belum Balik dengan umur ≥ 10 hari (ungu) |
| Rata-rata lead time | AVG(pod_returned_at − delivered_at) untuk Sudah Balik |
| On-time return | Sudah Balik dengan lead time ≤ SLA scope |
| Target pengembalian bulan lalu | Kohort = POD Balik dengan `pos_date` di bulan kalender sebelumnya. Sudah Balik / kohort ≥ `targets.return_last_month_pct` (bisa diatur; nilai awal 90 **[ASUMSI]**) |
| Target pengembalian ≥ 2 bulan | Kohort = POD Balik dengan `pos_date` ≤ akhir bulan ke-2 sebelumnya. Wajib 100%: sisa harus 0 |

**SLA kembali POD ✅:** ditentukan **per pelanggan**, 6 atau 7 hari kerja sejak delivered.
Perlu kolom `sla_days` di master customer. "Melewati SLA (total)" (KPI 4) = POD delivered yang belum kembali dengan umur > SLA pelanggan.
Catatan: aplikasi Laravel saat ini masih memakai SLA per scope (5/10 hari kalender); akan disesuaikan setelah UX prototype disetujui.

### Target bertingkat per bulan kirim (30 Nov 2026)
- Dua tingkat, dihitung per **bulan tanggal POS** (kohort kiriman), **tidak terpengaruh filter periode**, tetap mengikuti filter customer/kantor/level/region/cabang:
  1. **Kiriman 1 bulan lalu** (mis. Oktober saat ini November): persentase sudah balik ≥ target yang bisa diatur (`config/pod.php` → `targets.return_last_month_pct`).
  2. **Kiriman 2 bulan lalu dan sebelumnya**: wajib 100% sudah balik.
- Bulan berjalan belum diberi target.
- **Sisa** (belum balik) selalu dipecah: **belum terkirim** (Not Yet Delivered) + **terkirim, POD belum balik** (Delivered). Setiap angka membuka daftar AWB-nya.
- Tampil di bagian Kondisi di bawah 4 angka utama. Kotak "Perlu tindakan" di atas 4 angka utama menampilkan 4 kartu target (M+2, M+1, tepat waktu, POD ungu); yang belum tercapai di depan, masing-masing dengan selisih poin dan AWB + Rp yang perlu ditindak (klik = daftar AWB). Warna: tercapai = hijau, di bawah = batang berongga.
- **[ASUMSI]** kohort memakai `pos_date` agar kiriman yang belum terkirim ikut dihitung. Alternatif: `delivered_at` (yang belum terkirim tidak masuk target). Diatur di `targets.cohort_date`.

## 5. Alur layar (summary → detail)

> Prototype UI/UX interaktif (data simulasi): `prototype/pod-dashboard.html`. Detail dibuka lewat **modal**, bukan pindah halaman.
> Target: dashboard bisa dipahami < 1 menit, lewat kalimat "Ringkasan 1 menit" + status kesehatan + 5 KPI berwarna.


1. **Summary** (`/pod`)
   - Filter global: periode tanggal kirim (default 90 hari terakhir), Customer, PCP/Perwakilan, Cabang, Tier kota, Scope.
   - 6 kartu KPI, chip distribusi warna, Pohon Status × Intracity/Domestik, Performa Pengembalian, matriks Aging Belum Balik, matriks Lead Time Sudah Balik, dan Top-15 per Cabang/Perwakilan serta per Customer.
   - **Semua angka adalah link.** Nama cabang/customer memfilter ulang summary.
2. **Detail** (`/pod/detail?node=…&bucket=…&color=…&scope=…`)
   - Breadcrumb pohon (bisa naik level), chip "Rinci ke" (turun level), chip warna (toggle), cari AWB, kolom bisa diurutkan, paging 50 baris.
   - **Invarian yang dijaga test otomatis:** angka di summary = jumlah baris di detail untuk filter yang sama.
3. **Export Excel** (`/pod/export`, dari summary atau detail) berisi 5 sheet: Summary, Aging (belum balik dan lead time), Per Cabang, Per Customer, Detail.
   Sheet Detail mengikuti drill-down aktif. Tanpa drill-down, isinya semua POD Balik. Maksimal `POD_EXPORT_MAX_ROWS` baris.

### Keputusan UI/UX prototype v3 (25 Nov 2026)

- Bahasa default **English**, bisa pindah ke Bahasa Indonesia.
- Tidak ada kata/logo perusahaan di UI.
- Filter: Tanggal kirim (**preset** *atau* **rentang tanggal**), Customer, Scope, **Internal / Perwakilan**, **Tier** (Tier 1 · kota utama, Tier 2 · kota lanjutan, Remote Area; sebelum v28 bernama Branch level) › **Cabang utama** (v29: hanya cabang utama, dikelompokkan per Region; sub-cabang ikut terhitung).
- Semua angka cabang = **cabang tujuan** (yang mengantar & wajib mengembalikan POD). Cabang asal tampil di daftar AWB.
- Angka hari selalu bulat (tanpa desimal); persentase 1 desimal.
- Banner kondisi hanya menyebut alasan pemicu; latarnya mengikuti warna alasan utama (ungu bila penyebabnya POD eskalasi/ungu).
- Tabel aging: **angka** diwarnai sesuai warna umur dominan di sel itu (bukan latar).

### Master cabang dari coverage area (v5, 25 Nov 2026)

Sumber: `coverage_area_20260123.xlsx` (90.202 area). File mentah **tidak** disimpan di repo; ringkasan per cabang
dibangun dengan `python3 -I prototype/tools/build_branch_master.py <file.xlsx>` → `prototype/data/branch-master.json`.

| Kolom sumber | Dipakai sebagai |
|---|---|
| 3 huruf awal `CityCode` | Kode cabang tujuan (461 cabang domestik) |
| `Tier`: Tier 1 / Tier 2 / Remote Area (= `Tipe tujuan` KOTA UTAMA / KOTA LANJUTAN) | Filter **Tier** (v28, label = nilai data): **Tier 1 · kota utama / Tier 2 · kota lanjutan / Remote Area** — 892 / 6.475 / 210 area kecamatan. Kode internal tetap BRANCH/SUB/SITE |
| `Office_Type` | Cabang, Satelit → **Internal**; Agen, Perwakilan → **Perwakilan** [ASUMSI untuk Satelit & Agen] |
| `RegionName` | Region rinci dari baris kecamatan (SUMATERA, KALIMANTAN, JATIMBARA, JABATENG, DKI JAKARTA, SUMAPA, …) |

Temuan kualitas data:
- **Koreksi v13 — hanya baris kecamatan yang dipakai.** 82.774 baris kelurahan (CityCode 12 karakter) selalu bernilai default `Tier 2 / Agen` dan memakai region induk. Versi sebelumnya ikut menghitungnya sehingga, misalnya, Bandung tampak punya 431 area Sub Branch/Agen (seharusnya 66 area Branch/Cabang saja) dan ~18% kiriman ke cabang utama salah tercatat sebagai Sub Branch/Perwakilan. Kelurahan hanya dipakai bila kode tidak punya baris kecamatan (BHR, ERT, MHU, PND → nama diambil dari kecamatan terbanyak; perlu nama resmi).
- **Tier melekat pada area, bukan cabang.** Pola per kode: 333 hanya Sub Branch, 42 hanya Branch, 50 Sub+Site, 23 Branch+Sub, 9 Branch+Sub+Site, 4 Branch+Site (mis. Jakarta: 43 area T1 Cabang + 3 area T2 Agen; Semarang: 17 T1 Cabang + 20 T2 Agen). Filter "Tier" berlaku pada area tujuan kiriman.
- **Office tidak mengikuti tier:** Remote Area kebanyakan dilayani Cabang (161 vs 49 Agen); 127 area Tier 2 dilayani Cabang (mis. Bogor, Depok).
- **Region campuran** pada 10 kode (AGM, BLG, BOG, BYL, NNX, PSN, SRI, SXK, TDP, TGO) → dipakai region terbanyak.
- **Region rinci vs induk:** DKI JAKARTA mencakup Banten (Cilegon, Serang, Pandeglang, Lebak); JABASRA dan KALSTRA muncul juga sebagai region rinci untuk 9 dan 3 kode (Cirebon, Indramayu, Kuningan, Bogor, Tangerang, …; Pesawaran, BHR, MHU).
- **Dua tingkat region bersarang**: baris kecamatan memakai region rinci, baris kelurahan memakai region induk (KALSTRA = Sumatera + Kalimantan; JABASRA = Jateng + Jatimbara + DKI/Banten). Master kini menyimpan keduanya (`r` rinci, `g` induk). Perlu konfirmasi mana yang resmi untuk pelaporan.
- **Simulasi:** asal kiriman domestik = cabang yang punya area Branch dengan kantor internal (bukan lagi 6 hub); dicek otomatis: 12.000 AWB, 0 pelanggaran level/kantor/region/scope terhadap master.
- Ejaan `Office_Type` tidak seragam (Cabang/CABANG, Perwakilan/perwakilan) → dinormalisasi.
- Ada kolom tanpa judul (kolom ke-12) berisi angka pada 4 baris; diabaikan.
- 233 baris INTERNATIONAL dikecualikan.

### Tier 1 = cabang utama resmi (v57, 15 Des 2026)
Masukan user: Tier 1 di peta terlalu banyak, harusnya hanya cabang utama. Aturan baru (menggantikan "Tier melekat pada area" untuk Tier 1/2): **Tier 1 = 41 kode cabang utama resmi** (seluruh area kota/kabupatennya), **Tier 2 = kode cabang lain** (420), **Remote Area tetap dari coverage** (63 kode). Angka 78/415 di v30 di bawah sudah tidak berlaku. Bila cabang utama resmi berubah, cukup perbarui `prototype/data/cabang-utama.csv`.

### Tier = tampilan per kode cabang, zoom pulau (v30, 14 Des 2026)
Masukan user: bila Tier dipilih, tampilkan data seperti Excel coverage; peta diberi area pulau untuk zoom.
- **Tanpa Tier:** per cabang utama (v29). **Tier dipilih** (filter atas atau tombol Tier di peta): peta, 1.1, tooltip, 5.1, dan Excel peta beralih ke **per kode cabang (3 huruf CityCode)** seperti di `coverage_area_20260123.xlsx`, karena Tier melekat pada area kode itu. Hanya kode yang punya area tier tersebut yang muncul (Tier 1 = 78 kode, Tier 2 = 415, Remote Area = 63). Tooltip menyebut region, cabang utamanya, dan jumlah area T1/T2/Remote. Klik titik = AWB kode itu saja (`dst`).
- **Zoom pulau:** tombol Semua · Sumatera · Jawa–Bali · Kalimantan · Sulawesi · Nusa Tenggara · Maluku–Papua di pojok kanan atas peta. Hanya tampilan: angka halaman tidak berubah; daftar 1.1 menampilkan cabang di pulau itu (anggota pulau = provinsi cabang). Ukuran titik & huruf tetap di layar saat diperbesar.
- Laravel: `/api/pod/map?level=…` mengembalikan per `dest_branch_code` bila `level` diisi, per `main_branch_code` bila kosong; pengelompokan pulau = kolom `province` → pulau di master cabang.

### Sub-cabang ikut cabang utama + Tier di peta (v29, 14 Des 2026)
Masukan user: sub-cabang harus ikut cabang induknya, bukan berdiri sendiri; cabang utama "kalau tidak salah 34"; peta diberi filter Tier.
- **Daftar 34 cabang utama tidak ada di `coverage_area_20260123.xlsx`.** Tidak satu pun aturan dari kolom data menghasilkan 34 (Tier 1 = 78 kode, punya area Cabang = 111, Tier 1 + Cabang = 66, mayoritas Cabang = 49, semua area Cabang = 42). Keputusan user: **sementara 49** = kode yang mayoritas area kecamatannya ber-`Office_Type` Cabang.
- Sub-cabang ikut **cabang utama terdekat di region yang sama** (jarak garis lurus; median 149 km, maks 1.384 km untuk region tanpa cabang utama seperti KALSTRA). 47 kode tanpa lokasi = *Cabang utama belum ditentukan* (masuk "Belum di peta" dan tetap tampil di 5.1 agar jumlahnya utuh). Cabang utama DRI belum punya titik lokasi.
- Semua widget memakai cabang utama: peta, 1.1, tooltip (3 cabang anggota teratas + per tier), 5.1, filter **Cabang utama**, Excel. Daftar & detail AWB tetap menampilkan cabang tujuan sebenarnya dan menyebut cabang utamanya; Excel Detail AWB punya kolom Cabang tujuan + Cabang utama.
- **Tier di peta:** tombol Semua · Tier 1 · Tier 2 · Remote Area di atas daftar 1.1 = pintasan filter Tier yang sama (satu sumber, angka seluruh halaman ikut).
- Bangun ulang: `python3 -I prototype/tools/build_main_branch.py <coverage.xlsx>` (sekali, menulis tanda `mk`), selanjutnya tanpa argumen. Daftar resmi `prototype/data/cabang-utama.csv` (`kode_cabang,kode_cabang_utama`) tetap diutamakan bila ada; template: `cabang-utama-usulan.csv`.
- Laravel: kolom `main_branch_code` + `main_branch_source` (resmi/sendiri/usulan/belum) di master cabang; `/api/pod/map` dan peringkat dikelompokkan per `main_branch_code`.

### Cabang sesuai master coverage + filter Tier (v28, 14 Des 2026) — pengelompokan cabang digantikan v29
Masukan user: semua widget yang menampilkan cabang (termasuk peta) dikelompokkan **sesuai contoh data**, ditambah filter tier sesuai contoh data, dan setiap M+x diberi keterangan M = month (bulan).
- **Cabang = kode CityCode 3 huruf** (461 kode) di bawah **RegionName**; area (kecamatan) dan tier-nya ikut kode itu, persis seperti `coverage_area_20260123.xlsx`. Peta, daftar 1.1, tooltip, 5.1, dropdown Cabang tujuan, dan Excel memakai pengelompokan yang sama. Dropdown dikelompokkan per Region (`optgroup`).
- **Pengelompokan "cabang utama" v25 tidak dipakai lagi** di layar. Pengelompokan itu bukan bagian dari data contoh: induknya diusulkan dari jarak terdekat. Field `m`/`ms` di master dan `build_main_branch.py`/`cabang-utama-usulan.csv` tetap disimpan bila nanti ada daftar resmi roll-up.
- **Filter Tier** memakai nilai kolom `Tier`: Tier 1 (= KOTA UTAMA), Tier 2 (= KOTA LANJUTAN), Remote Area. Tier melekat pada **area tujuan** kiriman, jadi satu kode cabang bisa punya AWB di lebih dari satu tier. Tooltip peta dan Excel peta merinci AWB per tier.
- **Urutan cabang** di peta (1.1) = urutan 5.1: AWB terbanyak, lalu Rp terbesar, lalu kode.
- **M = month (bulan) kirim/POS**; M+1 = 1 bulan setelahnya. Keterangan tampil di 2.1, di bawah chip 3.3, di legenda "Balik di", di daftar AWB (tooltip M+n), di detail AWB (bulan kirim & bulan balik), di Aturan, dan di Excel "Kapan balik".
- Excel peta: sheet **Per cabang** (kode, nama, region, AWB per tier, AWB, Rp, %, warna umur, di peta) + **Master cabang & tier** (jumlah area per tier, Office_Type, di peta).
- Untuk Laravel: `/api/pod/map` mengembalikan per `dest_branch_code` (+ `region`, `tiers{T1,T2,REMOTE}`); tidak perlu kolom `main_branch_code`.

### Peta per cabang utama (v25, 30 Nov 2026) — digantikan v28
Ringkasan peta dihitung **per cabang utama**, bukan per provinsi: satu titik per cabang utama di lokasi cabang utama itu; POD belum balik milik sub-cabang & site ikut cabang utamanya.
- **Cabang utama** = kode cabang yang punya area Tier 1 (kota utama) di master coverage: **78 cabang**.
- **Cabang utama & induk setiap cabang** mengikuti **daftar resmi** `prototype/data/cabang-utama.csv` (kolom `kode_cabang,kode_cabang_utama,nama_cabang_utama,jenis,catatan`), dibuat oleh `prototype/tools/import_cabang_utama.py` dari master grup origin (`moriginidgroup.xlsx`, diterima 15 Des 2026): kode cabang = `TLC`, cabang utama = 3 huruf pertama `BranchOriginGroupId`, nama = `CabangUtama`. Hasil: **41 cabang utama**, 274 kode cabang resmi. 7 kode punya lebih dari satu grup (BEJ, CBN, TGO → dirinya; SBA → JKT mayoritas; MAB → TTE, MLN → TRK, SXK → AMQ saat seri) — tercatat di kolom `catatan`. Kode yang tidak ada di daftar (153) ikut cabang utama resmi **terdekat di region yang sama** dan ditandai *di luar daftar resmi*; 34 kode di luar daftar tanpa titik lokasi = *belum ditentukan*. KPO ada di daftar tapi tidak ada di master coverage (diabaikan).
- Bangun ulang: `python3 -I prototype/tools/build_main_branch.py` (setelah build_branch_master & build_geo). Template revisi untuk tim: `prototype/data/cabang-utama-usulan.csv` (isi kolom `kode_cabang_utama_resmi`).
- Wilayah provinsi tetap digambar sebagai latar, tidak bisa diklik. Excel peta: sheet per cabang utama + sheet "Cabang ke cabang utama" (cara penetapan).
- Untuk Laravel: kolom `main_branch_code` + `main_branch_source` (resmi/usulan) di master cabang; `/api/pod/map` mengembalikan per cabang utama (n, v, warna umur, cabang anggota).

### Peta sebaran (v20, 26 Nov 2026 — dasar lokasi)
Lokasi cabang tujuan dibangun dengan `python3 -I prototype/tools/build_geo.py <coverage.xlsx> <IDN_adm_2_kabkota.json> <indonesia-prov.geojson>` (jalankan setelah `build_branch_master.py`). Hasil: `p` (provinsi), `ll` (lon, lat), `q` (cara cocok) per cabang di `branch-master.json`, dan peta provinsi tersederhanakan (±62 KB) di penanda `/*MAP_START*/…/*MAP_END*/`.
- Sumber: batas provinsi "Peta Dasar BAKOSURTANAL 1:250.000" (github.com/ans-4175/peta-indonesia-geojson); titik kabupaten/kota turunan GADM (github.com/rifani/geojson-political-indonesia) — **lisensi GADM non-komersial: untuk produksi ganti dengan data resmi BIG**. File mentah tidak disimpan di repo.
- Penempatan: kabupaten dari DistrictName coverage (343 cabang) → nama cabang (5) → kecocokan kata dibatasi region bisnis (65) → provinsi = poligon yang memuat titik. **48 cabang (±2,4% volume) belum terpetakan** (mis. Sangatta, Konawe, Duri — kabupaten pemekaran baru) dan ditampilkan apa adanya sebagai "Lokasi belum terpetakan".
- Untuk Laravel: tambahkan kolom `province`, `lat`, `lon` di master cabang (sumber BIG/BPS), endpoint `/api/pod/map` mengembalikan belum balik per provinsi (+ warna umur, Rp).

### Mode presentasi
Tombol **Present** membuka layar penuh, menampilkan satu bagian per layar (5 slide), navigasi ← → / bar bawah, Esc keluar.
Angka tetap bisa diklik untuk membuka detail saat presentasi.

### Tanggal POS, basis umur, dan nilai Rupiah (v7)

- **Periode & date picker = tanggal POS** (transaksi dicatat). Tanggal kirim/manifest tetap disimpan untuk perjalanan dokumen.
- **"Umur dihitung dari": Delivered | POS** (default Delivered). Berlaku konsisten untuk umur, aging, warna, rata-rata umur, Melewati SLA (total), dan Tepat Waktu.
  Paket yang belum terkirim selalu dihitung dari POS. [ASUMSI] Saat basis POS dipilih, SLA 6/7 HK juga dihitung dari POS.
- **Setiap jumlah AWB didampingi nominal Rupiah** (ongkos kirim/freight; simulasi di prototype). Ringkas di ringkasan, lengkap di tooltip, tabel AWB, dan Excel.
- **Total kiriman** tampil paling atas: total AWB + Rp, dipecah menjadi POD Balik dan Tidak Balik (jumlah, %, Rp).

Kontrak data tambahan: `pos_date` (wajib, dasar filter periode), `freight_amount` (Rp per AWB), `chargeable_weight` (kg).

## 6. Kontrak data (integrasi produksi)

Dashboard hanya membaca satu tabel kanonik, `pod_shipments` (satu baris per AWB). Lihat
`database/migrations/*_create_pod_shipments_table.php`. Ada dua opsi pengisian:

| Opsi | Kelebihan | Kekurangan |
|---|---|---|
| **A. ETL terjadwal** (mis. tiap 15–60 menit) dari DB operasional ke `pod_shipments` | Query dashboard tidak membebani DB transaksi; skema stabil | Data tertunda sesuai jadwal; perlu job sinkronisasi |
| B. VIEW di DB operasional (read replica) dengan kolom yang sama | Real-time; tanpa job | Bergantung pada skema sistem sumber; perlu index di sumber |

**Rekomendasi: opsi A**, membaca dari read replica. Aturan pemetaan yang wajib dipenuhi sumber:

- `pod_required` = flag layanan/permintaan POD kembali per AWB.
- `pod_status` = status POD **terakhir**, dipetakan ke 8 kode di §2. NULL untuk Tidak Balik.
- `delivered_at` NULL ⇔ `pod_status = NOT_DELIVERED` (untuk POD Balik).
- `pod_returned_at` wajib terisi bila status ∈ {STPOD, PODP, ARSIP}.
- `dest_branch_*` = cabang/perwakilan yang bertanggung jawab mengembalikan POD.
- `service_scope`: **[ASUMSI]** INTRACITY bila kota asal = kota tujuan dan dilayani cabang yang sama, selain itu DOMESTIK.
- `dest_area_code` (CityCode area tujuan) → join ke master coverage untuk `dest_branch_code` (3 huruf awal), `dest_level` (Tier), `dest_office_type` (Office_Type) dan `dest_region`.
- `origin_branch_code`: cabang asal, untuk ditampilkan di detail.

Driver yang didukung oleh ekspresi umur: SQLite (dev/test), SQL Server, MySQL/MariaDB, PostgreSQL
(`app/Services/Pod/AgingSql.php`). Index yang direkomendasikan sudah ada di migrasi.

## 7. Keamanan dan operasional (wajib sebelum produksi)

- [ ] **Autentikasi + RBAC** (disetujui, setelah prototype UI/UX). Saat ini route belum dilindungi. Pasang SSO/login dan batasi user cabang hanya ke cabangnya (scope `dest_branch_code`). Isi data customer termasuk data bisnis sensitif.
- [x] Validasi whitelist semua parameter (`PodFilterRequest`). Literal SQL hanya berasal dari nilai config/enum yang tervalidasi.
- [x] Pencarian AWB meng-escape wildcard LIKE.
- [x] Rentang tanggal dibatasi (default 366 hari) dan export di-throttle (10/menit) dengan batas baris.
- [ ] Monitoring: waktu respon summary dan durasi ETL (Prometheus/Grafana yang sudah ada).
- [ ] Bila volume > ~2 juta baris per periode, pertimbangkan tabel agregat harian/materialized view untuk summary.

## 8. Daftar validasi ke user bisnis

1. Definisi resmi PODC, Redoc, STPOD, PODP; apakah STPOD/PODP dihitung "sudah balik".
2. Titik awal aging (delivered vs tanggal kirim), dan apakah memakai hari kerja.
3. Target SLA kembali per scope, mungkin juga per tier kota.
4. Definisi Intracity vs Domestik di sistem sumber.
5. Siapa saja pengguna dashboard, dan scope akses masing-masing (pusat, cabang, perwakilan, customer?).
6. Target pengembalian kiriman bulan lalu (berapa persen). Kohort target = bulan POS dan penyebut = POD balik yang sudah terkirim (keputusan user 30 Nov 2026).
7. ~~Definisi PODR, PODS~~ — dijawab 14 Des 2026 (Receive / Send). Masih terbuka: urutan checkpoint dan apakah STPOD menjadi checkpoint.
8. ~~Daftar resmi cabang utama~~ — diterima 15 Des 2026 (41 cabang utama). Masih terbuka: cabang utama untuk 187 kode coverage yang tidak ada di master grup origin (sementara: terdekat di region / belum ditentukan), serta KPO yang tidak ada di coverage.
