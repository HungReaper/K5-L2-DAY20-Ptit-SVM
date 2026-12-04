# Nhóm Day 20

- Level học: L2
- Hình thức: nhóm
- Mã nhóm hoặc mã cá nhân Coach cấp: N07
- Làm cá nhân: nhóm đối chiếu trên overlap clip (mã + tài khoản GitHub): — (làm nhóm)

| Tài khoản GitHub | Vai vòng 1 → vòng 2 | Phần việc hoặc tệp phụ trách |
|---|---|---|
| HungReaper (nhóm trưởng) | Reviewer / QA + điều phối → Guideline owner + ra quyết định | Fork public, cấp quyền push, canh giờ; vòng 1 kiểm chéo clip riêng (`check_tracks`), phân xử triage Task 5 cùng Guideline owner; vòng 2 áp CR đã duyệt vào v1, kiểm mẫu QC trên team-gold overlap clip, gộp `qc2_sheet.csv` (≥ 60 nhãn, đủ 7 clip bắt buộc), viết `decision.md`, chạy `session verify --submission`; slide 2, 5 và gộp `present.pdf` |
| `<GitHub A>` | Annotator 1 + phân clip/dữ liệu → Annotator (giữ overlap đến v1) → kiểm QC clip của B | Chạy `session assign` → `session.md`, kiểm `data/clips` với `pool.txt`, `clip_metadata.csv`; gán overlap `clip_086` (bí danh `<bidanh-A>`) + clip riêng `clip_158`, `clip_224`; ≥ 1 nhãn QC mỗi clip riêng của B; slide 1 (dữ liệu) |
| `<GitHub B>` | Annotator 2 + pre-label → Annotator (giữ overlap đến v1) → kiểm QC clip của C | Task 2: review ≤ 10 track trên `clip_092` bằng nguồn pre-label Coach cấp → `prelabel_report.md`, `prelabel/`; gán overlap `clip_086` (bí danh `<bidanh-B>`) + clip riêng `clip_092`, `clip_227`; ≥ 1 nhãn QC mỗi clip riêng của C; slide 1 (pre-label) |
| `<GitHub C>` | Annotator 3 + đo đồng thuận → Annotator (giữ overlap đến v1) → kiểm QC clip của A | Task 4/6: `iaa_video` v0 và v1 → `iaa_report.md` + mục Phân tích bất đồng; gán overlap `clip_086` (bí danh `<bidanh-C>`) + clip riêng `clip_157`, `clip_198`; ≥ 1 nhãn QC mỗi clip riêng của A; slide 3 |
| `<GitHub D>` | Guideline owner → Reviewer (phân xử team-gold) | `guideline_v0.pdf`, `guideline_v1.pdf`, `changelog.md`, `edge_cases.csv` (≥ 5 ca), `cr_ids.txt` (≥ 3 CR, giữ Rule ID thống nhất); vòng 2 tạo task team-gold → `<team>_<clip>_team-gold.xml`, chạy `gold_compare` → `gold_report.md`; slide 4 |

Phân clip theo `submission/session.md` (mã phiên băm `b89154a4`): overlap `clip_086`; clip riêng `clip_092`, `clip_157`, `clip_158`, `clip_198`, `clip_224`, `clip_227`; stretch `clip_004`, `clip_011` (tùy chọn, ai xong sớm thì làm, không tính điểm).

Exit ticket: mỗi thành viên tự điền phần tự chấm dưới tài khoản GitHub của mình; retro nhóm trả lời một lần (nhóm trưởng gom). Mỗi thành viên nộp cùng link fork trên LMS.

Nếu lớp yêu cầu đối chiếu MSSV, điền thông tin đó qua kênh nộp của lớp.
