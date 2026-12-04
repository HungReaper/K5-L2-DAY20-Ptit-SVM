<!-- Nháp slide 4 (D · Thanh Tan). Số liệu lấy từ submission/edge_cases.csv, cr_form.csv, changelog.md, iaa_report.md. D viết dòng "Bài học" và chốt số α lane.color v1 trước khi đưa vào present.pdf. -->
# Slide 4 · Ca khó và đề xuất thay đổi (CR)

9 ca khó (8 trên overlap `clip_086`, 1 trên `clip_084` là EC5): 5 ca loại A (người gán sai: EC2, EC3, EC4, EC8, EC9), 4 ca loại B (quy tắc mơ hồ: EC1, EC5, EC6, EC7) → 4 CR gửi Coach, **4/4 đã duyệt**, áp vào guideline v1.

## Ca 1 · EC1 → CR-01 · R-LANE-1 (màu vạch ban đêm)

- `clip_086` L1, ban đêm: f3 vạch nhạt, ngả xám; f14 vàng rõ. dung, khaihung ghi `yellow`, tung ghi `white`.
- Bằng chứng v0: α lane.color **0,162** (CI 95% [0,023; 0,261]); track L1 của tung trùng đủ 4 giá trị mặc định (L1/solid/white/single) ở **28/28** frame.
- Quy tắc mới: đọc màu ở frame vạch sáng rõ nhất, giữ cả track; vẫn không rõ thì theo chức năng vạch (chia hai chiều → yellow).
- Kết quả v1 độc lập: α lane.color **0,254** (CI 95% [0,148; 0,337]), vẫn < 0,667: L1 của dung lại trùng đủ 4 giá trị mặc định ở **28/28** frame. Sau khi dung sửa L1 sang `yellow` theo R-LANE-1: α **1,000** (CI 95% [1,000; 1,000]).

## Ca 2 · EC6 → CR-03 · R-SIGN-1 (phạm vi biển báo)

- `clip_086` f0–f27: bảng tên cơ quan nền xanh có quốc huy; dung gán `traffic_sign` `information`, khaihung và tung không gán.
- Quy tắc mới: chỉ gán biển QCVN 41 có hình/màu chuẩn và gắn trên cột/giá; không gán bảng tên cơ quan, biển hiệu, quảng cáo.
- Kết quả: F1 traffic_sign v0 **0,00 / 0,07 / 0,00** → v1 **1,00 / 1,00 / 1,00** (3 cặp).

## Form CR và kết quả duyệt

| CR | Rule ID | Ca | Trạng thái |
|---|---|---|---|
| CR-01 | R-LANE-1 | EC1 | ✓ đã duyệt |
| CR-02 | R-LIGHT-2 | EC5 | ✓ đã duyệt |
| CR-03 | R-SIGN-1 | EC6 | ✓ đã duyệt |
| CR-04 | R-LANE-2 | EC7 | ✓ đã duyệt |

Người duyệt: 

Bài học: Viết quy tắc chưa đủ: giá trị mặc định của CVAT (L1/solid/white/single) trùng một đáp án hợp lệ, nên L1 bị để white ở 28/28 frame cả ở v0 (tung) lẫn v1 độc lập (dung); α lane.color chỉ lên 0,254. Cần đặt mặc định không hợp lệ hoặc kiểm tự động trước khi export.
