# CHANGELOG

Mọi thay đổi qua từng giai đoạn (PHASE 1 → PHASE 7) và mọi khác biệt so với tài liệu/mã nguồn gốc (nếu có trong các bản mở rộng tách biệt) đều được ghi nhận tại đây. Bản gốc (`02_Arduino/Original_Code/`) **không bao giờ** bị chỉnh sửa hoặc ghi đè.

---

## [0.5.0] - 2026-12-24 — Chuẩn hóa Cấu hình Repository sang 4 DOF, 5 Servos (`3 × MG996R + 2 × SG90`)

### Changed & Added
- Cập nhật mô tả (Description) trên GitHub `Huan22122005/Arduino-Robot-Arm` và `README.md` sang cấu hình mục tiêu **`4 DOF, 5 servos, HC-05, MIT App Inventor`** (4 bậc tự do Waist, Shoulder, Elbow, Wrist + 1 cơ cấu kẹp Gripper = 5 servo trên các chân `D5..D9`, giải phóng chân `D10`).
- Bảo toàn bất biến 100% mã nguồn 6 servo gốc tại `02_Arduino/Original_Code/` (SHA-256 `6647a646...`) và nội dung dịch nguyên văn `PHẦN I` của 7 chương bài viết gốc để đối chiếu.
- Bổ sung tài liệu đặc tả [`01_Documentation/08_Cau_Hinh_4DOF_5Servo.md`](01_Documentation/08_Cau_Hinh_4DOF_5Servo.md) đối chiếu chi tiết giữa bản 6 servo trong bài viết và bản 4 DOF / 5 Servo của repository.
- Nâng cấp `02_Arduino/Documented_Code/` lên v2.0 cho 5 servo (`D5..D9`, lệnh `s1..s5`, kèm cờ tùy chọn `WRIST_AXIS_IS_ROLL` và `ACCEPT_LEGACY_S6_FOR_GRIPPER`), giảm dung lượng trên Arduino UNO xuống `7 376 B` Flash (`22%`) và `749 B` SRAM (`36%`); cập nhật & chạy PASS toàn bộ 5 bài test C++ trong `10_Validation/tests/test_arduino_phase3.cpp`.
- Tái tạo `04_Electronics/BOM.csv`, `BOM.xlsx` (`3 × MG996R + 2 × SG90`, 13 chi tiết in 3D, bảng tính dòng 5 servo), bản vẽ vector `Schematic_Diagram.svg/.pdf/.png` (Rev 2.0), `Wiring_Diagram.svg/.pdf/.png`, `WIRING_AND_PINOUT.md` và `POWER_SUPPLY_ANALYSIS.md` (`0.245 A` nghỉ / `0.780 A` quay nhẹ / `2.990 A` giữ tải / `7.690 A` đỉnh khởi động → khuyến nghị nguồn `5V 5A`).

---

## [0.4.0] - 2026-12-23 — PHASE 6: Electrical Documentation and BOM

### Added
- Tạo danh mục linh kiện đồng bộ `04_Electronics/BOM.csv` và `04_Electronics/BOM.xlsx` (3 sheet: `1_BOM_Linh_Kien` gồm 14 hạng mục đủ 8 trường bắt buộc + nhãn nguồn dữ liệu `[A]/[D]/[I]/[M]/[?]`; `2_Chi_Tiet_In_3D_14pcs` thống kê 10 tệp STL -> 14 chi tiết nhựa; `3_Phan_Tich_Dong_Nguon_5V` kèm công thức Excel `SUM` tính dòng và công suất 5V) qua script `04_Electronics/scripts/generate_bom.py`.
- Thiết kế và kết xuất bản vẽ điện vector kỹ thuật `04_Electronics/Schematic_Diagram.svg` (`.pdf`, `.png`) và `04_Electronics/Wiring_Diagram.svg` (`.pdf`, `.png`) qua script `04_Electronics/scripts/generate_diagrams.py`, kiểm tra thị giác trực tiếp không chồng lấp nhãn.
- Bổ sung đặc tả đấu nối `04_Electronics/WIRING_AND_PINOUT.md` (netlist từng chân, chứng minh cầu chia áp `1kΩ/2kΩ -> 3.33V` & ngưỡng $V_{IH}=3.0V$, bảng màu dây servo các hãng, checklist đo đồng hồ vạn năng 7 bước).
- Bổ sung báo cáo phân tích nguồn `04_Electronics/POWER_SUPPLY_ANALYSIS.md` định lượng 4 kịch bản dòng (`0.255 A` nghỉ, `0.790 A` quay đơn nhẹ, `3.110 A` nâng tải + kẹp vật, `8.340 A` đỉnh khởi động `setup()`), chứng minh giới hạn của nguồn `5V 2A` và khuyến nghị nguồn ổn áp `5V 5A–6A`.

### Blocked Items Remaining
- **PHASE 4 (`05_FreeCAD`) & PHASE 5 (`06_2D_Drawings`, `08_Manufacturing`)**: Người dùng xác nhận hiện chưa có tệp CAD/STL gốc từ Cults3D → giữ nguyên trạng thái `BLOCKED`, tuân thủ tuyệt đối nguyên tắc không tự bịa hoặc phỏng đoán kích thước cơ khí từ ảnh.

---

## [0.3.0] - 2026-12-23 — PHASE 3: Arduino Code

### Added
- Xây dựng phiên bản `02_Arduino/Documented_Code/Arduino_Robot_Arm_Documented/` chia làm 4 tệp module chuẩn Arduino (`Arduino_Robot_Arm_Documented.ino`, `RobotArmConfig.h`, `RobotArmController.h`, `RobotArmController.cpp`), bổ sung chú thích tiếng Việt Doxygen đầy đủ cho từng hàm/hằng số/biến và bảo toàn 100% hành vi thời gian thực của `Original_Code` (giảm dung lượng Flash trên UNO từ `8 472 B` xuống `7 568 B`).
- Xây dựng bộ kiểm thử mô phỏng C++ tự động trên host `10_Validation/tests/test_arduino_phase3.cpp` (kèm mock `Arduino.h`, `Servo.h`, `SoftwareSerial.h`), chứng minh tương đương hành vi bit-for-bit (249/249 sự kiện phần cứng) giữa `Original_Code` và `Documented_Code`, đồng thời kiểm chứng thực nghiệm các kịch bản biên.
- Bổ sung tài liệu đặc tả giao thức Bluetooth `02_Arduino/BLUETOOTH_PROTOCOL.md` (định thời `38400 8N1` + `setTimeout(1)`, tập lệnh đầy đủ, sơ đồ máy trạng thái Mermaid).
- Bổ sung hướng dẫn biên dịch, nạp chương trình, an toàn nguồn 5V ngoài và cấu hình lệnh AT `AT+UART=38400,0,0` cho HC-05 tại `02_Arduino/BUILD_AND_UPLOAD_GUIDE.md`.
- Bổ sung báo cáo kiểm tra đầy đủ 7 nhóm vấn đề kỹ thuật tại `02_Arduino/CODE_AUDIT_AND_ISSUES.md` (giới hạn góc servo, tràn mảng 50 bước, cắt/dính gói Bluetooth, điều kiện biên `SAVE/RUN/PAUSE/RESET`, tốc độ tay vs tự động, chuyển động tuần tự blocking, xung khởi tạo `attach()`), kèm phụ lục đoạn mã phòng vệ tham khảo tách biệt, không ghi đè `Original_Code`.

---

## [0.2.0] - 2026-12-23 — PHASE 2: Vietnamese Documentation

### Added
- Dịch sát nghĩa 100% toàn bộ nội dung bài viết gốc sang tiếng Việt thành 7 tệp chương độc lập tại `01_Documentation/`:
  - `01_Tong_Quan.md` (Lời mở đầu, Mục lục gốc, Video YouTube gốc `_B3gWd3A_SI`, Tổng quan)
  - `02_Mo_Hinh_3D.md` (Thiết kế SolidWorks 5 DOF, phân bổ 3×MG996R + 3×SG90, liên kết Cults3D)
  - `03_In_3D.md` (Quá trình in Creality CR-10 & kiểm kê 14 chi tiết nhựa in 3D)
  - `04_Lap_Rap.md` (Lắp ráp đế, khớp vai, dây chun trợ lực, tay kẹp bulông M4 & căn góc servo)
  - `05_So_Do_Mach_Dien.md` (Sơ đồ mạch gốc, bảng chân chi tiết, cầu chia áp 1kΩ/2kΩ, liên kết linh kiện)
  - `06_Ma_Nguon_Arduino.md` (Khai báo thư viện, biến, `setup()`, đọc `Bluetooth.readString()`)
  - `07_Ung_Dung_Android_Va_Ma_Nguon_Hoan_Chinh.md` (MIT App Inventor UI & Blocks, giải thích phần code còn lại & toàn văn 314 dòng code gốc)
- Tạo mục lục điều hướng tài liệu tại `01_Documentation/README.md`, tách biệt cứng `PHẦN I` (bản dịch gốc không chỉnh sửa) và `PHẦN II` (ghi chú kỹ thuật bổ sung).
- Cập nhật `README.md` và `10_Validation/VALIDATION_REPORT.md` (trạng thái `PHASE 2` và `V-06` chuyển sang `VERIFIED` sau khi chạy kiểm định tự động).

---

## [0.1.0] - 2026-12-23 — PHASE 1: Research and Resource Collection

### Added
- Khởi tạo repository private `Huan22122005/Arduino-Robot-Arm` với đầy đủ cấu trúc 10 thư mục chuẩn (`01_Documentation` .. `10_Validation`).
- Thu thập và lưu trữ nguyên trạng bản trích nội dung bài viết gốc tại `01_Documentation/00_Source_Research/source_snapshot/article_en_2026-12-23.md`.
- Thu thập đầy đủ 14 hình ảnh kỹ thuật gốc độ phân giải gốc từ bài viết vào `09_Images/original/` kèm bảng băm kiểm tra `SHA256SUMS` và danh mục `09_Images/README.md`.
- Trích xuất nguyên văn mã nguồn Arduino hoàn chỉnh (314 dòng, SHA-256: `6647a646a600a89d170c451a749cbc3365d6197a92d9e0b5136c20a03166f3c1`) vào `02_Arduino/Original_Code/Arduino_Robot_Arm_Original/Arduino_Robot_Arm_Original.ino` và kiểm chứng biên dịch thành công trên `arduino:avr:uno` và `arduino:avr:mega` bằng `arduino-cli` 1.6.1 (`Servo` 1.3.0).
- Lập hồ sơ kiểm kê nguồn `01_Documentation/00_Source_Research/SOURCE_INVENTORY.md`.
- Lập phân tích khả năng tái tạo, phân loại nguồn gốc dữ liệu (`[A]`, `[C]`, `[I]`, `[D]`, `[M]`, `[?]`), mâu thuẫn tài liệu và 10 phát hiện kỹ thuật trên mã nguồn tại `01_Documentation/00_Source_Research/REPRODUCIBILITY_ANALYSIS.md`.
- Lập kế hoạch triển khai 7 giai đoạn tại `01_Documentation/PROJECT_PLAN.md`.
- Lập báo cáo kiểm định chất lượng ban đầu tại `10_Validation/VALIDATION_REPORT.md`.

### Blocked / Open Items Recorded
- Gói CAD/STL gốc (`Arduino Robot Arm - STL Files.zip` gồm 10 file STL + `Robotic Arm 3D Model.STEP`) trên Cults3D bị chặn bởi cổng chống bot Cloudflare / yêu cầu tài khoản tải hợp pháp → cần người dùng cung cấp vào `07_3D_Models/Original_Source/` trước khi thực hiện PHASE 4 & PHASE 5.
- Tệp dự án MIT App Inventor gốc (`?wpdmdl=4911`, 24.85 KB) trên HowToMechatronics bị khóa quyền tải thành viên → cần người dùng cung cấp vào `03_Android_App/Original/` để xác nhận `MinValue`/`MaxValue` từng slider.
