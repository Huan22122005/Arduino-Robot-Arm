#!/usr/bin/env python3
"""
Generator tạo đồng bộ `04_Electronics/BOM.csv` và `04_Electronics/BOM.xlsx`
từ một nguồn dữ liệu chuẩn duy nhất, tuân thủ nghiêm ngặt Mục 2 và Mục 9 của dự án:
- Đủ 8 trường bắt buộc: Tên linh kiện, Mã linh kiện, Số lượng, Thông số kỹ thuật,
  Chức năng, Vị trí sử dụng, Link datasheet hoặc nhà sản xuất, Ghi chú mua hàng
  (kèm Mã tham chiếu, Phân nhóm và Nhãn nguồn gốc dữ liệu [A]/[D]/[I]/[M]/[?]).
- Sheet 2 thống kê đầy đủ 14 chi tiết nhựa in 3D từ 10 tệp STL gốc.
- Sheet 3 lập bảng tính Excel công thức SUM kiểm tra ngân sách dòng nguồn 5V theo 4 kịch bản tải.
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
        "[A] Tác giả (Sơ đồ mạch)",
        "Vi điều khiển ATmega328P, điện áp logic 5V, xung nhịp 16 MHz, 14 chân Digital I/O (6 PWM), 32 KB Flash, 2 KB SRAM",
        "Bộ điều khiển trung tâm: nhận chuỗi lệnh từ HC-05 qua SoftwareSerial (D3/D4) và phát 6 kênh xung điều khiển servo (D5..D10)",
        "Khối điều khiển trung tâm (chân D3..D10, 5V, GND)",
        "https://docs.arduino.cc/resources/datasheets/A000066-datasheet.pdf",
        "Sơ đồ gốc dùng Arduino UNO R3. KHÔNG mua Arduino Mega nếu muốn giữ nguyên chân D3 cho SoftwareSerial RX (chân D3 trên Mega không có ngắt PCINT). Có thể chọn bản chính hãng hoặc bản tương thích DIP/SMD.",
    ],
    [
        2,
        "BT1",
        "Điều khiển & Truyền thông",
        "HC-05 Bluetooth Serial Transceiver Module (Module thu phát Bluetooth nối tiếp HC-05)",
        "HC-05 (Breakout ZS-040 / FC-114)",
        1,
        "Module",
        "[A] Tác giả + [D] Datasheet",
        "Bluetooth Classic 2.0+EDR (SPP), nguồn cấp chân VCC 3.6V–6.0V (có LDO 3.3V trên bo), mức logic chân TXD/RXD 3.3V (KHÔNG chịu 5V trực tiếp), baud cấu hình theo code gốc 38400 bps (8N1)",
        "Thu nhận không dây các chuỗi lệnh điều khiển vị trí slider (s1..s6), tốc độ (ss) và lập trình bước (SAVE/RUN/PAUSE/RESET) từ điện thoại Android",
        "Khối giao tiếp không dây (TXD -> Arduino D3; RXD <- nút cầu chia áp R1/R2 từ D4; VCC -> 5V; GND -> GND chung)",
        "https://components101.com/sites/default/files/component_datasheet/HC-05%20Datasheet.pdf",
        "Chọn module breakout 6 chân có nút nhấn nhỏ (EN/KEY) để dễ vào AT Mode chạy lệnh AT+UART=38400,0,0. Không mua nhầm HC-06 (4 chân) hoặc BLE HM-10/AT-09 (không tương thích BluetoothClient của MIT App Inventor).",
    ],
    [
        3,
        "M1, M2, M3",
        "Cơ cấu chấp hành (Servo)",
        "MG996R High-Torque Metal Gear Servo Motor (Động cơ Servo bánh răng kim loại MG996R)",
        "MG996R (Bản góc 180 độ)",
        3,
        "Cái",
        "[A] Tác giả + [D] Datasheet",
        "Điện áp hoạt động 4.8V–7.2V (chạy ở 5.0V), mô-men kéo 9.4 kgf·cm @ 4.8V / 11 kgf·cm @ 6.0V, tốc độ 0.19 s/60° @ 4.8V, dòng không tải ~0.35–0.70 A, dòng hãm (stall) ~2.0–2.1 A @ 5V (2.5 A @ 6V), kích thước ~40.7×19.7×42.9 mm, trục răng 25T",
        "Dẫn động 3 khớp chính chịu mô-men trọng trường và tải trọng lớn nhất của cánh tay robot",
        "M1: Trục 1 Waist (chân D5, góc đầu 90°); M2: Trục 2 Shoulder (chân D6, góc đầu 150°); M3: Trục 3 Elbow (chân D7, góc đầu 35°)",
        "https://www.electronicoscaldas.com/datasheet/MG996R_Tower-Pro.pdf",
        "BẮT BUỘC mua phiên bản điều khiển vị trí 0°–180° (180-degree positional), KHÔNG mua nhầm bản quay liên tục 360°. Kiểm tra hộp sản phẩm có đủ đĩa servo tròn (round horn) và túi vít bắt tai + bulông khóa trục.",
    ],
    [
        4,
        "M4, M5, M6",
        "Cơ cấu chấp hành (Servo)",
        "SG90 Micro Servo Motor (Động cơ Micro Servo 9g SG90)",
        "SG90 (Bản góc 180 độ)",
        3,
        "Cái",
        "[A] Tác giả + [D] Datasheet",
        "Điện áp hoạt động 4.8V–6.0V (chạy ở 5.0V), mô-men kéo 1.8 kgf·cm @ 4.8V, tốc độ 0.10 s/60° @ 4.8V, dòng chạy ~0.10–0.25 A, dòng hãm (stall) ~0.65 A ± 0.08 A @ 5V, kích thước ~22.2×11.8×31.0 mm, khối lượng ~9 g",
        "Dẫn động 2 trục định hướng cổ tay và cơ cấu bánh răng đóng/mở tay kẹp song song với khối lượng đầu cần tối thiểu",
        "M4: Trục 4 Wrist Roll (chân D8, góc đầu 140°); M5: Trục 5 Wrist Pitch (chân D9, góc đầu 85°); M6: Cơ cấu Gripper (chân D10, góc đầu 80°)",
        "http://www.ee.ic.ac.uk/pcheung/teaching/DE1_EE/stores/sg90_datasheet.pdf",
        "BẮT BUỘC chọn bản góc 0°–180° (không chọn bản 360°). Nên mua dư 1 cái dự phòng vì bánh răng nhựa SG90 dễ trượt răng nếu ép kẹp quá hành trình cơ khí.",
    ],
    [
        5,
        "R1",
        "Linh kiện thụ động",
        "1 kΩ Through-Hole Resistor (Điện trở cắm 1 kΩ)",
        "CFR-25JB-52-1K (1 kΩ, 1/4W, ±5%)",
        1,
        "Cái",
        "[A] Tác giả (Sơ đồ mạch)",
        "Điện trở màng than hoặc màng kim loại 1 kΩ (1000 Ω), công suất 0.25 W, sai số ±1% hoặc ±5%",
        "Điện trở nhánh trên của cầu chia áp hạ mức tín hiệu TX 5V từ chân D4 của Arduino xuống ~3.33V cấp cho chân RXD của HC-05",
        "Mắc nối tiếp giữa chân Arduino D4 và nút chung đi vào chân RXD của HC-05",
        "https://www.yageo.com/upload/media/product/products/datasheet/lr/Yageo%20LR_CFR_2013.pdf",
        "Linh kiện phổ thông giá rẻ; mua theo vỉ 10 con điện trở 1 kΩ 1/4W (có thể dùng luôn 2 con 1 kΩ mắc nối tiếp để thay thế R2 = 2 kΩ nếu cần).",
    ],
    [
        6,
        "R2",
        "Linh kiện thụ động",
        "2 kΩ Through-Hole Resistor (Điện trở cắm 2 kΩ)",
        "CFR-25JB-52-2K (2 kΩ, 1/4W, ±5%)",
        1,
        "Cái",
        "[A] Tác giả (Sơ đồ mạch)",
        "Điện trở màng than hoặc màng kim loại 2 kΩ (2000 Ω), công suất 0.25 W, sai số ±1% hoặc ±5%",
        "Điện trở nhánh kéo xuống GND của cầu chia áp (V_out = 5V * 2k / (1k + 2k) = 3.33V) bảo vệ chân RXD 3.3V của HC-05",
        "Mắc giữa chân RXD của HC-05 và đường GND chung",
        "https://www.yageo.com/upload/media/product/products/datasheet/lr/Yageo%20LR_CFR_2013.pdf",
        "Giá trị chuẩn E24 (2.0 kΩ). Nếu cửa hàng chỉ bán dãy E12, có thể mắc nối tiếp 2 điện trở 1 kΩ (đạt chính xác 2.0 kΩ) hoặc dùng 2.2 kΩ (cho 3.44V, vẫn trong ngưỡng an toàn 3.3V±10%).",
    ],
    [
        7,
        "PSU1",
        "Nguồn cấp & Phân phối điện",
        "5V Regulated DC Power Supply (Bộ nguồn một chiều ổn áp 5V ngoài)",
        "5V-2A-ADAPTER [Gốc] / LRS-35-5 5V-6A [Khuyến nghị tải thực]",
        1,
        "Bộ",
        "[A] Tác giả (>=2A) / [D] Tính dòng khuyến nghị 5A–6A",
        "Điện áp ra ổn áp 5.0V DC ±5%. Bản gốc tác giả nêu tối thiểu >= 2A; tính toán kỹ thuật theo dòng giữ tải + dòng đỉnh khởi động 3×MG996R + 3×SG90 khuyến nghị dòng định mức 5A–6A (25W–30W)",
        "Cấp nguồn động lực 5V độc lập cho toàn bộ 6 động cơ servo (tuyệt đối không lấy nguồn cho 6 servo từ ổn áp 5V trên bo Arduino)",
        "Đầu vào nguồn chính +5V_EXT và GND chung cho thanh nguồn 6 servo",
        "https://www.meanwell.com/Upload/PDF/LRS-35/LRS-35-SPEC.PDF",
        "Không mặc định adapter 5V 2A giá rẻ luôn đủ: khi nâng tay vươn xa hoặc lúc mới bật nguồn cả 6 servo cùng giật về góc khởi tạo, nguồn 2A dễ sụt áp làm reset Arduino. Nên mua nguồn tổ ong Mean Well 5V 5A–7A hoặc adapter 5V 5A–6A chất lượng tốt.",
    ],
    [
        8,
        "J_PWR1",
        "Nguồn cấp & Phân phối điện",
        "DC Barrel Jack Female to Screw Terminal Adapter (Giắc nguồn DC cái 5.5×2.1 mm ra domino vặn vít)",
        "DC-005-2P-TERM (5.5×2.1 mm)",
        1,
        "Cái",
        "[A] Tác giả (Sơ đồ mạch)",
        "Chuẩn giắc tròn DC 5.5×2.1 mm (cực tâm Dương +, vỏ Âm -), cọc vít 2 cực chịu dòng >= 5A–10A",
        "Kết nối nhanh đầu cắm tròn của adapter nguồn 5V ngoài ra dây dẫn thanh nguồn +5V và GND chung",
        "Ngõ vào nguồn 5V External Power Source trên sơ đồ đấu nối",
        "https://www.cuidevices.com/product/resource/pj-002a.pdf",
        "Nếu dùng nguồn tổ ong cọc vít (như LRS-35-5) thì đấu dây trực tiếp từ cọc +V / -V của nguồn, không bắt buộc dùng giắc tròn DC-005 (vốn thường chỉ chịu tốt <= 3A–5A).",
    ],
    [
        9,
        "W1",
        "Nguồn cấp & Phân phối điện",
        "Breadboard / Servo Power Distribution Bus & Extension Wires (Bo cắm thử / Domino phân phối nguồn & dây nối dài servo)",
        "MB-102 / JR-EXT-30CM / DUPONT-KIT",
        1,
        "Bộ",
        "[I] Suy luận kỹ thuật + [M] Đo theo bố trí thực",
        "Gồm: 3–4 dây nối dài servo chuẩn JR 3Pin (Male-Female, 20–30 cm, 22–26 AWG) cho các servo cổ tay/tay kẹp trên cao; dây nhảy Dupont; cọc phân phối nguồn hoặc PCB đục lỗ hàn thanh cái +5V/GND",
        "Phân phối đường nguồn +5V dòng lớn cho 6 servo, kết nối GND sao (star-ground) với Arduino UNO, lắp cầu chia áp R1/R2 và nối dài dây servo đầu cần",
        "Toàn bộ tuyến dây nối giữa cánh tay robot, thanh nguồn 5V, HC-05 và Arduino UNO",
        "https://www.jst-mfg.com/product/pdf/eng/eXH.pdf",
        "LƯU Ý: Rãnh đồng của breadboard cắm thử thông thường chỉ chịu tốt ~1A–1.5A; với đường nguồn tổng +5V/GND của 6 servo, nên hàn trên bo đồng đục lỗ hoặc dùng cầu đấu domino chia dây thay vì đi dòng đỉnh qua lá nhíp breadboard.",
    ],
    [
        10,
        "C_DEC1 (Tùy chọn)",
        "Linh kiện bảo vệ khuyến nghị (Ngoài sơ đồ gốc)",
        "Electrolytic Bulk Decoupling Capacitor 1000µF–2200µF (Tụ hóa lọc nguồn chống sụt áp cho thanh nguồn servo - TÙY CHỌN)",
        "1000uF-16V-LOW-ESR (hoặc 2200uF-10V)",
        1,
        "Cái",
        "[I] Khuyến nghị kỹ thuật (KHÔNG có trong sơ đồ gốc)",
        "Tụ hóa nhôm 1000 µF đến 2200 µF, điện áp chịu đựng >= 10V–16V, ESR thấp, lắp đúng cực Dương (+5V) và Âm (GND)",
        "Bù dòng xung tức thời khi các servo MG996R đảo chiều/khởi động, giảm gai sụt áp trên đường 5V",
        "Mắc song song ngay tại điểm chia nguồn +5V_EXT và GND của cụm 6 servo (Tùy chọn bổ sung, bản faithful gốc không vẽ tụ này)",
        "https://industrial.panasonic.com/cdbs/www-data/pdf/RDF0000/ABA0000C1215.pdf",
        "Linh kiện tùy chọn rất rẻ nhưng tăng độ ổn định rõ rệt; chú ý phân cực âm/dương khi đấu.",
    ],
    [
        11,
        "MECH_3DP",
        "Kết cấu cơ khí & In 3D",
        "3D Printed Structural & Gripper Parts Set (Bộ 14 chi tiết nhựa in 3D của cánh tay robot + cuộn nhựa in)",
        "PLA-1.75MM-1KG (10 tệp STL -> 14 chi tiết)",
        14,
        "Chi tiết",
        "[A] Tác giả (Ảnh chi tiết + Cults3D) / [?] Kích thước chờ STEP",
        "Gồm 14 chi tiết từ 10 tệp STL: Base (×1), Waist (×1), Arm 01 (×1), Arm 02 v3 (×1), Arm 03 (×1), Gripper base (×1), Gripper 1 (×2), grip link 1 (×4), gear1 (×1), gear2 (×1). Tác giả in trên máy Creality CR-10 (2 màu Trắng & Xanh dương)",
        "Toàn bộ khung đế, các khâu khớp quay 5 bậc tự do và cơ cấu tay kẹp bánh răng - bình hành song song",
        "Toàn bộ kết cấu thân cánh tay và đầu kẹp (chi tiết từng phần tử xem tại Sheet 2 của BOM.xlsx)",
        "https://cults3d.com/en/3d-model/various/arduino-based-robot-arm-howtomechatronics",
        "Bài gốc không công bố vật liệu cụ thể; nhựa in đề xuất là PLA hoặc PLA+ 1.75 mm (1 cuộn 1 kg đủ in toàn bộ 14 chi tiết; nếu muốn đúng 2 màu như ảnh gốc thì chuẩn bị cuộn Trắng và Xanh dương).",
    ],
    [
        12,
        "FAST_M4",
        "Kết cấu cơ khí & In 3D",
        "M4 Bolts and Nuts Set for Gripper Mechanism (Bộ bulông và đai ốc M4 lắp cơ cấu tay kẹp)",
        "ISO-7380 / DIN-912 M4 + DIN-985 M4 Nyloc [Chiều dài chờ STEP]",
        1,
        "Bộ (~8–10 cặp)",
        "[A] Đường kính 4mm / [? & M] Số lượng & chiều dài chính xác cần đo từ STEP",
        "Đường kính ren M4 (4 mm - xác nhận trực tiếp từ bài viết tác giả). Số lượng chốt khớp trên cụm tay kẹp quan sát từ ảnh gốc khoảng 7–8 vị trí chốt quay; chiều dài từng bulông chưa công bố trong văn bản gốc",
        "Làm trục bản lề cho 2 bánh răng (gear1, gear2), 4 thanh liên kết song song (grip link 1) và 2 ngón kẹp (Gripper 1) trên khung Gripper base",
        "Cụm cơ cấu tay kẹp (Gripper sub-assembly)",
        "https://www.bossard.com/eshop/global-en/screws/",
        "Do chưa có file STEP gốc để đo bề dày từng tai kẹp, nên mua 1 hộp kit bulông lục giác M4 nhiều chiều dài (16 mm, 20 mm, 25 mm, 30 mm) kèm vòng đệm phẳng M4 và đai ốc khóa chống trôi (M4 Nyloc nut) để siết vừa đủ độ rơ khớp quay.",
    ],
    [
        13,
        "FAST_SRV",
        "Kết cấu cơ khí & In 3D",
        "Servo Horns & Mounting Screws Pack (Bộ đĩa servo tròn round horn, vít tự tarô bắt tai servo & vít bắt horn)",
        "INCLUDED-WITH-MG996R-SG90 + M2/M2.5 Self-Tapping",
        6,
        "Bộ (kèm servo)",
        "[A] Tác giả / [? & M] Vít phụ bắt horn cần kiểm khi lắp",
        "Đĩa tròn round horn 25T (cho 3×MG996R) và horn nhựa (cho 3×SG90), 4 vít tự tarô + đệm cao su/khâu đồng bắt tai mỗi servo, 1 bulông khóa đầu trục mỗi servo, và các vít nhỏ bắt cố định chi tiết nhựa lên đĩa round horn (tác giả nêu dùng 2 vít/khớp)",
        "Cố định thân 6 động cơ servo vào hốc nhựa và truyền mô-men xoắn từ trục răng servo sang khâu kế tiếp",
        "Khớp Waist, Shoulder, Elbow, Wrist Roll, Wrist Pitch và bánh răng chủ động gear1",
        "https://www.electronicoscaldas.com/datasheet/MG996R_Tower-Pro.pdf",
        "Phần lớn đã đi kèm sẵn trong hộp của 3×MG996R và 3×SG90. Nên mua kèm 1 hộp vít tự tarô nhỏ M2 / M2.5 (dài 6–10 mm) phòng trường hợp vít đi kèm hộp servo không đủ số lượng để bắt đĩa round horn vào khâu nhựa.",
    ],
    [
        14,
        "ELAST_1",
        "Kết cấu cơ khí & In 3D",
        "Rubber Band or Tension Spring for Shoulder Counterbalance (Dây chun cao su hoặc lò xo kéo trợ lực khớp vai)",
        "RUBBER-BAND-HEAVY (hoặc Lò xo kéo nhỏ)",
        1,
        "Sợi / Cái",
        "[A] Tác giả + [M] Chỉnh lực căng thực tế",
        "Dây chun cao su bản rộng độ đàn hồi tốt (hoặc lò xo kéo nhỏ), chiều dài tự nhiên ~40–70 mm tùy lực căng yêu cầu",
        "Tạo mô-men cân bằng trọng lực hỗ trợ cho servo MG996R tại trục khớp vai (Shoulder), giảm dòng giữ tĩnh và chống xệ cánh tay khi nâng tải",
        "Móc giữa gá sau cụm Waist và vấu móc trên khâu cánh tay trên (Arm 01)",
        "https://howtomechatronics.com/projects/diy-arduino-robot-arm-with-smartphone-control/#h-assembling-the-robot-arm",
        "Chuẩn bị vài sợi dây chun cao su nhiều kích cỡ để thử nghiệm độ căng vừa phải (có thể chập đôi dây chun khi gắp vật nặng hơn); thay mới định kỳ khi cao su lão hóa.",
    ],
]

PRINTED_PARTS_ROWS = [
    [1, "Base.STL", "Cụm Đế (Waist)", 1, "Trắng", "[A/I]", "Đế trụ rỗng cố định xuống nền, chứa gá lắp servo MG996R trục 1 (Waist)", "[?] Chờ file STEP/STL gốc"],
    [2, "Waist.STL", "Cụm Đế & Vai", 1, "Xanh dương", "[A/I]", "Bàn xoay lắp trên round horn trục 1, tích hợp hốc nghiêng giữ servo MG996R trục 2 (Shoulder)", "[?] Chờ file STEP/STL gốc"],
    [3, "Arm 01.STL", "Cánh tay trên", 1, "Xanh dương", "[A/I]", "Khâu nối giữa trục Shoulder và Elbow, hai đầu có hốc âm lắp round horn + vấu móc dây chun", "[?] Chờ file STEP/STL gốc"],
    [4, "Arm 02 v3.STL", "Cẳng tay", 1, "Xanh dương", "[A/I]", "Khâu cẳng tay chứa hốc lắp MG996R trục 3 (Elbow) và hốc dọc trục lắp SG90 trục 4 (Wrist Roll)", "[?] Chờ file STEP/STL gốc"],
    [5, "Arm 03.STL", "Cổ tay gập", 1, "Xanh dương", "[A/I]", "Khâu trung gian cổ tay giữ micro servo SG90 trục 5 (Wrist Pitch)", "[?] Chờ file STEP/STL gốc"],
    [6, "Gripper base.STL", "Cụm Tay kẹp", 1, "Trắng", "[A/I]", "Khung nền tay kẹp gắn lên trục Wrist Pitch, giữ micro servo SG90 thứ 6 và các lỗ chốt bản lề M4", "[?] Chờ file STEP/STL gốc"],
    [7, "gear1.STL", "Cụm Tay kẹp", 1, "Trắng", "[A/I]", "Bánh răng kèm tay đòn chủ động lắp trực tiếp vào horn của servo SG90 tay kẹp", "[?] Chờ file STEP/STL gốc"],
    [8, "gear2.STL", "Cụm Tay kẹp", 1, "Trắng", "[A/I]", "Bánh răng kèm tay đòn bị động ăn khớp đối xứng với gear1", "[?] Chờ file STEP/STL gốc"],
    [9, "grip link 1.STL", "Cụm Tay kẹp", 4, "Trắng", "[A/I]", "4 thanh truyền song song tạo cơ cấu bình hành 4 khâu giữ hai ngón kẹp luôn song song", "[?] Chờ file STEP/STL gốc"],
    [10, "Gripper 1.STL", "Cụm Tay kẹp", 2, "Trắng", "[A/I]", "2 má kẹp / ngón kẹp đối xứng tiếp xúc trực tiếp với vật gắp", "[?] Chờ file STEP/STL gốc"],
]

POWER_BUDGET_ROWS = [
    ["M1 – Waist (MG996R, D5)", 1, 0.015, 0.550, 0.150, 2.100, "[D] MG996R @ 5.0V"],
    ["M2 – Shoulder (MG996R, D6)", 1, 0.080, 0.080, 1.200, 2.100, "[D/I] Khớp vai chịu tải tĩnh ngay cả khi đứng yên"],
    ["M3 – Elbow (MG996R, D7)", 1, 0.050, 0.050, 0.750, 2.100, "[D/I] Khớp khuỷu giữ mô-men cẳng tay + cổ tay"],
    ["M4 – Wrist Roll (SG90, D8)", 1, 0.010, 0.010, 0.120, 0.650, "[D] SG90 @ 5.0V"],
    ["M5 – Wrist Pitch (SG90, D9)", 1, 0.020, 0.020, 0.250, 0.650, "[D/I] Giữ mô-men cụm kẹp + vật gắp"],
    ["M6 – Gripper (SG90, D10)", 1, 0.010, 0.010, 0.550, 0.650, "[D/I] Khi kẹp chặt vật, SG90 tiến sát dòng stall"],
    ["U1 – Arduino UNO R3 (5V)", 1, 0.050, 0.050, 0.050, 0.050, "[D] ATmega328P + chip USB-UART @ 5V"],
    ["BT1 – Module Bluetooth HC-05", 1, 0.020, 0.020, 0.040, 0.040, "[D] ~8–20 mA khi đã kết nối, ~35–40 mA khi ghép đôi"],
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

    # Sheet 1: Full BOM
    ws1 = wb.active
    ws1.title = "1_BOM_Linh_Kien"
    ws1.append(HEADERS)
    for row in BOM_ROWS:
        ws1.append(row)
    style_sheet(ws1, [6, 14, 24, 34, 28, 11, 13, 24, 46, 38, 34, 44, 48])

    # Sheet 2: 14 3D-printed parts breakdown
    ws2 = wb.create_sheet("2_Chi_Tiet_In_3D_14pcs")
    ws2.append([
        "STT",
        "Tên tệp STL gốc",
        "Thuộc cụm lắp ráp",
        "Số lượng in",
        "Màu trên bản gốc",
        "Nguồn xác nhận",
        "Chức năng cơ khí",
        "Kích thước bao (mm)",
    ])
    for row in PRINTED_PARTS_ROWS:
        ws2.append(row)
    total_row = ws2.max_row + 1
    ws2.cell(total_row, 3, "TỔNG SỐ CHI TIẾT NHỰA CẦN IN:")
    ws2.cell(total_row, 4, f"=SUM(D2:D{total_row - 1})")
    style_sheet(ws2, [6, 22, 22, 14, 18, 16, 52, 26])
    ws2.cell(total_row, 3).font = Font(name="DejaVu Sans", size=10, bold=True)
    ws2.cell(total_row, 4).font = Font(name="DejaVu Sans", size=10, bold=True)

    # Sheet 3: 5V Current Budget Calculation
    ws3 = wb.create_sheet("3_Phan_Tich_Dong_Nguon_5V")
    ws3.append([
        " Tải tiêu thụ trên lưới 5V",
        "Số lượng",
        "Kịch bản 1: Đứng nghỉ nhẹ (A)",
        "Kịch bản 2: Quay 1 trục tuần tự tải nhẹ (A)",
        "Kịch bản 3: Nâng tải + Kẹp giữ vật + Quay 1 trục (A)",
        "Kịch bản 4: Khởi động đồng thời / Stall cực đại (A)",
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
    ws3.cell(r_eval, 1, "ĐÁNH GIÁ VỚI NGUỒN 5V 2A GỐC")
    ws3.cell(r_eval, 3, "ĐỦ (Dư tải lớn)")
    ws3.cell(r_eval, 4, "SÁT NGƯỠNG (< 2A khi chạy từng trục nhẹ)")
    ws3.cell(r_eval, 5, "QUÁ TẢI (> 2A -> Sụt áp / Reset UNO!)")
    ws3.cell(r_eval, 6, "QUÁ TẢI NẶNG (~8.3A đỉnh khởi động)")

    style_sheet(ws3, [34, 11, 24, 28, 30, 30, 42])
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
