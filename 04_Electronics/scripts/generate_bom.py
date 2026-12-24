#!/usr/bin/env python3
"""
Generator tạo đồng bộ `04_Electronics/BOM.csv` và `04_Electronics/BOM.xlsx`
cho cấu hình chuẩn của Repository: 4 DOF, 5 Servo (3 × MG996R + 2 × SG90, chân D5..D9).
"""

import csv
import os
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

OUT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CSV_PATH = os.path.join(OUT_DIR, "BOM.csv")
XLSX_PATH = os.path.join(OUT_DIR, "BOM.xlsx")

HEADERS = [
    "STT",
    "Mã tham chiếu",
    "Phân nhóm",
    "Tên linh kiện",
    "Mã linh kiện",
    "Số lượng",
    "Đơn vị",
    "Nguồn dữ liệu",
    "Thông số kỹ thuật",
    "Chức năng",
    "Vị trí sử dụng",
    "Link datasheet hoặc nhà sản xuất",
    "Ghi chú mua hàng",
]

BOM_ROWS = [
    [
        1,
        "U1",
        "Điều khiển & Truyền thông",
        "Arduino UNO R3 Microcontroller Board (Bo mạch vi điều khiển Arduino UNO R3)",
        "A000066 (ATmega328P)",
        1,
        "Bo",
        "[A] Thiết kế gốc (Sơ đồ mạch)",
        "Vi điều khiển ATmega328P, điện áp logic 5V, xung nhịp 16 MHz, 14 chân Digital I/O (6 PWM), 32 KB Flash, 2 KB SRAM",
        "Bộ điều khiển trung tâm: nhận chuỗi lệnh từ HC-05 qua SoftwareSerial (D3/D4) và phát 5 kênh xung điều khiển servo (D5..D9; chân D10 để trống)",
        "Khối điều khiển trung tâm (chân D3..D9, 5V, GND)",
        "https://docs.arduino.cc/resources/datasheets/A000066-datasheet.pdf",
        "Sơ đồ gốc dùng Arduino UNO R3. KHÔNG mua Arduino Mega nếu muốn giữ nguyên chân D3 cho SoftwareSerial RX (chân D3 trên Mega không có ngắt PCINT).",
    ],
    [
        2,
        "BT1",
        "Điều khiển & Truyền thông",
        "HC-05 Bluetooth Serial Transceiver Module (Module thu phát Bluetooth nối tiếp HC-05)",
        "HC-05 (Breakout ZS-040 / FC-114)",
        1,
        "Module",
        "[A] Thiết kế gốc + [D] Datasheet",
        "Bluetooth Classic 2.0+EDR (SPP), nguồn cấp chân VCC 3.6V–6.0V (có LDO 3.3V trên bo), mức logic chân TXD/RXD 3.3V (KHÔNG chịu 5V trực tiếp), baud cấu hình 38400 bps (8N1)",
        "Thu nhận không dây các chuỗi lệnh điều khiển vị trí slider (s1..s5), tốc độ (ss) và lập trình bước (SAVE/RUN/PAUSE/RESET) từ điện thoại Android",
        "Khối giao tiếp không dây (TXD -> Arduino D3; RXD <- nút cầu chia áp R1/R2 từ D4; VCC -> 5V; GND -> GND chung)",
        "https://components101.com/sites/default/files/component_datasheet/HC-05%20Datasheet.pdf",
        "Chọn module breakout 6 chân có nút nhấn nhỏ (EN/KEY) để dễ vào AT Mode chạy lệnh AT+UART=38400,0,0. Không mua nhầm HC-06 (4 chân) hoặc BLE HM-10.",
    ],
    [
        3,
        "M1, M2, M3",
        "Cơ cấu chấp hành (Servo)",
        "MG996R High-Torque Metal Gear Servo Motor (Động cơ Servo bánh răng kim loại MG996R)",
        "MG996R (Bản góc 180 độ)",
        3,
        "Cái",
        "[A] Thiết kế gốc + [D] Datasheet",
        "Điện áp hoạt động 4.8V–7.2V (chạy ở 5.0V), mô-men kéo 9.4 kgf·cm @ 4.8V / 11 kgf·cm @ 6.0V, tốc độ 0.19 s/60° @ 4.8V, dòng không tải ~0.35–0.70 A, dòng hãm (stall) ~2.0–2.1 A @ 5V, kích thước ~40.7×19.7×42.9 mm, trục răng 25T",
        "Dẫn động 3 khớp chính (DOF 1..3) chịu mô-men trọng trường và tải trọng lớn nhất của cánh tay robot",
        "M1: Trục 1 Waist (chân D5, góc đầu 90°); M2: Trục 2 Shoulder (chân D6, góc đầu 150°); M3: Trục 3 Elbow (chân D7, góc đầu 35°)",
        "https://www.electronicoscaldas.com/datasheet/MG996R_Tower-Pro.pdf",
        "BẮT BUỘC mua phiên bản điều khiển vị trí 0°–180° (180-degree positional), KHÔNG mua nhầm bản quay liên tục 360°. Đảm bảo phụ kiện kèm theo có đủ đĩa tròn (round horn) và vít.",
    ],
    [
        4,
        "M4, M5",
        "Cơ cấu chấp hành (Servo)",
        "SG90 Micro Servo Motor (Động cơ Micro Servo 9g SG90)",
        "SG90 (Bản góc 180 độ)",
        2,
        "Cái",
        "[A] Cấu hình 4-DOF/5-Servo + [D] Datasheet",
        "Điện áp hoạt động 4.8V–6.0V (chạy ở 5.0V), mô-men kéo 1.8 kgf·cm @ 4.8V, tốc độ 0.10 s/60° @ 4.8V, dòng chạy ~0.10–0.25 A, dòng hãm (stall) ~0.65 A ± 0.08 A @ 5V, kích thước ~22.2×11.8×31.0 mm, khối lượng ~9 g",
        "Dẫn động 1 trục khớp cổ tay đơn (DOF 4) và cơ cấu bánh răng đóng/mở tay kẹp song song (Gripper) với khối lượng đầu cần tối thiểu",
        "M4: Trục 4 Wrist (chân D8, góc đầu 85° Pitch / 140° Roll); M5: Cơ cấu Gripper (chân D9, góc đầu 80°)",
        "http://www.ee.ic.ac.uk/pcheung/teaching/DE1_EE/stores/sg90_datasheet.pdf",
        "Bản chuẩn 4 DOF sử dụng 2 cái SG90 (thay vì 3 cái ở bản 5 DOF). BẮT BUỘC chọn bản góc 0°–180°; nên mua dự phòng thêm 1 cái SG90 phòng quá tải răng nhựa ở tay kẹp.",
    ],
    [
        5,
        "R1",
        "Linh kiện thụ động",
        "1 kΩ Through-Hole Resistor (Điện trở cắm 1 kΩ)",
        "CFR-25JB-52-1K (1 kΩ, 1/4W, ±5%)",
        1,
        "Cái",
        "[A] Thiết kế gốc (Sơ đồ mạch)",
        "Điện trở màng than hoặc màng kim loại 1 kΩ (1000 Ω), công suất 0.25 W, sai số ±1% hoặc ±5%",
        "Điện trở nhánh trên của cầu chia áp hạ mức tín hiệu TX 5V từ chân D4 của Arduino xuống ~3.33V cấp cho chân RXD của HC-05",
        "Mắc nối tiếp giữa chân Arduino D4 và nút chung đi vào chân RXD của HC-05",
        "https://www.yageo.com/upload/media/product/products/datasheet/lr/Yageo%20LR_CFR_2013.pdf",
        "Mua theo vỉ 10 con điện trở 1 kΩ 1/4W (có thể ghép nối tiếp 2 con 1 kΩ để tạo luôn R2 = 2 kΩ).",
    ],
    [
        6,
        "R2",
        "Linh kiện thụ động",
        "2 kΩ Through-Hole Resistor (Điện trở cắm 2 kΩ)",
        "CFR-25JB-52-2K (2 kΩ, 1/4W, ±5%)",
        1,
        "Cái",
        "[A] Thiết kế gốc (Sơ đồ mạch)",
        "Điện trở màng than hoặc màng kim loại 2 kΩ (2000 Ω), công suất 0.25 W, sai số ±1% hoặc ±5%",
        "Điện trở nhánh kéo xuống GND của cầu chia áp (V_out = 5V * 2k / (1k + 2k) = 3.33V) bảo vệ chân RXD 3.3V của HC-05",
        "Mắc giữa chân RXD của HC-05 và đường GND chung",
        "https://www.yageo.com/upload/media/product/products/datasheet/lr/Yageo%20LR_CFR_2013.pdf",
        "Giá trị chuẩn E24 (2.0 kΩ). Nếu chỉ có dãy E12, ghép nối tiếp 2 điện trở 1 kΩ (đạt chính xác 2.0 kΩ) hoặc dùng 2.2 kΩ (3.44V, vẫn an toàn cho HC-05).",
    ],
    [
        7,
        "PSU1",
        "Nguồn cấp & Phân phối điện",
        "5V Regulated DC Power Supply (Bộ nguồn một chiều ổn áp 5V ngoài)",
        "5V-2A-ADAPTER [Tối thiểu bài gốc] / LRS-25-5 5V-5A [Khuyến nghị 5 servo]",
        1,
        "Bộ",
        "[A] Gốc (>=2A) / [D] Tính dòng 5 servo khuyến nghị 5A",
        "Điện áp ra ổn áp 5.0V DC ±5%. Bài gốc nêu tối thiểu >= 2A; tính toán tải thực tế của 3×MG996R + 2×SG90 (giữ tải ~2.99A, đỉnh khởi động ~7.69A) khuyến nghị nguồn 5V 5A (25W)",
        "Cấp nguồn động lực 5V độc lập cho toàn bộ 5 động cơ servo (tuyệt đối không lấy nguồn 5 servo từ ổn áp 5V trên bo Arduino)",
        "Đầu vào nguồn chính +5V_EXT và GND chung cho thanh nguồn 5 servo",
        "https://www.meanwell.com/Upload/PDF/LRS-35/LRS-35-SPEC.PDF",
        "Không mặc định adapter 5V 2A giá rẻ luôn đủ: khi nâng tay vươn xa kẹp vật hoặc lúc mới bật nguồn cả 5 servo cùng nhảy về góc khởi tạo, nguồn 2A dễ sụt áp làm reset Arduino. Khuyến nghị nguồn tổ ong hoặc adapter 5V 5A.",
    ],
    [
        8,
        "J_PWR1",
        "Nguồn cấp & Phân phối điện",
        "DC Barrel Jack Female to Screw Terminal Adapter (Giắc nguồn DC cái 5.5×2.1 mm ra domino vặn vít)",
        "DC-005-2P-TERM (5.5×2.1 mm)",
        1,
        "Cái",
        "[A] Thiết kế gốc (Sơ đồ mạch)",
        "Chuẩn giắc tròn DC 5.5×2.1 mm (cực tâm Dương +, vỏ Âm -), cọc vít 2 cực chịu dòng >= 5A",
        "Kết nối nhanh đầu cắm tròn của adapter nguồn 5V ngoài ra dây dẫn thanh nguồn +5V và GND chung",
        "Ngõ vào nguồn 5V External Power Source trên sơ đồ đấu nối",
        "https://www.cuidevices.com/product/resource/pj-002a.pdf",
        "Nếu dùng nguồn tổ ong cọc vít (Mean Well 5V 5A) thì đấu dây trực tiếp từ cọc +V / -V, không cần qua giắc tròn DC-005.",
    ],
    [
        9,
        "W1",
        "Nguồn cấp & Phân phối điện",
        "Breadboard / Servo Power Distribution Bus & Extension Wires (Domino/bo chia nguồn & dây nối dài servo)",
        "MB-102 / JR-EXT-30CM / DUPONT-KIT",
        1,
        "Bộ",
        "[I] Suy luận kỹ thuật + [M] Đo theo bố trí thực",
        "Gồm: 2–3 dây nối dài servo chuẩn JR 3Pin (Male-Female, 20–30 cm, 22–26 AWG) cho 2 servo SG90 ở cổ tay/tay kẹp; dây nhảy Dupont; domino hoặc PCB đục lỗ hàn thanh cái +5V/GND cho 5 servo",
        "Phân phối đường nguồn +5V dòng lớn cho 5 servo, kết nối GND sao (star-ground) với Arduino UNO, lắp cầu chia áp R1/R2",
        "Toàn bộ tuyến dây nối giữa 5 servo, thanh nguồn 5V, HC-05 và Arduino UNO",
        "https://www.jst-mfg.com/product/pdf/eng/eXH.pdf",
        "Không đi dòng tổng của 5 servo xuyên qua lá nhíp breadboard loại nhỏ (~1A–1.5A max); nên hàn thanh nguồn trên PCB đục lỗ hoặc cầu đấu domino.",
    ],
    [
        10,
        "C_DEC1 (Tùy chọn)",
        "Linh kiện bảo vệ khuyến nghị (Ngoài sơ đồ gốc)",
        "Electrolytic Bulk Decoupling Capacitor 1000µF–2200µF (Tụ hóa lọc nguồn chống sụt áp thanh nguồn servo - TÙY CHỌN)",
        "1000uF-16V-LOW-ESR (hoặc 2200uF-10V)",
        1,
        "Cái",
        "[I] Khuyến nghị kỹ thuật (KHÔNG có trong sơ đồ gốc)",
        "Tụ hóa nhôm 1000 µF đến 2200 µF, điện áp chịu đựng >= 10V–16V, ESR thấp, lắp đúng cực Dương (+5V) và Âm (GND)",
        "Bù dòng xung tức thời khi các servo MG996R khởi động/đảo chiều, giảm gai sụt áp trên đường 5V",
        "Mắc song song ngay tại điểm chia nguồn +5V_EXT và GND của cụm 5 servo",
        "https://industrial.panasonic.com/cdbs/www-data/pdf/RDF0000/ABA0000C1215.pdf",
        "Linh kiện tùy chọn giá rẻ tăng độ ổn định rất lớn; chú ý đấu đúng cực âm/dương.",
    ],
    [
        11,
        "MECH_3DP",
        "Kết cấu cơ khí & In 3D",
        "3D Printed 4-DOF Structural & Gripper Parts Set (Bộ 13 chi tiết nhựa in 3D cho cấu hình 4 DOF / 5 Servo)",
        "PLA-1.75MM-1KG (9 mã chi tiết -> 13 chi tiết in)",
        13,
        "Chi tiết",
        "[A/I] Rút gọn 1 khâu cổ tay từ bộ gốc / [?] Chờ CAD 4 DOF",
        "Gồm 13 chi tiết nhựa: Base (×1), Waist (×1), Arm 01 (×1), Arm 02 4-DOF Forearm/Wrist (×1, lược bỏ khâu cổ tay phụ thứ hai), Gripper base (×1), Gripper 1 (×2), grip link 1 (×4), gear1 (×1), gear2 (×1)",
        "Toàn bộ khung đế, các khâu khớp quay 4 bậc tự do và cơ cấu tay kẹp bánh răng - bình hành song song",
        "Toàn bộ kết cấu thân cánh tay 4 DOF và đầu kẹp (chi tiết xem tại Sheet 2 của BOM.xlsx)",
        "https://cults3d.com/en/3d-model/various/arduino-based-robot-arm-howtomechatronics",
        "Nhựa in đề xuất: 1 cuộn PLA hoặc PLA+ 1.75 mm (1 kg đủ in toàn bộ bộ chi tiết). Danh mục kích thước chi tiết sẽ được khóa chính xác khi có gói tệp CAD/STL 4 DOF.",
    ],
    [
        12,
        "FAST_M4",
        "Kết cấu cơ khí & In 3D",
        "M4 (or M3) Bolts and Nuts Set for Gripper Mechanism (Bộ bulông và đai ốc lắp cơ cấu tay kẹp)",
        "ISO-7380 M4 (hoặc M3 theo lỗ gốc 3mm) + Nyloc Nut",
        1,
        "Bộ (~8–10 cặp)",
        "[A] Tác giả (lỗ gốc 3mm doa lên M4) / [? & M] Chiều dài chờ CAD",
        "Trong bài gốc tác giả dùng bulông & đai ốc M4 (4 mm); trong bài Mecanum kế tiếp tác giả cho biết lỗ CAD gốc của tay kẹp là 3 mm (M3) được khoan rộng lên 4 mm để dùng M4. Số chốt quay ~7–8 vị trí",
        "Làm trục bản lề cho 2 bánh răng (gear1, gear2), 4 thanh liên kết song song (grip link 1) và 2 ngón kẹp (Gripper 1) trên khung Gripper base",
        "Cụm cơ cấu tay kẹp (Gripper sub-assembly)",
        "https://www.bossard.com/eshop/global-en/screws/",
        "Nên mua 1 hộp kit bulông M4 (kèm M3 dự phòng) nhiều chiều dài (16/20/25/30 mm) và đai ốc khóa nylon (Nyloc nut) để khớp kẹp quay êm không bị trôi ren.",
    ],
    [
        13,
        "FAST_SRV",
        "Kết cấu cơ khí & In 3D",
        "Servo Horns & Mounting Screws Pack (Bộ đĩa servo tròn round horn, vít bắt tai servo & vít bắt horn cho 5 servo)",
        "INCLUDED-WITH-3xMG996R-2xSG90 + M2/M2.5 Self-Tapping",
        5,
        "Bộ (kèm servo)",
        "[A] Thiết kế gốc / [? & M] Vít phụ bắt horn kiểm khi lắp",
        "Đĩa tròn round horn 25T (cho 3×MG996R) và horn nhựa (cho 2×SG90), vít tự tarô bắt tai servo, bulông khóa đầu trục mỗi servo, và các vít nhỏ cố định chi tiết nhựa lên đĩa round horn (2 vít/khớp)",
        "Cố định thân 5 động cơ servo vào hốc nhựa và truyền mô-men từ trục răng servo sang khâu kế tiếp",
        "Khớp Waist (M1), Shoulder (M2), Elbow (M3), Wrist (M4) và bánh răng chủ động gear1 (M5)",
        "https://www.electronicoscaldas.com/datasheet/MG996R_Tower-Pro.pdf",
        "Đi kèm sẵn trong hộp của 3×MG996R và 2×SG90; nên mua kèm 1 gói nhỏ vít tự tarô M2 / M2.5 (dài 6–10 mm) để bắt chắc các đĩa horn.",
    ],
    [
        14,
        "ELAST_1",
        "Kết cấu cơ khí & In 3D",
        "Rubber Band or Tension Spring for Shoulder Counterbalance (Dây chun cao su hoặc lò xo kéo trợ lực khớp vai)",
        "RUBBER-BAND-HEAVY (hoặc Lò xo kéo nhỏ)",
        1,
        "Sợi / Cái",
        "[A] Thiết kế gốc + [M] Chỉnh lực căng thực tế",
        "Dây chun cao su bản rộng độ đàn hồi tốt (hoặc lò xo kéo nhỏ), chiều dài tự nhiên ~40–70 mm",
        "Tạo mô-men cân bằng trọng lực hỗ trợ cho servo MG996R tại trục khớp vai (Shoulder), giảm dòng giữ tĩnh",
        "Móc giữa gá sau cụm Waist và vấu móc trên khâu cánh tay trên (Arm 01)",
        "https://howtomechatronics.com/projects/diy-arduino-robot-arm-with-smartphone-control/#h-assembling-the-robot-arm",
        "Chuẩn bị vài sợi dây chun cao su nhiều độ dày để căn chỉnh lực kéo cân bằng tốt nhất.",
    ],
]

PRINTED_PARTS_ROWS = [
    [1, "Base", "Cụm Đế (DOF 1 – Waist)", 1, "Trắng", "[A/I]", "Đế trụ rỗng cố định xuống nền, chứa gá lắp servo MG996R trục 1 (Waist - D5)", "[?] Chờ file CAD/STL 4 DOF"],
    [2, "Waist", "Cụm Đế & Vai (DOF 1–2)", 1, "Xanh dương", "[A/I]", "Bàn xoay lắp trên round horn trục 1, tích hợp hốc nghiêng giữ servo MG996R trục 2 (Shoulder - D6)", "[?] Chờ file CAD/STL 4 DOF"],
    [3, "Arm 01", "Cánh tay trên (DOF 2–3)", 1, "Xanh dương", "[A/I]", "Khâu nối giữa trục Shoulder và Elbow, hai đầu có hốc âm lắp round horn + vấu móc dây chun", "[?] Chờ file CAD/STL 4 DOF"],
    [4, "Arm 02 (4-DOF Forearm/Wrist)", "Cẳng tay & Cổ tay (DOF 3–4)", 1, "Xanh dương", "[I/CAD]", "Khâu cẳng tay lắp MG996R trục 3 (Elbow - D7) và gá trực tiếp SG90 khớp cổ tay đơn (Wrist - D8), lược bỏ khâu cổ tay thứ hai", "[?] Chờ file CAD/STL 4 DOF"],
    [5, "Gripper base", "Cụm Tay kẹp (Gripper)", 1, "Trắng", "[A/I]", "Khung nền tay kẹp gắn lên khớp cổ tay D8, giữ micro servo SG90 thứ 5 (Gripper - D9) và các lỗ chốt bản lề", "[?] Chờ file CAD/STL 4 DOF"],
    [6, "gear1", "Cụm Tay kẹp (Gripper)", 1, "Trắng", "[A/I]", "Bánh răng kèm tay đòn chủ động lắp trực tiếp vào horn của servo SG90 tay kẹp (D9)", "[?] Chờ file CAD/STL 4 DOF"],
    [7, "gear2", "Cụm Tay kẹp (Gripper)", 1, "Trắng", "[A/I]", "Bánh răng kèm tay đòn bị động ăn khớp đối xứng với gear1", "[?] Chờ file CAD/STL 4 DOF"],
    [8, "grip link 1", "Cụm Tay kẹp (Gripper)", 4, "Trắng", "[A/I]", "4 thanh truyền song song tạo cơ cấu bình hành 4 khâu giữ hai ngón kẹp luôn song song", "[?] Chờ file CAD/STL 4 DOF"],
    [9, "Gripper 1", "Cụm Tay kẹp (Gripper)", 2, "Trắng", "[A/I]", "2 má kẹp / ngón kẹp đối xứng tiếp xúc trực tiếp với vật gắp", "[?] Chờ file CAD/STL 4 DOF"],
]

POWER_BUDGET_ROWS = [
    ["M1 – Waist (MG996R, D5)", 1, 0.015, 0.550, 0.150, 2.100, "[D] MG996R @ 5.0V (DOF 1)"],
    ["M2 – Shoulder (MG996R, D6)", 1, 0.080, 0.080, 1.200, 2.100, "[D/I] Khớp vai chịu tải tĩnh lớn nhất (DOF 2)"],
    ["M3 – Elbow (MG996R, D7)", 1, 0.050, 0.050, 0.750, 2.100, "[D/I] Khớp khuỷu giữ mô-men cẳng tay (DOF 3)"],
    ["M4 – Wrist (SG90, D8)", 1, 0.020, 0.020, 0.250, 0.650, "[D/I] Khớp cổ tay đơn giữ cụm kẹp + vật (DOF 4)"],
    ["M5 – Gripper (SG90, D9)", 1, 0.010, 0.010, 0.550, 0.650, "[D/I] Khi kẹp chặt vật, SG90 tiến sát dòng stall"],
    ["U1 – Arduino UNO R3 (5V)", 1, 0.050, 0.050, 0.050, 0.050, "[D] ATmega328P + chip USB-UART @ 5V"],
    ["BT1 – Module Bluetooth HC-05", 1, 0.020, 0.020, 0.040, 0.040, "[D] ~8–20 mA kết nối, ~35–40 mA ghép đôi"],
]


def write_csv():
    with open(CSV_PATH, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(HEADERS)
        writer.writerows(BOM_ROWS)


def style_sheet(ws, col_widths, freeze_cell="A2"):
    header_fill = PatternFill("solid", fgColor="1B365D")
    header_font = Font(name="DejaVu Sans", size=10, bold=True, color="FFFFFF")
    body_font = Font(name="DejaVu Sans", size=9.5)
    thin = Side(border_style="thin", color="CBD5E1")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)

    for col_idx, width in enumerate(col_widths, start=1):
        ws.column_dimensions[get_column_letter(col_idx)].width = width

    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = border
    ws.row_dimensions[1].height = 30

    alt_fill = PatternFill("solid", fgColor="F8FAFC")
    opt_fill = PatternFill("solid", fgColor="FEF9C3")

    for r_idx in range(2, ws.max_row + 1):
        is_opt = "Tùy chọn" in str(ws.cell(r_idx, 2).value or "")
        for c_idx in range(1, ws.max_column + 1):
            cell = ws.cell(r_idx, c_idx)
            cell.font = body_font
            cell.border = border
            if is_opt:
                cell.fill = opt_fill
            elif r_idx % 2 == 1:
                cell.fill = alt_fill
            horiz = "center" if c_idx in (1, 2, 6, 7) else "left"
            cell.alignment = Alignment(horizontal=horiz, vertical="top", wrap_text=True)

    ws.freeze_panes = freeze_cell
    ws.auto_filter.ref = f"A1:{get_column_letter(ws.max_column)}{ws.max_row}"


def write_xlsx():
    wb = Workbook()

    ws1 = wb.active
    ws1.title = "1_BOM_Linh_Kien"
    ws1.append(HEADERS)
    for row in BOM_ROWS:
        ws1.append(row)
    style_sheet(ws1, [6, 14, 24, 34, 28, 11, 13, 24, 46, 38, 34, 44, 48])

    ws2 = wb.create_sheet("2_Chi_Tiet_In_3D_4DOF")
    ws2.append([
        "STT",
        "Tên chi tiết (4 DOF)",
        "Thuộc cụm lắp ráp",
        "Số lượng in",
        "Màu tham chiếu gốc",
        "Nguồn xác nhận",
        "Chức năng cơ khí",
        "Kích thước bao (mm)",
    ])
    for row in PRINTED_PARTS_ROWS:
        ws2.append(row)
    total_row = ws2.max_row + 1
    ws2.cell(total_row, 3, "TỔNG SỐ CHI TIẾT NHỰA CẦN IN (4 DOF):")
    ws2.cell(total_row, 4, f"=SUM(D2:D{total_row - 1})")
    style_sheet(ws2, [6, 26, 24, 14, 18, 16, 54, 26])
    ws2.cell(total_row, 3).font = Font(name="DejaVu Sans", size=10, bold=True)
    ws2.cell(total_row, 4).font = Font(name="DejaVu Sans", size=10, bold=True)

    ws3 = wb.create_sheet("3_Phan_Tich_Dong_Nguon_5V")
    ws3.append([
        "Tải tiêu thụ trên lưới 5V (4 DOF / 5 Servo)",
        "Số lượng",
        "Kịch bản 1: Đứng nghỉ nhẹ (A)",
        "Kịch bản 2: Quay 1 trục tuần tự tải nhẹ (A)",
        "Kịch bản 3: Nâng tải + Kẹp giữ vật + Quay 1 trục (A)",
        "Kịch bản 4: Khởi động đồng thời 5 servo / Stall đỉnh (A)",
        "Căn cứ thông số",
    ])
    for row in POWER_BUDGET_ROWS:
        ws3.append(row)
    r_sum = ws3.max_row + 1
    ws3.cell(r_sum, 1, "TỔNG DÒNG TIÊU THỤ I_total (A)")
    ws3.cell(r_sum, 2, f"=SUM(B2:B{r_sum - 1})")
    for col_letter in ("C", "D", "E", "F"):
        ws3.cell(r_sum, ord(col_letter) - 64, f"=SUM({col_letter}2:{col_letter}{r_sum - 1})")

    r_pwr = r_sum + 1
    ws3.cell(r_pwr, 1, "CÔNG SUẤT TƯƠNG ỨNG P @ 5.0V (W)")
    for col_letter in ("C", "D", "E", "F"):
        ws3.cell(r_pwr, ord(col_letter) - 64, f"={col_letter}{r_sum}*5.0")

    r_eval = r_pwr + 1
    ws3.cell(r_eval, 1, "ĐÁNH GIÁ VỚI NGUỒN 5V 2A")
    ws3.cell(r_eval, 3, "ĐỦ (0.245 A)")
    ws3.cell(r_eval, 4, "SÁT NGƯỠNG (< 2A khi chạy từng trục nhẹ)")
    ws3.cell(r_eval, 5, "QUÁ TẢI (2.99 A > 2A -> Sụt áp / Reset UNO!)")
    ws3.cell(r_eval, 6, "QUÁ TẢI NẶNG (~7.69 A đỉnh khởi động -> Chọn 5V 5A)")

    style_sheet(ws3, [34, 11, 24, 28, 30, 32, 42])
    bold_font = Font(name="DejaVu Sans", size=10, bold=True)
    sum_fill = PatternFill("solid", fgColor="DBEAFE")
    for r in (r_sum, r_pwr, r_eval):
        for c in range(1, 8):
            cell = ws3.cell(r, c)
            cell.font = bold_font
            cell.fill = sum_fill
            if r in (r_sum, r_pwr) and c in (3, 4, 5, 6):
                cell.number_format = "0.00"
    for r in range(2, r_sum):
        for c in (3, 4, 5, 6):
            ws3.cell(r, c).number_format = "0.000"

    wb.save(XLSX_PATH)


if __name__ == "__main__":
    write_csv()
    write_xlsx()
    print(f"Generated: {CSV_PATH} ({os.path.getsize(CSV_PATH)} bytes)")
    print(f"Generated: {XLSX_PATH} ({os.path.getsize(XLSX_PATH)} bytes)")
