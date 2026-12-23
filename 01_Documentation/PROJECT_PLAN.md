# PROJECT PLAN – Kế hoạch thực hiện chi tiết

Nguyên tắc: **faithful reproduction** – không cải tiến/thay thế thiết kế gốc. Mỗi phase kết thúc bằng:
kiểm tra → cập nhật [VALIDATION_REPORT](../10_Validation/VALIDATION_REPORT.md) → ghi vấn đề tồn đọng → commit.

```mermaid
flowchart LR
  P1["PHASE 1 Research"] --> P2["PHASE 2 Vietnamese Docs"]
  P1 --> P3["PHASE 3 Arduino Code"]
  P1 --> P6["PHASE 6 Electrical and BOM"]
  U1["User supplies STL/STEP"] --> P4["PHASE 4 FreeCAD"]
  P4 --> P5["PHASE 5 2D Drawings and 3D Print"]
  U2["User supplies .aia"] --> APP["03_Android_App complete"]
  P2 --> P7["PHASE 7 Validation and GitHub"]
  P3 --> P7
  P5 --> P7
  P6 --> P7
  APP --> P7
```

## PHASE 1 – Research and Resource Collection ✅ (phase hiện tại)
- Thu thập bài viết, 14 ảnh, code gốc; kiểm kê tài nguyên bị khóa.
- Phân tích khả năng tái tạo, phân loại dữ liệu, mâu thuẫn, lỗi code sơ bộ.
- Tạo repo private + khung thư mục + báo cáo kiểm định ban đầu.

## PHASE 2 – Vietnamese Documentation
Đầu ra (`01_Documentation/`), mỗi chương một file, giữ nguyên thứ tự gốc:
`01_Tong_quan.md`, `02_Mo_hinh_3D.md`, `03_In_3D.md`, `04_Lap_rap.md`, `05_So_do_mach.md`, `06_Ma_nguon_Arduino.md`, `07_Ung_dung_Android.md`.
- Phần dịch đặt trong khối **"BẢN DỊCH"**; phần giải thích thêm đặt trong khối **"GHI CHÚ KỸ THUẬT (không thuộc bản gốc)"**.
- Giữ nguyên tên hàm/biến/thư viện, tên linh kiện tiếng Anh (+ tên Việt), chú thích ảnh, liên kết gốc.
- Kiểm tra: script đối chiếu số đoạn/số ảnh/số khối code giữa bản gốc và bản dịch.

## PHASE 3 – Arduino Code
- `Original_Code/` – đã có, không sửa (khóa bằng SHA‑256 trong CI/script).
- `Documented_Code/` – cùng hành vi, chú thích tiếng Việt, tách module (`.h/.cpp`) chỉ khi chứng minh được **tương đương hành vi**.
- Kiểm tra tương đương: biên dịch UNO/Mega + **mô phỏng host** (stub `Servo`/`SoftwareSerial` trên PC) phát lại cùng chuỗi lệnh Bluetooth cho cả hai bản và so sánh trace `write()`/`delay()`.
- `Fixed_Code/` (tùy chọn, tách biệt) – sửa K2–K6 theo [phân tích](00_Source_Research/REPRODUCIBILITY_ANALYSIS.md#5-phát-hiện-kỹ-thuật-sơ-bộ-trên-code-gốc-chi-tiết-hóa-ở-phase-3), ghi CHANGELOG.
- Tài liệu: giao thức Bluetooth, hướng dẫn biên dịch/nạp (Arduino IDE & arduino‑cli), cấu hình HC‑05 bằng lệnh AT.

## PHASE 4 – FreeCAD Modeling *(cần file gốc)*
- Công cụ: FreeCAD 26.3 (AppImage, chạy headless `freecadcmd` + macro Python).
- Import STEP/STL gốc → phân cụm (Base, Waist, Arm 01–03, Gripper) → dựng tham số (Sketch/Pad/Pocket/Fillet/Chamfer) qua macro tái lập được.
- So khớp với STEP/STL gốc: sai lệch thể tích & Hausdorff distance, báo cáo trong `10_Validation/`.
- Lắp ráp (Assembly workbench), mô hình servo MG996R/SG90 theo **datasheet** (nhãn [D]), kiểm tra giao thoa.
- Xuất `.FCStd`, `.step`, `.stl`, `.3mf`.

## PHASE 5 – 2D Drawings and 3D Printing *(cần PHASE 4)*
- TechDraw từ mô hình thật: 3 hình chiếu, mặt cắt, kích thước tổng, lỗ, khoảng cách tâm, chiều dày, vị trí vít; bản vẽ cụm + hình tháo rời + balloon + BOM. Xuất PDF + DXF.
- STL/3MF từng chi tiết (mm, 1:1), kiểm tra manifold/watertight bằng `trimesh`/`admesh`, kích thước bounding box so với STEP.
- Hướng dẫn in theo nhóm chi tiết (ghi rõ **đề xuất**).

## PHASE 6 – Electrical Documentation and BOM
- `BOM.csv` + `BOM.xlsx` (tên, mã, SL, thông số, chức năng, vị trí, datasheet, ghi chú mua).
- Sơ đồ đấu nối vẽ lại dạng vector (SVG/PDF) theo đúng sơ đồ gốc; bảng chân.
- Tính toán ngân sách dòng nguồn từ datasheet MG996R/SG90 (stall/no‑load) + kịch bản tải; đánh giá nhận định "≥ 2 A" của tác giả; ghi rõ phần cần đo [M].

## PHASE 7 – Validation and GitHub Completion
- Hoàn thiện `VALIDATION_REPORT.md` (VERIFIED/PARTIAL/BLOCKED/NOT_STARTED cho từng hạng mục).
- Kiểm tra liên kết README (script), cấu trúc repo, không file trùng.
- README đầy đủ; giữ Private cho đến khi người dùng quyết định (cần xem lại bản quyền trước khi Public).

## Phụ thuộc từ phía người dùng

| ID | Cần | Mở khóa |
|---|---|---|
| U‑1 | Gói STL + STEP gốc (Cults3D) | PHASE 4, 5; một phần BOM & lắp ráp |
| U‑2 | MIT App Inventor project `.aia` (+ `.apk`) | `03_Android_App`, min/max slider |
| U‑3 | Quyết định giấy phép cho nội dung tự viết của repo | LICENSE |
| U‑4 | (Tùy chọn) Phần cứng thật để đo [M] | Chuyển PARTIAL → VERIFIED cho phần điện/code |
