#ifndef MOCK_ARDUINO_H
#define MOCK_ARDUINO_H

#include <cstdint>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>

extern std::vector<std::string> g_trace;
void delay(unsigned long ms);

class String {
  std::string s_;

public:
  String() = default;
  String(const char *c) : s_(c ? c : "") {}
  String(const std::string &s) : s_(s) {}

  unsigned int length() const { return static_cast<unsigned int>(s_.size()); }

  bool startsWith(const String &prefix) const {
    return s_.rfind(prefix.s_, 0) == 0;
  }

  String substring(unsigned int beginIndex, unsigned int endIndex) const {
    if (beginIndex >= s_.size() || endIndex <= beginIndex) return String("");
    if (endIndex > s_.size()) endIndex = static_cast<unsigned int>(s_.size());
    return String(s_.substr(beginIndex, endIndex - beginIndex));
  }

  long toInt() const { return std::atol(s_.c_str()); }

  bool operator==(const char *rhs) const { return s_ == (rhs ? rhs : ""); }
  bool operator!=(const char *rhs) const { return s_ != (rhs ? rhs : ""); }
  const std::string &stdStr() const { return s_; }
};

#endif // MOCK_ARDUINO_H
