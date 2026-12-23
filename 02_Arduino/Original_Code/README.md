# Original_Code – Mã nguồn Arduino nguyên bản của tác giả

- **Tệp:** [`Arduino_Robot_Arm_Original/Arduino_Robot_Arm_Original.ino`](Arduino_Robot_Arm_Original/Arduino_Robot_Arm_Original.ino)
- **Tác giả gốc:** Dejan, [www.HowToMechatronics.com](https://howtomechatronics.com/projects/diy-arduino-robot-arm-with-smartphone-control/)
- **Số dòng:** 314 dòng
- **SHA-256:** `6647a646a600a89d170c451a749cbc3365d6197a92d9e0b5136c20a03166f3c1`
- **Ngày thu thập:** 2026-12-23

## Quy tắc bất biến
Tệp này được trích xuất nguyên văn 100% từ khối mã hoàn chỉnh cuối bài viết gốc. **Tuyệt đối không chỉnh sửa bất kỳ ký tự, chú thích hay logic nào trong thư mục `Original_Code/`.**

Phiên bản chú thích tiếng Việt (`Documented_Code/`) và tài liệu phân tích giao thức/lỗi biên sẽ được bổ sung ở **PHASE 3**.

## Kết quả kiểm chứng biên dịch (PHASE 1)
Công cụ: `arduino-cli 1.6.1`, core `arduino:avr@1.8.8`, thư viện `Servo@1.3.0`, `SoftwareSerial@1.0`.

| Bo mạch (`--fqbn`) | Flash sử dụng | SRAM sử dụng | Kết quả | Ghi chú kỹ thuật |
|---|---|---|---|---|
| `arduino:avr:uno` | 8 472 / 32 256 B (26%) | 868 / 2 048 B (42%) | PASS (0 warning từ sketch) | Bo mạch chuẩn đúng theo sơ đồ đấu nối gốc |
| `arduino:avr:mega` | 9 674 / 253 952 B (3%) | 979 / 8 192 B (11%) | Biên dịch PASS (nhưng **lưu ý chân D3**) | Chân D3 trên Mega2560 không hỗ trợ ngắt PCINT cho `SoftwareSerial` RX — xem phân tích tại [`REPRODUCIBILITY_ANALYSIS.md`](../../01_Documentation/00_Source_Research/REPRODUCIBILITY_ANALYSIS.md) |
