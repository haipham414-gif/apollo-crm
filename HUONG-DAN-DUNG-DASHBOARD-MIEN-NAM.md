# Hướng dẫn dựng dashboard Apollo Miền Nam

Viết ngày 21/12/2026, dựa trên bản Miền Bắc ở thư mục `dashboard/`.

Dashboard Miền Bắc là **một file HTML**, tự đọc các file Excel trên Google Drive rồi tính số. Bản Miền Nam dùng lại **toàn bộ mã đó**, chỉ cần đổi ba thứ:

1. **Dữ liệu**: bộ file Excel của Miền Nam.
2. **Bộ lọc vùng**: lọc Miền Nam thay vì Miền Bắc, và đọc đúng tên sheet trong file target.
3. **Chữ trên giao diện**: "Miền Bắc" / "MB" đổi thành "Miền Nam" / "MN".

Các bước làm theo thứ tự:

```
Bước 1  Chuẩn bị file Miền Nam trên Drive   (anh làm, ~30 phút)
Bước 2  Tạo bản Miền Nam từ mã Miền Bắc     (nhờ Claude, ~1 buổi; hoặc tự sửa)
Bước 3  Đăng artifact mới, đối chiếu số     (anh làm cùng Claude, ~30 phút)
```

---

## Cần có trước

- [ ] Tài khoản Claude dùng được **Claude Code** (https://claude.ai/code).
- [ ] **Google Drive đã kết nối với Claude**: trong Claude vào Settings → Connectors → Google Drive.
  - Ai mở dashboard cũng cần làm bước này.
  - Người mở cũng cần có quyền xem các file Miền Nam.
- [ ] Quyền vào repo GitHub `apollo-crm`.
- [ ] Bộ file Excel Miền Nam (xem Bước 1).

---

## Bước 1. Chuẩn bị dữ liệu Miền Nam trên Google Drive

> **Quan trọng:** file BẢNG KÊ, DSMT và Doanh Số 2025 anh đang có **chỉ chứa dòng Miền Bắc**. Em đã kiểm tra: cột `Tên nhóm khách hàng 1` toàn là "Miền Bắc", file DSMT chỉ có sheet `Miền Bắc` và `Chi tiết MB`. Vì vậy cần xin **bộ file riêng của Miền Nam, cùng mẫu** (từ kế toán hoặc quản lý Miền Nam).

### 1.1. Các file cần có

| File | Dùng cho | Gợi ý đặt tên |
|---|---|---|
| Bảng kê bán hàng tháng hiện tại | Số thực tế hằng ngày | `BẢNG KÊ MN - đến 30.11.2026.xlsx` |
| Bảng kê đầy đủ nhiều tháng | Lịch sử các tháng trước | `BẢNG KÊ MN - FULL.xlsx` |
| Target từng tháng (mỗi tháng một file) | Target, team, NVKD, target khách | `DSMT _T11.2026 Team MN.xlsx` |
| Doanh số năm trước | Tab So sánh năm | `Doanh Số 2025 MN.xlsx` |

**Quy tắc đặt tên** (dashboard tìm file theo tên):
- Bảng kê phải có chữ `BẢNG KÊ`. Bản đầy đủ có thêm chữ `FULL`.
- Target phải có chữ `DSMT` và tháng dạng `_T11.2026`.
- Năm cũ phải bắt đầu bằng `Doanh Số 2025`.
- **Thêm chữ `MN` vào tên mọi file Miền Nam.** Nếu file Miền Nam và Miền Bắc nằm chung một Drive, đây là cách để hai dashboard không đọc nhầm file của nhau.

### 1.2. Các cột phải có (giống file Miền Bắc)

**Bảng kê**: sheet `Apollo` cho hàng Apollo, sheet `TTG` cho hàng DOW.

| Cột | Dùng để |
|---|---|
| `Ngày ct`, `Số ct` | Ngày bán, số chứng từ |
| `KD` | Nhân viên kinh doanh |
| `Mã khách`, `Tên khách`, `Mã khách QT` | Khách hàng. `Mã khách QT` dùng để ghép khách giữa các năm |
| `Mã hàng`, `Mã lô`, `Số lượng` | Sản phẩm |
| `SLQĐ` | **Sản lượng quy đổi ra thùng**, là số thực tế chính |
| `Doanh thu` | Doanh thu (chưa VAT, chưa trừ chiết khấu) |
| `Tên nhóm khách hàng 1` | **Vùng**, phải ghi Miền Nam |
| `Tên nhóm khách hàng 2` | Kênh: Đại Lý / Thương Mại Trực Tiếp / Nhôm Kính - Thi Công / Dự Án |
| `Phân loại` | Nhóm hàng: Apollo, Foam, Bond, Aposil, Alusil… |
| `Tên nhóm vật tư 2`, `Tên nhóm vật tư 3` | Cơ cấu gốc keo và dòng sản phẩm |

**DSMT** (target):
- Sheet **tổng của vùng**, ở Miền Bắc tên là `Miền Bắc`: dòng từng NVKD và từng team, cột target theo nhóm hàng, có dòng `Tổng cộng`.
- Sheet **chi tiết**, ở Miền Bắc tên là `Chi tiết MB`: từng khách, NVKD, team, `Phân loại` kênh, target theo nhóm hàng.
- NVKD có chữ "Dự án" trong tên sẽ được tính vào **Team Dự án**.

**Doanh Số 2025**: sheet `Ban hang`, các cột `Ngày ct`, `Mã hàng`, `Số thùng QĐ`, `Doanh thu`, `Tên nhân viên bán hàng`, `Tên nhóm khách hàng 1`, `Tên nhóm khách hàng 2`, `Mã khách QT`.

### 1.3. Ghi lại để báo cho Claude

Mở thử các file Miền Nam và ghi lại:
- [ ] Cột `Tên nhóm khách hàng 1` ghi chính xác là gì (ví dụ "Miền Nam").
- [ ] Tên hai sheet trong file DSMT (ví dụ `Miền Nam` và `Chi tiết MN`).
- [ ] Các giá trị của cột `Tên nhóm khách hàng 2` (kênh) và `Phân loại` (nhóm hàng) có giống Miền Bắc không.
- [ ] Miền Nam có làm việc Thứ 2 đến Thứ 7 như Miền Bắc không.
- [ ] Danh sách team Miền Nam và các đại lý có nhiều tên, nếu biết.

---

## Bước 2. Tạo bản Miền Nam từ mã Miền Bắc

### Cách A (khuyên dùng): nhờ Claude Code làm

1. Vào https://claude.ai/code, chọn repo **apollo-crm**.
   - Nhánh: `claude/apollo-silicone-dashboard-cqxmw4`, hoặc `main` nếu đã gộp.
2. Dán đoạn sau vào ô chat. Sửa phần trong ngoặc `[...]` theo những gì anh ghi được ở mục 1.3.

```
Đọc dự án apollo-crm, bắt đầu từ TONG-QUAN-DU-AN.md, dashboard/README.md
và HUONG-DAN-DUNG-DASHBOARD-MIEN-NAM.md.
Anh cần dựng dashboard Apollo Miền Nam giống bản Miền Bắc ở thư mục dashboard/.

1. TRƯỚC KHI SỬA MÃ: đọc thử các file Miền Nam trên Google Drive của anh
   (BẢNG KÊ MN, BẢNG KÊ MN - FULL, DSMT ... MN, Doanh Số 2025 MN).
   Báo lại tên sheet, tên cột, các giá trị cột Tên nhóm khách hàng 1, Tên nhóm khách hàng 2
   và Phân loại. Chờ anh xác nhận rồi mới làm.
2. Tạo thư mục mới dashboard-mn/ bằng cách sao chép dashboard/.
   Không sửa bản Miền Bắc, trừ việc thêm bộ lọc để bản Miền Bắc bỏ qua file có chữ MN.
3. Trong bản Miền Nam:
   - lọc vùng = [Miền Nam];
   - sheet DSMT = [Miền Nam] và [Chi tiết MN];
   - chỉ lấy file Drive có chữ MN trong tên;
   - đổi chữ "Miền Bắc"/"MB" trên giao diện thành "Miền Nam"/"MN";
   - đặt tên kho lưu trong trình duyệt riêng (không dùng chung với bản Miền Bắc);
   - danh sách gộp tên đại lý để trống. [Đại lý gộp tên: ...]
4. Giữ nguyên các tab và cách tính như bản Miền Bắc.
   Không chắc cột nào nghĩa là gì thì hỏi anh, không tự đoán.
5. Chạy thử, đối chiếu tổng thùng của 1 tháng với file Excel,
   rồi đăng thành artifact MỚI tên "Dashboard Apollo Miền Nam".
   Không ghi đè link Miền Bắc.
6. Lưu mã lên GitHub và gửi anh link artifact.
```

3. Claude sẽ dừng lại hỏi ở bước đọc dữ liệu. Anh kiểm tra phần Claude báo lại có khớp với file thật không rồi mới cho làm tiếp.

### Cách B: tự sửa mã

Dùng khi anh muốn tự tay làm hoặc muốn hiểu mã. Sửa trên **bản sao**, không sửa bản Miền Bắc.

**B1. Sao chép thư mục**

```
cp -r dashboard dashboard-mn
```

**B2. Sửa file `dashboard-mn/src/dashboard.html`**

Dùng tìm kiếm (Ctrl+F) theo cột "Tìm đoạn". Số dòng chỉ để tham khảo, vì mã thay đổi thì số dòng cũng đổi.

| # | Việc | Tìm đoạn | Đổi thành | Dòng ~ |
|---|---|---|---|---|
| 1 | **Lọc vùng** (quan trọng nhất) | `!reg.includes('mienbac')` | `!reg.includes('miennam')` | 466 |
| 2 | Báo lỗi khi không thấy dữ liệu | `Không tìm thấy dòng bán hàng Miền Bắc` | `… Miền Nam` | 474 |
| 3 | Nhận diện file DSMT | `k.includes('chitietmb')` và `k.includes('mienbac')` | `'chitietmn'` và `'miennam'` (theo tên sheet thật) | 447 |
| 4 | Chọn sheet trong DSMT | `s.k.includes('mienbac')` | `s.k.includes('miennam')` | 482 |
| 5 | Chỉ lấy file Miền Nam trên Drive | `const bk=(…).filter(f=>…)` và vòng lặp file `DSMT`, `Doanh` | Thêm điều kiện tên file có `MN` (ví dụ `/\bMN\b\|Miền Nam/i.test(f.title)`) | ~1250 |
| 6 | Tên kho lưu trong trình duyệt | `indexedDB.open('apollo-mb-dash'` | `'apollo-mn-dash'` | 1212 |
| 7 | Tiêu đề trang | `<title>Dashboard Apollo Miền Bắc</title>` | `… Miền Nam` | 6 |
| 8 | Logo, tên góc trên | `Apollo MB`, `Kinh doanh Miền Bắc`, `>MB<`, `:'MB'` | `Apollo MN`, `Kinh doanh Miền Nam`, `MN` | 341, 375, 573, 703 |
| 9 | Chữ "Miền Bắc" khác (17 chỗ) | `Miền Bắc` (ví dụ `Tổng Miền Bắc`, `Miền Bắc hôm nay`) | `Miền Nam` | nhiều chỗ |
| 10 | Ghi chú nhắc tên sheet | `Chi tiết MB` | Tên sheet chi tiết của Miền Nam | 867, 889, 1014 |
| 11 | Danh sách gộp tên đại lý | `const SSAL=[ … ];` | `const SSAL=[];`, sau này thêm đại lý Miền Nam | 1028 |

Việc số 9 có thể dùng "Thay tất cả" (Replace all) `Miền Bắc` → `Miền Nam`. Làm việc số 1–6 trước, vì các việc đó quyết định số liệu đúng hay sai. Việc 7–11 chỉ là chữ hiển thị.

**B3. Nếu Miền Bắc và Miền Nam dùng chung một Drive**, sửa thêm bản Miền Bắc `dashboard/src/dashboard.html` ở đúng ba chỗ tìm file (giống việc số 5): bỏ qua file có chữ `MN`. Nếu không, bản Miền Bắc có thể lấy nhầm bảng kê Miền Nam mới hơn.

**B4. Build file hoàn chỉnh**

```
python3 dashboard-mn/build.py
```

Kết quả nằm ở `dashboard-mn/apollo-mb-dashboard.html`. Anh có thể đổi tên thành `apollo-mn-dashboard.html`.

**B5. Thử ngay trên máy, chưa cần Claude**: mở file HTML bằng Chrome, kéo-thả các file Excel Miền Nam vào trang. Thấy số hiện ra là phần đọc dữ liệu đã đúng.

---

## Bước 3. Đăng artifact mới và đối chiếu số

### 3.1. Đăng
- Trong Claude (chat hoặc Claude Code), nhờ: *"Đăng file `dashboard-mn/…html` thành artifact **mới** tên Dashboard Apollo Miền Nam."*
- **Phải là artifact mới.** Nếu đăng đè lên link Miền Bắc thì mất bản Miền Bắc.
- Lần đầu mở, trang hỏi quyền dùng Google Drive: bấm cho phép. Trang tải các file Miền Nam một lần rồi lưu lại. Những lần sau chỉ tải file mới.

### 3.2. Đối chiếu số (nên làm trước khi gửi cho ai xem)

| Kiểm tra | So với | Phải khớp |
|---|---|---|
| Tổng thùng 1 tháng (tab Tổng quan, kỳ Tháng) | Excel: tổng cột `SLQĐ` sheet Apollo, lọc Miền Nam và tháng đó | Bằng nhau |
| Doanh thu tháng đó | Tổng cột `Doanh thu` | Bằng nhau |
| Target tháng | Dòng `Tổng cộng` sheet tổng của DSMT | Bằng nhau |
| Số NVKD, tên team (tab Theo team) | Danh sách team Miền Nam | Đủ người, không có "Chưa gán team" lạ |
| Tổng 3 kênh (tab Khách hàng & kênh) | Tổng tháng | Cộng lại bằng tổng tháng |
| Tab So sánh năm | File Doanh Số 2025 MN | Năm 2025 khác 0 |

### 3.3. Chia sẻ
- Artifact mới tạo chỉ chủ sở hữu xem được. Muốn cho người khác xem thì bấm chia sẻ trong Claude.
- Người được chia sẻ xem được dữ liệu đã lưu. Chỉ chủ sở hữu và người có quyền sửa mới nạp được dữ liệu mới.

---

## Lưu ý riêng cho Miền Nam

- **Khách chuyển vùng**: ví dụ Chung Thuyết chuyển từ Miền Bắc sang Miền Nam quản lý. Doanh số năm 2025 của khách này nằm trong file **Miền Bắc**, nên tab So sánh năm của Miền Nam sẽ hiện khách đó là "mới". Cần quyết định có lấy số năm trước sang hay không.
- **Gộp tên đại lý**: Miền Nam sẽ có danh sách riêng. Bắt đầu để trống, xem tab So sánh năm phần "Khách mới / chưa quay lại" để phát hiện đại lý đổi tên rồi bổ sung dần.
- **Nhóm hàng và kênh**: nếu Miền Nam có nhóm hàng hoặc kênh mà Miền Bắc không có, phải báo trước để thêm vào. Dashboard sẽ không tự hiểu.
- **Giữ cấu trúc tab** giống Miền Bắc, để hai miền xem theo cùng một cách.

---

## Lỗi hay gặp

| Hiện tượng | Nguyên nhân thường gặp | Cách xử lý |
|---|---|---|
| "Không tìm thấy dòng bán hàng Miền Nam…" | Cột `Tên nhóm khách hàng 1` ghi khác chữ đang lọc, hoặc chưa đổi việc số 1 | Xem lại mục 1.3 và việc số 1 |
| Target bằng 0 hoặc trống | Tên sheet DSMT khác tên đang tìm | Sửa việc số 3 và 4 theo tên sheet thật |
| Số bị lẫn Miền Bắc | File MB và MN chung Drive mà chưa lọc theo tên file | Làm việc số 5 và bước B3 |
| Nhiều NVKD "Chưa gán team" | Tên NVKD trong bảng kê khác tên trong DSMT | Thống nhất cách ghi tên giữa hai file |
| Trang không thấy file nào trên Drive | Chưa kết nối Google Drive hoặc tài khoản không có quyền xem file | Kết nối lại trong Claude Settings → Connectors |

---

## Tài liệu liên quan

- `TONG-QUAN-DU-AN.md`: tổng quan dự án, các trang và quy tắc tính.
- `dashboard/README.md`: hướng dẫn ngắn cho bản Miền Bắc.
- `dashboard/src/dashboard.html`: mã nguồn bản Miền Bắc (bản gốc để sao chép).
