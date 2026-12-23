# 04_Electronics – Sơ đồ nguyên lý, đấu nối và danh mục linh kiện (BOM)

Thư mục này sẽ được hoàn thiện chi tiết tại **PHASE 6** dựa trên sơ đồ gốc [`09_Images/original/Arduino-Robot-Arm-Schematic-Circuit-Diagram.png`](../09_Images/original/Arduino-Robot-Arm-Schematic-Circuit-Diagram.png) và mã nguồn Arduino gốc.

## Thông số đấu nối cố định đã xác nhận (PHASE 1)
- **Vi điều khiển trên sơ đồ gốc:** Arduino UNO.
- **6 động cơ servo (cấp nguồn 5 V DC ngoài, chung GND với Arduino):**
  - `D5` → Servo 1 (Waist) – **MG996R**
  - `D6` → Servo 2 (Shoulder) – **MG996R**
  - `D7` → Servo 3 (Elbow) – **MG996R**
  - `D8` → Servo 4 (Wrist Roll) – **SG90**
  - `D9` → Servo 5 (Wrist Pitch) – **SG90**
  - `D10` → Servo 6 (Gripper) – **SG90**
- **Module Bluetooth HC-05:**
  - `VCC` → 5 V, `GND` → GND chung
  - `HC-05 TX` → Arduino `D3` (`SoftwareSerial` RX)
  - Arduino `D4` (`SoftwareSerial` TX, mức 5 V) → cầu chia áp **1 kΩ / 2 kΩ** → `HC-05 RX` (mức ~3.3 V)

## Đầu ra dự kiến tại PHASE 6
- `BOM.csv` và `BOM.xlsx` đầy đủ thông số kỹ thuật, vị trí sử dụng, datasheet.
- Sơ đồ nguyên lý và sơ đồ đấu nối vector + bảng phân tích công suất/dòng tiêu thụ thực tế của 3×MG996R + 3×SG90.
