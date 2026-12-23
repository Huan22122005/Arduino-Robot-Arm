# 02_Arduino – Mã nguồn Vi điều khiển Arduino & Đặc tả Giao thức

Thư mục này chứa toàn bộ mã nguồn điều khiển vi điều khiển Arduino của dự án Cánh tay Robot 5 DOF (6 servo), bao gồm cả phiên bản nguyên tác bất biến và phiên bản tài liệu hóa tiếng Việt chia module, kèm theo tài liệu giao thức Bluetooth, hướng dẫn biên dịch/nạp và báo cáo kiểm tra 7 nhóm vấn đề kỹ thuật.

---

## Cấu trúc Thư mục `02_Arduino/`

```text
02_Arduino/
├── README.md                        # Tổng quan thư mục mã nguồn Arduino
├── BLUETOOTH_PROTOCOL.md            # Đặc tả giao thức nối tiếp Bluetooth HC-05 (tập lệnh, định thời, state machine)
├── BUILD_AND_UPLOAD_GUIDE.md        # Hướng dẫn biên dịch, nạp code (Arduino IDE & arduino-cli) & cấu hình AT HC-05
├── CODE_AUDIT_AND_ISSUES.md         # Báo cáo kiểm tra 7 nhóm vấn đề kỹ thuật & điều kiện biên
├── Original_Code/                   # [Phiên bản A] Mã nguồn nguyên bản 100% của Dejan (HowToMechatronics)
│   ├── README.md
│   └── Arduino_Robot_Arm_Original/
│       └── Arduino_Robot_Arm_Original.ino
└── Documented_Code/                 # [Phiên bản B] Mã nguồn chú thích tiếng Việt, chia module, tương đương hành vi 100%
    ├── README.md
    └── Arduino_Robot_Arm_Documented/
        ├── Arduino_Robot_Arm_Documented.ino
        ├── RobotArmConfig.h
        ├── RobotArmController.h
        └── RobotArmController.cpp
```

---

## So sánh Hai Phiên bản Mã nguồn

| Tiêu chí | A. `Original_Code` | B. `Documented_Code` |
|---|---|---|
| **Mục đích** | Lưu trữ nguyên bản lịch sử để đối chiếu chuẩn xác tuyệt đối | Dễ đọc, dễ học tập, bảo trì và tra cứu kỹ thuật bằng tiếng Việt |
| **Chỉnh sửa so với gốc** | **0%** (khóa mã băm SHA-256 `6647a646...`) | Chia thành 4 tệp module, đặt hằng số cấu hình rõ ràng, tài liệu hóa từng hàm |
| **Hành vi thời gian thực** | Chuẩn gốc của tác giả | **Giống hệt 100% chuẩn gốc** (đã chứng minh bằng 249/249 sự kiện phần cứng khớp bit-for-bit trong [`test_arduino_phase3.cpp`](../10_Validation/tests/test_arduino_phase3.cpp)) |
| **Dung lượng trên UNO** | Flash: `8 472 B` (26%) · SRAM: `868 B` (42%) | Flash: `7 568 B` (23%) · SRAM: `856 B` (41%) |

---

## Tài liệu Kỹ thuật Đi kèm

1. **[Đặc tả Giao thức Bluetooth (`BLUETOOTH_PROTOCOL.md`)](BLUETOOTH_PROTOCOL.md):** Cấu hình `38400 8N1`, cơ chế tách chuỗi `setTimeout(1)`, bảng tập lệnh `s1..s6`, `ss`, `SAVE`, `RUN`, `PAUSE`, `RESET` và sơ đồ máy trạng thái.
2. **[Hướng dẫn Biên dịch & Nạp (`BUILD_AND_UPLOAD_GUIDE.md`)](BUILD_AND_UPLOAD_GUIDE.md):** Quy trình an toàn nguồn 5V ngoài khi cắm USB, biên dịch bằng Arduino IDE / `arduino-cli`, và cách gửi lệnh AT (`AT+UART=38400,0,0`) đồng bộ module HC-05.
3. **[Kiểm tra Kỹ thuật Mã nguồn (`CODE_AUDIT_AND_ISSUES.md`)](CODE_AUDIT_AND_ISSUES.md):** Phân tích đầy đủ 7 vấn đề kỹ thuật (giới hạn góc servo, tràn mảng 50 bước, phân mảnh/dính gói Bluetooth, máy trạng thái `SAVE/RUN/PAUSE/RESET`, tốc độ tay vs tự động, chuyển động tuần tự blocking, và xung khởi tạo `attach()`).
