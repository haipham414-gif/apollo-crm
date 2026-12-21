#!/usr/bin/env python3
"""Tạo mã nguồn dashboard cho một vùng mới từ mẫu dashboard Apollo Miền Bắc.

Mọi chỗ đổi đều được kiểm đếm: mẫu khác đi (ai đó sửa mã) thì script dừng và báo,
không đổi bừa.

Ví dụ:
    python3 make_region.py --region "Miền Nam" --short MN --out /tmp/mn/dashboard.html
    python3 make_region.py --region "Miền Nam" --short MN \
        --dsmt-total "Miền Nam" --dsmt-detail "Chi tiết MN" \
        --aliases aliases.json --out dashboard-mn/src/dashboard.html

aliases.json (gộp tên đại lý ở tab So sánh năm), ví dụ:
    [{"id":"abc","name":"Tên chính (Tên cũ)","qt":["QT00001"],"kw":["dailytencu","tenchinh"]},
     {"id":"xyz","name":"Đại lý chuyển vùng","qt":["QT00002"],"kw":["dailyxyz"],"out":"Chuyển vùng khác quản lý"}]
  - qt: mã khách QT; kw: chuỗi nằm trong tên khách đã bỏ dấu, viết liền, chữ thường.
  - out: có thì đại lý bị loại khỏi so sánh (có nút tính lại).
"""
import argparse
import json
import pathlib
import re
import sys
import unicodedata

HERE = pathlib.Path(__file__).resolve().parent
TEMPLATE = HERE.parent / "assets" / "template" / "dashboard.html"


def key(s):
    """Giống hàm key() trong dashboard: bỏ dấu, bỏ ký tự đặc biệt, chữ thường."""
    s = unicodedata.normalize("NFD", str(s or "").lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn").replace("đ", "d")
    return re.sub(r"[^a-z0-9]", "", s)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--region", required=True, help='Tên vùng hiển thị, ví dụ "Miền Nam"')
    ap.add_argument("--short", required=True, help="Mã ngắn của vùng, ví dụ MN")
    ap.add_argument("--reg-value", help="Giá trị cột 'Tên nhóm khách hàng 1' của vùng (mặc định = --region)")
    ap.add_argument("--dsmt-total", help="Tên sheet tổng trong file DSMT (mặc định = --region)")
    ap.add_argument("--dsmt-detail", help='Tên sheet chi tiết trong file DSMT (mặc định "Chi tiết <short>")')
    ap.add_argument("--file-tag", help="Chữ phải có trong tên file trên Drive (mặc định = --short)")
    ap.add_argument("--no-file-tag", action="store_true", help="Không lọc tên file (chỉ dùng khi Drive chỉ có file của vùng này)")
    ap.add_argument("--aliases", help="File JSON danh sách gộp tên đại lý (mặc định: để trống)")
    ap.add_argument("--src", default=str(TEMPLATE), help="File mẫu (mặc định: mẫu Miền Bắc kèm skill)")
    ap.add_argument("--out", required=True, help="Nơi ghi mã nguồn vùng mới")
    a = ap.parse_args()

    region, short = a.region.strip(), a.short.strip()
    reg_value = (a.reg_value or region).strip()
    total_name = (a.dsmt_total or region).strip()
    detail_name = (a.dsmt_detail or f"Chi tiết {short}").strip()
    tag = (a.file_tag or short).strip()
    if not re.fullmatch(r"[A-Za-z0-9]+", short):
        sys.exit("--short chỉ gồm chữ không dấu và số, ví dụ MN")
    if not re.fullmatch(r"[A-Za-z0-9]+", tag):
        sys.exit("--file-tag chỉ gồm chữ không dấu và số")

    aliases = []
    if a.aliases:
        aliases = json.loads(pathlib.Path(a.aliases).read_text(encoding="utf-8"))
        for x in aliases:
            assert {"id", "name", "qt", "kw"} <= set(x), f"Thiếu trường trong {x}"
            x["qt"] = [str(q).upper() for q in x["qt"]]
            x["kw"] = [key(w) for w in x["kw"]]

    s = pathlib.Path(a.src).read_text(encoding="utf-8")
    log = []

    def rep(old, new, n=1, what=""):
        nonlocal s
        c = s.count(old)
        if c != n:
            sys.exit(f"Mẫu đã khác: '{old[:60]}' xuất hiện {c} lần (cần {n}). Việc: {what}. Kiểm tra lại mẫu trước khi chạy.")
        s = s.replace(old, new)
        log.append(f"{what}: {n} chỗ")

    # 1. Lọc dòng theo vùng (cột Tên nhóm khách hàng 1)
    rep("if(reg&&!reg.includes('mienbac'))continue;", f"if(reg&&!reg.includes('{key(reg_value)}'))continue;", 1, "lọc vùng")
    # 2-3. Nhận diện file DSMT và chọn sheet
    rep("k.includes('chitietmb')", f"k.includes('{key(detail_name)}')", 1, "nhận diện DSMT (sheet chi tiết)")
    rep("names.some(k=>k.includes('mienbac'))", f"names.some(k=>k.includes('{key(total_name)}'))", 1, "nhận diện DSMT (sheet tổng)")
    rep("sh.find(s=>s.k.includes('mienbac'))", f"sh.find(s=>s.k.includes('{key(total_name)}'))", 1, "chọn sheet tổng DSMT")
    # 4. Chỉ lấy file Drive của vùng
    if not a.no_file_tag:
        rk = key(region)
        rtag = ("const RTAG=t=>{t=String(t||'');return /(^|[^A-Za-z0-9])" + tag +
                "([^A-Za-z0-9]|$)/.test(t)||key(t).includes('" + rk + "')};\n  ")
        rep("const r1=await call('search_files'", rtag + "const r1=await call('search_files'", 1, "hàm lọc tên file")
        rep("&&!/team|khác|khac/i.test(f.title||''));", "&&!/team|khác|khac/i.test(f.title||'')&&RTAG(f.title));", 1, "lọc file BẢNG KÊ")
        rep("if(!/^~\\$/.test(f.title||'')&&/^doanhso20\\d\\d/.test(key(f.title||''))",
            "if(!/^~\\$/.test(f.title||'')&&RTAG(f.title)&&/^doanhso20\\d\\d/.test(key(f.title||''))", 1, "lọc file Doanh Số năm cũ")
        rep("if(/^~\\$/.test(f.title||'')||(f.fileSize&&+f.fileSize<2000))continue;",
            "if(/^~\\$/.test(f.title||'')||!RTAG(f.title)||(f.fileSize&&+f.fileSize<2000))continue;", 1, "lọc file DSMT")
    # 5. Kho lưu trong trình duyệt riêng
    rep("indexedDB.open('apollo-mb-dash'", f"indexedDB.open('apollo-{short.lower()}-dash'", 1, "tên kho IndexedDB")
    # 6. Chữ trên giao diện
    rep("Apollo MB", f"Apollo {short}", 3, "tên Apollo MB")
    rep(">MB<", f">{short}<", 1, "ô viết tắt")
    rep("'MB'", f"'{short}'", 2, "viết tắt mặc định")
    rep("Chi tiết MB", detail_name, 3, "tên sheet chi tiết trong ghi chú")
    rep("sheet Miền Bắc", f"sheet {total_name}", 1, "tên sheet tổng trong hướng dẫn")
    rep("Miền Bắc", region, 16, "chữ Miền Bắc")
    # 7. Danh sách gộp tên đại lý
    i = s.find("const SSAL=[")
    j = s.find("];", i)
    if i < 0 or j < 0 or s.count("const SSAL=[") != 1:
        sys.exit("Không thấy danh sách gộp tên đại lý (const SSAL) trong mẫu.")
    s = s[:i] + "const SSAL=" + json.dumps(aliases, ensure_ascii=False) + ";" + s[j + 2:]
    log.append(f"danh sách gộp tên đại lý: {len(aliases)} mục")

    # Kiểm tra cuối: không còn dấu vết Miền Bắc
    if key(region) != "mienbac":
        left = [w for w in ("mienbac", "Miền Bắc", "chitietmb", "apollo-mb-dash", "Apollo MB") if w in s]
        if left:
            sys.exit(f"Còn sót chữ của Miền Bắc: {left}")

    out = pathlib.Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(s, encoding="utf-8")
    print(f"Đã ghi {out}")
    for x in log:
        print("  -", x)
    print(f"  Vùng: {region} ({short}) · lọc cột Tên nhóm khách hàng 1 chứa '{reg_value}'")
    print(f"  DSMT: sheet tổng '{total_name}', sheet chi tiết '{detail_name}'")
    print("  Tên file Drive: " + ("không lọc" if a.no_file_tag else f"phải có '{tag}' hoặc '{region}'"))


if __name__ == "__main__":
    main()
