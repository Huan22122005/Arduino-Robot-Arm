# WIRING AND PINOUT SPECIFICATION – Sơ đồ Đấu nối & Bảng Chân Chi tiết (Cấu hình 4 DOF / 5 Servo)

Tài liệu này quy định chi tiết từng đường mạch (netlist), màu dây giắc cắm servo, mức điện áp hoạt động và quy trình kiểm tra đồng hồ vạn năng (multimeter) trước khi cấp điện cho Cánh tay Robot Arduino **4 bậc tự do (4 DOF) + 1 cơ cấu kẹp = 5 động cơ servo** (`3 × MG996R + 2 × SG90`).

- **Sơ đồ nguyên lý (Vector SVG / PDF):** [`Schematic_Diagram.svg`](Schematic_Diagram.svg) · [`Schematic_Diagram.pdf`](Schematic_Diagram.pdf)
- **Sơ đồ đấu nối thực tế (Vector SVG / PDF):** [`Wiring_Diagram.svg`](Wiring_Diagram.svg) · [`Wiring_Diagram.pdf`](Wiring_Diagram.pdf)
- **Sơ đồ bài gốc 6 servo để đối chiếu:** [`../09_Images/original/Arduino-Robot-Arm-Schematic-Circuit-Diagram.png`](../09_Images/original/Arduino-Robot-Arm-Schematic-Circuit-Diagram.png)

![Sơ đồ đấu nối dây thực tế 4 DOF / 5 Servo](../09_Images/generated/Wiring_Diagram.png)

---

## 1. Bảng Đấu nối Toàn Hệ thống (Complete Netlist — 4 DOF / 5 Servo)

| Khối / Ký hiệu | Chân linh kiện | Tên Net (Đường mạch) | Kết nối đích | Điện áp hoạt động | Căn cứ |
|---|---|---|---|---|---|
| **PSU1 (Nguồn 5V ngoài)** | Cực Dương (`+V`) | `+5V_EXT` | Thanh phân phối `+5V` của 5 servo (+ chân `5V` Arduino UNO và `HC-05 VCC` theo sơ đồ gốc*) | **`5.0 V DC`** ổn áp | `[A]` |
| **PSU1 (Nguồn 5V ngoài)** | Cực Âm (`-V`) | `GND` | Thanh phân phối **`GND` chung** (nối sao với 5 servo, Arduino `GND`, `HC-05 GND`, chân dưới `R2`) | **`0 V`** (Tham chiếu chung) | `[A]` |
| **M1 – Waist (`MG996R`, DOF 1)** | `SIG` / `VCC` / `GND` | `PWM_S1` / `+5V_EXT` / `GND` | Arduino **`D5`** / Thanh `+5V_EXT` / Thanh `GND` chung | Logic PWM `5V` (50 Hz) · Động lực `5.0V` | `[A]` |
| **M2 – Shoulder (`MG996R`, DOF 2)** | `SIG` / `VCC` / `GND` | `PWM_S2` / `+5V_EXT` / `GND` | Arduino **`D6`** / Thanh `+5V_EXT` / Thanh `GND` chung | Logic PWM `5V` (50 Hz) · Động lực `5.0V` | `[A]` |
| **M3 – Elbow (`MG996R`, DOF 3)** | `SIG` / `VCC` / `GND` | `PWM_S3` / `+5V_EXT` / `GND` | Arduino **`D7`** / Thanh `+5V_EXT` / Thanh `GND` chung | Logic PWM `5V` (50 Hz) · Động lực `5.0V` | `[A]` |
| **M4 – Wrist (`SG90`, DOF 4)** | `SIG` / `VCC` / `GND` | `PWM_S4` / `+5V_EXT` / `GND` | Arduino **`D8`** / Thanh `+5V_EXT` / Thanh `GND` chung | Logic PWM `5V` (50 Hz) · Động lực `5.0V` | `[A/I]` |
| **M5 – Gripper (`SG90`, Kẹp)** | `SIG` / `VCC` / `GND` | `PWM_S5` / `+5V_EXT` / `GND` | Arduino **`D9`** / Thanh `+5V_EXT` / Thanh `GND` chung | Logic PWM `5V` (50 Hz) · Động lực `5.0V` | `[A/I]` |
| **Arduino `D10`** | `D10` | `NC` *(Không nối)* | Để trống hoàn toàn trong cấu hình 4 DOF / 5 Servo | — | `[I]` |
| **BT1 (`HC-05`)** | `VCC` | `+5V` | Thanh `+5V` (bo breakout có IC LDO 3.3V nội bộ) | `3.6 V – 6.0 V` (`5.0 V` chuẩn) | `[A/D]` |
| **BT1 (`HC-05`)** | `GND` | `GND` | Thanh `GND` chung | `0 V` | `[A]` |
| **BT1 (`HC-05`)** | `TXD` | `BT_TX_3V3` | Trực tiếp vào chân Arduino **`D3`** (`SoftwareSerial RX`) | Logic ra **`3.3 V`** | `[A]` |
| **BT1 (`HC-05`)** | `RXD` | `BT_RX_3V3` | Nút giữa của **`R1` (1 kΩ)** và **`R2` (2 kΩ)** *(tuyệt đối không nối thẳng vào D4!)* | Logic vào **`3.33 V`** (tối đa `3.6V`) | `[A/D]` |
| **BT1 (`HC-05`)** | `STATE`, `EN/KEY` | *(Không nối)* | Để hở khi chạy thường *(giữ nút trên bo lúc cấp nguồn để vào AT Mode)* | — | `[A/D]` |
| **R1 (`1 kΩ`)** | Đầu 1 / Đầu 2 | `ARD_TX_5V` / `BT_RX_3V3` | Chân Arduino **`D4`** (`SoftwareSerial TX`) ↔ Nút `HC-05 RXD` | Hạ áp `5.0 V → 3.33 V` | `[A]` |
| **R2 (`2 kΩ`)** | Đầu 1 / Đầu 2 | `BT_RX_3V3` / `GND` | Nút `HC-05 RXD` ↔ Thanh `GND` chung | Kéo phân áp xuống `GND` | `[A]` |

---

## 2. Ba Quy tắc Vàng về Nguồn Cấp & Mức Điện áp Logic

1. **Tuyệt đối KHÔNG cấp nguồn 5 servo trực tiếp từ ổn áp 5V trên bo Arduino:**
   - Ổn áp 5V trên Arduino UNO (hoặc cổng USB 500 mA) không chịu được dòng tải `0.8 A – 2.1 A` của các động cơ `MG996R`. Toàn bộ 5 dây đỏ (`+5V`) của servo bắt buộc lấy điện trực tiếp từ bộ nguồn ngoài `PSU1`.
   - Nếu cấp 5V cho Arduino UNO từ cùng đường `+5V_EXT` theo sơ đồ gốc, **bắt buộc ngắt nguồn ngoài trước khi cắm cáp USB máy tính**. Để chống sụt áp làm reset Arduino, có thể tách riêng dây `5V` của Arduino (nuôi Arduino qua USB hoặc giắc tròn 7.5V–9V) nhưng **vẫn giữ nguyên dây `GND` chung**.
2. **Bắt buộc nối `GND` chung (Common Star-Ground):**
   - Nối chụm hình sao cực `-V` của nguồn ngoài 5V với thanh `GND` 5 servo, chân `GND` Arduino UNO, `GND` của HC-05 và đầu dưới điện trở `R2 (2 kΩ)`.
3. **Cầu chia áp bảo vệ `HC-05 RXD`:**
   - $V_{\text{RXD}} = 5.0\text{ V} \times \frac{2\text{ k}\Omega}{1\text{ k}\Omega + 2\text{ k}\Omega} = 3.33\text{ V}$ (bảo vệ an toàn chip Bluetooth 3.3V).
   - Chiều ngược lại `HC-05 TXD` (`3.30 V`) vượt ngưỡng $V_{IH,\min} = 0.6 V_{CC} = 3.00\text{ V}$ của ATmega328P nên vào thẳng chân `D3`.

---

## 3. Bảng Tra Màu Dây Giắc 3 Chân của Động cơ Servo (`MG996R` & `SG90`)

| Thứ tự chân trên giắc 3P | Chức năng | Chuẩn TowerPro / JR (`MG996R`, `SG90`) | Chuẩn Futaba | Chuẩn Hitec |
|---:|---|---|---|---|
| **Chân 1 (Ngoài cùng)** | **`GND` (Âm nguồn / Mass)** | **Nâu (*Brown*)** | Đen (*Black*) | Đen (*Black*) |
| **Chân 2 (Chính giữa)** | **`+5V` (Dương nguồn động lực)** | **Đỏ (*Red*)** | Đỏ (*Red*) | Đỏ (*Red*) |
| **Chân 3 (Ngoài cùng còn lại)** | **`SIG` (Tín hiệu PWM `D5..D9`)** | **Cam (*Orange*)** | Trắng (*White*) | Vàng (*Yellow*) |

---

## 4. Quy trình Kiểm tra Đồng hồ Vạn năng Trước khi Cấp điện (Checklist 7 Bước)

1. Đo điện trở giữa `+5V_EXT` và `GND` khi chưa cấp điện — đảm bảo không chạm chập (`!= 0 Ω`).
2. Đo thông mạch (`< 1 Ω`) toàn tuyến `GND` chung giữa nguồn ngoài, Arduino UNO, HC-05, `R2` và 5 giắc servo.
3. Tháo HC-05 khỏi đế, đo kiểm tra `R1 ≈ 1.0 kΩ` (từ `D4` tới `RXD`) và `R2 ≈ 2.0 kΩ` (từ `RXD` xuống `GND`).
4. Cấp điện riêng cho bộ nguồn 5V ngoài (chưa cắm tải), đo áp ra đạt chuẩn **`4.90 V – 5.25 V`**.
5. Cấp điện riêng cho Arduino UNO đã nạp code, đo áp tại nút `RXD` của cầu chia áp đạt **`~3.25 V – 3.40 V`**.
6. Tắt nguồn, cắm HC-05 và kiểm tra kết nối Bluetooth với ứng dụng Android ở tốc độ `38400` baud.
7. Tắt nguồn, cắm đúng cực tính 5 servo vào **`D5..D9`** (để trống `D10`), bật nguồn ngoài 5V và xác nhận cánh tay vào tư thế khởi tạo (`90°, 150°, 35°, 85°, 80°`).
