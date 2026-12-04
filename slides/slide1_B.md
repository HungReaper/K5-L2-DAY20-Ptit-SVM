<!-- Nháp slide 1 phần pre-label (B). Phần dữ liệu/clip do A làm. -->
# Slide 1 · Pre-label trên clip_004 (29 frame, Task 2)

Nguồn: pre-label do trợ lý AI sinh (`frames_200/prelabel`), không phải nguồn Coach cấp. Review 2/2 track.

| | Accept | Edit | Delete | Missed |
|---|---|---|---|---|
| Script `prelabel_acceptance` | 0 (0%) | 1 (50%) | 1 (50%) | 2 |
| Thực tế sau đối chiếu | 0 (0%) | **2 (100%)** | **0** | **1** |

Vì sao khác: track #1 road_curb bị dời > 20 px (ngưỡng ghép polyline) nên script tính 1 delete + 1 missed. Thực tế là sửa trên track gốc.

Ví dụ:
- Edit #0 road_curb: chỉnh hình, thêm occluded (xe che)
- Edit #1 road_curb: pre-label lệch > 20 px khỏi mép vỉa hè
- Missed: lane L1 nét đứt trắng f0–f28 (29 frame), pre-label không có vạch kẻ

Bài học: 0/2 track dùng được ngay → pre-label polyline cần review từng track, không accept nguyên lô.
