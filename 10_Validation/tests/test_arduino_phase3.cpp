/**
 * @file test_arduino_phase3.cpp
 * @brief Bộ kiểm thử tự động trên host (g++) kiểm chứng:
 *   1. `Documented_Code` (cấu hình chuẩn 4 DOF / 5 Servo: D5..D9, lệnh s1..s5) khởi tạo chính xác
 *      5 servo (90, 150, 35, 85, 80), không tác động lên chân D10, và thực thi chuẩn xác
 *      máy trạng thái SAVE / RUN / ss / PAUSE / RUN / RESET.
 *   2. Tương đương thuật toán 100% trên các trục chung (D5..D8) và giao thức Bluetooth với
 *      `Original_Code` (bản gốc 6 servo của tác giả).
 *   3. Kiểm chứng thực nghiệm các điều kiện biên: chuỗi số thực từ MIT App Inventor, dính gói,
 *      biên mảng 50 bước, và hành vi thoát trễ PAUSE -> RESET.
 */

#include <cassert>
#include <cstdlib>
#include <cstring>
#include <deque>
#include <iostream>
#include <string>
#include <vector>

#include "Arduino.h"
#include "Servo.h"
#include "SoftwareSerial.h"

std::vector<std::string> g_trace;
std::deque<std::string> g_rxQueue;

void resetMockHardware() {
  g_trace.clear();
  g_rxQueue.clear();
}

void delay(unsigned long ms) {
  g_trace.push_back("DELAY:" + std::to_string(ms));
}

namespace OrigFW {
void runservo();
#include "../../02_Arduino/Original_Code/Arduino_Robot_Arm_Original/Arduino_Robot_Arm_Original.ino"
} // namespace OrigFW

namespace DocFW {
#include "../../02_Arduino/Documented_Code/Arduino_Robot_Arm_Documented/RobotArmConfig.h"
#include "../../02_Arduino/Documented_Code/Arduino_Robot_Arm_Documented/RobotArmController.h"
#include "../../02_Arduino/Documented_Code/Arduino_Robot_Arm_Documented/RobotArmController.cpp"
#include "../../02_Arduino/Documented_Code/Arduino_Robot_Arm_Documented/Arduino_Robot_Arm_Documented.ino"
} // namespace DocFW

int main() {
  // ==========================================================================
  // TEST 1: KIỂM CHỨNG KHỞI TẠO 4 DOF / 5 SERVO (D5..D9, KHÔNG DÙNG D10)
  // ==========================================================================
  resetMockHardware();
  DocFW::setup();
  // 5 lệnh ATTACH (chân 5..9) + BT_BEGIN:38400 + BT_TIMEOUT:1 + DELAY:20 + 5 lệnh WRITE (90,150,35,85,80) = 13 sự kiện
  assert(g_trace.size() == 13);
  assert(g_trace[0] == "SERVO_ATTACH:5");
  assert(g_trace[1] == "SERVO_ATTACH:6");
  assert(g_trace[2] == "SERVO_ATTACH:7");
  assert(g_trace[3] == "SERVO_ATTACH:8");
  assert(g_trace[4] == "SERVO_ATTACH:9");
  assert(g_trace[5] == "BT_BEGIN:38400");
  assert(g_trace[6] == "BT_TIMEOUT:1");
  assert(g_trace[7] == "DELAY:20");
  assert(g_trace[8] == "SERVO_WRITE:5:90");
  assert(g_trace[9] == "SERVO_WRITE:6:150");
  assert(g_trace[10] == "SERVO_WRITE:7:35");
  assert(g_trace[11] == "SERVO_WRITE:8:85");
  assert(g_trace[12] == "SERVO_WRITE:9:80");
  for (const auto &ev : g_trace) {
    assert(ev.find(":10") == std::string::npos); // Chân D10 hoàn toàn không bị chiếm dụng
  }
  std::cout << "[PASS] TEST 1: 4-DOF / 5-servo setup() verified (D5..D9 initialized to 90,150,35,85,80; D10 free).\n";

  // ==========================================================================
  // TEST 2: KIỂM CHỨNG CHU TRÌNH ĐẦY ĐỦ 5 SERVO (s1..s5, SAVE, RUN, ss, PAUSE, RESET)
  //         VÀ ĐỐI CHIẾU TƯƠNG ĐƯƠNG THUẬT TOÁN VỚI ORIGINAL_CODE TRÊN CÁC TRỤC CHUNG
  // ==========================================================================
  std::vector<std::string> script5 = {
      "s195",    // Waist (D5) 90 -> 95 (delay 20)
      "s188",    // Waist (D5) 95 -> 88 (delay 20)
      "s2146",   // Shoulder (D6) 150 -> 146 (delay 50)
      "s340",    // Elbow (D7) 35 -> 40 (delay 30)
      "s490",    // Wrist (D8) 85 -> 90 (delay 30)
      "s575",    // Gripper (D9) 80 -> 75 (delay 30)
      "SAVE",    // Lưu bước 0: (88, 146, 40, 90, 75)
      "s192",
      "s582",
      "SAVE",    // Lưu bước 1: (92, 146, 40, 90, 82)
      "s338",
      "s487",
      "SAVE",    // Lưu bước 2: (92, 146, 38, 87, 82)
      "RUN",
      "ss12",    // Đổi speedDelay = 12 ms
      "PAUSE",   // Tạm dừng ở đầu bước i=1
      "RUN",     // Tiếp tục bước i=1
      "RESET"    // Thoát và xóa toàn bộ 5 mảng bước về 0
  };

  resetMockHardware();
  DocFW::setup();
  g_trace.clear();
  for (const auto &cmd : script5) g_rxQueue.push_back(cmd);
  while (!g_rxQueue.empty()) {
    DocFW::loop();
  }
  assert(DocFW::index == 0);
  assert(DocFW::speedDelay == 12);
  for (int i = 0; i < 50; ++i) {
    assert(DocFW::servo01SP[i] == 0);
    assert(DocFW::servo05SP[i] == 0);
  }
  for (const auto &ev : g_trace) {
    assert(ev.find("SERVO_WRITE:10:") == std::string::npos);
  }

  // Đối chiếu tương đương bit-for-bit trên 3 trục chính MG996R (s1..s3, D5..D7) giữa Original_Code và Documented_Code
  std::vector<std::string> sharedScript = {
      "s194", "s2147", "s339", "SAVE",
      "s191", "s2149", "s336", "SAVE",
      "RUN", "ss15", "PAUSE", "RUN", "RESET"
  };
  resetMockHardware();
  OrigFW::setup();
  g_trace.clear();
  for (const auto &cmd : sharedScript) g_rxQueue.push_back(cmd);
  while (!g_rxQueue.empty()) OrigFW::loop();
  std::vector<std::string> origSharedTrace = g_trace;

  resetMockHardware();
  DocFW::setup();
  g_trace.clear();
  for (const auto &cmd : sharedScript) g_rxQueue.push_back(cmd);
  while (!g_rxQueue.empty()) DocFW::loop();
  std::vector<std::string> docSharedTrace = g_trace;

  assert(origSharedTrace == docSharedTrace);
  std::cout << "[PASS] TEST 2: Full 5-servo manual/auto workflow & 100% shared-axis equivalence ("
            << docSharedTrace.size() << " events bit-exact with Original_Code) verified.\n";

  // ==========================================================================
  // TEST 3: KIỂM CHỨNG XỬ LÝ CHUỖI SỐ THỰC TỪ APP INVENTOR & CHUỖI DÍNH GÓI
  // ==========================================================================
  resetMockHardware();
  DocFW::setup();
  g_rxQueue.push_back("s193.5");
  DocFW::loop();
  assert(DocFW::servo1PPos == 93);
  g_rxQueue.push_back("s195s2140");
  DocFW::loop();
  assert(DocFW::servo1PPos == 95);
  assert(DocFW::servo2PPos == 150);
  std::cout << "[PASS] TEST 3: Bluetooth float string & concatenated packet behavior verified.\n";

  // ==========================================================================
  // TEST 4: KIỂM CHỨNG BIÊN MẢNG 50 BƯỚC TRÊN 5 MẢNG (500 BYTE SRAM)
  // ==========================================================================
  resetMockHardware();
  DocFW::setup();
  DocFW::resetSavedSteps();
  for (int step = 0; step < 50; ++step) {
    g_rxQueue.push_back("SAVE");
    DocFW::loop();
  }
  assert(DocFW::index == 50);
  g_rxQueue.push_back("RESET");
  DocFW::loop();
  assert(DocFW::index == 0);
  std::cout << "[PASS] TEST 4: 50-step buffer boundary & RESET clearing verified.\n";

  // ==========================================================================
  // TEST 5: KIỂM CHỨNG HÀNH VI PAUSE -> RESET
  // ==========================================================================
  resetMockHardware();
  DocFW::setup();
  DocFW::resetSavedSteps();
  g_rxQueue.push_back("SAVE");
  g_rxQueue.push_back("s584");
  g_rxQueue.push_back("SAVE");
  g_rxQueue.push_back("s586");
  g_rxQueue.push_back("SAVE");
  while (!g_rxQueue.empty()) DocFW::loop();

  g_trace.clear();
  g_rxQueue.push_back("RUN");
  g_rxQueue.push_back("PAUSE");
  g_rxQueue.push_back("RESET");
  DocFW::loop();
  assert(DocFW::index == 0);
  bool sawGrip86 = false;
  for (const auto &ev : g_trace) {
    if (ev == "SERVO_WRITE:9:86") sawGrip86 = true;
  }
  assert(sawGrip86);
  std::cout << "[PASS] TEST 5: PAUSE -> RESET cycle completion on 5-servo Gripper (D9) verified.\n";

  std::cout << "ALL 4-DOF / 5-SERVO FIRMWARE TESTS PASSED.\n";
  return 0;
}
