---
name: "brand-i-dent"
description: Bộ nhận diện và nền tảng thương hiệu Nha khoa I-Dent (định vị, thông điệp, câu chuẩn, kho bằng chứng, giọng văn, màu, font, logo, template Word/PPT/Excel, công cụ tự kiểm tra). Dùng cho mọi sản phẩm làm cho hoặc nói về Nha khoa I-Dent, cả nội bộ (báo cáo, tờ trình cho Ban Giám đốc, kế hoạch, SOP, KPI) lẫn đối ngoại (bài đăng, quảng cáo, landing page, hồ sơ năng lực, proposal đối tác, bảng giá, kịch bản tư vấn, email, PR, nội dung tiếng Anh cho Việt kiều). Dùng ngay cả khi người dùng chỉ nhắc "I-Dent", "nha khoa I-Dent", "nhakhoaident", tên chi nhánh Bình Thạnh/Quận 5/Gò Vấp, tên bác sĩ I-Dent, ISO 9001 × AACI, Straumann, hoặc nhờ làm slide, tài liệu, nội dung cho phòng khám mà không nói rõ "thương hiệu". Không dùng cho Metadent (thương hiệu bán lẻ riêng).
---

# Brand I-Dent v2.1

**Phiên bản 2.1, 03/12/2026.** Người phụ trách: Giám đốc Marketing. Rà soát hằng quý hoặc khi bộ định vị thay đổi.

## Nguồn sự thật, theo thứ tự ưu tiên

1. Chỉ đạo trực tiếp của người dùng trong cuộc trò chuyện.
2. Quy tắc người dùng đã chốt sau bộ định vị (ghi ở mục "Quyết định bổ sung" bên dưới).
3. **Bộ định vị thương hiệu Nha khoa I-Dent** (10/2026, Ban Giám đốc phê duyệt). Đây là nguồn chuẩn về câu chữ. Bản gốc: https://docs.google.com/document/d/1gTqgiDsjt4-QY3QlzfHe9b74LpsyQizUE-XLYL9WGvs. Nội dung đã trích vào `references/`.
4. Đề án Nền tảng thương hiệu 2026 (09/2026): dùng làm bối cảnh chiến lược. Nếu lệch với bộ định vị, theo bộ định vị.

Nếu có kết nối Google Drive, có thể mở bản gốc để kiểm tra bản mới nhất khi cần câu chữ chính xác cho nội dung đối ngoại quan trọng.

### Quyết định bổ sung (người dùng chốt 03/12/2026)
- **Logo vàng đồng là logo chính, chỉ đặt trên nền xanh `#025899`. Logo nhiều màu là logo phụ, đặt trên nền trắng hoặc xanh nhạt.** Quy tắc này thay mục 9.4 của bộ định vị (mục đó ghi "bản màu cho mọi ấn phẩm").
- **"I-Dent" luôn nằm liền trên một dòng**, không để "I-" ở dòng trên và "Dent" ở dòng dưới.
- **Đường nhấn vàng đồng dùng gradient** `#DFAA23 → #FBF08D → #DFAA23`, giống nút CTA trên website.
- **Từ ngữ tuyệt đối** ("đầu tiên", "duy nhất", "số 1", "tốt nhất"…): người dùng chủ động quyết định. Claude không tự chặn hay tự sửa. Khi sản phẩm có từ loại này mà nằm ngoài câu chuẩn đã duyệt, Claude **cảnh báo riêng trong câu trả lời, không bao giờ ghi cảnh báo vào sản phẩm.** Chi tiết ở `references/claims.md`.

## Hai chế độ: Nội bộ và Đối ngoại

Người dùng sẽ nói rõ sản phẩm dùng nội bộ hay gửi ra ngoài. Nếu chưa nói, mặc định **Nội bộ** (người đọc là Ban Giám đốc hoặc quản lý) và ghi giả định này trong một dòng ở câu trả lời.

| | Nội bộ | Đối ngoại (khách hàng, đối tác, báo chí) |
|---|---|---|
| Giọng văn | Văn phong quản trị: kết luận trước, dữ kiện, kiến nghị | Theo kênh, xem `references/voice.md` |
| Câu chữ thương hiệu | Dùng tự do để phân tích, đề xuất | Dùng nguyên văn câu chuẩn trong `references/brand-platform.md` và `references/claims.md` |
| Tên đơn vị trong group | Được nhắc Dentmark, I-Tech Lab, Metadent | Chỉ dùng "Nha khoa I-Dent". Labo gọi là "Labo nha khoa I-Dent" |
| Hình thức | Đầy đủ bộ nhận diện | Đầy đủ bộ nhận diện, kèm thông tin bắt buộc nếu là quảng cáo |

## Quy trình làm việc

1. **Xác định chế độ, kênh và người đọc**, rồi đọc file tham chiếu cần thiết (bảng dưới). Không cần đọc hết.
2. **Viết nội dung.** Số liệu, danh hiệu, chứng nhận lấy từ kho bằng chứng (`claims.md`). Không tự tạo con số, không làm tròn lên, không gộp số ca của các bác sĩ.
3. **Dựng hình thức** bằng template có sẵn trong `assets/templates/` nếu có, hoặc theo file định dạng tương ứng. Với file Word đã có sẵn, chạy `scripts/apply_brand_docx.py` để áp chuẩn tự động.
4. **Tự kiểm tra** bằng `python3 scripts/brand_check.py <file> --mode noi-bo|doi-ngoai|quang-cao`. Sửa ngay lỗi hình thức và lỗi sai dữ kiện. Với tuyên bố rủi ro (từ tuyệt đối), giữ nguyên trong sản phẩm và đưa vào khối cảnh báo riêng trong câu trả lời.
5. **Giao sản phẩm**, kèm khối "Lưu ý tuyên bố" nếu có (định dạng ở `claims.md`).

| Cần gì | Đọc |
|---|---|
| Định vị, sứ mệnh, giá trị, tính cách, thông điệp, câu chuẩn, đội ngũ, 10 cam kết | `references/brand-platform.md` |
| Số liệu, chứng nhận, đối tác, câu được dùng / không dùng, pháp lý quảng cáo, cách cảnh báo | `references/claims.md` |
| Giọng văn theo kênh, xưng hô, ví dụ đúng / sai, thuật ngữ Việt-Anh | `references/voice.md` |
| Màu, độ tương phản, màu biểu đồ, font, thang chữ, logo, hình ảnh, vân nền (vân chính, vân phụ) | `references/visual.md` + tệp SVG `assets/patterns/` |
| Địa chỉ, hotline, giấy phép, kênh mạng xã hội | `references/business-info.md` |
| Tài liệu Word | `references/format-word.md` |
| Slide (Slides artifact, PowerPoint, Gamma) | `references/format-slides.md`, và với Slides artifact: `references/slide-playbook.md` + bộ khuôn `assets/slides-kit/` |
| Excel, Google Sheets, dashboard, biểu đồ | `references/format-sheets.md` |
| Mạng xã hội, landing page, HTML, email, Zalo/Viber | `references/format-digital.md` |

## Quy tắc cứng: mọi chế độ

Đây là những điểm sai thì gây hại thật (sai sự thật, mất uy tín, lộ thông tin), nên không có ngoại lệ.

- **Đúng dữ kiện.** Ví dụ: "hơn 15 bác sĩ, phần lớn là bác sĩ chuyên khoa", không phải "hơn 15 tiến sĩ". "Hơn 22.000 ca" là Implant cộng răng sứ, không dùng để nói riêng về Implant. Nếu dữ kiện không có trong kho bằng chứng, hỏi người dùng hoặc ghi rõ `[cần xác nhận]`.
- **Logo đúng nền** (gold trên xanh, nhiều màu trên trắng). Chèn file thật từ `assets/logo/`, không vẽ lại, không kéo méo.
- **"I-Dent" không bị ngắt dòng.** Word dùng `<w:noBreakHyphen/>`, PowerPoint dùng ký tự U+2011, HTML dùng `I&#8209;Dent`.
- **Không lộ dữ liệu nội bộ ra ngoài:** doanh thu, KPI, lương thưởng, tên đơn vị nội bộ, tuyên bố định vị nội bộ (mục 4.2 bộ định vị).
- **Ảnh và thông tin khách hàng** chỉ dùng khi đã có đồng ý. Không nêu tên hay chê cơ sở khác.

## Kiểm tra cuối trước khi giao

- [ ] Đúng chế độ, đúng người đọc, đúng giọng kênh
- [ ] Số liệu và danh hiệu khớp kho bằng chứng, câu chuẩn dùng nguyên văn (với đối ngoại)
- [ ] Màu đúng mã, font Inter (Word: đã nhúng font), thang chữ đúng
- [ ] Logo đúng bản, đúng nền, không méo, đủ khoảng trống, không nhỏ hơn cỡ tối thiểu
- [ ] "I-Dent" không bị ngắt dòng ở mọi vị trí
- [ ] Đối ngoại: không có tên đơn vị nội bộ. Quảng cáo: có khối thông tin bắt buộc
- [ ] Đã chạy `brand_check.py`. Cảnh báo tuyên bố nằm trong câu trả lời, không nằm trong sản phẩm

## Việc còn mở (nhắc người dùng khi liên quan)
- Bộ định vị mục 9.4 cần cập nhật theo quy tắc logo mới.
- Tên thương hiệu và câu chuẩn tiếng Anh trong `voice.md` là bản đề xuất, chờ Giám đốc Marketing chốt.
- Cần bổ sung: logo vector (SVG/PDF), bản trắng, bản biểu tượng (giao team thiết kế); phạm vi chuyên môn theo giấy phép của từng chi nhánh.
- Website đang có số liệu lệch với bộ định vị (xem `business-info.md`).
