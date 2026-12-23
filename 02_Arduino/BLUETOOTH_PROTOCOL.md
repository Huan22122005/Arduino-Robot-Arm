# BLUETOOTH PROTOCOL – Đặc tả Giao thức Truyền thông Bluetooth (Android App ↔ Arduino)

Tài liệu này mô tả đầy đủ giao thức truyền thông nối tiếp không dây giữa ứng dụng Android (**MIT App Inventor – `Arduino_Robot_Arm_Control`**) và vi điều khiển **Arduino** thông qua module **HC-05**, được xác thực chéo từ mã nguồn gốc (`Arduino_Robot_Arm_Original.ino`) và ảnh chụp khối lệnh gốc (`Android-Apps-Sliders-Blocks.png`, `Android-App-Bluetooth-Connection-with-Arduino.png`).

---

## 1. Tầng Vật lý & Cấu hình UART (`SoftwareSerial`)

| Tham số | Giá trị trong thiết kế gốc | Căn cứ xác thực |
|---|---|---|
| **Module RF** | Bluetooth Classic **HC-05** (SPP – Serial Port Profile, một chiều App → Arduino) | Bài viết & sơ đồ mạch `[A]` |
| **Chân UART trên Arduino** | `SoftwareSerial Bluetooth(3, 4)` (`D3` = Arduino RX ← HC-05 TX; `D4` = Arduino TX → cầu chia áp `1 kΩ / 2 kΩ` → HC-05 RX) | Code gốc dòng 15 & sơ đồ mạch `[A]` |
| **Cấu hình khung truyền** | `38400` bps, 8 data bits, No parity, 1 stop bit (`8N1`) | `Bluetooth.begin(38400)` `[A]` |
| **Cơ chế tách gói (Framing)** | **Không dùng ký tự kết thúc dòng (`\n` / `\r`)**; tách gói dựa trên khoảng lặng thời gian chờ `Bluetooth.setTimeout(1)` (`1 ms`) khi gọi `Bluetooth.readString()` | Code gốc dòng 32, 52 & khối lệnh `.SendText` `[A]` |
| **Chiều truyền dữ liệu** | Đơn công logic (*Simplex* ở tầng ứng dụng): Điện thoại chỉ phát (`SendText`), Arduino chỉ thu (`readString`), Arduino không gửi phản hồi ngược lên App | Code gốc & Blocks `[A]` |

### Phân tích định thời tách gói ở `38400` bps
- Ở cấu hình `38400 8N1` (10 bit/ký tự), tốc độ truyền ký tự là:
  $$R_{\text{char}} = \frac{38400}{10} = 3840\text{ ký tự/giây} \implies T_{\text{char}} \approx 0.2604\text{ ms/ký tự}$$
- Một chuỗi lệnh điển hình dài 4–5 ký tự (ví dụ `"s1120"` hoặc `"RESET"`) mất khoảng $1.04\text{ ms} - 1.30\text{ ms}$ trên đường UART.
- Khi byte đầu tiên tới bộ đệm `SoftwareSerial`, `Bluetooth.available() > 0` kích hoạt `Bluetooth.readString()`. Hàm `Stream::readString()` đọc liên tục các byte nối tiếp nhau cho tới khi **không có byte mới nào xuất hiện trong vòng `1 ms`** (`setTimeout(1)` ≈ thời gian truyền của ~3.8 ký tự), sau đó trả về toàn bộ chuỗi gom được vào biến `dataIn`.

---

## 2. Bảng Tập lệnh Điều khiển Đầy đủ

| Nhóm lệnh | Chuỗi lệnh ASCII gửi từ App | Nguồn phát trên MIT App Inventor | Cách phân tích trên Arduino | Hành vi thực thi trên Cánh tay Robot |
|---|---|---|---|---|
| **Trục 1 (Waist)** | `s1<angle>` *(VD: `s190`, `s1120`)* | `Servo_01.PositionChanged` → `join("s1", thumbPosition)` | `dataIn.startsWith("s1")` → `substring(2).toInt()` | Quay `servo01` (chân `D5`) từng `1°` từ `servo1PPos` tới `servo1Pos`, trễ cứng **`20 ms/độ`** |
| **Trục 2 (Shoulder)** | `s2<angle>` *(VD: `s2150`)* | `Servo_02.PositionChanged` → `join("s2", thumbPosition)` | `dataIn.startsWith("s2")` → `substring(2).toInt()` | Quay `servo02` (chân `D6`) từng `1°` từ `servo2PPos` tới `servo2Pos`, trễ cứng **`50 ms/độ`** |
| **Trục 3 (Elbow)** | `s3<angle>` *(VD: `s335`)* | `Servo_03.PositionChanged` → `join("s3", thumbPosition)` | `dataIn.startsWith("s3")` → `substring(2).toInt()` | Quay `servo03` (chân `D7`) từng `1°` từ `servo3PPos` tới `servo3Pos`, trễ cứng **`30 ms/độ`** |
| **Trục 4 (Wrist Roll)** | `s4<angle>` *(VD: `s4140`)* | `Servo_04.PositionChanged` → `join("s4", thumbPosition)` | `dataIn.startsWith("s4")` → `substring(2).toInt()` | Quay `servo04` (chân `D8`) từng `1°` từ `servo4PPos` tới `servo4Pos`, trễ cứng **`30 ms/độ`** |
| **Trục 5 (Wrist Pitch)** | `s5<angle>` *(VD: `s585`)* | `Servo_05.PositionChanged` → `join("s5", thumbPosition)` | `dataIn.startsWith("s5")` → `substring(2).toInt()` | Quay `servo05` (chân `D9`) từng `1°` từ `servo5PPos` tới `servo5Pos`, trễ cứng **`30 ms/độ`** |
| **Trục 6 (Gripper)** | `s6<angle>` *(VD: `s680`)* | `Servo_06.PositionChanged` → `join("s6", thumbPosition)` | `dataIn.startsWith("s6")` → `substring(2).toInt()` | Quay `servo06` (chân `D10`) từng `1°` từ `servo6PPos` tới `servo6Pos`, trễ cứng **`30 ms/độ`** |
| **Tốc độ tự động** | `ss<delay>` *(VD: `ss20`)* | `Speed.PositionChanged` → `join("ss", thumbPosition)` | `dataIn.startsWith("ss")` *(chỉ đọc bên trong `runservo()`!)* | Cập nhật `speedDelay` (ms/độ) dùng cho các vòng lặp chuyển bước trong chế độ tự động |
| **Lưu bước** | `SAVE` | `SAVE.Click` → `SendText(SAVE.Text)` | `dataIn.startsWith("SAVE")` *(chỉ ở `loop()`)* | Ghi `(servo1PPos..servo6PPos)` vào `servo01SP[index]..servo06SP[index]`, tăng `index++` |
| **Chạy / Tiếp tục** | `RUN` | `RUN.Click` khi nhãn nút đang là `"RUN"` | `dataIn.startsWith("RUN")` ở `loop()`, hoặc thoát `while (dataIn != "RUN")` khi đang `PAUSE` | Gọi `runservo()` phát lại lặp vô hạn các cặp bước `0 -> 1 -> ... -> index - 1`, hoặc tiếp tục sau tạm dừng |
| **Tạm dừng** | `PAUSE` | `RUN.Click` khi nhãn nút đã đổi thành `"PAUSE"` | `dataIn == "PAUSE"` *(so khớp chính xác trong `runservo()`)* | Giữ nguyên tư thế tại đầu bước `i` cho tới khi nhận `"RUN"` (hoặc `"RESET"`) |
| **Xóa & Đặt lại** | `RESET` | `RESET.Click` → `SendText(RESET.Text)` | `dataIn != "RESET"` / `dataIn == "RESET"` *(so khớp chính xác)* | Thoát vòng lặp `runservo()` và xóa toàn bộ 6 mảng `servoXXSP` về `0` (`memset`), đặt `index = 0` |

---

## 3. Sơ đồ Máy Trạng thái Giao thức (State Machine)

```mermaid
stateDiagram-v2
  [*] --> MANUAL_IDLE : Cấp nguồn / setup() (Góc 90,150,35,140,85,80)
  MANUAL_IDLE --> MANUAL_MOVING : Nhận "s1<góc>" .. "s6<góc>"
  MANUAL_MOVING --> MANUAL_IDLE : Hoàn tất vòng for (cập nhật servoXPPos)
  MANUAL_IDLE --> MANUAL_IDLE : Nhận "SAVE" (Lưu vào SP[index], index++)
  MANUAL_IDLE --> MANUAL_IDLE : Nhận "RESET" (memset SP=0, index=0)
  MANUAL_IDLE --> AUTO_RUNNING : Nhận "RUN" (vào hàm runservo())

  AUTO_RUNNING --> AUTO_RUNNING : Đầu bước i nhận "ss<trễ>" (đổi speedDelay)
  AUTO_RUNNING --> AUTO_PAUSED : Đầu bước i nhận "PAUSE"
  AUTO_PAUSED --> AUTO_RUNNING : Nhận "RUN"
  AUTO_PAUSED --> AUTO_EXITING : Nhận "RESET" (thoát while PAUSE, chạy nốt chu kỳ for hiện tại)
  AUTO_RUNNING --> MANUAL_IDLE : Nhận "RESET" & hết vòng for -> về loop() xóa mảng SP=0, index=0
  AUTO_EXITING --> MANUAL_IDLE : Hết vòng for -> về loop() xóa mảng SP=0, index=0
```

---

## 4. Lưu ý Tương thích Giao thức khi Kiểm thử bằng Ứng dụng Terminal bên thứ ba

Nếu người dùng chưa có tệp `.aia` gốc và muốn điều khiển thử cánh tay robot bằng ứng dụng **Serial Bluetooth Terminal** tiêu chuẩn trên Android:
1. **Phải tắt tự động chèn ký tự xuống dòng (`CR` / `LF` = `None`)** khi gửi lệnh `"PAUSE"` và `"RESET"`, vì mã nguồn gốc dùng phép so sánh chuỗi tuyệt đối `if (dataIn == "PAUSE")` và `if (dataIn == "RESET")`! Nếu chuỗi gửi đi là `"RESET\r\n"`, phép so sánh `dataIn == "RESET"` sẽ trả về `false` và robot **không bao giờ thoát được chế độ `runservo()`**.
2. Ngược lại, các lệnh `"s1120"`, `"SAVE"`, `"RUN"` dùng `startsWith(...)` và `toInt()` nên vẫn nhận diện được kể cả khi có hậu tố, miễn là không gửi hai lệnh dính liền nhau trong cùng cửa sổ `1 ms`.
