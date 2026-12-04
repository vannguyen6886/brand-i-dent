# Hệ nhận diện hình ảnh I-Dent

## Mục lục
1. Màu sắc: vai trò và mã
2. Độ tương phản (đã đo)
3. Màu biểu đồ và trạng thái KPI
4. Font và thang chữ
5. Logo
6. Gradient vàng đồng
7. Hình ảnh và biểu tượng
8. Vân nền nhận diện (đã duyệt)

---

## 1. Màu sắc (nguồn: CSS website nhakhoaident.com)

Mỗi vai trò chỉ một mã màu, để mọi sản phẩm đồng nhất.

| Vai trò | Mã | Dùng cho |
|---|---|---|
| Xanh chủ đạo | `#025899` | Tiêu đề, header bảng, nền bìa và banner, nút, chữ nhấn |
| Vàng đồng (gold) | `#DFAA23` | Đường nhấn, con số nổi bật trên nền xanh, icon. **Không dùng cho chữ trên nền trắng** |
| Vàng sáng | `#FBF08D` | Chỉ dùng trong gradient |
| Gradient vàng đồng | `#DFAA23 → #FBF08D → #DFAA23` (90°) | Nút CTA, đường viền nhấn, dải dưới header, đáy banner |
| Nền chính | `#FFFFFF` | Nền trang, nền slide nội dung |
| Nền khối | `#E4F4FF` | Hộp nội dung, khối kết luận, khối "Nguyên tắc" |
| Nền phụ | `#EAF6FF` | Dòng xen kẽ trong bảng, khung trích dẫn |
| Chữ thân bài | `#2B2B2B` | Mọi đoạn văn |
| Chữ phụ | `#6B7785` | Chú thích, header/footer, nguồn dữ liệu |
| Đường kẻ mảnh | `#D5DCE3` | Viền bảng nhạt, đường phân cách footer |
| Khuyến mãi | `#BD0000` (web có thể gradient sang `#FF1F1F`) | Chỉ dùng cho ưu đãi, tối đa 1 điểm nhấn mỗi ấn phẩm |

**Tỷ lệ gợi ý:** trắng/xanh nhạt ~70%, xanh `#025899` ~20%, vàng đồng ~10%.

## 2. Độ tương phản (đo theo công thức WCAG)

| Chữ / nền | Tỷ lệ | Kết luận |
|---|---|---|
| Trắng trên `#025899` | 7,35 : 1 | Đạt mọi cỡ chữ |
| `#025899` trên trắng | 7,35 : 1 | Đạt mọi cỡ chữ |
| `#2B2B2B` trên trắng | 14,2 : 1 | Đạt |
| `#2B2B2B` trên `#E4F4FF` | 12,6 : 1 | Đạt |
| `#6B7785` trên trắng | 4,56 : 1 | Đạt cho chữ thường (ngưỡng 4,5) |
| Gold `#DFAA23` trên `#025899` | 3,47 : 1 | **Chỉ dùng cho chữ lớn**: từ 18 pt, hoặc từ 14 pt in đậm (tiêu đề bìa, con số lớn) |
| Gold `#DFAA23` trên trắng | 2,12 : 1 | **Không đạt.** Không dùng chữ vàng trên nền trắng; chỉ dùng làm đường kẻ hoặc icon trang trí |
| Vàng sáng `#FBF08D` trên `#025899` | 6,28 : 1 | Đạt (nếu cần chữ vàng nhỏ trên nền xanh) |

## 3. Màu biểu đồ và trạng thái KPI

**Màu phân loại** (dùng theo thứ tự; tất cả đạt ≥ 3:1 trên nền trắng):

| Thứ tự | Mã | Ghi chú |
|---|---|---|
| 1 | `#025899` | Chuỗi chính, luôn là I-Dent hoặc kỳ hiện tại |
| 2 | `#A87C12` | Vàng đồng đậm cho biểu đồ (gold gốc quá nhạt trên nền trắng) |
| 3 | `#1B8A7A` | Xanh ngọc |
| 4 | `#7A8B99` | Xám xanh, cho kỳ trước hoặc mức tham chiếu |
| 5 | `#3A7DC0` | Xanh trung |
| Khác | `#C5CDD5` | Nhóm "Khác", "Còn lại" |

Quy tắc biểu đồ: tối đa 5 chuỗi; nhấn chuỗi quan trọng bằng màu 1, phần còn lại có thể dùng màu 4. Nền trắng, lưới `#E6EBF0`, chữ trục `#6B7785`, font Inter. Mỗi biểu đồ có tiêu đề là một câu kết luận (ví dụ "Lead Implant tăng 18% so với tháng 10") và ghi nguồn dữ liệu.

**Màu trạng thái KPI:**

| Trạng thái | Chữ / biểu tượng | Nền ô |
|---|---|---|
| Đạt | `#1F7A4D` | `#E8F5EE` |
| Cảnh báo | `#B7791F` | `#FFF4D6` |
| Không đạt | `#C62828` | `#FDECEA` |

Luôn kèm chữ hoặc ký hiệu (✓ ! ✗), không để màu là tín hiệu duy nhất.

## 4. Font và thang chữ

**Inter** cho tất cả (giống website), có đủ dấu tiếng Việt, giấy phép SIL OFL. File font TrueType đã có trong `assets/fonts/` để nhúng vào Word. Trên máy không có Inter và file không nhúng font được: dùng Arial.

| Cấp | Word (pt) | Slide (pt) | Web (px) | Kiểu |
|---|---|---|---|---|
| Tiêu đề bìa | 22–26 | 36–44 | 40–48 | Bold, gold trên nền xanh |
| H1 | 16 | 28–32 | 32 | Bold, `#025899`, chữ hoa với tiêu đề phần |
| H2 | 13 | 22–24 | 24 | Bold, `#025899` |
| H3 | 11 | 18 | 18 | SemiBold/Bold, `#025899` |
| Thân bài | 10,5 | 16–18 | 16 | Regular, `#2B2B2B`, giãn dòng 1,3 |
| Bảng | 9 | 12–14 | 14 | Regular; header bảng Bold trắng trên `#025899` |
| Chú thích, nguồn | 8 | 10–12 | 12 | Regular, `#6B7785` |
| Số liệu nổi bật | 20–28 | 40–60 | 40+ | Bold, `#025899` (trên trắng) hoặc gold (trên xanh) |

## 5. Logo

**Quyết định của người dùng (03/12/2026):**
- **Logo chính: bản vàng đồng.** Chỉ đặt trên nền xanh `#025899` trơn: bìa tài liệu, slide bìa / phân đoạn / kết, banner, ấn phẩm cao cấp, sự kiện.
- **Logo phụ: bản nhiều màu.** Đặt trên nền trắng hoặc xanh nhạt: header tài liệu, slide nội dung, bảng giá, mạng xã hội, tài liệu y khoa.

| File (`assets/logo/`) | Bản | Kích thước | Dùng khi |
|---|---|---|---|
| `logo-i-dent-gold-cat-sat.png` | Vàng đồng, cắt sát | 2004×1184 | Mặc định cho bìa, slide bìa, banner nền xanh |
| `logo-i-dent-nhieu-mau-cat-sat.png` | Nhiều màu, cắt sát | 2004×1184 | Mặc định cho header, slide nội dung, nền trắng |
| `logo-i-dent-gold.png` | Vàng đồng, khung vuông | 2400×2400 | Ảnh vuông, avatar trên nền xanh |
| `logo-i-dent-nhieu-mau.png` | Nhiều màu, khung vuông | 2400×2400 | Avatar, ảnh vuông nền trắng |

Tất cả là PNG nền trong suốt, file gốc do chủ doanh nghiệp cung cấp. Tỷ lệ bản cắt sát ≈ 1,69 : 1.

**Quy tắc sử dụng:**
- **Cỡ tối thiểu:** rộng 22 mm khi in, 110 px trên màn hình. Nhỏ hơn thì chữ "NHA KHOA I-DENT" không còn đọc được.
- **Khoảng trống:** chừa quanh logo tối thiểu bằng 1/4 chiều cao logo, không đặt chữ hay hình khác vào vùng này.
- Không kéo méo, không đổi màu, không thêm bóng hay viền, không xoay.
- Không đặt logo vàng đồng trên nền trắng (chìm, khó đọc). Không đặt logo lên ảnh rối, vì chưa có bản logo trắng.
- Logo I-Dent luôn lớn hơn và đứng trước logo chứng nhận, đối tác.
- Chèn file thật, không vẽ lại bằng chữ, SVG hay hình khối.
- HTML, artifact: nhúng base64 hoặc upload thành asset, không trỏ đường dẫn trên máy.

**Đang thiếu** (cần team thiết kế bổ sung): bản vector SVG/PDF, bản trắng (cho nền ảnh hoặc nền tối khác `#025899`), bản đơn sắc (in đen trắng), bản biểu tượng không chữ (favicon, avatar nhỏ).

## 6. Gradient vàng đồng

- Web/HTML: `background: linear-gradient(90deg, #DFAA23 0%, #FBF08D 50%, #DFAA23 100%);`
- Word, PowerPoint, Excel: không tô gradient được cho viền và ô. Dùng ảnh `assets/gold-gradient.png` (2400×24 px) kéo giãn thành dải mỏng. Cách dựng trong Word xem `format-word.md`.
- Dùng cho: dải dưới header, cạnh trên khối kết luận và khung trích dẫn, đáy banner, nút CTA, đường nhấn dưới tiêu đề slide.
- Không dùng gradient làm nền diện rộng hay làm màu chữ thân bài.

## 7. Hình ảnh và biểu tượng

- **Ưu tiên ảnh thật:** bác sĩ thật, đội ngũ thật, cơ sở thật, khách hàng thật. Ảnh khách hàng phải **có đồng ý bằng văn bản**.
- Bác sĩ trưởng khoa xuất hiện trong ảnh chính của chi nhánh và của dịch vụ mình phụ trách.
- Phong cách: sáng, sạch, tông trắng – xanh, ánh sáng tự nhiên; y khoa hiện đại nhưng không phô trương.
- Tránh: ảnh lâm sàng gây khó chịu (máu, vết mổ cận cảnh) trên kênh đại chúng; ảnh stock người nước ngoài làm đại diện khách I-Dent; ảnh trước – sau khi chưa có đồng ý hoặc dễ hiểu thành cam kết kết quả.
- Icon: nét mảnh (line icon) đồng bộ, màu `#025899` hoặc gold trên nền xanh; không trộn nhiều phong cách icon trong một ấn phẩm.
- **Không dùng biểu tượng răng** (icon răng, hình răng, viền dáng răng, clipart nha khoa) làm họa tiết, biểu trưng hay icon trang trí. Đây là yêu cầu cố định của người dùng.

## 8. Vân nền nhận diện (đã duyệt 03/12/2026)

| Vai trò | Tên | Mô tả | Dùng cho |
|---|---|---|---|
| **Vân chính** | **Vòng Chuẩn Xác** | Vòng đồng tâm nét mảnh; vòng thứ 3 có thang vạch như mặt đồng hồ đo; 1 cung vàng trên vòng thứ 4 kết thúc bằng điểm sáng; tâm là 1 chấm nhỏ; vài dấu "+" định vị và đường chuẩn mảnh | Slide, website, phông sự kiện, bìa tài liệu, mạng xã hội, mọi ấn phẩm mặc định |
| **Vân phụ** | **Đường Cong Tinh Tế** | Chùm khoảng 30 đường mảnh uốn cong từ góc dưới trái lên góc trên phải, mờ dần hai đầu, xen 1 sợi vàng | Ấn phẩm in cao cấp: thư mời, danh thiếp, bìa hồ sơ năng lực, quà tặng |

**Ý nghĩa vân chính:** chuẩn mực điều trị (ISO 9001 × AACI) và công nghệ số (CAD/CAM, quét 3D); cảm giác chính xác, sang như đồng hồ cao cấp.

**Quy tắc vân chính**
- Đặt tâm vòng ở khoảng 1/3 phải khổ ngang (hoặc 1/3 trên khổ đứng), hoặc cắt ở một góc; không đặt sau khối chữ, không để vòng đậm chạy qua chữ.
- Chỉ **1 cung vàng** mỗi bố cục, luôn nằm trên vòng ngay ngoài vòng có thang vạch; xoay góc cung tùy bố cục để cung nằm trong khổ.
- Nền xanh thương hiệu: nét trắng, độ mờ 10–55% giảm dần ra ngoài. Nền trắng: nét xanh `#025899` mờ. Không đổi sang màu khác.
- Khổ nhỏ (chip, avatar, icon): rút còn 2 vòng + cung vàng + chấm tâm.
- Không thêm sóng, sao, quầng sáng lớn, hành tinh hay chuyển động.

**Quy tắc vân phụ:** chùm đường luôn đi từ góc dưới trái lên trên phải; chỉ 1 sợi vàng ở khoảng 1/3 chùm tính từ dưới; không cắt qua chữ; không dùng chung với vân chính trên cùng một trang.

**Tệp có sẵn:** `assets/patterns/` (SVG vector, phóng to không vỡ): khổ 16:9, vuông, A4 đứng, danh thiếp × nền xanh/nền trắng cho cả 2 vân; tạo khổ khác bằng `assets/patterns/pattern_gen.py` (hàm `make(pa, W, H, 'dark'|'light')`, pa=1 vân chính, pa=2 vân phụ). Trong slide, vân chính dựng sẵn trong `assets/slides-kit/build_deck.py` (hàm `precision()`).

