# Chương 5: Sơ đồ Mạch điện Cánh tay Robot Arduino (Arduino Robot Arm Circuit Diagram)

- **Bài viết gốc:** [DIY Arduino Robot Arm with Smartphone Control – Arduino Robot Arm Circuit Diagram](https://howtomechatronics.com/projects/diy-arduino-robot-arm-with-smartphone-control/#h-arduino-robot-arm-circuit-diagram)
- **Điều hướng:** [← Chương 4 – Lắp ráp](04_Lap_Rap.md) · [Mục lục Tài liệu](README.md) · [Chương 6 – Mã nguồn Arduino →](06_Ma_Nguon_Arduino.md)

---

## PHẦN I — BẢN DỊCH SÁT NGHĨA TỪ NGUỒN GỐC

### Sơ đồ Mạch điện Cánh tay Robot Arduino (*Arduino Robot Arm Circuit Diagram*)

Giai đoạn tiếp theo là kết nối phần điện tử. Sơ đồ mạch điện của dự án này thực chất khá đơn giản. Chúng ta chỉ cần một bo mạch **Arduino** (*Arduino board*) và một module Bluetooth **HC-05** (*HC-05 Bluetooth module*) để giao tiếp với điện thoại thông minh (*smartphone*). Các chân tín hiệu điều khiển của sáu [động cơ servo (*servo motors*)](https://howtomechatronics.com/how-it-works/how-servo-motors-work-how-to-control-servos-using-arduino/) được kết nối tới sáu chân số (*digital pins*) của bo mạch Arduino.

![Sơ đồ Mạch điện Nguyên lý Cánh tay Robot Arduino](../09_Images/original/Arduino-Robot-Arm-Schematic-Circuit-Diagram.png)
*Chú thích ảnh gốc (`alt`): Sơ đồ Mạch điện Nguyên lý Cánh tay Robot Arduino (`Arduino Robot Arm Schematic Circuit Diagram`). Bản dịch các nhãn chữ trên sơ đồ gốc:*
- *Tiêu đề trên ảnh: `DIY Arduino Robot Arm with Smartphone Control` (Tự làm Cánh tay Robot Arduino điều khiển bằng Điện thoại thông minh).*
- *Nhãn 6 động cơ servo từ trái sang phải: `Waist` (Trục xoay đế – `MG996R`), `Shoulder` (Trục vai – `MG996R`), `Elbow` (Trục khuỷu – `MG996R`), `Wrist Roll` (Cổ tay xoay – `SG90 Micro`), `Wrist Pitch` (Cổ tay gập – `SG90 Micro`), `Gripper` (Tay kẹp – `SG90 Micro`).*
- *Nguồn bên trái: `5V External Power Source` (Nguồn điện 5V bên ngoài).*
- *Vi điều khiển & truyền thông: `Arduino UNO`, module `HC-05`, cặp điện trở cầu chia áp `1K` và `2K`.*
- *Góc dưới bên phải: `Custom Build Android App using MIT App Inventor` (Ứng dụng Android tự thiết kế bằng MIT App Inventor).*

Để cấp nguồn cho các động cơ servo, chúng ta cần nguồn điện 5V, nhưng nguồn này bắt buộc phải đến từ một bộ nguồn bên ngoài (*external power source*) bởi vì bo mạch Arduino không thể chịu được lượng dòng điện mà tất cả các động cơ servo có thể tiêu thụ. Bộ nguồn này phải có khả năng cung cấp dòng điện ít nhất là 2A. Vì vậy, một khi chúng ta đã kết nối mọi thứ lại với nhau, chúng ta có thể chuyển sang bước lập trình cho Arduino và tạo ứng dụng Android.

Bạn có thể tìm mua các linh kiện cần thiết cho ví dụ này từ các liên kết bên dưới:

- **MG996R Servo Motor** *(Động cơ Servo MG996R)*: **[Amazon](https://amzn.to/2MjzD55 "MG996R Servo - Amazon") / [Banggood](https://howtomechatronics.com/recommends/mg996r-servo-banggood/ "MG996R Servo - Banggood") / [AliExpress](https://howtomechatronics.com/recommends/mg996r-servo-aliexpress/ "MG996R Servo – Aliexpress")**
- **SG90 Micro Servo Motor** *(Động cơ Micro Servo SG90)*: **[Amazon](https://howtomechatronics.com/recommends/micro-servo-motor-amazon/ "Micro Servo Motor - Amazon") / [Banggood](https://howtomechatronics.com/recommends/micro-servo-motor-banggood/ "Micro Servo Motor - Banggood") / [AliExpress](https://howtomechatronics.com/recommends/micro-servo-motor-aliexpress/ "Micro Servo Motor – Aliexpress")**
- **HC-05 Bluetooth Module** *(Module Bluetooth HC-05)*: **[Amazon](https://amzn.to/2AHmFga "HC-05 Bluetooth - Amazon") / [Banggood](https://howtomechatronics.com/recommends/hc-05-bluetooth-banggood/ "HC-05 Bluetooth - Banggood") / [AliExpress](https://howtomechatronics.com/recommends/hc-05-bluetooth-aliexpress/ "HC-05 Bluetooth – Aliexpress")**
- **Arduino Board** *(Bo mạch Arduino)*: **[Amazon](https://howtomechatronics.com/recommends/arduino-mega-board-amazon/ "Arduino Mega Board - Amazon") / [Banggood](https://howtomechatronics.com/recommends/arduino-mega-board-bg/ "Arduino Mega Board - Banggod") / [AliExpress](https://howtomechatronics.com/recommends/arduino-uno-aliexpress/ "Arduino Uno - Aliexpress")**
- **5V 2A DC Power Supply** *(Bộ nguồn một chiều 5V 2A)*: **[Amazon](https://howtomechatronics.com/recommends/5v-2a-dc-power-amazon/ "5V 2A DC Power - Amazon") / [Banggood](https://howtomechatronics.com/recommends/5v-2a-dc-power-banggood/ "5V 2A DC Power - Banggood") / [AliExpress](https://howtomechatronics.com/recommends/5v-2a-dc-power-aliexpress/ "5V 2A DC Power – Aliexpress")**

*Tuyên bố miễn trừ/tiết lộ của tác giả (Disclosure): Đây là các liên kết tiếp thị liên kết (affiliate links). Với tư cách là Cộng tác viên Amazon (Amazon Associate), tôi nhận được hoa hồng từ các giao dịch mua hàng đủ điều kiện.*

---

## PHẦN II — GHI CHÚ & GIẢI THÍCH KỸ THUẬT BỔ SUNG *(Không thuộc văn bản gốc)*

> [!WARNING]
> **Ba lưu ý kỹ thuật sống còn về điện tử và nguồn cấp** rút ra từ việc đối chiếu sơ đồ gốc, datasheet servo và mã nguồn:

1. **Bảng tra cứu chân đấu nối chi tiết đọc trực tiếp từ sơ đồ gốc:**

   | Khối / Linh kiện | Chân linh kiện | Đấu nối tới | Ghi chú kỹ thuật |
   |---|---|---|---|
   | Servo 1 – Waist (`MG996R`) | Signal (Cam) / VCC (Đỏ) / GND (Đen) | Arduino `D5` / `+5V_EXT` / `GND` | Trục xoay đế |
   | Servo 2 – Shoulder (`MG996R`) | Signal (Xanh lam) / VCC / GND | Arduino `D6` / `+5V_EXT` / `GND` | Trục khớp vai |
   | Servo 3 – Elbow (`MG996R`) | Signal (Xanh lá) / VCC / GND | Arduino `D7` / `+5V_EXT` / `GND` | Trục khớp khuỷu |
   | Servo 4 – Wrist Roll (`SG90`) | Signal (Tím) / VCC / GND | Arduino `D8` / `+5V_EXT` / `GND` | Trục xoay cổ tay |
   | Servo 5 – Wrist Pitch (`SG90`) | Signal (Vàng) / VCC / GND | Arduino `D9` / `+5V_EXT` / `GND` | Trục gập cổ tay |
   | Servo 6 – Gripper (`SG90`) | Signal (Xanh non) / VCC / GND | Arduino `D10` / `+5V_EXT` / `GND` | Cơ cấu đóng/mở kẹp |
   | Bluetooth `HC-05` | `VCC` / `GND` | `+5V` / `GND` chung | Module breakout HC-05 có LDO 3.3V trên bo nên cấp `VCC = 5V` được |
   | Bluetooth `HC-05` | `TXD` (mức logic 3.3V) | Arduino `D3` (`SoftwareSerial RX`) | Mức `HIGH` 3.3V vượt ngưỡng $V_{IH} \approx 3.0\text{ V}$ của ATmega328P @ 5V nên nối thẳng được |
   | Bluetooth `HC-05` | `RXD` (chỉ chịu 3.3V!) | Nút giữa cầu chia áp `1 kΩ` (từ Arduino `D4`) và `2 kΩ` (xuống `GND`) | Hạ mức logic `D4` (`SoftwareSerial TX`) từ $5\text{ V}$ xuống $5 \times \frac{2}{1+2} \approx 3.33\text{ V}$ để bảo vệ chân `RXD` của HC-05 |

2. **Cảnh báo mâu thuẫn liên kết mua `Arduino Mega`:**
   - Trong danh sách linh kiện ở trên, liên kết Amazon và Banggood của tác giả trỏ sang **Arduino Mega**, trong khi sơ đồ mạch vẽ **Arduino UNO** và mã nguồn dùng `SoftwareSerial Bluetooth(3, 4)`.
   - Trên **Arduino Mega 2560**, thư viện `SoftwareSerial` **không thể nhận dữ liệu (`RX`) trên chân `D3`** vì chân `D3` của vi điều khiển ATmega2560 không có ngắt thay đổi mức chân (`PCINT`). Do đó, để tái tạo trung thực và hoạt động ngay theo sơ đồ gốc, cần sử dụng **Arduino UNO** (hoặc nếu bắt buộc dùng Mega thì phải đổi chân RX hoặc dùng `Serial1`/`Serial2`/`Serial3` phần cứng — sẽ tài liệu hóa chi tiết ở **PHASE 3** và **PHASE 6**).

3. **Đánh giá sơ bộ công suất nguồn 5V (không mặc định 5V 2A luôn đủ):**
   - Trong bài viết, tác giả nêu nguồn cần *"at least 2A"* (ít nhất 2A), phù hợp khi code gốc chỉ cho **từng servo chạy tuần tự từng trục một** và tải nhẹ.
   - Tuy nhiên, theo datasheet của `MG996R`, dòng khởi động/dòng hãm (*stall current*) ở 4.8V–6V của **mỗi** động cơ `MG996R` có thể lên tới **1.4 A – 2.5 A**, cộng thêm 3 servo `SG90` (~0.5 A – 0.65 A stall mỗi con) và dòng giữ tải tĩnh đồng thời ở khớp vai/khuỷu/kẹp. Nếu khớp vai bị quá tải hoặc lúc mới cấp điện cả 6 servo cùng giật về góc `setup()`, nguồn `5V 2A` có thể bị sụt áp (*brown-out*), làm reset Arduino UNO (vì trên sơ đồ gốc đường `+5V_EXT` nối trực tiếp vào chân `5V` của Arduino!). Phân tích tính toán dòng chi tiết sẽ được trình bày đầy đủ trong **PHASE 6 (`04_Electronics/`)**.
