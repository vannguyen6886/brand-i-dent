# Lịch sử phiên bản – skill Brand I-Dent

## v3.3 – 03/12/2026
- Chốt vân nền nhận diện: vân chính "Vòng Chuẩn Xác", vân phụ "Đường Cong Tinh Tế" (ấn phẩm in cao cấp). Quy tắc ở `visual.md` mục 8; thêm quy tắc cấm biểu tượng răng vào `visual.md` mục 7.
- Thêm `assets/patterns/`: 16 tệp SVG (2 vân × 4 khổ × nền xanh/trắng) và `pattern_gen.py` để tạo khổ khác.
- Bộ khuôn slide dùng vân chính (hàm `precision()`), chip phần dùng vân chính thu nhỏ.

## v3.2 – 03/12/2026
- Bỏ hoàn toàn biểu tượng răng (yêu cầu cố định: không dùng biểu tượng răng trong slide), bỏ sóng và chuyển động của họa tiết.
- Hệ vân mới "I-D": viền chữ D lồng nhau + vạch vàng chữ I, tĩnh, nét mảnh; trang nội dung chỉ còn lưới chấm mờ.

## v3.1 – 03/12/2026
- Đưa màu về đúng bộ thương hiệu: nền tối chuyển sắc trong họ xanh `#025899` (sáng, kiểu website), tiêu đề xanh thương hiệu, bỏ navy đậm.
- Bỏ biểu tượng quỹ đạo; thay bằng hệ vân I-Dent: viền răng mềm lồng nhau + dải sóng nhiều nét + lưới chấm + điểm nhấn vàng.

## v3.0 – 03/12/2026
- Hệ hình ảnh slide v3 "thời AI": nền tối navy có quầng sáng, nền nội dung trắng mát có vân chìm; sắc độ công nghệ xanh → cyan cho số lớn, thanh, icon; thẻ bo góc đổ bóng mềm; thẻ kính trên nền tối.
- Dấu ấn nha khoa: dấu răng I-Dent ở tâm biểu trưng bìa, trong chip phần mỗi slide, và dấu chìm góc slide.
- Tiêu đề navy 60px giãn chữ âm; chip phần thay vạch vàng; số trang dạng viên tròn; bảng dựng lại bằng lưới (bỏ kẻ ô, sọc vằn); slide kết dạng 3 thẻ ngang; so sánh có mũi tên chuyển trạng thái.

## v2.4 – 03/12/2026
- Thay sơ đồ có tên công ty bằng Biểu trưng Quỹ đạo dạng ẩn dụ: 1 chấm tâm + 4 quỹ đạo, mỗi quỹ đạo 1 hành tinh, không chữ, phong cách vòng công nghệ (vạch chia, cung sáng, vân chìm). Hành tinh chuyển động chậm trên bìa.

## v2.3 – 03/12/2026
- Thay họa tiết vòm bằng Quỹ đạo I-Dent Group (5 hình tròn: tâm + 4 đơn vị, quỹ đạo elip nghiêng); nhãn tự tránh quỹ đạo. Chỉ bìa có chuyển động; chuyển phần dùng cung mảnh; trang cảm ơn dùng bản tĩnh nhỏ.
- Tiêu đề bìa chuyển sang vàng thương hiệu (dự phòng vàng phẳng `#DAB249`); 3 thông tin khóa học gộp 1 dòng.

## v2.2 – 03/12/2026
- Làm lại bộ khuôn slide: bìa vòm cung hàm có cung vàng chuyển động; slide 2 là mục lục tự sinh; slide chuyển phần riêng cho mỗi phần lớn kèm thanh tiến độ; tiêu đề chuẩn hóa 2 tầng (nhãn phần + h2); logo vàng chỉ ở bìa, kết, cảm ơn.
- 13 bố cục (thêm agenda, compare, bars, thanks); deck mẫu chuẩn 15 slide trong `spec.example.json`.
- Viết lại `slide-playbook.md`: cấu trúc deck chuẩn, quy tắc tiêu đề, quy tắc logo, danh sách kiểm.

## v2.1 – 03/12/2026
- Thêm bộ khuôn slide `assets/slides-kit/` (CSS, 9 bố cục, `build_deck.py` dựng deck từ spec JSON) và `references/slide-playbook.md`: quy trình 6 bước, bảng chọn bố cục, thang chữ, chuyển cảnh, ghi chú người nói. Lý do: bản slide đầu trông phẳng, nhiều khoảng trống, thiếu điểm nhấn.

## v2.0 – 03/12/2026
- Lấy Bộ định vị thương hiệu (10/2026, Ban Giám đốc duyệt) làm nguồn chuẩn; thứ tự ưu tiên nguồn rõ ràng.
- Tính cách đổi thành Chuyên gia – Chuẩn mực – Chính trực – Tận tâm (theo bộ định vị).
- Sửa dữ kiện sai của v1: bỏ "15+ Tiến sĩ", "100% thiết bị châu Âu và Mỹ"; dùng kho bằng chứng và câu chuẩn nguyên văn.
- Hai chế độ Nội bộ / Đối ngoại do người dùng chỉ định.
- Từ ngữ tuyệt đối: người dùng quyết định; Claude cảnh báo riêng trong câu trả lời, không ghi vào sản phẩm.
- Thêm pháp lý quảng cáo: Thông tư 12/2026/TT-BVHTTDL, Nghị định 342/2025 Điều 9 (thông tin bắt buộc).
- Tách cấu trúc: SKILL.md lõi + 9 file tham chiếu.
- Thêm bảng tương phản đã đo, màu biểu đồ, màu trạng thái KPI, thang chữ, cỡ tối thiểu và khoảng trống logo, quy định hình ảnh.
- Thêm thuật ngữ Việt – Anh (bản đề xuất), ví dụ đúng / sai theo kênh, giọng nội bộ trình Ban Giám đốc.
- Thêm thông tin cơ sở (3 chi nhánh, GPHĐ, hotline) và danh sách điểm lệch trên website.
- Thêm template Word A4, PowerPoint 16:9, Excel báo cáo; font Inter để nhúng.
- Thêm script: brand_check.py (tự kiểm tra), apply_brand_docx.py (áp chuẩn cho file Word có sẵn).

## v1.1 – 03/12/2026
- Đóng gói logo; quy tắc logo theo nền; "I-Dent" không ngắt dòng; gradient vàng đồng; quy chuẩn Word A4.

## v1.0 – 03/12/2026
- Bản đầu: màu, font, logo, giọng văn cơ bản theo website và phỏng vấn.
