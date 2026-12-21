#!/usr/bin/env python3
"""Đọc thử file Excel bán hàng / target của Apollo để xác nhận cấu trúc trước khi dựng dashboard.

    python3 -I probe_excel.py <file1.xlsx> [file2.xlsx ...]

Với mỗi file in ra:
  - tên các sheet;
  - sheet bán hàng (có cột "Ngày ct"): tên cột, các giá trị của "Tên nhóm khách hàng 1"
    (vùng), "Tên nhóm khách hàng 2" (kênh), "Phân loại" (nhóm hàng), tổng thùng và doanh thu
    theo tháng và theo vùng. Cột "thùng 10 nhóm hàng" tính giống dashboard (bỏ dòng ngoài
    10 nhóm như áo thun, súng keo, #N/A), dùng để đối chiếu với thẻ Thực tế;
  - file target (DSMT): 12 dòng đầu của mỗi sheet và dòng "Tổng cộng".
Chỉ đọc, không sửa file. Cần thư viện openpyxl (pip install openpyxl).
"""
import collections
import datetime as dt
import re
import sys
import unicodedata

import openpyxl


def key(s):
    s = unicodedata.normalize("NFD", str(s or "").lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn").replace("đ", "d")
    return re.sub(r"[^a-z0-9]", "", s)


WANT = {  # cột dashboard dùng -> tên hiển thị
    "kd": "KD", "ngayct": "Ngày ct", "soct": "Số ct", "makhach": "Mã khách", "tenkhach": "Tên khách",
    "makhachqt": "Mã khách QT", "mahang": "Mã hàng", "malo": "Mã lô", "soluong": "Số lượng",
    "slqd": "SLQĐ", "sothungqd": "Số thùng QĐ", "doanhthu": "Doanh thu",
    "tennhanvienbanhang": "Tên nhân viên bán hàng", "tennhomkhachhang1": "Tên nhóm khách hàng 1",
    "tennhomkhachhang2": "Tên nhóm khách hàng 2", "phanloai": "Phân loại",
    "tennhomvattu2": "Tên nhóm vật tư 2", "tennhomvattu3": "Tên nhóm vật tư 3",
}


def num(v):
    if isinstance(v, (int, float)):
        return float(v)
    try:
        return float(str(v).replace(",", ""))
    except (TypeError, ValueError):
        return 0.0


# Xếp nhóm hàng giống dashboard (PLM, codeGroup, plGroup trong mã nguồn mẫu).
PLM = {"apollo": "Apollo", "foam": "Foam", "foamb1": "Foam B1", "apollobond": "Bond", "bond": "Bond",
       "aposil": "Aposil", "aposilpro": "Aposil", "alusil": "Alusil", "alusilplus": "Alusil Plus N5",
       "alusilplusn5": "Alusil Plus N5", "epgoc": "Keo Ép Góc", "keoepgoc": "Keo Ép Góc",
       "sanitary": "Sanitary", "a68": "A68+A79", "a79": "A68+A79", "a68+a79": "A68+A79"}
CODEG = [(r"^A\d{3}", "Apollo"), (r"^FOAMB1", "Foam B1"), (r"^FOAM", "Foam"), (r"^(ALUPLN5|ALUN5P)", "Alusil Plus N5"),
         (r"^ALUN5", "Alusil"), (r"^(APSPRO|APSPRET|OXIME|AACID|ACRYLIC)", "Aposil"), (r"^AWEA", "A68+A79"),
         (r"^ASANI", "Sanitary"), (r"^ABOND", "Bond"), (r"^ADHESIVE", "Keo Ép Góc")]


def pl_group(pl, code):
    k = key(pl)
    if k in PLM:
        return PLM[k]
    if k and k != "0":
        return None
    c = str(code or "").upper()
    return next((g for pat, g in CODEG if re.match(pat, c)), None)


def pack(g):
    return 12 if g in ("Foam", "Foam B1") else 24 if g == "Keo Ép Góc" else 25


def month_of(v):
    if isinstance(v, dt.datetime) or isinstance(v, dt.date):
        return f"{v.year}-{v.month:02d}"
    if isinstance(v, (int, float)) and 30000 < v < 60000:  # số ngày kiểu Excel
        d = dt.date(1899, 12, 30) + dt.timedelta(days=int(v))
        return f"{d.year}-{d.month:02d}"
    m = re.match(r"(\d{1,2})[/.-](\d{1,2})[/.-](\d{4})", str(v or ""))
    return f"{m.group(3)}-{int(m.group(2)):02d}" if m else None


def sales_sheet(ws):
    rows = ws.iter_rows(values_only=True)
    hdr = None
    for i, r in enumerate(rows):
        ks = [key(c) for c in r]
        if "ngayct" in ks:
            hdr = ks
            names = [str(c).strip() if c is not None else "" for c in r]
            break
        if i > 40:
            return False
    if not hdr:
        return False
    ix = {k: hdr.index(k) for k in WANT if k in hdr}
    print(f"  [Sheet bán hàng] {ws.title}")
    print("    Cột có:", ", ".join(n for n in names if n))
    print("    Cột dashboard cần mà THIẾU:", ", ".join(v for k, v in WANT.items()
          if k not in ix and not (k == "slqd" and "sothungqd" in ix) and not (k == "sothungqd" and "slqd" in ix)) or "không")
    tk = "slqd" if "slqd" in ix else "sothungqd" if "sothungqd" in ix else None
    cnt = {k: collections.Counter() for k in ("tennhomkhachhang1", "tennhomkhachhang2", "phanloai")}
    by = collections.defaultdict(lambda: [0.0, 0.0, 0.0, 0])
    has_pl = "phanloai" in ix
    n = 0
    for r in rows:
        if not r or ix.get("ngayct") is None or r[ix["ngayct"]] is None:
            continue
        n += 1
        for k in cnt:
            if k in ix:
                cnt[k][str(r[ix[k]]).strip() if r[ix[k]] is not None else "(trống)"] += 1
        reg = str(r[ix["tennhomkhachhang1"]]).strip() if "tennhomkhachhang1" in ix and r[ix["tennhomkhachhang1"]] else "(trống)"
        b = by[(month_of(r[ix["ngayct"]]) or "?", reg)]
        t = num(r[ix[tk]]) if tk else 0.0
        b[0] += t
        if has_pl:  # số dashboard dùng: chỉ dòng thuộc 10 nhóm hàng
            g = pl_group(r[ix["phanloai"]], r[ix["mahang"]] if "mahang" in ix else None)
            if g:
                raw = r[ix[tk]] if tk else None
                b[1] += num(raw) if raw is not None else num(r[ix["soluong"]]) / pack(g) if "soluong" in ix else 0.0
        if "doanhthu" in ix:
            b[2] += num(r[ix["doanhthu"]])
        b[3] += 1
    print(f"    Số dòng có ngày: {n}")
    for k, c in cnt.items():
        if c:
            print(f"    {WANT[k]}: " + "; ".join(f"{v} ({m})" for v, m in c.most_common(15)))
    print("    Tổng theo tháng và vùng (thùng mọi dòng | thùng 10 nhóm hàng = số dashboard dùng | doanh thu | số dòng):")
    for (m, reg), (t, tg, d, c) in sorted(by.items()):
        tg_s = f"{tg:,.0f} thùng 10 nhóm" if has_pl else "(sheet không có Phân loại, ví dụ hàng DOW)"
        print(f"      {m} · {reg}: {t:,.0f} thùng | {tg_s} | {d:,.0f} đ | {c} dòng")
    return True


def other_sheet(ws):
    print(f"  [Sheet khác] {ws.title}: 12 dòng đầu")
    tot = None
    for i, r in enumerate(ws.iter_rows(values_only=True)):
        cells = [str(c).strip() for c in r if c not in (None, "")]
        if i < 12 and cells:
            print("    | " + " | ".join(cells[:14]))
        if any(key(c) == "tongcong" for c in r if c is not None):
            tot = cells
    if tot:
        print("    Dòng Tổng cộng: " + " | ".join(tot[:16]))


for p in sys.argv[1:]:
    wb = openpyxl.load_workbook(p, read_only=True, data_only=True)
    print(f"## {p}\n  Sheet: {wb.sheetnames}")
    for ws in wb.worksheets:
        if not sales_sheet(ws):
            other_sheet(ws)
    wb.close()
