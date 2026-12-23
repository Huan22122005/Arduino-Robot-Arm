# CHANGELOG

Mọi thay đổi qua từng giai đoạn (PHASE 1 → PHASE 7) và mọi khác biệt so với tài liệu/mã nguồn gốc (nếu có trong các bản mở rộng tách biệt) đều được ghi nhận tại đây. Bản gốc (`02_Arduino/Original_Code/`) **không bao giờ** bị chỉnh sửa hoặc ghi đè.

---

## [0.1.0] - 2026-12-23 — PHASE 1: Research and Resource Collection

### Added
- Khởi tạo repository private `Huan22122005/Arduino-Robot-Arm` với đầy đủ cấu trúc 10 thư mục chuẩn (`01_Documentation` .. `10_Validation`).
- Thu thập và lưu trữ nguyên trạng bản trích nội dung bài viết gốc tại `01_Documentation/00_Source_Research/source_snapshot/article_en_2026-12-23.md`.
- Thu thập đầy đủ 14 hình ảnh kỹ thuật gốc độ phân giải gốc từ bài viết vào `09_Images/original/` kèm bảng băm kiểm tra `SHA256SUMS` và danh mục `09_Images/README.md`.
- Trích xuất nguyên văn mã nguồn Arduino hoàn chỉnh (314 dòng, SHA-256: `6647a646a600a89d170c451a749cbc3365d6197a92d9e0b5136c20a03166f3c1`) vào `02_Arduino/Original_Code/Arduino_Robot_Arm_Original/Arduino_Robot_Arm_Original.ino` và kiểm chứng biên dịch thành công trên `arduino:avr:uno` và `arduino:avr:mega` bằng `arduino-cli` 1.6.1 (`Servo` 1.3.0).
- Lập hồ sơ kiểm kê nguồn `01_Documentation/00_Source_Research/SOURCE_INVENTORY.md`.
- Lập phân tích khả năng tái tạo, phân loại nguồn gốc dữ liệu (`[A]`, `[C]`, `[I]`, `[D]`, `[M]`, `[?]`), mâu thuẫn tài liệu và 10 phát hiện kỹ thuật trên mã nguồn tại `01_Documentation/00_Source_Research/REPRODUCIBILITY_ANALYSIS.md`.
- Lập kế hoạch triển khai 7 giai đoạn tại `01_Documentation/PROJECT_PLAN.md`.
- Lập báo cáo kiểm định chất lượng ban đầu tại `10_Validation/VALIDATION_REPORT.md`.

### Blocked / Open Items Recorded
- Gói CAD/STL gốc (`Arduino Robot Arm - STL Files.zip` gồm 10 file STL + `Robotic Arm 3D Model.STEP`) trên Cults3D bị chặn bởi cổng chống bot Cloudflare / yêu cầu tài khoản tải hợp pháp → cần người dùng cung cấp vào `07_3D_Models/Original_Source/` trước khi thực hiện PHASE 4 & PHASE 5.
- Tệp dự án MIT App Inventor gốc (`?wpdmdl=4911`, 24.85 KB) trên HowToMechatronics bị khóa quyền tải thành viên → cần người dùng cung cấp vào `03_Android_App/Original/` để xác nhận `MinValue`/`MaxValue` từng slider.
