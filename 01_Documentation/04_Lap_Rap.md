# Chương 4: Lắp ráp Cánh tay Robot (Assembling the Robot Arm)

- **Bài viết gốc:** [DIY Arduino Robot Arm with Smartphone Control – Assembling the Robot Arm](https://howtomechatronics.com/projects/diy-arduino-robot-arm-with-smartphone-control/#h-assembling-the-robot-arm)
- **Điều hướng:** [← Chương 3 – In 3D](03_In_3D.md) · [Mục lục Tài liệu](README.md) · [Chương 5 – Sơ đồ Mạch điện →](05_So_Do_Mach_Dien.md)

---

## PHẦN I — BẢN DỊCH SÁT NGHĨA TỪ NGUỒN GỐC

### Lắp ráp Cánh tay Robot (*Assembling the Robot Arm*)

Được rồi, tại thời điểm này chúng ta đã sẵn sàng để lắp ráp cánh tay robot. Tôi bắt đầu với phần đế (*base*), trên đó tôi gắn động cơ servo đầu tiên bằng các ốc vít đi kèm sẵn trong hộp đóng gói của servo. Sau đó, trên trục ra (*output shaft*) của động cơ servo, tôi cố định một đĩa servo tròn (*round horn*) bằng một vít/bulông trục (*bolt*).

![Lắp động cơ servo đầu tiên và đĩa servo tròn lên phần đế cánh tay robot](../09_Images/original/assembling-the-robot-arm.jpg)
*Chú thích hình ảnh (bản gốc không đặt `alt`, tên tệp gốc `assembling-the-robot-arm.jpg`): Động cơ servo MG996R đầu tiên được bắt vào hai trụ trong lòng đế `Base`, kèm đĩa tròn (round horn) gắn trên trục ra.*

Và ở phía trên nó, tôi đặt chi tiết phần trên lên và cố định lại bằng hai con vít.

![Lắp ráp cụm đế Cánh tay Robot Arduino](../09_Images/original/Arduino-Robot-Arm-Base-Assembly.jpg)
*Chú thích ảnh gốc (`alt`): Cụm lắp ráp đế Cánh tay Robot Arduino (`Arduino Robot Arm Base Assembly`).*

Tại đây một lần nữa, trước tiên là lắp động cơ servo vào, sau đó gắn đĩa servo tròn (*round horn*) lên chi tiết kế tiếp, rồi cố định hai phần vào nhau bằng bulông/vít trên trục ra của servo.

![Lắp ráp khâu cánh tay tại khớp vai với đĩa servo tròn](../09_Images/original/robotic-arm-sholder-arm.jpg)
*Chú thích hình ảnh (bản gốc không đặt `alt`, tên tệp gốc `robotic-arm-sholder-arm.jpg`): Đĩa servo tròn được bắt vít trước vào hốc lõm của khâu cánh tay trên (`Arm 01`), chuẩn bị lồng vào trục răng của servo khớp vai (`Shoulder`).*

Chúng ta có thể nhận thấy ở đây rằng tại trục khớp vai (*shoulder axis*), việc bổ sung thêm một loại lò xo nào đó — hoặc trong trường hợp của tôi là sử dụng một sợi dây chun (*rubber band*) — là một ý tưởng tốt nhằm hỗ trợ thêm lực cho động cơ servo, bởi vì động cơ servo này phải gánh toàn bộ trọng lượng của phần cánh tay còn lại cũng như tải trọng vật gắp (*payload*).

![Tăng cường lực đỡ cho trục khớp vai cánh tay robot bằng dây chun](../09_Images/original/Robot-arm-shoulder-axis-strenght-added-with-a-rubber-band.jpg)
*Chú thích hình ảnh (bản gốc không đặt `alt`, tên tệp gốc `Robot-arm-shoulder-axis-strenght-added-with-a-rubber-band.jpg`): Móc dây chun trợ lực giữa cụm `Waist` và vấu móc trên khâu `Arm 01` tại khớp vai.*

Theo cách tương tự, tôi tiếp tục lắp ráp phần còn lại của cánh tay robot. Riêng đối với cơ cấu tay kẹp (*gripper mechanism*), tôi đã sử dụng một số bulông và đai ốc kích thước 4 milimét (4 mm) để lắp ráp nó.

![Lắp ráp cơ cấu tay kẹp của Cánh tay Robot in 3D](../09_Images/original/3D-Printer-Robot-Arm.jpg)
*Chú thích ảnh gốc (`alt`): Cánh tay Robot in 3D (`3D Printer Robot Arm`) – Cụm tay kẹp bánh răng song song đã lắp bằng bulông và đai ốc 4 mm cùng thân cánh tay phía sau.*

Cuối cùng, tôi gắn cơ cấu tay kẹp lên động cơ servo cuối cùng và cánh tay robot Arduino đã được hoàn thiện.

![Cánh tay Robot Arduino in 3D hoàn chỉnh](../09_Images/original/Arduino-Robotic-Arm-3D-Printed.jpg)
*Chú thích ảnh gốc (`alt`): Cánh tay Robot Arduino - Đã in 3D (`Arduino Robotic Arm - 3D Printed`).*

---

## PHẦN II — GHI CHÚ & GIẢI THÍCH KỸ THUẬT BỔ SUNG *(Không thuộc văn bản gốc)*

> [!IMPORTANT]
> Căn chỉnh góc zero cơ khí (*homing / centering*) của 6 servo **trước khi** lồng đĩa *round horn* vào trục răng là bước quan trọng nhất quyết định cánh tay có va chạm cơ khí khi cấp điện hay không.

1. **Căn chỉnh góc khởi tạo của servo trước khi bắt cứng *horn*:**
   - Theo hàm `setup()` ở [Chương 6](06_Ma_Nguon_Arduino.md), ngay khi cấp điện Arduino sẽ lập tức xuất lệnh đưa 6 servo về vị trí ban đầu:
     - `servo01` (Waist – D5): **`90°`**
     - `servo02` (Shoulder – D6): **`150°`**
     - `servo03` (Elbow – D7): **`35°`**
     - `servo04` (Wrist Roll – D8): **`140°`**
     - `servo05` (Wrist Pitch – D9): **`85°`**
     - `servo06` (Gripper – D10): **`80°`**
   - Nếu lắp đĩa *horn* khi trục servo đang ở vị trí ngẫu nhiên, ngay lúc cấp nguồn lần đầu khâu cánh tay sẽ quật mạnh về góc `setup()` và có thể gãy ngàm nhựa hoặc kẹt bánh răng. Quy trình an toàn là nạp code trước, cấp nguồn cho từng servo chạy về đúng góc khởi tạo nêu trên, ngắt nguồn rồi mới lồng khâu nhựa theo đúng tư thế chuẩn như trong ảnh `Arduino-Robotic-Arm-3D-Printed.jpg`.
2. **Chi tiết mối ghép cơ khí rút ra từ bản gốc:**
   - **Tai bắt servo (*servo mounting tabs*):** Dùng bộ vít tự tarô đi kèm trong túi phụ kiện chuẩn của `MG996R` và `SG90`.
   - **Truyền mô-men qua *round horn*:** Đĩa *round horn* được bắt áp sát vào hốc tròn âm trên chi tiết nhựa bằng vít nhỏ (tác giả nêu dùng 2 vít trên chi tiết `Waist`), sau đó ăn khớp rãnh then hoa (*spline* – chuẩn 25T đối với đa số `MG996R`, 20T/21T đối với `SG90`) và khóa dọc trục bằng vít tâm trục servo (thường là M3 cho `MG996R`, M2/M2.5 cho `SG90` đi kèm hộp servo).
   - **Các chốt quay cụm tay kẹp:** Tác giả xác nhận dùng **bulông và đai ốc M4** (*4 millimeters bolts and nuts*). Khi siết đai ốc M4 trên các khớp bản lề 4 khâu của tay kẹp, không được siết cứng chết làm bó ma sát micro servo `SG90` (nên dùng đai ốc khóa nylon M4 – *nyloc nut* – hoặc hai đai ốc hãm nhẹ để khớp quay trơn mà không tuột ren).
