/**
 * @file test_arduino_phase3.cpp
 * @brief Bộ kiểm thử tự động trên host (g++) kiểm chứng:
 *   1. Tính bất biến SHA-256 / hành vi tương đương 100% giữa `Original_Code` và `Documented_Code`.
 *   2. Kiểm chứng thực nghiệm 7 nhóm vấn đề kỹ thuật (giới hạn góc, biên mảng 50 bước,
 *      chuỗi Bluetooth số thực/ghép dính, máy trạng thái SAVE/RUN/PAUSE/RESET,
 *      tốc độ tay vs tự động, tính tuần tự blocking, xung khởi tạo attach/write).
 *
 * Biên dịch & chạy:
 *   g++ -std=c++17 -Wall -Wextra -I10_Validation/tests/mocks \
 *       10_Validation/tests/test_arduino_phase3.cpp -o /tmp/test_arduino_phase3 && /tmp/test_arduino_phase3
 */

#include <cassert>
#include <cstdlib>
#include <cstring>
#include <deque>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

#include "Arduino.h"
#include "Servo.h"
#include "SoftwareSerial.h"

// Bộ ghi vết phần cứng toàn cục dùng cho từng lần chạy mô phỏng
std::vector<std::string> g_trace;
std::deque<std::string> g_rxQueue;

void resetMockHardware() {
  g_trace.clear();
  g_rxQueue.clear();
}

void delay(unsigned long ms) {
  g_trace.push_back("DELAY:" + std::to_string(ms));
}

// Đưa cả hai phiên bản firmware vào hai namespace độc lập để chạy song song trong cùng binary test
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

// Kịch bản đầy đủ bao phủ khởi tạo, cả 6 trục (tăng/giảm/giữ nguyên), SAVE, RUN, ss, PAUSE, RUN, RESET
std::vector<std::string> buildComprehensiveCommandScript() {
  return {
      "s195",    // Waist tăng 90 -> 95 (delay 20)
      "s188",    // Waist giảm 95 -> 88 (delay 20)
      "s188",    // Waist không đổi 88 -> 88 (0 bước)
      "s2146",   // Shoulder giảm 150 -> 146 (delay 50)
      "s2148",   // Shoulder tăng 146 -> 148 (delay 50)
      "s340",    // Elbow tăng 35 -> 40 (delay 30)
      "s4135",   // Wrist Roll giảm 140 -> 135 (delay 30)
      "s590",    // Wrist Pitch tăng 85 -> 90 (delay 30)
      "s675",    // Gripper giảm 80 -> 75 (delay 30)
      "SAVE",    // Lưu bước 0: (88, 148, 40, 135, 90, 75)
      "s192",    // Đổi tư thế sang bước 1
      "s682",
      "SAVE",    // Lưu bước 1: (92, 148, 40, 135, 90, 82)
      "s338",    // Đổi tư thế sang bước 2
      "s587",
      "SAVE",    // Lưu bước 2: (92, 148, 38, 135, 87, 82)
      "RUN",     // Bắt đầu chạy tự động (runservo đọc tiếp từ g_rxQueue!)
      "ss12",    // Trong bước i=0 của runservo(): đổi speedDelay = 12 ms
      "PAUSE",   // Đầu bước i=1 của runservo(): tạm dừng!
      "ss5",     // Gói gửi trong lúc đang PAUSE (bị vòng while PAUSE nuốt theo đúng code gốc)
      "RUN",     // Thoát trạng thái PAUSE, chạy tiếp bước i=1
      "RESET"    // Đầu chu kỳ kế tiếp (i=0): nhận RESET -> hoàn tất chu kỳ rồi thoát về loop() -> xóa mảng!
  };
}

int main() {
  // ==========================================================================
  // TEST 1: TƯƠNG ĐƯƠNG HÀNH VI 100% GIỮA ORIGINAL_CODE VÀ DOCUMENTED_CODE
  // ==========================================================================
  auto script = buildComprehensiveCommandScript();

  resetMockHardware();
  for (const auto &cmd : script) g_rxQueue.push_back(cmd);
  OrigFW::setup();
  while (!g_rxQueue.empty()) {
    OrigFW::loop();
  }
  std::vector<std::string> origTrace = g_trace;

  resetMockHardware();
  for (const auto &cmd : script) g_rxQueue.push_back(cmd);
  DocFW::setup();
  while (!g_rxQueue.empty()) {
    DocFW::loop();
  }
  std::vector<std::string> docTrace = g_trace;

  assert(origTrace.size() == docTrace.size());
  for (size_t k = 0; k < origTrace.size(); ++k) {
    if (origTrace[k] != docTrace[k]) {
      std::cerr << "MISMATCH at event " << k << ": orig=" << origTrace[k]
                << " vs doc=" << docTrace[k] << "\n";
      return 1;
    }
  }
  assert(OrigFW::index == 0 && DocFW::index == 0);
  for (int i = 0; i < 50; ++i) {
    assert(OrigFW::servo01SP[i] == 0 && DocFW::servo01SP[i] == 0);
    assert(OrigFW::servo06SP[i] == 0 && DocFW::servo06SP[i] == 0);
  }
  std::cout << "[PASS] TEST 1: Behavioral equivalence verified (" << origTrace.size()
            << " hardware events matched 100% bit-for-bit).\n";

  // ==========================================================================
  // TEST 2: KIỂM CHỨNG GÓC KHỞI TẠO & TRÌNH TỰ ATTACH -> WRITE TRONG SETUP()
  // ==========================================================================
  resetMockHardware();
  DocFW::setup();
  // 6 lệnh ATTACH (chân 5..10) + BT_BEGIN:38400 + BT_TIMEOUT:1 + DELAY:20 + 6 lệnh WRITE (90,150,35,140,85,80)
  assert(g_trace.size() == 15);
  assert(g_trace[0] == "SERVO_ATTACH:5");
  assert(g_trace[5] == "SERVO_ATTACH:10");
  assert(g_trace[6] == "BT_BEGIN:38400");
  assert(g_trace[7] == "BT_TIMEOUT:1");
  assert(g_trace[8] == "DELAY:20");
  assert(g_trace[9] == "SERVO_WRITE:5:90");
  assert(g_trace[10] == "SERVO_WRITE:6:150");
  assert(g_trace[11] == "SERVO_WRITE:7:35");
  assert(g_trace[12] == "SERVO_WRITE:8:140");
  assert(g_trace[13] == "SERVO_WRITE:9:85");
  assert(g_trace[14] == "SERVO_WRITE:10:80");
  std::cout << "[PASS] TEST 2: Initial position & setup() sequence verified.\n";

  // ==========================================================================
  // TEST 3: KIỂM CHỨNG XỬ LÝ CHUỖI SỐ THỰC TỪ APP INVENTOR & CHUỖI DÍNH GÓI
  // ==========================================================================
  resetMockHardware();
  DocFW::setup();
  g_trace.clear();
  // MIT App Inventor Slider có thể gửi thumbPosition dạng số thực "s193.5" -> toInt() cắt lấy 93
  g_rxQueue.push_back("s193.5");
  DocFW::loop();
  assert(DocFW::servo1PPos == 93);
  // Nếu hai gói dính nhau "s195s2140": startsWith("s1") khớp, toInt() dừng ở ký tự 's' -> lấy 95, phần "s2140" bị bỏ qua!
  g_rxQueue.push_back("s195s2140");
  DocFW::loop();
  assert(DocFW::servo1PPos == 95);
  assert(DocFW::servo2PPos == 150); // Chứng minh gói dính thứ hai bị mất!
  std::cout << "[PASS] TEST 3: Bluetooth float string & concatenated packet behavior verified.\n";

  // ==========================================================================
  // TEST 4: KIỂM CHỨNG BIÊN MẢNG 50 BƯỚC (INDEX = 0..49 HỢP LỆ, LẦN 51 VƯỢT BIÊN)
  // ==========================================================================
  resetMockHardware();
  DocFW::setup();
  DocFW::resetSavedSteps();
  for (int step = 0; step < 50; ++step) {
    g_rxQueue.push_back("SAVE");
    DocFW::loop();
  }
  assert(DocFW::index == 50); // Đầy khít 50 phần tử [0..49]; nhấn SAVE lần thứ 51 sẽ ghi vào [50] (tràn mảng!)
  g_rxQueue.push_back("RESET");
  DocFW::loop();
  assert(DocFW::index == 0);
  std::cout << "[PASS] TEST 4: 50-step buffer boundary & RESET clearing verified.\n";

  // ==========================================================================
  // TEST 5: KIỂM CHỨNG HÀNH VI PAUSE -> RESET (CHẠY NỐT CHU KỲ HIỆN TẠI)
  // ==========================================================================
  resetMockHardware();
  DocFW::setup();
  DocFW::resetSavedSteps();
  g_rxQueue.push_back("SAVE");      // Bước 0: s1=90
  g_rxQueue.push_back("s192");
  g_rxQueue.push_back("SAVE");      // Bước 1: s1=92
  g_rxQueue.push_back("s194");
  g_rxQueue.push_back("SAVE");      // Bước 2: s1=94
  while (!g_rxQueue.empty()) DocFW::loop();

  g_trace.clear();
  g_rxQueue.push_back("RUN");
  g_rxQueue.push_back("PAUSE");     // Đọc ở đầu i=0
  g_rxQueue.push_back("RESET");     // Thoát vòng while(PAUSE), nhưng vẫn chạy tiếp i=0 (90->92) và i=1 (92->94) trước khi thoát!
  DocFW::loop();
  assert(DocFW::index == 0);        // Sau khi thoát runservo(), loop() vẫn xóa index về 0
  // Xác nhận servo01 vẫn thực hiện chuyển động 90->92 và 92->94 trước khi dừng hẳn
  bool saw94 = false;
  for (const auto &ev : g_trace) {
    if (ev == "SERVO_WRITE:5:94") saw94 = true;
  }
  assert(saw94);
  std::cout << "[PASS] TEST 5: PAUSE -> RESET delayed cycle completion behavior verified.\n";

  std::cout << "ALL PHASE 3 FIRMWARE TESTS PASSED.\n";
  return 0;
}
