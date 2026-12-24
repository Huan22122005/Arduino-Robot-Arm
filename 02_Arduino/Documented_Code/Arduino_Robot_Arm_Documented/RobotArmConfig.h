/**
 * @file RobotArmConfig.h
 * @brief Khai báo hằng số cấu hình phần cứng, sơ đồ chân và thông số chuyển động
 *        cho cấu hình chuẩn 4 DOF, 5 Servo (3 x MG996R + 2 x SG90).
 *
 * Dự án: Arduino-Robot-Arm (Tái tạo từ thiết kế HowToMechatronics - Cấu hình 4 DOF / 5 Servo)
 * Nguồn tham chiếu gốc: https://howtomechatronics.com/projects/diy-arduino-robot-arm-with-smartphone-control/
 *
 * PHÂN BỔ 5 ĐỘNG CƠ SERVO (4 BẬC TỰ DO + 1 TAY KẸP):
 *   - Servo 1 (D5, MG996R) : Trục 1 - Waist (Xoay đế)       [DOF 1] -> Lệnh "s1<góc>"
 *   - Servo 2 (D6, MG996R) : Trục 2 - Shoulder (Khớp vai)   [DOF 2] -> Lệnh "s2<góc>"
 *   - Servo 3 (D7, MG996R) : Trục 3 - Elbow (Khớp khuỷu)    [DOF 3] -> Lệnh "s3<góc>"
 *   - Servo 4 (D8, SG90)   : Trục 4 - Wrist (Khớp cổ tay)   [DOF 4] -> Lệnh "s4<góc>"
 *   - Servo 5 (D9, SG90)   : Cơ cấu Gripper (Đóng/mở kẹp)   [Kẹp]   -> Lệnh "s5<góc>"
 *   (Chân D10 để trống không sử dụng trong bản 4 DOF / 5 Servo)
 */

#ifndef ROBOT_ARM_CONFIG_H
#define ROBOT_ARM_CONFIG_H

#include <Arduino.h>

// ============================================================================
// 0. TÙY CHỌN KIỂU LẮP KHỚP CỔ TAY ĐƠN & TƯƠNG THÍCH APP 6 SLIDER CŨ
// ============================================================================

/**
 * @brief Chọn kiểu bố trí cơ khí của khớp cổ tay đơn (Trục 4 - SG90 trên chân D8):
 *   - Đặt `0` (Mặc định): Khớp gập cổ tay (Wrist Pitch) -> Góc khởi tạo 85 độ (theo gốc).
 *   - Đặt `1`           : Khớp xoay cổ tay (Wrist Roll) -> Góc khởi tạo 140 độ (theo gốc).
 */
#ifndef WRIST_AXIS_IS_ROLL
#define WRIST_AXIS_IS_ROLL 0
#endif

/**
 * @brief Tương thích ngược với tệp APK Android 6 thanh trượt gốc của tác giả:
 *   - Đặt `0` (Mặc định): Chuẩn 5 thanh trượt sạch (`s1`..`s5`, trong đó `"s5"` điều khiển Gripper).
 *   - Đặt `1`           : Cho phép nhận thêm tiền tố `"s6"` điều khiển luôn Gripper (`servo05`),
 *                         hữu ích khi dùng trực tiếp APK 6 slider gốc mà chưa sửa lại App.
 */
#ifndef ACCEPT_LEGACY_S6_FOR_GRIPPER
#define ACCEPT_LEGACY_S6_FOR_GRIPPER 0
#endif

// ============================================================================
// 1. CẤU HÌNH GIAO TIẾP BLUETOOTH HC-05 (SoftwareSerial)
// ============================================================================

/** @brief Chân Arduino nhận dữ liệu (RX) nối với chân TXD của module HC-05. */
constexpr uint8_t PIN_BT_RX = 3;

/** @brief Chân Arduino truyền dữ liệu (TX) nối qua cầu chia áp 1k/2k tới RXD của HC-05. */
constexpr uint8_t PIN_BT_TX = 4;

/** @brief Tốc độ truyền nối tiếp Bluetooth theo thiết kế gốc (38400 bps). */
constexpr unsigned long BT_BAUD_RATE = 38400UL;

/** @brief Thời gian chờ đọc chuỗi readString() (1 ms) theo thiết kế gốc. */
constexpr unsigned long BT_READ_TIMEOUT_MS = 1UL;

/** @brief Thời gian trễ ổn định sau khi khởi tạo Bluetooth trong setup() (20 ms). */
constexpr unsigned long SETUP_SETTLE_DELAY_MS = 20UL;

// ============================================================================
// 2. SƠ ĐỒ CHÂN TÍN HIỆU PWM CHO 5 ĐỘNG CƠ SERVO (4 DOF + 1 GRIPPER)
// ============================================================================

/** @brief Servo 1 - Trục xoay đế (Waist - MG996R). */
constexpr uint8_t PIN_SERVO_01_WAIST    = 5;

/** @brief Servo 2 - Trục khớp vai (Shoulder - MG996R). */
constexpr uint8_t PIN_SERVO_02_SHOULDER = 6;

/** @brief Servo 3 - Trục khớp khuỷu (Elbow - MG996R). */
constexpr uint8_t PIN_SERVO_03_ELBOW    = 7;

/** @brief Servo 4 - Trục khớp cổ tay đơn (Wrist - SG90). */
constexpr uint8_t PIN_SERVO_04_WRIST    = 8;

/** @brief Servo 5 - Cơ cấu đóng/mở tay kẹp (Gripper - SG90). */
constexpr uint8_t PIN_SERVO_05_GRIPPER  = 9;

// ============================================================================
// 3. GÓC KHỞI TẠO BAN ĐẦU KHI CẤP NGUỒN (Đơn vị: Độ, 0..180)
// ============================================================================

constexpr int INIT_POS_SERVO_01 = 90;   ///< Góc ban đầu trục Waist (90 độ)
constexpr int INIT_POS_SERVO_02 = 150;  ///< Góc ban đầu trục Shoulder (150 độ)
constexpr int INIT_POS_SERVO_03 = 35;   ///< Góc ban đầu trục Elbow (35 độ)
#if WRIST_AXIS_IS_ROLL
constexpr int INIT_POS_SERVO_04 = 140;  ///< Góc ban đầu trục Wrist khi lắp kiểu Roll (140 độ)
#else
constexpr int INIT_POS_SERVO_04 = 85;   ///< Góc ban đầu trục Wrist khi lắp kiểu Pitch (85 độ)
#endif
constexpr int INIT_POS_SERVO_05 = 80;   ///< Góc ban đầu cơ cấu Gripper (80 độ)

// ============================================================================
// 4. THÔNG SỐ TỐC ĐỘ (THỜI GIAN TRỄ GIỮA MỖI ĐỘ QUAY - Đơn vị: ms)
// ============================================================================

/** @brief Độ trễ mỗi bước 1 độ ở chế độ điều khiển tay cho Servo 1 (Waist). */
constexpr int MANUAL_DELAY_SERVO_01_MS = 20;

/** @brief Độ trễ mỗi bước 1 độ ở chế độ điều khiển tay cho Servo 2 (Shoulder - chậm nhất để giảm giật tải nặng). */
constexpr int MANUAL_DELAY_SERVO_02_MS = 50;

/** @brief Độ trễ mỗi bước 1 độ ở chế độ điều khiển tay cho Servo 3 (Elbow). */
constexpr int MANUAL_DELAY_SERVO_03_MS = 30;

/** @brief Độ trễ mỗi bước 1 độ ở chế độ điều khiển tay cho Servo 4 (Wrist). */
constexpr int MANUAL_DELAY_SERVO_04_MS = 30;

/** @brief Độ trễ mỗi bước 1 độ ở chế độ điều khiển tay cho Servo 5 (Gripper). */
constexpr int MANUAL_DELAY_SERVO_05_MS = 30;

/** @brief Giá trị khởi tạo mặc định của biến speedDelay dùng trong chế độ tự động runservo(). */
constexpr int DEFAULT_AUTO_SPEED_DELAY_MS = 20;

// ============================================================================
// 5. DUNG LƯỢNG BỘ NHỚ BƯỚC LẬP TRÌNH TỰ ĐỘNG
// ============================================================================

/** @brief Số lượng vị trí (bước) tối đa lưu trong mảng RAM cho mỗi servo. */
constexpr int MAX_SAVED_STEPS = 50;

#endif // ROBOT_ARM_CONFIG_H
