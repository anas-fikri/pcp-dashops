"""Tetapkan CABANG UTAMA untuk setiap kode cabang tujuan (untuk ringkasan peta).

Pakai (setelah build_branch_master.py dan build_geo.py):
    python3 -I prototype/tools/build_main_branch.py [coverage_area.xlsx]

Aturan (v29, SEMENTARA sampai daftar resmi diterima):
- Cabang utama = kode cabang yang MAYORITAS area kecamatannya ber-Office_Type "Cabang" di master coverage
  (49 kode pada coverage_area_20260123.xlsx). Induknya diri sendiri. Tanda `mk: 1` disimpan di master,
  jadi xlsx hanya perlu diberikan sekali; tanpa xlsx dipakai tanda yang sudah ada.
- DAFTAR RESMI diutamakan: prototype/data/cabang-utama.csv dengan kolom `kode_cabang,kode_cabang_utama`
  (dibuat oleh import_cabang_utama.py dari master grup origin). Bila ada, SEMUA kode_cabang_utama di daftar itu
  menjadi cabang utama (menggantikan aturan mayoritas "Cabang" di atas).
- Tanpa daftar resmi: cabang utama TERDEKAT (jarak garis lurus antar titik kabupaten) di region yang sama;
  bila region itu tidak punya cabang utama, terdekat di semua region. Ditandai `usulan`.
- Tanpa koordinat dan tanpa daftar resmi: `?` (belum ditentukan).

Hasil:
- field `m` (kode cabang utama) dan `ms` (resmi | sendiri | usulan | belum) di prototype/data/branch-master.json
- master ditanam ulang ke prototype/pod-dashboard.html
- prototype/data/cabang-utama-usulan.csv: daftar lengkap untuk direvisi tim (isi kolom kode_cabang_utama_resmi,
  lalu simpan sebagai cabang-utama.csv dengan dua kolom pertama kode_cabang & kode_cabang_utama).
"""
import collections
import csv
import json
import math
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
MASTER = ROOT / "data" / "branch-master.json"
OFFICIAL = ROOT / "data" / "cabang-utama.csv"
TEMPLATE = ROOT / "data" / "cabang-utama-usulan.csv"
HTML = ROOT / "pod-dashboard.html"


def km(a, b):
    (lon1, lat1), (lon2, lat2) = a, b
    p1, p2, dl, dp = map(math.radians, (lat1, lat2, lon2 - lon1, lat2 - lat1))
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 6371 * 2 * math.asin(math.sqrt(h))


def majority_cabang(xlsx):
    import openpyxl  # hanya dibutuhkan bila xlsx diberikan
    off = collections.defaultdict(collections.Counter)
    ws = openpyxl.load_workbook(xlsx, read_only=True)["Data"]
    rows = ws.iter_rows(values_only=True)
    head = next(rows)
    ci, oi = head.index("CityCode"), head.index("Office_Type")
    for row in rows:
        cc = row[ci]
        if cc and len(cc) == 10:   # baris kecamatan saja (lihat build_branch_master.py)
            off[cc[:3]][(row[oi] or "").strip().title()] += 1
    return {k for k, c in off.items() if c.most_common(1)[0][0] == "Cabang"}


def main():
    master = json.loads(MASTER.read_text())
    by = {b["c"]: b for b in master}
    if len(sys.argv) > 1:
        keep = majority_cabang(sys.argv[1])
        for b in master:
            b.pop("mk", None)
            if b["c"] in keep:
                b["mk"] = 1
    official_mains = set()
    if OFFICIAL.exists():   # daftar resmi menentukan SIAPA cabang utama (v56: master grup origin)
        with OFFICIAL.open(newline="", encoding="utf-8-sig") as f:
            official_mains = {(r.get("kode_cabang_utama") or "").strip().upper() for r in csv.DictReader(f)} & set(by)
        with OFFICIAL.open(newline="", encoding="utf-8-sig") as f:
            names = {(r.get("kode_cabang_utama") or "").strip().upper(): (r.get("nama_cabang_utama") or "").strip() for r in csv.DictReader(f)}
        for b in master:
            b.pop("mk", None)
            if b["c"] in official_mains:
                b["mk"] = 1
                if names.get(b["c"]):
                    b.setdefault("n0", b["n"])          # nama asal coverage disimpan
                    b["n"] = names[b["c"]]              # nama cabang utama resmi
    mains = [b for b in master if b.get("mk")]
    if not mains:
        sys.exit("Belum ada tanda cabang utama (mk): jalankan sekali dengan path coverage_area.xlsx")
    main_codes = {b["c"] for b in mains}

    official = {}
    if OFFICIAL.exists():
        with OFFICIAL.open(newline="", encoding="utf-8-sig") as f:
            for row in csv.DictReader(f):
                c, m = (row.get("kode_cabang") or "").strip().upper(), (row.get("kode_cabang_utama") or "").strip().upper()
                if c in by and m in main_codes:
                    official[c] = m
                elif c:
                    print(f"  abaikan baris resmi {c} -> {m}: kode tidak dikenal atau bukan cabang utama")

    dist = {}
    for b in master:
        c = b["c"]
        if c in official:
            b["m"], b["ms"] = official[c], "resmi"
        elif c in main_codes:
            b["m"], b["ms"] = c, "sendiri"
        elif b.get("ll"):
            cand = [m for m in mains if m.get("ll") and m["r"] == b["r"]] or [m for m in mains if m.get("ll")]
            best = min(cand, key=lambda m: km(b["ll"], m["ll"]))
            b["m"], b["ms"] = best["c"], "usulan"
            dist[c] = round(km(b["ll"], best["ll"]))
        else:
            b["m"], b["ms"] = "?", "belum"

    MASTER.write_text("[\n" + ",\n".join(json.dumps(m, ensure_ascii=False) for m in master) + "\n]\n")   # format sama dgn build_geo.py
    lvl = lambda b: "utama" if b.get("mk") else "anggota"
    with TEMPLATE.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["kode_cabang", "nama_cabang", "region", "jenis", "kode_cabang_utama_usulan", "nama_cabang_utama_usulan", "cara", "jarak_km", "kode_cabang_utama_resmi"])
        for b in sorted(master, key=lambda x: (x["r"], x["m"], x["c"])):
            m = by.get(b["m"])
            w.writerow([b["c"], b["n"], b["r"], lvl(b), b["m"], m["n"] if m else "", b["ms"], dist.get(b["c"], ""), official.get(b["c"], "")])

    comp = json.dumps(master, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    html = HTML.read_text()
    html, n = re.subn(r"/\*BRANCH_MASTER_START\*/.*?/\*BRANCH_MASTER_END\*/", lambda _: f"/*BRANCH_MASTER_START*/{comp}/*BRANCH_MASTER_END*/", html, flags=re.S)
    if n != 1:
        sys.exit("Penanda BRANCH_MASTER tidak ditemukan di pod-dashboard.html")
    HTML.write_text(html)
    cnt = collections.Counter(b["ms"] for b in master)
    kids = collections.Counter(b["m"] for b in master)
    print(f"cabang utama: {len(mains)} · penetapan: {dict(cnt)} · daftar resmi: {'ada' if OFFICIAL.exists() else 'belum ada'}")
    print("anggota terbanyak:", kids.most_common(6))
    if dist:
        d = sorted(dist.values())
        print(f"jarak usulan ke cabang utama: median {d[len(d) // 2]} km, maks {d[-1]} km")


if __name__ == "__main__":
    main()
