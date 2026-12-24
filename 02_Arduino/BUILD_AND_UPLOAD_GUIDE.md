# BUILD AND UPLOAD GUIDE – Hướng dẫn Biên dịch, Nạp Chương trình & Cấu hình HC-05

Tài liệu này hướng dẫn từng bước cách biên dịch, nạp mã nguồn cho cả hai phiên bản (`Original_Code` và `Documented_Code`), quy trình an toàn nguồn điện khi nạp USB, và cách kiểm tra/đồng bộ tốc độ baud `38400` cho module Bluetooth **HC-05**.

---

## 1. Yêu cầu Phần cứng & Phần mềm

### Phần cứng mục tiêu
- **Khuyến nghị chuẩn theo sơ đồ gốc:** **Arduino UNO R3** (ATmega328P, 16 MHz, 5V).
- **Cảnh báo nếu dùng Arduino Mega 2560:** Mã nguồn biên dịch được cho `arduino:avr:mega`, nhưng chân `D3` trên Mega **không hỗ trợ ngắt `PCINT` cho `SoftwareSerial` RX**. Nếu giữ nguyên thiết kế faithful, hãy dùng **Arduino UNO** (hoặc Arduino Nano ATmega328P có cùng sơ đồ chân `D3..D10`).

### Phần mềm
- **Cách 1 (Giao diện đồ họa):** Arduino IDE `1.8.19` hoặc `2.3.x` trở lên.
  - Gói bo mạch: `Arduino AVR Boards` (có sẵn mặc định).
  - Thư viện: `SoftwareSerial` (tích hợp sẵn trong gói AVR) và `Servo` (tích hợp sẵn trên IDE hoặc cài qua *Library Manager* → tìm **`Servo` by Michael Margolis, Arduino**).
- **Cách 2 (Dòng lệnh tự động hóa):** `arduino-cli` (`>= 1.0`).

---

## 2. Quy trình An toàn Bắt buộc Trước khi Cắm Cáp USB Nạp Code

> [!CAUTION]
> **Không cấp xung đột hai nguồn 5V cùng lúc và không nạp code khi khâu nhựa chưa căn góc khởi tạo!**

1. **Tách nguồn ngoài 5V khi cắm USB (nếu đấu theo sơ đồ gốc):**
   - Trên sơ đồ gốc của tác giả, cực dương `+5V` của bộ nguồn ngoài nối trực tiếp vào chân **`5V`** của Arduino UNO (không đi qua chân `VIN` hay jack tròn DC).
   - Trước khi cắm cáp USB từ máy tính vào Arduino UNO để nạp chương trình, **hãy tắt hoặc rút nguồn ngoài 5V**, đồng thời tạm rút dây nguồn `+5V` cấp cho dàn 6 servo (để cổng USB máy tính không bị sụt áp do kéo tải 6 servo cùng lúc).
2. **Nếu nạp lần đầu tiên trước khi lắp ráp cơ khí:**
   - Nên nạp chương trình và cấp nguồn 5V cho 6 servo quay không tải về đúng tư thế khởi tạo (`90°, 150°, 35°, 140°, 85°, 80°`) **trước khi** bắt cứng đĩa *round horn* vào các khâu nhựa.

---

## 3. Hướng dẫn Biên dịch & Nạp bằng Arduino IDE

### Chọn phiên bản cần nạp
- **Bản nguyên tác 100% (`Original_Code`):** Mở tệp  
  `02_Arduino/Original_Code/Arduino_Robot_Arm_Original/Arduino_Robot_Arm_Original.ino`
- **Bản tài liệu hóa tiếng Việt chia module (`Documented_Code` – hành vi giống hệt 100%):** Mở tệp  
  `02_Arduino/Documented_Code/Arduino_Robot_Arm_Documented/Arduino_Robot_Arm_Documented.ino`  
  *(Arduino IDE sẽ tự động mở kèm 3 tab module `RobotArmConfig.h`, `RobotArmController.h`, `RobotArmController.cpp` nằm cùng thư mục).*

### Các bước nạp
1. Vào menu **Tools → Board → Arduino AVR Boards → Arduino Uno**.
2. Vào menu **Tools → Port** → chọn cổng COM / `/dev/ttyACM0` (hoặc `/dev/ttyUSB0` đối với bản chip nạp CH340).
3. *(Lưu ý)* Vì module HC-05 nối vào chân `D3` và `D4` (`SoftwareSerial`) chứ **không** dùng chân `D0/D1` (`Hardware Serial`), bạn **không cần rút HC-05** khi nạp code qua USB.
4. Nhấn **Verify (✓)** để kiểm tra biên dịch, sau đó nhấn **Upload (→)**.

---

## 4. Hướng dẫn Biên dịch & Nạp bằng `arduino-cli`

```bash
# 1. Cài đặt core AVR và thư viện Servo (chỉ cần chạy 1 lần)
arduino-cli core update-index
arduino-cli core install arduino:avr
arduino-cli lib install Servo

# 2. Biên dịch kiểm tra bản Original_Code cho Arduino UNO
arduino-cli compile --fqbn arduino:avr:uno --warnings all \
  02_Arduino/Original_Code/Arduino_Robot_Arm_Original

# 3. Biên dịch kiểm tra bản Documented_Code cho Arduino UNO
arduino-cli compile --fqbn arduino:avr:uno --warnings all \
  02_Arduino/Documented_Code/Arduino_Robot_Arm_Documented

# 4. Nạp bản Documented_Code xuống bo mạch (thay /dev/ttyACM0 bằng cổng thực tế)
arduino-cli upload -p /dev/ttyACM0 --fqbn arduino:avr:uno \
  02_Arduino/Documented_Code/Arduino_Robot_Arm_Documented
```

### Thông số bộ nhớ đã kiểm chứng (`arduino:avr@1.8.8`, `Servo@1.3.0`)

| Phiên bản | Cấu hình | Bo mạch (`--fqbn`) | Flash (Program Storage) | SRAM (Global Variables) |
|---|---|---|---|---|
| `Documented_Code` *(Chuẩn Repo)* | **4 DOF / 5 Servo (`D5..D9`)** | `arduino:avr:uno` | **`7 376 / 32 256 B` (`22%`)** | **`749 / 2 048 B` (`36%`)** |
| `Original_Code` *(Lưu trữ gốc)* | 5 DOF / 6 Servo (`D5..D10`) | `arduino:avr:uno` | `8 472 / 32 256 B` (`26%`) | `868 / 2 048 B` (`42%`) |

*(Bản chuẩn `Documented_Code` 4 DOF / 5 Servo tiết kiệm được 1 096 byte Flash và 119 byte SRAM trên Arduino UNO).*

---

## 5. Kiểm tra & Cấu hình Tốc độ Baud `38400` cho Module Bluetooth HC-05

Trong mã nguồn gốc, tác giả khởi tạo:
```cpp
Bluetooth.begin(38400); // Default baud rate of the Bluetooth module
```
Tuy nhiên, đa số module **HC-05** xuất xưởng hiện nay có tốc độ truyền dữ liệu mặc định ở **Communication Mode** là **`9600` bps** (còn `38400` bps chỉ là tốc độ cố định khi giữ nút nhấn để vào **AT Command Mode**!).

Nếu điện thoại đã báo **`Connected`** nhưng kéo thanh trượt servo không quay, hãy cấu hình tốc độ truyền dữ liệu của HC-05 sang **`38400` bps** để khớp 100% với code gốc như sau:

1. **Vào chế độ AT Mode trên HC-05:**
   - Ngắt nguồn `VCC` của HC-05.
   - Nhấn và **giữ nút nhỏ** trên bo HC-05 trong lúc cấp lại nguồn `VCC` (5V). Đèn LED trên HC-05 sẽ **nháy chậm ~2 giây/lần** (báo hiệu đã vào AT Mode ở tốc độ cố định `38400` baud).
2. **Nạp tạm một sketch cầu nối AT (Pass-through) lên Arduino UNO** (với cùng sơ đồ nối dây `D3` = Arduino RX, `D4` = Arduino TX qua cầu chia áp `1kΩ/2kΩ`):
   ```cpp
   #include <SoftwareSerial.h>
   SoftwareSerial BT(3, 4); // RX=D3, TX=D4
   void setup() {
     Serial.begin(9600);
     BT.begin(38400); // Tốc độ cố định của HC-05 trong AT Mode
   }
   void loop() {
     if (BT.available()) Serial.write(BT.read());
     if (Serial.available()) BT.write(Serial.read());
   }
   ```
3. Mở **Serial Monitor** ở `9600 baud`, chọn chế độ kết thúc dòng **`Both NL & CR`**, gửi lần lượt:
   - `AT` → Phản hồi `OK`
   - `AT+UART?` → Kiểm tra baud hiện tại (ví dụ `+UART:9600,0,0`)
   - `AT+UART=38400,0,0` → Đặt tốc độ chế độ truyền dữ liệu thành **`38400` bps, 1 stop bit, no parity** (phản hồi `OK`)
   - `AT+ROLE=0` → Đảm bảo chế độ Slave (`OK`)
4. Ngắt nguồn HC-05 và cấp nguồn lại bình thường (không giữ nút; LED nháy nhanh), sau đó nạp lại chương trình điều khiển cánh tay robot (`Original_Code` hoặc `Documented_Code`).
