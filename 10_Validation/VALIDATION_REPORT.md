# VALIDATION REPORT – Báo cáo kiểm định chất lượng

- **Dự án:** `Arduino-Robot-Arm` (Faithful Reproduction – HowToMechatronics)
- **Cập nhật gần nhất:** 2026-12-23 (Kết thúc **PHASE 6**; **PHASE 4 & PHASE 5** đang ở trạng thái `BLOCKED` chờ tệp CAD/STL gốc)

## Quy ước trạng thái kiểm định

| Trạng thái | Định nghĩa bắt buộc |
|---|---|
| `VERIFIED` | Đã hoàn thành **và** đã kiểm tra độc lập bằng công cụ/đối chiếu nguồn gốc (có bằng chứng kiểm chứng). |
| `PARTIAL` | Đã thực hiện một phần hoặc đã tạo nhưng chưa kiểm chứng đầy đủ (ví dụ: chưa đo trên phần cứng thật hoặc còn thông số cơ khí chờ STEP). |
| `BLOCKED` | Bị chặn do thiếu dữ liệu/tài nguyên gốc chưa thể truy cập hợp pháp từ môi trường hiện tại. |
| `NOT_STARTED` | Chưa bắt đầu triển khai. |

---

## 1. Bảng trạng thái tổng hợp theo giai đoạn (Phases)

| Giai đoạn | Mô tả | Trạng thái | Ghi chú kiểm chứng |
|---|---|---|---|
| **PHASE 1** | Research and Resource Collection | `PARTIAL` | Toàn văn bài viết, 14 ảnh gốc và code Arduino gốc đã `VERIFIED`; tệp CAD/STL (Cults3D) và `.aia` (HowToMechatronics) đang `BLOCKED` bởi cổng quyền truy cập. |
| **PHASE 2** | Vietnamese Documentation | `VERIFIED` | Hoàn tất 7 tệp chương + mục lục `01_Documentation/README.md`; kiểm định tự động khớp 14/14 ảnh đúng thứ tự, 9/9 khối code trùng từng ký tự, 22/22 URL gốc + video YouTube, tách cứng `PHẦN I` (bản dịch) và `PHẦN II` (ghi chú kỹ thuật). |
| **PHASE 3** | Arduino Code (`Original` + `Documented`) | `VERIFIED` | Khóa SHA-256 `Original_Code` bất biến; `Documented_Code` (4 tệp module) biên dịch `arduino-cli --warnings all` 0 warning (UNO 7568 B Flash / 856 B RAM); kiểm thử C++ [`test_arduino_phase3.cpp`](tests/test_arduino_phase3.cpp) khớp 249/249 sự kiện phần cứng bit-for-bit; hoàn tất đặc tả giao thức, hướng dẫn nạp/AT HC-05 và báo cáo kiểm tra 7 nhóm vấn đề. |
| **PHASE 4** | FreeCAD Modeling | `BLOCKED` | Chờ gói tệp `Robotic Arm 3D Model.STEP` / 10 tệp STL gốc từ người dùng. Không phỏng đoán kích thước từ ảnh. |
| **PHASE 5** | 2D Drawings and 3D Printing | `BLOCKED` | Phụ thuộc trực tiếp vào mô hình CAD thực tế từ PHASE 4. |
| **PHASE 6** | Electrical Documentation and BOM | `PARTIAL` | Sơ đồ nguyên lý & đấu nối vector (`SVG`/`PDF`/`PNG`), bảng chân & tính toán công suất nguồn 5V đã `VERIFIED`; `BOM.xlsx` & `BOM.csv` đã hoàn thiện đầy đủ 14 hạng mục + 3 sheet công thức, giữ trạng thái `PARTIAL` do chiều dài chính xác từng bulông `M4` của tay kẹp cần đo từ file `STEP` gốc (`[?]`). |
| **PHASE 7** | Validation and GitHub Completion | `PARTIAL` | Toàn bộ hạng mục không bị chặn bởi CAD đã được kiểm định & đẩy lên repo Private `Huan22122005/Arduino-Robot-Arm`; nghiệm thu tổng thể cuối cùng sau khi mở khóa PHASE 4–5. |

---

## 2. Kiểm định chi tiết từng hạng mục kỹ thuật

| Mã | Hạng mục kiểm định | Trạng thái | Bằng chứng / Phương pháp kiểm tra |
|---|---|---|---|
| V-01 | Thu thập toàn văn bài viết gốc (7 mục chính + 1 mục phụ) | `VERIFIED` | Tải trực tiếp HTML (459 007 B, SHA-256 `ade6310a...`), trích xuất bản đối chiếu 610 dòng tại [`article_en_2026-12-23.md`](../01_Documentation/00_Source_Research/source_snapshot/article_en_2026-12-23.md). |
| V-02 | Thu thập toàn bộ hình ảnh kỹ thuật gốc | `VERIFIED` | Tải đủ 14/14 ảnh độ phân giải gốc (`09_Images/original/`), kiểm tra kích thước pixel bằng Python Pillow, tạo `SHA256SUMS` và đối chiếu trực quan nội dung từng ảnh. |
| V-03 | Thu thập & đối chiếu mã nguồn Arduino gốc (`Original_Code`) | `VERIFIED` | Trích nguyên văn khối `<pre><code>` cuối bài (314 dòng, SHA-256 `6647a646...`), đối chiếu khớp với 8 đoạn mã lẻ trong bài; biên dịch kiểm chứng bằng `arduino-cli 1.6.1` (`arduino:avr@1.8.8`, `Servo@1.3.0`) cho cả `arduino:avr:uno` (8472 B Flash, 868 B RAM) và `arduino:avr:mega` (9674 B Flash, 979 B RAM). |
| V-04 | Thu thập tệp MIT App Inventor (`.aia` / `.apk`) | `BLOCKED` | Endpoint `?wpdmdl=4911` trả về `"— You are not allowed to download —"` (yêu cầu tài khoản thành viên). Giao thức lệnh Bluetooth đã được trích xuất đầy đủ từ 4 ảnh chụp Blocks & Designer (`PARTIAL`). |
| V-05 | Thu thập mô hình 3D STEP & 10 tệp STL gốc | `BLOCKED` | Trang Cults3D trả về HTTP 403 Cloudflare anti-bot challenge; endpoint STEP cũ trên HowToMechatronics (`?wpdmdl=4985`) khóa quyền tải. Tuân thủ quy tắc không vượt rào anti-bot/paywall. |
| V-06 | Tài liệu hướng dẫn Việt hóa từng chương (`01_Documentation/`) | `VERIFIED` | Tạo 7 chương riêng (`01_Tong_Quan.md` .. `07_Ung_Dung_Android_Va_Ma_Nguon_Hoan_Chinh.md`) + `01_Documentation/README.md`. Đã chạy script kiểm định đối chiếu DOM HTML gốc: đủ 14/14 ảnh, 9/9 khối code khớp byte-for-byte, 22/22 URL tham khảo gốc, 0 liên kết hỏng. |
| V-07 | Mã nguồn chú thích tiếng Việt, giao thức & kiểm tra 7 nhóm lỗi (`Documented_Code`) | `VERIFIED` | Biên dịch `arduino:avr:uno` & `mega` thành công (0 cảnh báo từ sketch) với `arduino-cli`; kiểm thử tự động `g++ -std=c++17` (`10_Validation/tests/test_arduino_phase3.cpp`) PASS cả 5 bộ test (tương đương hành vi 249/249 sự kiện + 4 kịch bản biên); hoàn thiện `BLUETOOTH_PROTOCOL.md`, `BUILD_AND_UPLOAD_GUIDE.md` và `CODE_AUDIT_AND_ISSUES.md`. |
| V-08 | Mô hình FreeCAD tham số (`.FCStd`) & lắp ráp | `BLOCKED` | Chờ V-05 (người dùng xác nhận chưa có tệp CAD gốc). |
| V-09 | Xuất tệp trung gian `STEP` từ FreeCAD | `BLOCKED` | Chờ V-08. |
| V-10 | Bản vẽ kỹ thuật 2D (`PDF`, `DXF`) chi tiết & cụm lắp | `BLOCKED` | Chờ V-08. |
| V-11 | Bộ tệp in 3D (`STL` / `3MF`) đã kiểm tra hình học & hướng dẫn in | `BLOCKED` | Chờ V-08. |
| V-12 | Danh sách linh kiện (`BOM.xlsx`, `BOM.csv`) | `PARTIAL` | Đã tạo & kiểm tra tự động [`BOM.xlsx`](../04_Electronics/BOM.xlsx) (3 sheet có công thức `SUM`) và [`BOM.csv`](../04_Electronics/BOM.csv) đồng bộ 100% (14 hạng mục, đủ 8 trường bắt buộc, không ô trống). Toàn bộ linh kiện điện tử đã `VERIFIED`; giữ `PARTIAL` vì chiều dài/số lượng chính xác từng bulông `M4` trên cụm kẹp được đánh dấu `[?]` chờ đo từ file `STEP`. |
| V-13 | Sơ đồ nguyên lý, sơ đồ đấu nối & tính toán nguồn servo | `VERIFIED` | Đã tạo bản vẽ vector [`Schematic_Diagram.svg`](../04_Electronics/Schematic_Diagram.svg)/[`.pdf`](../04_Electronics/Schematic_Diagram.pdf) và [`Wiring_Diagram.svg`](../04_Electronics/Wiring_Diagram.svg)/[`.pdf`](../04_Electronics/Wiring_Diagram.pdf), kiểm tra XML/PDF hợp lệ và kiểm tra thị giác trực tiếp ảnh kết xuất PNG (`1600 px`, 0 chồng chữ); hoàn tất [`WIRING_AND_PINOUT.md`](../04_Electronics/WIRING_AND_PINOUT.md) và [`POWER_SUPPLY_ANALYSIS.md`](../04_Electronics/POWER_SUPPLY_ANALYSIS.md) định lượng 4 kịch bản dòng (`0.255 A` / `0.790 A` / `3.110 A` / `8.340 A`). |
| V-14 | Cấu trúc repository & liên kết nội bộ | `VERIFIED` | Đã kiểm tra đủ 10 thư mục chuẩn, các tệp gốc (`README.md`, `LICENSE`, `CHANGELOG.md`) và chạy script quét 0 liên kết hỏng trên toàn bộ Markdown. |

---

## 3. Danh sách vấn đề chưa giải quyết (Open Issues sau PHASE 1)

1. **[OPEN-01 | BLOCKED]** Chưa có gói tệp `Robotic Arm 3D Model.STEP` và `Arduino Robot Arm - STL Files.zip` (10 tệp STL) từ Cults3D → Chặn PHASE 4 và PHASE 5.
2. **[OPEN-02 | BLOCKED]** Chưa có tệp dự án MIT App Inventor `.aia` gốc → Chưa xác nhận được chính xác các con số `MinValue` / `MaxValue` của 7 thanh trượt trong ứng dụng.
3. **[OPEN-03 | HARDWARE VERIFICATION]** Tốc độ baud `38400` trong code gốc của tác giả khác với baud chế độ dữ liệu mặc định `9600` của đa số module HC-05 thương mại → Cần ghi chú rõ quy trình kiểm tra/cấu hình AT trong tài liệu PHASE 2, PHASE 3 và PHASE 6.
4. **[OPEN-04 | HARDWARE VERIFICATION]** Mâu thuẫn liên kết mua hàng `Arduino Mega` trong bài viết với `SoftwareSerial Bluetooth(3, 4)` (chân D3 trên Mega không hỗ trợ RX của `SoftwareSerial`) → Bản faithful giữ nguyên Arduino UNO theo đúng sơ đồ mạch gốc và cảnh báo rõ cho người dùng Mega.
