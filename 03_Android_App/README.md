# 03_Android_App – Ứng dụng Điều khiển Android (MIT App Inventor — Cấu hình 4 DOF / 5 Servo)

## 1. Kiến trúc Ứng dụng MIT App Inventor cho Cấu hình Chuẩn 4 DOF / 5 Servo

Cấu hình chuẩn của repository sử dụng **4 bậc tự do + 1 cơ cấu kẹp = 5 động cơ servo** (`D5..D9`), giữ nguyên 100% nguyên lý giao tiếp Bluetooth SPP (`38400` bps) và cơ chế dạy bước (`SAVE` / `RUN` / `PAUSE` / `RESET`) của tác giả Dejan (HowToMechatronics).

### Bảng Ánh xạ Thanh trượt (Sliders) & Nút nhấn trong Ứng dụng 4 DOF / 5 Servo

| Thành phần UI trên MIT App Inventor | Loại Component | Chuỗi gửi qua `BluetoothClient1.SendText` | Khớp điều khiển tương ứng trên Arduino | Góc khởi tạo chuẩn |
|---|---|---|---|---|
| `BluetoothList` *(nhãn `"Connect"`)* | `ListPicker` | *(Kết nối SPP tới địa chỉ MAC của HC-05)* | Module `HC-05` (`D3/D4`) | — |
| `Disconnect` | `Button` | *(Ngắt kết nối SPP)* | Module `HC-05` | — |
| `Servo_01` – **Waist** | `Slider` | `join("s1", thumbPosition)` | `servo01` (`D5` – `MG996R`, Xoay đế) | `90°` |
| `Servo_02` – **Shoulder** | `Slider` | `join("s2", thumbPosition)` | `servo02` (`D6` – `MG996R`, Khớp vai) | `150°` |
| `Servo_03` – **Elbow** | `Slider` | `join("s3", thumbPosition)` | `servo03` (`D7` – `MG996R`, Khớp khuỷu) | `35°` |
| `Servo_04` – **Wrist** | `Slider` | `join("s4", thumbPosition)` | `servo04` (`D8` – `SG90`, Cổ tay đơn) | `85°` *(Pitch)* / `140°` *(Roll)* |
| `Servo_05` – **Grip** | `Slider` | `join("s5", thumbPosition)` | `servo05` (`D9` – `SG90`, Tay kẹp) | `80°` |
| `Speed` – **Speed** | `Slider` | `join("ss", thumbPosition)` | Biến `speedDelay` (ms/độ khi chạy tự động) | `20` ms |
| `SAVE` | `Button` | `"SAVE"` *(cộng thêm `+1` vào nhãn `Positions`)* | Lưu `(servo1PPos..servo5PPos)` vào `SP[index]` | — |
| `RUN` *(đổi nhãn `"PAUSE"`)* | `Button` | `"RUN"` / `"PAUSE"` | Chạy lặp tự động `runservo()` / Tạm dừng | — |
| `RESET` | `Button` | `"RESET"` *(đặt `Positions = 0`, nút `RUN` về xám)* | Xóa `servo01SP..servo05SP` về `0`, `index = 0` | — |

> [!TIP]
> **Tương thích ngược nếu cài trực tiếp tệp APK 6 thanh trượt gốc của tác giả:**
> Trên ứng dụng 6 thanh trượt gốc (xem ảnh `09_Images/original/Android-Apps-Sliders-Blocks.png`), thanh trượt `Grip` trên cùng gửi tiền tố `"s6"`. Trong tệp [`RobotArmConfig.h`](../02_Arduino/Documented_Code/Arduino_Robot_Arm_Documented/RobotArmConfig.h), bạn chỉ cần đổi cờ `ACCEPT_LEGACY_S6_FOR_GRIPPER` từ `0` sang `1` là có thể dùng ngay APK 6 slider gốc để điều khiển cánh tay 5 servo (khi đó thanh trượt `Grip` gửi `"s6"` sẽ điều khiển trực tiếp `servo05` ở chân `D9`).

## 2. Tư liệu Khối lệnh Gốc & Trạng thái Tệp `.aia`
- Toàn bộ 4 ảnh chụp giao diện Designer và Blocks gốc của tác giả được lưu tại [`09_Images/original/`](../09_Images/original/) và giải mã từng khối tại [Chương 7](../01_Documentation/07_Ung_Dung_Android_Va_Ma_Nguon_Hoan_Chinh.md).
- Tệp `.aia` gốc trên trang chủ HowToMechatronics (`?wpdmdl=4911`) hiện bị khóa quyền thành viên (`BLOCKED`). Khi tự dựng hoặc chỉnh sửa tệp `.aia` trên MIT App Inventor cho bản **4 DOF / 5 Servo**, chỉ cần xóa 1 thanh trượt cổ tay dư (`Servo_06`), giữ đúng 5 thanh trượt `Servo_01..Servo_05` gắn với tiền tố `"s1".."s5"` theo bảng trên.
