# WIRING AND PINOUT SPECIFICATION – Sơ đồ Đấu nối & Bảng Chân Chi tiết

Tài liệu này quy định chi tiết từng đường mạch (netlist), màu dây giắc cắm servo, mức điện áp hoạt động và quy trình kiểm tra đồng hồ vạn năng (multimeter) trước khi cấp điện lần đầu cho Cánh tay Robot Arduino 5 DOF (6 servo).

- **Sơ đồ nguyên lý (Vector SVG / PDF):** [`Schematic_Diagram.svg`](Schematic_Diagram.svg) · [`Schematic_Diagram.pdf`](Schematic_Diagram.pdf)
- **Sơ đồ đấu nối thực tế (Vector SVG / PDF):** [`Wiring_Diagram.svg`](Wiring_Diagram.svg) · [`Wiring_Diagram.pdf`](Wiring_Diagram.pdf)
- **Sơ đồ minh họa gốc của tác giả:** [`../09_Images/original/Arduino-Robot-Arm-Schematic-Circuit-Diagram.png`](../09_Images/original/Arduino-Robot-Arm-Schematic-Circuit-Diagram.png)

![Sơ đồ đấu nối dây thực tế](../09_Images/generated/Wiring_Diagram.png)

---

## 1. Bảng Đấu nối Toàn Hệ thống (Complete Netlist)

| Khối / Ký hiệu | Chân linh kiện | Tên Net (Đường mạch) | Kết nối đích | Điện áp hoạt động | Căn cứ |
|---|---|---|---|---|---|
| **PSU1 (Nguồn 5V ngoài)** | Cực Dương (`+V`) | `+5V_EXT` | Thanh phân phối `+5V` của 6 servo (+ chân `5V` Arduino UNO và `HC-05 VCC` theo sơ đồ gốc*) | **`5.0 V DC`** ổn áp | `[A]` |
| **PSU1 (Nguồn 5V ngoài)** | Cực Âm (`-V`) | `GND` | Thanh phân phối **`GND` chung** (nối sao với 6 servo, Arduino `GND`, `HC-05 GND`, chân dưới `R2`) | **`0 V`** (Tham chiếu chung) | `[A]` |
| **M1 – Waist (`MG996R`)** | `SIG` / `VCC` / `GND` | `PWM_S1` / `+5V_EXT` / `GND` | Arduino **`D5`** / Thanh `+5V_EXT` / Thanh `GND` chung | Logic PWM `5V` (50 Hz) · Động lực `5.0V` | `[A]` |
| **M2 – Shoulder (`MG996R`)** | `SIG` / `VCC` / `GND` | `PWM_S2` / `+5V_EXT` / `GND` | Arduino **`D6`** / Thanh `+5V_EXT` / Thanh `GND` chung | Logic PWM `5V` (50 Hz) · Động lực `5.0V` | `[A]` |
| **M3 – Elbow (`MG996R`)** | `SIG` / `VCC` / `GND` | `PWM_S3` / `+5V_EXT` / `GND` | Arduino **`D7`** / Thanh `+5V_EXT` / Thanh `GND` chung | Logic PWM `5V` (50 Hz) · Động lực `5.0V` | `[A]` |
| **M4 – Wrist Roll (`SG90`)** | `SIG` / `VCC` / `GND` | `PWM_S4` / `+5V_EXT` / `GND` | Arduino **`D8`** / Thanh `+5V_EXT` / Thanh `GND` chung | Logic PWM `5V` (50 Hz) · Động lực `5.0V` | `[A]` |
| **M5 – Wrist Pitch (`SG90`)** | `SIG` / `VCC` / `GND` | `PWM_S5` / `+5V_EXT` / `GND` | Arduino **`D9`** / Thanh `+5V_EXT` / Thanh `GND` chung | Logic PWM `5V` (50 Hz) · Động lực `5.0V` | `[A]` |
| **M6 – Gripper (`SG90`)** | `SIG` / `VCC` / `GND` | `PWM_S6` / `+5V_EXT` / `GND` | Arduino **`D10`** / Thanh `+5V_EXT` / Thanh `GND` chung | Logic PWM `5V` (50 Hz) · Động lực `5.0V` | `[A]` |
| **BT1 (`HC-05`)** | `VCC` | `+5V` | Thanh `+5V` (module breakout có IC ổn áp LDO hạ xuống 3.3V nội bộ) | `3.6 V – 6.0 V` (`5.0 V` chuẩn) | `[A/D]` |
| **BT1 (`HC-05`)** | `GND` | `GND` | Thanh `GND` chung | `0 V` | `[A]` |
| **BT1 (`HC-05`)** | `TXD` | `BT_TX_3V3` | Trực tiếp vào chân Arduino **`D3`** (`SoftwareSerial RX`) | Logic ra **`3.3 V`** | `[A]` |
| **BT1 (`HC-05`)** | `RXD` | `BT_RX_3V3` | Nút giữa của **`R1` (1 kΩ)** và **`R2` (2 kΩ)** *(tuyệt đối không nối thẳng vào D4!)* | Logic vào **`3.33 V`** (tối đa `3.6V`) | `[A/D]` |
| **BT1 (`HC-05`)** | `STATE`, `EN/KEY` | *(Không nối)* | Để hở trong chế độ chạy thường *(chỉ giữ nút trên bo khi cấp nguồn để vào AT Mode)* | — | `[A/D]` |
| **R1 (`1 kΩ`)** | Đầu 1 / Đầu 2 | `ARD_TX_5V` / `BT_RX_3V3` | Chân Arduino **`D4`** (`SoftwareSerial TX`) ↔ Nút `HC-05 RXD` | Hạ áp `5.0 V → 3.33 V` | `[A]` |
| **R2 (`2 kΩ`)** | Đầu 1 / Đầu 2 | `BT_RX_3V3` / `GND` | Nút `HC-05 RXD` ↔ Thanh `GND` chung | Kéo phân áp xuống `GND` | `[A]` |

---

## 2. Ba Quy tắc Vàng về Nguồn Cấp & Mức Điện áp Logic

### 2.1. Tuyệt đối KHÔNG cấp nguồn 6 servo trực tiếp từ ổn áp 5V trên bo Arduino
- IC ổn áp tuyến tính `NCP1117ST50T3G` / `AMS1117-5.0` trên Arduino UNO (hoặc cầu chì tự phục hồi `500 mA` của cổng USB máy tính) chỉ chịu được dòng liên tục khoảng **`400 mA – 800 mA`**.
- Chỉ riêng **1 động cơ `MG996R`** khi khởi động hoặc mang tải đã rút **`0.8 A – 2.1 A`**. Nếu lấy chân `5V` của Arduino (khi đang cấp điện qua cổng USB hoặc chân `VIN`/giắc tròn 9V–12V) để nuôi 6 servo, cầu chì USB sẽ ngắt hoặc IC ổn áp 5V trên Arduino sẽ quá nhiệt và cháy hỏng.
- **Cách đấu chuẩn:** Nguồn DC `5V` ngoài cấp **trực tiếp** vào thanh phân phối nguồn `+5V_EXT` và `GND` của 6 servo.
- **Lưu ý về việc cấp nguồn cho bản thân bo Arduino UNO:**
  - *Cách 1 (Đúng y hệt sơ đồ gốc của tác giả):* Đưa một nhánh từ `+5V_EXT` (phải đảm bảo nguồn ổn áp chuẩn `5.0V ± 5%`, không vượt quá `5.5V`!) vào chân `5V` của Arduino UNO. **Bắt buộc tháo/ngắt nguồn ngoài `+5V_EXT` trước khi cắm cáp USB máy tính** để nạp code.
  - *Cách 2 (Cách ly đường nguồn logic chống reset khi sụt áp servo – khuyến nghị thực tế):* Không nối `+5V_EXT` vào chân `5V` của Arduino; cấp nguồn riêng cho Arduino qua cổng USB 5V (hoặc nguồn 7.5V–9V vào giắc tròn DC của Arduino), trong khi **vẫn nối chung dây `GND` giữa Arduino và thanh `GND` của nguồn servo 5V**! Cách này giữ nguyên 100% logic điều khiển nhưng ngăn hoàn toàn hiện tượng Arduino bị reset khi dàn servo rút dòng đỉnh làm sụt áp thanh `+5V_EXT`.

### 2.2. Bắt buộc nối `GND` chung (Common Star-Ground)
- Tín hiệu điều khiển servo là xung PWM biên độ `5V` (chu kỳ `20 ms`, độ rộng xung `544 µs – 2400 µs` trong thư viện `Servo.h`). Nếu quên nối dây `GND` của nguồn ngoài 5V với chân `GND` của Arduino UNO, xung PWM không có đường khép mạch tham chiếu, khiến cả 6 servo rung giật hỗn loạn hoặc đứng im hoàn toàn.
- Nên chụm dây `GND` theo cấu trúc **hình sao (Star-Ground)** ngay tại cọc âm `-V` của bộ nguồn ngoài / domino phân phối: một nhánh tiết diện lớn đi ra 6 servo, một nhánh riêng đi về `GND` của Arduino UNO và `HC-05`, giúp dòng xung hàng Ampe của servo không gây nhiễu sụt áp trên dây mass tín hiệu của vi điều khiển.

### 2.3. Kiểm chứng Toán học Cầu chia áp `1 kΩ / 2 kΩ` cho Bluetooth `HC-05`
- **Chiều Arduino `D4` (`TX`, `5.0 V`) → `HC-05 RXD` (giới hạn `3.3 V`):**
  $$V_{\text{RXD}} = V_{\text{D4}} \times \frac{R_2}{R_1 + R_2} = 5.0\text{ V} \times \frac{2000\ \Omega}{1000\ \Omega + 2000\ \Omega} = 3.333\text{ V}$$
  Giá trị `3.33 V` nằm hoàn hảo trong dải điện áp mức cao danh định `3.3 V` (tối đa `3.6 V`) của chip Bluetooth CSR BC417 trên module `HC-05`, dòng tiêu tán qua cầu chia áp chỉ $I = 5\text{ V} / 3\text{ k}\Omega \approx 1.67\text{ mA}$.
- **Chiều `HC-05 TXD` (`3.3 V`) → Arduino `D3` (`RX` của ATmega328P @ `VCC = 5.0 V`):**
  Theo datasheet ATmega328P, ngưỡng nhận mức logic `HIGH` tối thiểu ở `VCC = 5.0 V` là:
  $$V_{IH,\min} = 0.6 \times V_{CC} = 0.6 \times 5.0\text{ V} = 3.00\text{ V}$$
  Vì $3.30\text{ V} > 3.00\text{ V}$, chân `D3` đọc trực tiếp mức `3.3 V` từ `HC-05 TXD` tin cậy ở tốc độ `38400` bps mà không cần mạch nâng áp.

---

## 3. Bảng Tra Màu Dây Giắc 3 Chân của Động cơ Servo (`MG996R` & `SG90`)

Trên sơ đồ minh họa của bài gốc, tác giả tô màu dây tín hiệu khác nhau (Cam, Xanh lam, Xanh lá, Tím, Vàng, Xanh non) để người đọc dễ dò tuyến dây về chân `D5..D10`. Ngoài thực tế, dây liền trên thân động cơ `MG996R` và `SG90` tuân theo chuẩn màu nhà sản xuất dưới đây:

| Thứ tự chân trên giắc 3P | Chức năng | Chuẩn TowerPro / JR (`MG996R`, `SG90` phổ biến nhất) | Chuẩn Futaba | Chuẩn Hitec |
|---:|---|---|---|---|
| **Chân 1 (Ngoài cùng)** | **`GND` (Âm nguồn / Mass)** | **Nâu (*Brown*)** | Đen (*Black*) | Đen (*Black*) |
| **Chân 2 (Chính giữa)** | **`+5V` (Dương nguồn động lực)** | **Đỏ (*Red*)** | Đỏ (*Red*) | Đỏ (*Red*) |
| **Chân 3 (Ngoài cùng còn lại)** | **`SIG` (Tín hiệu PWM `D5..D10`)** | **Cam (*Orange*)** | Trắng (*White*) | Vàng (*Yellow*) |

> [!WARNING]
> Dây dương `+5V` của mọi hãng servo RC tiêu chuẩn đều nằm ở **chân chính giữa (màu Đỏ)**. Cắm ngược chiều giắc 3 chân trên thanh rào đực (*pin header*) chỉ đảo giữa `GND` và `SIG` (thường không cháy ngay), nhưng nếu đấu nhầm dây ngoài cùng vào `+5V` và dây giữa vào `GND` sẽ làm **cháy mạch cầu H bên trong servo ngay lập tức**!

---

## 4. Quy trình Kiểm tra Nguội & Đo Điện áp trước khi Vận hành (Checklist 7 Bước)

1. **Đo thông mạch & chống chạm chập (khi CHƯA cấp điện):** Dùng thang đo điện trở (`Ω`) đo giữa thanh `+5V_EXT` và `GND` — điện trở không được bằng `0 Ω` (ngắn mạch).
2. **Kiểm tra thông mạch `GND` chung:** Đo thông mạch (`< 1 Ω`) giữa cọc `-V` nguồn ngoài, chân `GND` Arduino UNO, chân `GND` HC-05, chân dưới `R2` và dây Nâu/Đen của cả 6 giắc servo.
3. **Kiểm tra giá trị cầu chia áp:** Tháo rời HC-05 ra khỏi đế cắm, đo điện trở từ chân `D4` tới nút `RXD` (`~1.0 kΩ`) và từ nút `RXD` xuống `GND` (`~2.0 kΩ`).
4. **Đo áp nguồn ngoài không tải (chưa cắm servo và Arduino):** Bật bộ nguồn 5V ngoài, đo điện áp DC bằng đồng hồ vạn năng — phải nằm trong khoảng **`4.90 V – 5.25 V`** (tuyệt đối không cắm nhầm adapter `9V` hoặc `12V` cùng cỡ giắc tròn `5.5×2.1 mm`!).
5. **Kiểm tra điện áp chân `RXD` của HC-05:** Cấp nguồn cho riêng Arduino UNO (đã nạp code, chân `D4` ở trạng thái nghỉ `IDLE HIGH = 5V`), đo điện áp tại nút giữa `R1` và `R2` so với `GND` — phải đọc được **`~3.25 V – 3.40 V`**.
6. **Cắm HC-05 và kiểm tra ghép đôi:** Đèn LED trên HC-05 nháy nhanh khi chờ kết nối, chuyển sang nháy chậm (hoặc nháy kép) khi ứng dụng Android báo `Connected`.
7. **Cắm lần lượt 6 servo:** Tắt nguồn, cắm đúng chiều 6 servo vào `D5..D10`, đặt cánh tay ở tư thế an toàn không vướng vật cản, sau đó bật nguồn 5V và quan sát cánh tay tự vào tư thế chuẩn (`90°, 150°, 35°, 140°, 85°, 80°`).
