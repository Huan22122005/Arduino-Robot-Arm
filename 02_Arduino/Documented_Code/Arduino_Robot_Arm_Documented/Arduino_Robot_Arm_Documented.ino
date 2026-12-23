/**
 * @file Arduino_Robot_Arm_Documented.ino
 * @brief Chương trình điều khiển Cánh tay Robot Arduino 5 bậc tự do (6 servo) qua Bluetooth.
 *
 * ============================================================================
 * THÔNG TIN NGUỒN GỐC & PHIÊN BẢN
 * ============================================================================
 * - Thiết kế & mã nguồn gốc: Dejan, www.HowToMechatronics.com
 *   (DIY Arduino Robot Arm Smartphone Control)
 * - Phiên bản trong repository: Documented_Code v1.0 (Tài liệu hóa tiếng Việt & chia module)
 * - Cam kết kỹ thuật: Giữ nguyên 100% chức năng, sơ đồ chân, giao thức Bluetooth
 *   và hành vi thời gian thực của bản gốc (`Original_Code`).
 *
 * ============================================================================
 * CẤU TRÚC MODULE CỦA CHƯƠNG TRÌNH
 * ============================================================================
 * 1. `Arduino_Robot_Arm_Documented.ino`: Điểm vào chương trình (`setup()`, `loop()`).
 * 2. `RobotArmConfig.h`               : Hằng số sơ đồ chân, góc khởi tạo, độ trễ tốc độ.
 * 3. `RobotArmController.h / .cpp`    : Hàm điều khiển chuyển động tay, lưu bước, chạy tự động.
 */

#include "RobotArmConfig.h"
#include "RobotArmController.h"

/**
 * @brief Hàm khởi tạo chạy một lần duy nhất khi cấp nguồn hoặc nhấn nút Reset.
 */
void setup() {
  initRobotArm();
}

/**
 * @brief Vòng lặp chính liên tục lắng nghe và thực thi lệnh từ ứng dụng Android.
 */
void loop() {
  pollAndProcessBluetooth();
}
