# VALIDATION REPORT – Báo cáo kiểm định chất lượng

- **Dự án:** `Arduino-Robot-Arm` (HowToMechatronics Reproduction — Cấu hình chuẩn **4 DOF, 5 Servos**: `3 × MG996R + 2 × SG90`)
- **Cập nhật gần nhất:** 2026-12-24 (Chuẩn hóa cấu hình **4 DOF / 5 Servo** `v0.5.0`; **PHASE 4 & PHASE 5** đang ở trạng thái `BLOCKED` chờ tệp CAD/STL)

## Quy ước trạng thái kiểm định

| Trạng thái | Định nghĩa bắt buộc |
|---|---|
| `VERIFIED` | Đã hoàn thành **và** đã kiểm tra độc lập bằng công cụ/đối chiếu nguồn gốc (có bằng chứng kiểm chứng). |
| `PARTIAL` | Đã thực hiện một phần hoặc đã tạo nhưng chưa kiểm chứng đầy đủ (ví dụ: chưa đo trên phần cứng thật hoặc còn thông số cơ khí chờ CAD). |
| `BLOCKED` | Bị chặn do thiếu dữ liệu/tài nguyên gốc chưa thể truy cập hợp pháp từ môi trường hiện tại. |
| `NOT_STARTED` | Chưa bắt đầu triển khai. |

---

## 1. Bảng trạng thái tổng hợp theo giai đoạn (Phases)

| Giai đoạn | Mô tả | Trạng thái | Ghi chú kiểm chứng |
|---|---|---|---|
| **PHASE 1** | Research and Resource Collection | `PARTIAL` | Toàn văn bài viết, 14 ảnh gốc và code Arduino gốc đã `VERIFIED`; tệp CAD/STL và `.aia` đang `BLOCKED` bởi cổng quyền truy cập. |
| **PHASE 2** | Vietnamese Documentation | `VERIFIED` | Hoàn tất 7 chương dịch nguyên văn + Phụ lục đặc tả cấu hình 4 DOF / 5 Servo (`08_Cau_Hinh_4DOF_5Servo.md`); tách cứng `PHẦN I` (bản dịch gốc) và `PHẦN II` (ghi chú kỹ thuật). |
| **PHASE 3** | Arduino Code (`Original` 6-servo + `Documented` 4-DOF/5-servo) | `VERIFIED` | Khóa SHA-256 `Original_Code` (6 servo) bất biến; `Documented_Code` chuẩn hóa cho **4 DOF / 5 Servo (`D5..D9`, `s1..s5`)** biên dịch `arduino-cli --warnings all` 0 warning (UNO `7376 B` Flash / `749 B` RAM); kiểm thử C++ [`test_arduino_phase3.cpp`](tests/test_arduino_phase3.cpp) PASS cả 5 bộ test. |
| **PHASE 4** | FreeCAD Modeling (4 DOF / 5 Servo) | `BLOCKED` | Chờ gói tệp CAD/STL 4 DOF từ người dùng. Không phỏng đoán kích thước từ ảnh. |
| **PHASE 5** | 2D Drawings and 3D Printing | `BLOCKED` | Phụ thuộc trực tiếp vào mô hình CAD thực tế từ PHASE 4. |
| **PHASE 6** | Electrical Documentation and BOM (4 DOF / 5 Servo) | `PARTIAL` | Sơ đồ nguyên lý & đấu nối 5 servo (`SVG`/`PDF`/`PNG`), bảng chân (`D5..D9`) & tính toán công suất nguồn 5V (`0.245 A` / `0.780 A` / `2.990 A` / `7.690 A`) đã `VERIFIED`; `BOM.xlsx` & `BOM.csv` giữ `PARTIAL` do chiều dài chính xác từng bulông tay kẹp chờ đo từ file CAD (`[?]`). |
| **PHASE 7** | Validation and GitHub Completion | `PARTIAL` | Đã cập nhật mô tả GitHub repo sang `(4 DOF, 5 servos, HC-05, MIT App Inventor)`, kiểm định tự động toàn bộ liên kết & mã nguồn. |

---

## 2. Kiểm định chi tiết từng hạng mục kỹ thuật

| Mã | Hạng mục kiểm định | Trạng thái | Bằng chứng / Phương pháp kiểm tra |
|---|---|---|---|
| V-01 | Thu thập toàn văn bài viết gốc (7 mục chính + 1 mục phụ) | `VERIFIED` | Tải trực tiếp HTML (459 007 B, SHA-256 `ade6310a...`), trích xuất bản đối chiếu 610 dòng tại [`article_en_2026-12-23.md`](../01_Documentation/00_Source_Research/source_snapshot/article_en_2026-12-23.md). |
| V-02 | Thu thập toàn bộ hình ảnh kỹ thuật gốc | `VERIFIED` | Tải đủ 14/14 ảnh độ phân giải gốc (`09_Images/original/`), tạo `SHA256SUMS` và đối chiếu trực quan. |
| V-03 | Bảo toàn mã nguồn Arduino gốc (`Original_Code` – 6 servo) | `VERIFIED` | 314 dòng nguyên văn, khóa SHA-256 `6647a646...` kiểm tra tự động không đổi. |
| V-04 | Thu thập tệp MIT App Inventor (`.aia` / `.apk`) | `BLOCKED` | Endpoint `?wpdmdl=4911` khóa quyền tải thành viên. Đã đặc tả đầy đủ giao thức 5 thanh trượt (`s1..s5`) + cờ tương thích ngược APK 6 thanh trượt (`s6 -> Gripper`) tại [`03_Android_App/README.md`](../03_Android_App/README.md). |
| V-05 | Thu thập mô hình 3D STEP & STL (4 DOF) | `BLOCKED` | Chờ người dùng cung cấp tệp CAD/STL. |
| V-06 | Tài liệu hướng dẫn Việt hóa (`01_Documentation/`) | `VERIFIED` | 7 chương dịch sát nghĩa 100% + Phụ lục [`08_Cau_Hinh_4DOF_5Servo.md`](../01_Documentation/08_Cau_Hinh_4DOF_5Servo.md), 0 liên kết hỏng. |
| V-07 | Mã nguồn chuẩn 4 DOF / 5 Servo (`Documented_Code`) & Kiểm thử C++ | `VERIFIED` | Biên dịch `arduino:avr:uno` (`7376 B` Flash, `749 B` SRAM) & `mega` 0 warning; bộ test `g++ -std=c++17` (`test_arduino_phase3.cpp`) PASS cả 5 test (khởi tạo `D5..D9`, giải phóng `D10`, khớp 129/129 sự kiện trục chung với `Original_Code`, kiểm tra biên 50 bước & Bluetooth). |
| V-08 | Mô hình FreeCAD tham số (`.FCStd`) & lắp ráp | `BLOCKED` | Chờ V-05. |
| V-09 | Xuất tệp trung gian `STEP` từ FreeCAD | `BLOCKED` | Chờ V-08. |
| V-10 | Bản vẽ kỹ thuật 2D (`PDF`, `DXF`) chi tiết & cụm lắp | `BLOCKED` | Chờ V-08. |
| V-11 | Bộ tệp in 3D (`STL` / `3MF`) đã kiểm tra hình học & hướng dẫn in | `BLOCKED` | Chờ V-08. |
| V-12 | Danh sách linh kiện 4 DOF / 5 Servo (`BOM.xlsx`, `BOM.csv`) | `PARTIAL` | Đã tái tạo & kiểm tra tự động [`BOM.xlsx`](../04_Electronics/BOM.xlsx) và [`BOM.csv`](../04_Electronics/BOM.csv) cho `3×MG996R + 2×SG90` (13 chi tiết in 3D ở Sheet 2, công thức `SUM` ở Sheet 3). Giữ `PARTIAL` cho chiều dài bulông cụm kẹp (`[?]`). |
| V-13 | Sơ đồ nguyên lý, sơ đồ đấu nối 5 Servo & tính toán nguồn 5V | `VERIFIED` | Đã xuất mới [`Schematic_Diagram.svg`](../04_Electronics/Schematic_Diagram.svg)/[`.pdf`](../04_Electronics/Schematic_Diagram.pdf) và [`Wiring_Diagram.svg`](../04_Electronics/Wiring_Diagram.svg)/[`.pdf`](../04_Electronics/Wiring_Diagram.pdf) cho 5 servo (`D5..D9`, `D10` để trống), kiểm tra thị giác PNG `1600 px` không chồng lấp; định lượng 4 kịch bản dòng 5 servo (`0.245 A` / `0.780 A` / `2.990 A` / `7.690 A`). |
| V-14 | Cấu trúc repository, mô tả GitHub & liên kết nội bộ | `VERIFIED` | Đã cập nhật mô tả GitHub sang `(4 DOF, 5 servos, HC-05, MIT App Inventor)` và kiểm tra tự động 0 liên kết hỏng. |

---

## 3. Danh sách vấn đề chưa giải quyết (Open Issues sau PHASE 1)

1. **[OPEN-01 | BLOCKED]** Chưa có gói tệp `Robotic Arm 3D Model.STEP` và `Arduino Robot Arm - STL Files.zip` (10 tệp STL) từ Cults3D → Chặn PHASE 4 và PHASE 5.
2. **[OPEN-02 | BLOCKED]** Chưa có tệp dự án MIT App Inventor `.aia` gốc → Chưa xác nhận được chính xác các con số `MinValue` / `MaxValue` của 7 thanh trượt trong ứng dụng.
3. **[OPEN-03 | HARDWARE VERIFICATION]** Tốc độ baud `38400` trong code gốc của tác giả khác với baud chế độ dữ liệu mặc định `9600` của đa số module HC-05 thương mại → Cần ghi chú rõ quy trình kiểm tra/cấu hình AT trong tài liệu PHASE 2, PHASE 3 và PHASE 6.
4. **[OPEN-04 | HARDWARE VERIFICATION]** Mâu thuẫn liên kết mua hàng `Arduino Mega` trong bài viết với `SoftwareSerial Bluetooth(3, 4)` (chân D3 trên Mega không hỗ trợ RX của `SoftwareSerial`) → Bản faithful giữ nguyên Arduino UNO theo đúng sơ đồ mạch gốc và cảnh báo rõ cho người dùng Mega.
