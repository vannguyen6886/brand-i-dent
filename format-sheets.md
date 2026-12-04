# Chuẩn bảng tính, báo cáo số liệu I-Dent

Áp dụng cho Excel (.xlsx, dùng kèm skill `xlsx`), Google Sheets, Sheets artifact, dashboard. Template Excel: `assets/templates/IDent_Template_BaoCao.xlsx` (có sẵn sheet Báo cáo với khung tiêu đề, bảng mẫu, định dạng số và trạng thái KPI; sheet Hướng dẫn).

## Bố cục sheet báo cáo
| Vùng | Chuẩn |
|---|---|
| Dòng 1–3 | Logo nhiều màu (góc trái, rộng ~110 px) · Tiêu đề báo cáo Inter Bold 14 `#025899` · dòng phụ: kỳ báo cáo, người lập, ngày cập nhật (Inter 9 `#6B7785`) |
| Dòng 4 | Dải màu vàng đồng `#DFAA23` cao 3 px (Excel không có gradient cho ô; dùng màu đơn) |
| Header bảng | Nền `#025899`, chữ trắng Inter Bold 10, căn giữa, ngắt dòng; cố định dòng tiêu đề (Freeze panes) |
| Dữ liệu | Inter 10 `#2B2B2B`; dòng xen kẽ `#EAF6FF`; viền mảnh `#D5DCE3`; không gộp ô trong vùng dữ liệu |
| Dòng tổng | Nền `#E4F4FF`, chữ Bold `#025899`, viền trên `#025899` |
| Ô nhập tay | Chữ xanh `#3A7DC0` (phân biệt với ô công thức chữ đen) |

## Định dạng số
- Tiền VNĐ: `#,##0` kèm "đ" ở tiêu đề cột ("Doanh thu (đ)"). Báo cáo lãnh đạo có thể dùng triệu đồng: `#,##0.0,,` kèm "(triệu đ)".
- Phần trăm: `0.0%`. Tăng giảm: `+0.0%;-0.0%;0.0%`.
- Ngày: `dd/mm/yyyy`.
- Số âm: dấu trừ, chữ `#C62828`; không dùng ngoặc đơn.

## Trạng thái KPI (định dạng có điều kiện)
| Trạng thái | Nền | Chữ | Ký hiệu |
|---|---|---|---|
| Đạt (≥ 100% mục tiêu) | `#E8F5EE` | `#1F7A4D` | ✓ |
| Cảnh báo (80–99%) | `#FFF4D6` | `#B7791F` | ! |
| Không đạt (< 80%) | `#FDECEA` | `#C62828` | ✗ |

Ngưỡng 80% / 100% là mặc định; điều chỉnh theo từng bộ KPI nếu người dùng có quy định riêng.

## Biểu đồ
Màu theo `visual.md` mục 3 (chuỗi chính `#025899`, chuỗi phụ `#A87C12`, kỳ trước `#7A8B99`). Tiêu đề biểu đồ là câu kết luận. Không dùng 3D, không dùng biểu đồ tròn khi có quá 5 phần.

## Giữ sạch dữ liệu
Một sheet dữ liệu gốc (dạng bảng phẳng: mỗi dòng một bản ghi, mỗi cột một trường), các sheet báo cáo tham chiếu bằng công thức. Đặt tên sheet rõ ràng, không dấu cách thừa. Không ghi đè dữ liệu gốc. Sheet "Ghi chú" ghi nguồn dữ liệu và định nghĩa chỉ số.
