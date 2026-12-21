# Tổng quan dự án apollo-crm

Cập nhật: 21/12/2026 · Nhánh đang làm: `claude/apollo-silicone-dashboard-cqxmw4`

Dự án gồm **hai ứng dụng web độc lập**, mỗi cái là một file HTML mở được bằng trình duyệt, không cần cài đặt hay máy chủ riêng:

| | Dashboard kinh doanh Miền Bắc | Apollo CRM Pro v4 |
|---|---|---|
| Dùng để | Xem doanh số so với target, theo team, NVKD, nhóm hàng, kênh, khách hàng; so sánh năm | Đội bán hàng ghi khách hàng, nhật ký làm việc, check-in GPS, xem bản đồ khách |
| File | `dashboard/apollo-mb-dashboard.html` | `Apollo_CRM_Pro_v4 (1).html` |
| Dữ liệu lấy từ | File Excel trên Google Drive (BẢNG KÊ, DSMT, Doanh Số 2025) | Nhập tay trên điện thoại, đồng bộ với Google Sheets |
| Lưu ở đâu | Kho dữ liệu của artifact trong Claude (hoặc trình duyệt nếu mở ngoài Claude) | Bộ nhớ trình duyệt của từng máy (localStorage) |
| Trạng thái | Đang dùng, cập nhật thường xuyên | Bản tải lên ngày 16/03/2026; 21/12/2026 đã bỏ mật khẩu khỏi file |

Hai ứng dụng **chưa nối dữ liệu với nhau**.

---

## Cấu trúc thư mục

```
apollo-crm/
├── TONG-QUAN-DU-AN.md            ← tài liệu này
├── HUONG-DAN-DUNG-DASHBOARD-MIEN-NAM.md ← cách dựng bản Miền Nam từ bản Miền Bắc
├── plugins/apollo-dashboard-vung/ ← skill dựng dashboard cho vùng mới (mẫu + script)
├── Apollo_CRM_Pro_v4 (1).html    ← app CRM cho đội bán hàng (≈100 KB)
└── dashboard/
    ├── README.md                 ← hướng dẫn ngắn cho dashboard
    ├── apollo-mb-dashboard.html  ← file dashboard hoàn chỉnh để dùng (≈450 KB)
    ├── build.py                  ← script ghép file hoàn chỉnh
    ├── src/dashboard.html        ← mã nguồn dễ đọc (sửa ở đây)
    └── vendor/
        ├── xlsx.mini.min.js      ← thư viện đọc Excel SheetJS 0.18.5
        └── SHEETJS-LICENSE       ← giấy phép Apache-2.0 của thư viện
```

---

## Phần 1. Dashboard kinh doanh Apollo Miền Bắc

Bản đang chạy (riêng tư, chỉ chủ sở hữu mở được): https://claude.ai/artifact/5FvxXdYyXgtM8GqZccxRNe

### Nguồn dữ liệu

| Nguồn | Nội dung | Cột chính được dùng |
|---|---|---|
| `BẢNG KÊ` (bản sửa gần nhất) và `BẢNG KÊ - FULL` | Bán hàng tháng hiện tại và lịch sử nhiều tháng | `SLQĐ` (thùng), `Doanh thu`, khu vực Miền Bắc, `Phân loại` (nhóm hàng), `Mã khách QT`; sheet TTG cho hàng DOW |
| `DSMT _Tx.yyyy` | Target từng tháng (lấy bản sửa gần nhất của mỗi tháng) | Sheet Miền Bắc (NVKD, team), sheet Chi tiết MB (team của NVKD, target khách hàng) |
| `Doanh Số 2025.xlsx` | Số liệu năm cũ để so sánh năm | `Số thùng QĐ`, `Doanh thu`, `Tên nhân viên bán hàng`, `Tên nhóm khách hàng 2`, `Mã khách QT` |
| Kéo-thả file Excel | Dùng khi mở ngoài Claude hoặc khi muốn nạp file khác | Như trên |

Khi chạy trong Claude, mỗi lần mở trang sẽ đọc dữ liệu đã lưu, rồi kiểm tra Drive và **chỉ tải file mới hoặc vừa sửa**. Lần đầu tải khoảng 6 file, những lần sau thường không phải tải lại.

### Các trang

Menu trái chia 5 nhóm, giao diện tối điểm nhấn cam (có nút chuyển sang nền sáng):

| Nhóm menu | Trang | Nội dung chính |
|---|---|---|
| — | **Tổng quan** | Lời chào, thẻ chỉ số (sản lượng, Apollo, Foam, Fighting…), biểu đồ chính, bảng team đủ cột nhóm hàng và dòng Tổng Miền Bắc, mục Cần chú ý |
| Kinh doanh | **Theo team** | Thực tế / target / % hoàn thành theo team |
| | **Theo NVKD** | Như trên theo từng nhân viên kinh doanh |
| | **Nhóm hàng & cơ cấu** | Tỷ trọng 10 nhóm hàng, cơ cấu gốc keo (Oxime, Acid, Acrylic), dòng sản phẩm |
| | **Khách hàng & kênh** | Đại Lý / Trực Tiếp / Dự Án, nhóm hàng theo kênh và theo khách |
| | **So sánh năm** | 2026 với 2025: lũy kế cùng kỳ, cả năm hoặc từng tháng; nhóm hàng, kênh, gốc keo, team/NVKD; khách tăng / giảm / mới / chưa quay lại; bảng từng đại lý × nhóm hàng; xuất Excel |
| Kế hoạch | **Target & thực tế** | Lưới 12 tháng theo nhóm hàng / team / NVKD |
| | **Báo cáo I–VI** | I Kết quả theo tháng · II Cơ cấu nhóm hàng · III Kết quả theo team · IV Kết quả theo NVKD · V Khách hàng & kênh · VI Sổ chi tiết bán hàng (đều xuất Excel được) |
| Danh mục | **Khách hàng** | Danh sách đầy đủ, sắp xếp, xuất Excel |
| | **Nguồn dữ liệu** | File đang dùng, làm mới từ Drive, xoá dữ liệu đã lưu |
| Hệ thống | **Hướng dẫn** | Cách cập nhật dữ liệu và cách dashboard tính số |

Ở góc trên có ô tìm kiếm (Ctrl K), chọn kỳ xem **Tháng** hoặc **Cả năm**, và chuông thông báo.

### Quy tắc tính

- **Thực tế** = cột `SLQĐ` (thùng), chỉ khu vực Miền Bắc. **Doanh thu** = cột `Doanh thu` (chưa VAT, chưa trừ chiết khấu), giữ nguyên hàng tặng / mẫu / trả lại như file.
- **10 nhóm hàng**: Apollo, Foam, Foam B1, Bond, Aposil (gồm Aposil Pro), Alusil, Alusil Plus N5, Keo Ép Góc, Sanitary, A68+A79.
  - **Fighting** = Aposil + Alusil + Alusil Plus N5. Fighting chỉ hiển thị riêng, không cộng vào tổng để tránh đếm hai lần.
- **Kênh**: Đại Lý / Trực Tiếp (gồm Thương Mại Trực Tiếp và Nhôm Kính - Thi Công) / Dự Án. Hàng DOW là thẻ riêng.
- **Ngày làm việc**: Thứ 2 đến Thứ 7.
  - Kỳ vọng tới hôm nay = target × số ngày làm việc đã qua ÷ tổng số ngày làm việc trong tháng.
  - Tuần: ngày 1–7, 8–14, 15–21, 22 đến hết tháng.
- **Bất thường** (mục Cần chú ý): đạt ≥ 130% hoặc ≤ 60% mức kỳ vọng, và chênh tối thiểu 20 thùng.
- **Cả năm**: thực tế cộng mọi tháng có dữ liệu. % hoàn thành chỉ so trên các tháng có file DSMT.
- **Nhiều file cùng chứa một tháng**: dùng file có ngày dữ liệu mới nhất cho tháng đó.

### Riêng tab So sánh năm

- **Cùng kỳ** tính đến cùng ngày/tháng có dữ liệu mới nhất của năm nay.
- **Team** xếp theo cơ cấu team năm nay. NVKD không còn trong DSMT được gom vào "Khác".
- **Nhóm hàng năm cũ** xếp theo mã hàng như năm nay.
- **Ghép khách giữa hai năm** theo `Mã khách QT`. Dòng không có mã thì tìm mã theo tên khách.
- **Đại lý nhiều tên được gộp** (danh sách nằm ở biến `SSAL` trong `src/dashboard.html`):

| Tên hiển thị | Gộp cùng |
|---|---|
| Tất Thành Công | Ngữ Xuyên |
| Nguyễn Thị Kim Dung | Phương Anh |
| Tấn Phát | Tân Triện |
| Phú Vinh Hưng Yên | Ân Tuyết |
| Phú Nam Phát | Hương Hiển, Phạm Văn Phú |

- **Chung Thuyết** (chuyển Miền Nam quản lý) mặc định bị loại khỏi cả hai năm. Nút "Tính cả Chung Thuyết" ở dòng ghi chú cho phép tính lại.

### Sửa và cập nhật dashboard

1. Sửa mã nguồn ở `dashboard/src/dashboard.html`.
2. Chạy lệnh để ghép thư viện Excel vào và tạo file hoàn chỉnh `dashboard/apollo-mb-dashboard.html`:
   ```
   python3 dashboard/build.py
   ```
3. Đăng lại file hoàn chỉnh lên artifact. Link giữ nguyên, dữ liệu đã lưu không mất.

Dữ liệu đã lưu có đánh số phiên bản (hiện là v3). Khi đổi cách lưu, trang tự tải lại dữ liệu từ Drive một lần.

---

## Phần 2. Apollo CRM Pro v4 (app cho đội bán hàng)

App dạng di động: thanh menu dưới có 5 màn hình, chủ đạo màu tối xanh.

| Màn hình | Chức năng |
|---|---|
| **Đăng nhập** | Nhập email hoặc bấm chọn nhanh tên trong danh sách, không cần mật khẩu (đã bỏ mật khẩu ngày 21/12/2026). Danh sách tài khoản viết sẵn trong code: 10 người, 2 team (Team Hải, Team Thắng), vai trò Admin / Team Leader / KD, mỗi người phụ trách một số tỉnh |
| **Dashboard** | Doanh số Apollo tháng này cộng từ nhật ký, % so với target, biểu đồ 6 tháng, số khách HOT / WARM / COLD |
| **Khách hàng** | Tìm theo tên / tỉnh / SĐT / mã; lọc HOT-WARM-COLD; 30 khách mỗi trang; thêm / sửa khách; cảnh báo khách có thể trùng (tên gần giống hoặc trùng SĐT); mã khách tự tăng `KH-0001` |
| **Nhật ký** | Ghi mỗi lần làm việc: hình thức (Gọi điện / Trực tiếp / Online / Zalo), doanh số Apollo, mã hàng, giá, mã thay thế, đối thủ và giá đối thủ, mẫu tặng, kết quả; check-in GPS |
| **Bản đồ** | Bản đồ OpenStreetMap có điểm từng khách; "Vị trí tôi" và danh sách khách gần nhất trong 50 km; lấy tọa độ từ địa chỉ (tối đa 20 khách mỗi lần) |
| **Cài đặt** | Thông tin tài khoản, đường link Google Apps Script để đồng bộ, lịch sử đồng bộ, mã Apps Script để dán vào Google Sheets |

**Danh mục có sẵn trong code**
- 12 mã hàng: A500, A600, A700, A300-GST, FOAMA, FOAMG, APF-B1, AEG, BOND, SANNI, A68, A79.
- 6 loại hình khách: Xưởng Nhôm Kính, Công ty thi công, Nhà phân phối, Đại lý cấp 2, Bán lẻ, Dự án.
- 28 tỉnh Miền Bắc và Bắc Trung Bộ.

**Đồng bộ với Google Sheets** (qua Google Apps Script)
- Khi bấm Sync, app lấy về:
  - tên kinh doanh theo email (sheet `Danh_Ba`),
  - danh sách khách của người đó (sheet `Data_Khach`),
  - target (sheet `Target`).
- Mỗi nhật ký mới được ghi thêm một dòng 25 cột vào sheet `Nhatky`.
- Dữ liệu trên máy được lưu riêng theo từng email đăng nhập. Nếu chưa đồng bộ mà đổi máy hoặc xoá dữ liệu trình duyệt thì sẽ mất.

**Hạn chế hiện tại**
- Target trên màn hình Dashboard đang để cố định 7.200 thùng trong code, có ghi chú "sẽ lấy từ Sheets sau".
- Đăng nhập chỉ cần email, nên ai có file cũng vào được tài khoản bất kỳ. Trước khi bỏ mật khẩu cũng vậy, vì nút chọn nhanh tự điền sẵn mật khẩu. Muốn bảo vệ thật thì phải kiểm tra đăng nhập ở phía máy chủ (xem mục dưới).
- Cần mạng để tải bản đồ, font chữ và thư viện bản đồ Leaflet.

---

## ⚠️ Cần xử lý: bảo mật

- Repo nên để **riêng tư (Private)**: GitHub → repo `apollo-crm` → Settings → General → Danger Zone → Change visibility → Private.
- Đã bỏ mật khẩu khỏi file CRM (21/12/2026). Nếu cần đăng nhập có bảo vệ thật, nên chuyển việc kiểm tra đăng nhập sang phía máy chủ, ví dụ dùng tài khoản Google của công ty.
- Mật khẩu nào từng nằm trong file thì nên đổi, vì lịch sử Git vẫn giữ bản cũ.

Dashboard không chứa số liệu bán hàng trong file. Số liệu nằm ở Drive và kho dữ liệu riêng của artifact. Tuy vậy, mã nguồn dashboard có tên một số đại lý (danh sách gộp tên).

---

## Lịch sử thay đổi

| Ngày | Thay đổi |
|---|---|
| 16/03/2026 | Tải lên app Apollo CRM Pro v4 |
| 02/12/2026 | Dựng dashboard kinh doanh Miền Bắc (1 file HTML); lưu dữ liệu 1 lần, thêm chế độ xem cả năm |
| 04/12/2026 | Giao diện mới; thêm trang Target, Báo cáo, Khách hàng, Nguồn dữ liệu; nhóm hàng theo kênh và theo khách; thẻ Apollo / Foam / Fighting; bảng team đủ cột nhóm hàng; cơ cấu gốc keo |
| 05/12/2026 | Giao diện tối điểm nhấn cam; tab So sánh năm; từng đại lý × nhóm hàng; ghép khách theo mã QT; gộp tên đại lý; loại Chung Thuyết |
| 21/12/2026 | Thêm tài liệu tổng quan này; bỏ mật khẩu khỏi app CRM, đăng nhập bằng email |

---

## Quy ước khi sửa dự án

- Không tự ý đổi cấu trúc 5 tab chính (Tổng quan, Theo team, Theo NVKD, Nhóm hàng & cơ cấu, Khách hàng & kênh) khi chưa hỏi anh Hải.
- Chưa chắc cột nào trong file Excel nghĩa là gì thì hỏi lại, không tự đoán cách ghép cột.
- Trước khi đổi cách đọc dữ liệu, đọc thử file thật trên Drive và xác nhận cấu trúc cột.

---

## Thuật ngữ

| Từ | Nghĩa |
|---|---|
| SLQĐ / Số thùng QĐ | Số lượng quy đổi ra thùng, đơn vị tính sản lượng chính |
| DSMT | File danh sách mục tiêu (target) theo tháng |
| NVKD | Nhân viên kinh doanh |
| Mã khách QT | Mã khách hàng trên hệ thống, dùng để ghép khách giữa các file và các năm |
| Fighting | Nhóm sản phẩm cạnh tranh: Aposil + Alusil + Alusil Plus N5 |
| Cùng kỳ / lũy kế | Cộng dồn từ 01/01 đến cùng ngày của năm so sánh |
| Artifact | Trang web chạy trong Claude, có link riêng, mặc định chỉ chủ sở hữu xem được |
