# FEAT-001 · UI Design

Strategi semua layar: **C — code-native spec**. Prototype `prototype/pod-dashboard.html` (v11) adalah spesifikasi hidup;
komposisi memakai komponen di `docs/design.md`. Tidak ada design tool yang terhubung (katalog AnimatedWebs terblokir network policy sesi ini).

## SCR-DSH-001 · Dashboard ringkasan
**Re-verifikasi v11 (anti "AI look", warna bersih, 25 Nov 2026).**
- **Kerangka:** tanpa sidebar — band header datar (biru tegas, tanpa gradasi/kilau) + kartu filter + bento grid 12 kolom.
- **Ringkasan:** banner status · strip *Since your last visit* · total + bar balik/tidak balik · **3 bullet graph** (Returned; On-time dengan target 80% + pita 0–60/60–80/80–100 + delta vs periode sebelumnya; Critical dengan batas 15%) menggantikan 3 cincin | Focus now | strip 5 KPI (garis rambut 1px, tanpa bayangan) + sparkline.
- **Export per kelompok:** tombol Excel di setiap kepala kartu (now, trend, flow, sev, perf, aging, rank) + export total + export modal.
- **Keterlibatan:** sejak kunjungan terakhir (per kombinasi filter), *Save as my view*, delta periode sebelumnya, Focus now.
- **Kontrak:** `/api/pod/summary` (+ `prev` untuk delta on-time), `/trend`, `/status-tree`, `/aging`, `/performance`, `/ranking`, `/options`, `/export?group=`.
- **States:** default ✓ · tanpa data ✓ · lib grafik gagal ✓ · reduced motion ✓ · HP 390px ✓ · kunjungan pertama ✓ · loading/error API ✗ *gap (T9)*.
- **Kesesuaian:** palet diganti ke nilai yang lebih jernih (lihat design.md §1), peran warna tidak berubah; tokens.json disinkronkan (52 nilai cocok).

**Tambahan v12 (25 Nov 2026).**
- **Intracity vs Domestic** (bagian baru `#s-scope`, slide 4/7): bar porsi kiriman, dua kolom berdampingan (total · POD harus balik · belum balik, bullet Returned / On-time / Critical, bar warna umur, rata-rata HK, lewat SLA) + kalimat kesimpulan. "Show only this" → filter Scope; kolom yang tersaring tampil redup dengan "Compare both".
- **Data simulasi:** intracity kini terjadi di setiap cabang/sub cabang (asal = tujuan), bukan hanya 6 hub → filter cabang/region + Intracity tidak lagi kosong.
- **Lebih visual:** Kinerja pengembalian default **Grafik** (baris bullet on-time + target 80%) | Tabel; Aging default **Grafik kolom** (belum balik per warna umur vs sudah balik per rentang HK) | Tabel.
- **Back to top** mengambang setelah gulir 600px; tombol simpan → **"Save my filters / Simpan filter saya"**.
- Export per kelompok: 8 (tambah `scope`). E2E 101/101.

**v14 — kembali ke sketsa sebagai tulang punggung (25 Nov 2026).**
- **Prinsip:** urutan halaman mengikuti sketsa + mantra Shneiderman (ringkasan → pohon → zoom/filter → detail on demand):
  1 Kondisi · 2 **Pohon Status** · 3 Aging per 5 HK · 4 Tindak lanjut · 5 Intracity vs Domestik · 6 Tren · 7 Warna & kinerja.
- **Pohon Status (`#s-tree`, default "Tree")**: pohon kiri→kanan persis struktur sketsa (Semua → Tidak Balik / POD Balik → Belum / Sudah Balik → Not Yet Delivered / Delivered → Masih di pelanggan, PODC, Redoc, Upload; STPOD, PODP, Arsip). Kartu = jumlah + Rp + % dari induk + batang porsi; cabang "Belum Balik" juga menampilkan batang warna umur. Lensa **All | Intracity | Domestic** menggantikan garis silang Intracity/Domestik di sketsa (terkunci bila filter Scope aktif). Legenda status + warna umur (rentang hari SLA 6, +1 untuk SLA 7). Toggle Tree | Table.
- **Navigasi bagian** di header (7 tautan, menandai bagian aktif) sebagai pengganti sidebar.
- HP: pohon menjadi daftar bertingkat dengan garis kiri. E2E 106/106.

**v15 — re-verifikasi keterbacaan (25 Nov 2026).**
Temuan tinjauan halaman (sebelum perubahan):
1. Layar pertama memuat ±40 angka (banner, total, 3 bullet, Focus, 5 KPI); angka yang sama tampil 2–3 kali.
2. Persentase tanpa pembanding ("79,8%" dari total, "84,9%" dari POD balik, "28,4%" dari delivered, "57,0%" dari sudah balik).
3. Sinonim untuk satu konsep: not returned / outstanding / on hold; past SLA / late / critical.
4. Aging memakai 2 batang per rentang (belum balik = umur, sudah balik = lama kembali) — dua ukuran di satu sumbu; sketsa hanya meng-aging Belum Balik.
5. 7 bagian tingkat atas (panduan: 4–6).

Keputusan:
- **Kondisi:** banner + **5 KPI** (Total kiriman · Sudah balik · Belum balik · Tepat waktu · Kritis). Bullet target dilebur ke KPI (garis 80% & batas 15%); setiap KPI menulis pembandingnya ("4.088 dari 4.816 POD balik"). Total & bullet terpisah dihapus; sparkline dipindah ke tab Tren.
- **Aging:** hanya POD belum balik (satu batang per rentang, dipecah warna umur); tabel tanpa bagian "sudah balik"; lama kembali ada di Analisis › Kinerja.
- **Analisis (`#s-ana`) bertab:** Intracity vs Domestik · Kinerja Pengembalian · Warna Umur · Tren Mingguan. Halaman 5 bagian: Kondisi · Pohon · Aging · Tindak lanjut · Analisis (presentasi 5 slide).
- **Istilah tunggal:** "Belum balik / Not returned" menggantikan outstanding/on hold/tertahan.
- Hasil: tinggi halaman desktop 5.503 → ±4.300 px; E2E 106/106 (cek baru: KPI menyebut pembanding, target 80% & batas 15% di KPI, tanpa bullet/total ganda).

**v16 — dashboard = ringkasan saja; detail hanya lewat klik (25 Nov 2026).**
Masukan pengguna: masih terlalu rumit, terlalu banyak yang harus diklik; AWB dan Rp harus tampil bersamaan tanpa switch.
- **Prinsip:** halaman hanya berisi ringkasan dengan urutan sketsa; **semua detail ada di modal** yang terbuka saat ringkasan diklik.
- **Isi halaman (4 bagian):** Kondisi (banner + 5 KPI) · Pohon Status (14 kotak + ringkasan Intracity vs Domestik) · Aging per 5 HK (POD belum balik) · Siapa ditindaklanjuti (10 cabang tujuan + 10 customer).
- **Dihapus dari halaman:** semua pengalih (AWB|Rp, Grafik|Tabel, Pohon|Tabel, lensa scope, Bucket|Warna, urutan, tab peringkat, tab analisis, Tampilkan semua), panel Focus, strip "sejak kunjungan terakhir", tab Analisis (tren, donut warna, kinerja). Chart.js tidak lagi dimuat.
- **AWB + Rp selalu bersamaan** di KPI, kotak pohon, Intracity/Domestik, label aging, dan baris tindak lanjut.
- Export per kelompok: now · flow · aging · rank. Presentasi 4 slide. Tinggi desktop ±3.600 px.
- E2E ditulis ulang (59/59): tidak ada pengalih di ringkasan; setiap angka ringkasan memuat Rp; pohon 14 kotak AWB & Rp = modal; induk = jumlah anak; KPI/Intracity-Domestik/aging/tindak lanjut = modal & konsisten dengan pohon; modal, filter, export, ID, presentasi, keyboard, HP.

**v17 — tren mingguan di detail KPI "On time" (25 Nov 2026).**
- Tren tidak tampil di halaman ringkasan; muncul hanya saat KPI **On time** diklik (modal `{node:'sudah', ot:true}`), di bawah statistik modal.
- Batang per minggu POS = % POD sudah balik yang kembali sesuai SLA; garis = target 80%; hijau = tercapai, oranye = di bawah target (warna status, sama dengan banner), abu = < 10 POD kembali (terlalu sedikit).
- Di bawah batang: tepat waktu / sudah balik + nilai Rp. Klik minggu → daftar AWB minggu itu (chip "POS week of …", bisa dilepas). Di HP grafik bisa digeser dan langsung menampilkan minggu terbaru.
- E2E 63/63: jumlah tepat waktu semua minggu = KPI; klik minggu = jumlah modal; tren tidak ada di halaman maupun di detail lain.

**v18 — pembersihan kode (25 Nov 2026).** Tanpa perubahan tampilan atau perilaku. Dihapus: 22 fungsi/konstanta JS yang tidak terpanggil (ESLint `no-unused-vars` + espree, berulang sampai stabil), 10 event handler untuk kontrol yang sudah tidak ada, cabang export trend/scope/sev/perf, state lama (`fv, tl, at, pv, av, am, metric, rsort, rank, rankAll`), 185 selector CSS tanpa pemakai, 125 kunci teks EN/ID tanpa rujukan. Export "Tindak lanjut" kini berisi dua sheet (cabang tujuan & customer) sesuai yang tampil. File 255.737 → 203.170 byte (2.329 → 1.819 baris). Verifikasi: ESLint bersih; e2e 63/63; screenshot sebelum/sesudah identik piksel per piksel (halaman, modal, detail AWB, kalender, tooltip, presentasi, bahasa Indonesia; terang & gelap); ukuran 61 elemen identik di 390px & 1440px.

**v19 — review keterbacaan < 1 menit + pengganti pohon (25 Nov 2026).** Skill: design-critique, dataviz (pemilihan bentuk), accessibility-review (axe-core 4.10, WCAG 2.1 AA).
- **Temuan:** (1) filter memakan ±40% layar laptop 1366×768 sehingga KPI terpotong; di HP angka pertama di 1.469px. (2) Pohon kiri→kanan: 14 kotak + garis penghubung, mata melompat ke banyak arah, ±1.200px. (3) Tindak lanjut 3 tingkat per baris. (4) Kontras teks merah 4,26:1 / 3,95:1 < 4,5:1; aging tidak bisa dibuka dengan keyboard.
- **Papan status (pengganti pohon)** — bentuk dari dataviz: *segmented bar* untuk pembagian dua bagian, *meter list* (nama · batang sejajar · AWB + Rp · %) untuk banyak bagian. Urutan tetap sketsa, dibaca atas→bawah: Semua kiriman → POD balik | Tidak balik → (bar) Belum balik | Sudah balik → dua kartu: Belum balik (Belum terkirim, Delivered › Masih di pelanggan, PODC, Redoc, Upload; batang berwarna umur) dan Sudah balik (STPOD, PODP, Arsip). Ringkasan Intracity vs Domestik jadi satu tabel dua kolom.
- **Filter ringkas:** 2 baris tanpa judul grup/nomor langkah; chip filter hanya tampil bila ada; di HP dilipat ("Filter · Last 90 days · All").
- **Tindak lanjut:** satu baris per item (no · nama · warna umur + jumlah kritis · AWB + Rp).
- **Aksesibilitas:** token teks merah `--sev-merah-ink` (#b91c1c terang); label jumlah aging = tombol (keyboard). axe-core: 0 pelanggaran di 6 kondisi.
- **Hasil:** KPI mulai 479 px (sebelumnya 619); banner + 5 KPI muat di layar laptop 1366×768; HP: KPI di 751 px (sebelumnya 1.469); tinggi desktop 3.608 → 3.060 px. E2E 69/69.

**v20 — analisis ulang dari sketsa + redesign visual (26 Nov 2026).**

*Analisis kebutuhan (sketsa):* catatan menggambarkan satu laporan "Output: excel performance POD" — baris = pohon status (POD → Tidak balik / Balik → Intracity/Domestik → Belum balik [Not yet delivered, Delivered → masih di pelanggan, PODC, Redoc, Upload] / Sudah balik [STPOD, PODP, Arsip]), "Aging per 5 hari × 6", warna tanggal 1–3 hitam / 4–5 oranye / 6–8 merah / ≥10 ungu, filter customer / PCP-perwakilan / tier kota. Target pengguna: simpel, < 1 menit, warna = fungsi, tidak terlihat buatan AI, halaman hanya ringkasan tetapi setiap angka membawa detail & bisa diekspor; utamakan visualisasi; tambah peta sebaran di paling atas.

*Keputusan:*
- **Satu bahasa visual** untuk seluruh halaman: panjang batang = jumlah AWB; warna = fungsi (abu = tidak balik, biru = sudah balik, hitam/oranye/merah/ungu = umur POD belum balik, hijau = target tercapai). UI interaktif memakai tinta netral (biru tidak dipakai untuk tombol). Satu legenda untuk seluruh halaman.
- **Urutan:** 1 Sebaran (peta) · 2 Kondisi (1 kalimat + 4 angka) · 3 Alur POD (satu batang semua kiriman dengan kurung "POD balik", rincian status sebagai batang horizontal, Intracity/Domestik sebagai batang 100%) · 4 Umur per 5 HK (kolom bertumpuk warna umur) · 5 Tindak lanjut (dua grafik batang 10 teratas).
- **Peta sebaran:** batas 34 provinsi (BAKOSURTANAL) netral; satu lingkaran per provinsi cabang tujuan (ukuran = AWB belum balik, isi = pie warna umur), angka AWB + Rp di samping dengan penempatan anti-tumpang-tindih; daftar 8 provinsi teratas di kanan; cabang tanpa lokasi ditampilkan sebagai "Lokasi belum terpetakan". Total lingkaran + belum terpetakan = Belum balik.
- **Anti "AI look":** tanpa band warna di header, tanpa kartu melayang/bayangan/gradasi/animasi/count-up/sorotan kursor, tanpa ikon (i) (istilah bergaris titik-titik + tooltip), judul kalimat biasa, huruf sistem, angka tabular.
- **Export:** setiap kelompok (peta, kondisi, alur, umur, tindak lanjut) berisi ringkasannya + sheet "Detail AWB"; "Unduh Excel" diawali sheet "Performance POD" = laporan sketsa (14 status × AWB, Rp, %, Intracity, Domestik, 7 rentang umur, 4 warna).
- **Filter:** satu baris (Scope dihapus karena Intracity/Domestik sudah selalu tampil); urutan sketsa: customer → internal/perwakilan → level → region → cabang tujuan.
- **Mode gelap:** "tidak balik" #4b5563 (dari #334155, kontras 1,78 → 2,44), palet umur gelap tervalidasi (validate_palette: CVD & normal-vision lulus).

*Verifikasi:* E2E v20 57/57 (termasuk: tidak ada warna di luar token fungsi, tanpa ornamen, peta = modal & = belum balik, label peta tidak tumpang-tindih, setiap export berisi "Detail AWB", sheet pertama = laporan sketsa dengan total = layar). axe-core WCAG 2.1 AA: 0 pelanggaran (6 kondisi). Tinggi desktop 2.529 px (peta + daftar muat di layar 1366×768).

**v21 — review fungsi & kerapian untuk diajukan sebagai prototype (26 Nov 2026).**

*Metode:* uji otomatis Playwright di setiap kondisi (halaman, detail tiap titik alur, detail AWB, tren tepat waktu, pemilih tanggal, presentasi, HP 390 px, mode gelap) + potret layar per kondisi + axe-core WCAG 2.1 AA + ESLint. Setiap temuan dinilai dari satu pertanyaan: apakah perbaikannya langsung memudahkan pengguna?

| # | Temuan | Dampak ke pengguna | Perbaikan |
|---|---|---|---|
| 1 | Header lengket di desktop transparan (sejak v20) | Saat menggulir, judul & tombol bertumpuk dengan isi → sulit dibaca | Header memakai latar halaman, menempel di atas |
| 2 | POD **sudah balik** diberi warna umur ("Ungu · Kritis, eskalasi") di detail & AWB | Salah tafsir: dokumen yang sudah kembali tampak perlu eskalasi | Warna umur khusus POD belum balik; sudah balik = **tepat waktu vs terlambat**. Saringan warna di "POD balik" hanya menghitung yang belum balik. Kolom "Warna umur" di Excel kosong untuk yang sudah balik |
| 3 | "Di bawah target"/"terlambat" memakai abu tua `--muted` = warna "Hitam · aman"; tren mingguan memakai oranye | Satu warna dua arti | Di bawah target/terlambat = **batang berongga bergaris tinta** (KPI Tepat waktu, tren mingguan, detail). Legenda halaman menambah "Target tepat waktu ≥ 80%: tercapai / di bawah" |
| 4 | Porsi di detail Tepat waktu selalu 100% (penyebut ikut tersaring) | Angka menyesatkan | Porsi & jejak (breadcrumb) dihitung tanpa saringan baris; klik jejak = naik ke langkah induk tanpa saringan baris |
| 5 | Tabel detail 13 kolom, kolom Delivered dst. tersembunyi di 1440 px; HP harus geser samping | Data penting tidak terlihat | 8 kolom (AWB+customer, tujuan+asal·rute, status+dokumen, POS, Delivered, Kembali, umur+SLA, nilai); HP = satu blok per AWB tanpa geser samping; header = tombol urut (bisa keyboard) |
| 6 | Detail bergaya lama: kartu abu, 5 angka (2 berulang), ikon (i), "Drill:", batang warna 90 px | Tidak selaras halaman, lambat dipindai | Datar: 4 angka dengan garis pemisah (Porsi, Nilai, Umur, Intracity·Domestik), istilah bergaris titik, "Rincian", satu batang sebaran selebar penuh + legenda yang bisa diklik; "Penyumbang terbesar" bisa dilipat (terlipat di HP) |
| 7 | Tooltip tombol Present tertinggal di layar presentasi; tooltip tidak hilang saat digulir | Mengganggu saat presentasi | Tooltip ditutup saat klik apa pun, saat menggulir, dan saat masuk presentasi; istilah bergaris titik bisa diketuk di layar sentuh |
| 8 | Teks rentang tanggal terlipat 3 baris; "1 days" | Filter berantakan | Format ringkas "4–26 Okt · 23 hari", satu baris, "1 hari" |
| 9 | Google Fonts dimuat padahal tidak dipakai | Permintaan jaringan sia-sia (lambat di jaringan kantor/cabang) | Dihapus; huruf sistem |
| 10 | Area sentuh lingkaran peta 23 px, label rute 19–20 px | Sulit diketuk di HP | ≥ 24 px (WCAG 2.5.8). Sisa < 24 px hanya tautan di dalam kalimat (dikecualikan 2.5.8) |
| 11 | Tooltip peta hanya teks panjang ("Jawa Timur: 81 AWB · Rp … — Hitam 40, Oranye 12, …") | Harus membaca kalimat untuk tahu seberapa parah | Kartu visual: angka besar, batang warna umur relatif ke provinsi terbanyak, jumlah per warna, 3 cabang teratas dengan batang mini |
| 12 | Label rute "Intracity1,919" tanpa spasi; judul kolom Excel "% % of parent" | Tampak tidak rapi | Diperbaiki |

**Target bertingkat per bulan kirim (30 Nov 2026).** Bagian Kondisi menambah baris "Target pengembalian per bulan kirim": dua angka berdampingan (kiriman 1 bulan lalu ≥ X% bisa diatur; kiriman ≥ 2 bulan lalu wajib 100%), batang dengan garis target (hijau = tercapai, berongga = di bawah), dan sisa yang dipecah *belum terkirim + terkirim, POD belum balik*, semuanya membuka detail. Target yang gagal disebut paling depan di kalimat "Perlu tindakan". Angka 80% / 15% / X% kini dari satu objek `TARGET` (setara `config/pod.php` → `targets`).

*Verifikasi:* E2E v21 **83/83** (+3 cek target: sisa = detail, belum terkirim + terkirim = sisa, tidak terpengaruh filter periode, target bisa diatur); sebelumnya 80/80 dan **78/78** (57 cek v20 + 21 cek baru, a.l. tepat waktu + terlambat = jumlah, klik legenda = angkanya, tabel ≤ 8 kolom tanpa geser samping di 1440 px & HP, AWB sudah balik tanpa "Critical", tren tanpa oranye, tooltip Present, rentang "1 day" satu baris, Excel warna kosong untuk sudah balik). axe-core WCAG 2.1 AA: 0 pelanggaran (6 kondisi). ESLint: 0 peringatan. Token: 52 nilai cocok.

**v22 — hierarki angka sesuai acuan + penomoran (30 Nov 2026).**
- Urutan angka: Semua kiriman → **A Terkirim** / **B Belum terkirim** → (A) **A1 POD balik** / **A2 Bukan POD balik** → (A1) **A1a Sudah balik** (A1a1–A1a4 = M+0, M+1, M+2, > M+2 dari bulan POS) / **A1b Belum balik** (A1b1–A1b4 = Masih di pelanggan, PODC, Redoc, Upload). Penyebut target & persentase = A1 (POD balik terkirim).
- Alur POD: batang semua kiriman dengan dua kurung (A Terkirim, A1 POD balik); **3.1** pohon berkode (batang dibanding semua kiriman); **3.2** kapan POD balik per bulan kirim (biru makin tua = makin cepat, ujung = belum balik berwarna umur, garis = target M+1); **3.3** checkpoint yang sudah dilewati (dinamis; urutan bisa diubah di "Aturan", jumlah tetap); **3.4** rute.
- Angka utama: A Terkirim · A1a Sudah balik · Tepat waktu · A1b Belum balik. Belum terkirim = pola arsir (bukan warna).
- **Penomoran:** judul bagian 1–6, subjudul 1.1, 2.1, 3.1–3.4, 5.1–5.2; kode pohon tampil di angka utama, legenda, jejak detail, judul detail, dan Excel (kolom Kode, baris Performance POD).
- Excel: Performance POD = 15 titik berkode + checkpoint; sheet "Kapan balik" per bulan POS; Detail AWB menambah Kode, Balik di, tanggal per checkpoint.

*Verifikasi:* E2E v22 **92/92** (+9 cek: urutan kode pohon, kode di angka utama, judul bernomor, kapan balik = POD balik & segmen = detail, checkpoint menurun & = detail, tukar urutan checkpoint jumlah tetap, kode di judul/jejak detail, belum terkirim tanpa warna umur). axe-core WCAG 2.1 AA 0 pelanggaran (6 kondisi).

**v23 — penanda struktur & warna keluarga (30 Nov 2026).** Selain nomor: judul bagian berpita netral, subjudul bergaris kiri tinta; kelompok hierarki ditandai warna keluarganya sendiri (A1a biru, A1b warna umur, A2 abu, B putus-putus, A/A1 tinta) sebagai rail + latar tipis di pohon, checkpoint, dan chip kode. Tidak ada warna baru untuk fungsi baru (lihat design.md v23). *Verifikasi:* E2E v23 **97/97** (+5 cek: keluarga per baris pohon, latar keluarga berbeda, pita judul & garis subjudul, chip kode di angka utama, latar keluarga gelap berbeda). axe 0 pelanggaran.

**v24 — Alur POD diubah menjadi langkah bertanya (30 Nov 2026).** Masukan user: bagian 3 sulit dipahami. Penyebab: angka ganda (batang + pohon), % tanpa penyebut yang jelas, dua kurung, grafik per bulan terlalu banyak sandi. Sekarang: 3.1 Sudah terkirim? → 3.2 Wajib POD balik? → 3.3 POD sudah balik? (sudah balik dipecah M+0…>M+2) → 3.4 sampai tahap mana (checkpoint) · 3.5 tertahan di mana (status) → 3.6 rute. Setiap langkah menyebut "Dari X = 100%". Per bulan kirim M+0/M+1/M+2 pindah ke 2.1 (tiga kolom, dengan target). *Verifikasi:* E2E v24 **97/97** (cek baru: urutan langkah & kode, setiap langkah berjumlah 100%, 2.1 = M+0/M+1/M+2). axe 0 pelanggaran.

**v25 — peta per cabang utama (30 Nov 2026).** Masukan user: angka ringkasan peta harus berdasarkan cabang utama. Sekarang satu titik per cabang utama (78; kota utama/Tier 1), sub-cabang & site ikut induknya. Daftar resmi induk belum ada → sementara cabang utama terdekat di region yang sama (ditandai sementara di peta & Excel; template revisi `cabang-utama-usulan.csv`). *Verifikasi:* E2E v25 **99/99** (titik + belum di peta = Belum balik, titik & daftar = detail, klik titik menyebut cabang utama, provinsi hanya latar, Excel per cabang utama + daftar penetapan). axe 0 pelanggaran.

**v26 — tanpa kode hierarki (30 Nov 2026).** Masukan user: hindari istilah A1a, A1b, dll. Semua kode teks dihapus (angka utama, langkah 3.1–3.6, legenda, judul & jejak detail, posisi AWB, Aturan, kolom "Kode" di Excel). Kelompok kini ditandai garis warna keluarga di kiri label (tinta = induk, biru = sudah balik, warna umur = belum balik, abu = bukan POD balik, putus-putus = belum terkirim). Catatan v22–v25 di atas adalah riwayat; kode yang disebut di sana sudah tidak dipakai. *Verifikasi:* E2E v26 **99/99** (cek baru: tidak ada pola kode di teks halaman maupun detail, penanda garis di angka utama & judul detail, urutan langkah per id node). axe 0 pelanggaran.

**v27 — peran teks & anatomi bagian (30 Nov 2026).** Masukan user: sulit membedakan judul, isi, poin, footer section, dan deskripsi. Mode re-verifikasi SCR-DSH-001 dengan audit gaya terhitung. Perubahannya:
- 9 peran teks (`font.role`) masing-masing punya gaya dan posisi tetap.
- Semua subjudul memakai satu gaya; dulu ada 3.
- Deskripsi di baris sendiri di bawah judulnya.
- "Perlu tindakan" jadi kotak berbutir.
- Legenda jadi kaki bagian bergaris putus dengan 4 grup.
- Judul bagian tanpa garis titik; hint lewat tanda (i).

Lihat `design.md` v27. *Verifikasi:*
- E2E v27 **105/105**. 6 cek baru: subjudul satu gaya; urutan ukuran angka > judul > subjudul > label > deskripsi > keterangan > kaki; deskripsi di bawah judulnya; label ≠ keterangan; legenda di kaki bergaris putus; poin ≥ 24 px.
- axe 0 pelanggaran (6 kondisi).
- Target sentuh < 24 px di HP turun dari 5 menjadi 1. Yang tersisa ikon (i) 17 px, yang area kliknya 33 px.

**v28 — cabang sesuai data, filter Tier, keterangan M (14 Des 2026).** Masukan user: semua widget yang menampilkan cabang, termasuk peta, dikelompokkan sesuai contoh data, ditambah filter tier sesuai contoh data; setiap M+x diberi keterangan M = month (bulan). Perubahannya:
- Peta, 1.1, tooltip, 5.1, dropdown, dan Excel memakai kode CityCode per Region. Pengelompokan cabang utama v25 dilepas karena bukan bagian dari data.
- Filter "Level cabang" (Branch/Sub Branch/Site) menjadi **Tier** dengan nilai data. Tooltip dan Excel peta merinci per tier.
- Keterangan M = month tampil di 2.1, 3.3, legenda, daftar dan detail AWB, Aturan, serta Excel "Kapan balik".

Lihat `design.md` v28. *Verifikasi:*
- E2E v28 **116/116**. 11 cek baru: opsi Tier = nilai data; dropdown per Region; tanpa istilah cabang utama/usulan; urutan 1.1 = 5.1; tooltip per tier; filter Tier 2 ikut ke peta (titik + belum di peta = Belum balik Tier 2); keterangan M di 2.1/3.3/legenda; M di daftar & detail AWB; Excel peta per tier menjumlah ke total; Excel "Kapan balik" diakhiri keterangan M.
- axe 0 pelanggaran (6 kondisi). Bawah peta di 1366×768 = 766 px.

**v29 — sub-cabang ikut cabang utama, Tier di peta (14 Des 2026).** Masukan user: grouping v28 belum sesuai; sub-cabang harus ikut induknya, cabang utama sekitar 34, peta diberi filter tier. Daftar 34 tidak ada di data, jadi sesuai pilihan user dipakai 49 cabang utama sementara (mayoritas area Office_Type Cabang); sub-cabang ke cabang utama terdekat di region yang sama. Lihat `design.md` v29. *Verifikasi:*
- E2E v29 **119/119**. Cek baru: setiap AWB belum balik di Excel memakai cabang utama sesuai master dan hanya cabang utama yang muncul; filter Cabang utama ≤ 49 opsi; tombol Tier di peta = filter Tier dan angka peta ikut; tooltip berisi cabang anggota + tier; detail AWB menyebut cabang utama.
- axe 0 pelanggaran (6 kondisi). Bawah peta 766 px di 1366×768.

**v30 — Tier = per kode cabang, zoom pulau (14 Des 2026).** Masukan user: bila Tier dipilih tampilkan data seperti Excel coverage; peta diberi area pulau untuk zoom. Lihat `design.md` v30. *Verifikasi:*
- E2E v30 **127/127**. Cek baru: untuk Tier 1/Tier 2/Remote Area, setiap titik = kode yang punya area tier itu di master, titik + belum di peta = Belum balik, 1.1 = 5.1; Tier 2 menampilkan > 49 titik; klik titik kode = angkanya; Excel "Per branch (code)"; zoom Jawa–Bali mengubah viewBox, daftar 1.1 hanya provinsi Jawa–Bali, angka halaman tetap; Semua mengembalikan peta penuh.
- axe 0 pelanggaran (6 kondisi). Bawah peta 766 px di 1366×768.

**v31 — Alur POD sebagai satu diagram alir (14 Des 2026).** Masukan user: lebih visual supaya langsung paham. Mode re-verifikasi SCR-DSH-001: bagian paling padat teks (3 langkah bertanya) diganti satu diagram alir kiri → kanan; komponen lain sudah visual (peta, batang, kolom umur). Lihat `design.md` v31. *Verifikasi:*
- E2E v31 **130/130**. Cek baru: diagram 5 kolom, setiap cabang menjumlah ke induknya, setiap label ber-Rp, muat tanpa geser; setiap label & pita = daftar AWB-nya; HP 390 memakai langkah bertumpuk tanpa geser samping.
- axe 0 pelanggaran (6 kondisi). Bawah peta 766 px di 1366×768.
- Eskalasi: animasi (permintaan komponen AnimatedWebs) tidak diterapkan karena bertentangan dengan aturan "tanpa ornamen/animasi" di design.md; dicatat, menunggu keputusan user.

**v32 — Perlu tindakan & 2.1 visual (14 Des 2026).** Masukan user: "lanjut bikin 2.1 dan perlu tindakan lebih visual". Re-verifikasi SCR-DSH-001: kalimat kesimpulan diganti 4 kartu target (tanda status, angka vs target, batang + garis target, AWB + Rp); 2.1 memakai batang bertumpuk sudah balik + sisa per umur dengan garis target dan label status. Lihat `design.md` v32. *Verifikasi:*
- E2E v32 **134/134**. Cek baru: 4 kartu dengan tanda sesuai status, garis target = config (90/80/15/100), angka kartu = daftar AWB; batang 2.1 menjumlah ke penyebut, potongan umur = daftar AWB, setiap AWB ber-Rp.
- axe 0 pelanggaran (6 kondisi). Bawah peta 766 px di 1366×768. ESLint 0.

**v33 — 3.2 corong tahap (14 Des 2026).** Masukan user: "lanjut bikin bagian 3.2 lebih visual". 3.2 jadi corong tahap: kolom per checkpoint, batang tegak % sudah sampai, jumlah AWB + Rp yang berhenti di tiap tahap (klik = daftar). Lihat `design.md` v33. *Verifikasi:*
- E2E v33 **135/135**. Cek baru: 1 kolom per tahap, tinggi batang = % sudah balik, AWB berhenti per tahap = daftar AWB, total berhenti = sudah balik, setiap kolom ber-Rp.
- axe 0 pelanggaran (6 kondisi). Bawah peta 766 px di 1366×768. ESLint 0.

**v34 — 3.3 per status visual (14 Des 2026).** Masukan user: "lanjut bikin 3.3 lebih visual". 3.3 memakai kolom seperti 3.2: batang tegak bertumpuk umur per status (skala ke status terbanyak), AWB + Rp, dan AWB ungu + Rp per status (klik = daftar). Lihat `design.md` v34. *Verifikasi:*
- E2E v34 **135/135**. Cek baru: 4 kolom, tumpukan umur = jumlah AWB (urut hitam → ungu), tinggi sebanding jumlah, AWB ungu per status = daftar AWB, setiap kolom ber-Rp.
- axe 0 pelanggaran (6 kondisi). Bawah peta 766 px di 1366×768. ESLint 0.

**v35 — 3.4 kartu per rute (14 Des 2026).** Masukan user: "lanjut bikin 3.4 lebih visual". 3.4 jadi dua kartu rute berdampingan, masing-masing dengan batang bertumpuk dan 3 metrik (sudah balik, tepat waktu + garis target, belum balik + ungu). Lihat `design.md` v35. *Verifikasi:*
- E2E v35 **136/136**. Cek baru: 2 rute × 3 metrik, AWB + Rp tiap metrik = daftar AWB, sudah + belum = total rute, tepat waktu bertanda target 80%.
- axe 0 pelanggaran (6 kondisi). Bawah peta 766 px di 1366×768. ESLint 0.

**v36 — Bagian 4 visual + gerak ringan (14 Des 2026).** Masukan user: "lanjut bikin bagian 4 lebih visual… animasi effect banyakin yang menarik tapi prioritasnya tetap ringan". Bagian 4 diberi ringkasan warna umur (4.1) dan penanda median di sebaran (4.2). Eskalasi animasi diselesaikan: design.md §4 diamandemen (transform/opacity saja, sekali saat tampil, mati di reduced motion). *Verifikasi:*
- E2E v36 **139/139**. Cek baru: 4.1 (4 kartu ber-Rp, total = belum balik), gerak (bagian muncul saat di-scroll, batang tumbuh, angka berakhir di nilai yang sama), keyframes hanya transform/opacity, ganti filter < 250 ms dan frame terburuk < 50 ms. Mode reduced motion: tanpa animasi.
- axe 0 pelanggaran (6 kondisi). Bawah peta 766 px di 1366×768. ESLint 0.

**v37 — Bagian 5 visual (14 Des 2026).** Masukan user: "lanjut bikin bagian 5 lebih visual". Kotak konsentrasi 10 teratas, lencana peringkat, batang porsi ungu per baris, dan urut AWB/Rp/Ungu. Lihat `design.md` v37. *Verifikasi:*
- E2E v37 **141/141**. Cek baru: kepala konsentrasi = jumlah baris = batang umur, lencana 1–3, batang ungu per baris; urut Rp & Ungu menurun dan tombol aktif bertanda `aria-pressed`.
- axe 0 pelanggaran (6 kondisi). Bawah peta 766 px di 1366×768. ESLint 0.

**v38 — Peta visual + presentasi peta penuh (14 Des 2026).** Masukan user: "bikin bagian 1 peta lebih visual … presentasi halaman satu (peta) usahakan bisa full". Arsiran provinsi 5 tingkat (bisa diklik), angka di tombol pulau, legenda di dalam peta, slide 1 peta penuh layar dengan kartu 1.1 ringkas. Lihat `design.md` v38. *Verifikasi:*
- E2E v38 **147/147**. Cek baru: jumlah arsiran = titik di peta & tingkat monoton; klik 3 provinsi terbesar = modal; Semua = belum balik, jumlah pulau = titik; legenda 2 baris di dalam peta; presentasi 1366×768, 1920×1080, 1280×720: lebar peta ≥ layar − 60, tinggi ≥ layar − 260, kartu 1.1/legenda tidak menutup titik atau label, tidak menabrak navigasi.
- axe 0 pelanggaran (6 kondisi). Bawah peta 766 px di 1366×768. ESLint 0. Catatan: 34 wilayah provinsi hanya bisa diklik dengan mouse (sama seperti segmen batang); dari keyboard lewat titik cabang.

**v39 — Bagian 2 visual (14 Des 2026).** Masukan user: "lanjut bikin bagian 2 lebih visual". 4 angka utama diberi grafik mini: tren per minggu POS (Terkirim, Tepat waktu + garis target, Belum balik bertumpuk umur) dan kolom "balik di" M+0…>M+2 (Sudah balik). Panah alur antar kartu. Lihat `design.md` v39. *Verifikasi:*
- E2E v39 **149/149**. Cek baru: ≤ 12 minggu berurutan, 4 kolom "balik di" berjumlah = Sudah balik, garis target 80%, tumpukan umur ada; klik kolom (minggu terakhir & tengah, 4 kartu) = modal.
- axe 0 pelanggaran (6 kondisi). Bawah peta 766 px di 1366×768. ESLint 0.

**v40 — Arti bukan warna, nada, pemisah (14 Des 2026).** Masukan user: "review ulang visualisasi bagian 2 … pemisah tiap section lebih jelas … yang disebut arti warnanya … konsistensi tone warna". Lihat `design.md` v40 (amandemen §palet & §Target; token `severity.hitam`, `severity.oranye` diubah). *Verifikasi:*
- E2E v40 **156/156**. Cek baru: tanpa nama warna di teks (ID & EN), legenda Aman/Mendekati SLA/Lewat SLA/Kritis, tiap bagian kartu dengan jarak, 2.1–2.3 dengan garis pemisah, "Aman" ≠ teks abu & tinta, batang target = warna sudah balik (tanpa berongga), Terkirim = garis + titik.
- axe 0 pelanggaran (6 kondisi); target sentuh HP < 24 px: 1 (ikon info, seperti sebelumnya). Bawah peta 758 px di 1366×768. Presentasi peta penuh tetap lulus.

**v41 — 3.1 rapi & terhubung, tinjauan modal (14 Des 2026).** Masukan user (tangkapan layar kolom akhir 3.1): "bisa lebih rapi dan terhubung? … lanjut review halaman/modal detilnya". Lihat `design.md` v41. *Verifikasi:*
- E2E v41 **159/159**. Cek baru: label kolom akhir 3.1 sejajar node (≤ 4 px), node ≥ 18 px, 2 judul kelompok, tak ada teks terpotong; tanpa kunci i18n ganda; detail AWB tanpa placeholder & baris posisi ≠ status. Ketiga cek baru **gagal di v40** (terbukti menangkap masalahnya) dan lulus di v41.
- axe 0 pelanggaran (6 kondisi, termasuk modal daftar & detail AWB). ESLint 0.

**v64 — Kritis → Eskalasi (16 Des 2026).** Lihat `design.md` v64. *Verifikasi:* E2E v64 **191/191** (tes baru: 0 "Kritis/Critical" di teks, tooltip, aria-label; v63 gagal dengan 229 kemunculan), audit angka 12 kondisi 0 selisih, axe 0, ESLint 0, `php artisan test` 11/11, pint lulus.

**v63 — 2.2 = 3.1 (16 Des 2026).** Lihat `design.md` v63. *Verifikasi:* E2E v63 **190/190** (tes baru: 9 angka 3.1 sama persis di 2.2, total Sudah + Belum = POD Balik; v62 gagal), audit angka 12 kondisi 0 selisih, axe 0, ESLint 0, `php artisan test` 11/11, pint lulus.

**v62 — legenda warna per visual (16 Des 2026).** Lihat `design.md` v62. *Verifikasi:* E2E v62 **189/189** (tes baru: 9 blok berwarna masing-masing punya legenda, setiap warna bernama & berswatch; tes legenda lama diarahkan ke legenda per blok; v61 gagal), audit angka 12 kondisi 0 selisih, axe 0, ESLint 0, `php artisan test` 11/11, pint lulus.

**v61 — re-verifikasi bagian 2: ringkasan + tabel pohon (16 Des 2026).** User menilai v60 "malah kaya rusak". Analisis & keputusan di `design.md` v61. Komposisi: kartu KPI (ada) + komponen baru *tabel pohon* (baris tombol, kolom angka tetap, batang porsi) — memakai token yang ada (`--data-ret`, warna umur, `c-nd`, `c-none`, `--muted`), tidak ada warna baru → tidak perlu eskalasi ke design system. *Verifikasi:* E2E v61 **188/188** (tes v60 diganti: 11 baris, anak = jumlah induk, angka satu kolom, ber-Rp, urutan 2.1–2.4; tiap baris = daftar AWB sebanyak angkanya; gagal di v60), audit angka 12 kondisi 0 selisih, axe 0, ESLint 0, HP 390 tanpa geser, `php artisan test` 11/11, pint lulus.

**v60 — 2.1 bertingkat (pohon POD), 2.2 target (16 Des 2026).** Lihat `design.md` v60. *Verifikasi:* E2E v60 **188/188** (2 tes baru: tingkat 1–5 menjumlah ke induk + menjorok + ber-Rp + urutan 2.1→2.2; tiap chip = daftar AWB sebanyak angkanya; v59 gagal), audit angka 12 kondisi 0 selisih, axe 0, ESLint 0, HP 390 tanpa geser, `php artisan test` 11/11, pint lulus.

**v59 — Sankey + Intracity/Domestik (16 Des 2026).** Lihat `design.md` v59. *Verifikasi:* E2E v59 **186/186** (tes Sankey diperbarui ke 6 kolom + 2 tes baru: Intracity + Domestik = POD Balik dan Sudah/Belum = jumlah aliran dari keduanya; klik Intracity = daftar AWB sebanyak angkanya; gagal di v58 sebagai baseline), audit angka 12 kondisi 0 selisih, axe 0, ESLint 0, `php artisan test` 11/11, pint lulus.

**v58 — pulau mengikuti Tier; tooltip peta (15 Des 2026).** Lihat `design.md` v58. *Verifikasi:* E2E v58 **184/184** (7 tes baru; tes pulau gagal di v57 sebagai baseline), audit angka 12 kondisi 0 selisih, axe 0, ESLint 0, `php artisan test` 11/11, pint lulus, 1366×768 tetap muat.

**v57 — Tier 1 = cabang utama resmi; legenda peta (15 Des 2026).** Lihat `design.md` v57. *Verifikasi:* E2E v57 **177/177** (tes Tier diperbarui ke aturan baru + 2 tes baru: Tier 1 = 41, legenda tidak menutupi titik; 4 tes gagal di v56 sebagai baseline), audit angka 12 kondisi 0 selisih, axe 0, ESLint 0, `php artisan test` 11/11, pint lulus.

**v56 — cabang utama resmi (15 Des 2026).** Lihat `design.md` v56. *Verifikasi:* E2E v56 **175/175** (teks catatan peta diperbarui), audit angka 12 kondisi 0 selisih, axe 0, ESLint 0, `php artisan test` 11/11, pint lulus.

**v55 — audit keterhubungan angka (14 Des 2026).** Lihat `design.md` v55: 192 angka × 12 kondisi filter, 0 selisih. *Verifikasi:* E2E v55 **175/175**; cek baru gagal di v54 hanya pada rincian "belum di peta" (pencocokan angka sudah lulus di v54). axe 0, ESLint 0, `php artisan test` 11/11, pint lulus.

**v54 — mode presentasi (14 Des 2026).** Lihat `design.md` v54. *Verifikasi:* E2E v54 **174/174**; cek baru gagal di v53, lulus di v54. axe 0 (6 kondisi), `php artisan test` 11/11, pint lulus.

**v52 — keputusan nama (14 Des 2026).** PODR/PODS = Proof of Delivery Receive/Send; status umur 6–9 HK = Lewat SLA. *Verifikasi:* E2E v52 **172/172**, `php artisan test` 11/11, pint lulus.

**v51 — tinjauan ekspor Excel (14 Des 2026).** Lihat `design.md` v51. Diperiksa dengan mengunduh 10 file (Unduh semua, 5 kelompok, 4 modal) dan merekonsiliasi Summary ke sheet AWB: total 5.985, Belum Terkirim 337, Bukan POD Balik 1.105, Sudah balik 3.956, Lewat SLA 247, Kritis 186, Rp 342.384.000 — cocok. *Verifikasi:* E2E v51 **171/171**; cek baru gagal di v50, lulus di v51. axe 0, ESLint 0, `php artisan test` 11/11, pint lulus.

**v50 — tinjauan detail AWB (14 Des 2026).** Lihat `design.md` v50. *Verifikasi:* E2E v50 **170/170**; cek baru gagal di v49, lulus di v50. axe 0 (6 kondisi), ESLint 0, `php artisan test` 11/11, pint lulus.

**v49 — tinjauan modal Belum Terkirim (14 Des 2026).** Lihat `design.md` v49. *Verifikasi:* E2E v49 **169/169**; cek baru gagal di v48, lulus di v49. axe 0, ESLint 0, `php artisan test` 11/11, pint lulus.

**v48 — tinjauan modal Bukan POD Balik (14 Des 2026).** Lihat `design.md` v48. *Verifikasi:* E2E v48 **168/168**; cek baru gagal di v47, lulus di v48. axe 0, ESLint 0, `php artisan test` 11/11, pint lulus.

**v46 — tinjauan modal Sudah Balik (14 Des 2026).** Permintaan user: "lanjut review modal sudah balik juga". Lihat `design.md` v46. *Verifikasi:* E2E v46 **167/167**; cek baru (tingkat tepat waktu = KPI, tren tampil, penyumbang terendah urut naik) **gagal di v45**, lulus di v46. axe 0, ESLint 0, `php artisan test` 11/11, pint lulus.

**v45 — penyumbang Belum Balik menurut Kritis (14 Des 2026).** Permintaan user: "ubah penyumbang belum balik urut menurut kritis". Lihat `design.md` v45. *Verifikasi:* E2E v45 **166/166**; cek baru (judul kritis, urut turun, klik = AWB kritis dengan jumlah sama, ada catatan arti) **gagal di v44**, lulus di v45. axe 0, ESLint 0, `php artisan test` 11/11, pint lulus.

**v44 — tinjauan modal Belum Balik (14 Des 2026).** Permintaan user: "lanjut review modal belum balik juga". Lihat `design.md` v44. *Verifikasi:* E2E v44 **165/165**; cek baru (Kritis = KPI, kolom Kembali tersembunyi, status + sejak, tooltip Lewat SLA) **gagal di v43**, lulus di v44. axe 0, ESLint 0, `php artisan test` 11/11, pint lulus.

**v43 — selisih KPI Tepat waktu (14 Des 2026).** Permintaan user: "lanjut cek angka ▲ 4,5 poin di KPI tepat waktu". Temuan: bias pembanding (periode berjalan belum matang vs periode lalu yang tuntas). Lihat `design.md` v43. *Verifikasi:* E2E v43 **164/164**; cek baru (pembanding pada umur yang sama, angka cocok dengan tooltip, keterangan "vs periode lalu") **gagal di v42**, lulus di v43. axe 0, ESLint 0, `php artisan test` 11/11, pint lulus.

**v42 — tinjauan modal Tepat waktu (14 Des 2026).** Permintaan user: "lanjut review modal tren tepat waktu juga". Lihat `design.md` v42. *Verifikasi:*
- E2E v42 **163/163**. Cek baru: batang tren = warna sudah balik (tanpa hijau/berongga); minggu dengan POD belum balik dalam SLA = sementara (tanpa ✓/!); angka utama = porsi tepat waktu di batang sebaran; chip rincian 0 AWB tidak tampil; penyumbang = tingkat terendah, urut naik; tabel tanpa geser samping. Kelima cek baru + cek tabel **gagal di v41** dan lulus di v42.
- axe 0 pelanggaran (6 kondisi). ESLint 0. `php artisan test` 11/11, pint lulus.

## SCR-DSH-002 · Daftar AWB (modal)
- **Komposisi:** breadcrumb (jumlah + Rp per level), chip saringan aktif, chip rinci, "Lihat posisinya di dashboard", 5 statistik, batang & chip warna, penyumbang terbesar, cari, export, tabel 13 kolom (urut), paging.
- **Kontrak:** `/api/pod/awb`. **States:** default ✓, cari kosong ✓, dokumen PODP/STPOD ✓, paging ✓, loading/error ✗ *gap (T9)*.

## SCR-DSH-003 · Detail AWB
- Ringkasan (status, umur + warna + kalimat SLA sesuai basis, customer, asal, cabang tujuan, dilayani oleh, scope, nilai & berat) · perjalanan dokumen (POS → kirim → delivered → status/STPOD/PODP/arsip) · data terkait (jumlah + Rp).
- **Kontrak:** `/api/pod/awb/{awb}`. **States:** belum terkirim ✓, delivered belum balik ✓, sudah balik ✓, tidak balik ✓.

## SCR-DSH-004 · Mode presentasi
6 slide (Kondisi, Tren, Alur, Warna+Kinerja, Aging, Peringkat); ← → / bar bawah / Esc; fullscreen ditolak → tetap jalan ✓; modal di atas slide ✓.

## SCR-DSH-005 · Export Excel · SCR-DSH-006 · Date range picker
Lihat prototype; states sukses/dibatalkan/lib gagal/tidak tersedia ✓; picker: pilih awal/akhir, masa depan nonaktif, 1 bulan di HP ✓.

## Kesesuaian sistem desain
Semua warna mengikuti design.md §1 (satu warna = satu fungsi); pasangan berdampingan divalidasi `validate_palette.js`. Tidak ada eskalasi ke sistem desain; penambahan palet **data** dicatat di tokens.json v8.
