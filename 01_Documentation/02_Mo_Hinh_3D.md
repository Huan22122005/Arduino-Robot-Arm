# Chương 2: Mô hình 3D Cánh tay Robot Arduino (Arduino Robot Arm 3D Model)

- **Bài viết gốc:** [DIY Arduino Robot Arm with Smartphone Control – Arduino Robot Arm 3D Model](https://howtomechatronics.com/projects/diy-arduino-robot-arm-with-smartphone-control/#h-arduino-robot-arm-3d-model)
- **Điều hướng:** [← Chương 1 – Tổng quan](01_Tong_Quan.md) · [Mục lục Tài liệu](README.md) · [Chương 3 – In 3D Cánh tay Robot →](03_In_3D.md)

---

## PHẦN I — BẢN DỊCH SÁT NGHĨA TỪ NGUỒN GỐC

### Mô hình 3D Cánh tay Robot Arduino (*Arduino Robot Arm 3D Model*)

Để bắt đầu, tôi đã thiết kế Cánh tay Robot bằng phần mềm dựng mô hình 3D Solidworks. Cánh tay có 5 bậc tự do (*5 degrees of freedom*).

![Mô hình 3D Cánh tay Robot Arduino (Chú thích gốc trên ảnh: SG90 Micro Servo / MG996R Servo)](../09_Images/original/Arduino-Robot-Arm-3D-Model.jpg)
*Chú thích ảnh gốc (`alt`): Mô hình 3D Cánh tay Robot Arduino (`Arduino Robot Arm 3D Model`). Nhãn chữ trên hình: `SG90 Micro Servo` (Động cơ micro servo SG90) ở cụm cổ tay/tay kẹp và `MG996R Servo` (Động cơ servo MG996R) ở cụm khớp chính.*

Đối với 3 trục đầu tiên — trục xoay đế (*waist*), trục khớp vai (*shoulder*) và trục khớp khuỷu (*elbow*) — tôi sử dụng các động cơ servo **MG996R**; còn đối với 2 trục còn lại — trục xoay cổ tay (*wrist roll*) và trục gập cổ tay (*wrist pitch*) — cũng như cơ cấu tay kẹp (*gripper*), tôi sử dụng các động cơ micro servo **SG90** kích thước nhỏ hơn.

Bạn có thể tải mô hình 3D này, cũng như [các tệp STL phục vụ in 3D từ Cults3D](https://cults3d.com/en/3d-model/various/arduino-based-robot-arm-howtomechatronics).

---

## PHẦN II — GHI CHÚ & GIẢI THÍCH KỸ THUẬT BỔ SUNG *(Không thuộc văn bản gốc)*

> [!NOTE]
> Phần giải thích dưới đây làm rõ cấu trúc động học để người đọc không nhầm lẫn giữa **5 bậc tự do (5 DOF)** và **6 động cơ servo**, đúng theo yêu cầu thiết kế cố định của dự án.

1. **Phân biệt 5 Bậc tự do (5 DOF) và 6 Động cơ Servo:**
   - Chuỗi động học định vị và định hướng khâu chấp hành cuối gồm đúng **5 khớp quay (5R – 5 DOF)**:
     1. **Trục 1 – Waist (`servo01`, `MG996R`):** Xoay toàn bộ thân cánh tay quanh trục thẳng đứng tại đế.
     2. **Trục 2 – Shoulder (`servo02`, `MG996R`):** Nâng/hạ khâu cánh tay trên trong mặt phẳng đứng.
     3. **Trục 3 – Elbow (`servo03`, `MG996R`):** Gập/duỗi khâu cẳng tay trong mặt phẳng đứng.
     4. **Trục 4 – Wrist Roll (`servo04`, `SG90`):** Xoay dọc quanh trục của cẳng tay.
     5. **Trục 5 – Wrist Pitch (`servo05`, `SG90`):** Gập/ngẩng cụm cổ tay mang tay kẹp.
   - **Động cơ thứ 6 – Gripper (`servo06`, `SG90`):** Dẫn động cơ cấu bánh răng ăn khớp và 4 thanh truyền song song để **đóng/mở hai ngón kẹp**. Trong cơ học robot, chuyển động đóng/mở cơ cấu chấp hành cuối (*end-effector actuation*) không được tính vào số bậc tự do không gian của cánh tay.
2. **Lý do phân tầng cỡ servo (`MG996R` vs `SG90`):**
   - Các khớp gần đế (đặc biệt là Shoulder và Elbow) chịu mô-men trọng trường lớn do cánh tay đòn dài và phải gánh toàn bộ khối lượng của các servo phía ngoài cộng với vật gắp → dùng servo cỡ tiêu chuẩn **MG996R** (~40.7 × 19.7 × 42.9 mm, bánh răng kim loại).
   - Các khớp cổ tay và tay kẹp nằm ở đầu mút cánh tay; việc dùng micro servo **SG90** (~9 g) giúp giảm đáng kể khối lượng đầu cần, qua đó giảm mô-men tải tĩnh dồn ngược về khớp vai và khớp khuỷu.
3. **Lưu ý về mô tả trên trang Cults3D:**
   - Đoạn tóm tắt ngắn trên trang Cults3D có lỗi đánh máy ghi *"three MG996R and two SG90"*, nhưng nội dung bài viết gốc ở trên, ảnh render SolidWorks và sơ đồ mạch điện ở [Chương 5](05_So_Do_Mach_Dien.md) đều xác nhận chính xác cấu hình là **3 × MG996R + 3 × SG90 = 6 servo**.
