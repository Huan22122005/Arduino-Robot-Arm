# Chương 1: Lời mở đầu & Tổng quan (Overview)

- **Bài viết gốc:** [DIY Arduino Robot Arm with Smartphone Control](https://howtomechatronics.com/projects/diy-arduino-robot-arm-with-smartphone-control/)
- **Tác giả gốc:** Dejan (HowToMechatronics)
- **Điều hướng:** [Mục lục Tài liệu](README.md) · **Chương tiếp theo:** [Chương 2 – Mô hình 3D Cánh tay Robot Arduino →](02_Mo_Hinh_3D.md)

---

## PHẦN I — BẢN DỊCH SÁT NGHĨA TỪ NGUỒN GỐC

Trong bài hướng dẫn này, chúng ta sẽ tìm hiểu cách chế tạo một Cánh tay Robot Arduino (*Arduino Robot Arm*) có thể được điều khiển không dây và lập trình bằng một ứng dụng Android tự thiết kế riêng. Tôi sẽ hướng dẫn bạn toàn bộ quy trình chế tạo cánh tay robot này, bắt đầu từ việc thiết kế và in 3D các chi tiết cơ khí của robot, kết nối các linh kiện điện tử và lập trình cho bo mạch Arduino, cho đến việc phát triển ứng dụng Android riêng của chúng ta để điều khiển Cánh tay Robot.

**Mục lục bài viết gốc (*Table of contents*):**

1. [Tổng quan (*Overview*)](#tổng-quan-overview)
2. [Mô hình 3D Cánh tay Robot Arduino (*Arduino Robot Arm 3D Model*)](02_Mo_Hinh_3D.md)
3. [In 3D Cánh tay Robot (*3D Printing the Robot Arm*)](03_In_3D.md)
4. [Lắp ráp Cánh tay Robot (*Assembling the Robot Arm*)](04_Lap_Rap.md)
5. [Sơ đồ Mạch điện Cánh tay Robot Arduino (*Arduino Robot Arm Circuit Diagram*)](05_So_Do_Mach_Dien.md)
6. [Mã nguồn Cánh tay Robot Arduino (*Arduino Robot Arm Code*)](06_Ma_Nguon_Arduino.md)
7. [Ứng dụng Điều khiển Android (*Control Android App*)](07_Ung_Dung_Android_Va_Ma_Nguon_Hoan_Chinh.md)
   - 7.1. [Tệp dự án MIT App Inventor Điều khiển Cánh tay Robot Arduino (*Arduino Robot Arm Control MIT App Inventor Project File*)](07_Ung_Dung_Android_Va_Ma_Nguon_Hoan_Chinh.md#tệp-dự-án-mit-app-inventor-điều-khiển-cánh-tay-robot-arduino-arduino-robot-arm-control-mit-app-inventor-project-file)

Bạn có thể xem video dưới đây hoặc đọc bài hướng dẫn chi tiết bằng văn bản ở phía dưới.

- **Video gốc nhúng trong bài viết (YouTube):** https://www.youtube.com/watch?v=_B3gWd3A_SI

### Tổng quan (*Overview*)

Bằng cách sử dụng các thanh trượt (*sliders*) trong ứng dụng, chúng ta có thể điều khiển thủ công chuyển động của từng động cơ servo hoặc từng trục của cánh tay robot. Ngoài ra, bằng cách sử dụng nút “Save”, chúng ta có thể ghi lại từng vị trí hoặc từng bước (*step*), và sau đó cánh tay robot có thể tự động chạy và lặp lại các bước này. Với cùng nút nhấn đó, chúng ta có thể tạm dừng quá trình vận hành tự động cũng như đặt lại (*reset*) hoặc xóa toàn bộ các bước để có thể ghi lại các bước mới.

---

## PHẦN II — GHI CHÚ & GIẢI THÍCH KỸ THUẬT BỔ SUNG *(Không thuộc văn bản gốc)*

> [!NOTE]
> Phần dưới đây là chú giải kỹ thuật biên soạn bổ sung nhằm làm rõ cơ chế hoạt động thực tế của hệ thống; nội dung bản dịch ở **PHẦN I** được giữ nguyên tuyệt đối theo lời văn của tác giả.

1. **Làm rõ câu chữ của tác giả về nút nhấn trong mục *Overview*:**
   - Trong đoạn *Overview*, tác giả diễn đạt vắn tắt *"With the same button we can pause... as well as reset..."* (Với cùng nút nhấn đó...).
   - Trên thực tế, theo giao diện ứng dụng và sơ đồ khối lệnh MIT App Inventor ở [Chương 7](07_Ung_Dung_Android_Va_Ma_Nguon_Hoan_Chinh.md), phần cuối ứng dụng có **3 nút riêng biệt**:
     - **`SAVE`**: Ghi tư thế hiện tại của 6 servo vào mảng bước.
     - **`RUN`**: Bắt đầu chạy tự động và tự đổi nhãn nút thành **`PAUSE`**; nhấn chính nút này một lần nữa sẽ tạm dừng (`PAUSE`) hoặc tiếp tục (`RUN`).
     - **`RESET`**: Dừng chu trình tự động và xóa toàn bộ mảng bước đã lưu về `0`.
2. **Kiến trúc điều khiển tổng thể:**
   - Hệ thống hoạt động theo mô hình **điều khiển vòng hở ở cấp người dùng** (người dùng kéo slider gửi góc mục tiêu `0°..180°` qua Bluetooth nối tiếp, bo mạch Arduino phát xung PWM thông qua thư viện `Servo.h`, còn mạch vòng kín vị trí nằm bên trong bản thân từng động cơ RC servo `MG996R` / `SG90`).
   - Chế độ lập trình dạy học (*Teach-and-Playback*): Lưu tối đa 50 điểm khớp (*joint-space waypoints*) vào RAM của Arduino (không lưu vào `EEPROM`, nên dữ liệu bước sẽ mất khi ngắt nguồn hoặc nhấn `RESET`).
