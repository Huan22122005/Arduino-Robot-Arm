# Documented_Code – Mã nguồn Arduino Tài liệu hóa Tiếng Việt & Chia Module

Thư mục này chứa phiên bản **B. `Documented_Code`** của chương trình điều khiển Cánh tay Robot Arduino 5 DOF (6 servo), được tổ chức thành các module sạch sẽ, chú thích tiếng Việt chi tiết tới từng hàm/biến và **giữ nguyên 100% chức năng cũng như hành vi thời gian thực của bản gốc (`Original_Code`)**.

## Cấu trúc Tệp trong `Arduino_Robot_Arm_Documented/`

| Tệp | Vai trò |
|---|---|
| [`Arduino_Robot_Arm_Documented.ino`](Arduino_Robot_Arm_Documented/Arduino_Robot_Arm_Documented.ino) | Tệp sketch chính (`setup()`, `loop()`), mở trực tiếp trên Arduino IDE |
| [`RobotArmConfig.h`](Arduino_Robot_Arm_Documented/RobotArmConfig.h) | Định nghĩa toàn bộ hằng số chân cắm (`D3..D10`), tốc độ baud `38400`, góc khởi tạo (`90, 150, 35, 140, 85, 80`), độ trễ tốc độ (`20, 50, 30 ms`) và kích thước mảng `50` bước |
| [`RobotArmController.h`](Arduino_Robot_Arm_Documented/RobotArmController.h) | Khai báo biến trạng thái và tài liệu hóa Doxygen tiếng Việt cho toàn bộ các hàm điều khiển |
| [`RobotArmController.cpp`](Arduino_Robot_Arm_Documented/RobotArmController.cpp) | Cài đặt chi tiết hàm khởi tạo `initRobotArm()`, nội suy chuyển động tay `moveServoManual()`, chuyển bước tự động `moveServoAutoStep()`, `saveCurrentPositionStep()`, `resetSavedSteps()`, `runservo()` và `pollAndProcessBluetooth()` |

## Bằng chứng Kiểm định Chất lượng (`VERIFIED`)

1. **Biên dịch thực tế bằng `arduino-cli 1.6.1` (`--warnings all`):**
   - `arduino:avr:uno`: **PASS** (`7 568 B` Flash / 23%, `856 B` SRAM / 41%, 0 cảnh báo từ sketch).
   - `arduino:avr:mega`: **PASS** (`8 770 B` Flash / 3%, `967 B` SRAM / 11%, 0 cảnh báo từ sketch — *lưu ý chân D3 không hỗ trợ `SoftwareSerial` RX trên phần cứng Mega*).
2. **Kiểm thử tương đương hành vi 100% trên máy chủ (`g++ -std=c++17`):**
   - Bộ kiểm thử [`../../10_Validation/tests/test_arduino_phase3.cpp`](../../10_Validation/tests/test_arduino_phase3.cpp) chạy cùng kịch bản lệnh Bluetooth trên cả `Original_Code` và `Documented_Code`, xác nhận **khớp tuyệt đối 249/249 sự kiện phần cứng** (`SERVO_ATTACH`, `BT_BEGIN`, `BT_TIMEOUT`, `SERVO_WRITE`, `DELAY`) và trạng thái mảng SRAM sau `RESET`.
