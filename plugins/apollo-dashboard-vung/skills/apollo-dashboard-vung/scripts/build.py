#!/usr/bin/env python3
"""Ghép mã nguồn dashboard với thư viện đọc Excel SheetJS thành 1 file HTML độc lập.

    python3 build.py <mã-nguồn.html> <file-kết-quả.html>

Thư viện lấy từ ../assets/vendor/xlsx.mini.min.js (SheetJS 0.18.5, Apache-2.0).
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
LIB = HERE.parent / "assets" / "vendor" / "xlsx.mini.min.js"

if len(sys.argv) != 3:
    sys.exit(__doc__)
src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
html = src.read_text(encoding="utf-8")
lib = LIB.read_text(encoding="utf-8")
# Tránh chuỗi làm trình duyệt hiểu nhầm là thẻ HTML khi nhúng inline.
lib = lib.replace("<!--", "<\\!--").replace("</script", "<\\/script")
assert html.count("/*__SHEETJS__*/") == 1, "Không thấy chỗ nhúng /*__SHEETJS__*/ trong mã nguồn"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(html.replace("/*__SHEETJS__*/", lib), encoding="utf-8")
print(f"Đã ghi {out} ({out.stat().st_size / 1024:.0f} KB)")
