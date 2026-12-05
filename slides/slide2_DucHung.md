<!-- Nháp slide 2 (Duc Hung). Nguồn: TEAM.md, git log. -->
# Slide 2 · Quy trình và phân vai (nhóm N07, 5 người)

| Bước | Việc | Người | Đầu ra |
|---|---|---|---|
| 0 | Phân clip, dữ liệu | Tri Dung (A) | `session.md`, `clip_metadata.csv` |
| 1 | Guideline v0 · 4 lớp, Rule ID | Thanh Tan (D) | `guideline_v0.pdf`, 7 ca đầu ở `edge_cases.csv` |
| 2 | Pre-label `clip_004` | NKHung151 (B) | review 2/2 track |
| 3 | Round 1 gán độc lập overlap `clip_086` (28 frame) | A · B · C | 3 XML v0 |
| 4 | IAA v0 | Sy Tung (C) | F1 micro 0,49 / 0,47 / 0,99 |
| 5 | Triage A/B/C → CR → v1 | D + Duc Hung | 9 ca (5 A, 4 B) → 4 CR, 4/4 đã duyệt |
| 6 | Round 2 → team-gold → QC chéo | A · B · C → D, Duc Hung | 3 XML v1, team-gold, Phiếu QC 2 |
| 7 | Quyết định, present | Duc Hung | `decision.md`, slide |

**Kiểm chéo QC theo vòng A → B → C → A**, overlap do Duc Hung kiểm trên team-gold.
Mỗi annotator gán overlap 28 frame + 2 dải frame riêng (56–58 frame). Tổng 200 frame.

Đổi vai ở Task 6: annotator giữ overlap đến khi xuất v1, rồi chuyển sang kiểm clip của người kế tiếp.
