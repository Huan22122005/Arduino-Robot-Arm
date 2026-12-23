/**
 * @file RobotArmController.h
 * @brief Giao diện module điều khiển 6 động cơ servo và xử lý giao thức Bluetooth.
 *
 * Module này đóng gói các biến trạng thái và các hàm điều khiển cánh tay robot
 * theo đúng tên biến/hàm và logic thực thi của mã nguồn gốc HowToMechatronics,
 * bổ sung tài liệu hóa kỹ thuật tiếng Việt đầy đủ cho từng hàm.
 */

#ifndef ROBOT_ARM_CONTROLLER_H
#define ROBOT_ARM_CONTROLLER_H

#include <Arduino.h>
#include <SoftwareSerial.h>
#include <Servo.h>
#include "RobotArmConfig.h"

// ============================================================================
// CÁC ĐỐI TƯỢNG PHẦN CỨNG & BIẾN TRẠNG THÁI (GIỮ NGUYÊN TÊN BIẾN GỐC)
// ============================================================================

extern Servo servo01; ///< Đối tượng điều khiển Servo 1 (Waist - D5)
extern Servo servo02; ///< Đối tượng điều khiển Servo 2 (Shoulder - D6)
extern Servo servo03; ///< Đối tượng điều khiển Servo 3 (Elbow - D7)
extern Servo servo04; ///< Đối tượng điều khiển Servo 4 (Wrist Roll - D8)
extern Servo servo05; ///< Đối tượng điều khiển Servo 5 (Wrist Pitch - D9)
extern Servo servo06; ///< Đối tượng điều khiển Servo 6 (Gripper - D10)

extern SoftwareSerial Bluetooth; ///< Kênh UART mềm giao tiếp HC-05 (RX=D3, TX=D4)

extern int servo1Pos, servo2Pos, servo3Pos, servo4Pos, servo5Pos, servo6Pos;       ///< Vị trí mục tiêu hiện tại (độ)
extern int servo1PPos, servo2PPos, servo3PPos, servo4PPos, servo5PPos, servo6PPos; ///< Vị trí trước đó / hiện hành (độ)

extern int servo01SP[MAX_SAVED_STEPS]; ///< Mảng lưu chuỗi bước của Servo 1
extern int servo02SP[MAX_SAVED_STEPS]; ///< Mảng lưu chuỗi bước của Servo 2
extern int servo03SP[MAX_SAVED_STEPS]; ///< Mảng lưu chuỗi bước của Servo 3
extern int servo04SP[MAX_SAVED_STEPS]; ///< Mảng lưu chuỗi bước của Servo 4
extern int servo05SP[MAX_SAVED_STEPS]; ///< Mảng lưu chuỗi bước của Servo 5
extern int servo06SP[MAX_SAVED_STEPS]; ///< Mảng lưu chuỗi bước của Servo 6

extern int speedDelay; ///< Thời gian trễ mỗi độ (ms) trong chế độ tự động
extern int index;      ///< Chỉ số bước hiện tại đã lưu vào mảng (0..MAX_SAVED_STEPS)
extern String dataIn;  ///< Chuỗi lệnh gần nhất đọc từ cổng Bluetooth

// ============================================================================
// KHAI BÁO CÁC HÀM ĐIỀU KHIỂN
// ============================================================================

/**
 * @brief Khởi tạo các chân PWM servo, cổng Bluetooth HC-05 và đưa cánh tay về tư thế ban đầu.
 *
 * Thực hiện đúng trình tự của hàm setup() gốc:
 * 1. Gán (attach) 6 đối tượng Servo vào các chân D5..D10.
 * 2. Khởi động SoftwareSerial ở tốc độ 38400 bps và đặt timeout đọc chuỗi là 1 ms.
 * 3. Chờ 20 ms rồi ghi góc khởi tạo cho lần lượt servo01..servo06.
 */
void initRobotArm();

/**
 * @brief Di chuyển mượt một động cơ servo từ góc trước đó tới góc mục tiêu bằng vòng lặp trễ.
 *
 * @param servo       Tham chiếu tới đối tượng Servo cần điều khiển.
 * @param prevPos     Tham chiếu tới biến lưu góc trước đó (sẽ được cập nhật bằng targetPos sau khi quay xong).
 * @param targetPos   Góc mục tiêu mới (độ).
 * @param stepDelayMs Thời gian trễ (ms) sau mỗi bước thay đổi 1 độ.
 */
void moveServoManual(Servo &servo, int &prevPos, int targetPos, int stepDelayMs);

/**
 * @brief Di chuyển một động cơ servo giữa hai bước liên tiếp (SP[i] -> SP[i+1]) trong chế độ tự động.
 *
 * @param servo       Tham chiếu tới đối tượng Servo cần điều khiển.
 * @param fromAngle   Góc tại bước thứ i.
 * @param toAngle     Góc tại bước thứ i + 1.
 * @param stepDelayMs Thời gian trễ mỗi độ (speedDelay hiện hành).
 */
void moveServoAutoStep(Servo &servo, int fromAngle, int toAngle, int stepDelayMs);

/**
 * @brief Lưu tư thế hiện tại (servo1PPos..servo6PPos) vào vị trí mảng `index` và tăng `index`.
 */
void saveCurrentPositionStep();

/**
 * @brief Xóa toàn bộ 6 mảng lưu bước về 0 bằng memset() và đặt lại `index = 0`.
 */
void resetSavedSteps();

/**
 * @brief Chạy lặp lại tự động các bước đã lưu (giữ nguyên tên hàm `runservo()` của tác giả).
 *
 * Hàm lặp vô hạn chuỗi chuyển tiếp `i = 0 .. index - 2` cho đến khi nhận chuỗi `"RESET"`.
 * Hỗ trợ tạm dừng khi nhận `"PAUSE"` (chờ `"RUN"` hoặc `"RESET"`) và cập nhật tốc độ
 * khi nhận tiền tố `"ss"`.
 */
void runservo();

/**
 * @brief Kiểm tra bộ đệm Bluetooth, đọc chuỗi lệnh và điều phối xử lý trong vòng lặp chính.
 *
 * Lưu ý giữ nguyên hành vi gốc: các nhánh `if` kiểm tra tuần tự (không dùng `else if`)
 * trên cùng biến `dataIn`, nhờ đó khi `runservo()` kết thúc bởi lệnh `"RESET"`,
 * khối `if (dataIn == "RESET")` ngay bên dưới sẽ lập tức xóa mảng và đặt `index = 0`.
 */
void pollAndProcessBluetooth();

#endif // ROBOT_ARM_CONTROLLER_H
