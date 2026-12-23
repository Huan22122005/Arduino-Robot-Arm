#ifndef MOCK_SOFTWARE_SERIAL_H
#define MOCK_SOFTWARE_SERIAL_H

#include <deque>
#include "Arduino.h"

extern std::deque<std::string> g_rxQueue;

class SoftwareSerial {
  uint8_t rx_;
  uint8_t tx_;

public:
  SoftwareSerial(uint8_t rx, uint8_t tx) : rx_(rx), tx_(tx) {}

  void begin(long speed) {
    (void)rx_;
    (void)tx_;
    g_trace.push_back("BT_BEGIN:" + std::to_string(speed));
  }

  void setTimeout(unsigned long timeout) {
    g_trace.push_back("BT_TIMEOUT:" + std::to_string(timeout));
  }

  int available() const {
    return g_rxQueue.empty() ? 0 : static_cast<int>(g_rxQueue.front().size());
  }

  String readString() {
    if (g_rxQueue.empty()) return String("");
    std::string msg = g_rxQueue.front();
    g_rxQueue.pop_front();
    g_trace.push_back("BT_READ:" + msg);
    return String(msg);
  }
};

#endif // MOCK_SOFTWARE_SERIAL_H
