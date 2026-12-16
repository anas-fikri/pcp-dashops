# Design System — PCP DashOps

Dokumen render-time untuk siapa pun (manusia atau agent) yang membangun UI dashboard ini.
**Nilai token bersumber dari `docs/tokens.json`**; blok CSS di bawah diturunkan dari sana.

## Provenance

```yaml
design_provenance:
  mode: extract            # varian "existing codebase" (fidelitas tertinggi)
  source: prototype/pod-dashboard.html (v8, 25 Nov 2026)
  fidelity: high
  validated_by: dataviz validate_palette.js (kontras & CVD), e2e 83 cek
  known_gaps:
    - Logo/brand resmi belum dipakai (keputusan user: polos dulu)
    - Libur nasional belum masuk kalender hari kerja
    - Katalog AnimatedWebs belum bisa dipakai (mcp.animatedwebs.com diblokir network policy sesi)
```

## 1. Aturan warna: satu warna = satu fungsi

| Fungsi | Token | Dipakai untuk | Dilarang untuk |
|---|---|---|---|
| Kontrol UI | `--accent` | Tombol utama, link, chip/segmen aktif, fokus, panel Focus, baris tertaut | Data, status |
| Status | `--success`, `--sev-oranye`, `--sev-merah` | Baik/tepat waktu; Waspada; Action needed/Lewat SLA | Kategori data |
| Umur | `--sev-hitam/oranye/merah/ungu` | Warna umur relatif SLA customer | Hal lain selain umur (mis. "tertahan" **tidak** ungu) |
| Data | `--data-req/ret/pending/none` | POD balik / Sudah balik / Belum balik / Tidak balik | UI, status |
| Porsi tanpa kategori | `--muted` | Bar "% induk", meter di kartu Focus | — |

- Warna yang mirip (mis. `--data-req` vs `--data-ret`) **tidak boleh berdampingan dalam satu grafik**.
- Pasangan yang berdampingan sudah lulus `validate_palette.js`: tren (ret/pending/good) ΔE ≥ 16, bar total (req/none) ΔE ≥ 34.
- Warna dengan kontras < 3:1 terhadap latar (`--data-pending`, `--data-none`) **wajib** disertai label/legenda/tooltip.
- Teks yang menyebut warna memakai pil berlatar warna itu (`.mention.m-ungu` dst.).

### Arah visual: energik tapi clean
- **Energi** dari band header gradasi navy (`--hero-a/b/c`) dengan kilau bergerak 14 dtk, angka KPI 34px rapat (-0.035em), penanda aksen 4px di setiap judul bagian, gerak mikro (masuk, tumbuh, count-up, angkat).
- **Clean** lewat latar terang/netral, satu aksen, banyak ruang putih, border tipis, tanpa ornamen atau ilustrasi.
- Energi **tidak** boleh datang dari warna data/status baru (aturan §1 tetap berlaku).

## 2. Token CSS (turunan tokens.json)

```css
:root {
  --bg:#f7f6f4; --card:#fff; --soft:#f1efec; --hi:#eef2f8;
  --ink:#26282d; --muted:#5d6169; --line:#e4e1dc;
  --accent:#2f4a6d; --accent-strong:#233a57; --on-accent:#fff; --accent-soft:#dfe7f2;
  --success:#1a7a43; --success-soft:#e3f3ea;
  --sev-hitam:#3d4049; --sev-oranye:#e8930c; --sev-oranye-ink:#9a5800; --sev-merah:#b3202a; --sev-ungu:#7b2fbe;
  --data-req:#475d7a; --data-ret:#2a78c8; --data-pending:#98a3b4; --data-none:#d5d9e0;
  --font:"Plus Jakarta Sans",system-ui,-apple-system,"Segoe UI",sans-serif;
  --r-sm:8px; --r-lg:20px; --r-pill:9999px;
  --ease:cubic-bezier(.2,.8,.2,1); --dur-fast:150ms; --dur:250ms; --dur-slow:650ms;
  --hero-a:#0f1d33; --hero-b:#233a57; --hero-c:#355a8a; --on-hero:#fff; --glow:rgba(53,90,138,.10);
}
/* Mode gelap: nilai di tokens.json $extensions.mode.dark, diterapkan via
   @media (prefers-color-scheme: dark) :root:not([data-theme="light"]) dan :root[data-theme="dark"] */
```

## 3. Komponen

| Komponen | Kelas | Variants / states | Aturan |
|---|---|---|---|
| Band header | `.top` | default, sticky (desktop), presentasi | Gradasi `--hero-*` + kilau; tombol putih/outline putih; teks putih ≥ 4.5:1 |
| App shell | `.shell > .side + .wrap` | bagian aktif, ≤1180px sidebar disembunyikan | Navigasi ke 6 bagian; aksen hanya untuk penanda aktif |
| Cincin indikator | `.ring` | hover (tebal), animasi isi | Warna = fungsi (Returned `--data-ret`, On time `--success`, Critical `--sev-ungu`); persentase + jumlah·Rp |
| Sparkline | `.spark` | ≥2 titik; titik on-time disembunyikan bila < 10 | Area 14% + garis 2px + titik akhir; tooltip "awal → akhir" |
| Donut warna umur | `.donut` | hover segmen menebal | Jarak 3px antar segmen; tengah = jumlah + Rp belum balik |
| Diagram alur | `.flow-row > .flow-par + .flow-bar > .blk` | blok sempit (<14%) ringkas | Setiap baris = satu tahap; lebar blok = % dari tahap; keluarga warna data |
| Strip total | `.totals` | default, hover legend, kosong (0 AWB) | Total AWB + Rp → bar 2 segmen (POD balik / tidak balik), tiap segmen bisa diklik |
| Banner status | `.status.lvl-good/warn/crit` | 3 level | Latar netral; garis kiri, ikon, judul = warna level; alasan = pil masing-masing; crit berdenyut |
| Kotak KPI | `.kpi` | default, hover (angkat + sorotan kursor), focus-visible, active | Titik warna = kategori data/status; angka count-up; selalu ada baris Rp |
| Kartu Focus | `.fcard` | default, hover, kosong | Nama, jumlah·%·kritis, Rp tertahan, meter netral |
| Angka AWB + Rp | `.nv` | — | **Setiap jumlah AWB wajib disertai nominal Rp** (ringkas; lengkap di tooltip) |
| Batang warna umur | `.sevbar` (`.lg`) | hover segmen membesar | Segmen bisa diklik → modal tersaring warna |
| Sel aging | `.hm td.c` | nol (redup), hover (angka membesar) | Angka berwarna sesuai warna umur dominan; latar polos |
| Tren mingguan | `#trend` (Chart.js) | loading lib gagal, kosong, <10 POD kembali (titik disembunyikan) | Satu sumbu 0–100%; klik minggu → modal |
| Hint | `.info` | hover, fokus, ketuk (pinned) | Area klik ≥ 33px; teks dari i18n |
| Chip / segmen | `.chip`, `.seg` | on/off, active (scale .97) | Pilihan aktif = accent |
| Modal | `.modal > .dialog` | list, detail AWB, kosong | Muncul dengan pop + blur latar; Esc menutup; fokus terkunci |
| Date range picker | `.dp` | pilih awal, pilih akhir, disabled (masa depan) | 2 bulan di desktop, 1 di HP (posisi fixed) |
| Mode presentasi | `body.present` | 6 slide | Satu bagian per layar, ← → / Esc |

## 4. Motion

Diamandemen v36 atas keputusan user (14 Des 2026): animasi **boleh dan dianjurkan**, dengan syarat **ringan**. Aturannya:
- Hanya `transform` dan `opacity` (tanpa reflow, berjalan di GPU). Keyframe bernama `m-*`; e2e memeriksa tidak ada properti lain.
- Diputar **sekali** saat bagian pertama kali tampil di layar (IntersectionObserver), dan saat filter berganti. Tidak ada loop tanpa henti, kecuali denyut tanda "!" yang hanya 3 kali.
- Tanpa bayangan dan gradasi dekoratif. Gerak menggantikan ornamen.

| Efek | Keyframe / durasi | Di mana |
|---|---|---|
| Bagian muncul (naik 16 px + pudar masuk) | `m-up` 560 ms, `--ease` | Setiap `.sec.slide` saat pertama terlihat |
| Kartu masuk bertahap | `m-up` 480 ms, jeda 55 ms per kartu | Kartu target, KPI, 2.1, kolom 3.2/3.3, kartu rute, kartu warna umur, kolom umur, daftar peringkat |
| Batang tumbuh dari kiri | `m-gx` 800 ms, jeda 220 ms | Batang target, batang 2.1, 3.4, batang 4.1, batang peringkat |
| Batang tumbuh dari bawah | `m-gy` 800 ms, bertahap 70 ms per kolom | Corong 3.2, kolom 3.3, kolom umur 4.2, simpul diagram alir |
| Pita diagram alir memudar masuk | `m-in` 900 ms | 3.1 |
| Gelembung peta muncul memantul | `m-pop` 520 ms, bertahap 35 ms | Peta 1 |
| Angka menghitung naik | 750 ms, ease-out kubik, `requestAnimationFrame` | Angka besar (KPI, kartu target, 2.1, 3.2, 3.3, 3.4, 4); nilai akhir = teks asli |
| Denyut cincin tanda "!" | `m-ring` 1,6 s × 3 | Kartu target yang belum tercapai |
| Angkat saat disorot | transisi `transform` 180 ms (−2 px) | Kartu dan kolom yang bisa diklik; baris peringkat bergeser 3 px; gelembung peta membesar 1,12× |
| Pop modal + blur | `--dur` | Buka modal |

**Wajib:** `prefers-reduced-motion: reduce` (atau peramban tanpa IntersectionObserver) mematikan semua animasi & transisi. Kelas `.motion` tidak dipasang, jadi tidak ada elemen yang mulai tersembunyi; saat dicetak semua bagian tampil.

## 5. Aksesibilitas
- Teks ≥ 4.5:1; mark grafik ≥ 3:1 atau berlabel. Identitas tidak pernah hanya lewat warna (selalu ada label/legenda/tooltip).
- Semua angka yang bisa diklik adalah `<button>`; Enter membuka hint; Tab terkunci di modal; Esc menutup.
- Bahasa default English, toggle Indonesia untuk semua teks termasuk hint & Excel.

## 6. Do / Don't
- ✅ Tambah angka AWB → sertakan Rp (`nv()`).
- ✅ Warna baru → tambahkan dulu ke `tokens.json` dengan fungsi tunggal, validasi dengan `validate_palette.js`.
- ❌ Jangan memakai ungu/merah untuk hal yang bukan umur/batas.
- ❌ Jangan memakai accent untuk mark data.
- ❌ Jangan grafik dua sumbu.

## 7. Agent quick-reference
Token: `docs/tokens.json` · Prototype referensi: `prototype/pod-dashboard.html` · Layar: `docs/ux-foundations.md` (SCR-DSH-*) · Spesifikasi layar: `docs/features/FEAT-001-pod-dashboard/ui-design.md` · Kontrak API: `.../technical-design.md`.


## v11 — aturan anti "AI look" & palet bersih (25 Nov 2026)
- **Hindari:** gradasi dekoratif/kilau, glow, bayangan di semua kartu, garis aksen kiri di setiap blok, tanda di setiap judul, grid kartu identik, cincin/gauge untuk KPI vs target.
- **Pakai:** header datar `--hero-b`; kartu datar dengan garis `--line`; strip KPI bergaris rambut 1px; **bullet graph** (`.bullet`, pita `--band-1..3`, garis target `.bl-tgt`) untuk KPI vs target; delta `.delta.up-good/down-bad/...`.
- **Palet bersih (light / dark):** data-req `#0e7490`/`#2dd4bf`, data-ret `#2563eb`/`#60a5fa`, pending `#94a3b8`/`#64748b`, none `#cbd5e1`/`#334155`; hitam (Aman) `#64748b`/`#94a3b8`, oranye (Mendekati SLA) `#d97706`/`#fbbf24` (teks `#b45309`), merah `#dc2626`/`#f87171`, ungu `#7c3aed`/`#a78bfa`; success `#15803d`/`#4ade80`; aksen `#1e3a8a`/`#93c5fd`. Nilai otoritatif ada di tokens.json.
- **Validasi:** `validate_palette.js` lulus CVD & jarak normal untuk set tren, umur, KPI, split; peringatan kontras (pending, oranye, none < 3:1) diatasi label angka langsung. Hijau↔merah (deutan ΔE 7.9) tidak pernah bersebelahan tanpa label.
- **Export per kelompok:** setiap kartu punya `.xbtn[data-xport]`; isi = angka persis yang tampil.

## v12 — komponen tambahan
| Komponen | Kelas | Aturan |
|---|---|---|
| Perbandingan scope | `.scp-split`, `.scp-col` (`.off` saat tersaring) | Porsi memakai netral (`--ink` / `--band-1`) + label — scope bukan warna fungsi baru |
| Baris kinerja | `.pv-row` | Bullet on-time (target 80%) + Returned · Avg HK · Lewat SLA, semuanya bisa diklik |
| Grafik aging | `.ag-chart > .ag-col` | Batang kiri = belum balik dipecah warna umur; batang kanan = sudah balik `--data-ret`; label jumlah + Rp di atas batang |
| Back to top | `.totop` | Muncul setelah gulir 600px; disembunyikan saat presentasi; hormati reduced motion |

## v14 — pohon status & navigasi
| Komponen | Kelas | Aturan |
|---|---|---|
| Pohon status | `.ptree > li > .pnode` (+ `ul` bersarang) | Struktur = sketsa; garis penghubung `--band-1` 2px; aksen kiri kartu = keluarga warna data (`--data-req/none/pending/ret`); batang warna umur hanya di cabang Belum Balik; ≤860px menjadi daftar bertingkat |
| Lensa scope | `#tl-seg [data-tl]` | All / Intracity / Domestic; angka & modal ikut lensa; nonaktif bila filter Scope global aktif |
| Legenda | `.legend-strip` | Status (4 warna data) + warna umur dengan rentang hari SLA 6 |
| Navigasi bagian | `.secnav a[data-nav]` | Di dalam header; aktif = pil putih; tidak tampil saat presentasi |

## v15 — aturan keterbacaan
- **Setiap persentase menyebut pembandingnya** di teks konteks KPI ("X dari Y …").
- **Satu angka = satu tempat utama.** Angka ringkas di KPI; rincian di pohon; jangan ulang di blok lain pada layar yang sama.
- **Satu istilah per konsep:** Belum balik (bukan outstanding/tertahan), Kritis = ungu, Lewat SLA = delivered belum balik > SLA.
- **Aging hanya untuk POD belum balik**; lama kembali POD sudah balik adalah ukuran kinerja.
- Komponen: `.now .kpis > .kpi[data-k]` (label · angka + Rp · visual (`.kbar` / `.sevbar` / `.bl-track` dengan `.bl-tgt`) · `.ctx`); `.atabs` + `.apanel` (judul panel disembunyikan, tab yang menamai).

## v16 — aturan "ringkasan saja"
- Halaman dashboard **tidak memakai pengalih tampilan** (switch/tab/toggle). Kontrol yang boleh: filter, bahasa, presentasi, export.
- **Setiap jumlah AWB tampil bersama Rp** di tempat yang sama (komponen `.nv` atau label count + Rp).
- **Detail = modal.** Semua angka/kotak/baris ringkasan adalah tombol yang membuka daftar AWB dengan jumlah yang sama.
- Komponen baru: `.ssum` (Intracity vs Domestik di bawah pohon), `.rank2 > .rk-list > .rk-row` (10 teratas cabang tujuan & customer).

## v17 — tren di detail
| Komponen | Kelas | Aturan |
|---|---|---|
| Tren mingguan tepat waktu | `.wtrend > .wt-scroll > .wt-grid > .wt-col` | Hanya di modal KPI On time; batang `--success` bila ≥ target, `--sev-oranye` bila di bawah (status), `--data-none` bila < 10 POD; garis target `--ink` 2px; setiap kolom = tombol filter minggu |

## v18 — komponen yang dipensiunkan (kode sudah dihapus dari prototype)
Tidak dipakai lagi dan **jangan diimplementasikan** di Laravel: app shell/sidebar (`.shell`, `.side`), cincin (`.ring`), bullet graph mandiri (`.bullet`), total terpisah (`.totals`, `.split-*`), panel Focus (`.focus`, `.fcard`), strip sejak kunjungan terakhir (`.since`), sparkline (`.spark`), donut warna umur (`.donut`), diagram alur baris (`.flow-row`, `.blk`), heatmap aging (`.hm`), tabel pohon, tab peringkat/analisis (`.tabs`, `.atabs`), kartu Intracity vs Domestik besar (`.scp-*`), baris kinerja (`.pv-*`), grafik tren Chart.js. Pengalih tampilan (`.seg` di luar filter/header) tidak dipakai di halaman ringkasan.

## v19 — papan status & filter ringkas
| Komponen | Kelas | Aturan |
|---|---|---|
| Papan status | `.sb-split` (total + `.sb-bar` + `.sb-leg`), `.sb-step` (bar tipis), `.sb-cards > .sb-card > .sb-head + .sb-row(.child)` | Bentuk dataviz: segmented bar untuk 2 bagian, meter list untuk banyak bagian. Setiap baris = tombol ke daftar AWB; batang = porsi dari baris induk; batang Belum balik berwarna umur (segmen hanya tooltip, klik = seluruh baris) |
| Intracity vs Domestik | `.ss-tab > .ss-c[data-sc][data-id]` | Satu tabel dua kolom; kolom yang tersaring filter Scope tampil "–" |
| Filter | `.fdet > .fgrid` | 2 baris di desktop; dilipat di ≤860px dengan ringkasan; `#active-filters` disembunyikan bila kosong |
| Teks merah | `--sev-merah-ink` | Angka/teks merah memakai token ini (kontras ≥ 4,5:1); blok & garis tetap `--sev-merah` |
Pohon kiri→kanan (`.ptree`, `.pnode`) **dipensiunkan**.

## v20 — bahasa visual tunggal & peta (26 Nov 2026)
**Aturan inti**
- Panjang batang = jumlah AWB. Warna hanya punya satu arti:

| Warna (token) | Arti | Dipakai di |
|---|---|---|
| `--data-none` abu | Tidak balik | batang semua kiriman, legenda |
| `--data-ret` biru | Sudah balik | batang, status dokumen, rute |
| `--sev-hitam/oranye/merah/ungu` | Umur POD belum balik (relatif SLA) | batang, pie peta, kolom umur, tindak lanjut |
| `--success` hijau | Target tercapai | angka & batang Tepat waktu bila ≥ 80% |
| `--ink` (aksen) | Elemen interaktif | tombol utama, pilihan aktif, fokus |

- Biru **tidak** dipakai untuk UI. Merah/oranye **tidak** dipakai untuk status target (di bawah target = tinta netral + teks).
- Tanpa ornamen: tanpa bayangan, gradasi (kecuali contoh warna legenda), ikon (i); istilah = garis titik-titik + tooltip. Gerak diizinkan sejak v36 (lihat §4: ringan, sekali, mati saat reduced motion).
- Teks angka memakai tinta; teks merah memakai `--sev-merah-ink`.

**Komponen**
| Komponen | Kelas | Catatan |
|---|---|---|
| Peta sebaran | `#map svg.map > path.pv + g.mb + text.ml` | Proyeksi ekuirektangular 1000×376; data `GEO` dari `tools/build_geo.py`; lingkaran = pie umur; `g.mb` role=button + tabindex |
| Kondisi | `.verdict` + `.kpis > .kpi` (`.k-l`, `.k-v`, `.trk`, `.k-c`) | 4 angka, tanpa kartu |
| Batang semua kiriman | `.fb` (`.fb-all`, `.fb-brace`, `.fb-bar`, `.fb-legs`) | kurung = POD balik |
| Batang status | `.fd > .fd-col > .hb(.child)` | skala per kolom |
| Rute | `.scs > .sc` | 100% POD balik: biru + umur |
| Tindak lanjut | `.rank2 .rk-row` | panjang relatif ke teratas |
| Legenda | `#legend` | satu untuk seluruh halaman |
Dipensiunkan: papan status v19 (`.sb-*`, `.ss-*`), band header biru, navigasi bagian, panel Focus, filter Scope.

## v21 — penegasan aturan warna & detail (26 Nov 2026)
- **Warna umur (hitam/oranye/merah/ungu) hanya untuk POD belum balik.** POD sudah balik dinilai *tepat waktu* vs *terlambat*, tidak pernah diberi warna umur (layar maupun kolom "Warna umur" di Excel).
- **Target (v40):** batang selalu berwarna **hal yang diukur** (sudah balik / tepat waktu = `--data-ret`, kritis = `--sev-ungu`) + garis target tinta. Status dibaca dari **tanda** ✓ tercapai (`--success`) / ! belum tercapai dan warna angka — bukan dari isi batang. Gaya berongga (`.bg-late`) hanya tersisa untuk kategori "terlambat" di batang sebaran modal. Sampel terlalu kecil = pudar; minggu yang belum final = arsir (v42).
- **Header lengket** (≥ 900 px) wajib berlatar `--bg`.
- **Tooltip** ditutup saat klik, gulir, dan masuk presentasi; `.term` bisa diketuk (layar sentuh).

| Komponen detail | Kelas | Catatan |
|---|---|---|
| Baris saringan + rincian | `.mbar-row` | chip saringan aktif (hapus ×), "Rincian" anak titik, "Lihat di dashboard" di kanan |
| Angka detail | `.mstats > .mstat[data-k]` | 4 angka datar dipisah garis: share, val, age, scope |
| Batang sebaran | `.mdist > .mbar + .mleg` | segmen = AWB; legenda = tombol saring (`data-msev` / `data-mset`) |
| Penyumbang | `details.mwhy` | terbuka di desktop, terlipat di HP |
| Tabel | `table.mtable` | 8 kolom, header `.th-b` = tombol urut; HP: satu blok per AWB, kolom tanggal `.c-dt` disembunyikan |
Dipensiunkan: `.sevbar`, `info()` di detail (ikon (i)), kolom Asal/Scope/SLA/Ref terpisah.

**Tooltip peta (kartu visual).** Lingkaran, wilayah provinsi, dan baris "Provinsi dengan belum balik terbanyak" memakai `data-tipp` → `.tip.rich` (latar `--card`, bukan tooltip gelap, agar warna umur tampil sama seperti di halaman): nama + peringkat `#n / total`, angka AWB besar + Rp, batang warna umur yang panjangnya relatif ke provinsi terbanyak (sisa = trek `--soft`), jumlah per 4 warna (posisi tetap; 0 dibuat pudar), 3 cabang tujuan teratas dengan batang mini. Kartu provinsi didahulukan atas tooltip segmen di dalamnya.

**Target bertingkat (`#targets .tg`).** Dua kolom datar di bawah `.kpis` (HP: bertumpuk). Isi: label kohort (bulan POS), persen besar (hijau bila tercapai), `.trk` dengan `.tick` di target (isi hijau / `.bg-late` berongga), lalu baris sisa `Sisa n AWB Rp … = n belum terkirim + n terkirim, POD belum balik` (setiap bagian `.go` membuka detail dengan `coh`). Target berasal dari `TARGET` (prototype) / `config/pod.php` → `targets`; legenda "Target: tercapai / di bawah" berlaku untuk semua target.

## v22 — hierarki berkode & penomoran (30 Nov 2026)
| Elemen | Kelas | Aturan |
|---|---|---|
| Nomor judul | `.no` | Bagian: blok tinta penuh (1–6). Subjudul (`h3 .no`, `.tg-k .no`, `summary .no`): garis tinta (1.1, 2.1, 3.1…) |
| ~~Kode pohon~~ | ~~`.cd`~~ | Dipensiunkan di v26 — diganti penanda garis warna `.fm` |
| Belum terkirim | `.c-nd` | Arsir 135° `--muted` di atas `--soft` (bukan warna baru) |
| Balik M+0…>M+2 | `.c-ret.c-r0…c-r3` | Biru `--data-ret` dengan opasitas 1 / .72 / .5 / .32 (tetap satu warna = sudah balik) |
| Kapan balik per bulan | `.wb` (`.wb-l`, `.wb-bar`, `.wb-v`) | Batang 100% per bulan POS; `.tick` = target M+1; teks kanan hijau bila tercapai |
| Checkpoint | `.hb.cpr` | Corong dari `CHECKPOINTS` (urutan dinamis), % dari Sudah balik |

## v23 — penanda struktur & warna keluarga (30 Nov 2026)
**Masalah:** nomor saja (1, 2.1, …) harus dibaca; pengguna ingin mengenali bagian & kelompok hierarki dari warna/latar. Batas: aturan *satu warna = satu fungsi* tidak boleh rusak.

**Keputusan:** dua lapis penanda yang tidak menambah arti warna baru.
1. **Struktur (netral)** — judul bagian `.sec > .sec-h` = pita `--soft` + nomor blok tinta; subjudul `.sub-h` = garis kiri 3 px `--ink` + nomor bergaris. Struktur tidak pernah memakai warna data.
2. **Warna keluarga** — kelompok hierarki meminjam simbol legendanya sendiri: rail 3 px (warna data kelompok) + latar tint tipis.

| Keluarga | Kelas | Rail | Latar (token) | Dipakai untuk |
|---|---|---|---|---|
| Terkirim, POD balik (campuran) | `.f-ink` | `--ink` | — (chip: `--soft`) | baris induk |
| Sudah balik + M+0…>M+2, checkpoint | `.f-ret` | `--data-ret` | `color.family.ret` `--fam-ret` | biru = sudah balik |
| Belum balik + 4 status | `.f-open` | 4 warna umur (border-image) | `color.family.open` `--fam-open` (netral hangat) | warna umur = belum balik |
| Bukan POD balik | `.f-none` | `--data-none` | `color.family.none` `--fam-none` | abu = tidak balik |
| Belum terkirim | `.f-nd` | `--muted` putus-putus | `--card` | arsir/putus = belum terjadi |

- Penerapan: baris pohon 3.1 & checkpoint (rail + latar per baris; jarak 6 px antar keluarga), penanda `.fm.f-*` di angka utama, judul detail, posisi AWB (v26). Di baris/legenda yang sudah berwarna, penanda disembunyikan (hindari tanda ganda).
- Tint: terang ≈ 6–10% warna data di atas putih; gelap ≈ 12–14% di atas `--bg`. Kontras teks tetap AA (axe 0 pelanggaran). Hover baris = `--hi`.
- **Jangan:** memberi tiap bagian (1–6) warna sendiri — semua warna kromatik sudah punya fungsi; jangan memakai tint keluarga untuk hal lain (mis. status target).

## v24 — Alur POD sebagai langkah bertanya (30 Nov 2026)
**Masalah (dari user: "bagian 3 sulit dipahami"):** angka yang sama tampil dua kali (batang besar + pohon), kolom % berganti arti di tiap baris tanpa keterangan, dua kurung bertumpuk, dan grafik per bulan memakai empat sandi sekaligus.

**Pola baru `.st` (langkah):** setiap langkah = satu pertanyaan + satu batang 100% dari langkah sebelumnya + legenda yang bisa diklik.
| Langkah | Pertanyaan | Dari (= 100%) | Pecahan |
|---|---|---|---|
| 3.1 | Sudah terkirim? | Semua kiriman | Terkirim (`.c-go`, label di dalam, "↓ lanjut di 3.2") · Belum terkirim (arsir) |
| 3.2 | Wajib POD balik? | Terkirim | POD balik (`.c-go`) · Bukan POD balik (abu) |
| 3.3 | POD sudah balik? | POD balik | Sudah balik (biru, dipecah M+0…>M+2 = `.c-r0…3`) · Belum balik (warna umur) |
| 3.4 | Sudah balik: sampai tahap mana? | Sudah balik | checkpoint (corong, keluarga biru) |
| 3.5 | Belum balik: tertahan di mana? | Belum balik | 4 status (keluarga umur) |
| 3.6 | POD balik per rute | POD balik | Intracity / Domestik |

- `.c-go` = bagian yang dilanjutkan ke langkah berikut: latar `--soft` + garis `--line` + label tinta di dalam batang (bukan warna data).
- Persen di sebuah langkah SELALU dari "Dari …" langkah itu; total legenda = 100% (diuji).
- Persentase per bulan kirim (M+0 berjalan, M+1 target, M+2 wajib 100%) pindah ke **2.1** (tiga kolom), menyatu dengan targetnya.
- Dipensiunkan: batang besar dengan dua kurung (`.fb-*`), pohon 14 baris berkode, grafik `.wb` per bulan.

## v25 — peta per cabang utama (30 Nov 2026)
- Titik peta `g.mb[data-mb]` = satu cabang utama (lokasi cabang utama, bukan rata-rata provinsi). Ukuran = AWB belum balik, isi = pie warna umur, label = jumlah + kode + Rp.
- Titik kecil digambar terakhir agar tetap bisa diklik di atas titik besar.
- Wilayah provinsi `.pv` = arsiran netral 5 tingkat `.ch1…ch5` (campuran `--ink` 8/16/25/35/46% di atas `--soft`) sesuai AWB belum balik per provinsi; sejak v38 bisa diklik → daftar AWB provinsi itu (mouse; jalur keyboard tetap lewat titik cabang).
- Kartu tooltip: nama (kode), peringkat, angka, batang umur, jumlah per warna, 3 cabang anggota teratas, catatan "Pengelompokan sementara" bila ada anggota *usulan*.
- `#map-note`: "Belum di peta" (cabang utama belum ditentukan / tanpa titik) + catatan jumlah cabang usulan.

## v26 — tanpa kode hierarki (30 Nov 2026)
**Masalah (dari user):** istilah A1a, A1b, dst. adalah sandi buatan — pengguna harus menghafal artinya, dan terasa seperti hasil mesin.

**Keputusan:** kode teks dihapus dari semua tempat (angka utama, langkah alur, legenda, judul & jejak detail, posisi AWB, Aturan, Excel). Nama kelompok selalu ditulis lengkap ("Sudah Balik", "Belum Balik"). Kelompoknya dikenali dari **penanda garis warna** `.fm` yang memakai warna keluarga v23 — tidak ada warna baru.

| Penanda `.fm` | Tampilan | Arti |
|---|---|---|
| `.fm.f-ink` | garis tinta 4 px | induk campuran (Terkirim, POD balik) |
| `.fm.f-ret` | garis biru | sudah balik |
| `.fm.f-open` | garis 4 warna umur (border-image) | belum balik |
| `.fm.f-none` | garis abu | bukan POD balik |
| `.fm.f-nd` | garis putus-putus | belum terkirim |

- Ukuran: lebar 4 px, tinggi 14 px (18 px di judul detail); `aria-hidden` — arti tetap dibawa teks label.
- Disembunyikan di tempat yang sudah berwarna (legenda langkah, chip M+n, baris status, legenda) agar tidak ganda.
- Excel: kolom "Kode" dihapus; urutan baris Performance POD tetap mengikuti hierarki.
- **Jangan:** memperkenalkan singkatan/kode baru untuk kelompok data; pakai nama + penanda warna.

## v27 — peran teks & anatomi bagian (30 Nov 2026)
**Masalah (dari user):** sulit membedakan judul, isi, poin, footer section, dan deskripsi. Audit gaya terhitung (Playwright, 1440px) menemukan 26 kombinasi gaya di rentang 11–16 px. Rinciannya:
- Judul bagian 16 px hanya 1 px lebih besar dari kalimat "Perlu tindakan" (15 px).
- Subjudul punya 3 gaya: 14/700 tinta (3.1–3.3), 12/700 abu (1.1, 3.4–3.6, 5.1–5.2), dan 14/600 (2.1). Gaya 14/700 sama persis dengan angka baris.
- Label KPI (13 abu) sama dengan keterangan di bawahnya.
- Legenda (12.5, warna tinta) sama dengan isi.
- Deskripsi menempel sebaris dengan judulnya.

**Aturan:** setiap peran berbeda dari tetangganya minimal di **dua** hal dari ukuran, tebal, warna, dan **posisi/wadah**. Nilainya ada di `tokens.json` → `font.role`, dan di CSS → `var(--t-*)`.

| Peran | Token | Gaya | Posisi / wadah |
|---|---|---|---|
| Angka utama | `font.role.value` / `value-2` | 30 / 24 px · 700 · tinta | di bawah labelnya |
| Judul bagian | `font.role.title` | 18 px · 700 · tinta | pita `--soft` + nomor blok; hint lewat tanda (i), **tanpa garis titik** (judul bukan tautan) |
| Deskripsi | `font.role.desc` | 13 px · 400 · muted | **baris sendiri tepat di bawah** judul/subjudulnya (di pita, atau bersambung garis kiri subjudul) |
| Subjudul | `font.role.sub` | 15 px · 700 · tinta | garis kiri 3 px + nomor bergaris; **satu gaya untuk semua** (1.1, 2.1, 3.1–3.6, 5.1–5.2) |
| Label angka/kolom | `font.role.label` | 13.5 px · 600 · tinta | di atas angka |
| Isi & poin | `font.role.body` | 13.5 px · 400/600 · tinta | baris data; poin = butir di kotak "Perlu tindakan" |
| Keterangan | `font.role.meta` | 12.5 px · 400 · muted | menempel di angka (Rp, %, "dari X") |
| Kaki bagian | `font.role.foot` | 12 px · 400 · muted (nama grup 600 tinta) | paling bawah bagian, di bawah **garis putus** (`.legend`, `.map-note`) |

**Anatomi satu bagian (urutan tetap):**
1. Pita: nomor, judul, (i), dan Excel; deskripsi di baris kedua.
2. Poin (opsional): kotak bergaris tipis `--line` berlatar `--card`, berisi label tebal dan butir. Tanpa titik pemisah kalimat; tiap butir ≥ 24 px.
3. Angka utama.
4. Subjudul dan deskripsinya.
5. Isi.
6. Kaki bagian.

- Deskripsi Alur POD yang tadinya dua tempat (pita + paragraf pembuka) kini cukup satu, di pita.
- Subjudul 1.1 dipendekkan menjadi "Cabang utama terbanyak", karena judul bagian sudah menyebut "POD belum balik".
- Legenda dibagi 4 grup utuh (`.lg-g`): Warna · Balik di · Umur · Target. Baris yang terlalu panjang patah di antara grup, bukan di tengah grup.
- Kerapatan: `.sec` padding 16/16 dan pita 7/14 px, supaya peta tetap muat di layar pertama 1366×768 (bawah peta 766 px).
- HP: Excel di baris judul, deskripsi selebar pita.
- **Jangan:**
  - membuat ukuran teks di luar `font.role`;
  - menaruh deskripsi sebaris dengan judul;
  - memberi subjudul gaya lain;
  - menaruh legenda di tengah isi.

## v28 — cabang sesuai data, filter Tier, keterangan M (14 Des 2026)
- **Satu pengelompokan cabang di semua widget:** kode CityCode 3 huruf di bawah Region, seperti master coverage. Peta, daftar 1.1, tooltip, 5.1, dropdown, dan Excel tidak lagi memakai "cabang utama (usulan)".
- Titik peta `g.mb[data-mb]` = satu kode cabang di lokasinya. Daftar 1.1 menampilkan `Nama KODE` (kode di `.mp-c`, keterangan muted), urutannya sama dengan 5.1.
- Kartu tooltip: nama (kode), peringkat, angka, batang umur, jumlah per warna, lalu `REGION · Per tier area tujuan` dengan tiga baris Tier 1 / Tier 2 / Remote Area. Tier yang kosong memakai `.tp-bn.z` (muted).
- `#map-note`: "Belum di peta" lalu keterangan tier aktif ("Semua tier · …" atau "Hanya Tier 2 · kota lanjutan").
- Dropdown Cabang tujuan: `optgroup` per Region, opsi `Nama (KODE)`.
- Filter **Tier**: label = nilai data (Tier 1 · kota utama, Tier 2 · kota lanjutan, Remote Area).
- **Keterangan M:** setiap M+x punya keterangan "M = month (bulan) kirim/POS" di dekatnya:
  - deskripsi 2.1;
  - `.st-mk` di baris chip 3.3 (kanan, kaki, muted);
  - `.lg-n` di grup legenda "Balik di";
  - tooltip M+n di daftar AWB;
  - kalimat bulan kirim → bulan balik di detail AWB.
  Keterangan memakai peran `foot`/`meta`, tidak ada warna baru.
- **Jangan:**
  - menampilkan pengelompokan cabang yang tidak ada di data sumber;
  - menulis M+x tanpa keterangan M di bagian yang sama.

## v29 — sub-cabang ikut cabang utama, Tier di peta (14 Des 2026)
- Menggantikan pengelompokan cabang v28. Semua widget cabang (peta, 1.1, tooltip, 5.1, filter, Excel) dihitung per **cabang utama**; sub-cabang tidak tampil sendiri.
- Sementara 49 cabang utama (lihat spesifikasi v29). `#map-note` menulis "Pengelompokan sementara: 49 cabang utama"; tooltip-nya menjelaskan aturannya.
- Tooltip peta: nama (kode), peringkat, angka, batang umur, jumlah per warna, lalu `REGION · n cabang` dengan 3 cabang anggota teratas, lalu per tier.
- `.map-tf`: tombol segmen Semua · Tier 1 · Tier 2 · Remote Area di atas 1.1, lebar penuh panel, tinggi 30 px. Ini pintasan filter Tier (bukan pengalih tampilan) dan memakai gaya `.seg` yang sama dengan filter.
- Daftar 1.1 di peta = 6 baris supaya bawah peta tetap 766 px di 1366×768. 5.1 tetap 10 baris dan memuat baris "Cabang utama belum ditentukan" bila ada.
- Daftar AWB: kolom Cabang tujuan berisi cabang sebenarnya, deskripsinya "ikut KODE" bila berbeda. Detail AWB: cabang tujuan tebal, deskripsi "cabang utama <tautan>".

## v30 — Tier = per kode cabang, zoom pulau (14 Des 2026)
- Mode cabang ditentukan filter Tier: kosong = per cabang utama, terisi = per kode cabang (CityCode). Judul 1.1 ("Cabang (kode) terbanyak") dan 5.1 ("Cabang (kode CityCode)") ikut berganti; `#map-note` menulis "<Tier> dipilih: per kode cabang seperti master coverage (n cabang punya tier ini)".
- `.map-z`: segmen 7 tombol pulau, absolut di pojok kanan atas `.map-boxw` (laut kosong), tinggi 26 px, huruf `meta`; ≤ 860 px menjadi baris statis di atas peta. Ini kontrol tampilan peta, bukan filter.
- Zoom mengubah `viewBox` ke kotak pulau yang diperlebar ke rasio peta (tinggi kotak peta tetap 337 px). Radius titik, huruf label, dan area klik dibagi faktor zoom supaya ukurannya di layar tetap; garis memakai `vector-effect: non-scaling-stroke`.
- 1.1 saat zoom: judul + " · <pulau>", isinya hanya cabang di pulau itu.

## v31 — Alur POD sebagai satu diagram alir (14 Des 2026)
- Masukan user: UI harus lebih visual supaya langsung dipahami. Tiga langkah bertanya (3.1–3.3 lama) diganti **satu diagram alir (Sankey) kiri → kanan**: Semua kiriman → Terkirim / Belum terkirim → POD balik / Bukan POD balik → Sudah balik / Belum balik → M+0…>M+2 dan Hitam/Oranye/Merah/Ungu. Lebar pita = jumlah AWB.
- Warna tetap satu fungsi: induk = tinta, sudah balik = `--data-ret` (M+1…>M+2 makin pudar), bukan POD balik = `--data-none`, belum terkirim = arsir, belum balik = tumpukan warna umur. Pita = warna anaknya dengan opasitas 0,2 (netral 0,1). Tidak ada warna baru.
- Label: kolom 1–4 dua baris (nama + % dari langkah sebelumnya; AWB · Rp), kolom 5 satu baris (nama, AWB, Rp, %). Label yang bertabrakan digeser ke bawah. Label, simpul, dan pita bisa diklik/difokus → daftar AWB.
- Nomor ulang bagian 3: 3.1 diagram, 3.2 sudah balik sampai tahap mana, 3.3 belum balik tertahan di mana, 3.4 per rute.
- HP (≤ 700 px): diagram 5 kolom tidak muat, jadi diganti langkah bertumpuk (tanpa nomor) dengan angka yang sama; tanpa geser samping.
- **Animasi tidak ditambahkan.** Sistem desain melarang ornamen/animasi (e2e "Tanpa ornamen") dan user meminta tampilan yang tidak terlihat buatan AI; komponen animasi AnimatedWebs juga tidak bisa dihubungi dari sesi ini. Bila tetap diinginkan, perlu amandemen sistem desain lebih dulu.

## v32 — "Perlu tindakan" dan 2.1 dibuat visual (14 Des 2026)
- **Perlu tindakan** (`#status`) bukan lagi satu baris kalimat, tetapi **4 kartu target**: M+2 (wajib 100%), M+1 (target bisa diatur), Tepat waktu (target 80%), POD ungu (batas 15%). Tiap kartu: tanda status, angka besar, target, batang dengan garis target, lalu selisih ("kurang/lebih x poin") dan AWB + Rp yang perlu ditindak. Klik kartu → daftar AWB-nya (tepat waktu → yang terlambat).
- Judul kotak meringkas: "Perlu tindakan: n dari 4 target tercapai". Kartu yang belum tercapai selalu di depan.
- Status tanpa warna baru: **belum tercapai = tanda "!" dalam lingkaran bergaris tinta + bingkai kartu tinta** (konvensi *hollow*); **tercapai = tanda ✓ di lingkaran `--success`**, angka hijau. Batang POD ungu tetap `--sev-ungu` (warna fungsi umur ungu).
- **2.1** per bulan kirim: label status (✓ tercapai / ! kurang x poin / belum ada target), batang bertumpuk = **sudah balik (`--data-ret`) + sisa belum balik per warna umur**, garis target 90%/100% (M+0 tanpa garis). Di bawahnya rincian bersimbol warna: AWB sudah balik + Rp, sisa AWB + Rp, POD balik belum terkirim + Rp (arsir). Setiap potongan umur di batang bisa diklik → daftar AWB.
- HP: kartu 2 kolom; teks membungkus tanpa geser samping.
- Tidak ada animasi; tidak ada token baru.

## v33 — 3.2 sebagai corong tahap (14 Des 2026)
- **3.2 Sudah balik: sampai tahap mana?** diganti dari baris batang mendatar menjadi **corong tahap**: satu kolom per checkpoint (urutan = config, tetap bisa diatur), batang tegak `--data-ret` = % sudah balik yang sudah sampai tahap itu, latar pudar = yang tidak sampai. Di bawah batang: % besar, AWB + Rp.
- Di bawah tiap kolom: **"↘ n AWB berhenti di sini" + Rp** (status terakhirnya tahap itu; klik = daftar AWB). Kolom terakhir: **"✓ n AWB selesai"** (`--success`). Jumlah semua yang berhenti = total sudah balik.
- Keterangan baca di bawah corong: "Batang = sudah sampai tahap ini · pudar = tidak sampai". Subjudul 3.2/3.3 kini menyebut Rp dari 100%.
- HP (≤ 640 px): kolom berubah menjadi baris (batang mendatar), tanpa geser samping.
- Tidak ada warna/token baru, tanpa animasi.

## v34 — 3.3 per status dengan batang tegak bertumpuk umur (14 Des 2026)
- **3.3 Belum balik: tertahan di mana?** memakai bentuk kolom yang sama dengan 3.2: satu kolom per status (Masih di Pelanggan, PODC, Redoc, Upload). Batang tegak = jumlah AWB tertahan, **diskalakan ke status terbanyak** (batang terpanjang = hambatan terbesar), ditumpuk per warna umur dari hitam (bawah) sampai ungu (atas). Setiap potongan umur bisa diklik.
- Di bawah batang: % dari belum balik, AWB + Rp. Di bawahnya **"n AWB sudah ungu" + Rp** (klik = daftar AWB ungu di status itu), karena itu yang paling mendesak ditagih.
- Keterangan baca: "Batang terpanjang = paling banyak tertahan · warna = umur…". HP: kolom jadi baris (batang mendatar).
- Warna hanya warna umur yang sudah ada; tidak ada token baru, tanpa animasi.

## v35 — 3.4 kartu per rute (14 Des 2026)
- **3.4 POD balik per rute** jadi **dua kartu berdampingan** (Intracity | Domestik) supaya langsung bisa dibandingkan. Tiap kartu: nama rute + AWB + Rp (= 100% POD balik terkirim), batang bertumpuk sudah balik + belum balik per umur, lalu **3 metrik**:
  - **Sudah balik** — %, batang `--data-ret`, AWB + Rp.
  - **Tepat waktu** — %, tanda ✓/! dan batang tercapai (`--success`) / berongga dengan garis target 80% (dari config), AWB + Rp yang terlambat. Klik = daftar yang terlambat.
  - **Belum balik** — %, batang warna umur, AWB + Rp, jumlah ungu.
- Setiap metrik bisa diklik → daftar AWB-nya. HP/≤ 900 px: kartu bertumpuk.
- Tanpa token baru, tanpa animasi.

## v36 — Bagian 4 visual + gerak ringan (14 Des 2026)
- **4.1 "Seberapa tua POD yang belum balik?"**: satu batang 100% hitam → ungu (persen di dalam potongan yang cukup lebar) + 4 kartu warna (nama, arti, AWB + Rp, %), median dan umur tertua. Semua bisa diklik → daftar AWB.
- **4.2 "Sebaran per 5 hari kerja"**: kolom umur seperti sebelumnya; kolom tempat median berada diberi latar lembut dan label "median".
- **Gerak (amandemen §4)**: user memutuskan aturan "tanpa animasi" dicabut; animasi diperbanyak tapi tetap ringan. Pemati animasi global v20 dihapus; lapisan gerak v36 ditambahkan (lihat tabel §4). Hasil ukur: ganti filter ≈ 50 ms render, frame terburuk ≈ 17 ms (60 fps) di 1440 px.

## v37 — Bagian 5 visual (14 Des 2026)
- Di atas tiap daftar (5.1 cabang, 5.2 customer) ada **kotak konsentrasi**: "10 teratas dari n memegang x% POD belum balik" + AWB + Rp, dengan batang umur 10 teratas terhadap seluruh belum balik (sisa = latar pudar). Bila semua grup muat (≤ 10), tertulis "Semua k ditampilkan".
- **Lencana peringkat**: 1–3 terisi tinta, 4–10 bergaris. Tiap baris punya **batang porsi ungu** (`--sev-ungu`) di atas teks "n ungu".
- **Urut: AWB · Rp · Ungu** per daftar (default AWB). Ini hanya mengubah urutan; isi tetap sama, jadi tidak dianggap pengalih tampilan (pengecualian dicatat di e2e). Excel tetap memakai urutan AWB.
- Gerak: batang konsentrasi & porsi ungu ikut tumbuh (m-gx). Tanpa token baru.

## v38 — Bagian 1 peta visual + presentasi peta penuh (14 Des 2026)
- **Arsiran provinsi** (choropleth netral, bukan warna baru): 5 tingkat tinta di atas `--soft`, makin gelap = makin banyak AWB belum balik. Jumlah arsiran = jumlah titik di peta. Klik provinsi → daftar AWB; tooltip kartu sama seperti titik.
- **Tombol pulau memuat angka**: "Semua 587 · Sumatera 147 · …". Semua = belum balik (termasuk yang belum di peta); jumlah per pulau = titik di peta.
- **Legenda di dalam peta** (`#map-lg`, kanan bawah di laut): baris 1 "Titik = AWB · warna = umur" + 4 kotak warna + 3 lingkaran ukuran (maks, ¼, 1/25); baris 2 "Arsiran = AWB per provinsi" + tangga 5 tingkat + rentang 0–maks. Di ≤ 860 px legenda turun ke bawah peta.
- **Presentasi slide 1 = peta penuh layar**: lebar halaman dilepas (`.wrap:has(#s-map.active)`), tinggi peta = `100vh − 225px`, daftar 1.1 menjadi kartu ringkas melayang di kiri bawah (laut Hindia; Tier & catatan disembunyikan), legenda di kiri atas. Layar ≤ 800 px tinggi: kartu 230 px, 4 baris; ≤ 740 px: 3 baris — agar tidak menutup titik Jawa. Peta digambar ulang saat slide berganti.
- Tanpa token baru.

## v39 — Bagian 2 visual: tren mini di 4 angka utama (14 Des 2026)
- **Terkirim**: kolom AWB terkirim per minggu POS (12 minggu terakhir, `--ink` pudar; minggu terakhir lebih tegas).
- **Sudah balik**: 4 kolom "balik di" M+0 · M+1 · M+2 · >M+2 (warna `--data-ret` makin pudar, sama seperti legenda). Sengaja **bukan** tren mingguan: % balik per minggu kirim selalu turun di minggu terakhir karena POD-nya belum sempat balik — grafik itu akan menyesatkan.
- **Tepat waktu**: % tepat waktu per minggu dengan garis putus target 80%; tercapai = `--success`, di bawah = kotak kosong (`bg-late`), minggu dengan < 10 POD balik = pudar (sama seperti tren di detail).
- **Belum balik**: kolom per minggu POS ditumpuk warna umur (hitam bawah → ungu atas) — terlihat di minggu mana tumpukan berada.
- Setiap kolom/segmen bisa diklik → daftar AWB minggu itu (spec `wk`, sudah ada di detail tren); tooltip memuat AWB + Rp. Klik angka/label kartu tetap membuka total. Grafik mini `aria-hidden` (jalur keyboard = kartu).
- **Panah alur** kecil Terkirim → Sudah balik → Tepat waktu (disembunyikan ≤ 860 px).
- Gerak: kolom tumbuh dari bawah (`m-gy`). Tanpa token baru.

## v40 — Arti, bukan nama warna · nada warna · pemisah bagian (14 Des 2026)
Masukan user: visual bagian 2 masih aneh; pemisah tiap bagian kurang jelas; teks harus menyebut **arti** warna, bukan warnanya; tinjau konsistensi nada warna.
- **Nama status umur = arti**: Aman (0–3 HK) · Mendekati SLA (4–5) · Jatuh tempo (6–9; v41, dulu "Lewat SLA") · Kritis (≥ 10) untuk SLA 6 HK (+1 untuk SLA 7). Kunci data tetap `hitam/oranye/merah/ungu` (config `aging_colors.*.name`). Semua teks, legenda, tooltip, Excel ("Status umur") dan diagram memakai nama arti. "warna = umur" hanya dipakai untuk menjelaskan cara baca.
- **Nada warna**: (1) `--sev-hitam` (Aman) `#475569` → `#64748b` (terang) dan `#cbd5e1` → `#94a3b8` (gelap) — sebelumnya sama persis dengan teks abu `--muted` di terang dan hampir sama dengan tinta di gelap. (2) `--sev-oranye` `#f59e0b` → `#d97706` agar satu tingkat dengan biru/merah/ungu (keluarga 600). (3) Batang target tidak lagi hijau/berongga (lihat §Target). (4) Tren Terkirim = **garis tinta** (bukan kolom abu yang mirip "Aman").
- **Pemisah**: tiap bagian 1–5 = kartu bergaris (radius 14, jarak 24 px), kepala bagian = pita di atas kartu. Sub-bagian dipisah garis tipis + jarak; keterangan selalu satu baris di bawah judulnya, rata dengan teks judul (indent 30 px), tanpa garis kiri. Di HP kartu tanpa padding samping (target sentuh peta tetap ≥ 24 px); di presentasi kartu dilepas.
- **Bagian 2** kini 2.1 *Target yang perlu tindakan* (dulu kotak "Perlu tindakan") · 2.2 *Angka utama* (baru, dengan keterangan cara baca) · 2.3 *Sudah balik per bulan kirim* (dulu 2.1). Minggu berjalan di tren mini ditandai (titik kosong/garis putus/pudar + "minggu berjalan, belum lengkap") agar penurunan di minggu terakhir tidak disalahbaca.
- Legenda target: ✓ tercapai · ! belum tercapai · | garis = target.

## v64 — "Kritis" diganti "Eskalasi" (16 Des 2026)
- Keputusan user (setelah analisa): status umur ungu (≥ 4 HK lewat SLA) bernama **Eskalasi** (EN: *Escalate*). "Over SLA" ditolak karena bertabrakan dengan "Lewat SLA" (6–9 HK) dan "Melewati SLA (total)".
- Urutan status umur: **Aman → Mendekati SLA → Lewat SLA → Eskalasi** (tiga kondisi, lalu tindakan). Warna ungu & rentang hari tidak berubah.
- Diterapkan di seluruh teks (kartu target "POD eskalasi (≥ 4 HK lewat SLA) ≤ 15%", ranking "eskalasi terbanyak", legenda, tooltip, modal, Excel), `config/pod.php` (`ungu.name`), dan spec.

## v63 — 2.2 dan 3.1 menampilkan angka yang sama (16 Des 2026)
- Masukan user: "angka pada 2.2 dan 3.1 beda?". Hasil cek 8 kondisi filter: angka dasar **selalu sama** (7 node bersama, 0 selisih). Yang beda adalah **pengelompokan**: 3.1 menampilkan Sudah / Belum Balik sebagai total (3.921 · 607), sedangkan 2.2 hanya per rute (1.579 + 2.342; 235 + 372), sehingga angka total & persennya (86,6% vs 87,0% / 86,3%) tidak pernah terlihat di 2.2.
- Perbaikan: 2.2 diberi dua **baris subtotal Σ** di bawah POD Balik — **Total Sudah Balik** dan **Total Belum Balik** (Intracity + Domestik), latar tipis + garis putus di atas, persen terhadap POD Balik. Kini setiap angka kolom 3.1 sampai Sudah / Belum Balik muncul sama persis di 2.2.

## v62 — legenda warna di setiap visual (16 Des 2026)
- Aturan baru: **setiap visual yang memakai warna punya legenda "Warna" sendiri tepat di bawahnya**, hanya berisi warna yang dipakai visual itu (bukan satu legenda umum di dasar bagian). Satu helper `colorKey(keys)` dipakai semua blok supaya nama & swatch konsisten.
- Lokasi: 2.1 Ringkasan (sudah balik, balik di M+0…>M+2, status umur, bukan POD balik, belum terkirim, garis target, pudar = minggu berjalan) · 2.2 Rincian (abu = jumlah belum dipilah, + warna status) · 2.3 Target (sudah balik, kritis, garis target, ✓/!) · 2.4 per bulan kirim · 3.1 Sankey · 3.3 (status umur, sebelumnya hanya kalimat) · 3.4 rute · 4.2 sebaran umur · 5 daftar teratas (status umur + "batang kecil = porsi yang kritis"). Peta (1) dan 3.2 sudah punya legenda sendiri.
- Legenda umum lama di dasar bagian 2 dihapus (digantikan legenda per blok).
- Modal tidak diubah: warna di sana selalu disertai teks namanya (mis. "Kritis").

## v61 — Bagian 2: ringkasan dulu, lalu rincian sebagai tabel pohon (16 Des 2026; menggantikan v60)
**Kenapa v60 terasa rusak** (analisis): (1) dua jenis komponen bercampur dalam satu tangga — chip satu baris di tingkat 1/3/4, kartu tinggi bergrafik di tingkat 2/5 — sehingga mata tidak menemukan pola; (2) tiap tingkat menjorok, jadi angka tidak pernah berada di kolom yang sama dan tidak bisa dibandingkan dengan melirik ke bawah; (3) kartu Terkirim yang tinggi meninggalkan ruang kosong besar di sebelah Belum Terkirim; (4) ringkasan (angka yang paling sering dicari) baru muncul di tingkat 5, paling bawah.
**Pola yang dipakai** = pola yang sudah akrab bagi pembaca angka operasional: **laporan bertingkat seperti laporan keuangan / outline Excel** — nama menjorok, angka rata kanan dalam kolom tetap, dan **ringkasan di atas** (inverted pyramid: jawaban dulu, rincian sesudahnya).
- **2.1 Ringkasan**: 4 kartu seperti sebelum v60 (Terkirim → Sudah Balik → Tepat waktu; Belum Balik) — jawaban cepat dalam 5 detik.
- **2.2 Rincian · dari total ke detail**: tabel pohon 11 baris — Semua kiriman › Terkirim › POD Balik › Intracity / Domestik › Sudah / Belum Balik; lalu Bukan POD Balik dan Belum Terkirim. Kolom: AWB · Rp · % dari induk · batang porsi dari semua kiriman (warna = fungsi: biru sudah balik, warna umur untuk belum balik, arsir belum terkirim, netral untuk struktur). Garis siku menunjukkan induk. Setiap baris = daftar AWB-nya.
- **2.3 Target yang perlu tindakan**, **2.4 Sudah balik per bulan kirim** (isi tidak berubah).
- HP: kolom % disembunyikan, batang turun ke baris sendiri.

## v60 — Bagian 2 mengikuti pohon POD: angka dulu (bertingkat), target sesudahnya (16 Des 2026)
- Masukan user: angka di bagian 2 lebih mudah dipahami bila disusun bertingkat dari ringkasan ke detail, sesuai kerangka/pohon POD.
- **2.1 Angka utama · dari total ke detail** (sebelumnya 2.2) kini 5 tingkat yang menjorok makin dalam dengan rel di kiri: **1 Kiriman** (Semua kiriman) → **2 Status kirim** (kartu Terkirim + Belum Terkirim) → **3 Jenis POD** (POD Balik / Bukan POD Balik) → **4 Rute** (Intracity / Domestik) → **5 Status POD balik** (kartu Sudah Balik, Tepat waktu, Belum Balik). Tingkat 1, 3, 4 = chip ringkas satu baris (nama, AWB, Rp, % dari induk); tingkat 2 dan 5 tetap kartu dengan grafik mingguan.
- **2.2 Target yang perlu tindakan** (sebelumnya 2.1) dipindah ke bawah angka: baca dulu angkanya, lalu penilaian target.
- Panah "→" antara Terkirim dan Belum Terkirim dihapus (keduanya saudara, bukan urutan). Di HP chip boleh membungkus.
- Mode presentasi: slide 2 makin tinggi; 2.2 berada di bawah layar 1440×900 (keputusan pecah/skala slide 2–3 masih menunggu user).

## v59 — Sankey mengikuti kerangka dasar: jenis POD balik Intracity / Domestik (16 Des 2026)
- Masukan user (sketsa kerangka dasar): setelah **POD Balik** ada cabang **Intracity / Domestik**, baru **Sudah / Belum Balik**. Sankey 3.1 kini 6 kolom: Semua → Terkirim/Belum Terkirim → POD Balik/Bukan POD Balik → **Intracity/Domestik** → Sudah/Belum Balik → M+n & status umur.
- Sudah dan Belum Balik masing-masing menerima dua aliran (dari Intracity dan dari Domestik); tooltip & klik aliran = daftar AWB rute itu (mis. "Domestik → Belum Balik"). Klik node Intracity/Domestik = daftar AWB POD balik rute itu. Persen Sudah/Belum tetap terhadap POD Balik.
- Warna node rute = netral (tinta), sama seperti node struktur lain; tidak menambah warna baru.

## v58 — tombol pulau mengikuti Tier; tooltip peta dirapikan (15 Des 2026)
- **Tombol pulau** kini menghitung AWB **pada titik yang tergambar di pulau itu** (lokasi titik cabang), bukan provinsi tujuan AWB. Jumlah semua pulau = jumlah titik di peta, di setiap Tier. Sebelumnya mis. Remote Area: Sulawesi 3 padahal tidak ada titik di Sulawesi; Tier 2: Nusa Tenggara 15 padahal titiknya 13.
- **Pulau bernilai 0 dinonaktifkan** (pudar, tidak bisa diklik). Bila pulau yang sedang dibuka menjadi 0 setelah Tier diganti, zoom kembali ke Semua.
- Arsiran provinsi tetap memakai provinsi tujuan AWB (beda makna: "di mana penerimanya", bukan "cabang mana yang menanggung").
- **Tooltip titik**: peringkat dihitung dari titik di peta (#1 / 41, bukan / 42 yang ikut menghitung "belum ditentukan"). Saat Tier dipilih: blok "Per tier area tujuan" dihilangkan (selalu hanya satu tier berisi), dan "area T1/T2/Remote 46 / 0 / 0" diganti kalimat "area coverage: 46 Tier 1" — hanya tier yang ada.

## v57 — Tier 1 = cabang utama resmi saja; legenda peta tidak menutupi titik (15 Des 2026)
- **Tier dipetakan dari jenis kode cabang**, bukan lagi dari tier area di coverage: **Tier 1 · cabang utama = 41 kode resmi** (semua area kota/kabupatennya ikut Tier 1), **Tier 2 = 420 kode lainnya**, **Remote Area = 63 kode** (tetap dari coverage). Sebelumnya 78 kode punya area Tier 1 sehingga Tier 1 di peta tampak "banyak banget".
- Label filter: "Tier 1 · cabang utama (41)"; catatan peta menyebut jumlah kode di tier terpilih; tooltip judul peta & filter Tier menjelaskan aturan baru.
- **Legenda peta**: ditaruh otomatis di pojok peta yang kosong (kiri bawah → kanan bawah → kanan atas → kiri atas). Bila semua pojok berisi titik, legenda turun ke bawah peta dan peta dikecilkan setinggi legenda, sehingga layar 1366×768 tetap muat (bawah section 758 px). Mode presentasi memakai posisi tetap (kiri atas) karena panel 1.1 ada di kiri bawah.
- Perkiraan lebar label angka di peta sedikit dilonggarkan agar label tidak bersinggungan saat peta dikecilkan.

## v56 — cabang utama resmi (15 Des 2026)
- Semua widget (peta, daftar teratas, filter Cabang utama, modal, Excel) memakai **daftar cabang utama resmi** dari master grup origin: **41 cabang utama** (menggantikan 49 sementara). Nama cabang utama memakai nama resmi (mis. TGO = Kutai Kartanegara, SRI = Samarinda, PLW = Palu, MTW = Barito Utara (Muara Teweh)).
- Kode yang tidak ada di daftar ikut cabang utama resmi terdekat di region yang sama; ditandai "di luar daftar resmi → terdekat" di Excel master cabang. Catatan peta: "41 cabang utama (daftar resmi)".
- Peta: kode cabang tanpa provinsi tetapi cabang utamanya punya titik kini dihitung di provinsi/pulau cabang utamanya, sehingga titik = arsiran provinsi = tombol pulau tetap sama jumlahnya.
- Audit v55 diulang dengan master baru: 12 kondisi filter, 0 selisih.

## v55 — audit keterhubungan angka (14 Des 2026)
- **Audit**: setiap angka yang bisa diklik (192 di kondisi default) dibandingkan dengan jumlah AWB & Rp di daftarnya, pada 12 kondisi filter (customer, cabang utama, scope, tier, region, internal/agen, basis POS, periode 30/180 hari, hari kerja Sen–Jum, kombinasi). Hasil: **0 selisih**. Invarian antarlevel juga cocok di semua kondisi: Total = Terkirim + Belum Terkirim; Terkirim = POD Balik + Bukan POD Balik; POD Balik = Sudah + Belum; Sudah = M+0..>M+2; Belum = 4 status umur = 7 rentang umur = 4 status POD = jumlah per customer = jumlah per cabang utama (peta + belum di peta); KPI Belum Balik = semuanya.
- **Diperjelas**: "Belum di peta: 36" dulu tidak tersambung ke "Cabang utama belum ditentukan: 34" di daftar teratas. Tooltip kini merinci: 34 cabang utama belum ditentukan · 2 tanpa koordinat (DRI).
- **Sengaja terpisah** (sudah berlabel "tidak terpengaruh filter periode"): blok 2.3 target M+0/M+1/M+2 memakai seluruh riwayat per bulan kirim, sehingga M+2 (7.057 AWB) bisa lebih besar dari total kiriman periode (5.985).
- E2E kini mengambil sampel 36 angka yang bisa diklik di 3 kondisi filter dan mencocokkannya dengan judul daftar AWB.

## v54 — tinjauan mode presentasi (14 Des 2026)
- **Judul vs keterangan** dibedakan tiga lapis tanpa warna baru: ukuran (judul bagian 26px / sub-judul 19px vs keterangan 14,5px), tebal (750 vs 400), warna (`--ink` vs `--muted`, kontras AA). Keterangan bagian dipisah dari judul dengan garis tipis.
- Tombol **Excel** disembunyikan saat presentasi (bukan untuk layar proyektor); tetap ada di dasbor.
- Peta: panel cabang utama dilebarkan 270 → 320px agar nama cabang tidak terpotong.
- Catatan: slide 2 (Kondisi POD) dan 3 (Alur POD) lebih tinggi dari layar 1440×900 — bagian bawah perlu di-scroll.

## v53 — KPI 4 = "Melewati SLA (total)" (14 Des 2026)
- Angka umur > SLA (KPI 4, statistik modal, aturan) bernama **Melewati SLA (total)**; penanda tabel & filter = "Melewati SLA". "Lewat SLA" kini hanya status umur 6–9 HK (SLA 6). Satu nama = satu arti lagi.

## v52 — keputusan nama (14 Des 2026)
- **PODR = Proof of Delivery Receive**, **PODS = Proof of Delivery Send** (dikonfirmasi pemilik produk). Tampil di linimasa detail AWB, status, Excel; `config/pod.php` → `checkpoints`.
- Status umur ke-3 (6–9 HK untuk SLA 6) kembali bernama **Lewat SLA** atas keputusan pemilik produk (menggantikan "Jatuh tempo" v41). Catatan: angka "Lewat SLA" di KPI 4 / modal (umur > SLA, termasuk Kritis) memakai nama yang sama — lihat pertanyaan terbuka.
- Daftar resmi cabang utama: menyusul; pemetaan sementara (49 cabang) tetap.

## v51 — tinjauan ekspor Excel (14 Des 2026)
- **Bug**: baris "Bukan POD Balik" di sheet Summary (Unduh semua) dan Overview (1 Kondisi POD) berisi 1.442 = Bukan POD Balik 1.105 + **Belum Terkirim 337**. Kini terpisah: Terkirim, Belum Terkirim, Bukan POD Balik, POD Balik … Kritis — sama dengan pohon alur.
- **% POD Balik** di Summary dulu dihitung dari total kiriman (75,9%), sedangkan pohon alur memakai Terkirim (80,4%). Kini sama (80,4%). Setiap baris % punya kolom **"% dari"** yang menyebut penyebutnya.
- Sheet AWB di "Unduh semua" dan "Detail AWB" di ekspor kelompok 1 kini berisi **semua AWB** dalam filter (dulu hanya yang wajib POD balik → total, Belum Terkirim, Bukan POD Balik tidak bisa direproduksi).
- "Rata² HK" diganti **Rata-rata lama kembali (HK)**, 1 desimal. Blok target M+0/M+1/M+2 diberi keterangan "tidak terpengaruh filter periode" (seperti di layar).
- Ekspor dari modal: sheet Summary kini memuat **angka yang tampil di modal** (porsi, Rp, rata-rata umur, Kritis, dst.).
- Detail AWB: kolom baru **Umur dihitung dari** per baris (POS untuk Belum Terkirim, selain itu sesuai pilihan) — sebelumnya umur Belum Terkirim tampak dihitung dari Delivered.

## v50 — tinjauan detail AWB (14 Des 2026)
- Baris **Status** hanya tampil bila berbeda dari **Posisi di alur** (AWB Belum Terkirim / Bukan POD Balik dulu menampilkan nama yang sama dua kali).
- AWB **Bukan POD Balik**: baris "Umur –" diganti **Lama kirim** (hari kalender POS → diterima); SLA customer tidak ditampilkan karena POD tidak wajib kembali.
- Konteks "n POD belum balik (Rp)" di Customer & Cabang utama dan tanda "Tertahan" di Nilai hanya untuk AWB yang **belum balik** (dulu juga muncul di AWB sudah balik / bukan POD balik / belum terkirim, dan hitungannya ikut memasukkan AWB belum terkirim).
- Cabang utama yang belum ditentukan tidak lagi tertulis dobel ("cabang utama Cabang utama belum ditentukan").
- Checkpoint PODR/PODS: teks "(definisi menyusul)" tidak lagi tampil ke pengguna; keterangan = "Checkpoint" sampai definisi resmi diterima (pertanyaan terbuka tetap di spesifikasi).

## v49 — tinjauan modal "Belum Terkirim" (14 Des 2026)
- **Bug**: "Rata-rata umur – HK" padahal setiap baris punya umur sejak POS (hingga 76 HK). Penyebab: statistik hanya menghitung POD belum balik. Kini **Rata-rata umur sejak POS** (22 HK) + "terlama: 76 HK".
- Statistik ke-4 = **Wajib POD balik · tidak** (274 · 63, dengan Rp) — keterangan modal menyebut keduanya, sekarang terlihat berapa yang nanti menambah beban POD balik.
- Tabel: kolom Status (selalu "Belum Terkirim") dan Delivered (selalu "–") disembunyikan bila semua baris belum terkirim.

## v48 — tinjauan modal "Bukan POD Balik" (14 Des 2026)
- Statistik "Rata-rata umur – HK" (selalu kosong: kiriman ini tidak punya umur POD) diganti **Rata-rata lama kirim** (hari kalender POS → diterima).
- Tabel: kolom **Status** (selalu "Bukan POD Balik") dan **Umur HK** (selalu "–") disembunyikan bila semua baris bukan POD balik; urutan awal = **tanggal diterima terbaru** (dulu urut umur yang kosong semua → urutan acak).
- Penyumbang customer: % = **porsi kiriman customer itu yang bukan POD balik** (dulu % dari daftar ini) — membantu memeriksa apakah tanda "tidak perlu POD balik" wajar per customer. Tanpa ambang angka baru (aturan bisnis tetap hanya di `config/pod.php`).

## v47 — kolom "Lama kembali" di modal Sudah Balik (14 Des 2026)
- Di modal Sudah Balik & rinciannya, header kolom umur = **Lama kembali HK** (EN "Time to return WD"), tooltip: hari kerja dari tanggal "Umur dihitung dari" sampai POD kembali; "terlambat n HK" = hari lewat SLA. Modal lain tetap "Umur HK". Header boleh dua baris agar tabel tidak melebar. Ekspor Excel tetap satu kolom "Umur HK" (berlaku untuk semua baris).

## v46 — tinjauan modal "Sudah Balik" (14 Des 2026)
- Statistik ke-4 (Intracity · Domestik) diganti **Tingkat tepat waktu 56,4%** + "2.230 dari 3.956 sudah balik" + ✓/! terhadap target 80% (sama dengan KPI). Pola sama dengan modal Belum Balik (Kritis vs batas).
- **Tren tepat waktu per minggu** (v42: batang biru, ✓/!, minggu sementara diarsir) kini tampil di semua modal Sudah Balik & rinciannya (Balik di M+0…>M+2), bukan hanya saat saringan Tepat waktu aktif. Disembunyikan saat saringan Terlambat.
- **Penyumbang** = cabang utama & customer dengan **tingkat tepat waktu terendah** (min. 10 POD balik), seperti modal Tepat waktu — dulu urut volume.

## v45 — penyumbang Belum Balik diurut menurut Kritis (14 Des 2026)
- Di modal Belum Balik (dan rinciannya), "Penyumbang terbesar" = **Cabang utama · kritis terbanyak**, **Customer · kritis terbanyak**, **Status · kritis terbanyak**. Angka (warna `--sev-ungu`) = jumlah AWB Kritis; % = porsi Kritis dari POD belum balik di baris itu; Rp = nilai yang Kritis. Urut: jumlah Kritis turun, lalu porsi. Baris tanpa Kritis tidak tampil.
- Klik baris = daftar AWB **Kritis** baris itu (saringan cabang/customer/status + status umur Kritis) — langsung daftar yang perlu dieskalasi.
- Satu catatan kecil di bawah daftar menjelaskan arti angka & %. Bila saringan status umur sudah aktif, daftar kembali ke urutan jumlah biasa.

## v44 — tinjauan modal "Belum Balik" (14 Des 2026)
- **Angka Kritis di modal**: statistik ke-4 (Intracity · Domestik) diganti **Kritis 31,7%** (warna `--sev-ungu`) + "186 AWB · Rp 10 jt dari 587 belum balik" + tanda ! "16,7 poin di atas batas 15%" / ✓. Sama dengan angka di kotak KPI Belum Balik — dulu modal tidak menyebut batasnya sama sekali. Berlaku untuk Belum Balik dan rinciannya (Masih di Pelanggan, PODC, Redoc, Upload); penyebut tanpa saringan status umur.
- **"Lewat SLA: 247"** diberi tooltip: = Kritis + Jatuh tempo, kecuali AWB yang tepat di hari SLA (data contoh 29) — sebelumnya pembaca bingung kenapa 247 ≠ 90 + 186.
- **Tabel**: kolom "Kembali" disembunyikan bila tidak ada satu pun baris yang sudah kembali (selalu "–" di modal ini). Kolom Status menulis **sejak kapan** status itu (mis. "PODC · sejak 02 Okt 26") — siapa yang perlu ditagih & sudah berapa lama tertahan terbaca tanpa membuka detail AWB.
- Intracity · Domestik tetap tersedia lewat saringan Scope dan di modal lain.

## v43 — selisih KPI Tepat waktu dibanding periode lalu pada umur yang sama (14 Des 2026)
- **Masalah**: "▲ 4,5 pts" membandingkan periode berjalan (masih ada 340 POD belum balik dalam SLA + 247 sudah lewat SLA; keterlambatannya belum tercatat) dengan periode lalu yang sudah tuntas (51,9%). Akibatnya angka selalu tampak membaik, padahal tidak.
- **Sekarang**: periode lalu dilihat **per tanggal yang sama mundur satu panjang periode** (hari ini − 90 hari): hanya POD yang sudah balik pada tanggal itu yang dihitung. Data contoh 90 hari: 56,4% vs 56,5% → **stabil**, bukan ▲ 4,5. Periode 30/60/120 hari: ▼ 1,4 / ▲ 1,0 / ▼ 4,2 poin.
- Selisih < 0,5 poin = "stabil". Satuan ikut bahasa (poin/pts). Ditambah keterangan "vs periode lalu" dan tooltip yang menyebut periode pembanding, tanggal posisi, angka pembanding, serta alasannya.
- Untuk backend: rumus = tepat waktu ÷ sudah balik, dengan baris POS di periode sebelumnya **dan** tanggal kembali ≤ (hari ini − panjang periode). Butuh kolom tanggal kembali (sudah ada: tanggal arsip/kembali).

## v42 — tinjauan modal "Tepat waktu" (14 Des 2026)
- **Warna tren mingguan**: batang = `--data-ret` (warna "sudah balik / tepat waktu", sama dengan sparkline KPI & batang target). Dulu hijau = tercapai & berongga = di bawah target, padahal tepat di bawahnya berongga = kategori "Terlambat" (satu tampilan, dua arti). Status kini dari tanda ✓ (`--success`) / ! di atas tiap batang + garis target; legenda di bawah grafik. Segmen "Tepat waktu" di batang sebaran modal juga `--data-ret` (hijau hanya = target tercapai).
- **Minggu sementara**: minggu yang masih punya POD belum balik dan belum lewat SLA ditandai **arsir** + label "sementara" dan tanpa ✓/!. Alasannya, minggu terbaru hanya berisi POD yang cepat balik (contoh data: 07 Des 15/15 = 100% padahal 244 POD belum balik), jadi angkanya terlihat bagus padahal belum final. Hal yang sama dipudarkan di sparkline KPI Tepat waktu.
- **Angka utama** di modal tepat waktu/terlambat = **Tingkat tepat waktu** (tepat waktu ÷ sudah balik, sama dengan kotak KPI) + "n dari m sudah balik" + selisih ke target. Dulu tertulis "Porsi 49,1% dari POD Balik" (penyebut termasuk yang belum balik), jadi tidak cocok dengan KPI 56,4%. Nilai (Rp) juga dibandingkan dengan nilai yang sudah balik.
- **Judul & keterangan** menyebut "Tepat waktu"/"Terlambat" dan definisinya (umur saat kembali ≤ SLA; target ≥ 80%).
- **Penyumbang** di mode ini = cabang utama & customer dengan **tingkat tepat waktu terendah** (min. 10 POD balik), bukan yang terbanyak (yang hanya mencerminkan volume).
- Chip "Rincian" berisi 0 AWB disembunyikan (mis. "Balik di M+2 (0 · Rp 0)"). Kolom teks tabel modal boleh turun baris (sebelumnya tabel bisa melebar 7 px di 1440).

## v41 — 3.1 kolom akhir rapi & terhubung · tinjauan modal (14 Des 2026)
- **3.1 diagram alir, kolom terakhir**: dua kelompok berjudul kecil ("SUDAH BALIK · KAPAN", "BELUM BALIK · STATUS UMUR") dengan jarak antarkelompok. Node kecil diberi tinggi minimum 20 px; pita **melebar** dari lebarnya di sumber (∝ AWB) ke tinggi node, sehingga setiap label tepat di tengah node & ujung pitanya (dulu label terdorong ke bawah node 2–6 px dan tidak jelas milik pita mana). Ruang label 262 px — tidak ada teks terpotong.
- **Nama**: status umur ke-3 = **Jatuh tempo** (hari SLA s/d 3 HK sesudahnya). "Lewat SLA" kini hanya berarti *umur > SLA* (angka di modal "Lewat SLA: 247" & penanda di tabel) — dulu dua hal berbeda bernama sama.
- **Modal daftar AWB**: penanda "Lewat SLA" di tabel & angka "Lewat SLA" di statistik tidak lagi berwarna merah (merah = status umur Jatuh tempo); judul modal tidak pecah kolom di HP (jumlah & Rp tidak terputus).
- **Detail AWB**: bug sejak v22 — kunci teks `a.pos` ganda membuat baris pertama Ringkasan menampilkan template mentah "Sudah {a} HK sejak POS (SLA {s} HK) → {r}." dan status dobel. Kini baris 1 "Posisi di alur" = kelompok (mis. Belum Balik), baris 2 "Status" = status POD (mis. PODC). Ditambah tes "tanpa kunci i18n ganda".

