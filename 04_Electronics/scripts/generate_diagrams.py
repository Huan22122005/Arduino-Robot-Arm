#!/usr/bin/env python3
"""
Tạo 2 bản vẽ điện vector chuẩn kỹ thuật (SVG + PDF + PNG) cho PHASE 6:
1. `04_Electronics/Schematic_Diagram.svg` (+ `.pdf` và `09_Images/generated/Schematic_Diagram.png`)
   -> Sơ đồ nguyên lý mạch điện (Electrical Schematic Diagram) chuẩn ký hiệu kỹ thuật.
2. `04_Electronics/Wiring_Diagram.svg` (+ `.pdf` và `09_Images/generated/Wiring_Diagram.png`)
   -> Sơ đồ đấu nối thực tế (Point-to-Point Wiring Diagram) phân màu dây rõ ràng.
"""

import os
import subprocess

ELEC_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
IMG_GEN_DIR = os.path.abspath(os.path.join(ELEC_DIR, "..", "09_Images", "generated"))
os.makedirs(IMG_GEN_DIR, exist_ok=True)


def build_schematic_svg() -> str:
    servos = [
        ("M1", "MG996R", "Waist (Xoay đế)", "D5", "90°", "#D97706", 355),
        ("M2", "MG996R", "Shoulder (Khớp vai)", "D6", "150°", "#0284C7", 470),
        ("M3", "MG996R", "Elbow (Khớp khuỷu)", "D7", "35°", "#16A34A", 585),
        ("M4", "SG90", "Wrist Roll (Xoay cổ tay)", "D8", "140°", "#7C3AED", 700),
        ("M5", "SG90", "Wrist Pitch (Gập cổ tay)", "D9", "85°", "#CA8A04", 815),
        ("M6", "SG90", "Gripper (Tay kẹp)", "D10", "80°", "#65A30D", 930),
    ]

    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1120" viewBox="0 0 1600 1120">',
        '<style>',
        '  text { font-family: "DejaVu Sans", Arial, sans-serif; fill: #0F172A; }',
        '  .title { font-size: 20px; font-weight: bold; }',
        '  .sub { font-size: 13px; fill: #334155; }',
        '  .box { fill: #FFFFFF; stroke: #0F172A; stroke-width: 2; }',
        '  .pin { font-size: 12px; font-weight: bold; }',
        '  .lbl { font-size: 12px; }',
        '  .small { font-size: 11px; fill: #475569; }',
        '  .warn { font-size: 12px; font-weight: bold; fill: #991B1B; }',
        '</style>',
        '<rect x="0" y="0" width="1600" height="1120" fill="#F8FAFC"/>',
        '<rect x="20" y="20" width="1560" height="1080" fill="#FFFFFF" stroke="#0F172A" stroke-width="2.5"/>',
        # Header banner
        '<rect x="20" y="20" width="1560" height="72" fill="#0F172A"/>',
        '<text x="45" y="52" class="title" style="fill:#FFFFFF">SƠ ĐỒ NGUYÊN LÝ MẠCH ĐIỆN — ARDUINO ROBOT ARM (5 DOF / 6 SERVO + HC-05)</text>',
        '<text x="45" y="76" class="sub" style="fill:#CBD5E1">Tái tạo trung thực từ thiết kế gốc Dejan (HowToMechatronics) · Điện áp động lực: 5.0V DC ngoài · Giao tiếp UART mềm: 38400 bps (8N1)</text>',
        # External 5V PSU block (top-left, x=50..340, y=125..275)
        '<rect x="50" y="125" width="290" height="150" rx="6" class="box" style="fill:#FFF7ED"/>',
        '<text x="66" y="152" class="pin" style="font-size:13.5px">PSU1: NGUỒN DC 5V NGOÀI</text>',
        '<text x="66" y="175" class="lbl">• Điện áp ra: 5.0 V DC ổn áp</text>',
        '<text x="66" y="196" class="lbl">• Bản gốc [A]: &gt;= 2 A tối thiểu</text>',
        '<text x="66" y="217" class="lbl" style="font-weight:bold;fill:#B45309">• Khuyến nghị tải thực [D]: 5 A – 6 A</text>',
        '<text x="66" y="239" class="small">J_PWR1: DC 5.5×2.1mm / Domino vít</text>',
        '<circle cx="340" cy="170" r="5" fill="#DC2626"/>',
        '<text x="292" y="174" class="pin" style="fill:#DC2626">+5V</text>',
        '<circle cx="340" cy="245" r="5" fill="#0F172A"/>',
        '<text x="290" y="249" class="pin">GND</text>',
        # Main +5V_SERVO rail & Common GND rail
        '<line x1="340" y1="170" x2="1500" y2="170" stroke="#DC2626" stroke-width="3.5"/>',
        '<text x="1485" y="156" text-anchor="end" class="pin" style="fill:#DC2626;font-size:13px">THANH NGUỒN ĐỘNG LỰC +5V_EXT (CẤP TRỰC TIẾP CHO 6 SERVO — KHÔNG QUA ỔN ÁP ARDUINO)</text>',
        '<line x1="340" y1="245" x2="375" y2="245" stroke="#0F172A" stroke-width="3"/>',
        '<line x1="375" y1="245" x2="375" y2="1040" stroke="#0F172A" stroke-width="3"/>',
        '<line x1="375" y1="1040" x2="1535" y2="1040" stroke="#0F172A" stroke-width="3.5"/>',
        '<text x="1485" y="1026" text-anchor="end" class="pin" style="font-size:13px">ĐƯỜNG MASS CHUNG (COMMON GND — NỐI CHUNG PSU1, 6 SERVO, ARDUINO UNO &amp; HC-05)</text>',
        # Ground earth symbol
        '<line x1="375" y1="1040" x2="375" y2="1060" stroke="#0F172A" stroke-width="2.5"/>',
        '<line x1="357" y1="1060" x2="393" y2="1060" stroke="#0F172A" stroke-width="2.5"/>',
        '<line x1="363" y1="1068" x2="387" y2="1068" stroke="#0F172A" stroke-width="2.5"/>',
        '<line x1="369" y1="1076" x2="381" y2="1076" stroke="#0F172A" stroke-width="2.5"/>',
        # Optional C_DEC1 capacitor dashed box (x=425..665, y=190..280)
        '<rect x="425" y="190" width="240" height="86" rx="5" fill="#FEFCE8" stroke="#CA8A04" stroke-width="1.8" stroke-dasharray="6,4"/>',
        '<text x="438" y="211" class="small" style="font-weight:bold;fill:#854D0E">C_DEC1 (Tùy chọn bổ sung [I])</text>',
        '<text x="438" y="229" class="small">Tụ hóa 1000–2200 µF / 16V Low-ESR</text>',
        '<text x="438" y="246" class="small">Bù sụt áp xung khởi động servo</text>',
        '<text x="438" y="263" class="small">(Không có trên sơ đồ gốc)</text>',
        '<line x1="690" y1="170" x2="690" y2="222" stroke="#DC2626" stroke-width="2" stroke-dasharray="4,3"/>',
        '<circle cx="690" cy="170" r="4" fill="#DC2626"/>',
        '<line x1="676" y1="222" x2="704" y2="222" stroke="#0F172A" stroke-width="2.5"/>',
        '<line x1="676" y1="232" x2="704" y2="232" stroke="#0F172A" stroke-width="2.5"/>',
        '<polyline points="690,232 690,295 375,295" fill="none" stroke="#0F172A" stroke-width="2" stroke-dasharray="4,3"/>',
        '<circle cx="375" cy="295" r="4" fill="#0F172A"/>',
        # Arduino UNO block (center, x=425..825, y=320..775)
        '<rect x="425" y="320" width="400" height="455" rx="8" fill="#EFF6FF" stroke="#1E3A8A" stroke-width="2.5"/>',
        '<rect x="425" y="320" width="400" height="44" rx="8" fill="#1E3A8A"/>',
        '<text x="445" y="348" class="pin" style="font-size:15.5px;fill:#FFFFFF">U1: ARDUINO UNO R3 (ATmega328P)</text>',
        '<text x="445" y="388" class="small">• Logic I/O: 5.0 V · Xung nhịp: 16 MHz</text>',
        '<text x="445" y="406" class="small">• Servo.h (Timer1 PWM 50Hz) + SoftwareSerial.h</text>',
        # Arduino power connection (left side of U1, y=450 and y=490)
        '<line x1="402" y1="170" x2="402" y2="450" stroke="#DC2626" stroke-width="2.5"/>',
        '<circle cx="402" cy="170" r="4.5" fill="#DC2626"/>',
        '<line x1="402" y1="450" x2="425" y2="450" stroke="#DC2626" stroke-width="2.5"/>',
        '<circle cx="425" cy="450" r="4" fill="#DC2626"/>',
        '<text x="438" y="454" class="pin" style="fill:#DC2626">5V (Từ +5V_EXT*)</text>',
        '<line x1="375" y1="490" x2="425" y2="490" stroke="#0F172A" stroke-width="2.5"/>',
        '<circle cx="375" cy="490" r="4.5" fill="#0F172A"/>',
        '<circle cx="425" cy="490" r="4" fill="#0F172A"/>',
        '<text x="438" y="494" class="pin">GND (Mass chung)</text>',
        # Arduino Bluetooth pins (left side bottom of U1, y=685 and y=735 — totally separate from right-side D5..D10!)
        '<circle cx="425" cy="685" r="4" fill="#1D4ED8"/>',
        '<text x="438" y="689" class="pin" style="fill:#1D4ED8">D3 (SoftSerial RX &lt;- 3.3V)</text>',
        '<circle cx="425" cy="735" r="4" fill="#047857"/>',
        '<text x="438" y="739" class="pin" style="fill:#047857">D4 (SoftSerial TX -&gt; 5.0V)</text>',
        # Power Safety Note Box cleanly placed BELOW Arduino UNO (x=425..825, y=795..895)
        '<rect x="425" y="795" width="400" height="96" rx="6" fill="#FEF2F2" stroke="#DC2626" stroke-width="1.6"/>',
        '<text x="440" y="817" class="warn">*QUY TẮC AN TOÀN NGUỒN BẮT BUỘC:</text>',
        '<text x="440" y="837" class="small" style="fill:#7F1D1D">1. Tuyệt đối KHÔNG lấy chân 5V Arduino cấp nguồn cho 6 servo.</text>',
        '<text x="440" y="856" class="small" style="fill:#7F1D1D">2. Ngắt nguồn ngoài +5V_EXT trước khi cắm cáp USB máy tính</text>',
        '<text x="440" y="875" class="small" style="fill:#7F1D1D">   nạp chương trình để tránh xung đột hai nguồn 5V song song.</text>',
        # Engineering Title Block cleanly placed BELOW Safety Box (x=425..825, y=910..1005)
        '<rect x="425" y="910" width="400" height="92" rx="5" fill="#F1F5F9" stroke="#0F172A" stroke-width="1.6"/>',
        '<text x="440" y="932" class="pin">KHUNG TÊN BẢN VẼ KỸ THUẬT (TITLE BLOCK)</text>',
        '<text x="440" y="952" class="small">Dự án: Arduino-Robot-Arm (Tái tạo thiết kế HowToMechatronics)</text>',
        '<text x="440" y="971" class="small">Tài liệu: Sơ đồ nguyên lý mạch điện (Schematic Diagram) · Rev 1.0</text>',
        '<text x="440" y="990" class="small">Ngày: 2026-12-23 · Kiểm định chất lượng: PHASE 6</text>',
        # HC-05 Bluetooth block (bottom-left, x=50..265, y=625..925) + Voltage Divider R1=1k, R2=2k
        '<rect x="50" y="625" width="215" height="295" rx="8" fill="#ECFDF5" stroke="#065F46" stroke-width="2.5"/>',
        '<rect x="50" y="625" width="215" height="38" rx="8" fill="#065F46"/>',
        '<text x="66" y="650" class="pin" style="font-size:15px;fill:#FFFFFF">BT1: MODULE HC-05</text>',
        '<text x="64" y="684" class="small">UART: 38400 bps, 8N1</text>',
        '<text x="64" y="702" class="small">Chân I/O: 3.3V (Cấm cấp 5V!)</text>',
        '<text x="64" y="720" class="small">Chân STATE / EN: Để hở</text>',
        '<text x="176" y="758" class="pin" style="fill:#1D4ED8">TXD (3.3V)</text>',
        '<circle cx="265" cy="754" r="4" fill="#1D4ED8"/>',
        '<text x="176" y="802" class="pin" style="fill:#047857">RXD (3.3V)</text>',
        '<circle cx="265" cy="798" r="4" fill="#047857"/>',
        '<text x="182" y="848" class="pin" style="fill:#DC2626">VCC (5V)</text>',
        '<circle cx="265" cy="844" r="4" fill="#DC2626"/>',
        '<text x="212" y="892" class="pin">GND</text>',
        '<circle cx="265" cy="888" r="4" fill="#0F172A"/>',
        # Wire HC-05 TXD (265,754) -> Arduino D3 (425,685)
        '<polyline points="265,754 295,754 295,685 425,685" fill="none" stroke="#1D4ED8" stroke-width="2.5"/>',
        '<text x="282" y="676" class="small" style="fill:#1D4ED8;font-weight:bold">TXD -&gt; D3</text>',
        # Wire Arduino D4 (425,735) -> R1 (1k) -> node (305,798) -> HC-05 RXD (265,798)
        '<polyline points="425,735 395,735 395,798 382,798" fill="none" stroke="#047857" stroke-width="2.5"/>',
        '<rect x="324" y="788" width="58" height="20" fill="#FEF3C7" stroke="#0F172A" stroke-width="2"/>',
        '<text x="330" y="802" class="pin" style="font-size:11px">R1 1kΩ</text>',
        '<line x1="265" y1="798" x2="324" y2="798" stroke="#047857" stroke-width="2.5"/>',
        '<circle cx="305" cy="798" r="4" fill="#047857"/>',
        '<text x="270" y="788" class="small" style="fill:#047857;font-weight:bold">3.33V</text>',
        # R2 2k vertical from (305,798) down to GND at y=960
        '<line x1="305" y1="798" x2="305" y2="838" stroke="#047857" stroke-width="2.2"/>',
        '<rect x="294" y="838" width="22" height="58" fill="#FEF3C7" stroke="#0F172A" stroke-width="2"/>',
        '<text x="321" y="865" class="pin" style="font-size:11px">R2 2kΩ</text>',
        '<polyline points="305,896 305,960 375,960" fill="none" stroke="#0F172A" stroke-width="2.2"/>',
        '<circle cx="375" cy="960" r="4.5" fill="#0F172A"/>',
        # HC-05 VCC & GND wires
        '<polyline points="265,844 282,844 282,450 402,450" fill="none" stroke="#DC2626" stroke-width="2"/>',
        '<circle cx="402" cy="450" r="4" fill="#DC2626"/>',
        '<polyline points="265,888 282,888 282,995 375,995" fill="none" stroke="#0F172A" stroke-width="2"/>',
        '<circle cx="375" cy="995" r="4.5" fill="#0F172A"/>',
    ]

    # 6 Servos column on right (x=1045..1465) and PWM lines from Arduino right edge (x=825)
    for idx, (ref, model, joint_desc, pin_name, init_deg, sig_color, y_center) in enumerate(servos):
        ard_y = 435 + idx * 45
        lines.append(f'<circle cx="825" cy="{ard_y}" r="4.5" fill="{sig_color}"/>')
        lines.append(
            f'<text x="812" y="{ard_y + 4}" text-anchor="end" class="pin" style="fill:{sig_color}">{pin_name} (PWM) — {ref}</text>'
        )
        mid_x = 865 + idx * 25
        lines.append(
            f'<polyline points="825,{ard_y} {mid_x},{ard_y} {mid_x},{y_center} 1045,{y_center}" '
            f'fill="none" stroke="{sig_color}" stroke-width="2.6"/>'
        )

        box_fill = "#FFFBEB" if model == "MG996R" else "#F0F9FF"
        badge_fill = "#B45309" if model == "MG996R" else "#0369A1"
        lines.extend([
            f'<rect x="1045" y="{y_center - 38}" width="420" height="80" rx="6" fill="{box_fill}" stroke="#0F172A" stroke-width="2"/>',
            f'<rect x="1362" y="{y_center - 30}" width="90" height="24" rx="4" fill="{badge_fill}"/>',
            f'<text x="1407" y="{y_center - 13}" text-anchor="middle" class="pin" style="fill:#FFFFFF;font-size:11.5px">{model}</text>',
            f'<text x="1110" y="{y_center - 13}" class="pin" style="font-size:13.5px">{ref}: {joint_desc}</text>',
            f'<text x="1110" y="{y_center + 8}" class="small">Tín hiệu: Arduino {pin_name} · Góc khởi tạo: {init_deg}</text>',
            f'<text x="1110" y="{y_center + 26}" class="small">Nguồn: +5V_EXT · {"I_stall ≈ 2.1A @ 5V" if model == "MG996R" else "I_stall ≈ 0.65A @ 5V"}</text>',
            f'<circle cx="1045" cy="{y_center}" r="4.5" fill="{sig_color}"/>',
            f'<text x="1056" y="{y_center + 4}" class="pin" style="fill:{sig_color}">SIG</text>',
            f'<line x1="1465" y1="{y_center - 14}" x2="1500" y2="{y_center - 14}" stroke="#DC2626" stroke-width="2.3"/>',
            f'<circle cx="1500" cy="{y_center - 14}" r="4" fill="#DC2626"/>',
            f'<line x1="1465" y1="{y_center + 18}" x2="1535" y2="{y_center + 18}" stroke="#0F172A" stroke-width="2.3"/>',
            f'<circle cx="1535" cy="{y_center + 18}" r="4" fill="#0F172A"/>',
        ])

    lines.extend([
        '<line x1="1500" y1="170" x2="1500" y2="916" stroke="#DC2626" stroke-width="3.5"/>',
        '<circle cx="1500" cy="170" r="5" fill="#DC2626"/>',
        '<line x1="1535" y1="373" x2="1535" y2="1040" stroke="#0F172A" stroke-width="3.5"/>',
        '<circle cx="1535" cy="1040" r="5" fill="#0F172A"/>',
        '</svg>',
    ])
    return "\n".join(lines)


def build_wiring_svg() -> str:
    cards = [
        ("M1: Waist", "MG996R", "D5", "#EA580C", 110),
        ("M2: Shoulder", "MG996R", "D6", "#0284C7", 355),
        ("M3: Elbow", "MG996R", "D7", "#16A34A", 600),
        ("M4: Wrist Roll", "SG90", "D8", "#7C3AED", 845),
        ("M5: Wrist Pitch", "SG90", "D9", "#CA8A04", 1090),
        ("M6: Gripper", "SG90", "D10", "#65A30D", 1335),
    ]

    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1060" viewBox="0 0 1600 1060">',
        '<style>',
        '  text { font-family: "DejaVu Sans", Arial, sans-serif; fill: #0F172A; }',
        '  .title { font-size: 20px; font-weight: bold; }',
        '  .sub { font-size: 13px; fill: #CBD5E1; }',
        '  .pin { font-size: 12px; font-weight: bold; }',
        '  .small { font-size: 11px; fill: #334155; }',
        '</style>',
        '<rect x="0" y="0" width="1600" height="1060" fill="#F8FAFC"/>',
        '<rect x="20" y="20" width="1560" height="1020" fill="#FFFFFF" stroke="#0F172A" stroke-width="2.5"/>',
        '<rect x="20" y="20" width="1560" height="70" fill="#1E293B"/>',
        '<text x="45" y="50" class="title" style="fill:#FFFFFF">SƠ ĐỒ ĐẤU NỐI DÂY THỰC TẾ (WIRING DIAGRAM) — ARDUINO UNO, HC-05 &amp; 6 SERVO</text>',
        '<text x="45" y="74" class="sub">Quy ước màu dây Servo JR/TowerPro: Đỏ = +5V ngoài · Nâu/Đen = GND chung · Cam/Vàng = Tín hiệu PWM (D5..D10)</text>',
    ]

    for title, model, pin_name, sig_color, x0 in cards:
        is_mg = model == "MG996R"
        body_fill = "#1E293B" if is_mg else "#0284C7"
        lines.extend([
            f'<rect x="{x0}" y="125" width="185" height="125" rx="10" fill="{body_fill}" stroke="#0F172A" stroke-width="2"/>',
            f'<circle cx="{x0 + 42}" cy="162" r="20" fill="#E2E8F0" stroke="#475569" stroke-width="2"/>',
            f'<circle cx="{x0 + 42}" cy="162" r="5" fill="#334155"/>',
            f'<text x="{x0 + 72}" y="156" class="pin" style="fill:#FFFFFF;font-size:13px">{title}</text>',
            f'<text x="{x0 + 72}" y="177" class="pin" style="fill:#FACC15;font-size:12px">{model}</text>',
            f'<text x="{x0 + 16}" y="206" class="small" style="fill:#E2E8F0">Chân điều khiển: {pin_name}</text>',
            f'<text x="{x0 + 16}" y="225" class="small" style="fill:#CBD5E1">3 dây: GND | +5V | SIG</text>',
        ])
        gx, vx, sx = x0 + 55, x0 + 95, x0 + 135
        lines.append(f'<line x1="{vx}" y1="250" x2="{vx}" y2="315" stroke="#DC2626" stroke-width="3"/>')
        lines.append(f'<circle cx="{vx}" cy="315" r="4.5" fill="#DC2626"/>')
        lines.append(f'<line x1="{gx}" y1="250" x2="{gx}" y2="350" stroke="#0F172A" stroke-width="3"/>')
        lines.append(f'<circle cx="{gx}" cy="350" r="4.5" fill="#0F172A"/>')

    lines.extend([
        '<rect x="70" y="295" width="1495" height="76" rx="6" fill="#F1F5F9" stroke="#94A3B8" stroke-width="1.5"/>',
        '<line x1="85" y1="315" x2="1542" y2="315" stroke="#DC2626" stroke-width="4"/>',
        '<text x="1520" y="309" text-anchor="end" class="pin" style="fill:#DC2626">THANH PHÂN PHỐI +5V NGOÀI (SERVO +5V BUS)</text>',
        '<line x1="85" y1="350" x2="1556" y2="350" stroke="#0F172A" stroke-width="4"/>',
        '<text x="1520" y="366" text-anchor="end" class="pin">THANH PHÂN PHỐI GND CHUNG (STAR-GROUND BUS)</text>',
        # External 5V Power Supply block on bottom-left (x=55..390, y=535..770)
        '<rect x="55" y="535" width="335" height="235" rx="10" fill="#FFF7ED" stroke="#9A3412" stroke-width="2.5"/>',
        '<rect x="55" y="535" width="335" height="40" rx="10" fill="#9A3412"/>',
        '<text x="72" y="560" class="pin" style="fill:#FFFFFF;font-size:13.5px">NGUỒN NGOÀI 5V DC (EXTERNAL PSU)</text>',
        '<text x="75" y="600" class="pin">• Điện áp: 5.0V DC ổn áp</text>',
        '<text x="75" y="622" class="small">• Bản gốc tác giả: 5V &gt;= 2A</text>',
        '<text x="75" y="642" class="pin" style="fill:#B45309">• Khuyến nghị vận hành bền: 5V 5A–6A</text>',
        '<text x="75" y="666" class="small">• Giắc DC 5.5×2.1mm / Domino vặn vít</text>',
        '<text x="75" y="690" class="small" style="fill:#991B1B;font-weight:bold">• CẤM cấp 6 servo từ ổn áp 5V Arduino!</text>',
        # Non-crossing feed wires up to bus bars (GND at x=85, +5V at x=115, labels cleanly to the right at x=128)
        '<polyline points="85,535 85,350" fill="none" stroke="#0F172A" stroke-width="5"/>',
        '<circle cx="85" cy="350" r="6" fill="#0F172A"/>',
        '<polyline points="115,535 115,315" fill="none" stroke="#DC2626" stroke-width="5"/>',
        '<circle cx="115" cy="315" r="6" fill="#DC2626"/>',
        '<text x="130" y="445" class="pin" style="fill:#DC2626">+5V_EXT (Dây 18–20 AWG)</text>',
        '<text x="130" y="472" class="pin">GND_EXT (Dây 18–20 AWG)</text>',
        # Arduino UNO Board illustration in center (x=470..940, y=540..890)
        '<rect x="470" y="540" width="470" height="350" rx="12" fill="#0369A1" stroke="#0F172A" stroke-width="2.5"/>',
        '<rect x="442" y="605" width="42" height="68" rx="4" fill="#CBD5E1" stroke="#334155" stroke-width="2"/>',
        '<text x="447" y="644" class="small" style="font-weight:bold">USB</text>',
        '<rect x="448" y="795" width="45" height="52" rx="4" fill="#1E293B" stroke="#0F172A" stroke-width="2"/>',
        '<text x="515" y="715" class="title" style="fill:#FFFFFF;font-size:24px">ARDUINO UNO R3</text>',
        '<text x="515" y="742" class="small" style="fill:#E0F2FE">Rút nguồn +5V_EXT trước khi cắm USB nạp chương trình!</text>',
        '<rect x="535" y="552" width="385" height="28" fill="#0F172A"/>',
        '<rect x="585" y="850" width="190" height="28" fill="#0F172A"/>',
    ])

    pin_x_map = {"D10": 565, "D9": 610, "D8": 655, "D7": 700, "D6": 745, "D5": 790, "D4": 845, "D3": 890}
    for pname, px in pin_x_map.items():
        lines.append(f'<circle cx="{px}" cy="566" r="4.5" fill="#F8FAFC"/>')
        lines.append(f'<text x="{px}" y="596" text-anchor="middle" class="pin" style="fill:#FFFFFF">{pname}</text>')

    for idx, (title, model, pin_name, sig_color, x0) in enumerate(cards):
        sx = x0 + 135
        tx = pin_x_map[pin_name]
        lane_y = 395 + idx * 21
        lines.append(
            f'<polyline points="{sx},250 {sx},{lane_y} {tx},{lane_y} {tx},566" '
            f'fill="none" stroke="{sig_color}" stroke-width="2.8"/>'
        )
        lines.append(f'<circle cx="{tx}" cy="566" r="4" fill="{sig_color}"/>')

    lines.extend([
        '<circle cx="640" cy="864" r="4.5" fill="#DC2626"/>',
        '<text x="640" y="842" text-anchor="middle" class="pin" style="fill:#FCA5A5">5V</text>',
        '<circle cx="685" cy="864" r="4.5" fill="#94A3B8"/>',
        '<text x="685" y="842" text-anchor="middle" class="pin" style="fill:#FFFFFF">GND</text>',
        '<polyline points="640,864 640,945 412,945 412,315" fill="none" stroke="#DC2626" stroke-width="2.8"/>',
        '<circle cx="412" cy="315" r="5" fill="#DC2626"/>',
        '<polyline points="685,864 685,975 436,975 436,350" fill="none" stroke="#0F172A" stroke-width="3"/>',
        '<circle cx="436" cy="350" r="5" fill="#0F172A"/>',
        '<text x="452" y="938" class="small" style="fill:#DC2626;font-weight:bold">Cấp 5V cho UNO theo sơ đồ gốc (ngắt dây này khi cắm USB)</text>',
        '<text x="452" y="968" class="small" style="font-weight:bold">Dây GND chung bắt buộc nối giữa UNO và thanh GND Servo</text>',
        # HC-05 Module & R1/R2 Voltage Divider card on bottom-right (x=1060..1525, y=540..960)
        '<rect x="1060" y="540" width="465" height="420" rx="10" fill="#F0FDF4" stroke="#166534" stroke-width="2.5"/>',
        '<rect x="1060" y="540" width="465" height="40" rx="10" fill="#166534"/>',
        '<text x="1080" y="566" class="pin" style="fill:#FFFFFF;font-size:14.5px">KHỐI BLUETOOTH HC-05 &amp; CẦU CHIA ÁP 1kΩ / 2kΩ</text>',
        '<rect x="1295" y="605" width="205" height="230" rx="8" fill="#065F46" stroke="#0F172A" stroke-width="2"/>',
        '<text x="1322" y="638" class="pin" style="fill:#FFFFFF;font-size:16px">HC-05 MODULE</text>',
        '<text x="1322" y="660" class="small" style="fill:#A7F3D0">Baud: 38400 bps (8N1)</text>',
        '<text x="1312" y="690" class="small" style="fill:#CBD5E1">STATE / EN (Không nối)</text>',
        '<circle cx="1295" cy="720" r="4.5" fill="#10B981"/><text x="1312" y="724" class="pin" style="fill:#FFFFFF">RXD (Logic 3.3V!)</text>',
        '<circle cx="1295" cy="755" r="4.5" fill="#3B82F6"/><text x="1312" y="759" class="pin" style="fill:#FFFFFF">TXD (Logic 3.3V)</text>',
        '<circle cx="1295" cy="790" r="4.5" fill="#0F172A"/><text x="1312" y="794" class="pin" style="fill:#FFFFFF">GND (Mass chung)</text>',
        '<circle cx="1295" cy="820" r="4.5" fill="#EF4444"/><text x="1312" y="824" class="pin" style="fill:#FFFFFF">VCC (3.6V – 6.0V)</text>',
        '<polyline points="890,566 890,525 1025,525 1025,755 1295,755" fill="none" stroke="#2563EB" stroke-width="2.8"/>',
        '<text x="1078" y="748" class="pin" style="fill:#1D4ED8">D3 (RX) &lt;— HC-05 TXD</text>',
        '<polyline points="845,566 845,505 1042,505 1042,720 1122,720" fill="none" stroke="#059669" stroke-width="2.8"/>',
        '<rect x="1122" y="709" width="74" height="22" rx="3" fill="#FEF08A" stroke="#0F172A" stroke-width="2"/>',
        '<text x="1131" y="724" class="pin">R1 = 1kΩ</text>',
        '<line x1="1196" y1="720" x2="1295" y2="720" stroke="#059669" stroke-width="2.8"/>',
        '<circle cx="1238" cy="720" r="4.5" fill="#059669"/>',
        '<text x="1078" y="698" class="pin" style="fill:#047857">D4 (TX 5V) -&gt; 3.33V -&gt; RXD</text>',
        '<line x1="1238" y1="720" x2="1238" y2="775" stroke="#059669" stroke-width="2.5"/>',
        '<rect x="1226" y="775" width="24" height="68" rx="3" fill="#FEF08A" stroke="#0F172A" stroke-width="2"/>',
        '<text x="1156" y="814" class="pin">R2 = 2kΩ</text>',
        '<line x1="1238" y1="843" x2="1238" y2="882" stroke="#0F172A" stroke-width="2.5"/>',
        # Route HC-05 GND & VCC outside the card on the right (x=1556 & x=1542) so text inside card stays spotless!
        '<polyline points="1295,790 1272,790 1272,882 1238,882" fill="none" stroke="#0F172A" stroke-width="2.5"/>',
        '<circle cx="1272" cy="882" r="4" fill="#0F172A"/>',
        '<polyline points="1272,882 1556,882 1556,350" fill="none" stroke="#0F172A" stroke-width="2.8"/>',
        '<circle cx="1556" cy="350" r="5" fill="#0F172A"/>',
        '<polyline points="1295,820 1284,820 1284,908 1542,908 1542,315" fill="none" stroke="#DC2626" stroke-width="2.5"/>',
        '<circle cx="1542" cy="315" r="5" fill="#DC2626"/>',
        '<text x="1078" y="942" class="small">Chia áp: V_RXD = 5.0V × 2kΩ / (1kΩ + 2kΩ) = 3.33V (An toàn cho HC-05)</text>',
        '</svg>',
    ])
    return "\n".join(lines)


def render_svg(svg_text: str, base_name: str):
    svg_path = os.path.join(ELEC_DIR, f"{base_name}.svg")
    pdf_path = os.path.join(ELEC_DIR, f"{base_name}.pdf")
    png_path = os.path.join(IMG_GEN_DIR, f"{base_name}.png")

    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg_text)

    subprocess.run(["rsvg-convert", "-f", "pdf", "-o", pdf_path, svg_path], check=True)
    subprocess.run(["rsvg-convert", "-f", "png", "-w", "1600", "-o", png_path, svg_path], check=True)
    print(f"Rendered {base_name}: SVG={os.path.getsize(svg_path)}B, PDF={os.path.getsize(pdf_path)}B, PNG={os.path.getsize(png_path)}B")


if __name__ == "__main__":
    render_svg(build_schematic_svg(), "Schematic_Diagram")
    render_svg(build_wiring_svg(), "Wiring_Diagram")
