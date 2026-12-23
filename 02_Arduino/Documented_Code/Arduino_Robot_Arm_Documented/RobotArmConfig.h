/**
 * @file RobotArmConfig.h
 * @brief Khai báo hằng số cấu hình phần cứng, sơ đồ chân và thông số chuyển động gốc.
 *
 * Dự án: Arduino-Robot-Arm (Tái tạo trung thực từ thiết kế của Dejan - HowToMechatronics)
 * Nguồn gốc: https://howtomechatronics.com/projects/diy-arduino-robot-arm-with-smartphone-control/
 *
 * LƯU Ý QUAN TRỌNG:
 * Mọi hằng số chân cắm, tốc độ baud, kích thước mảng và thời gian trễ dưới đây
 * được giữ nguyên 100% theo đúng giá trị trong mã nguồn gốc của tác giả để đảm bảo
 * hành vi thực thi tương đương tuyệt đối.
 */

#ifndef ROBOT_ARM_CONFIG_H
#define ROBOT_ARM_CONFIG_H

#include <Arduino.h>

// ============================================================================
// 1. CẤU HÌNH GIAO TIẾP BLUETOOTH HC-05 (SoftwareSerial)
// ============================================================================

/** @brief Chân Arduino nhận dữ liệu (RX) nối với chân TX của module HC-05. */
constexpr uint8_t PIN_BT_RX = 3;

/** @brief Chân Arduino truyền dữ liệu (TX) nối qua cầu chia áp 1k/2k tới RX của HC-05. */
constexpr uint8_t PIN_BT_TX = 4;

/** @brief Tốc độ truyền nối tiếp Bluetooth theo code gốc (38400 bps). */
constexpr unsigned long BT_BAUD_RATE = 38400UL;

/** @brief Thời gian chờ đọc chuỗi readString() (1 ms) theo code gốc. */
constexpr unsigned long BT_READ_TIMEOUT_MS = 1UL;

/** @brief Thời gian trễ ổn định sau khi khởi tạo Bluetooth trong setup() (20 ms). */
constexpr unsigned long SETUP_SETTLE_DELAY_MS = 20UL;

// ============================================================================
// 2. SƠ ĐỒ CHÂN TÍN HIỆU PWM CHO 6 ĐỘNG CƠ SERVO (5 DOF + 1 GRIPPER)
// ============================================================================

/** @brief Servo 1 - Trục xoay đế (Waist - MG996R). */
constexpr uint8_t PIN_SERVO_01_WAIST       = 5;

/** @brief Servo 2 - Trục khớp vai (Shoulder - MG996R). */
constexpr uint8_t PIN_SERVO_02_SHOULDER    = 6;

/** @brief Servo 3 - Trục khớp khuỷu (Elbow - MG996R). */
constexpr uint8_t PIN_SERVO_03_ELBOW       = 7;

/** @brief Servo 4 - Trục xoay cổ tay (Wrist Roll - SG90). */
constexpr uint8_t PIN_SERVO_04_WRIST_ROLL  = 8;

/** @brief Servo 5 - Trục gập cổ tay (Wrist Pitch - SG90). */
constexpr uint8_t PIN_SERVO_05_WRIST_PITCH = 9;

/** @brief Servo 6 - Cơ cấu đóng/mở tay kẹp (Gripper - SG90). */
constexpr uint8_t PIN_SERVO_06_GRIPPER     = 10;

// ============================================================================
// 3. GÓC KHỞI TẠO BAN ĐẦU KHI CẤP NGUỒN (Đơn vị: Độ, 0..180)
// ============================================================================

constexpr int INIT_POS_SERVO_01 = 90;   ///< Góc ban đầu trục Waist (90 độ)
constexpr int INIT_POS_SERVO_02 = 150;  ///< Góc ban đầu trục Shoulder (150 độ)
constexpr int INIT_POS_SERVO_03 = 35;   ///< Góc ban đầu trục Elbow (35 độ)
constexpr int INIT_POS_SERVO_04 = 140;  ///< Góc ban đầu trục Wrist Roll (140 độ)
constexpr int INIT_POS_SERVO_05 = 85;   ///< Góc ban đầu trục Wrist Pitch (85 độ)
constexpr int INIT_POS_SERVO_06 = 80;   ///< Góc ban đầu cơ cấu Gripper (80 độ)

// ============================================================================
// 4. THÔNG SỐ TỐC ĐỘ (THỜI GIAN TRỄ GIỮA MỖI ĐỘ QUAY - Đơn vị: ms)
// ============================================================================

/** @brief Độ trễ mỗi bước 1 độ ở chế độ điều khiển tay cho Servo 1 (Waist). */
constexpr int MANUAL_DELAY_SERVO_01_MS = 20;

/** @brief Độ trễ mỗi bước 1 độ ở chế độ điều khiển tay cho Servo 2 (Shoulder - chậm nhất để giảm giật tải nặng). */
constexpr int MANUAL_DELAY_SERVO_02_MS = 50;

/** @brief Độ trễ mỗi bước 1 độ ở chế độ điều khiển tay cho Servo 3 (Elbow). */
constexpr int MANUAL_DELAY_SERVO_03_MS = 30;

/** @brief Độ trễ mỗi bước 1 độ ở chế độ điều khiển tay cho Servo 4 (Wrist Roll). */
constexpr int MANUAL_DELAY_SERVO_04_MS = 30;

/** @brief Độ trễ mỗi bước 1 độ ở chế độ điều khiển tay cho Servo 5 (Wrist Pitch). */
constexpr int MANUAL_DELAY_SERVO_05_MS = 30;

/** @brief Độ trễ mỗi bước 1 độ ở chế độ điều khiển tay cho Servo 6 (Gripper). */
constexpr int MANUAL_DELAY_SERVO_06_MS = 30;

/** @brief Giá trị khởi tạo mặc định của biến speedDelay dùng trong chế độ tự động runservo(). */
constexpr int DEFAULT_AUTO_SPEED_DELAY_MS = 20;

// ============================================================================
// 5. DUNG LƯỢNG BỘ NHỚ BƯỚC LẬP TRÌNH TỰ ĐỘNG
// ============================================================================

/** @brief Số lượng vị trí (bước) tối đa lưu trong mảng RAM cho mỗi servo. */
constexpr int MAX_SAVED_STEPS = 50;

#endif // ROBOT_ARM_CONFIG_H
