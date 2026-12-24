# BLUETOOTH PROTOCOL – Đặc tả Giao thức Truyền thông Bluetooth (Cấu hình 4 DOF / 5 Servo)

Tài liệu này mô tả đầy đủ giao thức truyền thông nối tiếp không dây giữa ứng dụng Android (**MIT App Inventor**) và vi điều khiển **Arduino UNO** qua module **HC-05** cho cấu hình chuẩn **4 DOF, 5 Servo (`D5..D9`)** của repository (đồng thời ghi chú sự khác biệt với bản 6 servo lưu trữ tại `Original_Code`).

---

## 1. Tầng Vật lý & Cấu hình UART (`SoftwareSerial`)

| Tham số | Giá trị chuẩn | Căn cứ xác thực |
|---|---|---|
| **Module RF** | Bluetooth Classic **HC-05** (SPP – Serial Port Profile, một chiều App → Arduino) | Thiết kế gốc `[A]` |
| **Chân UART trên Arduino** | `SoftwareSerial Bluetooth(3, 4)` (`D3` = Arduino RX ← HC-05 TXD; `D4` = Arduino TX → cầu chia áp `1 kΩ / 2 kΩ` → HC-05 RXD) | Code & sơ đồ gốc `[A]` |
| **Cấu hình khung truyền** | `38400` bps, 8 data bits, No parity, 1 stop bit (`8N1`) | `Bluetooth.begin(38400)` `[A]` |
| **Cơ chế tách gói (Framing)** | **Không dùng ký tự kết thúc dòng (`\n` / `\r`)**; tách gói theo khoảng lặng `Bluetooth.setTimeout(1)` (`1 ms`, tương đương ~3.8 ký tự ở `38400` bps) khi gọi `Bluetooth.readString()` | Code gốc `[A]` |

---

## 2. Bảng Tập lệnh Điều khiển Chuẩn (4 DOF / 5 Servo — `Documented_Code`)

| Nhóm lệnh | Chuỗi lệnh ASCII gửi từ App | Nguồn phát trên MIT App Inventor | Cách phân tích trên Arduino | Hành vi thực thi trên Cánh tay Robot |
|---|---|---|---|---|
| **Trục 1 – Waist (DOF 1)** | `s1<angle>` *(VD: `s190`, `s1120`)* | `Servo_01.PositionChanged` → `join("s1", thumbPosition)` | `dataIn.startsWith("s1")` → `substring(2).toInt()` | Quay `servo01` (`MG996R`, chân **`D5`**) từng `1°`, trễ cứng **`20 ms/độ`** |
| **Trục 2 – Shoulder (DOF 2)** | `s2<angle>` *(VD: `s2150`)* | `Servo_02.PositionChanged` → `join("s2", thumbPosition)` | `dataIn.startsWith("s2")` → `substring(2).toInt()` | Quay `servo02` (`MG996R`, chân **`D6`**) từng `1°`, trễ cứng **`50 ms/độ`** |
| **Trục 3 – Elbow (DOF 3)** | `s3<angle>` *(VD: `s335`)* | `Servo_03.PositionChanged` → `join("s3", thumbPosition)` | `dataIn.startsWith("s3")` → `substring(2).toInt()` | Quay `servo03` (`MG996R`, chân **`D7`**) từng `1°`, trễ cứng **`30 ms/độ`** |
| **Trục 4 – Wrist (DOF 4)** | `s4<angle>` *(VD: `s485`)* | `Servo_04.PositionChanged` → `join("s4", thumbPosition)` | `dataIn.startsWith("s4")` → `substring(2).toInt()` | Quay `servo04` (`SG90`, chân **`D8`**) từng `1°`, trễ cứng **`30 ms/độ`** |
| **Tay kẹp – Gripper** | `s5<angle>` *(VD: `s580`)* | `Servo_05.PositionChanged` → `join("s5", thumbPosition)` | `dataIn.startsWith("s5")` → `substring(2).toInt()` *(hỗ trợ thêm `"s6"` nếu bật `ACCEPT_LEGACY_S6_FOR_GRIPPER`)* | Quay `servo05` (`SG90`, chân **`D9`**) từng `1°`, trễ cứng **`30 ms/độ`** |
| **Tốc độ tự động** | `ss<delay>` *(VD: `ss20`)* | `Speed.PositionChanged` → `join("ss", thumbPosition)` | `dataIn.startsWith("ss")` *(bên trong `runservo()`)* | Cập nhật `speedDelay` (ms/độ) cho cả 5 servo trong chế độ tự động |
| **Lưu bước** | `SAVE` | `SAVE.Click` | `dataIn.startsWith("SAVE")` | Ghi `(servo1PPos..servo5PPos)` vào `servo01SP[index]..servo05SP[index]`, tăng `index++` |
| **Chạy / Tiếp tục** | `RUN` | `RUN.Click` (nhãn `"RUN"`) | `dataIn.startsWith("RUN")` / thoát `PAUSE` | Gọi `runservo()` phát lại lặp vô hạn các cặp bước `0 -> 1 -> ... -> index - 1` |
| **Tạm dừng** | `PAUSE` | `RUN.Click` (nhãn `"PAUSE"`) | `dataIn == "PAUSE"` *(so khớp tuyệt đối)* | Đứng chờ tại đầu bước `i` cho tới khi nhận `"RUN"` (hoặc `"RESET"`) |
| **Xóa & Đặt lại** | `RESET` | `RESET.Click` | `dataIn == "RESET"` *(so khớp tuyệt đối)* | Thoát `runservo()` và `memset` xóa toàn bộ 5 mảng `servo01SP..05SP` về `0`, `index = 0` |

*(Ghi chú đối chiếu: Trong bản lưu trữ 6 servo `Original_Code`, `s4` là Wrist Roll `D8`, `s5` là Wrist Pitch `D9`, và `s6` là Gripper `D10`).*

---

## 3. Sơ đồ Máy Trạng thái Giao thức (State Machine)

```mermaid
stateDiagram-v2
  [*] --> MANUAL_IDLE : Cấp nguồn / setup() (5 servo D5..D9 về 90,150,35,85,80)
  MANUAL_IDLE --> MANUAL_MOVING : Nhận "s1<góc>" .. "s5<góc>"
  MANUAL_MOVING --> MANUAL_IDLE : Hoàn tất vòng for (cập nhật servo1PPos..servo5PPos)
  MANUAL_IDLE --> MANUAL_IDLE : Nhận "SAVE" (Lưu 5 trục vào SP[index], index++)
  MANUAL_IDLE --> MANUAL_IDLE : Nhận "RESET" (memset 5 mảng SP=0, index=0)
  MANUAL_IDLE --> AUTO_RUNNING : Nhận "RUN" (vào hàm runservo())

  AUTO_RUNNING --> AUTO_RUNNING : Đầu bước i nhận "ss<trễ>" (đổi speedDelay)
  AUTO_RUNNING --> AUTO_PAUSED : Đầu bước i nhận "PAUSE"
  AUTO_PAUSED --> AUTO_RUNNING : Nhận "RUN"
  AUTO_PAUSED --> AUTO_EXITING : Nhận "RESET" (thoát while PAUSE, chạy nốt chu kỳ for hiện tại)
  AUTO_RUNNING --> MANUAL_IDLE : Nhận "RESET" & hết vòng for -> về loop() xóa 5 mảng SP=0, index=0
  AUTO_EXITING --> MANUAL_IDLE : Hết vòng for -> về loop() xóa 5 mảng SP=0, index=0
```

---

## 4. Lưu ý Tương thích khi Kiểm thử bằng Ứng dụng Serial Bluetooth Terminal
- Bắt buộc đặt chế độ ký tự kết thúc dòng (**Newline / Line Ending**) thành **`None`** vì các lệnh `"PAUSE"` và `"RESET"` so sánh chuỗi chính xác tuyệt đối (`==`). Nếu chuỗi kèm `\r\n`, lệnh `"RESET\r\n"` sẽ không khớp và robot không thoát khỏi vòng lặp tự động.
