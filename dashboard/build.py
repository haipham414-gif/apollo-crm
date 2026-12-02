#!/usr/bin/env python3
"""Ghép dashboard thành 1 file HTML độc lập.

Đọc dashboard/src/dashboard.html, nhúng thư viện SheetJS (xlsx.mini.min.js) vào chỗ
/*__SHEETJS__*/ và ghi ra dashboard/apollo-mb-dashboard.html.

Cách dùng:
    python3 dashboard/build.py [đường-dẫn-tới-xlsx.mini.min.js]

Nếu không truyền đường dẫn, script tìm file dashboard/vendor/xlsx.mini.min.js.
Lấy thư viện: npm pack xlsx@0.18.5 rồi giải nén, file nằm ở package/dist/xlsx.mini.min.js.
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE / "src" / "dashboard.html"
OUT = HERE / "apollo-mb-dashboard.html"
LIB = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "vendor" / "xlsx.mini.min.js"

html = SRC.read_text(encoding="utf-8")
lib = LIB.read_text(encoding="utf-8")
# Tránh chuỗi có thể làm trình duyệt hiểu nhầm là thẻ HTML khi nhúng inline.
lib = lib.replace("<!--", "<\\!--").replace("</script", "<\\/script")
assert html.count("/*__SHEETJS__*/") == 1, "Không thấy chỗ nhúng /*__SHEETJS__*/"
OUT.write_text(html.replace("/*__SHEETJS__*/", lib), encoding="utf-8")
print(f"Đã ghi {OUT} ({OUT.stat().st_size/1024:.0f} KB)")
