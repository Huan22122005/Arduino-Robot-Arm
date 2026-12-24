# 02_Arduino – Mã nguồn Vi điều khiển Arduino & Đặc tả Giao thức (Chuẩn 4 DOF / 5 Servo)

Thư mục này chứa toàn bộ mã nguồn điều khiển vi điều khiển Arduino của dự án Cánh tay Robot, bao gồm:
- **Phiên bản chuẩn triển khai của Repository (`Documented_Code/`):** Cấu hình **4 bậc tự do (4 DOF) + 1 cơ cấu kẹp = 5 động cơ servo** (`3 × MG996R + 2 × SG90`, chân `D5..D9`, lệnh `s1..s5`), chia 4 tệp module chú thích tiếng Việt chi tiết.
- **Phiên bản lưu trữ lịch sử (`Original_Code/`):** Mã nguồn 6 servo nguyên bản 100% trích từ bài viết gốc của Dejan (HowToMechatronics) để đối chiếu học thuật.

---

## Cấu trúc Thư mục `02_Arduino/`

```text
02_Arduino/
├── README.md                        # Tổng quan thư mục mã nguồn Arduino
├── BLUETOOTH_PROTOCOL.md            # Đặc tả giao thức Bluetooth HC-05 (lệnh s1..s5, ss, SAVE/RUN/PAUSE/RESET)
├── BUILD_AND_UPLOAD_GUIDE.md        # Hướng dẫn biên dịch, nạp code (Arduino IDE & arduino-cli) & cấu hình AT HC-05
├── CODE_AUDIT_AND_ISSUES.md         # Báo cáo kiểm tra 7 nhóm vấn đề kỹ thuật & điều kiện biên
├── Original_Code/                   # [Bản A - Lưu trữ đối chiếu] Mã nguồn 6 servo nguyên bản 100% của tác giả
│   ├── README.md
│   └── Arduino_Robot_Arm_Original/
│       └── Arduino_Robot_Arm_Original.ino
└── Documented_Code/                 # [Bản B - Cấu hình chuẩn Repo] 4 DOF / 5 Servo (D5..D9), chú thích tiếng Việt
    ├── README.md
    └── Arduino_Robot_Arm_Documented/
        ├── Arduino_Robot_Arm_Documented.ino
        ├── RobotArmConfig.h
        ├── RobotArmController.h
        └── RobotArmController.cpp
```

---

## So sánh Hai Phiên bản Mã nguồn trong Repository

| Tiêu chí | A. `Original_Code` *(Lưu trữ gốc bài viết)* | B. `Documented_Code` *(Chuẩn triển khai của Repo)* |
|---|---|---|
| **Cấu hình cơ khí** | 5 DOF + 1 Gripper = **6 servo** (`D5..D10`) | **4 DOF + 1 Gripper = 5 servo** (`D5..D9`, chân `D10` trống) |
| **Phân bổ động cơ** | `3 × MG996R + 3 × SG90` | **`3 × MG996R` (Waist, Shoulder, Elbow) + `2 × SG90` (Wrist, Gripper)** |
| **Tập lệnh khớp BT** | `s1..s6` + `ss`, `SAVE`, `RUN`, `PAUSE`, `RESET` | **`s1..s5`** + `ss`, `SAVE`, `RUN`, `PAUSE`, `RESET` *(có cờ tùy chọn nhận cả `s6`)* |
| **Chỉnh sửa so với gốc** | **0%** (khóa mã băm SHA-256 `6647a646...`) | Chia 4 tệp module, giữ nguyên 100% thuật toán nội suy & máy trạng thái gốc cho 5 servo |
| **Dung lượng trên UNO** | Flash: `8 472 B` (26%) · SRAM: `868 B` (42%) | **Flash: `7 376 B` (22%) · SRAM: `749 B` (36%)** |
