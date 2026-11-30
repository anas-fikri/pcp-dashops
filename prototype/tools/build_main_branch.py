"""Tetapkan CABANG UTAMA untuk setiap kode cabang tujuan (untuk ringkasan peta).

Pakai (setelah build_branch_master.py dan build_geo.py):
    python3 -I prototype/tools/build_main_branch.py

Aturan:
- Cabang utama = kode cabang yang punya area Tier 1 (kota utama) di master coverage. Induknya diri sendiri.
- DAFTAR RESMI diutamakan: prototype/data/cabang-utama.csv dengan kolom `kode_cabang,kode_cabang_utama`
  (baris lain diabaikan). Kode cabang utama di daftar resmi harus termasuk cabang utama di atas.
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


def main():
    master = json.loads(MASTER.read_text())
    by = {b["c"]: b for b in master}
    mains = [b for b in master if b["a"][0] > 0]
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
    lvl = lambda b: "utama" if b["a"][0] else "lanjutan" if b["a"][1] else "site"
    with TEMPLATE.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["kode_cabang", "nama_cabang", "region", "level_kota", "kode_cabang_utama_usulan", "nama_cabang_utama_usulan", "cara", "jarak_km", "kode_cabang_utama_resmi"])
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
