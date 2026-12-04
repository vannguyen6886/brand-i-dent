# Chuẩn tài liệu Word I-Dent

Dùng kèm skill `docx`. Có 2 cách làm:
- **Tạo mới:** mở template `assets/templates/IDent_Template_A4.docx` (đã có sẵn bìa, header, footer, khung trích dẫn, khối kết luận, bảng, font nhúng), thay nội dung, giữ cấu trúc.
- **Áp chuẩn cho file có sẵn:** chạy
  `python3 scripts/apply_brand_docx.py input.docx output.docx --title "TÊN TÀI LIỆU" --footer "Tài liệu nội bộ"`
  Script tự làm: khổ A4 và co giãn bảng theo vùng chữ; header mới (logo nhiều màu bên trái, tên tài liệu bên phải, dải gradient); footer "Nha khoa I-Dent | … | Trang X / Y"; trang đầu không header/footer (nếu có `--cover`); "I-Dent" không ngắt dòng; dòng bảng không bị cắt ngang trang; màu heading và theme theo thương hiệu; nhúng font Inter. Script **không** thay đổi nội dung chữ và không dựng lại bìa hay các khối nhấn. Phần đó làm tay theo quy chuẩn dưới đây.

Sau khi tạo file: chạy `scripts/brand_check.py`, rồi xuất PDF bằng LibreOffice và xem ảnh từng trang (theo hướng dẫn skill docx).

## Quy chuẩn
| Hạng mục | Chuẩn |
|---|---|
| Khổ giấy | A4 (11906 × 16838 dxa). Lề trái/phải 1,75 cm (992), trên 2,2 cm (1247), dưới 2 cm (1134), header/footer cách mép 0,8 cm (454) |
| Vùng chữ | 9922 dxa. Bảng rộng đúng bằng vùng chữ |
| Bìa | Một bảng 1 ô nền `#025899`, cao gần kín trang (~13300 dxa), căn giữa theo chiều dọc. Logo vàng đồng (rộng ~8,8 cm), tiêu đề Inter Bold 23 pt màu gold, chữ phụ trắng, dòng phiên bản `#D6E6F0`. Đáy khối là dải gradient (dòng cao 70 dxa). Bìa không có header/footer (`titlePg` + header/footer trang đầu để trống) |
| Header | Một dòng: logo nhiều màu (cao ~1,1 cm, rộng ≥ 2,2 cm) bên trái; tab phải ở vị trí 9922; tên tài liệu chữ hoa, Inter Bold 7,5 pt, `#025899`. Dòng dưới: ảnh gradient rộng 9922, cao 28 dxa |
| Footer | Viền trên `#D5DCE3`. Trái: "**Nha khoa I‑Dent** \| [mức lưu hành]". Phải: "Trang X / Y" (trường PAGE, NUMPAGES). Inter 7,5 pt, `#6B7785` |
| Mức lưu hành | Nội bộ: "Tài liệu nội bộ – Không phát hành ra bên ngoài". Đối ngoại: bỏ dòng này, có thể thay bằng hotline hoặc website |
| Heading | H1 16 pt, H2 13 pt, H3 11 pt; Inter Bold `#025899`; `keepNext` |
| Thân bài | Inter 10,5 pt `#2B2B2B`, giãn dòng ~1,3, cách đoạn sau 6 pt |
| Banner phân đoạn | Bảng 1 ô nền `#025899`, nhãn nhỏ gold ("BƯỚC 1", "PHẦN 2"), tiêu đề trắng 20–22 pt, mô tả `#D6E6F0`, dải gradient ở đáy |
| Khung trích dẫn | Bảng 1 cột: dòng 1 là dải gradient (cao 56 dxa, lề ô = 0); dòng 2 nền `#EAF6FF`, lề ô 160/260, chữ nghiêng đậm `#025899` |
| Khối kết luận / nguyên tắc | Như khung trích dẫn nhưng nền `#E4F4FF`, có tiêu đề in hoa đậm `#025899` |
| Bảng dữ liệu | Header `#025899` chữ trắng Bold 9 pt, lặp lại khi sang trang (`tblHeader`); dòng xen kẽ `#EAF6FF`; không viền dọc; mọi dòng đặt `cantSplit` |
| "I-Dent" | `<w:t>…I</w:t><w:noBreakHyphen/><w:t>Dent…</w:t>` |
| Font | Nhúng Inter Regular/Bold/Italic/BoldItalic (TrueType, có trong `assets/fonts/`), bật `embedTrueTypeFonts`. Cần Word 2019 trở lên hoặc Microsoft 365 để hiển thị font nhúng |

## Cách dựng dải gradient trong Word
Word không tô gradient cho viền hay nền ô, nên dải gradient là một dòng bảng chứa ảnh:
```xml
<w:tr><w:trPr><w:cantSplit/><w:trHeight w:val="56" w:hRule="exact"/></w:trPr>
  <w:tc><w:tcPr><w:tcW w:type="dxa" w:w="9922"/>
    <w:tcMar><w:top w:w="0" w:type="dxa"/><w:start w:w="0" w:type="dxa"/><w:bottom w:w="0" w:type="dxa"/><w:end w:w="0" w:type="dxa"/></w:tcMar></w:tcPr>
    <w:p><w:pPr><w:keepNext/><w:spacing w:before="0" w:after="0" w:line="56" w:lineRule="exact"/></w:pPr>
      <w:r><!-- ảnh inline gold-gradient.png: cx = 9922*635, cy = 56*635 EMU --></w:r></w:p></w:tc></w:tr>
```
Với docx-js: dùng một `TableRow` có `height: {value: 56, rule: EXACT}`, ô có margins 0, chứa `ImageRun` kích thước theo pixel tương ứng.

## Cấu trúc nội dung theo loại tài liệu
- **Trình Ban Giám đốc:** Tóm tắt điều hành (vấn đề, đề xuất, cần duyệt gì) → Kết quả chính → Vấn đề, nguyên nhân → Đề xuất → Kế hoạch triển khai → Rủi ro, nguồn lực → Kiến nghị. Đặt khối kết luận ngay trang 2.
- **Tài liệu dài (> 10 trang):** thêm mục lục tự động sau bìa; có thể thêm bảng kiểm soát tài liệu (phiên bản, người soạn, người duyệt, ngày hiệu lực).
- **Hồ sơ năng lực / proposal đối ngoại:** Giới thiệu 30 giây → 4 điểm khác biệt và bằng chứng → Đội ngũ → Đối tác, chứng nhận → Đề xuất hợp tác → Liên hệ (lấy từ `business-info.md`).
