# REPRODUCIBILITY ANALYSIS – Phân tích khả năng tái tạo (PHASE 1)

Ngày: 2026-12-23 · Phạm vi: toàn bộ hạng mục 1–12 của yêu cầu dự án.

## 0. Quy ước phân loại dữ liệu

Mọi thông số trong repo này được gắn một trong các nhãn sau:

| Nhãn | Ý nghĩa |
|---|---|
| **[A] AUTHOR** | Xác nhận trực tiếp từ bài viết / code / ảnh của tác giả |
| **[C] CAD** | Đo từ file CAD/STL gốc của tác giả (hiện **chưa có** – xem §3) |
| **[I] INFERRED** | Suy luận có căn cứ (ghi rõ căn cứ) |
| **[D] DATASHEET** | Lấy từ datasheet nhà sản xuất linh kiện (không phải của tác giả) |
| **[M] MEASURE** | Cần đo/kiểm chứng thực tế trên phần cứng |
| **[?] UNKNOWN** | Chưa xác định, không được tự bịa |

## 1. Dữ liệu đã xác nhận từ tác giả [A]

| Hạng mục | Giá trị | Căn cứ |
|---|---|---|
| Phần mềm thiết kế gốc | SolidWorks | Bài viết, mục 3D Model |
| Số bậc tự do | **5 DOF** (waist, shoulder, elbow, wrist roll, wrist pitch) + **gripper** (không tính là DOF) | Bài viết |
| Số servo | **6** | Bài viết, code, sơ đồ |
| Servo trục chính | 3 × **MG996R** – waist, shoulder, elbow | Bài viết, sơ đồ |
| Servo cổ tay & kẹp | 3 × **SG90** – wrist roll, wrist pitch, gripper | Bài viết, sơ đồ |
| Máy in 3D | Creality CR‑10 | Bài viết |
| Bulông cơ cấu kẹp | "4 millimeters bolts and nuts" → **M4** | Bài viết, mục Assembling |
| Trợ lực vai | Lò xo hoặc dây chun (tác giả dùng dây chun) | Bài viết + ảnh |
| Lắp servo vào chi tiết | Vít đi kèm servo; round horn bắt bulông vào trục ra; chi tiết trên bắt vào horn bằng **2 vít** | Bài viết, mục Assembling |
| Board trên sơ đồ | **Arduino UNO** | Ảnh sơ đồ |
| Bluetooth | HC‑05, `SoftwareSerial Bluetooth(3, 4)` – Arduino RX=D3 ← HC‑05 TX; Arduino TX=D4 → HC‑05 RX | Code + sơ đồ |
| Chia áp RX HC‑05 | Điện trở **1 kΩ** và **2 kΩ** trên đường Arduino TX → HC‑05 RX | Ảnh sơ đồ |
| Baud Bluetooth | `38400` (tác giả ghi chú "Default baud rate") | Code |
| Chân servo | servo01→D5, servo02→D6, servo03→D7, servo04→D8, servo05→D9, servo06→D10 | Code |
| Nguồn servo | 5 V **từ nguồn ngoài**, tối thiểu **2 A** | Bài viết |
| Vị trí ban đầu (độ) | s1=90, s2=150, s3=35, s4=140, s5=85, s6=80 | Code |
| Bộ nhớ bước | 50 bước / servo (`int servoXXSP[50]`) | Code |
| Giao thức BT | `s1`…`s6` + giá trị slider; `ss` + giá trị (speed); `SAVE`, `RUN`, `PAUSE`, `RESET` | Code + ảnh Blocks |
| App | MIT App Inventor, project `Arduino_Robot_Arm_Control`; Connect/Disconnect (ListPicker), 6 slider servo + 1 slider Speed, nút SAVE / RUN (nút RUN đổi chữ thành PAUSE) / RESET, nhãn đếm số bước | Bài viết + ảnh |

## 2. Dữ liệu xác nhận chéo từ ảnh gốc & suy luận có căn cứ [A/I]

| Hạng mục | Kết quả phân tích | Căn cứ xác thực | Cách xác nhận bổ sung |
|---|---|---|---|
| Ánh xạ servo ↔ khớp **[A]** | `servo01` (D5)=Waist (90°) · `servo02` (D6)=Shoulder (150°) · `servo03` (D7)=Elbow (35°) · `servo04` (D8)=Wrist Roll (140°) · `servo05` (D9)=Wrist Pitch (85°) · `servo06` (D10)=Gripper (80°) | Khớp đồng thời trên 3 nguồn của tác giả: (1) sơ đồ mạch trái→phải, (2) thứ tự component từ trên xuống trong ảnh MIT App Inventor Designer (`Grip`→`Servo_06`, `Wrist Pitch`→`Servo_05`...), (3) vị trí con trượt khởi tạo trên ảnh chụp màn hình App trùng với góc `setup()` | Kiểm tra lại khi có file `.aia` |
| Danh mục & số lượng chi tiết in 3D **[A/I]** | Tổng **14 chi tiết in** từ **10 file STL**: `Base` (×1, trắng), `Waist` (×1, xanh), `Arm 01` (×1, xanh, có vấu móc chun), `Arm 02 v3` (×1, xanh), `Arm 03` (×1, xanh), `Gripper base` (×1, trắng), `Gripper 1` (×2 má kẹp, trắng), `grip link 1` (×4 thanh liên kết song song, trắng), `gear1` (×1 bánh răng chủ động lắp horn, trắng), `gear2` (×1 bánh răng bị động, trắng) | Đếm trực tiếp trên ảnh gốc `Arduino-Robot-Arm-Parts.jpg` và đối chiếu với ảnh render `Arduino-Robot-Arm-3D-Model.jpg` + danh sách 10 file STL trên Cults3D | Đối chiếu với file `Robotic Arm 3D Model.STEP` khi có |
| Nguồn cấp cho Arduino **[I]** | Arduino UNO nhận 5 V từ cùng nguồn ngoài qua chân **5V** trên header POWER (chung GND) | Dây đỏ trên sơ đồ `Arduino-Robot-Arm-Schematic-Circuit-Diagram.png` nối trực tiếp vào chân `5V` của Arduino UNO | Lưu ý kỹ thuật ở PHASE 6 (không cắm đồng thời USB + 5V ngoài nếu không kiểm soát) |
| Định dạng giá trị slider **[I]** | App Inventor gửi `thumbPosition` dạng chuỗi ghép sau tiền tố (`s1`..`s6`, `ss`); `String::toInt()` trên Arduino đọc phần nguyên hợp lệ | Ảnh khối lệnh `Android-Apps-Sliders-Blocks.png` + hàm `String::toInt()` của Arduino core | Kiểm chứng với file `.aia` |

## 3. Dữ liệu chưa xác định [?] – KHÔNG được tự bịa

| # | Thông số | Bị chặn bởi |
|---|---|---|
| U1 | Toàn bộ kích thước hình học chính xác (mm) của 10 file STL / 14 chi tiết in 3D | STL/STEP gốc (🔒 Cults3D) |
| U2 | Dung sai lắp ghép hốc servo, lỗ trục và biên dạng răng của `gear1` / `gear2` | STEP/STL gốc (🔒 Cults3D) |
| U3 | Quy cách chiều dài & số lượng chính xác của từng vít (vít đi kèm servo, 2 vít bắt horn, chiều dài bulông M4 cơ cấu kẹp) | STEP gốc / đo thực tế [M] |
| U4 | Vật liệu in, layer height, infill, hướng đặt, support của tác giả | Bài viết **không nêu** → mọi thông số in trong repo phải ghi rõ là **đề xuất** |
| U5 | Giá trị `MinValue` / `MaxValue` / `ThumbPosition` chính xác của từng slider trên MIT App Inventor | File `.aia` (🔒 HowToMechatronics) |
| U6 | Dải giá trị `MinValue` / `MaxValue` của slider `Speed` (ms trễ) | File `.aia` (🔒 HowToMechatronics) |
| U7 | Khoảng thời gian `TimerInterval` của `Clock1` trong ứng dụng Android | File `.aia` (🔒 HowToMechatronics) |
| U8 | Có dùng tụ lọc nguồn / cầu chì / công tắc hay không | Không có trong sơ đồ → giữ đúng sơ đồ gốc trong bản faithful, ghi chú khuyến nghị riêng |
| U9 | Lực căng / quy cách dây chun hoặc lò xo trợ lực khớp vai | Chỉ có ảnh minh họa → cần thử nghiệm thực tế [M] |
| U10 | Nội dung chi tiết trong video YouTube của tác giả | Chưa trích xuất/kiểm chứng trực tiếp |

## 4. Mâu thuẫn giữa các nguồn

| # | Mâu thuẫn | Xử lý |
|---|---|---|
| D1 | Mô tả trên Cults3D: "three MG996R and **two** SG90" ↔ bài viết & sơ đồ: **ba** SG90 (có gripper) | Theo bài viết + sơ đồ + yêu cầu dự án: **3 × SG90**. Ghi nhận mâu thuẫn. |
| D2 | Bảng linh kiện link **Arduino Mega** (Amazon/Banggood) và **Arduino Uno** (AliExpress); sơ đồ vẽ **UNO** | Bản faithful dùng **UNO** (theo sơ đồ). Xem cảnh báo K1. |
| D3 | Comment code "Default baud rate of the Bluetooth module" = 38400 | Nhiều module HC‑05 xuất xưởng ở chế độ data **9600** baud; 38400 thường là baud chế độ **AT**. → [M] cần kiểm tra/cấu hình bằng lệnh AT. Không sửa code gốc. |
| D4 | Bài viết: nguồn "at least 2A" | Sẽ được kiểm tra bằng tính toán dòng ở PHASE 6 (dựa trên datasheet [D] + đo [M]). |

## 5. Phát hiện kỹ thuật sơ bộ trên code gốc (chi tiết hóa ở PHASE 3)

Code gốc **biên dịch thành công** (arduino‑cli 1.6.1, `arduino:avr` 1.8.8, Servo 1.3.0):
UNO – 8 472 B flash (26 %), 868 B RAM (42 %); MEGA – 9 674 B flash (3 %), 979 B RAM (11 %).

| # | Vấn đề | Mức độ | Mô tả |
|---|---|---|---|
| K1 | SoftwareSerial RX trên D3 với **Mega 2560** | Cao (nếu dùng Mega) | Trên Mega, SoftwareSerial chỉ nhận được trên các chân có PCINT (10–15, 50–53, A8–A15). D3 **không nhận** → mất điều khiển Bluetooth. Trên UNO thì OK. |
| K2 | Tràn mảng khi SAVE > 50 lần | Cao | `index++` không kiểm tra giới hạn → ghi đè RAM. |
| K3 | Treo khi RUN với < 2 bước | Cao | `for (i <= index-2)` không chạy, vòng `while (dataIn != "RESET")` không đọc Bluetooth → kẹt vĩnh viễn, chỉ reset cứng mới thoát. |
| K4 | Nhảy vị trí khi lặp chu kỳ | Trung bình | Kết thúc ở bước cuối, vòng lặp mới bắt đầu ghi ngay bước 0 → servo nhảy tốc độ tối đa từ bước cuối về bước đầu. |
| K5 | Đọc chuỗi bằng `readString()` với timeout 1 ms | Trung bình | Ở 38400 baud, 1 ms ≈ 3–4 ký tự → lệnh có thể bị cắt/ghép (VD `s11` + `20`). Không có ký tự kết thúc lệnh. |
| K6 | Di chuyển blocking trong chế độ tay | Trung bình | Vòng `for` + `delay` chặn đọc; buffer SoftwareSerial 64 B có thể tràn khi kéo slider nhanh. |
| K7 | Slider Speed không tác dụng ở chế độ tay | Thấp (hành vi thiết kế) | Chế độ tay dùng delay cố định 20/50/30 ms; `ss` chỉ được đọc trong `runservo()`. |
| K8 | Không giới hạn góc | Thấp | Dựa vào giới hạn của slider app và `Servo::write()` (ràng buộc 0–180°). Không có giới hạn cơ khí riêng từng khớp. |
| K9 | Giật khi khởi động | Thấp | `attach()` xuất xung 1500 µs (~90°) trước khi `write()` vị trí ban đầu; servo nhảy tốc độ tối đa khi cấp nguồn. |
| K10 | Lệnh SAVE/RUN chỉ chạy tuần tự từng servo | – (thiết kế) | Không có xung đột giữa các servo vì di chuyển tuần tự; ghi nhận để không "sửa" trong bản faithful. |

Mọi sửa lỗi (nếu có) sẽ nằm ở **phiên bản riêng** và ghi trong [CHANGELOG.md](../../CHANGELOG.md); `Original_Code` không bao giờ bị sửa.

## 6. Ma trận khả năng tái tạo

| Hạng mục yêu cầu | Khả năng hiện tại | Trạng thái | Điều kiện để hoàn tất |
|---|---|---|---|
| 1. Tài liệu Việt hóa | Đầy đủ (đã có toàn văn) | Sẵn sàng PHASE 2 | – |
| 2. Mã nguồn Arduino | Đầy đủ, đã biên dịch | Sẵn sàng PHASE 3 | Test phần cứng [M] |
| 3. BOM & thông số | Một phần (thiếu vít/phụ kiện [?]) | Sẵn sàng PHASE 6 | STEP gốc để kê vít |
| 4. Sơ đồ nguyên lý/đấu nối | Đầy đủ từ ảnh + code | Sẵn sàng PHASE 6 | – |
| 5. Bản vẽ 2D | **Phụ thuộc CAD** | BLOCKED | STL/STEP gốc |
| 6. CAD 3D chỉnh sửa (FreeCAD) | Công cụ sẵn sàng (FreeCAD 26.3 AppImage trên GitHub) | BLOCKED (dữ liệu) | STEP (lý tưởng) hoặc STL gốc |
| 7. STL/3MF in 3D | **Phụ thuộc CAD** | BLOCKED | STL/STEP gốc |
| 8. Hướng dẫn lắp ráp/vận hành | Dịch được; chi tiết vít còn thiếu | Một phần | STEP gốc, video |
| Android App | Giao thức đầy đủ; thiếu min/max slider | BLOCKED một phần | File `.aia` |

> [!WARNING]
> **Không** dựng lại hình học từ ảnh minh họa. Nếu không có STL/STEP gốc, PHASE 4–5 sẽ dừng ở trạng thái
> BLOCKED thay vì tạo mô hình "phỏng đoán" và gọi đó là bản faithful.

### Phương án dựng FreeCAD khi có file gốc
- **Có STEP**: import STEP → kiểm tra solid hợp lệ → tái dựng tham số từng chi tiết bằng Sketch/Pad/Pocket/Fillet
  (đối chiếu từng kích thước đo từ STEP, sai lệch mục tiêu ≤ 0.05 mm) → Assembly → xuất STEP/STL/3MF.
- **Chỉ có STL**: đo bằng cắt lát mặt cắt (section) và fit hình học; ghi rõ giới hạn độ chính xác
  (dung sai tessellation) và gắn nhãn [C‑STL] cho mọi kích thước.
