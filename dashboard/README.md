# Dashboard kinh doanh Apollo Silicone Miền Bắc

File dùng: `apollo-mb-dashboard.html` — 1 file HTML độc lập, mở trực tiếp bằng trình duyệt hoặc chạy như artifact trong Claude.

## Nguồn dữ liệu
- **Google Drive** (khi chạy như artifact trong Claude): mỗi lần mở, trang tự tìm
  - file `BẢNG KÊ` sửa gần nhất (bán hàng tháng hiện tại) và file `BẢNG KÊ - FULL` (lịch sử nhiều tháng),
  - các file `DSMT _Tx.yyyy` (target theo tháng, lấy bản sửa gần nhất của mỗi tháng).
- **Số liệu năm cũ**: file tên dạng `Doanh Số 2025.xlsx` trên Drive được tự lấy để so sánh năm (cột `Số thùng QĐ`, `Doanh thu`, `Tên nhân viên bán hàng`, `Tên nhóm khách hàng 2`, `Mã khách QT`).
- **Kéo-thả / chọn file Excel**: dùng khi mở ngoài Claude hoặc khi muốn nạp file khác.
- **Chỉ nạp 1 lần**: khi chạy như artifact, dữ liệu đã nạp được lưu trong kho dữ liệu của artifact (ai được chia sẻ artifact đều xem được; chỉ chủ sở hữu và Editor ghi được). Mỗi lần mở, trang đọc dữ liệu đã lưu rồi kiểm tra Drive, chỉ tải file mới hoặc vừa sửa. Mở ngoài Claude thì dữ liệu lưu trong trình duyệt (IndexedDB).
- **Kỳ xem**: Tháng hoặc Cả năm (lũy kế; % hoàn thành chỉ so trên các tháng có DSMT).

## Các trang
Giao diện theo mẫu ứng dụng "Ngân Sách": menu trái, nền kem, tiêu đề chữ có chân.
- **Tổng quan**: lời chào, tóm tắt, thẻ chỉ số có biểu đồ nhỏ, biểu đồ chính, Cần chú ý, Hoạt động gần đây, cơ cấu nhóm hàng.
- **Kinh doanh**: Theo team · Theo NVKD · Nhóm hàng & cơ cấu · Khách hàng & kênh · So sánh năm (năm nay với năm trước: lũy kế cùng kỳ, cả năm hoặc từng tháng; nhóm hàng, kênh, gốc keo, team/NVKD, khách hàng tăng/giảm/mới/chưa quay lại; nhóm hàng theo kênh (mặc định Đại Lý) kèm số đại lý mua từng nhóm và bảng từng đại lý × nhóm hàng; xuất Excel).
- **Kế hoạch**: Target & thực tế (lưới 12 tháng theo nhóm hàng / team / NVKD) · Báo cáo I–VI (có Xuất Excel).
- **Danh mục**: Khách hàng (danh sách đầy đủ, sắp xếp, xuất Excel) · Nguồn dữ liệu (file đang dùng, làm mới Drive, xoá dữ liệu).
- **Hệ thống**: Hướng dẫn.

## Quy tắc tính
- Thực tế = cột `SLQĐ` (thùng), khu vực Miền Bắc; doanh thu = cột `Doanh thu`.
- 10 nhóm: Apollo, Foam, Foam B1, Bond, Aposil (gồm Aposil Pro), Alusil, Alusil Plus N5, Keo Ép Góc, Sanitary, A68+A79. Fighting = Aposil + Alusil + Alusil Plus N5, không cộng vào tổng.
- Kênh: Đại Lý / Trực Tiếp (gồm Thương Mại Trực Tiếp, Nhôm Kính - Thi Công) / Dự Án.
- Hàng DOW (sheet TTG) hiển thị thẻ riêng.
- So sánh năm: cùng kỳ tính đến cùng ngày/tháng có dữ liệu mới nhất của năm nay; team theo cơ cấu team năm nay (NVKD không còn trong DSMT gom vào Khác); khách hàng giữa hai năm ghép theo `Mã khách QT`; đại lý nhiều tên được gộp: Tất Thành Công = Ngữ Xuyên, Nguyễn Thị Kim Dung = Phương Anh, Tấn Phát = Tân Triện, Phú Vinh Hưng Yên = Ân Tuyết, Phú Nam Phát = Hương Hiển / Phạm Văn Phú; Chung Thuyết (chuyển Miền Nam quản lý) mặc định loại khỏi cả hai năm, có nút tính lại (danh sách gộp nằm ở `SSAL` trong mã nguồn).
- Ngày làm việc Thứ 2–Thứ 7; tuần = ngày 1–7, 8–14, 15–21, 22–hết tháng.

## Sửa và build lại
Mã nguồn dễ đọc nằm ở `src/dashboard.html`. Sau khi sửa, chạy:

```
python3 dashboard/build.py
```

Script nhúng thư viện đọc Excel SheetJS (`vendor/xlsx.mini.min.js`, bản 0.18.5, giấy phép Apache-2.0) vào file kết quả.
