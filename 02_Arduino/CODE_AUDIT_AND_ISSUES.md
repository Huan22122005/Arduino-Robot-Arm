# CODE AUDIT AND ISSUES – Báo cáo Kiểm tra Kỹ thuật Mã nguồn Arduino (7 Hạng mục)

Tài liệu này báo cáo kết quả kiểm tra chuyên sâu mã nguồn gốc của tác giả (`Original_Code`) trên toàn bộ **7 nhóm vấn đề kỹ thuật bắt buộc**, kết hợp phân tích tĩnh mã C++ và kiểm thử thực nghiệm tự động bằng trình biên dịch `g++` tại [`10_Validation/tests/test_arduino_phase3.cpp`](../10_Validation/tests/test_arduino_phase3.cpp).

> [!IMPORTANT]
> **Nguyên tắc bảo toàn hành vi gốc (Faithful Reproduction):**
> - Bản [`Original_Code/`](Original_Code/) được khóa mã băm SHA-256 nguyên trạng 100%, không chỉnh sửa một ký tự nào.
> - Bản [`Documented_Code/`](Documented_Code/) được chia module và chú thích tiếng Việt nhưng **giữ nguyên 100% hành vi của bản gốc** (đã kiểm chứng khớp tuyệt đối 249/249 sự kiện phần cứng trong `TEST 1` của `test_arduino_phase3.cpp`).
> - Toàn bộ các giới hạn thiết kế, rủi ro biên và quy tắc vận hành an toàn được ghi rõ dưới đây để người vận hành nắm chắc mà không làm sai lệch hành vi thiết kế của tác giả.

---

## Tổng hợp Kết quả Kiểm tra 7 Hạng mục

| STT | Hạng mục kiểm tra | Mức độ rủi ro | Trạng thái trong code gốc | Tóm tắt phát hiện chính |
|---:|---|---|---|---|
| **1** | Giới hạn góc servo | Trung bình | Phụ thuộc App + `Servo.h` | Code không chặn biên riêng cho từng khớp; `Servo::write()` chỉ kẹp thô trong `[0°, 180°]` (hoặc hiểu nhầm `>= 544` là xung µs!). |
| **2** | Tràn mảng lưu bước | **Cao** | Không kiểm tra biên `index` | Mảng `servo01SP[50]..servo06SP[50]` chứa tối đa 50 bước (`index = 0..49`). Nhấn `SAVE` từ lần thứ 51 gây ghi tràn bộ nhớ SRAM (`Undefined Behavior`). |
| **3** | Xử lý dữ liệu Bluetooth | Trung bình | Tách gói theo timeout `1 ms` | Không có ký tự phân tách gói; kéo slider quá nhanh có thể làm hai lệnh dính nhau (`"s195s2140"` → mất lệnh sau) hoặc tách đôi số góc. Chuỗi số thực (`"s193.5"`) được `toInt()` cắt phần nguyên an toàn. |
| **4** | Lệnh `SAVE` / `RUN` / `PAUSE` / `RESET` | **Cao** | Có 3 tình huống biên quan trọng | (a) Nhấn `RUN` khi mới lưu `< 2` bước gây **treo vòng lặp vô hạn**; (b) `PAUSE` → `RESET` vẫn chạy nốt chu kỳ `for` hiện tại rồi mới dừng; (c) Chuyển từ bước cuối về bước `0` ở chu kỳ lặp mới nhảy tốc độ tối đa. |
| **5** | Tốc độ chuyển động | Thấp (Đặc tính thiết kế) | Tách riêng tay vs tự động | Chế độ tay dùng trễ cố định (`20/50/30 ms/độ`); thanh trượt `Speed` (`"ss"`) **chỉ** tác động trong chế độ tự động `runservo()`. Nếu `ss0` (`speedDelay = 0`), servo quay không trễ ở tốc độ cực đại. |
| **6** | Xung đột giữa các chuyển động | Trung bình | Tuần tự hoàn toàn (*Blocking*) | Không có xung đột tranh chấp timer/chân giữa các servo vì mỗi vòng `for` + `delay()` chặn cứng CPU; nhưng trong lúc 1 servo đang quay chậm (VD Shoulder tốn tới `50 ms/độ`), buffer `SoftwareSerial` (64 byte) có thể tràn nếu người dùng kéo slider liên tục. |
| **7** | Khởi tạo vị trí ban đầu | Trung bình | Giật tốc độ tối đa khi cấp nguồn | `servo.attach(pin)` nạp sẵn xung mặc định `1500 µs` (`90°`) trước khi `write()` góc khởi tạo (`90, 150, 35, 140, 85, 80`); khi mới cấp điện 5V, cả 6 servo cùng lao về góc khởi tạo ở tốc độ tối đa (dòng đỉnh cao). |

*(Bổ sung phần cứng K1)*: Chân `D3` trong `SoftwareSerial Bluetooth(3, 4)` hoạt động chuẩn trên **Arduino UNO**, nhưng **không nhận được dữ liệu RX trên Arduino Mega 2560** do thiếu ngắt `PCINT` trên chân `D3` của ATmega2560.

---

## Phân tích Kỹ thuật Chi tiết Từng Hạng mục

### 1. Giới hạn góc servo (*Servo Angle Limits*)
- **Cơ chế trong code gốc:**
  - `servo1Pos = dataInS.toInt();` nhận trực tiếp số nguyên từ chuỗi Bluetooth và chạy vòng lặp `for` gọi `servo0X.write(j)`.
  - Tác giả đặt giới hạn hành trình cơ khí của từng khớp ở **phía ứng dụng Android** (trong bài viết: *"Each slider have different initial, minimum and maximum value that suits the robot arm joints"*).
- **Rủi ro kỹ thuật nếu gửi lệnh ngoài App gốc:**
  1. Nếu gửi giá trị âm (hoặc chuỗi lỗi không phải số khiến `toInt()` trả về `0`), vòng lặp sẽ kéo thẳng khớp về `0°` — có thể gây cấn cơ khí ở khớp khuỷu (`Elbow`), cổ tay gập (`Wrist Pitch`) hoặc làm kẹt răng cụm tay kẹp (`Gripper`, nơi hai bánh răng `gear1`/`gear2` bị giới hạn hành trình đóng/mở cứng).
  2. Trong thư viện chuẩn `Servo.h` của Arduino AVR, nếu tham số truyền vào `Servo::write(value)` **lớn hơn hoặc bằng `544`** (`MIN_PULSE_WIDTH`), thư viện sẽ coi con số đó là **độ rộng xung tính bằng micro-giây (`µs`)** thay vì góc độ! Ví dụ nếu gói tin Bluetooth bị nhiễu ghép dính thành `"s11200"`, `servo1Pos` sẽ bằng `1200`, vòng `for (j = 90; j <= 1200; j++)` sẽ chạy `1111` bước trễ `20 ms` (~22.2 giây!) và phát xung loạn giữa chế độ góc và chế độ `µs`.

### 2. Tràn mảng lưu bước (*Step Array Overflow*)
- **Cơ chế trong code gốc:**
  ```cpp
  int servo01SP[50], servo02SP[50], servo03SP[50], servo04SP[50], servo05SP[50], servo06SP[50];
  ...
  if (dataIn.startsWith("SAVE")) {
    servo01SP[index] = servo1PPos;
    ...
    servo06SP[index] = servo6PPos;
    index++;
  }
  ```
- **Phân tích bộ nhớ & biên (`TEST 4`):**
  - 6 mảng × 50 phần tử × 2 byte (`int` 16-bit trên AVR) = **`600 byte` SRAM** (chiếm 29.3% tổng 2048 byte SRAM của Arduino UNO).
  - Các chỉ số hợp lệ là `index = 0 .. 49` (tối đa **50 lần nhấn `SAVE`**).
  - Không có câu lệnh `if (index < 50)` bảo vệ: ở lần nhấn `SAVE` thứ 51 (`index == 50`), chương trình ghi đè trực tiếp sang các biến toàn cục nằm kế sau các mảng `servoXXSP` trong vùng `.bss` (như `index`, `speedDelay`, hoặc bộ đệm đối tượng `String dataIn`), gây sai lệch dữ liệu hoặc treo vi điều khiển.
- **Quy tắc vận hành trên bản gốc:** Không lưu quá **50 bước** trước khi nhấn `RESET`.

### 3. Xử lý dữ liệu Bluetooth (*Bluetooth Data Parsing & Framing*)
- **Cơ chế trong code gốc:** `Bluetooth.setTimeout(1);` kết hợp `dataIn = Bluetooth.readString();`.
- **Kết quả kiểm thử (`TEST 3`):**
  - **Điểm tương thích tốt:** Trong MIT App Inventor, thuộc tính `thumbPosition` của `Slider` thường là số thực dấu phẩy động (ví dụ `"120.0"` hoặc `"93.5"`). Hàm `String::toInt()` (gọi `atol()`) đọc phần chữ số nguyên trước dấu chấm thập phân (`93`), nên lệnh `"s193.5"` vẫn chạy chính xác tới `93°`.
  - **Nguy cơ dính gói (*Packet Concatenation*):** Nếu người dùng vuốt nhanh hai thanh trượt hoặc vuốt liên tục trên một thanh trượt, hai khung truyền tới sát nhau dưới `1 ms` sẽ bị gom chung vào `dataIn`, ví dụ `"s195s2140"` hoặc `"s195s198"`. Khi đó `dataIn.startsWith("s1")` khớp, `toInt()` dừng ở ký tự `'s'` thứ hai (lấy `95`), còn toàn bộ lệnh `"s2140"` / `"s198"` phía sau bị bỏ qua trong chu kỳ đó.
  - **Nguy cơ cắt gói (*Packet Splitting*):** Nếu hệ điều hành Android hoặc liên kết RF Bluetooth SPP chèn khoảng trễ `> 1 ms` giữa chữ `"s11"` và `"20"` của gói `"s1120"`, Arduino sẽ đọc thành 2 lần: lần 1 là `"s11"` (quay nhầm về `1°`!), lần 2 là `"20"` (bị bỏ qua vì không có tiền tố).
  - **Khác biệt `startsWith` vs `==`:** Các lệnh `s1..s6`, `ss`, `SAVE`, `RUN` ở `loop()` dùng `startsWith()`, trong khi `RESET`, `PAUSE`, và `RUN` (bên trong vòng chờ `PAUSE`) lại dùng so sánh bằng tuyệt đối `==` — do đó chuỗi không được phép kèm ký tự `\r` hoặc `\n`.

### 4. Lệnh `SAVE` / `RUN` / `PAUSE` / `RESET` (*Command & State Machine Edge Cases*)
Kiểm tra chi tiết hàm `loop()` và `runservo()` phát hiện **4 hành vi đặc thù**:
1. **Treo cứng (Infinite Loop Lockup) nếu nhấn `RUN` khi mới lưu `0` hoặc `1` bước (`index < 2`):**
   - Trong `runservo()`:
     ```cpp
     while (dataIn != "RESET") {
       for (int i = 0; i <= index - 2; i++) {
         if (Bluetooth.available() > 0) { ... }
         ...
       }
     }
     ```
   - Việc đọc Bluetooth (`Bluetooth.available()`) nằm **bên trong** vòng lặp `for`! Nếu `index == 0` hoặc `index == 1`, biểu thức `0 <= index - 2` sai ngay từ đầu → thân vòng `for` không bao giờ chạy → `dataIn` giữ nguyên giá trị `"RUN"` mãi mãi → vòng `while (dataIn != "RESET")` lặp rỗng vô tận ở tốc độ MHz, làm treo hoàn toàn cánh tay cho tới khi nhấn nút Reset vật lý trên mạch Arduino.
2. **Hành vi trễ khi nhấn `PAUSE` rồi nhấn `RESET` (`TEST 5`):**
   - Khi đang tạm dừng trong `while (dataIn != "RUN")`, nếu người dùng nhấn `RESET`, câu lệnh `if (dataIn == "RESET") break;` chỉ thoát khỏi vòng `while` của `PAUSE`, **không** thoát khỏi vòng `for (int i = 0; i <= index - 2; i++)`.
   - Hệ quả: Cánh tay **sẽ tự chạy tiếp bước `i` hiện tại và toàn bộ các bước còn lại đến hết `index - 2`**, sau đó mới kiểm tra `while (dataIn != "RESET")`, thoát về `loop()`, rồi rơi xuống nhánh `if (dataIn == "RESET")` để `memset` xóa mảng về `0`. Hơn nữa, nếu trong thời gian chạy nốt các bước còn lại đó người dùng vô tình chạm vào thanh trượt `Speed` (`"ss..."`), biến `dataIn` bị ghi đè mất chữ `"RESET"` khiến robot **không dừng mà chạy lặp tiếp**!
3. **Nhảy bước không kiểm soát tốc độ khi quay vòng từ bước cuối về bước đầu (`Wrap-around Jump`) và bước đầu tiên khi nhấn `RUN`:**
   - Vòng `for (int i = 0; i <= index - 2; i++)` nội suy mượt từ `SP[0] -> SP[1]`, `SP[1] -> SP[2]`, ..., `SP[index-2] -> SP[index-1]`.
   - Tuy nhiên **không có đoạn nội suy từ tư thế hiện tại trước khi nhấn `RUN` về `SP[0]`, và cũng không có đoạn nội suy khép vòng từ `SP[index-1]` quay về `SP[0]`**! Khi bắt đầu chu kỳ lặp kế tiếp (`i = 0`), lệnh `servo01.write(servo01SP[0])` đầu tiên sẽ buộc servo phóng ở **tốc độ cơ khí tối đa** từ góc `SP[index-1]` về thẳng `SP[0]`. Giải pháp vận hành trên bản gốc: Khi dạy bước, hãy lưu **bước cuối cùng trùng với bước đầu tiên (`SP[0]`)** để quỹ đạo lặp khép kín mượt mà!
4. **Không đồng bộ lại `servo1PPos..servo6PPos` sau khi thoát `runservo()`:**
   - Trong `runservo()`, code ghi thẳng ra `servo0X.write(j)` mà không cập nhật `servoXPPos`. Sau khi `RESET` quay về điều khiển tay, lần kéo slider đầu tiên sẽ nội suy từ giá trị `servoXPPos` cũ (trước khi bấm `RUN`) thay vì góc thực tế lúc dừng, gây một cú nhảy góc nhỏ ở lần kéo đầu tiên.

### 5. Tốc độ chuyển động (*Movement Speed Control*)
- **Chế độ điều khiển tay (`loop()`):** Độ trễ mỗi độ được gắn cứng cho từng khớp (không chịu ảnh hưởng của biến `speedDelay`):
  - Trục 1 (`Waist`, D5): `20 ms/độ` (~50°/giây)
  - Trục 2 (`Shoulder`, D6): `50 ms/độ` (~20°/giây — chủ ý làm chậm của tác giả vì khớp vai chịu mô-men quán tính lớn nhất)
  - Trục 3..6 (`Elbow`, `Wrist Roll`, `Wrist Pitch`, `Gripper`): `30 ms/độ` (~33.3°/giây)
- **Chế độ tự động (`runservo()`):** Cả 6 servo đều dùng chung một biến `speedDelay` (khởi tạo `20 ms/độ`, cập nhật qua lệnh `"ss<giá_trị>"`). Thanh trượt `Speed` chỉ được đọc ở đầu mỗi bước `i` trong `runservo()` (không đọc ở `loop()` và không đọc khi đang ở giữa vòng `for` của một servo).

### 6. Xung đột giữa các chuyển động (*Motion Concurrency & Blocking Behavior*)
- **Không có xung đột phần cứng PWM:** Cả 6 đối tượng `Servo` trên Arduino UNO dùng chung `Timer1` 16-bit tạo chuỗi xung PWM 50 Hz nền bằng ngắt cứng rất ổn định.*(Lưu ý nhỏ: Ngắt nhận bit của `SoftwareSerial` ở `38400` bps tắt ngắt toàn cục trong vài chục µs mỗi byte nhận về, có thể làm rung nhẹ xung PWM servo ~1–2° nếu gửi dữ liệu Bluetooth dồn dập liên tục).*
- **Tuần tự hoàn toàn (*Sequential Blocking*):**
  - Dù ở chế độ tay hay chế độ `runservo()`, tại một thời điểm **chỉ có đúng 1 servo thay đổi góc**, theo thứ tự cứng `Servo 1 → Servo 2 → Servo 3 → Servo 4 → Servo 5 → Servo 6`. Các khớp không chuyển động đồng thời theo đường thẳng không gian (*coordinated joint interpolation*).
  - Trong khi một servo đang thực hiện vòng lặp `for` + `delay()` (ví dụ quay trục Shoulder 60° mất $60 \times 50\text{ ms} = 3.0\text{ giây}$), vi điều khiển không gọi `Bluetooth.readString()`. Mọi gói tin gửi xuống trong 3 giây đó sẽ nằm chờ trong bộ đệm vòng 64 byte của `SoftwareSerial` (`_SS_MAX_RX_BUFF = 64`) và sẽ bị gom thành một chuỗi dài hoặc tràn mất byte nếu vượt quá 64 ký tự.

### 7. Khởi tạo vị trí ban đầu (*Initial Position & Power-On Transient*)
- **Trình tự trong `setup()` (`TEST 2`):**
  1. `servo01.attach(5)` .. `servo06.attach(10)`: Ngay khi gọi `attach(pin)` mà chưa gọi `write()`, thư viện `Servo` của Arduino tự động phát xung trung tâm mặc định **`1500 µs` (tương ứng góc `90°`)** cho cả 6 servo!
  2. Sau khoảng `delay(20)` ms, chương trình mới gọi `servo01.write(90)`, `servo02.write(150)`, `servo03.write(35)`, `servo04.write(140)`, `servo05.write(85)`, `servo06.write(80)`.
- **Hệ quả thực tế:**
  - Trong `20 ms` đầu tiên sau khi cấp điện, các trục có góc khởi tạo xa `90°` (như Shoulder `150°`, Elbow `35°`, Wrist Roll `140°`) nhận xung ngắn hướng về `90°` rồi lập tức đảo chiều lao ở **tốc độ tối đa** về `150° / 35° / 140°`.
  - Đồng thời, việc cả 6 servo cùng khởi động đột ngột ở cùng một thời điểm tạo ra xung dòng khởi động (*inrush current*) lớn nhất trong toàn bộ quá trình vận hành (sẽ được định lượng bằng con số Ampe cụ thể tại **PHASE 6**).

---

## Phụ lục: Các đoạn mã phòng vệ tham khảo *(Chỉ dùng khi người dùng muốn tự nâng cấp ngoài phạm vi Faithful)*

Để tuân thủ nghiêm ngặt yêu cầu **không tự ý thay đổi thiết kế/logic gốc**, các đoạn vá dưới đây **không** được áp vào `Original_Code` hay `Documented_Code`, mà chỉ ghi lại làm tài liệu kỹ thuật tham khảo:

1. **Chặn tràn mảng 50 bước khi nhấn `SAVE`:**
   ```cpp
   if (dataIn.startsWith("SAVE")) {
     if (index < 50) { // Chặn ghi tràn SRAM khi đã đủ 50 bước
       servo01SP[index] = servo1PPos;
       ...
       index++;
     }
   }
   ```
2. **Chặn treo cứng khi nhấn `RUN` với `< 2` bước:**
   ```cpp
   if (dataIn.startsWith("RUN")) {
     if (index >= 2) { // Cần tối thiểu 2 điểm (i=0 -> i=1) để chạy tự động
       runservo();
     }
   }
   ```
3. **Kẹp biên góc an toàn `constrain(..., 0, 180)` trước vòng lặp `for`:**
   ```cpp
   servo1Pos = constrain(dataInS.toInt(), 0, 180); // Ngăn giá trị >= 544 bị Servo.h hiểu thành micro-giây
   ```
