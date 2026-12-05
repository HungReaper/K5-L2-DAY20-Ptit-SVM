<!-- Slide 5 (Duc Hung). Nguồn: gold_report.md, qc2_sheet.csv. -->
# Slide 5 · Quyết định và bài học

## Quyết định: ⏸ Hold

| Căn cứ | Số liệu |
|---|---|
| Mẫu QC | 46 nhãn / 5 trên 7 clip (cần ≥ 60) |
| Lỗi nặng | 0 |
| Lỗi chính | 2 (4,3% · ngưỡng 5%) |
| Lỗi nhẹ | 0 |
| Ca chờ duyệt | 0 (4/4 CR đã duyệt) |
| F1 v1 so team-gold | 1,00 · 1,00 · 1,00 → 15,0/15 |

Lý do: mẫu 46 < 60 và `clip_004`, `clip_011` chưa có mẫu, nên `gold_compare` ra "Kiểm thêm" và chưa Release; 0 lỗi nặng, lỗi chính 4,3% ≤ 5%, nên chưa Rework.

## Bài học

Kiểm phạm vi trước khi gán: đối chiếu từng task CVAT với `session.md` (đúng clip, đủ 50 frame). Lần này 4/6 dải frame riêng nằm ngoài bảng phân clip, và mọi XML chỉ có 28–29/50 frame, nên `gold_compare --session-report` báo thiếu 6 clip bắt buộc.
