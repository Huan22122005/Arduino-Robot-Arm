# POWER SUPPLY ANALYSIS – Phân tích Khả năng Cấp dòng Thực tế của Nguồn 5V

Tài liệu này thực hiện kiểm tra định lượng công suất và dòng điện tiêu thụ của hệ thống **3 × `MG996R` + 3 × `SG90` + `Arduino UNO` + `HC-05`** dựa trên thông số datasheet nhà sản xuất (`[D]`) và đặc tính mô-men tải cơ học của cánh tay 5 DOF (`[I]`), nhằm đánh giá khách quan khuyến nghị *"nguồn 5V ít nhất 2A"* của bài viết gốc (`[A]`).

![Sơ đồ nguyên lý mạch điện](../09_Images/generated/Schematic_Diagram.png)

---

## 1. Thông số Dòng Tiêu thụ Theo Datasheet Linh kiện (`[D]`) ở Điện áp `5.0 V`

| Linh kiện | Số lượng | Điện áp danh định | Dòng nghỉ không tải ($I_{\text{idle}}$) | Dòng quay không tải ($I_{\text{run, no-load}}$) | Dòng hãm / khởi động đỉnh ($I_{\text{stall}}$ @ `5.0V`) | Nguồn dữ liệu |
|---|---:|---|---|---|---|---|
| **TowerPro `MG996R`** (Waist, Shoulder, Elbow) | `3` | `4.8 V – 7.2 V` | `~10 – 15 mA` / con | `350 – 700 mA` / con | **`~2.00 – 2.10 A`** / con *(datasheet: `2.5 A @ 6.0V`)* | `[D]` TowerPro MG996R |
| **TowerPro `SG90`** (Wrist Roll, Wrist Pitch, Gripper) | `3` | `4.8 V – 6.0 V` | `~5 – 10 mA` / con | `100 – 250 mA` / con | **`~0.65 A ± 0.08 A`** / con | `[D]` TowerPro SG90 |
| **Arduino UNO R3** | `1` | `5.0 V` | `~45 – 50 mA` | `~50 mA` | `~50 mA` | `[D]` Arduino UNO R3 |
| **Module Bluetooth `HC-05`** | `1` | `3.6 V – 6.0 V` | `~8 – 20 mA` (đã kết nối) | `~20 – 40 mA` (ghép đôi/truyền) | `~40 mA` | `[D]` HC-05 Datasheet |

> [!IMPORTANT]
> **Đặc thù tải tĩnh của cánh tay robot khớp nối nối tiếp (*Serial Manipulator*):**
> Khác với xe robot hay cơ cấu nằm ngang, trên cánh tay robot 5 DOF các khớp **Shoulder (`M2`)**, **Elbow (`M3`)**, **Wrist Pitch (`M5`)** và **Gripper (`M6`)** vẫn phải tiêu thụ **dòng giữ mô-men tĩnh đáng kể ($I_{\text{hold}} \propto \tau_{\text{gravity}}$)** ngay cả khi góc đặt không đổi! Nếu không có dây chun trợ lực tại khớp vai hoặc khi cánh tay vươn ngang gắp vật, riêng khớp Shoulder `MG996R` đã phải gánh mô-men tĩnh của toàn bộ cánh tay + 4 servo phía ngoài + vật gắp, tiêu thụ liên tục **`0.8 A – 1.4 A`** chỉ để đứng yên không bị xệ.

---

## 2. Tính toán Dòng Tổng $I_{\text{total}}$ theo 4 Kịch bản Vận hành Thực tế

*(Bảng tính tự động kèm công thức `SUM` tương ứng được lưu tại Sheet `3_Phan_Tich_Dong_Nguon_5V` trong tệp [`BOM.xlsx`](BOM.xlsx)).*

| Thành phần tải | Kịch bản 1: Đứng nghỉ tư thế gập gọn + có chun trợ lực (A) | Kịch bản 2: Quay tuần tự 1 trục (Code gốc), tải nhẹ (A) | Kịch bản 3: Vươn tay nâng vật + Kẹp chặt + Quay 1 trục (A) | Kịch bản 4: Khởi động đồng thời `setup()` / Stall đỉnh (A) |
|---|---:|---:|---:|---:|
| `M1` – Waist (`MG996R`, D5) | `0.015` | `0.550` *(đang quay)* | `0.150` | `2.100` |
| `M2` – Shoulder (`MG996R`, D6) | `0.080` | `0.080` | `1.200` *(giữ mô-men vươn)* | `2.100` |
| `M3` – Elbow (`MG996R`, D7) | `0.050` | `0.050` | `0.750` *(đang nâng/giữ)* | `2.100` |
| `M4` – Wrist Roll (`SG90`, D8) | `0.010` | `0.010` | `0.120` | `0.650` |
| `M5` – Wrist Pitch (`SG90`, D9) | `0.020` | `0.020` | `0.250` *(giữ cổ tay)* | `0.650` |
| `M6` – Gripper (`SG90`, D10) | `0.010` | `0.010` | `0.550` *(ép kẹp giữ vật!)* | `0.650` |
| `U1` – Arduino UNO R3 | `0.050` | `0.050` | `0.050` | `0.050` |
| `BT1` – Bluetooth `HC-05` | `0.020` | `0.020` | `0.040` | `0.040` |
| **TỔNG DÒNG $I_{\text{total}}$ (A)** | **`0.255 A`** | **`0.790 A`** *(trung bình)* | **`3.110 A`** *(liên tục)* | **`8.340 A`** *(xung đỉnh ngắn)* |
| **CÔNG SUẤT $P = 5\text{V} \cdot I$ (W)** | **`1.28 W`** | **`3.95 W`** | **`15.55 W`** | **`41.70 W`** *(tức thời)* |

---

## 3. Kết luận Đánh giá Nguồn `5V 2A` của Bản gốc vs Khuyến nghị Kỹ thuật

### 3.1. Vì sao tác giả chạy được với nguồn `5V 2A` trong bài thử nghiệm gốc?
1. Mã nguồn gốc dùng vòng lặp `for` + `delay(20..50 ms)` **chạy tuần tự từng servo một** (Kịch bản 2), nên tại một thời điểm chỉ có 1 servo chuyển động tốc độ chậm.
2. Tác giả gắn **dây chun trợ lực ở khớp vai (`Shoulder`)**, giúp triệt tiêu phần lớn mô-men tĩnh trọng lực của cánh tay khi trình diễn không tải hoặc gắp vật rất nhẹ → dòng trung bình chỉ dao động quanh `0.8 A – 1.6 A`, nằm dưới ngưỡng `2.0 A`.

### 3.2. Khi nào nguồn `5V 2A` KHÔNG ĐỦ và gây lỗi hệ thống?
1. **Khoảnh khắc mới bật nguồn (`setup()` – Kịch bản 4):** Cả 6 servo đồng thời nhận xung nhảy ở **tốc độ tối đa** về `(90°, 150°, 35°, 140°, 85°, 80°)`. Dòng khởi động tổng cộng vọt lên **`4 A – 8.3 A`** trong vài trăm mili-giây. Các bộ nguồn adapter `5V 2A` xung giá rẻ sẽ kích hoạt chế độ bảo vệ quá dòng (*hiccup / foldback current limit*), sụt áp xuống `< 3.5 V`.
2. **Khi tay kẹp `Gripper` (`M6`) ép chặt vật đồng thời cánh tay vươn ngang (Kịch bản 3):** Khi hai ngón kẹp ép cứng vào vật thể mà góc đặt slider vẫn sâu hơn kích thước vật, động cơ `SG90` ở tay kẹp luôn ở trạng thái gần hãm cứng (`~0.55–0.65 A`), cộng với dòng giữ mô-men của Shoulder + Elbow khiến tổng dòng vượt **`3.0 A`** liên tục.
3. **Hệ quả nghiêm trọng hơn do sơ đồ gốc nối chung `+5V_EXT` vào chân `5V` của Arduino UNO:** Khi thanh `+5V_EXT` bị sụt áp dưới ngưỡng *Brown-out* của ATmega328P (hoặc làm mất kết nối module `HC-05` vốn yêu cầu `VCC >= 3.6 V`), **Arduino UNO bị reset lại hàm `setup()` hoặc `HC-05` rớt kết nối Bluetooth** ngay giữa quá trình nâng vật!

---

## 4. Khuyến nghị Lựa chọn Nguồn, Tiết diện Dây & Kiểm chứng Thực tế (`[M]`)

1. **Chọn bộ nguồn 5V DC định mức:**
   - **Tối thiểu chấp nhận được (chỉ chạy demo không tải, có chun trợ lực):** Adapter `5V 3A` thực.
   - **Khuyến nghị kỹ thuật chuẩn để vận hành ổn định mọi kịch bản:** Nguồn tổ ong hoặc Adapter ổn áp **`5V 5A – 6A` (`25 W – 30 W`)** (ví dụ: *Mean Well LRS-35-5* `5V 7A` hoặc tương đương).
2. **Tiết diện dây dẫn nguồn tổng (`+5V_EXT` và `GND`):**
   - Với dòng đỉnh `5A – 8A`, đường dây chính từ bộ nguồn tới thanh phân phối servo nên dùng dây đồng mềm **`18 AWG – 20 AWG`** (`0.5 – 0.75 mm²`), chiều dài càng ngắn càng tốt (`< 0.5 m`) để sụt áp dây $\Delta V = 2 \cdot I \cdot R_{\text{wire}} < 0.1\text{ V}$.
   - Không dẫn dòng tổng `> 1.5 A` xuyên qua lá nhíp của breadboard cắm thử loại nhỏ; hãy dùng cầu đấu domino hoặc bo đồng hàn thanh cái.
3. **Tụ bù xung nguồn (Tùy chọn ngoài sơ đồ gốc):**
   - Gắn 1 tụ hóa Low-ESR **`1000 µF – 2200 µF / 16V`** song song sát thanh nguồn 6 servo để hấp thụ gai dòng khởi động mà không làm sụt áp nguồn.
4. **Hạng mục cần đo kiểm chứng trên phần cứng thật (`[M]`):**
   - Khi lắp xong phần cứng, mắc nối tiếp đồng hồ đo dòng DC (thang `10A`) trên cực `+5V_EXT` để ghi lại 3 trị số thực tế: $I_{\text{idle}}$, $I_{\text{peak, startup}}$ lúc bật nguồn, và $I_{\text{max, payload}}$ khi gắp vật ở tầm vươn xa nhất.
