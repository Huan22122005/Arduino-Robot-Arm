#ifndef MOCK_SERVO_H
#define MOCK_SERVO_H

#include "Arduino.h"

class Servo {
  int pin_ = -1;
  int angle_ = 90;

public:
  uint8_t attach(int pin) {
    pin_ = pin;
    angle_ = 90; // Thư viện Servo chuẩn của Arduino khởi tạo DEFAULT_PULSE_WIDTH = 1500us (~90 độ)
    g_trace.push_back("SERVO_ATTACH:" + std::to_string(pin));
    return static_cast<uint8_t>(pin);
  }

  void write(int value) {
    // Thư viện Servo chuẩn giới hạn góc < 0 về 0, > 180 (và < MIN_PULSE_WIDTH=544) về 180
    if (value < 0) value = 0;
    else if (value > 180 && value < 544) value = 180;
    angle_ = value;
    g_trace.push_back("SERVO_WRITE:" + std::to_string(pin_) + ":" + std::to_string(value));
  }

  int read() const { return angle_; }
};

#endif // MOCK_SERVO_H
