# Chương 6: Mã nguồn Cánh tay Robot Arduino – Phần Khởi tạo & Đọc Bluetooth (Arduino Robot Arm Code)

- **Bài viết gốc:** [DIY Arduino Robot Arm with Smartphone Control – Arduino Robot Arm Code](https://howtomechatronics.com/projects/diy-arduino-robot-arm-with-smartphone-control/#h-arduino-robot-arm-code)
- **Điều hướng:** [← Chương 5 – Sơ đồ Mạch điện](05_So_Do_Mach_Dien.md) · [Mục lục Tài liệu](README.md) · [Chương 7 – Ứng dụng Android & Mã nguồn Hoàn chỉnh →](07_Ung_Dung_Android_Va_Ma_Nguon_Hoan_Chinh.md)

---

## PHẦN I — BẢN DỊCH SÁT NGHĨA TỪ NGUỒN GỐC

### Mã nguồn Cánh tay Robot Arduino (*Arduino Robot Arm Code*)

Vì mã nguồn hơi dài, nên để dễ hiểu hơn, tôi sẽ đăng mã nguồn của chương trình thành từng phần kèm theo mô tả cho mỗi phần. Và ở cuối bài viết này, tôi sẽ đăng toàn bộ mã nguồn hoàn chỉnh.

Trước tiên, chúng ta cần khai báo sử dụng thư viện `SoftwareSerial` phục vụ giao tiếp nối tiếp (*serial communication*) của module Bluetooth, cũng như thư viện điều khiển servo (`Servo.h`). Cả hai thư viện này đều đã được tích hợp sẵn trong phần mềm Arduino IDE nên bạn không cần phải cài đặt thêm từ bên ngoài. Sau đó, chúng ta cần khai báo sáu đối tượng động cơ servo, module Bluetooth **HC-05** và một số biến để lưu trữ vị trí hiện tại (*current position*) và vị trí trước đó (*previous position*) của các servo, cũng như các mảng (*arrays*) dùng để lưu trữ các vị trí hay các bước (*steps*) phục vụ chế độ chạy tự động (*automatic mode*).

```cpp
#include <SoftwareSerial.h>
#include <Servo.h>

Servo servo01;
Servo servo02;
Servo servo03;
Servo servo04;
Servo servo05;
Servo servo06;

SoftwareSerial Bluetooth(3, 4); // Arduino(RX, TX) - HC-05 Bluetooth (TX, RX)

int servo1Pos, servo2Pos, servo3Pos, servo4Pos, servo5Pos, servo6Pos; // current position
int servo1PPos, servo2PPos, servo3PPos, servo4PPos, servo5PPos, servo6PPos; // previous position
int servo01SP[50], servo02SP[50], servo03SP[50], servo04SP[50], servo05SP[50], servo06SP[50]; // for storing positions/steps
int speedDelay = 20;
int index = 0;
String dataIn = "";
```

Trong phần hàm `setup()`, chúng ta cần khởi tạo các động cơ servo cùng module Bluetooth, đồng thời đưa cánh tay robot về vị trí ban đầu (*initial position*) của nó. Chúng ta thực hiện điều đó bằng hàm `write()`, hàm này đơn giản điều khiển động cơ servo di chuyển đến bất kỳ vị trí góc nào từ `0` đến `180` độ.

```cpp
void setup() {
  servo01.attach(5);
  servo02.attach(6);
  servo03.attach(7);
  servo04.attach(8);
  servo05.attach(9);
  servo06.attach(10);
  Bluetooth.begin(38400); // Default baud rate of the Bluetooth module
  Bluetooth.setTimeout(1);
  delay(20);
  // Robot arm initial position
  servo1PPos = 90;
  servo01.write(servo1PPos);
  servo2PPos = 150;
  servo02.write(servo2PPos);
  servo3PPos = 35;
  servo03.write(servo3PPos);
  servo4PPos = 140;
  servo04.write(servo4PPos);
  servo5PPos = 85;
  servo05.write(servo5PPos);
  servo6PPos = 80;
  servo06.write(servo6PPos);
}
```

Tiếp theo, trong phần hàm `loop()`, bằng cách sử dụng hàm `Bluetooth.available()`, chúng ta liên tục kiểm tra xem có bất kỳ dữ liệu nào đang được gửi đến từ Điện thoại thông minh (*Smartphone*) hay không. Nếu điều kiện đúng (`true`), bằng cách sử dụng hàm `readString()`, chúng ta đọc dữ liệu dưới dạng chuỗi ký tự (`String`) và lưu nó vào biến `dataIn`. Tùy thuộc vào dữ liệu nhận được, chúng ta sẽ ra lệnh cho cánh tay robot thực hiện hành động tương ứng.

```cpp
// Check for incoming data
  if (Bluetooth.available() > 0) {
    dataIn = Bluetooth.readString();  // Read the data as string
```

*(Trong cấu trúc bài viết gốc, ngay tại điểm này tác giả chuyển sang mục **Control Android App** để giải thích ứng dụng Android gửi chuỗi dữ liệu gì xuống Arduino, sau đó mới tiếp tục giải thích phần còn lại của hàm `loop()`, hàm `runservo()` và toàn bộ mã nguồn hoàn chỉnh — xem tiếp ngay tại [Chương 7](07_Ung_Dung_Android_Va_Ma_Nguon_Hoan_Chinh.md).)*

---

## PHẦN II — GHI CHÚ & GIẢI THÍCH KỸ THUẬT BỔ SUNG *(Không thuộc văn bản gốc)*

> [!NOTE]
> Các khối mã ở **PHẦN I** giữ nguyên 100% ký tự và chú thích tiếng Anh gốc của tác giả. Dưới đây là bản dịch chú thích trong code và giải thích ý nghĩa kỹ thuật từng khai báo.

1. **Dịch chú thích tiếng Anh bên trong 3 đoạn mã trên:**
   - `// Arduino(RX, TX) - HC-05 Bluetooth (TX, RX)`: Chân `3` của Arduino là `RX` (nối với `TX` của HC-05), chân `4` của Arduino là `TX` (nối qua cầu chia áp vào `RX` của HC-05).
   - `// current position`: Các biến lưu góc mục tiêu hiện tại vừa nhận từ thanh trượt.
   - `// previous position`: Các biến lưu góc trước đó (trạng thái góc hiện hành của từng servo).
   - `// for storing positions/steps`: Các mảng 50 phần tử lưu tọa độ góc các bước đã ghi bằng nút `SAVE`.
   - `// Default baud rate of the Bluetooth module`: Tốc độ baud mặc định của module Bluetooth (xem lưu ý kỹ thuật mục 2 bên dưới).
   - `// Robot arm initial position`: Tư thế khởi tạo ban đầu của cánh tay robot khi cấp điện.
   - `// Check for incoming data` / `// Read the data as string`: Kiểm tra dữ liệu đến / Đọc dữ liệu dưới dạng chuỗi `String`.

2. **Lưu ý thực tế về `Bluetooth.begin(38400)` và thư viện `Servo` trên Arduino IDE mới / `arduino-cli`:**
   - **Về thư viện `Servo`:** Trên bản cài đặt Arduino IDE truyền thống cho desktop, `Servo` được đóng gói sẵn như lời tác giả viết; nhưng nếu biên dịch bằng `arduino-cli` độc lập, bạn cần chạy `arduino-cli lib install Servo`.
   - **Về tốc độ `38400` baud của HC-05:** Nhiều module `HC-05` bán lẻ ngoài thị trường chỉ dùng `38400` baud khi vào **AT Command Mode (Mode 2)**, còn khi hoạt động bình thường ở **Communication/Data Mode** lại mặc định là **`9600` baud** (trừ một số lô firmware đặt sẵn `AT+UART=38400,0,0`). Nếu ghép đôi Bluetooth thành công nhưng kéo slider cánh tay không nhúc nhích, cần kiểm tra tốc độ baud của HC-05 bằng lệnh `AT+UART?` (sẽ hướng dẫn chi tiết ở **PHASE 3**).
   - **Về `Bluetooth.setTimeout(1)`:** Tác giả giảm thời gian chờ của `Stream::readString()` từ mặc định `1000 ms` xuống `1 ms` để `readString()` trả kết quả ngay mà không cần ký tự xuống dòng `\n`. Tuy nhiên ở `38400` baud (3.84 ký tự/ms), khoảng lặng > 1 ms hoặc việc kéo thanh trượt quá nhanh có thể làm hai gói tin dính nhau hoặc tách đôi — hành vi này sẽ được phân tích kỹ ở **PHASE 3**.
