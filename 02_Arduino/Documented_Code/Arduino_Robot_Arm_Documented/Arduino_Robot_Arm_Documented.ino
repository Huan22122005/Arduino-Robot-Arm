/**
 * @file Arduino_Robot_Arm_Documented.ino
 * @brief Chương trình điều khiển Cánh tay Robot Arduino 4 bậc tự do (5 servo) qua Bluetooth.
 *
 * ============================================================================
 * THÔNG TIN NGUỒN GỐC & PHIÊN BẢN
 * ============================================================================
 * - Thiết kế & nguyên lý gốc: Dejan, www.HowToMechatronics.com
 *   (DIY Arduino Robot Arm Smartphone Control)
 * - Phiên bản chuẩn của Repository: Documented_Code v2.0 — Cấu hình 4 DOF, 5 Servo
 *   (3 x MG996R cho Waist/Shoulder/Elbow trên D5..D7 + 2 x SG90 cho Wrist/Gripper trên D8..D9)
 * - Bản 6 servo nguyên văn trong bài viết gốc vẫn được bảo toàn bất biến tại:
 *   `02_Arduino/Original_Code/Arduino_Robot_Arm_Original/Arduino_Robot_Arm_Original.ino`
 *
 * ============================================================================
 * CẤU TRÚC MODULE CỦA CHƯƠNG TRÌNH
 * ============================================================================
 * 1. `Arduino_Robot_Arm_Documented.ino`: Điểm vào chương trình (`setup()`, `loop()`).
 * 2. `RobotArmConfig.h`               : Hằng số sơ đồ chân D5..D9, góc khởi tạo, độ trễ tốc độ.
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
