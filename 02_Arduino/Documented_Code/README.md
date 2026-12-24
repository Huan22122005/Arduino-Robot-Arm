# Documented_Code – Mã nguồn Arduino Chuẩn 4 DOF / 5 Servo (Tài liệu hóa Tiếng Việt & Chia Module)

Thư mục này chứa phiên bản chuẩn triển khai **`Documented_Code` (v2.0 — 4 DOF, 5 Servo)** của dự án:
- **4 bậc tự do (4 DOF):** `servo01` Waist (`D5`, `MG996R`, `90°`), `servo02` Shoulder (`D6`, `MG996R`, `150°`), `servo03` Elbow (`D7`, `MG996R`, `35°`), `servo04` Wrist (`D8`, `SG90`, `85°` Pitch / tùy chọn `140°` Roll).
- **1 cơ cấu chấp hành cuối:** `servo05` Gripper (`D9`, `SG90`, `80°`).
- **Bảo toàn nguyên lý gốc:** Giữ nguyên 100% kiến trúc `SoftwareSerial Bluetooth(3, 4)` ở `38400` bps, `setTimeout(1)`, vòng lặp nội suy tốc độ `for` + `delay(20/50/30 ms)` và máy trạng thái `SAVE` / `RUN` / `PAUSE` / `RESET` của Dejan (HowToMechatronics).

## Cấu trúc Tệp trong `Arduino_Robot_Arm_Documented/`

| Tệp | Vai trò |
|---|---|
| [`Arduino_Robot_Arm_Documented.ino`](Arduino_Robot_Arm_Documented/Arduino_Robot_Arm_Documented.ino) | Tệp sketch chính (`setup()`, `loop()`), mở trực tiếp trên Arduino IDE |
| [`RobotArmConfig.h`](Arduino_Robot_Arm_Documented/RobotArmConfig.h) | Định nghĩa hằng số chân cắm (`D3/D4` Bluetooth, `D5..D9` cho 5 servo), cờ tùy chọn `WRIST_AXIS_IS_ROLL` và `ACCEPT_LEGACY_S6_FOR_GRIPPER`, góc khởi tạo, độ trễ tốc độ và dung lượng `50` bước |
| [`RobotArmController.h`](Arduino_Robot_Arm_Documented/RobotArmController.h) | Khai báo đối tượng 5 servo, mảng bước 50 phần tử và tài liệu hóa Doxygen tiếng Việt từng hàm |
| [`RobotArmController.cpp`](Arduino_Robot_Arm_Documented/RobotArmController.cpp) | Cài đặt `initRobotArm()`, `moveServoManual()`, `moveServoAutoStep()`, `saveCurrentPositionStep()`, `resetSavedSteps()`, `runservo()` và `pollAndProcessBluetooth()` |

## Bằng chứng Kiểm định Chất lượng (`VERIFIED`)

1. **Biên dịch thực tế bằng `arduino-cli 1.6.1` (`--warnings all`):**
   - `arduino:avr:uno`: **PASS** (`7 376 B` Flash / 22%, `749 B` SRAM / 36%, 0 cảnh báo từ sketch).
   - `arduino:avr:mega`: **PASS** (`8 578 B` Flash / 3%, `860 B` SRAM / 10%, 0 cảnh báo từ sketch).
2. **Kiểm thử tự động C++ trên máy chủ ([`test_arduino_phase3.cpp`](../../10_Validation/tests/test_arduino_phase3.cpp)):**
   - Xác nhận khởi tạo đúng 5 chân `D5..D9` (`90, 150, 35, 85, 80`), giải phóng hoàn toàn chân `D10`, khớp 100% thuật toán trên các trục chung với `Original_Code`, và vượt qua toàn bộ 5 kịch bản kiểm thử.
