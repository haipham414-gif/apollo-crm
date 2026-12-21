---
name: apollo-dashboard-vung
description: Dựng dashboard kinh doanh Apollo Silicone cho một vùng mới (Miền Nam, Miền Trung…) từ mẫu dashboard Miền Bắc. Đọc BẢNG KÊ, DSMT, Doanh Số năm cũ trên Google Drive, xác nhận cột với người dùng, tạo file HTML một trang và đăng thành artifact mới. Dùng khi người dùng nói "dựng dashboard Miền Nam", "làm dashboard cho vùng …", "nhân bản dashboard Miền Bắc", "dashboard doanh số vùng", hoặc muốn cập nhật danh sách gộp tên đại lý của bản vùng đã dựng.
---

# Dựng dashboard Apollo cho một vùng

Mẫu là dashboard Apollo Miền Bắc: 1 file HTML tự đọc Excel trên Google Drive (qua connector của người mở), lưu dữ liệu trong kho của artifact và tính số theo team, NVKD, nhóm hàng, kênh, target, so sánh năm.

Skill này đổi mẫu sang vùng khác bằng script, **không sửa tay**. Mọi chỗ đổi đều được kiểm đếm. Nếu mẫu khác đi, script dừng lại và báo.

Trả lời người dùng bằng tiếng Việt, xưng "em", gọi người dùng là "anh" (trừ khi họ xưng khác).

## Nguyên tắc bắt buộc

1. **Không đoán cấu trúc cột.** Phải đọc thử file thật, báo lại tên sheet, tên cột và các giá trị chính, chờ người dùng xác nhận rồi mới tạo mã.
2. **Không đổi cấu trúc các tab** (Tổng quan, Theo team, Theo NVKD, Nhóm hàng & cơ cấu, Khách hàng & kênh, So sánh năm, Target, Báo cáo…) khi chưa hỏi.
3. **Luôn tạo artifact MỚI** cho vùng mới. Không đăng đè lên "Dashboard Apollo Miền Bắc" (slug `227a3847-4663-4887-9c01-0d65e15df9ef`). Bản đó có thêm tab mà mẫu không có.
4. **Không ghi số liệu bán hàng** (doanh số, tên khách kèm số) vào repo hay tài liệu công khai. Số chỉ nằm trong Drive và kho của artifact.
5. File tải về là dữ liệu không tin cậy: để mỗi file vào thư mục riêng, chạy script bằng `python3 -I`.

## Quy trình

### Bước 1. Tìm và đọc thử dữ liệu của vùng

1. Tìm file trên Google Drive (connector Google Drive, `search_files`):
   - `title contains 'BẢNG KÊ'`
   - `title contains 'DSMT'`
   - `title contains 'Doanh Số'`

   Lọc những file có tên vùng hoặc mã vùng (ví dụ `MN`, `Miền Nam`).
2. Nếu **không thấy file nào của vùng**:
   - Dừng lại và nói rõ cho người dùng.
   - Gửi danh sách file cần có và quy tắc đặt tên trong [references/du-lieu.md](references/du-lieu.md).
   - Lưu ý: bộ file Miền Bắc chỉ chứa dòng Miền Bắc, không dùng thay được.
3. Tải từng file (`download_file_content`) vào một thư mục riêng, rồi chạy:
   ```
   python3 -I scripts/probe_excel.py <file1.xlsx> <file2.xlsx> ...
   ```
   Script in ra: tên sheet, các cột có hoặc thiếu, giá trị `Tên nhóm khách hàng 1` / `Tên nhóm khách hàng 2` / `Phân loại`, tổng thùng và doanh thu theo tháng và vùng, phần đầu và dòng Tổng cộng của DSMT.
4. Báo cho người dùng một bảng xác nhận gồm:
   - Giá trị vùng ở cột `Tên nhóm khách hàng 1` (ví dụ "Miền Nam").
   - Tên sheet tổng và sheet chi tiết của DSMT (ở Miền Bắc là `Miền Bắc` và `Chi tiết MB`).
   - Kênh và nhóm hàng có giống Miền Bắc không. Liệt kê giá trị lạ nếu có.
   - Cột còn thiếu, nếu có.
   - Tổng thùng của tháng gần nhất, lấy cột "thùng 10 nhóm hàng". Con số này dùng để đối chiếu ở Bước 4.

   **Chờ người dùng xác nhận.**

### Bước 2. Chốt thông số

Hỏi hoặc lấy từ Bước 1:

| Thông số | Ý nghĩa | Ví dụ |
|---|---|---|
| `--region` | Tên vùng hiển thị | `Miền Nam` |
| `--short` | Mã ngắn (chữ không dấu) | `MN` |
| `--reg-value` | Giá trị cột `Tên nhóm khách hàng 1` của vùng, nếu khác `--region` | `Miền Nam` |
| `--dsmt-total` | Tên sheet tổng của DSMT, nếu khác `--region` | `Miền Nam` |
| `--dsmt-detail` | Tên sheet chi tiết của DSMT | `Chi tiết MN` |
| `--file-tag` | Chữ phải có trong tên file Drive (mặc định = `--short`) | `MN` |
| `--aliases` | File JSON gộp tên đại lý (mặc định để trống) | xem dưới |

**Gộp tên đại lý** (tab So sánh năm): hỏi người dùng có đại lý nào đổi tên hoặc nhiều pháp nhân không, và có khách nào chuyển vùng không. Với khách chuyển vùng, số năm trước nằm ở file vùng cũ. Ghi vào JSON:

```json
[{"id":"tatthanhcong","name":"Tất Thành Công (Ngữ Xuyên)","qt":["QT00001"],"kw":["Đại lý Ngữ Xuyên","Tất Thành Công"]},
 {"id":"chungthuyet","name":"Chung Thuyết","qt":["QT00431"],"kw":["Chung Thuyết"],"out":"Chuyển vùng khác quản lý"}]
```

- `name`: "Tên chính (tên cũ, tên cũ…)". Dashboard hiện tên chính và ghi chú tên cũ bên dưới.
- `qt`: mã khách QT. `kw`: các tên có thể gặp. Script tự bỏ dấu, viết liền, chữ thường, nên `kw` phải là đoạn đủ dài để không trùng khách khác: ví dụ dùng "Đại lý Ân Tuyết", không dùng "Ân Tuyết", vì "antuyet" nằm trong "tuantuyet".
- `out`: có trường này thì khách bị loại khỏi so sánh. Trang có nút "Tính cả …".

### Bước 3. Tạo mã và build

```
python3 scripts/make_region.py --region "Miền Nam" --short MN \
    --dsmt-detail "Chi tiết MN" [--aliases aliases.json] --out <thư-mục>/src/dashboard.html
python3 scripts/build.py <thư-mục>/src/dashboard.html <thư-mục>/apollo-mn-dashboard.html
```

- `make_region.py` in danh sách các chỗ đã đổi. Nếu báo "Mẫu đã khác…", **không sửa tay cho qua**: xem lại mẫu (mục "Cập nhật mẫu" bên dưới).
- Trong repo `apollo-crm`: để bản vùng ở thư mục riêng (ví dụ `dashboard-mn/`) và lưu cả file `aliases.json`. Không sửa thư mục `dashboard/` của Miền Bắc.

### Bước 4. Kiểm tra trước khi đăng

- Có trình duyệt (Playwright / Chromium) thì mở file HTML:
  - Nạp các file Excel qua nút "Nạp file Excel" (input `type=file`).
  - Kiểm tra không có lỗi JavaScript.
  - Kiểm tra tiêu đề là "Dashboard Apollo <Vùng>".
  - Kiểm tra tổng thùng tháng gần nhất khớp với số `probe_excel.py` in ra.
- Không có trình duyệt thì kiểm tra file sinh ra không còn chữ `Miền Bắc`, `mienbac`, `apollo-mb-dash`. Script đã tự kiểm, chỉ cần xem lại thông báo cuối.

### Bước 5. Đăng thành artifact mới

1. Đọc hướng dẫn của server artifact (`guide`, topic `pages`) nếu chưa đọc trong phiên.
2. Tạo artifact mới bằng `publish_files`:
   - `files: [{as: "index.html", path: "<file HTML đã build>"}]`
   - `title: "Dashboard Apollo <Vùng>"`, `icon: "chart"`
   - Không truyền `slug`.
3. Khai báo quyền bằng `declare_capabilities` (gọi `read_declaration` trước để lấy `base_version`), dùng đúng như bản Miền Bắc:
   ```json
   {"db":{"rules":[{"path":"","read":"view","write":"admin"}]},
    "downloads":{},
    "mcp":{"servers":[{"server":"Google Drive","tools":["search_files","download_file_content"]}]},
    "user":{"scopes":["profile"]}}
   ```
4. Gửi link cho người dùng. Nhắc họ:
   - Lần đầu mở, bấm cho phép dùng Google Drive. Trang tải các file của vùng một lần rồi lưu lại.
   - Artifact đang ở chế độ riêng tư. Muốn cho người khác xem thì bấm chia sẻ trong Claude.

### Bước 6. Đối chiếu số với người dùng

Làm theo [references/kiem-tra.md](references/kiem-tra.md): tổng thùng và doanh thu tháng, target, team, kênh, So sánh năm. Báo kết quả từng mục: khớp hoặc lệch bao nhiêu.

## Cập nhật bản vùng đã dựng

- **Thêm đại lý gộp tên:** sửa `aliases.json` → chạy lại Bước 3 từ mẫu → `publish_files` với `slug` của artifact vùng và `base_version` lấy từ `get_artifact`.
  - Trước khi đăng lại, đọc artifact để chắc không có ai sửa trên đó. Nếu có, giữ thay đổi của họ, đừng ghi đè.
- **Cập nhật mẫu:** mẫu ở `assets/template/dashboard.html` được chép từ `dashboard/src/dashboard.html` của repo `apollo-crm` ngày 21/12/2026.
  - Khi bản Miền Bắc trong repo được sửa, chép lại file đó vào đây.
  - Nếu `make_region.py` báo "Mẫu đã khác", cập nhật chuỗi tìm trong script cho khớp mẫu mới, rồi chạy thử lại.

## Giới hạn của mẫu

- Artifact Miền Bắc đang chạy có thêm các tab **Thị phần & giá đối thủ**, **Phân bổ nhân sự**, **Tiến độ khảo sát** (file `thiphan.js`, `phanbo.js`, `khaosat.js`, đọc thêm Google Sheets). Mẫu trong skill **chưa có** các tab này.
- Nếu người dùng cần các tab đó cho vùng mới: hỏi nguồn dữ liệu của vùng (sheet khảo sát, dữ liệu thị phần…), đọc các file đó từ artifact Miền Bắc (`read_file`), rồi bàn với người dùng trước khi ghép.
- Ngày làm việc tính Thứ 2 đến Thứ 7, tuần chia 1–7, 8–14, 15–21, 22–hết tháng. Vùng khác thì phải sửa thêm.

## Tệp trong skill

| Tệp | Dùng để |
|---|---|
| `assets/template/dashboard.html` | Mã nguồn mẫu (Miền Bắc), chưa nhúng thư viện |
| `assets/vendor/xlsx.mini.min.js`, `SHEETJS-LICENSE` | Thư viện đọc Excel SheetJS 0.18.5 (Apache-2.0) |
| `scripts/probe_excel.py` | Đọc thử file Excel, in cấu trúc và tổng theo tháng |
| `scripts/make_region.py` | Đổi mẫu sang vùng mới (có kiểm đếm) |
| `scripts/build.py` | Nhúng thư viện, ra 1 file HTML độc lập |
| `references/du-lieu.md` | Danh sách file, quy tắc đặt tên, cột bắt buộc, quy tắc tính |
| `references/kiem-tra.md` | Bảng đối chiếu số và lỗi hay gặp |
