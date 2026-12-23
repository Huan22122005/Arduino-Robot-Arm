# Chương 7: Ứng dụng Điều khiển Android, Tệp dự án MIT App Inventor & Mã nguồn Hoàn chỉnh (Control Android App)

- **Bài viết gốc:** [DIY Arduino Robot Arm with Smartphone Control – Control Android App](https://howtomechatronics.com/projects/diy-arduino-robot-arm-with-smartphone-control/#h-control-android-app)
- **Điều hướng:** [← Chương 6 – Mã nguồn Arduino (Phần đầu)](06_Ma_Nguon_Arduino.md) · [Mục lục Tài liệu](README.md)

---

## PHẦN I — BẢN DỊCH SÁT NGHĨA TỪ NGUỒN GỐC

### Ứng dụng Điều khiển Android (*Control Android App*)

Bây giờ chúng ta hãy cùng xem xét ứng dụng Android và xem loại dữ liệu nào mà ứng dụng thực sự gửi xuống cho bo mạch Arduino.

![Ứng dụng Android Điều khiển Cánh tay Robot Arduino](../09_Images/original/Arduino-Robot-Arm-Control-Android-App.png)
*Chú thích ảnh gốc (`alt`): Ứng dụng Android Điều khiển Cánh tay Robot Arduino (`Arduino Robot Arm Control Android App`). Bản dịch các nhãn giao diện trên hình: Tiêu đề `Arduino Robot Arm Control`; hàng kết nối `Connect` (Kết nối) / `Disconnected` (Đã ngắt kết nối) / `Disconnect` (Ngắt kết nối); 6 thanh trượt khớp từ trên xuống `Grip` (Kẹp), `Wrist Pitch` (Gập cổ tay), `Wrist Roll` (Xoay cổ tay), `Elbow` (Khuỷu), `Shoulder` (Vai), `Waist` (Xoay đế); thanh trượt `Speed` (Tốc độ); 3 nút `SAVE` (Lưu), `RUN` (Chạy), `RESET` (Đặt lại); dòng trạng thái `Positions saved: 0` (Số vị trí đã lưu: 0).*

Tôi đã tạo ra ứng dụng này bằng công cụ trực tuyến [MIT App Inventor](http://appinventor.mit.edu/explore/) và dưới đây là cách thức hoạt động của nó. Ở phía trên cùng, chúng ta có hai nút nhấn dùng để kết nối điện thoại thông minh với module Bluetooth **HC-05**. Tiếp đó, ở phía bên trái chúng ta có hình ảnh minh họa của cánh tay robot, và ở phía bên phải chúng ta có sáu thanh trượt (*sliders*) dùng để điều khiển các động cơ servo cùng với một thanh trượt dùng để điều khiển tốc độ (*speed control*).

![Phát triển Ứng dụng Android bằng MIT App Inventor](../09_Images/original/Android-App-development-with-MIT-App-Inventor.png)
*Chú thích ảnh gốc (`alt`): Phát triển Ứng dụng Android với MIT App Inventor (`Android-App-development-with-MIT-App-Inventor`) – Màn hình thiết kế giao diện `Designer` của dự án `Arduino_Robot_Arm_Control`.*

Mỗi thanh trượt có giá trị ban đầu (*initial*), giá trị nhỏ nhất (*minimum*) và giá trị lớn nhất (*maximum*) khác nhau sao cho phù hợp với các khớp của cánh tay robot. Ở phía dưới cùng của ứng dụng, chúng ta có ba nút nhấn là **SAVE**, **RUN** và **RESET**, thông qua đó chúng ta có thể lập trình cho cánh tay robot chạy tự động. Ngoài ra còn có một nhãn văn bản (*label*) ở bên dưới hiển thị số lượng bước (*steps*) mà chúng ta đã lưu. Tuy nhiên, để biết thêm chi tiết về [cách xây dựng các ứng dụng như thế này bằng MIT App Inventor](https://howtomechatronics.com/tutorials/arduino/how-to-build-custom-android-app-for-your-arduino-project-using-mit-app-inventor/), bạn có thể xem bài hướng dẫn chi tiết khác của tôi về chủ đề đó.

Được rồi, bây giờ chúng ta hãy xem chương trình hay các khối lệnh (*blocks*) đứng đằng sau ứng dụng này. Trước tiên, ở phía bên trái chúng ta có các khối lệnh dùng để kết nối điện thoại thông minh với module Bluetooth.

![Khối lệnh Kết nối Bluetooth của Ứng dụng Android với Arduino](../09_Images/original/Android-App-Bluetooth-Connection-with-Arduino.png)
*Chú thích hình ảnh (bản gốc không đặt `alt`, tên tệp gốc `Android-App-Bluetooth-Connection-with-Arduino.png`): Các khối lệnh MIT App Inventor xử lý chọn thiết bị Bluetooth (`BluetoothList.BeforePicking`, `BluetoothList.AfterPicking`), cập nhật trạng thái kết nối qua `Clock1.Timer`, nút `Disconnect.Click` và xử lý lỗi `BluetoothClient1.BluetoothError`.*

Sau đó, chúng ta có các khối lệnh của các thanh trượt (*sliders blocks*) phục vụ điều khiển vị trí động cơ servo và các khối lệnh của các nút nhấn (*buttons blocks*) phục vụ lập trình cho cánh tay robot. Vì vậy, nếu chúng ta thay đổi vị trí của một thanh trượt, bằng cách sử dụng hàm Bluetooth `.SendText`, chúng ta sẽ gửi một chuỗi văn bản (*text*) xuống bo mạch Arduino. Chuỗi văn bản này bao gồm một tiền tố (*prefix*) cho biết thanh trượt nào vừa bị thay đổi, ghép nối cùng với giá trị hiện tại của thanh trượt đó.

![Khối lệnh các Thanh trượt và Nút nhấn của Ứng dụng Android](../09_Images/original/Android-Apps-Sliders-Blocks.png)
*Chú thích hình ảnh (bản gốc không đặt `alt`, tên tệp gốc `Android-Apps-Sliders-Blocks.png`): Các khối lệnh gửi tọa độ từ `Servo_06`..`Servo_01` (tiền tố `"s6"`..`"s1"`), thanh trượt `Speed` (tiền tố `"ss"`), và 3 sự kiện nút nhấn `SAVE.Click`, `RUN.Click` (chuyển đổi giữa `"RUN"` và `"PAUSE"`), `RESET.Click`.*

Dưới đây là tệp tải xuống của dự án MIT App Inventor nêu trên, cũng như tệp Ứng dụng Android đã sẵn sàng để cài đặt lên điện thoại thông minh của bạn:

#### [Tệp dự án MIT App Inventor Điều khiển Cánh tay Robot Arduino (*Arduino Robot Arm Control MIT App Inventor Project File*)](https://howtomechatronics.com/download/arduino-robot-arm-control-mit-app-inventor-project-file/)
- **1 tệp (*1 file(s)*) — 24.85 KB — [Tải xuống từ trang gốc (*Download*)](https://howtomechatronics.com/download/arduino-robot-arm-control-mit-app-inventor-project-file/)**

Do đó, ở phía bo mạch Arduino, bằng cách sử dụng hàm `startsWith()`, chúng ta kiểm tra tiền tố của từng dữ liệu gửi đến và nhờ vậy chúng ta biết cần phải làm gì tiếp theo. Ví dụ, nếu tiền tố là `"s1"`, chúng ta biết rằng mình cần di chuyển động cơ servo số một. Bằng cách sử dụng hàm `substring()`, chúng ta trích lấy phần văn bản còn lại — tức là giá trị vị trí — rồi chuyển đổi nó sang kiểu số nguyên (*integer*) bằng `toInt()` và sử dụng giá trị đó để điều khiển động cơ servo di chuyển tới vị trí tương ứng.

```cpp
// If "Waist" slider has changed value - Move Servo 1 to position
    if (dataIn.startsWith("s1")) {
      String dataInS = dataIn.substring(2, dataIn.length()); // Extract only the number. E.g. from "s1120" to "120"
      servo1Pos = dataInS.toInt();  // Convert the string into integer
```

Tại đây, chúng ta có thể đơn giản gọi thẳng hàm `write()` và động cơ servo sẽ đi tới vị trí đó, nhưng theo cách ấy động cơ servo sẽ quay ở tốc độ tối đa của nó — mức tốc độ quá lớn đối với cánh tay robot. Thay vào đó, chúng ta cần kiểm soát tốc độ của các động cơ servo, vì vậy tôi đã sử dụng các vòng lặp `for` để di chuyển động cơ servo từ từ từng bước một từ vị trí trước đó (*previous position*) sang vị trí hiện tại (*current position*) bằng cách chèn một khoảng thời gian trễ (`delay`) giữa mỗi lần lặp. Bằng cách thay đổi thời gian trễ này, bạn có thể thay đổi tốc độ quay của động cơ servo.

```cpp
// We use for loops so we can control the speed of the servo
      // If previous position is bigger then current position
      if (servo1PPos > servo1Pos) {
        for ( int j = servo1PPos; j >= servo1Pos; j--) {   // Run servo down
          servo01.write(j);
          delay(20);    // defines the speed at which the servo rotates
        }
      }
      // If previous position is smaller then current position
      if (servo1PPos < servo1Pos) {
        for ( int j = servo1PPos; j <= servo1Pos; j++) {   // Run servo up
          servo01.write(j);
          delay(20);
        }
      }
      servo1PPos = servo1Pos;   // set current position as previous position
    }
```

Phương pháp tương tự cũng được sử dụng để điều khiển từng trục còn lại của cánh tay robot.

Bên dưới các đoạn mã đó là xử lý nút nhấn **SAVE**. Nếu chúng ta nhấn nút **SAVE**, vị trí hiện tại của từng động cơ servo sẽ được lưu trữ vào một mảng (*array*). Sau mỗi lần nhấn, biến chỉ số `index` tăng thêm một đơn vị để mảng được điền dữ liệu lần lượt từng bước một.

```cpp
// If button "SAVE" is pressed
    if (dataIn.startsWith("SAVE")) {
      servo01SP[index] = servo1PPos;  // save position into the array
      servo02SP[index] = servo2PPos;
      servo03SP[index] = servo3PPos;
      servo04SP[index] = servo4PPos;
      servo05SP[index] = servo5PPos;
      servo06SP[index] = servo6PPos;
      index++;                        // Increase the array index
    }
```

Tiếp theo, nếu chúng ta nhấn nút **RUN**, chương trình sẽ gọi hàm tự định nghĩa `runservo()` dùng để chạy các bước đã lưu trữ. Chúng ta hãy cùng xem xét hàm này. Tại đây, chúng ta cho chạy lặp đi lặp lại các bước đã lưu cho đến khi nhấn nút **RESET**. Bằng cách sử dụng vòng lặp `for`, chúng ta duyệt qua tất cả các vị trí được lưu trong các mảng, và đồng thời kiểm tra xem có bất kỳ dữ liệu nào gửi đến từ điện thoại thông minh hay không. Dữ liệu này có thể đến từ nút nhấn **RUN/PAUSE** — giúp tạm dừng robot, và nếu nhấn lại một lần nữa thì tiếp tục thực hiện các chuyển động tự động. Ngoài ra, nếu chúng ta thay đổi vị trí của thanh trượt tốc độ (*speed slider*), chương trình sẽ sử dụng giá trị đó để thay đổi thời gian trễ (`speedDelay`) giữa mỗi bước lặp trong các vòng lặp `for` bên dưới, từ đó điều khiển tốc độ của các động cơ servo.

```cpp
// Automatic mode custom function - run the saved steps
void runservo() {
  while (dataIn != "RESET") {   // Run the steps over and over again until "RESET" button is pressed
    for (int i = 0; i <= index - 2; i++) {  // Run through all steps(index)
      if (Bluetooth.available() > 0) {      // Check for incomding data
        dataIn = Bluetooth.readString();
        if ( dataIn == "PAUSE") {           // If button "PAUSE" is pressed
          while (dataIn != "RUN") {         // Wait until "RUN" is pressed again
            if (Bluetooth.available() > 0) {
              dataIn = Bluetooth.readString();
              if ( dataIn == "RESET") {     
                break;
              }
            }
          }
        }
        // If SPEED slider is changed
        if (dataIn.startsWith("ss")) {
          String dataInS = dataIn.substring(2, dataIn.length());
          speedDelay = dataInS.toInt(); // Change servo speed (delay time)
        }
      }
      // Servo 1
      if (servo01SP[i] == servo01SP[i + 1]) {
      }
      if (servo01SP[i] > servo01SP[i + 1]) {
        for ( int j = servo01SP[i]; j >= servo01SP[i + 1]; j--) {
          servo01.write(j);
          delay(speedDelay);
        }
      }
      if (servo01SP[i] < servo01SP[i + 1]) {
        for ( int j = servo01SP[i]; j <= servo01SP[i + 1]; j++) {
          servo01.write(j);
          delay(speedDelay);
        }
      }
```

Theo cách tương tự như đã giải thích ở phần trước, với các câu lệnh `if` và vòng lặp `for` này, chúng ta di chuyển lần lượt các động cơ servo tới vị trí kế tiếp của chúng. Cuối cùng, nếu chúng ta nhấn nút **RESET**, chương trình sẽ xóa toàn bộ dữ liệu trong các mảng về giá trị không (`0`) bằng hàm `memset()` và đồng thời đặt lại biến chỉ số `index` về `0` để chúng ta có thể lập trình lại cánh tay robot với các chuyển động mới.

```cpp
// If button "RESET" is pressed
    if ( dataIn == "RESET") {
      memset(servo01SP, 0, sizeof(servo01SP)); // Clear the array data to 0
      memset(servo02SP, 0, sizeof(servo02SP));
      memset(servo03SP, 0, sizeof(servo03SP));
      memset(servo04SP, 0, sizeof(servo04SP));
      memset(servo05SP, 0, sizeof(servo05SP));
      memset(servo06SP, 0, sizeof(servo06SP));
      index = 0;  // Index to 0
    }
```

Và chỉ có vậy thôi, bây giờ chúng ta đã có thể tận hưởng và trải nghiệm thú vị với cánh tay robot này.

**Dưới đây là toàn bộ mã nguồn hoàn chỉnh của Cánh tay Robot Arduino (*Here’s the complete code of the Arduino Robot Arm*):**

```cpp
/*        
       DIY Arduino Robot Arm Smartphone Control  
        by Dejan, www.HowToMechatronics.com  
*/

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

void loop() {
  // Check for incoming data
  if (Bluetooth.available() > 0) {
    dataIn = Bluetooth.readString();  // Read the data as string
    
    // If "Waist" slider has changed value - Move Servo 1 to position
    if (dataIn.startsWith("s1")) {
      String dataInS = dataIn.substring(2, dataIn.length()); // Extract only the number. E.g. from "s1120" to "120"
      servo1Pos = dataInS.toInt();  // Convert the string into integer
      // We use for loops so we can control the speed of the servo
      // If previous position is bigger then current position
      if (servo1PPos > servo1Pos) {
        for ( int j = servo1PPos; j >= servo1Pos; j--) {   // Run servo down
          servo01.write(j);
          delay(20);    // defines the speed at which the servo rotates
        }
      }
      // If previous position is smaller then current position
      if (servo1PPos < servo1Pos) {
        for ( int j = servo1PPos; j <= servo1Pos; j++) {   // Run servo up
          servo01.write(j);
          delay(20);
        }
      }
      servo1PPos = servo1Pos;   // set current position as previous position
    }
    
    // Move Servo 2
    if (dataIn.startsWith("s2")) {
      String dataInS = dataIn.substring(2, dataIn.length());
      servo2Pos = dataInS.toInt();

      if (servo2PPos > servo2Pos) {
        for ( int j = servo2PPos; j >= servo2Pos; j--) {
          servo02.write(j);
          delay(50);
        }
      }
      if (servo2PPos < servo2Pos) {
        for ( int j = servo2PPos; j <= servo2Pos; j++) {
          servo02.write(j);
          delay(50);
        }
      }
      servo2PPos = servo2Pos;
    }
    // Move Servo 3
    if (dataIn.startsWith("s3")) {
      String dataInS = dataIn.substring(2, dataIn.length());
      servo3Pos = dataInS.toInt();
      if (servo3PPos > servo3Pos) {
        for ( int j = servo3PPos; j >= servo3Pos; j--) {
          servo03.write(j);
          delay(30);
        }
      }
      if (servo3PPos < servo3Pos) {
        for ( int j = servo3PPos; j <= servo3Pos; j++) {
          servo03.write(j);
          delay(30);
        }
      }
      servo3PPos = servo3Pos;
    }
    // Move Servo 4
    if (dataIn.startsWith("s4")) {
      String dataInS = dataIn.substring(2, dataIn.length());
      servo4Pos = dataInS.toInt();
      if (servo4PPos > servo4Pos) {
        for ( int j = servo4PPos; j >= servo4Pos; j--) {
          servo04.write(j);
          delay(30);
        }
      }
      if (servo4PPos < servo4Pos) {
        for ( int j = servo4PPos; j <= servo4Pos; j++) {
          servo04.write(j);
          delay(30);
        }
      }
      servo4PPos = servo4Pos;
    }
    // Move Servo 5
    if (dataIn.startsWith("s5")) {
      String dataInS = dataIn.substring(2, dataIn.length());
      servo5Pos = dataInS.toInt();
      if (servo5PPos > servo5Pos) {
        for ( int j = servo5PPos; j >= servo5Pos; j--) {
          servo05.write(j);
          delay(30);
        }
      }
      if (servo5PPos < servo5Pos) {
        for ( int j = servo5PPos; j <= servo5Pos; j++) {
          servo05.write(j);
          delay(30);
        }
      }
      servo5PPos = servo5Pos;
    }
    // Move Servo 6
    if (dataIn.startsWith("s6")) {
      String dataInS = dataIn.substring(2, dataIn.length());
      servo6Pos = dataInS.toInt();
      if (servo6PPos > servo6Pos) {
        for ( int j = servo6PPos; j >= servo6Pos; j--) {
          servo06.write(j);
          delay(30);
        }
      }
      if (servo6PPos < servo6Pos) {
        for ( int j = servo6PPos; j <= servo6Pos; j++) {
          servo06.write(j);
          delay(30);
        }
      }
      servo6PPos = servo6Pos; 
    }
    // If button "SAVE" is pressed
    if (dataIn.startsWith("SAVE")) {
      servo01SP[index] = servo1PPos;  // save position into the array
      servo02SP[index] = servo2PPos;
      servo03SP[index] = servo3PPos;
      servo04SP[index] = servo4PPos;
      servo05SP[index] = servo5PPos;
      servo06SP[index] = servo6PPos;
      index++;                        // Increase the array index
    }
    // If button "RUN" is pressed
    if (dataIn.startsWith("RUN")) {
      runservo();  // Automatic mode - run the saved steps 
    }
    // If button "RESET" is pressed
    if ( dataIn == "RESET") {
      memset(servo01SP, 0, sizeof(servo01SP)); // Clear the array data to 0
      memset(servo02SP, 0, sizeof(servo02SP));
      memset(servo03SP, 0, sizeof(servo03SP));
      memset(servo04SP, 0, sizeof(servo04SP));
      memset(servo05SP, 0, sizeof(servo05SP));
      memset(servo06SP, 0, sizeof(servo06SP));
      index = 0;  // Index to 0
    }
  }
}

// Automatic mode custom function - run the saved steps
void runservo() {
  while (dataIn != "RESET") {   // Run the steps over and over again until "RESET" button is pressed
    for (int i = 0; i <= index - 2; i++) {  // Run through all steps(index)
      if (Bluetooth.available() > 0) {      // Check for incomding data
        dataIn = Bluetooth.readString();
        if ( dataIn == "PAUSE") {           // If button "PAUSE" is pressed
          while (dataIn != "RUN") {         // Wait until "RUN" is pressed again
            if (Bluetooth.available() > 0) {
              dataIn = Bluetooth.readString();
              if ( dataIn == "RESET") {     
                break;
              }
            }
          }
        }
        // If speed slider is changed
        if (dataIn.startsWith("ss")) {
          String dataInS = dataIn.substring(2, dataIn.length());
          speedDelay = dataInS.toInt(); // Change servo speed (delay time)
        }
      }
      // Servo 1
      if (servo01SP[i] == servo01SP[i + 1]) {
      }
      if (servo01SP[i] > servo01SP[i + 1]) {
        for ( int j = servo01SP[i]; j >= servo01SP[i + 1]; j--) {
          servo01.write(j);
          delay(speedDelay);
        }
      }
      if (servo01SP[i] < servo01SP[i + 1]) {
        for ( int j = servo01SP[i]; j <= servo01SP[i + 1]; j++) {
          servo01.write(j);
          delay(speedDelay);
        }
      }

      // Servo 2
      if (servo02SP[i] == servo02SP[i + 1]) {
      }
      if (servo02SP[i] > servo02SP[i + 1]) {
        for ( int j = servo02SP[i]; j >= servo02SP[i + 1]; j--) {
          servo02.write(j);
          delay(speedDelay);
        }
      }
      if (servo02SP[i] < servo02SP[i + 1]) {
        for ( int j = servo02SP[i]; j <= servo02SP[i + 1]; j++) {
          servo02.write(j);
          delay(speedDelay);
        }
      }

      // Servo 3
      if (servo03SP[i] == servo03SP[i + 1]) {
      }
      if (servo03SP[i] > servo03SP[i + 1]) {
        for ( int j = servo03SP[i]; j >= servo03SP[i + 1]; j--) {
          servo03.write(j);
          delay(speedDelay);
        }
      }
      if (servo03SP[i] < servo03SP[i + 1]) {
        for ( int j = servo03SP[i]; j <= servo03SP[i + 1]; j++) {
          servo03.write(j);
          delay(speedDelay);
        }
      }

      // Servo 4
      if (servo04SP[i] == servo04SP[i + 1]) {
      }
      if (servo04SP[i] > servo04SP[i + 1]) {
        for ( int j = servo04SP[i]; j >= servo04SP[i + 1]; j--) {
          servo04.write(j);
          delay(speedDelay);
        }
      }
      if (servo04SP[i] < servo04SP[i + 1]) {
        for ( int j = servo04SP[i]; j <= servo04SP[i + 1]; j++) {
          servo04.write(j);
          delay(speedDelay);
        }
      }

      // Servo 5
      if (servo05SP[i] == servo05SP[i + 1]) {
      }
      if (servo05SP[i] > servo05SP[i + 1]) {
        for ( int j = servo05SP[i]; j >= servo05SP[i + 1]; j--) {
          servo05.write(j);
          delay(speedDelay);
        }
      }
      if (servo05SP[i] < servo05SP[i + 1]) {
        for ( int j = servo05SP[i]; j <= servo05SP[i + 1]; j++) {
          servo05.write(j);
          delay(speedDelay);
        }
      }

      // Servo 6
      if (servo06SP[i] == servo06SP[i + 1]) {
      }
      if (servo06SP[i] > servo06SP[i + 1]) {
        for ( int j = servo06SP[i]; j >= servo06SP[i + 1]; j--) {
          servo06.write(j);
          delay(speedDelay);
        }
      }
      if (servo06SP[i] < servo06SP[i + 1]) {
        for ( int j = servo06SP[i]; j <= servo06SP[i + 1]; j++) {
          servo06.write(j);
          delay(speedDelay);
        }
      }
    }
  }
}
```

Tôi hy vọng bạn thích video này và đã học hỏi được điều gì đó mới mẻ. Hãy thoải mái đặt bất kỳ câu hỏi nào trong phần bình luận bên dưới (trên trang gốc) và khám phá [Bộ sưu tập các Dự án Arduino (*Arduino Projects Collection*)](https://howtomechatronics.com/arduino-projects/) của tôi.

---

## PHẦN II — GHI CHÚ & GIẢI THÍCH KỸ THUẬT BỔ SUNG *(Không thuộc văn bản gốc)*

> [!NOTE]
> Phần giải thích dưới đây được trích xuất từ ảnh chụp khối lệnh MIT App Inventor (`Android-App-Bluetooth-Connection-with-Arduino.png`, `Android-Apps-Sliders-Blocks.png`) và phân tích mã nguồn hoàn chỉnh nhằm giúp người đọc nắm rõ toàn bộ cơ chế phối hợp giữa App và Arduino.

1. **Giải mã chi tiết toàn bộ các khối lệnh MIT App Inventor trên 2 hình chụp của tác giả:**
   - **Khối kết nối Bluetooth (`Android-App-Bluetooth-Connection-with-Arduino.png`):**
     - `when BluetoothList.BeforePicking`: Nạp danh sách các thiết bị đã ghép đôi (`BluetoothClient1.AddressesAndNames`) vào `BluetoothList.Elements`. *(Lưu ý: Nút hiển thị chữ `"Connect"` trên màn hình thực chất là một `ListPicker` đặt tên là `BluetoothList`.)*
     - `when BluetoothList.AfterPicking`: Gọi `BluetoothClient1.Connect(address = BluetoothList.Selection)`; nếu thành công thì cập nhật lại `BluetoothList.Elements`.
     - `when Clock1.Timer`: Kiểm tra định kỳ `BluetoothClient1.IsConnected` — nếu đã kết nối thì đặt nhãn `Connected.Text = "Connected"` (màu xanh dương), nếu chưa kết nối thì đặt `Connected.Text = "Disconnected"` (màu đỏ).
     - `when Disconnect.Click`: Gọi `BluetoothClient1.Disconnect`.
     - `when BluetoothClient1.BluetoothError`: Gọi `BluetoothClient1.Disconnect` và cập nhật nhãn về `"Disconnected"` màu đỏ.
   - **Khối điều khiển Slider & Nút lập trình (`Android-Apps-Sliders-Blocks.png`):**
     - `when Servo_01.PositionChanged` .. `Servo_06.PositionChanged`: Gọi `BluetoothClient1.SendText(join("s1", thumbPosition))` .. `join("s6", thumbPosition)`.
     - `when Speed.PositionChanged`: Gọi `BluetoothClient1.SendText(join("ss", thumbPosition))`.
     - `when SAVE.Click`: Gửi `SAVE.Text` (`"SAVE"`) và tăng nhãn đếm số bước `Positions.Text = Positions.Text + 1`.
     - `when RUN.Click`: Đổi màu nền nút `RUN` sang đỏ; nếu `RUN.Text == "PAUSE"` thì gửi `"PAUSE"` rồi đổi chữ trên nút thành `"RUN"`; ngược lại nếu `RUN.Text == "RUN"` thì gửi `"RUN"` rồi đổi chữ trên nút thành `"PAUSE"`.
     - `when RESET.Click`: Gửi `RESET.Text` (`"RESET"`), khôi phục `RUN.Text = "RUN"`, đặt `Positions.Text = 0` và đổi màu nền nút `RUN` về xám đậm.

2. **Các đặc điểm quan trọng của thuật toán điều khiển trong code gốc (sẽ được tài liệu hóa sâu ở PHASE 3):**
   - **Tốc độ di chuyển khác nhau ở chế độ điều khiển tay (`loop()`):** Tác giả đặt cứng thời gian trễ từng độ:
     - `servo01` (Waist): `delay(20)` ms/độ
     - `servo02` (Shoulder): `delay(50)` ms/độ (chậm nhất vì mang tải quán tính toàn cánh tay!)
     - `servo03`..`servo06` (Elbow, Wrist Roll, Wrist Pitch, Gripper): `delay(30)` ms/độ
     - Thanh trượt `Speed` (`"ss"`) **chỉ có hiệu lực trong chế độ tự động `runservo()`** (cập nhật biến `speedDelay`), không làm thay đổi tốc độ kéo slider ở chế độ tay.
   - **Lưu ý vận hành an toàn với code gốc:**
     - Cần nhấn **`SAVE` ít nhất 2 bước** trước khi nhấn **`RUN`** (nếu `index < 2`, điều kiện `i <= index - 2` không chạy và vòng `while (dataIn != "RESET")` sẽ không đọc Bluetooth, buộc phải nhấn nút Reset cứng trên bo Arduino).
     - Không nhấn **`SAVE` quá 50 lần** trong một chu trình (mảng `servoXXSP[50]` có kích thước cố định 50 phần tử).
     - Trong chế độ `runservo()`, lệnh Bluetooth chỉ được kiểm tra **ở đầu mỗi bước chuyển `i`** (giữa các bước đã lưu), nên khi nhấn `PAUSE` hoặc `RESET`, cánh tay sẽ hoàn tất nốt bước chuyển `i -> i+1` hiện tại rồi mới dừng.
