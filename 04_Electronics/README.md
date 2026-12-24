# 04_Electronics – Hồ sơ Điện tử, Sơ đồ Nguyên lý / Đấu nối & Danh mục Linh kiện (4 DOF / 5 Servo)

Thư mục này cung cấp toàn bộ hồ sơ kỹ thuật phần điện và danh mục vật tư linh kiện (**PHASE 6**) cho cấu hình chuẩn của repository: **4 bậc tự do (4 DOF) + 1 cơ cấu kẹp = 5 động cơ servo (`3 × MG996R + 2 × SG90`, chân `D5..D9`)** + module Bluetooth **HC-05** (`D3/D4`).

---

## Danh mục Hồ sơ Kỹ thuật trong `04_Electronics/`

| Tệp hồ sơ | Định dạng | Nội dung kỹ thuật |
|---|---|---|
| [`BOM.xlsx`](BOM.xlsx) | Excel Workbook (`.xlsx`) | **3 Sheet chuyên biệt (4 DOF / 5 Servo):**<br>• `1_BOM_Linh_Kien`: 14 hạng mục linh kiện (`3×MG996R`, `2×SG90`, `UNO`, `HC-05`, `1kΩ/2kΩ`, nguồn `5V`, cơ khí M4/M3...).<br>• `2_Chi_Tiet_In_3D_4DOF`: Bảng kê 9 mã chi tiết → 13 chi tiết nhựa in 3D.<br>• `3_Phan_Tich_Dong_Nguon_5V`: Bảng tính công thức `SUM` dòng điện & công suất 5V cho 5 servo. |
| [`BOM.csv`](BOM.csv) | UTF-8 CSV (`.csv`) | Bản xuất phẳng chuẩn hóa của `1_BOM_Linh_Kien`. |
| [`Schematic_Diagram.svg`](Schematic_Diagram.svg) / [`Schematic_Diagram.pdf`](Schematic_Diagram.pdf) | Vector SVG & PDF | **Sơ đồ nguyên lý mạch điện (Rev 2.0 — 4 DOF / 5 Servo):** Thanh `+5V_EXT`, mass chung `GND`, Arduino UNO (`D5..D9`, `D10` trống), 3×`MG996R` + 2×`SG90`, `HC-05` + cầu chia áp `1kΩ/2kΩ`. |
| [`Wiring_Diagram.svg`](Wiring_Diagram.svg) / [`Wiring_Diagram.pdf`](Wiring_Diagram.pdf) | Vector SVG & PDF | **Sơ đồ đấu nối thực tế (5 Servo):** Đi dây điểm-tới-điểm cho 5 servo `M1..M5` (`D5..D9`), thanh phân phối nguồn `+5V/GND` hình sao, Arduino UNO và `HC-05`. |
| [`WIRING_AND_PINOUT.md`](WIRING_AND_PINOUT.md) | Markdown | Bảng netlist từng chân (`D3..D9`), cầu chia áp `3.33V`, bảng màu dây servo và checklist đo đồng hồ 7 bước. |
| [`POWER_SUPPLY_ANALYSIS.md`](POWER_SUPPLY_ANALYSIS.md) | Markdown | Phân tích định lượng 4 kịch bản dòng của 5 servo (`0.245 A` nghỉ → `0.780 A` quay đơn nhẹ → `2.990 A` nâng tải + kẹp vật → `7.690 A` đỉnh khởi động), khuyến nghị nguồn `5V 5A`. |
| [`scripts/generate_bom.py`](scripts/generate_bom.py) & [`scripts/generate_diagrams.py`](scripts/generate_diagrams.py) | Python 3 | Script sinh tự động tái lập 100% `BOM.csv`, `BOM.xlsx` và bộ bản vẽ `SVG / PDF / PNG`. |
