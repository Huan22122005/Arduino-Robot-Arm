# 01_Documentation – Tài liệu Kỹ thuật & Bản dịch Tiếng Việt Toàn văn

Thư mục này chứa toàn bộ tài liệu Việt hóa sát nghĩa từng chương từ bài viết gốc của tác giả **Dejan (HowToMechatronics)** cùng hồ sơ nghiên cứu nguồn và kế hoạch triển khai dự án.

- **Nguồn gốc bài viết:** [DIY Arduino Robot Arm with Smartphone Control – HowToMechatronics](https://howtomechatronics.com/projects/diy-arduino-robot-arm-with-smartphone-control/)

---

## 1. Quy ước trình bày trong toàn bộ các chương dịch

Để đảm bảo tính trung thực tuyệt đối (**Faithful Reproduction**) mà vẫn cung cấp đầy đủ chiều sâu kỹ thuật cho người đọc tiếng Việt, **mỗi tệp chương (`01` → `07`) đều được chia cứng thành 2 phần tách biệt**:

1. **`PHẦN I — BẢN DỊCH SÁT NGHĨA TỪ NGUỒN GỐC`**
   - Dịch đầy đủ 100% từng câu, từng đoạn theo đúng thứ tự xuất hiện trong bài viết gốc; không lược bỏ bất kỳ giải thích kỹ thuật nào và không tự ý sửa nội dung của tác giả.
   - Giữ nguyên toàn bộ tên hàm, tên biến, thư viện, từ khóa lập trình (`SoftwareSerial`, `Servo`, `servo01`, `setup()`, `loop()`, `runservo()`, `startsWith()`, `substring()`, `toInt()`, `write()`, `delay()`, `memset()`, v.v.) và giữ nguyên văn 100% các khối mã C++ gốc.
   - Giữ nguyên tên tiếng Anh của linh kiện (`MG996R Servo Motor`, `SG90 Micro Servo Motor`, `HC-05 Bluetooth Module`, `Arduino Board`, `Creality CR-10`) kèm giải nghĩa tiếng Việt khi cần.
   - Dịch đầy đủ chú thích hình ảnh (`alt` gốc và nhãn chữ trên hình) cùng toàn bộ liên kết tham khảo gốc.
2. **`PHẦN II — GHI CHÚ & GIẢI THÍCH KỸ THUẬT BỔ SUNG (Không thuộc văn bản gốc)`**
   - Bổ sung phân tích cơ học (5 DOF vs 6 servo), kiểm kê 14 chi tiết in 3D, lưu ý căn góc zero servo trước khi lắp *round horn*, phân tích cầu chia áp `1 kΩ / 2 kΩ`, cảnh báo xung đột chân `D3` trên Arduino Mega, giải mã từng khối lệnh MIT App Inventor và các điều kiện biên khi vận hành.

---

## 2. Mục lục 7 Chương Tài liệu Việt hóa (Đúng thứ tự bài viết gốc)

| Chương | Tệp tài liệu | Tương ứng mục gốc tiếng Anh | Nội dung chính |
|---:|---|---|---|
| **1** | [`01_Tong_Quan.md`](01_Tong_Quan.md) | *Intro + Table of Contents + Overview* | Lời mở đầu, mục lục gốc, liên kết video YouTube gốc và tổng quan chức năng điều khiển tay & tự động |
| **2** | [`02_Mo_Hinh_3D.md`](02_Mo_Hinh_3D.md) | *Arduino Robot Arm 3D Model* | Thiết kế SolidWorks 5 bậc tự do, phân bổ 3×`MG996R` + 3×`SG90`, liên kết Cults3D |
| **3** | [`03_In_3D.md`](03_In_3D.md) | *3D Printing the Robot Arm* | Quá trình in trên máy Creality CR-10 và kiểm kê bộ 14 chi tiết nhựa in 3D |
| **4** | [`04_Lap_Rap.md`](04_Lap_Rap.md) | *Assembling the Robot Arm* | Quy trình lắp đế, khớp vai, dây chun trợ lực, cụm tay kẹp bulông M4 và căn chỉnh góc khởi tạo |
| **5** | [`05_So_Do_Mach_Dien.md`](05_So_Do_Mach_Dien.md) | *Arduino Robot Arm Circuit Diagram* | Sơ đồ đấu nối Arduino UNO, 6 servo, nguồn ngoài 5V, HC-05 + cầu chia áp và danh mục liên kết linh kiện |
| **6** | [`06_Ma_Nguon_Arduino.md`](06_Ma_Nguon_Arduino.md) | *Arduino Robot Arm Code* *(phần đầu)* | Khai báo thư viện, biến/mảng bước, hàm `setup()` khởi tạo góc ban đầu và đọc `Bluetooth.readString()` |
| **7** | [`07_Ung_Dung_Android_Va_Ma_Nguon_Hoan_Chinh.md`](07_Ung_Dung_Android_Va_Ma_Nguon_Hoan_Chinh.md) | *Control Android App + MIT App Inventor File + Complete Code* | Giao diện & khối lệnh MIT App Inventor, giải thích phần mã `startsWith`, vòng `for` điều tốc, `SAVE`, `runservo()`, `RESET` và toàn văn 314 dòng code gốc |
| **Phụ lục 4-DOF** | [`08_Cau_Hinh_4DOF_5Servo.md`](08_Cau_Hinh_4DOF_5Servo.md) | *Repository Target Configuration (4 DOF, 5 Servos)* | **Đặc tả cấu hình chuẩn của repository (4 DOF + 1 Gripper = 5 servo: `3×MG996R + 2×SG90`, chân `D5..D9`, lệnh `s1..s5`)** đối chiếu với bản 6 servo trong bài viết gốc |

---

## 3. Hồ sơ Nghiên cứu Nguồn & Kế hoạch Dự án (PHASE 1)

- [`00_Source_Research/SOURCE_INVENTORY.md`](00_Source_Research/SOURCE_INVENTORY.md) – Kiểm kê toàn bộ tài nguyên gốc, trạng thái truy cập (`COLLECTED` / `GATED` / `BLOCKED`) và mã băm SHA-256.
- [`00_Source_Research/REPRODUCIBILITY_ANALYSIS.md`](00_Source_Research/REPRODUCIBILITY_ANALYSIS.md) – Phân loại độ tin cậy dữ liệu (`[A]`, `[C]`, `[I]`, `[D]`, `[M]`, `[?]`), mâu thuẫn tài liệu và 10 phát hiện kỹ thuật.
- [`00_Source_Research/source_snapshot/article_en_2026-12-23.md`](00_Source_Research/source_snapshot/article_en_2026-12-23.md) – Bản trích văn bản tiếng Anh nguyên gốc dùng để đối chiếu kiểm định bản dịch.
- [`PROJECT_PLAN.md`](PROJECT_PLAN.md) – Kế hoạch triển khai chi tiết 7 giai đoạn (PHASE 1 → PHASE 7).
