# Guideline v0 · Nhóm N07 · Road v2.0 · Ngày 04/12/2026

> Tối đa một trang. Chỉ gán phần tử đường, không gán xe, người. Áp dụng cho overlap `clip_086` (f001–f028) và 6 clip riêng `clip_354`, `clip_406` (A), `clip_004`, `clip_011` (B), `clip_052`, `clip_084` (C) trong `frames_200/images`. Frame trong quy tắc đếm từ 0 như XML: f7 = ảnh `_f008.jpg`.

## 1. Lớp cốt lõi (4 lớp) và lý do

Dùng đúng 4 lớp này ở cả hai vòng. Lớp khác của Road v2.0 (stop_line, crosswalk, drivable, road_arrow, road_text) không gán.

| Lớp | Kiểu | Thuộc tính bắt buộc | Vì sao chọn (số track trong pre-label 7 clip, `frames_200/prelabel`) |
|---|---|---|---|
| road_curb | polyline | — | Có ở 5/7 clip, 6 track (`clip_354`, `clip_406`, `clip_004` 2 track, `clip_011`, `clip_086`) |
| traffic_light | rectangle | color (đổi theo thời gian), type | Có ở 3/7 clip, 7 track (`clip_354` 2, `clip_052` 1, `clip_084` 4); color là thuộc tính đo kappa/α |
| traffic_sign | rectangle | group | Có ở 6/7 clip, 16 track (nhiều nhất `clip_084` 6); group đo kappa/α |
| lane | polyline | position, style, color, kind | Có ở 2/7 clip, 3 track (`clip_011`, overlap `clip_086` ban đêm 2 track); style và color đo kappa/α |

Vùng không gán: logo kênh, chữ hoặc đồng hồ in trên hình; nắp capo; vết bẩn, phản chiếu trên kính; vùng đã làm mờ.

## 2. Năm quy tắc quan trọng nhất cho video

1. **[R-TRK-1] ID ổn định.** Khi một phần tử còn trong khung hình, thì track phải giữ một ID từ frame đầu đến frame cuối nó xuất hiện, đạt 0 ID switch trên track đó (`check_tracks`, QCV-21). Không gộp hai phần tử vào một ID. Ví dụ dương: `clip_086` lane L1 giữ một ID f0–f27 (khaihung) · ví dụ âm: chưa có trong export v0 (0 ID switch trên 12 track overlap) · v0.
2. **[R-TRK-2] Khi bị che.** Khi xe hoặc người che phần tử liên tục ≤ 5 frame (1 s), thì track phải giữ ID cũ, bật `occluded` ở các frame bị che và vẽ phần còn thấy (che kín thì để CVAT nội suy), đạt 0 track bị tách. Che > 5 frame và không chắc là cùng phần tử: kết thúc track, mở track mới và ghi `edge_cases.csv`. Ví dụ dương: chưa có trong export v0 (không có đoạn che ≤ 5 frame hợp lệ) · ca chưa rõ: `clip_086` biển cấm bị che f18–f26 (9 frame > 5) nhưng chắc là cùng biển, quy tắc chưa nói giữ ID hay tách · v0.
3. **[R-TRK-3] Kết thúc track.** Khi phần tử ra khỏi khung hình hoặc phần nhìn thấy nhỏ hơn kích thước tối thiểu ở R-TRK-4, thì track phải đặt `outside` ngay ở frame đó, đạt 0 frame thừa sau khi phần tử biến mất (QCV-24). Ví dụ âm: `clip_086` mép vỉa hè f4–f15 bị xe tải che phần bên phải nhưng đoạn trái vẫn ≥ 50 px, nên không được đặt `outside` (EC3) · v0.
4. **[R-TRK-4] Bắt đầu track mới.** Khi phần tử chưa có ID xuất hiện và đạt kích thước tối thiểu (khung đèn/biển ≥ 10 × 10 px; đường lane/road_curb nhìn rõ dài ≥ 50 px), thì phải mở track mới ở frame đầu tiên đạt ngưỡng, đạt chênh lệch frame bắt đầu giữa hai annotator ≤ 1 frame. Ví dụ: `clip_086` f0 biển cấm 12 × 12 px đã đạt ngưỡng → mở track ở f0, không đợi đến f26 (EC2) · v0.
5. **[R-LIGHT-1] Thuộc tính đổi theo thời gian.** Khi đèn đổi màu thật, thì `traffic_light.color` phải đổi đúng tại frame đầu tiên thấy màu mới và giữ màu đó ≥ 3 frame liên tiếp. Màu không đọc được (chói, quá nhỏ, ban đêm) ghi `unknown` cho cả đoạn, không xen kẽ, đạt flicker = 0 (QCV-22). Thuộc tính không đổi theo thời gian (`lane.style`, `lane.color`, `traffic_sign.group`) giữ nguyên suốt track. Ví dụ: `clip_354` hai đèn đỏ f0–f28 không đổi màu → `color=red` cả track, 0 lần đổi · v0.

Quy ước hình học: khung ôm sát phần nhìn thấy; polyline đặt giữa vạch, điểm cách đều nhau theo chiều dọc; không để khung hoặc đường nhảy > 10 px giữa hai frame liền nhau khi xe không đổi hướng (QCV-23). `lane.position`: L1/R1 là vạch trái/phải gần nhất của làn xe đang chạy, L2/R2 là vạch kế tiếp ra ngoài, xa hơn nữa ghi `other`.

Thuộc tính (theo `cvat/labels.json`): chọn đủ thuộc tính ngay ở frame đầu của track, không để giá trị mặc định (`lane` L1/solid/white/single, `traffic_sign` prohibitory, `traffic_light` red/vehicle). `lane.color=other` khi vạch không trắng, không vàng. `traffic_light.type`: `vehicle` đèn cho xe, `pedestrian` đèn hình người, `beacon` đèn vàng nhấp nháy đứng riêng.

## 3. Ca chưa rõ (để ngỏ, ghi vào edge_cases.csv)

- Đèn đếm ngược bên cạnh đèn tín hiệu: gán chung một khung hay bỏ qua? (EC5, `clip_084` f9, vùng sáng 20 × 16 px)
- Biển phụ gắn dưới biển chính: một khung (group của biển chính) hay hai khung (thêm `supplementary`)?
- Lane ban đêm (`clip_086`): màu đọc ở frame nào (EC1, L1 vàng rõ ở f14); vạch đứt hết hay chỉ đang hở (EC7, R1 thấy đến f21)?
- Mép đường bị xe che kéo dài > 5 frame (`clip_052` mép trái): giữ ID hay mở track mới?
- Bảng tên cơ quan nền xanh có gán `traffic_sign` không? (EC6, `clip_086` f0–f27)
- Đèn vàng nhấp nháy: ghi `type=beacon` hay `vehicle`, và `color` đổi giữa `yellow`/`off` theo từng frame hay giữ `yellow`?
