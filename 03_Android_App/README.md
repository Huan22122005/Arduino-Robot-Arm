# 03_Android_App – Ứng dụng Android (MIT App Inventor)

## Trạng thái hiện tại (PHASE 1)
- **Giao diện & logic khối lệnh (Blocks):** Đã thu thập đầy đủ 4 ảnh chụp gốc từ bài viết (xem [`09_Images/original/`](../09_Images/original/)):
  1. `Arduino-Robot-Arm-Control-Android-App.png` – Giao diện thực tế trên điện thoại.
  2. `Android-App-development-with-MIT-App-Inventor.png` – Cấu trúc Designer của project `Arduino_Robot_Arm_Control`.
  3. `Android-App-Bluetooth-Connection-with-Arduino.png` – Toàn bộ khối lệnh Bluetooth (`BluetoothList`, `BluetoothClient1`, `Clock1`, `Disconnect`).
  4. `Android-Apps-Sliders-Blocks.png` – Toàn bộ khối lệnh 6 slider (`Servo_01`..`Servo_06`), slider `Speed`, và các nút `SAVE`, `RUN`/`PAUSE`, `RESET`.
- **Tệp dự án gốc (`.aia` / `.apk`):** 🔒 **GATED** — Liên kết tải trên trang chủ (`?wpdmdl=4911`, dung lượng 24.85 KB) yêu cầu quyền tải thành viên trên HowToMechatronics.

## Đặc tả giao thức Bluetooth đã xác nhận từ Blocks & Code Arduino
- **Tốc độ baud trong code Arduino:** `38400` bps, không có ký tự xuống dòng kết thúc chuỗi (dựa vào `Bluetooth.setTimeout(1)` và `Bluetooth.readString()`).
- **Lệnh gửi từ App sang Arduino (`BluetoothClient1.SendText`):**
  - `s1<thumbPosition>` → Waist (`servo01`, chân D5, góc khởi tạo `90°`)
  - `s2<thumbPosition>` → Shoulder (`servo02`, chân D6, góc khởi tạo `150°`)
  - `s3<thumbPosition>` → Elbow (`servo03`, chân D7, góc khởi tạo `35°`)
  - `s4<thumbPosition>` → Wrist Roll (`servo04`, chân D8, góc khởi tạo `140°`)
  - `s5<thumbPosition>` → Wrist Pitch (`servo05`, chân D9, góc khởi tạo `85°`)
  - `s6<thumbPosition>` → Grip / Gripper (`servo06`, chân D10, góc khởi tạo `80°`)
  - `ss<thumbPosition>` → Speed (`speedDelay`, mặc định `20` ms trong chế độ tự động)
  - `SAVE` → Lưu tư thế hiện tại vào mảng bước (`index++`), tăng bộ đếm hiển thị `Positions` trên App.
  - `RUN` → Bắt đầu chạy lặp tự động (nút `RUN` trên App đổi nhãn thành `PAUSE` và nền màu đỏ); khi đang tạm dừng, nhấn lại gửi `RUN` để tiếp tục.
  - `PAUSE` → Tạm dừng trong vòng lặp `runservo()` (nút trên App đổi nhãn về `RUN`).
  - `RESET` → Thoát/xóa mảng bước đã lưu về `0`, đặt `Positions` về `0`, khôi phục nhãn nút `RUN`.

## Hướng dẫn bổ sung tệp gốc (dành cho người dùng)
Nếu bạn có quyền tải tệp dự án MIT App Inventor gốc từ HowToMechatronics, hãy đặt tệp vào:
`03_Android_App/Original/` để xác nhận chính xác các thuộc tính `MinValue`, `MaxValue`, `ThumbPosition` của từng slider.
