# 09_Images – Danh mục hình ảnh dự án

Thư mục này lưu trữ tách biệt:
- `original/`: **14 hình ảnh gốc** tải trực tiếp từ bài viết của tác giả Dejan (HowToMechatronics), kiểm toàn vẹn bằng [`original/SHA256SUMS`](original/SHA256SUMS).
- `generated/`: Hình ảnh kỹ thuật kết xuất độ phân giải cao từ bản vẽ vector tạo mới của dự án:
  - [`generated/Schematic_Diagram.png`](generated/Schematic_Diagram.png) (`1600 × 1120 px`) – Sơ đồ nguyên lý mạch điện xuất từ [`04_Electronics/Schematic_Diagram.svg`](../04_Electronics/Schematic_Diagram.svg).
  - [`generated/Wiring_Diagram.png`](generated/Wiring_Diagram.png) (`1600 × 1060 px`) – Sơ đồ đấu nối dây thực tế xuất từ [`04_Electronics/Wiring_Diagram.svg`](../04_Electronics/Wiring_Diagram.svg).

## Danh mục 14 hình ảnh gốc (`original/`)

| STT | Tên tệp | Kích thước (px) | Mục trong bài gốc | Nội dung kỹ thuật |
|---:|---|---|---|---|
| 1 | `Arduino-Robot-Arm-3D-Model.jpg` | 750 × 643 | 2. 3D Model | Ảnh render SolidWorks toàn bộ cánh tay 5 DOF + gripper, chú thích vị trí `MG996R Servo` và `SG90 Micro Servo` |
| 2 | `Creality-CR-10-3D-Printer-Robot-Arm-Base-Part.jpg` | 960 × 540 | 3. 3D Printing | Quá trình in chi tiết đế `Base` màu trắng trên máy in Creality CR-10 |
| 3 | `Arduino-Robot-Arm-Parts.jpg` | 960 × 641 | 3. 3D Printing | Toàn bộ **14 chi tiết nhựa đã in 3D** (5 chi tiết thân chính + 9 chi tiết cụm tay kẹp) |
| 4 | `assembling-the-robot-arm.jpg` | 960 × 540 | 4. Assembling | Đế `Base` đã lắp servo MG996R trục Waist (servo 1) và bắt đĩa servo tròn (round horn) |
| 5 | `Arduino-Robot-Arm-Base-Assembly.jpg` | 960 × 540 | 4. Assembling | Cụm `Waist` màu xanh đặt lên trên `Base` và bắt cố định vào round horn bằng 2 vít, kèm servo MG996R trục Shoulder (servo 2) |
| 6 | `robotic-arm-sholder-arm.jpg` | 960 × 540 | 4. Assembling | Lắp khâu `Arm 01` vào trục ra servo Shoulder thông qua round horn bắt sẵn trên khâu |
| 7 | `Robot-arm-shoulder-axis-strenght-added-with-a-rubber-band.jpg` | 960 × 540 | 4. Assembling | Cách móc dây chun (rubber band) trợ lực tại khớp vai (Shoulder) để giảm tải tĩnh cho servo MG996R |
| 8 | `3D-Printer-Robot-Arm.jpg` | 960 × 540 | 4. Assembling | Cụm tay kẹp song song (bánh răng + thanh truyền + 2 má kẹp) lắp bằng bulông & đai ốc M4 trước khi gắn lên cổ tay |
| 9 | `Arduino-Robotic-Arm-3D-Printed.jpg` | 850 × 886 | 4. Assembling | Cánh tay robot hoàn chỉnh sau khi lắp toàn bộ 6 servo và cụm gripper |
| 10 | `Arduino-Robot-Arm-Schematic-Circuit-Diagram.png` | 1280 × 789 | 5. Circuit Diagram | Sơ đồ đấu nối đầy đủ: Arduino UNO, 3×MG996R + 3×SG90 (D5..D10), nguồn ngoài 5V, HC-05 (D3/D4 + cầu chia áp 1kΩ/2kΩ) |
| 11 | `Arduino-Robot-Arm-Control-Android-App.png` | 420 × 800 | 7. Android App | Giao diện ứng dụng Android trên điện thoại: Connect/Disconnect, hình minh họa khớp nối tới 6 slider + slider Speed, nút SAVE/RUN/RESET |
| 12 | `Android-App-development-with-MIT-App-Inventor.png` | 1280 × 909 | 7. Android App | Giao diện MIT App Inventor Designer của project `Arduino_Robot_Arm_Control` (cây component, media files, thuộc tính `Canvas1`) |
| 13 | `Android-App-Bluetooth-Connection-with-Arduino.png` | 828 × 842 | 7. Android App | Khối lệnh (Blocks) xử lý kết nối/ngắt kết nối Bluetooth (`BluetoothList`, `BluetoothClient1`, `Clock1`) |
| 14 | `Android-Apps-Sliders-Blocks.png` | 1287 × 1023 | 7. Android App | Khối lệnh (Blocks) của 6 slider `Servo_01`..`Servo_06`, slider `Speed`, và 3 nút `SAVE`, `RUN` (chuyển đổi `RUN`/`PAUSE`), `RESET` |
