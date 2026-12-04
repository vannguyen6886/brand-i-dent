# Slide I-Dent: cách làm cho đẹp, chuyên nghiệp, ít phải sửa (v3.3)

Đọc file này TRƯỚC khi tạo deck (Slides artifact). Bộ khuôn: `assets/slides-kit/` (deck.css, build_deck.py, spec.example.json).
Ý tưởng bố cục mục lục, chuyển chương lấy cảm hứng từ cách các guideline thương hiệu doanh nghiệp lớn trình bày (bìa nền xanh đậm có họa tiết, mục lục chia đôi, chuyển chương nền màu); đã chuyển hóa theo vân chính Vòng Chuẩn Xác của I-Dent, không sao chép.

## Quy trình 6 bước
1. **Chốt người xem và 1 thông điệp của cả deck.** Nháp danh sách tiêu đề; đọc riêng các tiêu đề phải kể được câu chuyện (Bối cảnh → Phân tích → Đề xuất → Hành động; deck trình Ban Giám đốc kết bằng slide "Cần duyệt").
2. **Chia 2–5 phần lớn.** Mỗi phần có 1 slide `section` (chuyển phần). Deck dưới 8 slide có thể bỏ phần.
3. **Chọn bố cục** theo bảng dưới; không dùng một bố cục quá 2 slide liền nhau.
4. **Viết spec JSON** (mẫu `spec.example.json`). Mỗi slide có `notes` (lời sẽ nói, 2–4 câu).
5. **Upload logo vàng** `assets/logo/logo-i-dent-gold-cat-sat.png` bằng upload_asset, điền url vào `logo_gold`. Chạy `python3 assets/slides-kit/build_deck.py spec.json OUT_DIR`, gửi `project/deck.json` (đi đầu), `deck.css`, các slide bằng publish_files (patch; liệt kê slide cũ không còn dùng trong `remove`).
6. **Xem lại bằng ảnh thật** (skill artifact-emulator, phím mũi tên phải để qua slide), sửa tràn chữ rồi mới báo. Logo không hiện trong ảnh xem thử: nói rõ khi báo người dùng.

## Cấu trúc deck chuẩn
`cover` → `agenda` (mục lục, tự sinh từ các `section`) → [`section` → 2–4 slide nội dung] × N → `closing` (cần duyệt / việc tiếp theo) → `thanks`.
Mục lục, số phần, số trang, thanh tiến độ ở slide chuyển phần đều **tự sinh**, không điền tay.

## Chuẩn hóa tiêu đề slide
- Mỗi slide nội dung có **2 tầng cố định**: chip phần tự sinh (viên tròn xanh có vân chính thu nhỏ: 2 vòng trắng + cung vàng, kèm `01 · TÊN PHẦN`) và tiêu đề `h2` 60px, đậm, màu xanh thương hiệu `#025899`, giãn chữ âm nhẹ; cùng vị trí mọi slide (khối cao cố định 204px).
- Tiêu đề viết **như câu kết luận**, hoa chữ đầu câu, không dấu chấm cuối. Ưu tiên ≤ 54 ký tự (1 dòng); tối đa 2 dòng, ≤ 100 ký tự.
- Đúng: "Bốn buổi đi từ làm quen đến tự chạy quy trình". Sai: "Lộ trình", "Giới thiệu chương trình".
- "I-Dent" luôn dùng dấu nối không ngắt (đã xử lý trong script).

## Hệ hình ảnh v3.2 (đúng bộ màu I-Dent, đơn giản, hiện đại, tĩnh)
- **CẤM:** không dùng biểu tượng răng dưới bất kỳ dạng nào (icon răng, hình răng, viền dáng răng, clipart nha khoa) trong slide. Đây là yêu cầu cố định của người dùng.
- **Màu:** xanh thương hiệu `#025899` là màu chủ đạo (tiêu đề, bảng, thẻ nhấn); nền tối dùng chuyển sắc trong họ xanh thương hiệu `#0B72C2 → #025899 → #024C88` (sáng, tươi như hero website, không dùng navy đen). Xanh sáng `#1E88D8 → #4FB8F0` chỉ cho số lớn, thanh, icon. Vàng `#DFAA23–#FBF08D` cho tiêu đề bìa, số chương, cung vàng của vân, điểm nhấn nhỏ. Nền nội dung trắng mát `#F5F9FD`, nền nhấn `#EAF4FC`.
- **Vân nền:** dùng **vân chính "Vòng Chuẩn Xác"** (đã duyệt; quy tắc đầy đủ ở `visual.md` mục 8), dựng bằng hàm `precision()`. Vân phụ "Đường Cong Tinh Tế" chỉ dành cho ấn phẩm in cao cấp, không dùng trong slide. Không chuyển động.
- **Phân bổ:** bìa: vân đầy đủ, tâm ở 1/3 phải, cung vàng, dấu "+" định vị, đường chuẩn ngang chỉ chạy ở nửa phải; chuyển phần: vân cắt ở góc trên phải, cung vàng quay vào trong; mục lục/quy tắc: vân trong panel trái; cảm ơn: vân nhỏ hơn; slide kết: vài vòng mờ ở góc trên phải, không cung vàng; trang nội dung: chỉ lưới chấm mờ góc trên phải. Vân KHÔNG được chạm chữ, chân trang, số trang.
- **Bề mặt:** thẻ trắng bo 28–32px, viền mảnh `#E1EAF3`, 1 lớp bóng mềm; trên nền tối dùng thẻ kính `rgba(255,255,255,.10)` + viền `rgba(255,255,255,.24)`. Bảng dựng bằng lưới div: hàng tiêu đề xanh thương hiệu, hàng thường trắng kẻ ngang mảnh.

## Quy tắc logo
- Logo vàng chỉ ở **bìa, slide kết, cảm ơn** (nền xanh). Slide nội dung không lặp logo; nhận diện thể hiện bằng màu, vạch vàng, chân trang.
- Không dùng logo nhiều màu trong deck nền xanh; nếu cần logo trên nền trắng thì dùng bản nhiều màu theo `visual.md`.

## Bảng chọn bố cục (13 loại)
| `type` | Dùng khi | Nội dung tối đa |
|---|---|---|
| `cover` | Bìa, tiêu đề vàng + vân chính Vòng Chuẩn Xác | tiêu đề ≤ 6 từ, 3 thông tin gộp 1 dòng |
| `agenda` | Mục lục, slide 2 | tự sinh |
| `section` | Mở mỗi phần lớn, có thanh tiến độ | số, tiêu đề, 1 câu |
| `stats` | 2–3 con số làm nên luận điểm | 3 số + 1 dòng giải thích |
| `compare` | Trước / sau, hiện tại / đề xuất | 2 cột × 3 dòng |
| `statement` | Thông điệp cần nhớ | 1 câu ≤ 14 từ, `[[chữ]]` nhấn xanh |
| `timeline` | Lộ trình, lịch | 3–5 mốc |
| `cards` | 3–4 nhóm song song có icon | 4 thẻ × (tiêu đề + ≤ 15 từ) |
| `bars` | So sánh số lượng đơn giản | 3–5 thanh |
| `split` | Nguyên tắc, danh sách có thứ tự | 3–5 dòng |
| `table` | Tiêu chí, bảng giá | ≤ 6 dòng × 4 cột |
| `closing` | Cần duyệt, việc tiếp theo | 3 quyết định |
| `thanks` | Cảm ơn, đầu mối liên hệ | 2 dòng liên hệ |

Icon (`x-icon`) chỉ có: Activity Book Chart Chat Check CheckCircle Clock Cloud Code Database Globe GraduationCap Home Key Lightbulb Lightning Link Lock PaperPlane Play Search Settings Star ThumbsUp Tool Trust Users Verified Warning Wrench.

## Tiêu đề bìa và chuyển cảnh
- Tiêu đề bìa dùng dải vàng thương hiệu (`#DFAA23→#FBF08D→#DFAA23`), bán đậm, không viền/bóng/lấp lánh; nếu nơi xuất tệp không giữ chuyển sắc thì dùng vàng phẳng `#DAB249`. Dòng đối tượng trắng; thông tin khóa học trắng dịu, 1 dòng.
- Chuyển cảnh `push` vào chương, `fade` trong chương; nội dung vào lần lượt (`rise`), tổng dưới 1 giây.

## Quy tắc trình bày
- **Một ý một slide.** Quá 6 dòng chữ thì tách slide hoặc đổi sang thẻ, số lớn, bảng; phần giải thích đưa vào ghi chú.
- **Thang chữ** (px): 24 nhãn/chân trang/chip, 28–30 chữ phụ, 32–40 chữ thân, 60 tiêu đề slide, 84–92 câu nhấn và bìa, 176–200 số lớn. Tiêu đề lớn giãn chữ âm (−1 đến −2px). Không dưới 24.
- **Nền:** xanh thương hiệu chuyển sắc có quầng sáng cho bìa, chuyển phần, kết, cảm ơn; xanh nhạt cho 1–2 slide nhấn; trắng mát cho nội dung. Tỷ lệ ~70% sáng, 20% xanh, 10% vàng/cyan. Vàng chỉ làm chữ lớn trên nền tối.
- **Không dùng:** biểu tượng răng (mọi dạng), viền trái màu cho thẻ, emoji, chữ vàng trên nền trắng, bảng kẻ ô sọc vằn, khối xanh phẳng không bóng, CSS riêng lẻ cho từng slide.
- **Số liệu giả lập** ghi "[số liệu mẫu]" trên slide và nói rõ trong câu trả lời.

## Khi cần bố cục mới
Thêm hàm `b_<tên>` vào `build_deck.py` và class vào `deck.css` theo cùng thang chữ, rồi thêm vào bảng chọn bố cục. Bố cục dự kiến bổ sung: ảnh lớn, biểu đồ, trích dẫn.

## Danh sách kiểm trước khi giao
Tiêu đề kết luận, đúng 1 dòng/2 dòng; mục lục khớp số trang; có slide chuyển phần; logo vàng chỉ ở bìa/kết/cảm ơn; không chữ < 24px; không tràn; có ghi chú; số liệu mẫu đã gắn nhãn.
