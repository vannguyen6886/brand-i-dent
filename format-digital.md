# Chuẩn nội dung số I-Dent

## Mạng xã hội
| Định dạng | Kích thước | Ghi chú |
|---|---|---|
| Bài Facebook/Instagram dọc | 1080 × 1350 | Định dạng ưu tiên cho bài ảnh |
| Ảnh vuông | 1080 × 1080 | |
| Story, Reels, TikTok | 1080 × 1920 | Chừa vùng an toàn 250 px trên và dưới |
| Ảnh bìa fanpage | 1640 × 856 (hiển thị 820 × 312 trên máy tính) | Thông tin chính đặt giữa |
| Thumbnail YouTube | 1280 × 720 | |

- Logo: nhiều màu trên nền trắng hoặc ảnh sáng; vàng đồng trên nền `#025899`. Đặt góc trên hoặc dưới, không che mặt người.
- Tối đa hai câu thương hiệu mỗi ấn phẩm (`brand-platform.md` mục 6).
- Bài quảng cáo trả phí: kèm khối thông tin bắt buộc (`claims.md` mục 3).
- Caption: câu mở nêu đúng nỗi lo của khách → giải thích → bằng chứng → lời mời (hotline, nhắn tin). Hashtag gợi ý: #NhaKhoaIDent #ImplantIDent; tối đa 3–5 hashtag.
- Ảnh khách hàng, ảnh trước – sau: chỉ dùng khi có đồng ý bằng văn bản.

## Landing page, HTML
Biến CSS dùng sẵn:
```css
:root{
  --ident-blue:#025899; --ident-gold:#DFAA23; --ident-gold-light:#FBF08D;
  --ident-gold-gradient:linear-gradient(90deg,#DFAA23 0%,#FBF08D 50%,#DFAA23 100%);
  --ident-bg-block:#E4F4FF; --ident-bg-soft:#EAF6FF;
  --ident-text:#2B2B2B; --ident-text-muted:#6B7785; --ident-line:#D5DCE3;
  --ident-promo:#BD0000; --ident-font:'Inter',Arial,sans-serif;
}
.ident-cta{background:var(--ident-gold-gradient);color:var(--ident-blue);font-weight:700;
  border-radius:999px;padding:14px 32px;border:0}
.ident-nowrap{white-space:nowrap}  /* bọc "I-Dent" hoặc dùng I&#8209;Dent */
```
- Nút CTA chính: gradient vàng đồng, chữ `#025899` Bold, bo tròn (giống nút "Tư vấn ngay" trên website).
- Font Inter tải từ Google Fonts; dự phòng Arial.
- Footer trang: tên cơ sở, 3 địa chỉ, hotline, số GPHĐ, giờ làm việc (`business-info.md`).
- Trang nhắm Việt kiều: có bản tiếng Anh (`voice.md` mục 5), nhấn kế hoạch trước chuyến về và theo dõi từ xa.

## Email
- Tiêu đề email nêu rõ mục đích. Mở đầu bằng mục đích, kết thúc bằng bước tiếp theo.
- Chữ ký chuẩn:
```
[Họ tên]
[Chức danh] – Nha khoa I‑Dent
Hotline: 094 1818 616 · nhakhoaident.com
Hệ thống nha khoa tiêu chuẩn quốc tế cho nụ cười Việt
```
- Logo nhiều màu (rộng ~140 px) nếu chữ ký có ảnh.

## Zalo, Viber, tin nhắn
- Ngắn, tối đa 5–6 dòng. Một mục đích mỗi tin.
- Tư vấn khách: xưng "em", gọi "anh/chị/cô/chú"; không hối thúc, không báo giá khi chưa có thông tin khám; nhắc "chi phí báo trọn gói bằng văn bản".
- Nội bộ (Base, Zalo nhóm): nêu việc → người → hạn chót → câu chốt hành động.
