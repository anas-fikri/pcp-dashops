"""Ubah master grup origin (xlsx: BranchId, TLC, BranchOriginGroupId, ..., BranchName, CabangUtama, BidSepByCabang)
menjadi daftar resmi prototype/data/cabang-utama.csv untuk build_main_branch.py.

Pakai:
    python3 -I prototype/tools/import_cabang_utama.py moriginidgroup.xlsx
    python3 -I prototype/tools/build_main_branch.py

Aturan:
- kode cabang = TLC; kode cabang utama = 3 huruf pertama BranchOriginGroupId; nama = CabangUtama.
- Semua kode cabang utama yang muncul = daftar cabang utama resmi.
- Satu TLC dengan lebih dari satu cabang utama (beberapa BranchId): TLC yang sendiri cabang utama -> dirinya;
  selain itu mayoritas BranchId; seri -> baris yang BranchName-nya sama dengan nama kota, lalu baris non-Agen/Vendor.
  Setiap kasus ditulis di kolom catatan.
"""
import collections
import csv
import pathlib
import sys

import openpyxl

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "cabang-utama.csv"


def main(path):
    rows = list(openpyxl.load_workbook(path, read_only=True).active.iter_rows(values_only=True))
    head = rows[0]
    data = [dict(zip(head, r)) for r in rows[1:] if r and r[0]]
    by = collections.defaultdict(list)
    names = {}
    for r in data:
        tlc, grp = (r["TLC"] or "").strip().upper(), (r["BranchOriginGroupId"] or "").strip().upper()[:3]
        if len(tlc) == 3 and len(grp) == 3:
            by[tlc].append(r | {"_g": grp})
            names[grp] = (r["CabangUtama"] or "").strip().title()
    mains = {x["_g"] for rs in by.values() for x in rs}
    out = []
    for tlc, rs in sorted(by.items()):
        cnt = collections.Counter(x["_g"] for x in rs)
        note = ""
        if len(cnt) == 1:
            m = next(iter(cnt))
        elif tlc in mains:
            m, note = tlc, f"beberapa grup {dict(cnt)}; kode ini sendiri cabang utama"
        else:
            top = cnt.most_common()
            tied = [g for g, n in top if n == top[0][1]]
            if len(tied) == 1:
                m, note = tied[0], f"beberapa grup {dict(cnt)}; mayoritas BranchId"
            else:
                city = [x["_g"] for x in rs if x["_g"] in tied and (x["BranchName"] or "").strip().upper() == tlc]
                own = [x["_g"] for x in rs if x["_g"] in tied and (x["BidSepByCabang"] or "") not in ("Agen", "Vendor")]
                named = [x["_g"] for x in rs if x["_g"] in tied and (x["BranchName"] or "").strip().upper() in (x["CabangUtama"] or "").upper()]
                m = (city or named or own or tied)[0]
                note = f"beberapa grup {dict(cnt)}; seri, dipilih {m}"
        out.append([tlc, m, names[m], "utama" if tlc == m else "anggota", note])
    with OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["kode_cabang", "kode_cabang_utama", "nama_cabang_utama", "jenis", "catatan"])
        w.writerows(out)
    print(f"{len(out)} kode cabang · {len(mains)} cabang utama · {sum(1 for o in out if o[4])} kode dengan >1 grup -> {OUT}")
    for o in out:
        if o[4]:
            print("  ", o[0], "->", o[1], ":", o[4])


if __name__ == "__main__":
    main(sys.argv[1])
