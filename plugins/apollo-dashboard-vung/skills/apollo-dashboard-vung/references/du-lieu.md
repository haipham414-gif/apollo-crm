# Dữ liệu cho dashboard Apollo theo vùng

## File cần có trên Google Drive

| File | Dùng cho | Ví dụ tên (vùng MN) |
|---|---|---|
| Bảng kê tháng hiện tại | Thực tế hằng ngày | `BẢNG KÊ MN - đến 30.11.2026.xlsx` |
| Bảng kê đầy đủ nhiều tháng | Lịch sử | `BẢNG KÊ MN - FULL.xlsx` |
| Target từng tháng (mỗi tháng 1 file) | Target, team, NVKD, target khách | `DSMT _T11.2026 Team MN.xlsx` |
| Doanh số năm trước | Tab So sánh năm | `Doanh Số 2025 MN.xlsx` |

## Quy tắc tên file (dashboard tìm theo tên)

- Bảng kê có chữ `BẢNG KÊ`. Bản đầy đủ có thêm `FULL`. File có chữ `team` hoặc `khác` bị bỏ qua.
- Target có chữ `DSMT` và tháng dạng `_T11.2026`. Mỗi tháng lấy bản sửa gần nhất.
- Năm cũ: tên bắt đầu bằng `Doanh Số 20xx`.
- Mọi file của vùng có **mã vùng** (ví dụ `MN`, đứng riêng, không dính chữ khác) hoặc **tên vùng** (ví dụ `Miền Nam`). Nhờ vậy file các vùng nằm chung một Drive không bị lẫn.
- File tạm của Excel (`~$...`) bị bỏ qua. File DSMT và Doanh Số nhỏ hơn 2 KB cũng bị bỏ qua.

Lưu ý: bản Miền Bắc gốc **không lọc theo mã vùng**. Nếu đặt file vùng khác vào cùng Drive với file Miền Bắc, bản Miền Bắc có thể lấy nhầm bảng kê hoặc DSMT mới hơn. Cần thêm bộ lọc tương tự cho bản Miền Bắc. Hỏi người dùng trước khi sửa.

## Cột bắt buộc

**Bảng kê**: sheet `Apollo` cho hàng Apollo, sheet `TTG` cho hàng DOW.

| Cột | Dùng để |
|---|---|
| `Ngày ct`, `Số ct` | Ngày bán, chứng từ (chống trùng dòng) |
| `KD` | Nhân viên kinh doanh |
| `Mã khách`, `Tên khách`, `Mã khách QT` | Khách hàng. QT dùng ghép khách giữa các năm |
| `Mã hàng`, `Mã lô`, `Số lượng` | Sản phẩm |
| `SLQĐ` | Thùng quy đổi, là số thực tế chính |
| `Doanh thu` | Doanh thu chưa VAT, chưa trừ chiết khấu |
| `Tên nhóm khách hàng 1` | Vùng. Dòng ghi vùng khác bị bỏ, dòng để trống vẫn tính |
| `Tên nhóm khách hàng 2` | Kênh: Đại Lý / Thương Mại Trực Tiếp / Nhôm Kính - Thi Công / Dự Án |
| `Phân loại` | Nhóm hàng |
| `Tên nhóm vật tư 2`, `Tên nhóm vật tư 3` | Cơ cấu gốc keo, dòng sản phẩm |

**DSMT**:
- Sheet tổng của vùng (ở Miền Bắc tên `Miền Bắc`): các dòng NVKD, các dòng team (tên bắt đầu bằng "Team"), dòng `Tổng cộng`. Mỗi cột là target một nhóm hàng.
- Sheet chi tiết (ở Miền Bắc tên `Chi tiết MB`): từng khách, `Phân Loại` (kênh), `NVKD`, `Team`, target từng nhóm hàng.
- NVKD có chữ "Dự án" trong tên được gom vào **Team Dự án**.

**Doanh Số năm cũ** (ở Miền Bắc là sheet `Ban hang`): các cột `Ngày ct`, `Mã hàng`, `Số thùng QĐ`, `Doanh thu`, `Tên nhân viên bán hàng`, `Tên nhóm khách hàng 1`, `Tên nhóm khách hàng 2`, `Mã khách QT`. Nhóm hàng năm cũ được xếp theo mã hàng như năm nay.

## Quy tắc tính (giống Miền Bắc)

- **10 nhóm hàng**: Apollo, Foam, Foam B1, Bond, Aposil (gồm Aposil Pro), Alusil, Alusil Plus N5, Keo Ép Góc, Sanitary, A68+A79.
  - **Fighting** = Aposil + Alusil + Alusil Plus N5. Fighting chỉ hiện riêng, không cộng vào tổng.
- **Kênh**: Đại Lý / Trực Tiếp (gồm Thương Mại Trực Tiếp và Nhôm Kính - Thi Công) / Dự Án.
- **Ngày làm việc** Thứ 2–Thứ 7.
  - Kỳ vọng tới hôm nay = target × ngày làm việc đã qua ÷ tổng ngày làm việc.
  - Tuần: 1–7, 8–14, 15–21, 22–hết tháng.
- **Bất thường**: đạt ≥ 130% hoặc ≤ 60% mức kỳ vọng, chênh tối thiểu 20 thùng.
- **Nhiều file cùng chứa một tháng**: dùng file có ngày dữ liệu mới nhất.
- **So sánh năm**:
  - Cùng kỳ tính đến cùng ngày có dữ liệu mới nhất của năm nay.
  - Team theo cơ cấu năm nay.
  - Ghép khách theo `Mã khách QT`. Dòng không mã thì tìm mã theo tên.
  - Gộp đại lý nhiều tên theo danh sách `aliases.json`.
