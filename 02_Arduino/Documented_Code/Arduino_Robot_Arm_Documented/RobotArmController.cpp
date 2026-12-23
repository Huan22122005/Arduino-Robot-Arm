/**
 * @file RobotArmController.cpp
 * @brief Cài đặt chi tiết các hàm điều khiển cánh tay robot 5 DOF (6 servo) qua Bluetooth.
 *
 * Mọi biểu thức điều kiện, thứ tự đọc Bluetooth, thứ tự di chuyển servo01..servo06
 * và thời gian trễ đều bảo toàn chính xác 100% hành vi của chương trình gốc.
 */

#include "RobotArmController.h"
#include <string.h>

// ============================================================================
// ĐỊNH NGHĨA BIẾN TOÀN CỤC
// ============================================================================

Servo servo01;
Servo servo02;
Servo servo03;
Servo servo04;
Servo servo05;
Servo servo06;

SoftwareSerial Bluetooth(PIN_BT_RX, PIN_BT_TX); // Arduino(RX=3, TX=4) - HC-05(TX, RX)

int servo1Pos, servo2Pos, servo3Pos, servo4Pos, servo5Pos, servo6Pos;
int servo1PPos, servo2PPos, servo3PPos, servo4PPos, servo5PPos, servo6PPos;
int servo01SP[MAX_SAVED_STEPS], servo02SP[MAX_SAVED_STEPS], servo03SP[MAX_SAVED_STEPS];
int servo04SP[MAX_SAVED_STEPS], servo05SP[MAX_SAVED_STEPS], servo06SP[MAX_SAVED_STEPS];

int speedDelay = DEFAULT_AUTO_SPEED_DELAY_MS;
int index = 0;
String dataIn = "";

// ============================================================================
// CÀI ĐẶT CÁC HÀM ĐIỀU KHIỂN
// ============================================================================

void initRobotArm() {
  // 1. Gán chân tín hiệu PWM cho 6 động cơ servo (D5 -> D10)
  servo01.attach(PIN_SERVO_01_WAIST);
  servo02.attach(PIN_SERVO_02_SHOULDER);
  servo03.attach(PIN_SERVO_03_ELBOW);
  servo04.attach(PIN_SERVO_04_WRIST_ROLL);
  servo05.attach(PIN_SERVO_05_WRIST_PITCH);
  servo06.attach(PIN_SERVO_06_GRIPPER);

  // 2. Khởi tạo giao tiếp UART mềm với module Bluetooth HC-05
  Bluetooth.begin(BT_BAUD_RATE);
  Bluetooth.setTimeout(BT_READ_TIMEOUT_MS);
  delay(SETUP_SETTLE_DELAY_MS);

  // 3. Đưa cánh tay robot về tư thế khởi tạo chuẩn
  servo1PPos = INIT_POS_SERVO_01;
  servo01.write(servo1PPos);

  servo2PPos = INIT_POS_SERVO_02;
  servo02.write(servo2PPos);

  servo3PPos = INIT_POS_SERVO_03;
  servo03.write(servo3PPos);

  servo4PPos = INIT_POS_SERVO_04;
  servo04.write(servo4PPos);

  servo5PPos = INIT_POS_SERVO_05;
  servo05.write(servo5PPos);

  servo6PPos = INIT_POS_SERVO_06;
  servo06.write(servo6PPos);
}

void moveServoManual(Servo &servo, int &prevPos, int targetPos, int stepDelayMs) {
  // Nếu vị trí trước đó lớn hơn vị trí mục tiêu -> giảm góc từng độ một
  if (prevPos > targetPos) {
    for (int j = prevPos; j >= targetPos; j--) {
      servo.write(j);
      delay(stepDelayMs);
    }
  }
  // Nếu vị trí trước đó nhỏ hơn vị trí mục tiêu -> tăng góc từng độ một
  if (prevPos < targetPos) {
    for (int j = prevPos; j <= targetPos; j++) {
      servo.write(j);
      delay(stepDelayMs);
    }
  }
  // Cập nhật vị trí hiện hành làm mốc cho lần di chuyển tiếp theo
  prevPos = targetPos;
}

void moveServoAutoStep(Servo &servo, int fromAngle, int toAngle, int stepDelayMs) {
  // Trường hợp hai bước liên tiếp có cùng góc: giữ nguyên không phát lại lệnh lặp
  if (fromAngle == toAngle) {
  }
  // Quay giảm góc từ bước i sang bước i + 1
  if (fromAngle > toAngle) {
    for (int j = fromAngle; j >= toAngle; j--) {
      servo.write(j);
      delay(stepDelayMs);
    }
  }
  // Quay tăng góc từ bước i sang bước i + 1
  if (fromAngle < toAngle) {
    for (int j = fromAngle; j <= toAngle; j++) {
      servo.write(j);
      delay(stepDelayMs);
    }
  }
}

void saveCurrentPositionStep() {
  servo01SP[index] = servo1PPos;
  servo02SP[index] = servo2PPos;
  servo03SP[index] = servo3PPos;
  servo04SP[index] = servo4PPos;
  servo05SP[index] = servo5PPos;
  servo06SP[index] = servo6PPos;
  index++;
}

void resetSavedSteps() {
  memset(servo01SP, 0, sizeof(servo01SP));
  memset(servo02SP, 0, sizeof(servo02SP));
  memset(servo03SP, 0, sizeof(servo03SP));
  memset(servo04SP, 0, sizeof(servo04SP));
  memset(servo05SP, 0, sizeof(servo05SP));
  memset(servo06SP, 0, sizeof(servo06SP));
  index = 0;
}

void runservo() {
  // Chạy lặp lại chuỗi bước đã lưu cho tới khi nhận được lệnh "RESET"
  while (dataIn != "RESET") {
    // Duyệt qua từng cặp bước liên tiếp (i -> i + 1), từ 0 tới index - 2
    for (int i = 0; i <= index - 2; i++) {
      // Kiểm tra dữ liệu điều khiển gửi xuống từ điện thoại trước mỗi bước i
      if (Bluetooth.available() > 0) {
        dataIn = Bluetooth.readString();

        // Nếu người dùng nhấn nút "PAUSE": đứng chờ cho tới khi nhấn "RUN" (hoặc thoát bằng "RESET")
        if (dataIn == "PAUSE") {
          while (dataIn != "RUN") {
            if (Bluetooth.available() > 0) {
              dataIn = Bluetooth.readString();
              if (dataIn == "RESET") {
                break;
              }
            }
          }
        }

        // Nếu thanh trượt tốc độ (Speed) thay đổi: tiền tố "ss" + thời gian trễ (ms)
        if (dataIn.startsWith("ss")) {
          String dataInS = dataIn.substring(2, dataIn.length());
          speedDelay = dataInS.toInt();
        }
      }

      // Thực thi tuần tự chuyển động từ bước i sang bước i + 1 cho từng trục Servo 1 -> Servo 6
      moveServoAutoStep(servo01, servo01SP[i], servo01SP[i + 1], speedDelay);
      moveServoAutoStep(servo02, servo02SP[i], servo02SP[i + 1], speedDelay);
      moveServoAutoStep(servo03, servo03SP[i], servo03SP[i + 1], speedDelay);
      moveServoAutoStep(servo04, servo04SP[i], servo04SP[i + 1], speedDelay);
      moveServoAutoStep(servo05, servo05SP[i], servo05SP[i + 1], speedDelay);
      moveServoAutoStep(servo06, servo06SP[i], servo06SP[i + 1], speedDelay);
    }
  }
}

void pollAndProcessBluetooth() {
  if (Bluetooth.available() > 0) {
    dataIn = Bluetooth.readString(); // Đọc toàn bộ chuỗi lệnh hiện có trong buffer

    // 1. Điều khiển thủ công Servo 1 - Trục xoay đế (Waist): lệnh "s1<góc>"
    if (dataIn.startsWith("s1")) {
      String dataInS = dataIn.substring(2, dataIn.length());
      servo1Pos = dataInS.toInt();
      moveServoManual(servo01, servo1PPos, servo1Pos, MANUAL_DELAY_SERVO_01_MS);
    }

    // 2. Điều khiển thủ công Servo 2 - Trục khớp vai (Shoulder): lệnh "s2<góc>"
    if (dataIn.startsWith("s2")) {
      String dataInS = dataIn.substring(2, dataIn.length());
      servo2Pos = dataInS.toInt();
      moveServoManual(servo02, servo2PPos, servo2Pos, MANUAL_DELAY_SERVO_02_MS);
    }

    // 3. Điều khiển thủ công Servo 3 - Trục khớp khuỷu (Elbow): lệnh "s3<góc>"
    if (dataIn.startsWith("s3")) {
      String dataInS = dataIn.substring(2, dataIn.length());
      servo3Pos = dataInS.toInt();
      moveServoManual(servo03, servo3PPos, servo3Pos, MANUAL_DELAY_SERVO_03_MS);
    }

    // 4. Điều khiển thủ công Servo 4 - Trục xoay cổ tay (Wrist Roll): lệnh "s4<góc>"
    if (dataIn.startsWith("s4")) {
      String dataInS = dataIn.substring(2, dataIn.length());
      servo4Pos = dataInS.toInt();
      moveServoManual(servo04, servo4PPos, servo4Pos, MANUAL_DELAY_SERVO_04_MS);
    }

    // 5. Điều khiển thủ công Servo 5 - Trục gập cổ tay (Wrist Pitch): lệnh "s5<góc>"
    if (dataIn.startsWith("s5")) {
      String dataInS = dataIn.substring(2, dataIn.length());
      servo5Pos = dataInS.toInt();
      moveServoManual(servo05, servo5PPos, servo5Pos, MANUAL_DELAY_SERVO_05_MS);
    }

    // 6. Điều khiển thủ công Servo 6 - Cơ cấu tay kẹp (Gripper): lệnh "s6<góc>"
    if (dataIn.startsWith("s6")) {
      String dataInS = dataIn.substring(2, dataIn.length());
      servo6Pos = dataInS.toInt();
      moveServoManual(servo06, servo6PPos, servo6Pos, MANUAL_DELAY_SERVO_06_MS);
    }

    // 7. Nút "SAVE": Lưu tư thế hiện tại của cả 6 servo vào mảng bước
    if (dataIn.startsWith("SAVE")) {
      saveCurrentPositionStep();
    }

    // 8. Nút "RUN": Kích hoạt chế độ chạy tự động lặp lại các bước đã lưu
    if (dataIn.startsWith("RUN")) {
      runservo();
    }

    // 9. Nút "RESET": Xóa toàn bộ mảng bước đã lưu và đặt lại chỉ số index = 0
    if (dataIn == "RESET") {
      resetSavedSteps();
    }
  }
}
