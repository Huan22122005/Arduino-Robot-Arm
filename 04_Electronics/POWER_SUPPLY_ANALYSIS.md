# POWER SUPPLY ANALYSIS – Phân tích Khả năng Cấp dòng Thực tế của Nguồn 5V (4 DOF / 5 Servo)

Tài liệu này thực hiện kiểm tra định lượng công suất và dòng điện tiêu thụ của cấu hình chuẩn **4 DOF, 5 Servo (`3 × MG996R + 2 × SG90` + `Arduino UNO` + `HC-05`)** dựa trên thông số datasheet nhà sản xuất (`[D]`) và đặc tính mô-men tải cơ học (`[I]`), không mặc định nguồn `5V 2A` luôn đủ.

![Sơ đồ nguyên lý mạch điện 4 DOF / 5 Servo](../09_Images/generated/Schematic_Diagram.png)

---

## 1. Thông số Dòng Tiêu thụ Theo Datasheet Linh kiện (`[D]`) ở Điện áp `5.0 V`

| Linh kiện | Số lượng | Điện áp danh định | Dòng nghỉ không tải ($I_{\text{idle}}$) | Dòng quay không tải ($I_{\text{run, no-load}}$) | Dòng hãm / khởi động đỉnh ($I_{\text{stall}}$ @ `5.0V`) | Nguồn dữ liệu |
|---|---:|---|---|---|---|---|
| **TowerPro `MG996R`** (Waist `D5`, Shoulder `D6`, Elbow `D7`) | **`3`** | `4.8 V – 7.2 V` | `~10 – 15 mA` / con | `350 – 700 mA` / con | **`~2.00 – 2.10 A`** / con *(datasheet: `2.5 A @ 6.0V`)* | `[D]` TowerPro MG996R |
| **TowerPro `SG90`** (Wrist `D8`, Gripper `D9`) | **`2`** | `4.8 V – 6.0 V` | `~5 – 10 mA` / con | `100 – 250 mA` / con | **`~0.65 A ± 0.08 A`** / con | `[D]` TowerPro SG90 |
| **Arduino UNO R3** | `1` | `5.0 V` | `~45 – 50 mA` | `~50 mA` | `~50 mA` | `[D]` Arduino UNO R3 |
| **Module Bluetooth `HC-05`** | `1` | `3.6 V – 6.0 V` | `~8 – 20 mA` (kết nối) | `~20 – 40 mA` (ghép đôi/truyền) | `~40 mA` | `[D]` HC-05 Datasheet |

---

## 2. Tính toán Dòng Tổng $I_{\text{total}}$ theo 4 Kịch bản Vận hành Thực tế (5 Servo)

*(Đồng bộ chính xác với công thức `SUM` tại Sheet `3_Phan_Tich_Dong_Nguon_5V` trong [`BOM.xlsx`](BOM.xlsx)).*

| Thành phần tải (4 DOF / 5 Servo) | Kịch bản 1: Đứng nghỉ gập gọn + chun trợ lực (A) | Kịch bản 2: Quay tuần tự 1 trục, tải nhẹ (A) | Kịch bản 3: Vươn tay nâng vật + Kẹp chặt + Quay 1 trục (A) | Kịch bản 4: Khởi động đồng thời 5 servo `setup()` / Stall đỉnh (A) |
|---|---:|---:|---:|---:|
| `M1` – Waist (`MG996R`, D5 – DOF 1) | `0.015` | `0.550` *(đang quay)* | `0.150` | `2.100` |
| `M2` – Shoulder (`MG996R`, D6 – DOF 2) | `0.080` | `0.080` | `1.200` *(giữ mô-men vươn)* | `2.100` |
| `M3` – Elbow (`MG996R`, D7 – DOF 3) | `0.050` | `0.050` | `0.750` *(đang nâng/giữ)* | `2.100` |
| `M4` – Wrist (`SG90`, D8 – DOF 4) | `0.020` | `0.020` | `0.250` *(giữ cổ tay + vật)* | `0.650` |
| `M5` – Gripper (`SG90`, D9 – Tay kẹp) | `0.010` | `0.010` | `0.550` *(ép kẹp giữ vật!)* | `0.650` |
| `U1` – Arduino UNO R3 | `0.050` | `0.050` | `0.050` | `0.050` |
| `BT1` – Bluetooth `HC-05` | `0.020` | `0.020` | `0.040` | `0.040` |
| **TỔNG DÒNG $I_{\text{total}}$ (A)** | **`0.245 A`** | **`0.780 A`** *(trung bình)* | **`2.990 A`** *(liên tục)* | **`7.690 A`** *(xung đỉnh ngắn)* |
| **CÔNG SUẤT $P = 5\text{V} \cdot I$ (W)** | **`1.23 W`** | **`3.90 W`** | **`14.95 W`** | **`38.45 W`** *(tức thời)* |

---

## 3. Đánh giá Kỹ thuật & Khuyến nghị Chọn Nguồn cho Bản 4 DOF / 5 Servo

1. **Lợi thế cơ – điện của cấu hình 4 DOF / 5 Servo so với bản 6 Servo:**
   - Việc lược bỏ 1 micro servo `SG90` và 1 khâu nhựa trung gian ở đầu cổ tay giúp giảm khoảng `18–25 g` tải trọng ở điểm xa nhất của cánh tay đòn, làm giảm mô-men tĩnh dồn về khớp vai (`Shoulder`) và giảm dòng đỉnh khởi động khoảng `0.65 A` (`7.69 A` so với `8.34 A`).
2. **Vì sao vẫn KHÔNG ĐƯỢC mặc định nguồn `5V 2A` luôn đủ?**
   - Ba động cơ chịu tải chính ở đế, vai và khuỷu vẫn là **`3 × MG996R`** (tổng dòng stall riêng 3 trục này đã là $3 \times 2.1\text{ A} = 6.3\text{ A}$!).
   - Khi cánh tay vươn ngang gắp giữ vật (Kịch bản 3: `~2.99 A`) hoặc ở khoảnh khắc cấp điện `setup()` cả 5 servo cùng nhảy về góc khởi tạo (`~7.69 A` đỉnh tức thời), adapter `5V 2A` vẫn bị quá tải và sụt áp, gây reset Arduino UNO hoặc ngắt kết nối Bluetooth `HC-05`.
3. **Khuyến nghị thiết kế chuẩn:**
   - Sử dụng bộ nguồn DC ổn áp **`5V 5A` (`25 W`)** (ví dụ nguồn tổ ong *Mean Well LRS-25-5* / *LRS-35-5* hoặc adapter `5V 5A` chất lượng tốt).
   - Đi dây nguồn chính `+5V_EXT` và `GND` bằng dây đồng **`18–20 AWG`**, kết hợp tụ hóa lọc sụt áp tùy chọn **`1000–2200 µF / 16V Low-ESR`** ngay tại thanh chia nguồn của 5 servo.
