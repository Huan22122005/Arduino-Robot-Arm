# SOURCE INVENTORY – Kiểm kê tài nguyên nguồn (PHASE 1)

Ngày thu thập: **2026-12-23**
Nguồn chính: *DIY Arduino Robot Arm with Smartphone Control* – Dejan, HowToMechatronics
URL: https://howtomechatronics.com/projects/diy-arduino-robot-arm-with-smartphone-control/
(URL cũ, cùng nội dung: https://howtomechatronics.com/tutorials/arduino/diy-arduino-robot-arm-with-smartphone-control/)

> [!IMPORTANT]
> Toàn bộ nội dung bài viết, hình ảnh, mã nguồn, mô hình 3D và ứng dụng là tài sản của tác giả
> **Dejan Nedelkovski / HowToMechatronics**. Repository này đang ở chế độ **Private** và chỉ dùng cho mục
> đích học tập/tái tạo cá nhân. Xem [LICENSE](../../LICENSE).

## 1. Ký hiệu trạng thái truy cập

| Ký hiệu | Ý nghĩa |
|---|---|
| ✅ COLLECTED | Đã tải về hợp lệ, lưu trong repo, có checksum |
| 🔒 GATED | Có tồn tại nhưng bị khóa (yêu cầu mua / thành viên / đăng nhập). **Không vượt rào.** |
| ⛔ BLOCKED | Không truy cập được từ môi trường làm việc (anti‑bot, Cloudflare) |
| ℹ️ METADATA | Chỉ biết thông tin mô tả (qua kết quả tìm kiếm công khai), chưa có file |

## 2. Danh mục tài nguyên

### 2.1 Bài viết gốc

| # | Tài nguyên | Trạng thái | Vị trí trong repo | Ghi chú |
|---|---|---|---|---|
| S1 | HTML bài viết (459 007 byte, HTTP 200) | ✅ | không lưu HTML (chỉ lưu bản trích) | SHA‑256 HTML: `ade6310ac63e9d4a95819c44f8a3ca935b24caafa794b8ac1c90fba7f09993c4` |
| S2 | Bản trích văn bản tiếng Anh (Markdown) | ✅ | [source_snapshot/article_en_2026-12-23.md](source_snapshot/article_en_2026-12-23.md) | Dùng làm bản đối chiếu cho bản dịch PHASE 2 |
| S3 | Video YouTube nhúng trong bài | ℹ️ | – | Bài có nhúng video; ảnh thumbnail chỉ ra ID `_B3gWd3A_SI`. Chưa xác minh nội dung video; chưa dùng làm nguồn kích thước |

Cấu trúc chương của bài (giữ nguyên cho bản dịch):
1. Overview
2. Arduino Robot Arm 3D Model
3. 3D Printing the Robot Arm
4. Assembling the Robot Arm
5. Arduino Robot Arm Circuit Diagram
6. Arduino Robot Arm Code
7. Control Android App → 7.1 Arduino Robot Arm Control MIT App Inventor Project File

### 2.2 Hình ảnh (14 ảnh – tất cả ✅)

Lưu tại [`09_Images/original/`](../../09_Images/original/) kèm `SHA256SUMS`. Danh mục chi tiết: [09_Images/README.md](../../09_Images/README.md).

### 2.3 Mã nguồn Arduino

| # | Tài nguyên | Trạng thái | Vị trí |
|---|---|---|---|
| C1 | "Complete code" (314 dòng) trích nguyên văn từ khối `<pre><code>` cuối bài | ✅ | [02_Arduino/Original_Code/](../../02_Arduino/Original_Code/) |
| C2 | 8 đoạn code minh họa giữa bài | ✅ (đã đối chiếu, là tập con của C1) | không lưu riêng, nằm trong bản dịch PHASE 2 |

### 2.4 Ứng dụng Android (MIT App Inventor)

| # | Tài nguyên | Trạng thái | Ghi chú |
|---|---|---|---|
| A1 | *Arduino Robot Arm Control MIT App Inventor Project File* (24.85 KB, 1 file) – https://howtomechatronics.com/download/arduino-robot-arm-control-mit-app-inventor-project-file/ | 🔒 GATED | Liên kết tải (`?wpdmdl=4911`) trả về *"— You are not allowed to download —"*. Trang có cơ chế thành viên/premium. Dự kiến là file `.aia` (+ có thể `.apk`). |
| A2 | Ảnh chụp Designer, Blocks Bluetooth, Blocks Sliders/Buttons | ✅ | Đủ để **tài liệu hóa giao thức**, nhưng **không đủ** để biết min/max/giá trị ban đầu của từng slider. |

### 2.5 Mô hình CAD / STL

| # | Tài nguyên | Trạng thái | Ghi chú |
|---|---|---|---|
| M1 | Cults3D – *Arduino based Robot Arm* – https://cults3d.com/en/3d-model/various/arduino-based-robot-arm-howtomechatronics | ⛔ BLOCKED (Cloudflare "Just a moment…", HTTP 403) + 🔒 (nhiều khả năng là file trả phí) | Không vượt qua kiểm tra chống bot. |
| M1‑a | Danh sách file theo kết quả tìm kiếm công khai | ℹ️ | `Arduino Robot Arm - STL Files.zip` gồm: `Arm 01.STL`, `Arm 02 v3.STL`, `Arm 03.STL`, `Base.STL`, `gear1.STL`, `gear2.STL`, `grip link 1.STL`, `Gripper 1.STL`, `Gripper base.STL`, `Waist.STL`; và `Robotic Arm 3D Model.STEP` |
| M2 | HowToMechatronics – *Arduino Robot Arm 3D Model STEP File* (`?wpdmdl=4985`) | 🔒 GATED | Trả về *"You are not allowed to download"* |
| M3 | GrabCAD – *HowToMechatronics Robot Arm* (bên thứ ba, 2021, SolidWorks) | ℹ️ – **KHÔNG dùng** | Người đăng tự ghi "uploading for reference only", không phải tác giả gốc, cần đăng nhập. Không đủ căn cứ là bản gốc → loại khỏi nguồn faithful. |

### 2.6 Liên kết linh kiện do tác giả cung cấp

| Linh kiện | Liên kết tác giả (affiliate) |
|---|---|
| MG996R Servo Motor | Amazon / Banggood / AliExpress |
| SG90 Micro Servo Motor | Amazon / Banggood / AliExpress |
| HC-05 Bluetooth Module | Amazon / Banggood / AliExpress |
| Arduino Board | Amazon & Banggood → **Arduino Mega**; AliExpress → **Arduino Uno** |
| 5V 2A DC Power Supply | Amazon / Banggood / AliExpress |

URL đầy đủ nằm trong bản trích [article_en](source_snapshot/article_en_2026-12-23.md) (mục Circuit Diagram).

## 3. Việc người dùng cần làm để mở khóa các hạng mục 🔒/⛔

1. Mua/tải hợp lệ gói **STL + STEP** từ Cults3D (tài khoản của bạn), rồi đặt vào
   [`07_3D_Models/Original_Source/`](../../07_3D_Models/Original_Source/) (xem README ở đó).
2. Tải hợp lệ **MIT App Inventor project (.aia / .apk)** từ HowToMechatronics (tài khoản thành viên nếu cần),
   rồi đặt vào [`03_Android_App/Original/`](../../03_Android_App/).
3. Kiểm tra điều khoản giấy phép đi kèm file trước khi commit (kể cả repo private) và trước khi chuyển repo sang Public.
