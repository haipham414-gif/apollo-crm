# Đối chiếu số và lỗi hay gặp

## Đối chiếu trước khi bàn giao

Lấy số đối chiếu từ `scripts/probe_excel.py` (tổng theo tháng và vùng) hoặc từ Excel của người dùng.

| Kiểm tra | Trên dashboard | So với | Phải |
|---|---|---|---|
| Tổng thùng tháng gần nhất | Tổng quan, kỳ Tháng, thẻ Thực tế | Cột "thùng 10 nhóm hàng" của `probe_excel.py`: tổng `SLQĐ` sheet Apollo của vùng và tháng đó, chỉ các dòng thuộc 10 nhóm hàng | Bằng nhau |
| Doanh thu tháng đó | Thẻ Doanh thu | Tổng `Doanh thu` mọi dòng sheet Apollo | Bằng nhau (làm tròn tỷ) |
| Target tháng | "… của X" dưới thẻ Thực tế | Dòng `Tổng cộng` sheet tổng DSMT | Bằng nhau |
| Team và NVKD | Theo team, Theo NVKD | Danh sách team của vùng | Đủ team; không có "Chưa gán team" lạ |
| Kênh | Khách hàng & kênh | Tổng tháng | 3 kênh cộng lại bằng tổng |
| Năm cũ | So sánh năm | File Doanh Số năm cũ | Năm cũ khác 0, đủ 12 tháng |
| File đang dùng | Nguồn dữ liệu | Danh sách file của vùng | Chỉ có file của vùng, không lẫn vùng khác |

Báo người dùng từng dòng: khớp, hoặc lệch bao nhiêu và vì sao.

## Lỗi hay gặp

| Hiện tượng | Nguyên nhân | Xử lý |
|---|---|---|
| "Không tìm thấy dòng bán hàng <Vùng> trong file…" | `--reg-value` khác chữ trong cột `Tên nhóm khách hàng 1` | Chạy lại `make_region.py` với `--reg-value` đúng |
| Target trống hoặc bằng 0 | Tên sheet DSMT khác `--dsmt-total` / `--dsmt-detail` | Chạy lại với tên sheet thật |
| Không thấy file nào trên Drive | Tên file thiếu mã vùng; chưa kết nối Google Drive; tài khoản không có quyền xem file | Đổi tên file hoặc dùng `--file-tag`; kết nối Drive trong Claude (Settings → Connectors) |
| Lẫn số vùng khác | File vùng khác cũng có mã vùng, hoặc chạy với `--no-file-tag` | Đặt tên file đúng quy tắc |
| Nhiều NVKD "Chưa gán team" | Tên NVKD trong bảng kê khác tên trong DSMT | Thống nhất tên giữa hai file |
| Đại lý hiện là "mới" và "chưa quay lại" cùng lúc | Đại lý đổi tên, khác mã QT | Thêm vào `aliases.json` |
| `make_region.py` báo "Mẫu đã khác" | Mẫu đã được sửa | Cập nhật chuỗi tìm trong script cho khớp mẫu, chạy thử lại |
