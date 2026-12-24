/**
 * @file RobotArmController.h
 * @brief Giao diện module điều khiển 5 động cơ servo (4 DOF + 1 Gripper) và xử lý Bluetooth.
 *
 * Giữ nguyên toàn bộ nguyên lý điều khiển, cấu trúc mảng bước và giao thức lệnh
 * (`s1`..`s5`, `ss`, `SAVE`, `RUN`, `PAUSE`, `RESET`) của thiết kế gốc HowToMechatronics,
 * chuẩn hóa cho cấu hình cơ khí 4 bậc tự do / 5 servo (`D5`..`D9`).
 */

#ifndef ROBOT_ARM_CONTROLLER_H
#define ROBOT_ARM_CONTROLLER_H

#include <Arduino.h>
#include <SoftwareSerial.h>
#include <Servo.h>
#include "RobotArmConfig.h"

// ============================================================================
// CÁC ĐỐI TƯỢNG PHẦN CỨNG & BIẾN TRẠNG THÁI (5 SERVO: D5..D9)
// ============================================================================

extern Servo servo01; ///< Đối tượng điều khiển Servo 1 - Waist (MG996R, D5)
extern Servo servo02; ///< Đối tượng điều khiển Servo 2 - Shoulder (MG996R, D6)
extern Servo servo03; ///< Đối tượng điều khiển Servo 3 - Elbow (MG996R, D7)
extern Servo servo04; ///< Đối tượng điều khiển Servo 4 - Wrist (SG90, D8)
extern Servo servo05; ///< Đối tượng điều khiển Servo 5 - Gripper (SG90, D9)

extern SoftwareSerial Bluetooth; ///< Kênh UART mềm giao tiếp HC-05 (RX=D3, TX=D4)

extern int servo1Pos, servo2Pos, servo3Pos, servo4Pos, servo5Pos;     ///< Vị trí mục tiêu hiện tại (độ)
extern int servo1PPos, servo2PPos, servo3PPos, servo4PPos, servo5PPos; ///< Vị trí trước đó / hiện hành (độ)

extern int servo01SP[MAX_SAVED_STEPS]; ///< Mảng lưu chuỗi bước của Servo 1 (Waist)
extern int servo02SP[MAX_SAVED_STEPS]; ///< Mảng lưu chuỗi bước của Servo 2 (Shoulder)
extern int servo03SP[MAX_SAVED_STEPS]; ///< Mảng lưu chuỗi bước của Servo 3 (Elbow)
extern int servo04SP[MAX_SAVED_STEPS]; ///< Mảng lưu chuỗi bước của Servo 4 (Wrist)
extern int servo05SP[MAX_SAVED_STEPS]; ///< Mảng lưu chuỗi bước của Servo 5 (Gripper)

extern int speedDelay; ///< Thời gian trễ mỗi độ (ms) trong chế độ tự động
extern int index;      ///< Chỉ số bước hiện tại đã lưu vào mảng (0..MAX_SAVED_STEPS)
extern String dataIn;  ///< Chuỗi lệnh gần nhất đọc từ cổng Bluetooth

// ============================================================================
// KHAI BÁO CÁC HÀM ĐIỀU KHIỂN
// ============================================================================

/**
 * @brief Khởi tạo 5 chân PWM servo (D5..D9), cổng Bluetooth HC-05 và đưa cánh tay về tư thế ban đầu.
 */
void initRobotArm();

/**
 * @brief Di chuyển mượt một động cơ servo từ góc trước đó tới góc mục tiêu bằng vòng lặp trễ.
 */
void moveServoManual(Servo &servo, int &prevPos, int targetPos, int stepDelayMs);

/**
 * @brief Di chuyển một động cơ servo giữa hai bước liên tiếp (SP[i] -> SP[i+1]) trong chế độ tự động.
 */
void moveServoAutoStep(Servo &servo, int fromAngle, int toAngle, int stepDelayMs);

/**
 * @brief Lưu tư thế hiện tại của 5 servo (servo1PPos..servo5PPos) vào vị trí mảng `index` và tăng `index`.
 */
void saveCurrentPositionStep();

/**
 * @brief Xóa toàn bộ 5 mảng lưu bước về 0 bằng memset() và đặt lại `index = 0`.
 */
void resetSavedSteps();

/**
 * @brief Chạy lặp lại tự động các bước đã lưu cho 5 servo (giữ nguyên tên hàm `runservo()` gốc).
 */
void runservo();

/**
 * @brief Kiểm tra bộ đệm Bluetooth, đọc chuỗi lệnh và điều phối xử lý trong vòng lặp chính.
 */
void pollAndProcessBluetooth();

#endif // ROBOT_ARM_CONTROLLER_H
