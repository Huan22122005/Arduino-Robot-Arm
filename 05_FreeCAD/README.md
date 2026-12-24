# 05_FreeCAD – Mô hình CAD Tham số (PHASE 4 — Cấu hình 4 DOF / 5 Servo)

## Trạng thái hiện tại: `BLOCKED` (chờ dữ liệu CAD/STL 4 DOF từ người dùng)

Theo nguyên tắc kỹ thuật của dự án:
- **Không** phỏng đoán kích thước hình học từ ảnh chụp hay tự bịa thông số cơ khí.
- Mô hình tham số FreeCAD (`.FCStd`) bằng `Sketch`, `Pad`, `Pocket`, `Fillet`, `Chamfer` + lắp ráp tổng thể **4 DOF / 5 Servo (`3 × MG996R + 2 × SG90`)** sẽ được thực hiện ngay khi có gói tệp CAD/STL gốc đặt tại [`../07_3D_Models/Original_Source/`](../07_3D_Models/Original_Source/).

## Phân cụm Cơ khí Chuẩn (4 DOF + 1 Gripper = 5 Servo)
1. **Cụm đế & trục xoay đế (DOF 1 – Waist):** `Base`, `Waist` + 1× `MG996R` (`D5`).
2. **Cụm vai & cánh tay trên (DOF 2 – Shoulder):** `Arm 01` + 1× `MG996R` (`D6`) + dây chun trợ lực.
3. **Cụm khuỷu, cẳng tay & cổ tay đơn (DOF 3 – Elbow & DOF 4 – Wrist):** `Arm 02` (4-DOF Forearm/Wrist) + 1× `MG996R` (`D7` – Elbow) + 1× `SG90` (`D8` – Wrist).
4. **Cụm cơ cấu kẹp song song (Gripper):** `Gripper base` (×1), `gear1` (×1), `gear2` (×1), `grip link 1` (×4), `Gripper 1` (×2) + 1× `SG90` (`D9` – Gripper) + bulông/đai ốc M4 (hoặc M3).
