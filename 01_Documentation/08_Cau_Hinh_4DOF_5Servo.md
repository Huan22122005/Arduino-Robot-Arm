# Phụ lục Kỹ thuật: Cấu hình Chuẩn của Repository — Phiên bản 4 DOF, 5 Servo (`3 × MG996R + 2 × SG90`)

- **Điều hướng:** [← Chương 7 – Ứng dụng Android & Mã nguồn gốc](07_Ung_Dung_Android_Va_Ma_Nguon_Hoan_Chinh.md) · [Mục lục Tài liệu](README.md)

---

## 1. Mục đích & Quan hệ với Bài viết Gốc HowToMechatronics

Trong bài viết gốc trên trang chủ HowToMechatronics ([Chương 1](01_Tong_Quan.md) → [Chương 7](07_Ung_Dung_Android_Va_Ma_Nguon_Hoan_Chinh.md)), tác giả Dejan trình bày cấu hình đầy đủ gồm 2 khớp cổ tay (tổng 5 DOF + 1 Gripper = 6 servo), trong khi mô tả tóm tắt trên trang lưu trữ mô hình 3D Cults3D của tác giả cũng đề cập cấu hình rút gọn **"three MG996R and two SG90 servo motors"** (tổng **5 động cơ servo**).

Theo yêu cầu cấu hình mục tiêu của dự án này, **repository `Arduino-Robot-Arm` lấy phiên bản `4 DOF, 5 Servo (3 × MG996R + 2 × SG90)` làm cấu hình chuẩn** cho toàn bộ:
- Mã nguồn triển khai [`02_Arduino/Documented_Code/`](../02_Arduino/Documented_Code/)
- Danh mục linh kiện [`04_Electronics/BOM.xlsx`](../04_Electronics/BOM.xlsx) & [`BOM.csv`](../04_Electronics/BOM.csv)
- Sơ đồ nguyên lý & Sơ đồ đấu nối [`04_Electronics/Schematic_Diagram.pdf`](../04_Electronics/Schematic_Diagram.pdf) & [`Wiring_Diagram.pdf`](../04_Electronics/Wiring_Diagram.pdf)
- Phân tích công suất nguồn 5V [`04_Electronics/POWER_SUPPLY_ANALYSIS.md`](../04_Electronics/POWER_SUPPLY_ANALYSIS.md)

Đồng thời, để tuân thủ nghiêm ngặt tính trung thực tư liệu (**Faithful Reproduction**):
- Toàn bộ nội dung **`PHẦN I — BẢN DỊCH SÁT NGHĨA TỪ NGUỒN GỐC`** tại các Chương 1–7 và tệp [`02_Arduino/Original_Code/`](../02_Arduino/Original_Code/) vẫn được **giữ nguyên bản 100%** theo bài viết gốc (6 servo) để phục vụ đối chiếu học thuật.

---

## 2. Phân biệt Chính xác 4 Bậc tự do (4 DOF) và 5 Động cơ Servo

> [!IMPORTANT]
> **Không nhầm lẫn 4 DOF với 5 servo:** Hệ thống có **4 khớp định vị/định hướng không gian (4 DOF)** cộng với **1 cơ cấu chấp hành đóng/mở tay kẹp (Gripper)** = **tổng cộng 5 động cơ servo**.

| Thứ tự servo | Mã trên sơ đồ | Loại động cơ | Chức năng khớp cơ khí | Tính vào DOF? | Chân Arduino | Tiền tố lệnh BT | Góc khởi tạo | Độ trễ tay (ms/độ) |
|---:|---|---|---|---|---|---|---|---|
| **Servo 1** | `M1` (`servo01`) | **`MG996R`** | **Trục 1 – Waist** (Xoay đế quanh trục đứng) | **DOF 1** | **`D5`** | `s1<góc>` | `90°` | `20 ms` |
| **Servo 2** | `M2` (`servo02`) | **`MG996R`** | **Trục 2 – Shoulder** (Nâng/hạ cánh tay trên, có dây chun trợ lực) | **DOF 2** | **`D6`** | `s2<góc>` | `150°` | `50 ms` |
| **Servo 3** | `M3` (`servo03`) | **`MG996R`** | **Trục 3 – Elbow** (Gập/duỗi cẳng tay) | **DOF 3** | **`D7`** | `s3<góc>` | `35°` | `30 ms` |
| **Servo 4** | `M4` (`servo04`) | **`SG90`** | **Trục 4 – Wrist** (Khớp cổ tay đơn: *Wrist Pitch* gập cổ tay hoặc *Wrist Roll* xoay cổ tay tùy gá CAD 4 DOF) | **DOF 4** | **`D8`** | `s4<góc>` | `85°` *(mặc định Pitch; đổi `140°` nếu lắp Roll)* | `30 ms` |
| **Servo 5** | `M5` (`servo05`) | **`SG90`** | **Cơ cấu chấp hành cuối – Gripper** (Bánh răng + bình hành 4 khâu đóng/mở 2 ngón kẹp) | Không *(End-Effector)* | **`D9`** | `s5<góc>` *(tùy chọn nhận cả `s6`)* | `80°` | `30 ms` |

*(Chân `D10` được giải phóng hoàn toàn không kết nối servo trong cấu hình 4 DOF / 5 servo).*

---

## 3. So sánh Khác biệt Kỹ thuật giữa Bản Gốc Bài viết (5 DOF / 6 Servo) và Bản Chuẩn Repo (4 DOF / 5 Servo)

| Hạng mục | Bản trong bài viết gốc (5 DOF / 6 Servo) | Bản chuẩn của Repository (4 DOF / 5 Servo) |
|---|---|---|
| **Cấu trúc cổ tay** | 2 khớp nối tiếp: Wrist Roll + Wrist Pitch (2 × `SG90`) | **1 khớp cổ tay duy nhất** (`1 × SG90`), giảm độ rơ và giảm tải đầu cần ~15–20 g |
| **Số lượng servo** | `3 × MG996R + 3 × SG90 = 6 servo` | **`3 × MG996R + 2 × SG90 = 5 servo`** |
| **Chân PWM Arduino UNO** | `D5, D6, D7, D8, D9, D10` | **`D5, D6, D7, D8, D9`** *(chân `D10` để trống)* |
| **Chân Bluetooth HC-05** | `D3` (RX), `D4` (TX qua cầu chia áp `1kΩ/2kΩ`), `38400` baud | **Giữ nguyên 100%:** `D3` (RX), `D4` (TX qua `1kΩ/2kΩ`), `38400` baud |
| **Mảng lưu bước 50 vị trí** | 6 mảng (`servo01SP..06SP`) = `600 B` SRAM | **5 mảng (`servo01SP..05SP`) = `500 B` SRAM** (tiết kiệm `100 B` RAM trên UNO) |
| **Thanh trượt trên App Android** | 6 slider khớp (`s1..s6`) + 1 slider `Speed` (`ss`) | **5 slider khớp (`s1..s5`)** + 1 slider `Speed` (`ss`) *(hoặc bật cờ tương thích ngược `s6 -> Gripper` nếu dùng lại APK 6 slider cũ)* |
| **Dòng đỉnh khởi động `setup()`** | `~8.34 A` (`41.7 W` tức thời @ 5V) | **`~7.69 A` (`38.45 W` tức thời @ 5V)** — khuyến nghị nguồn ổn áp **`5V 5A`** |
