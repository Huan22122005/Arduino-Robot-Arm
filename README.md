# Arduino-Robot-Arm

> **Dự án tái tạo kỹ thuật trung thực (Faithful Technical Reproduction) & Việt hóa toàn diện** dựa trên thiết kế cánh tay robot 5 bậc tự do điều khiển bằng điện thoại thông minh của **Dejan (HowToMechatronics)**.
>
> **Nguồn gốc:** [DIY Arduino Robot Arm with Smartphone Control – HowToMechatronics](https://howtomechatronics.com/projects/diy-arduino-robot-arm-with-smartphone-control/)

![Mô hình 3D và sản phẩm thực tế cánh tay robot Arduino](09_Images/original/Arduino-Robotic-Arm-3D-Printed.jpg)

---

## 1. Giới thiệu dự án

**Arduino-Robot-Arm** là hồ sơ kỹ thuật hoàn chỉnh nhằm tái tạo đúng thiết kế, kết cấu cơ khí, nguyên lý điện – điều khiển và phần mềm của cánh tay robot 5 bậc tự do (5 DOF + 1 cơ cấu kẹp song song) sử dụng Arduino, giao tiếp không dây qua Bluetooth **HC-05** và điều khiển/lập trình bước chạy tự động (`SAVE`, `RUN`, `PAUSE`, `RESET`, điều chỉnh tốc độ) từ ứng dụng Android xây dựng trên **MIT App Inventor**.

Nguyên tắc xuyên suốt của repository:
- **Trung thực với thiết kế gốc (Faithful Reproduction):** Giữ nguyên cấu hình 5 DOF / 6 servo, sơ đồ chân Arduino, giao thức truyền thông Bluetooth và kết cấu cơ khí của tác giả.
- **Minh bạch nguồn gốc dữ liệu:** Phân biệt rõ dữ liệu xác nhận từ tác giả `[A]`, dữ liệu đo từ CAD/STL gốc `[C]`, dữ liệu datasheet linh kiện `[D]`, dữ liệu suy luận có căn cứ `[I]`, dữ liệu cần đo thực tế `[M]` và thông số chưa xác định `[?]`. Không tự bịa kích thước cơ khí hoặc thông số kỹ thuật.

### Trạng thái triển khai hiện tại
Repository được triển khai theo 7 giai đoạn kiểm soát chất lượng chặt chẽ (chi tiết tại [`01_Documentation/PROJECT_PLAN.md`](01_Documentation/PROJECT_PLAN.md) và [`10_Validation/VALIDATION_REPORT.md`](10_Validation/VALIDATION_REPORT.md)):

| Giai đoạn | Nội dung | Trạng thái |
|---|---|---|
| **PHASE 1** | Nghiên cứu nguồn gốc, thu thập tài nguyên & phân tích khả năng tái tạo | **Hoàn tất phần truy cập mở (`PARTIAL` – chờ tệp CAD/App bị khóa)** |
| **PHASE 2** | Việt hóa toàn bộ tài liệu hướng dẫn theo từng chương | **`VERIFIED` (7 chương + ghi chú kỹ thuật tách biệt)** |
| **PHASE 3** | Mã nguồn Arduino (`Original_Code` + `Documented_Code`) | **`VERIFIED` (Biên dịch + Kiểm thử tương đương hành vi 249/249 sự kiện + Kiểm tra 7 nhóm lỗi)** |
| **PHASE 4** | Dựng mô hình CAD tham số & lắp ráp trên FreeCAD | `BLOCKED` (Chờ tệp STEP/STL gốc từ Cults3D) |
| **PHASE 5** | Bản vẽ kỹ thuật 2D (`PDF`/`DXF`) & Hồ sơ in 3D (`STL`/`3MF`) | `BLOCKED` (Phụ thuộc PHASE 4) |
| **PHASE 6** | Sơ đồ điện, tính toán công suất nguồn & Danh mục linh kiện (`BOM`) | **`VERIFIED` phần Điện & Nguồn (`PARTIAL` chiều dài vít M4 chờ STEP)** |
| **PHASE 7** | Kiểm định tổng thể & hoàn thiện repository | `PARTIAL` |

---

## 2. Thông số kỹ thuật cố định

| Hạng mục | Thông số thiết kế gốc | Ghi chú xác thực |
|---|---|---|
| **Bậc tự do cơ khí** | **5 DOF** (Waist, Shoulder, Elbow, Wrist Roll, Wrist Pitch) + **1 Gripper** | Không nhầm lẫn 5 DOF với 6 servo |
| **Tổng số động cơ servo** | **6 servo** (3 × **MG996R** + 3 × **SG90**) | Xác nhận từ bài viết, sơ đồ mạch & ảnh render `[A]` |
| **Phân bổ servo & chân Arduino** | `D5`: Waist (MG996R, góc đầu `90°`)<br>`D6`: Shoulder (MG996R, góc đầu `150°`)<br>`D7`: Elbow (MG996R, góc đầu `35°`)<br>`D8`: Wrist Roll (SG90, góc đầu `140°`)<br>`D9`: Wrist Pitch (SG90, góc đầu `85°`)<br>`D10`: Gripper (SG90, góc đầu `80°`) | Xác nhận từ code gốc, sơ đồ mạch & App Inventor Designer `[A]` |
| **Bộ điều khiển** | **Arduino UNO** (trên sơ đồ đấu nối gốc) | *Lưu ý:* Nếu dùng Arduino Mega, chân `D3` không hỗ trợ `SoftwareSerial` RX |
| **Giao tiếp không dây** | Module Bluetooth **HC-05** (`D3` = Arduino RX, `D4` = Arduino TX qua cầu chia áp `1 kΩ / 2 kΩ`, tốc độ `38400` baud) | Xác nhận từ code & sơ đồ gốc `[A]` |
| **Nguồn cấp động lực** | Nguồn DC **5 V ngoài độc lập** (chung `GND` với Arduino; **không** cấp nguồn 6 servo từ chân 5V của Arduino) | Bài gốc ghi `>= 2 A` `[A]`; phân tích tải thực khuyến nghị **`5V 5A–6A`** ([`POWER_SUPPLY_ANALYSIS.md`](04_Electronics/POWER_SUPPLY_ANALYSIS.md)) |
| **Chi tiết in 3D** | **14 chi tiết nhựa** in từ **10 tệp STL** + trợ lực khớp vai bằng dây chun/lò xo + bulông/đai ốc **M4** cho cụm kẹp | Xác nhận từ `Arduino-Robot-Arm-Parts.jpg` & bài viết `[A]` |
| **Bộ nhớ chương trình bước** | Tối đa **50 bước** (`servo01SP[50]` .. `servo06SP[50]`) trong SRAM | Xác nhận từ code gốc `[A]` |

![Sơ đồ đấu nối dây thực tế](09_Images/generated/Wiring_Diagram.png)

---

## 3. Cấu trúc Repository

```text
Arduino-Robot-Arm/
├── README.md                  # Tổng quan dự án, thông số kỹ thuật & điều hướng tài liệu
├── LICENSE                    # Ghi công bản quyền tác giả gốc & giấy phép phần đóng góp kỹ thuật
├── CHANGELOG.md               # Nhật ký thay đổi qua từng giai đoạn & theo dõi chỉnh sửa
├── 01_Documentation/          # Hồ sơ nghiên cứu nguồn (00_Source_Research/), kế hoạch & bản dịch tiếng Việt
├── 02_Arduino/                # Original_Code/ (nguyên bản 100%) & Documented_Code/ (chú thích tiếng Việt)
├── 03_Android_App/            # Đặc tả ứng dụng MIT App Inventor, giao thức Bluetooth & khu vực đặt file .aia
├── 04_Electronics/            # Sơ đồ nguyên lý/đấu nối (SVG/PDF), phân tích nguồn 5V & BOM (BOM.csv, BOM.xlsx)
├── 05_FreeCAD/                # Mô hình CAD tham số (.FCStd) và macro dựng hình (PHASE 4)
├── 06_2D_Drawings/            # Bản vẽ chế tạo chi tiết & bản vẽ lắp xuất PDF/DXF (PHASE 5)
├── 07_3D_Models/              # Tệp CAD/STEP/STL gốc (Original_Source/) và tệp STEP xuất chuẩn
├── 08_Manufacturing/          # Tệp STL/3MF in 3D đã kiểm tra hình học & hướng dẫn thông số in/lắp ráp
├── 09_Images/                 # 14 hình ảnh gốc (original/) & bản vẽ kết xuất độ phân giải cao (generated/)
└── 10_Validation/             # Báo cáo kiểm định chất lượng (VALIDATION_REPORT.md) & bộ test C++
```

---

## 4. Hướng dẫn cài đặt phần mềm & nạp mã nguồn

1. **Chuẩn bị phần mềm:** Arduino IDE (1.8.x / 2.x) hoặc `arduino-cli` kèm core `arduino:avr` và thư viện chuẩn `Servo` + `SoftwareSerial`.
2. **Chọn một trong hai phiên bản tương đương hành vi 100%:**
   - **Bản A – Nguyên bản tác giả:** [`02_Arduino/Original_Code/Arduino_Robot_Arm_Original/Arduino_Robot_Arm_Original.ino`](02_Arduino/Original_Code/Arduino_Robot_Arm_Original/Arduino_Robot_Arm_Original.ino)
   - **Bản B – Tài liệu hóa tiếng Việt & chia module:** [`02_Arduino/Documented_Code/Arduino_Robot_Arm_Documented/Arduino_Robot_Arm_Documented.ino`](02_Arduino/Documented_Code/Arduino_Robot_Arm_Documented/Arduino_Robot_Arm_Documented.ino)
3. **Biên dịch bằng dòng lệnh (tùy chọn):**
   ```bash
   arduino-cli compile --fqbn arduino:avr:uno --warnings all 02_Arduino/Documented_Code/Arduino_Robot_Arm_Documented
   ```
4. **An toàn nguồn & Cấu hình HC-05 (`38400` baud):** Ngắt nguồn ngoài 5V trước khi cắm USB nạp code, và đồng bộ HC-05 bằng lệnh `AT+UART=38400,0,0` nếu module mặc định ở `9600` baud. Xem đầy đủ tại [`02_Arduino/BUILD_AND_UPLOAD_GUIDE.md`](02_Arduino/BUILD_AND_UPLOAD_GUIDE.md).

---

## 5. Tóm tắt quy trình lắp ráp cơ khí & đấu nối điện

1. **Trục 1 (Waist):** Gắn servo MG996R đầu tiên vào đế `Base` bằng vít đi kèm servo; bắt đĩa tròn (round horn) vào trục servo, đặt cụm `Waist` lên trên và cố định vào round horn bằng 2 vít.
2. **Trục 2 & 3 (Shoulder & Elbow):** Lắp các servo MG996R tiếp theo, cố định round horn vào khâu kế tiếp (`Arm 01`, `Arm 02 v3`) rồi bắt bulông trục chính. Bổ sung dây chun (rubber band) hoặc lò xo trợ lực tại khớp vai (Shoulder) để giảm tải tĩnh.
3. **Trục 4, 5 & Cụm kẹp (Wrist Roll, Wrist Pitch & Gripper):** Lắp 3 servo SG90 cho cổ tay xoay, cổ tay gập và tay kẹp; lắp cơ cấu bánh răng (`gear1`, `gear2`), 4 thanh liên kết (`grip link 1`) và 2 má kẹp (`Gripper 1`) trên `Gripper base` bằng bulông và đai ốc **M4**.
4. **Đấu nối điện:** Cấp nguồn **5 V DC ngoài** cho toàn bộ 6 servo, nối chung `GND` với Arduino UNO; đấu dây tín hiệu servo vào `D5..D10`; đấu HC-05 vào `D3` (RX) và `D4` (TX qua cầu chia áp `1 kΩ / 2 kΩ`).

*(Xem chi tiết tại [`01_Documentation/04_Lap_Rap.md`](01_Documentation/04_Lap_Rap.md), [`04_Electronics/WIRING_AND_PINOUT.md`](04_Electronics/WIRING_AND_PINOUT.md) và [`04_Electronics/POWER_SUPPLY_ANALYSIS.md`](04_Electronics/POWER_SUPPLY_ANALYSIS.md)).*

---

## 6. Hướng dẫn điều khiển

1. Cấp nguồn 5 V cho hệ thống; cánh tay tự động đưa 6 servo về vị trí khởi tạo (`90°`, `150°`, `35°`, `140°`, `85°`, `80°`).
2. Mở ứng dụng **Arduino Robot Arm Control** trên điện thoại Android, nhấn **Connect** và chọn module **HC-05** đã ghép đôi.
3. **Chế độ thủ công:** Kéo 6 thanh trượt (`Waist`, `Shoulder`, `Elbow`, `Wrist Roll`, `Wrist Pitch`, `Grip`) để di chuyển từng khớp.
4. **Chế độ tự động:**
   - Nhấn **SAVE** sau mỗi tư thế để ghi bước vào bộ nhớ (lưu ít nhất **2 bước** và tối đa **50 bước**).
   - Nhấn **RUN** để cánh tay lặp lại chuỗi bước đã lưu; điều chỉnh tốc độ chuyển động bằng thanh trượt **Speed**.
   - Nhấn **PAUSE** (nút RUN đổi tên khi đang chạy) để tạm dừng, nhấn **RUN** để tiếp tục, hoặc nhấn **RESET** để xóa toàn bộ các bước đã lưu.

---

## 7. Liên kết tài liệu nội bộ

- **Tài liệu hướng dẫn Việt hóa (7 chương):** [`01_Documentation/README.md`](01_Documentation/README.md)
  - [Chương 1 – Lời mở đầu & Tổng quan](01_Documentation/01_Tong_Quan.md)
  - [Chương 2 – Mô hình 3D Cánh tay Robot Arduino](01_Documentation/02_Mo_Hinh_3D.md)
  - [Chương 3 – In 3D Cánh tay Robot](01_Documentation/03_In_3D.md)
  - [Chương 4 – Lắp ráp Cánh tay Robot](01_Documentation/04_Lap_Rap.md)
  - [Chương 5 – Sơ đồ Mạch điện](01_Documentation/05_So_Do_Mach_Dien.md)
  - [Chương 6 – Mã nguồn Arduino (Phần đầu)](01_Documentation/06_Ma_Nguon_Arduino.md)
  - [Chương 7 – Ứng dụng Android & Mã nguồn Hoàn chỉnh](01_Documentation/07_Ung_Dung_Android_Va_Ma_Nguon_Hoan_Chinh.md)
- **Mã nguồn Arduino & Giao thức (`02_Arduino/`):** [`02_Arduino/README.md`](02_Arduino/README.md)
  - [Bản A – Mã nguồn nguyên bản (`Original_Code`)](02_Arduino/Original_Code/README.md)
  - [Bản B – Mã nguồn tài liệu hóa tiếng Việt (`Documented_Code`)](02_Arduino/Documented_Code/README.md)
  - [Đặc tả Giao thức Bluetooth (`BLUETOOTH_PROTOCOL.md`)](02_Arduino/BLUETOOTH_PROTOCOL.md)
  - [Hướng dẫn Biên dịch, Nạp & Cấu hình HC-05 (`BUILD_AND_UPLOAD_GUIDE.md`)](02_Arduino/BUILD_AND_UPLOAD_GUIDE.md)
  - [Báo cáo Kiểm tra 7 Hạng mục Kỹ thuật (`CODE_AUDIT_AND_ISSUES.md`)](02_Arduino/CODE_AUDIT_AND_ISSUES.md)
- **Hồ sơ Điện tử & Danh mục Linh kiện (`04_Electronics/`):** [`04_Electronics/README.md`](04_Electronics/README.md)
  - [Danh mục Linh kiện Excel (`BOM.xlsx`)](04_Electronics/BOM.xlsx) & [CSV (`BOM.csv`)](04_Electronics/BOM.csv)
  - [Sơ đồ Nguyên lý (`Schematic_Diagram.pdf`)](04_Electronics/Schematic_Diagram.pdf) & [Sơ đồ Đấu nối (`Wiring_Diagram.pdf`)](04_Electronics/Wiring_Diagram.pdf)
  - [Đặc tả Đấu nối & Checklist Đo kiểm (`WIRING_AND_PINOUT.md`)](04_Electronics/WIRING_AND_PINOUT.md)
  - [Phân tích Công suất & Dòng Nguồn 5V (`POWER_SUPPLY_ANALYSIS.md`)](04_Electronics/POWER_SUPPLY_ANALYSIS.md)
- [Kiểm kê tài nguyên nguồn (`SOURCE_INVENTORY.md`)](01_Documentation/00_Source_Research/SOURCE_INVENTORY.md)
- [Phân tích khả năng tái tạo & lỗ hổng dữ liệu (`REPRODUCIBILITY_ANALYSIS.md`)](01_Documentation/00_Source_Research/REPRODUCIBILITY_ANALYSIS.md)
- [Kế hoạch thực hiện 7 giai đoạn (`PROJECT_PLAN.md`)](01_Documentation/PROJECT_PLAN.md)
- [Đặc tả giao thức Android App (`03_Android_App`)](03_Android_App/README.md)
- [Danh mục hình ảnh (`09_Images`)](09_Images/README.md)
- [Báo cáo kiểm định chất lượng (`VALIDATION_REPORT.md`)](10_Validation/VALIDATION_REPORT.md)

---

## 8. Nguồn tham khảo & Ghi công

- **Bài viết & thiết kế gốc:** Dejan Nedelkovski, *DIY Arduino Robot Arm with Smartphone Control*, HowToMechatronics — https://howtomechatronics.com/projects/diy-arduino-robot-arm-with-smartphone-control/
- **Mô hình 3D & STL gốc của tác giả:** Cults3D — https://cults3d.com/en/3d-model/various/arduino-based-robot-arm-howtomechatronics
- **MIT App Inventor:** https://appinventor.mit.edu/
