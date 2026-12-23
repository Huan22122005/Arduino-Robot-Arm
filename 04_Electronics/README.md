# 04_Electronics – Hồ sơ Điện tử, Sơ đồ Nguyên lý / Đấu nối & Danh mục Linh kiện (BOM)

Thư mục này cung cấp toàn bộ hồ sơ kỹ thuật phần điện và danh mục vật tư linh kiện (**PHASE 6**) của dự án Cánh tay Robot Arduino 5 DOF (6 servo), đảm bảo tái tạo trung thực 100% cấu hình phần cứng gốc đồng thời kiểm định chặt chẽ công suất nguồn cấp.

---

## Danh mục Hồ sơ Kỹ thuật trong `04_Electronics/`

| Tệp hồ sơ | Định dạng | Nội dung kỹ thuật |
|---|---|---|
| [`BOM.xlsx`](BOM.xlsx) | Excel Workbook (`.xlsx`) | **3 Sheet chuyên biệt:**<br>• `1_BOM_Linh_Kien`: 14 hạng mục linh kiện điện tử, cơ khí & tùy chọn bảo vệ (đủ tên, mã, SL, thông số, chức năng, vị trí, link datasheet, ghi chú mua hàng, nhãn nguồn dữ liệu `[A]/[D]/[I]/[M]/[?]`).<br>• `2_Chi_Tiet_In_3D_14pcs`: Bảng kê 10 tệp STL → 14 chi tiết nhựa in 3D.<br>• `3_Phan_Tich_Dong_Nguon_5V`: Bảng tính công thức `SUM` dòng điện & công suất theo 4 kịch bản tải. |
| [`BOM.csv`](BOM.csv) | UTF-8 CSV (`.csv`) | Bản xuất phẳng chuẩn hóa của bảng danh mục linh kiện `1_BOM_Linh_Kien` để tra cứu trực tiếp trên GitHub hoặc nhập vào phần mềm quản lý vật tư. |
| [`Schematic_Diagram.svg`](Schematic_Diagram.svg) / [`Schematic_Diagram.pdf`](Schematic_Diagram.pdf) | Vector SVG & PDF | **Sơ đồ nguyên lý mạch điện:** Thanh nguồn động lực `+5V_EXT`, mass chung `GND`, Arduino UNO (`D3..D10`), 3×`MG996R` + 3×`SG90`, `HC-05` và cầu chia áp `R1=1kΩ / R2=2kΩ` (`3.33V`). |
| [`Wiring_Diagram.svg`](Wiring_Diagram.svg) / [`Wiring_Diagram.pdf`](Wiring_Diagram.pdf) | Vector SVG & PDF | **Sơ đồ đấu nối thực tế:** Đi dây điểm-tới-điểm theo màu giắc 3 chân servo, thanh phân phối nguồn `+5V/GND` hình sao, bo Arduino UNO và module `HC-05`. |
| [`WIRING_AND_PINOUT.md`](WIRING_AND_PINOUT.md) | Markdown | Bảng netlist từng chân, chứng minh toán học cầu chia áp `3.33V` & ngưỡng $V_{IH}=3.0V$, bảng màu dây servo các hãng và checklist đo đồng hồ 7 bước trước khi cấp nguồn. |
| [`POWER_SUPPLY_ANALYSIS.md`](POWER_SUPPLY_ANALYSIS.md) | Markdown | Phân tích định lượng dòng tiêu thụ thực tế (`0.26 A` nghỉ → `0.79 A` quay đơn nhẹ → `3.11 A` giữ tải + kẹp vật → `8.34 A` đỉnh khởi động), chỉ rõ giới hạn sụt áp của nguồn `5V 2A` và khuyến nghị nguồn `5V 5A–6A`. |
| [`scripts/generate_bom.py`](scripts/generate_bom.py) & [`scripts/generate_diagrams.py`](scripts/generate_diagrams.py) | Python 3 | Mã nguồn sinh tự động tái lập 100% các tệp `BOM.csv`, `BOM.xlsx` và bộ bản vẽ `SVG / PDF / PNG`. |
