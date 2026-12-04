# Dashboard kinh doanh Apollo Silicone Miền Bắc

File dùng: `apollo-mb-dashboard.html` — 1 file HTML độc lập, mở trực tiếp bằng trình duyệt hoặc chạy như artifact trong Claude.

## Nguồn dữ liệu
- **Google Drive** (khi chạy như artifact trong Claude): mỗi lần mở, trang tự tìm
  - file `BẢNG KÊ` sửa gần nhất (bán hàng tháng hiện tại) và file `BẢNG KÊ - FULL` (lịch sử nhiều tháng),
  - các file `DSMT _Tx.yyyy` (target theo tháng, lấy bản sửa gần nhất của mỗi tháng).
- **Kéo-thả / chọn file Excel**: dùng khi mở ngoài Claude hoặc khi muốn nạp file khác.
- **Chỉ nạp 1 lần**: khi chạy như artifact, dữ liệu đã nạp được lưu trong kho dữ liệu của artifact (ai được chia sẻ artifact đều xem được; chỉ chủ sở hữu và Editor ghi được). Mỗi lần mở, trang đọc dữ liệu đã lưu rồi kiểm tra Drive, chỉ tải file mới hoặc vừa sửa. Mở ngoài Claude thì dữ liệu lưu trong trình duyệt (IndexedDB).
- **Kỳ xem**: Tháng hoặc Cả năm (lũy kế; % hoàn thành chỉ so trên các tháng có DSMT).

## Các trang
Giao diện theo mẫu ứng dụng "Ngân Sách": menu trái, nền kem, tiêu đề chữ có chân.
- **Tổng quan**: lời chào, tóm tắt, thẻ chỉ số có biểu đồ nhỏ, biểu đồ chính, Cần chú ý, Hoạt động gần đây, cơ cấu nhóm hàng.
- **Kinh doanh**: Theo team · Theo NVKD · Nhóm hàng & cơ cấu · Khách hàng & kênh.
- **Kế hoạch**: Target & thực tế (lưới 12 tháng theo nhóm hàng / team / NVKD) · Báo cáo I–VI (có Xuất Excel).
- **Danh mục**: Khách hàng (danh sách đầy đủ, sắp xếp, xuất Excel) · Nguồn dữ liệu (file đang dùng, làm mới Drive, xoá dữ liệu).
- **Hệ thống**: Hướng dẫn.

## Quy tắc tính
- Thực tế = cột `SLQĐ` (thùng), khu vực Miền Bắc; doanh thu = cột `Doanh thu`.
- 10 nhóm: Apollo, Foam, Foam B1, Bond, Aposil (gồm Aposil Pro), Alusil, Alusil Plus N5, Keo Ép Góc, Sanitary, A68+A79. Fighting = Aposil + Alusil + Alusil Plus N5, không cộng vào tổng.
- Kênh: Đại Lý / Trực Tiếp (gồm Thương Mại Trực Tiếp, Nhôm Kính - Thi Công) / Dự Án.
- Hàng DOW (sheet TTG) hiển thị thẻ riêng.
- Ngày làm việc Thứ 2–Thứ 7; tuần = ngày 1–7, 8–14, 15–21, 22–hết tháng.

## Sửa và build lại
Mã nguồn dễ đọc nằm ở `src/dashboard.html`. Sau khi sửa, chạy:

```
python3 dashboard/build.py
```

Script nhúng thư viện đọc Excel SheetJS (`vendor/xlsx.mini.min.js`, bản 0.18.5, giấy phép Apache-2.0) vào file kết quả.
