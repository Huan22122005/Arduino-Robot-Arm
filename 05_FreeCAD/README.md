# 05_FreeCAD – Mô hình CAD tham số (PHASE 4)

## Trạng thái hiện tại: `BLOCKED` (chờ dữ liệu CAD/STL gốc)

Theo nguyên tắc **faithful reproduction** của dự án:
- **Không** phỏng đoán kích thước hình học từ ảnh chụp hay tự bịa thông số cơ khí.
- Mô hình tham số FreeCAD (`.FCStd`) bằng `Sketch`, `Pad`, `Pocket`, `Fillet`, `Chamfer` + lắp ráp tổng thể sẽ được thực hiện ngay khi có gói tệp gốc của tác giả (`Robotic Arm 3D Model.STEP` và/hoặc 10 tệp STL gốc) tại [`../07_3D_Models/Original_Source/`](../07_3D_Models/Original_Source/).

## Phân cụm cơ khí đã xác định từ ảnh gốc & danh sách tệp
1. **Cụm đế & trục xoay đế (Axis 1 – Waist):** `Base`, `Waist` + 1× MG996R.
2. **Cụm vai & cánh tay trên (Axis 2 – Shoulder):** `Arm 01` + 1× MG996R + dây chun trợ lực.
3. **Cụm khuỷu & cẳng tay (Axis 3 – Elbow & Axis 4 – Wrist Roll):** `Arm 02 v3` + 1× MG996R (Elbow) + 1× SG90 (Wrist Roll).
4. **Cụm cổ tay gập (Axis 5 – Wrist Pitch):** `Arm 03` + 1× SG90 (Wrist Pitch).
5. **Cụm cơ cấu kẹp song song (Gripper):** `Gripper base` (×1), `gear1` (×1), `gear2` (×1), `grip link 1` (×4), `Gripper 1` (×2) + 1× SG90 + bulông/đai ốc M4.
