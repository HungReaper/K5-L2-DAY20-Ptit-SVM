# Báo cáo pre-label

- Model: Pre-label AI (frames_200/prelabel, nhóm tự sinh)
- Pre-label: N07_clip_004_model.xml (2 track)
- Đã sửa: N07_clip_004_review.xml (3 track)
- Đã review: 2/2 track pre-label

| Accept | Edit | Delete | Missed |
|---|---|---|---|
| 0 (0%) | 1 (50%) | 1 (50%) | 2 |

Tỉ lệ accept / edit / delete tính trên số track pre-label đã review.
Missed là số track chỉ có trong bản đã sửa. Số này phản ánh các track bỏ sót mà nhóm đã bổ sung.

## Model bỏ sót (dài nhất trước, chọn tối đa 3 điểm cho báo cáo)

| Track | Lớp | Frame | Số frame |
|---|---|---|---|
| #1 | road_curb | f0–f28 | 29 |
| #2 | lane | f0–f28 | 29 |

## Chi tiết theo track

| Trạng thái | Track model | Track đã sửa | Lớp | Lý do sửa |
|---|---|---|---|---|
| edit | 0 | 0 | road_curb | hình, occluded |
| delete | 1 | — | road_curb | — |

## Ghi chú của reviewer (B · khaihung)

- Nguồn pre-label: không phải nguồn Coach cấp. Đây là bản do trợ lý AI sinh, lưu ở `frames_200/prelabel/B/N07_clip_004_prelabel.xml`: tọa độ đọc tay ở keyframe rồi nội suy, chưa có người kiểm.
- Dải frame: `clip_004_f001–f029`, 29 frame. Đã review 2/2 track pre-label (ID 0, 1 trong XML gốc).
- **Đối chiếu dòng delete/missed.** Track #1 `road_curb` **không bị xóa**. Pre-label đặt lệch nhiều so với mép vỉa hè thật, nên reviewer kéo dời toàn bộ polyline, sửa trên chính track gốc trong CVAT. Độ dời vượt ngưỡng ghép polyline 20 px, nên script không ghép được và tính thành 1 delete + 1 missed (`#1 road_curb f0–f28`).
- **Kết quả review thực tế: accept 0 · edit 2 (100%) · delete 0 · missed 1.**
  - Edit #0 `road_curb`: chỉnh hình và thêm `occluded`.
  - Edit #1 `road_curb`: dời vị trí vì lệch > 20 px.
  - Missed: `#2 lane` L1, dashed, white, single, f0–f28 (29 frame). Model không gán vạch kẻ đường.
