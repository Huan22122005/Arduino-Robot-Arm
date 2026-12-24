# Arduino-Robot-Arm

> **Faithful reproduction & Vietnamese documentation of the HowToMechatronics DIY Arduino Robot Arm (4 DOF, 5 servos, HC-05, MIT App Inventor)**
>
> **Nguồn tham khảo gốc:** [DIY Arduino Robot Arm with Smartphone Control – Dejan (HowToMechatronics)](https://howtomechatronics.com/projects/diy-arduino-robot-arm-with-smartphone-control/)

![Mô hình sản phẩm thực tế cánh tay robot Arduino](09_Images/original/Arduino-Robotic-Arm-3D-Printed.jpg)

---

## 1. Giới thiệu Dự án

**Arduino-Robot-Arm** là repository kỹ thuật hoàn chỉnh tái tạo và Việt hóa dự án cánh tay robot in 3D điều khiển không dây qua Bluetooth **HC-05** bằng ứng dụng Android (**MIT App Inventor**) của tác giả **Dejan (HowToMechatronics)**, được chuẩn hóa theo cấu hình mục tiêu **4 bậc tự do (4 DOF) + 1 cơ cấu kẹp = 5 động cơ servo (`3 × MG996R + 2 × SG90`)**:

- **Cấu hình chuẩn triển khai của Repository (`4 DOF, 5 Servos`):**
  - 3 khớp chính chịu tải (**Waist**, **Shoulder**, **Elbow**): `3 × MG996R` (`D5`, `D6`, `D7`).
  - 1 khớp cổ tay đơn (**Wrist**) + 1 cơ cấu tay kẹp song song (**Gripper**): `2 × SG90` (`D8`, `D9`).
  - Giao tiếp Bluetooth **HC-05** (`D3` RX, `D4` TX qua cầu chia áp `1 kΩ / 2 kΩ`, `38400` baud) & chế độ lập trình dạy bước tự động (`SAVE`, `RUN`, `PAUSE`, `RESET`, điều chỉnh tốc độ `Speed`).
- **Bảo toàn tư liệu lịch sử của tác giả:**
  - Toàn bộ bản dịch sát nghĩa bài viết gốc (7 chương) giữ nguyên 100% nội dung gốc trong `PHẦN I` (kèm phụ lục đối chiếu chi tiết sang bản 4 DOF / 5 Servo tại [`01_Documentation/08_Cau_Hinh_4DOF_5Servo.md`](01_Documentation/08_Cau_Hinh_4DOF_5Servo.md)), và mã nguồn 6 servo nguyên bản được lưu khóa mã băm SHA-256 tại [`02_Arduino/Original_Code/`](02_Arduino/Original_Code/).

### Trạng thái Triển khai theo Giai đoạn

| Giai đoạn | Nội dung | Trạng thái |
|---|---|---|
| **PHASE 1** | Nghiên cứu nguồn gốc, thu thập tài nguyên & phân tích khả năng tái tạo | **Hoàn tất phần truy cập mở (`PARTIAL` – chờ tệp CAD/App bị khóa)** |
| **PHASE 2** | Việt hóa toàn bộ tài liệu hướng dẫn (7 chương gốc + Phụ lục cấu hình 4 DOF / 5 Servo) | **`VERIFIED`** |
| **PHASE 3** | Mã nguồn Arduino (`Documented_Code` 4 DOF / 5 Servo + `Original_Code` lưu trữ đối chiếu) | **`VERIFIED` (Biên dịch + Bộ kiểm thử C++ 5 kịch bản PASS)** |
| **PHASE 4** | Dựng mô hình CAD tham số & lắp ráp trên FreeCAD | `BLOCKED` (Chờ tệp CAD/STL 4 DOF) |
| **PHASE 5** | Bản vẽ kỹ thuật 2D (`PDF`/`DXF`) & Hồ sơ in 3D (`STL`/`3MF`) | `BLOCKED` (Phụ thuộc PHASE 4) |
| **PHASE 6** | Sơ đồ điện, tính toán công suất nguồn & Danh mục linh kiện (`BOM` 4 DOF / 5 Servo) | **`VERIFIED` phần Điện & Nguồn (`PARTIAL` chiều dài vít chờ CAD)** |
| **PHASE 7** | Kiểm định tổng thể & hoàn thiện repository | `PARTIAL` |

---

## 2. Thông số Kỹ thuật Chuẩn (4 DOF, 5 Servos)

| Hạng mục | Thông số cấu hình chuẩn | Ghi chú xác thực |
|---|---|---|
| **Bậc tự do cơ khí** | **4 DOF** (Waist, Shoulder, Elbow, Wrist) + **1 Gripper** | Không nhầm lẫn 4 DOF với 5 servo |
| **Tổng số động cơ servo** | **5 servo** (**3 × `MG996R`** + **2 × `SG90`**) | Chuẩn hóa theo [`08_Cau_Hinh_4DOF_5Servo.md`](01_Documentation/08_Cau_Hinh_4DOF_5Servo.md) |
| **Phân bổ servo & chân Arduino** | `D5` (`s1`): **Waist** (`MG996R`, góc đầu `90°`, trễ tay `20 ms/°`)<br>`D6` (`s2`): **Shoulder** (`MG996R`, góc đầu `150°`, trễ tay `50 ms/°`)<br>`D7` (`s3`): **Elbow** (`MG996R`, góc đầu `35°`, trễ tay `30 ms/°`)<br>`D8` (`s4`): **Wrist** (`SG90`, góc đầu `85°` Pitch / tùy chọn `140°` Roll, `30 ms/°`)<br>`D9` (`s5`): **Gripper** (`SG90`, góc đầu `80°`, trễ tay `30 ms/°`)<br>*(Chân `D10` để trống không kết nối)* | Đã kiểm chứng biên dịch & mô phỏng C++ (`test_arduino_phase3.cpp`) |
| **Bộ điều khiển** | **Arduino UNO R3** (ATmega328P, 5V, 16 MHz) | *Lưu ý:* Trên Arduino Mega, chân `D3` không hỗ trợ `SoftwareSerial` RX |
| **Giao tiếp không dây** | Module Bluetooth **HC-05** (`D3` = Arduino RX ← HC-05 TXD; `D4` = Arduino TX → cầu chia áp `1 kΩ / 2 kΩ` → HC-05 RXD `3.33V`; tốc độ `38400` baud) | Xác nhận từ sơ đồ & code gốc `[A]` |
| **Nguồn cấp động lực** | Nguồn DC **5 V ngoài độc lập** (chung `GND` với Arduino; **cấm** lấy nguồn 5 servo từ chân 5V của Arduino) | Bài gốc ghi `>= 2 A`; tính dòng thực tế 5 servo khuyến nghị **`5V 5A`** ([`POWER_SUPPLY_ANALYSIS.md`](04_Electronics/POWER_SUPPLY_ANALYSIS.md)) |
| **Chi tiết cơ khí & in 3D** | **13 chi tiết nhựa** (9 mã chi tiết cho bản 4 DOF) + dây chun/lò xo trợ lực khớp vai + bulông/đai ốc **M4** (hoặc M3 theo lỗ gốc 3 mm) cho cụm kẹp | Xem Sheet 2 của [`BOM.xlsx`](04_Electronics/BOM.xlsx) |
| **Bộ nhớ chương trình bước** | Tối đa **50 bước** (`servo01SP[50] .. servo05SP[50]` = `500 B` SRAM) | Chiếm tổng cộng `36%` SRAM trên Arduino UNO |

![Sơ đồ đấu nối dây thực tế 4 DOF / 5 Servo](09_Images/generated/Wiring_Diagram.png)

---

## 3. Cấu trúc Repository

```text
Arduino-Robot-Arm/
├── README.md                  # Tổng quan dự án (4 DOF, 5 Servos), thông số kỹ thuật & điều hướng
├── LICENSE                    # Ghi công bản quyền tác giả gốc & giấy phép phần đóng góp kỹ thuật
├── CHANGELOG.md               # Nhật ký thay đổi qua từng giai đoạn phát triển
├── 01_Documentation/          # Bản dịch tiếng Việt 7 chương gốc + Phụ lục cấu hình 4 DOF / 5 Servo
├── 02_Arduino/                # Documented_Code/ (4 DOF / 5 Servo chuẩn) & Original_Code/ (6 servo gốc)
├── 03_Android_App/            # Đặc tả ứng dụng MIT App Inventor 5 slider (s1..s5) & tương thích APK cũ
├── 04_Electronics/            # Sơ đồ nguyên lý/đấu nối 5 servo (SVG/PDF), nguồn 5V & BOM (BOM.csv, BOM.xlsx)
├── 05_FreeCAD/                # Mô hình CAD tham số (.FCStd) 4 DOF (PHASE 4 - đang chờ file CAD)
├── 06_2D_Drawings/            # Bản vẽ chế tạo chi tiết & bản vẽ lắp xuất PDF/DXF (PHASE 5)
├── 07_3D_Models/              # Tệp CAD/STEP/STL gốc (Original_Source/) và tệp STEP xuất chuẩn
├── 08_Manufacturing/          # Tệp STL/3MF in 3D & hướng dẫn thông số in/lắp ráp
├── 09_Images/                 # 14 hình ảnh gốc (original/) & bản vẽ điện 5 servo độ phân giải cao (generated/)
└── 10_Validation/             # Báo cáo kiểm định chất lượng (VALIDATION_REPORT.md) & bộ test C++
```

---

## 4. Hướng dẫn Cài đặt Phần mềm & Nạp Mã nguồn

1. **Chuẩn bị phần mềm:** Arduino IDE (1.8.x / 2.x) hoặc `arduino-cli` kèm core `arduino:avr` và thư viện chuẩn `Servo` + `SoftwareSerial`.
2. **Mở phiên bản chuẩn 4 DOF / 5 Servo:**
   - [`02_Arduino/Documented_Code/Arduino_Robot_Arm_Documented/Arduino_Robot_Arm_Documented.ino`](02_Arduino/Documented_Code/Arduino_Robot_Arm_Documented/Arduino_Robot_Arm_Documented.ino)
   - *(Tùy chọn trong [`RobotArmConfig.h`](02_Arduino/Documented_Code/Arduino_Robot_Arm_Documented/RobotArmConfig.h): đổi `WRIST_AXIS_IS_ROLL` sang `1` nếu lắp cổ tay kiểu xoay dọc, hoặc đổi `ACCEPT_LEGACY_S6_FOR_GRIPPER` sang `1` nếu dùng trực tiếp APK 6 thanh trượt cũ).*
3. **Biên dịch bằng dòng lệnh:**
   ```bash
   arduino-cli compile --fqbn arduino:avr:uno --warnings all 02_Arduino/Documented_Code/Arduino_Robot_Arm_Documented
   ```
4. **An toàn nguồn & Cấu hình HC-05 (`38400` baud):** Ngắt nguồn ngoài `+5V_EXT` trước khi cắm USB máy tính, và cấu hình `AT+UART=38400,0,0` cho HC-05 theo [`02_Arduino/BUILD_AND_UPLOAD_GUIDE.md`](02_Arduino/BUILD_AND_UPLOAD_GUIDE.md).

---

## 5. Tóm tắt Quy trình Lắp ráp Cơ khí & Đấu nối Điện

1. **DOF 1 (Waist – `D5`):** Gắn servo `MG996R` đầu tiên vào đế `Base`; bắt đĩa tròn (*round horn*) vào trục ra và cố định bàn xoay `Waist` lên trên bằng 2 vít.
2. **DOF 2 & 3 (Shoulder – `D6` & Elbow – `D7`):** Lắp 2 servo `MG996R` cho khớp vai và khuỷu thông qua *round horn* bắt sẵn trên `Arm 01` và `Arm 02`. Móc dây chun trợ lực tại khớp vai để giảm mô-men tĩnh.
3. **DOF 4 & Cụm kẹp (Wrist – `D8` & Gripper – `D9`):** Lắp micro servo `SG90` thứ nhất cho khớp cổ tay đơn và `SG90` thứ hai trên `Gripper base` dẫn động cặp bánh răng (`gear1`, `gear2`), 4 thanh truyền (`grip link 1`) và 2 má kẹp (`Gripper 1`) bằng bulông & đai ốc **M4** (hoặc M3).
4. **Đấu nối điện:** Cấp nguồn **5 V DC ngoài (`5V 5A` khuyến nghị)** cho thanh nguồn 5 servo, nối chung `GND` với Arduino UNO; cắm 5 dây tín hiệu servo vào `D5..D9` (để trống `D10`); nối `HC-05` vào `D3` (RX) và `D4` (TX qua cầu chia áp `1 kΩ / 2 kΩ`).

---

## 6. Hướng dẫn Điều khiển

1. Cấp nguồn 5 V cho hệ thống; cánh tay tự động đưa 5 servo về tư thế chuẩn (`90°`, `150°`, `35°`, `85°`, `80°`).
2. Mở ứng dụng Android, nhấn **Connect** và chọn module **HC-05**.
3. **Chế độ thủ công:** Kéo 5 thanh trượt (`Waist`, `Shoulder`, `Elbow`, `Wrist`, `Grip` → gửi `s1..s5`) để điều khiển từng khớp.
4. **Chế độ tự động:** Nhấn **SAVE** để lưu từng bước (tối thiểu **2 bước**, tối đa **50 bước**), nhấn **RUN** để chạy lặp tự động, kéo thanh trượt **Speed** (`ss`) để chỉnh tốc độ, nhấn **PAUSE** để tạm dừng hoặc **RESET** để xóa bộ nhớ bước.

---

## 7. Liên kết Tài liệu Nội bộ

- **Tài liệu Việt hóa & Cấu hình (`01_Documentation/`):** [`01_Documentation/README.md`](01_Documentation/README.md)
  - [Phụ lục Cấu hình Chuẩn 4 DOF / 5 Servo (`08_Cau_Hinh_4DOF_5Servo.md`)](01_Documentation/08_Cau_Hinh_4DOF_5Servo.md)
  - [Chương 1 – Tổng quan](01_Documentation/01_Tong_Quan.md) · [Chương 2 – Mô hình 3D](01_Documentation/02_Mo_Hinh_3D.md) · [Chương 3 – In 3D](01_Documentation/03_In_3D.md) · [Chương 4 – Lắp ráp](01_Documentation/04_Lap_Rap.md) · [Chương 5 – Sơ đồ Mạch](01_Documentation/05_So_Do_Mach_Dien.md) · [Chương 6 – Code (Phần 1)](01_Documentation/06_Ma_Nguon_Arduino.md) · [Chương 7 – Android App & Code gốc](01_Documentation/07_Ung_Dung_Android_Va_Ma_Nguon_Hoan_Chinh.md)
- **Mã nguồn Arduino (`02_Arduino/`):** [`02_Arduino/README.md`](02_Arduino/README.md)
  - [Bản chuẩn 4 DOF / 5 Servo (`Documented_Code`)](02_Arduino/Documented_Code/README.md) & [Bản lưu trữ 6 servo gốc (`Original_Code`)](02_Arduino/Original_Code/README.md)
  - [Giao thức Bluetooth (`BLUETOOTH_PROTOCOL.md`)](02_Arduino/BLUETOOTH_PROTOCOL.md) · [Hướng dẫn Biên dịch & AT HC-05 (`BUILD_AND_UPLOAD_GUIDE.md`)](02_Arduino/BUILD_AND_UPLOAD_GUIDE.md) · [Kiểm tra Kỹ thuật 7 Hạng mục (`CODE_AUDIT_AND_ISSUES.md`)](02_Arduino/CODE_AUDIT_AND_ISSUES.md)
- **Hồ sơ Điện tử & BOM 5 Servo (`04_Electronics/`):** [`04_Electronics/README.md`](04_Electronics/README.md)
  - [BOM Excel (`BOM.xlsx`)](04_Electronics/BOM.xlsx) · [BOM CSV (`BOM.csv`)](04_Electronics/BOM.csv)
  - [Sơ đồ Nguyên lý PDF (`Schematic_Diagram.pdf`)](04_Electronics/Schematic_Diagram.pdf) · [Sơ đồ Đấu nối PDF (`Wiring_Diagram.pdf`)](04_Electronics/Wiring_Diagram.pdf)
  - [Bảng Chân & Đo kiểm (`WIRING_AND_PINOUT.md`)](04_Electronics/WIRING_AND_PINOUT.md) · [Phân tích Dòng Nguồn 5V (`POWER_SUPPLY_ANALYSIS.md`)](04_Electronics/POWER_SUPPLY_ANALYSIS.md)
- **Nghiên cứu Nguồn & Kiểm định:**
  - [Kiểm kê nguồn (`SOURCE_INVENTORY.md`)](01_Documentation/00_Source_Research/SOURCE_INVENTORY.md) · [Phân tích tái tạo (`REPRODUCIBILITY_ANALYSIS.md`)](01_Documentation/00_Source_Research/REPRODUCIBILITY_ANALYSIS.md) · [Ứng dụng Android (`03_Android_App`)](03_Android_App/README.md) · [Báo cáo kiểm định (`VALIDATION_REPORT.md`)](10_Validation/VALIDATION_REPORT.md)

---

## 8. Nguồn Tham khảo & Ghi công

- **Thiết kế & bài viết gốc:** Dejan Nedelkovski, *DIY Arduino Robot Arm with Smartphone Control*, HowToMechatronics — https://howtomechatronics.com/projects/diy-arduino-robot-arm-with-smartphone-control/
- **Trang mô hình 3D gốc của tác giả:** Cults3D — https://cults3d.com/en/3d-model/various/arduino-based-robot-arm-howtomechatronics
- **MIT App Inventor:** https://appinventor.mit.edu/
