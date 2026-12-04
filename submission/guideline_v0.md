<!-- BẢN NHÁP do trợ lý soạn theo templates/guideline_v0.md. Guideline owner (D) phải xem 7 clip, điền frame ví dụ, sửa câu chữ rồi mới xuất guideline_v0.pdf. Xoá dòng này trước khi xuất PDF. -->
# Guideline v0 · Nhóm N07 · Road v2.0 · Ngày …

> Tối đa một trang. Chỉ gán phần tử đường, không gán xe, người. Áp dụng cho overlap `clip_086` và 6 clip riêng `clip_092`, `clip_157`, `clip_158`, `clip_198`, `clip_224`, `clip_227`.

## 1. Lớp cốt lõi (4 lớp) và lý do

Dùng đúng 4 lớp này ở cả hai vòng. Lớp khác của Road v2.0 (stop_line, crosswalk, drivable, road_arrow, road_text) không gán.

| Lớp | Kiểu | Thuộc tính bắt buộc | Vì sao chọn (theo cột `main_elements` của `clip_metadata.csv`) |
|---|---|---|---|
| road_curb | polyline | — | Phần tử chính ở 3/7 clip bắt buộc (`clip_198`, `clip_224`, `clip_227`) |
| traffic_light | rectangle | color (đổi theo thời gian), type | Phần tử chính ở 2/7 clip (`clip_092`, `clip_158`); color là thuộc tính đo kappa/α |
| traffic_sign | rectangle | group | Phần tử chính ở 2/7 clip (`clip_092`, `clip_157`); group đo kappa/α |
| lane | polyline | position, style, color, kind | Phần tử chính của overlap `clip_086` (ban đêm); style và color đo kappa/α |

Vùng không gán: logo kênh, chữ hoặc đồng hồ in trên hình; nắp capo; vết bẩn, phản chiếu trên kính; vùng đã làm mờ.

## 2. Năm quy tắc quan trọng nhất cho video

1. **[R-TRK-1] ID ổn định.** Khi một phần tử còn trong khung hình, thì track phải giữ một ID từ frame đầu đến frame cuối nó xuất hiện, đạt 0 ID switch trên track đó (`check_tracks`, QCV-21). Không gộp hai phần tử vào một ID. Ví dụ dương: frame … · ví dụ âm: frame … · v0.
2. **[R-TRK-2] Khi bị che.** Khi xe hoặc người che phần tử liên tục ≤ 5 frame (1 s), thì track phải giữ ID cũ, bật `occluded` ở các frame bị che và vẽ phần còn thấy (che kín thì để CVAT nội suy), đạt 0 track bị tách. Che > 5 frame và không chắc là cùng phần tử: kết thúc track, mở track mới và ghi `edge_cases.csv`. Ví dụ: frame … · v0.
3. **[R-TRK-3] Kết thúc track.** Khi phần tử ra khỏi khung hình hoặc phần nhìn thấy nhỏ hơn kích thước tối thiểu ở R-TRK-4, thì track phải đặt `outside` ngay ở frame đó, đạt 0 frame thừa sau khi phần tử biến mất (QCV-24). Ví dụ: frame … · v0.
4. **[R-TRK-4] Bắt đầu track mới.** Khi phần tử chưa có ID xuất hiện và đạt kích thước tối thiểu (khung đèn/biển ≥ 10 × 10 px; đường lane/road_curb nhìn rõ dài ≥ 50 px), thì phải mở track mới ở frame đầu tiên đạt ngưỡng, đạt chênh lệch frame bắt đầu giữa hai annotator ≤ 1 frame. Ví dụ: frame … · v0.
5. **[R-LIGHT-1] Thuộc tính đổi theo thời gian.** Khi đèn đổi màu thật, thì `traffic_light.color` phải đổi đúng tại frame đầu tiên thấy màu mới và giữ màu đó ≥ 3 frame liên tiếp. Màu không đọc được (chói, quá nhỏ, ban đêm) ghi `unknown` cho cả đoạn, không xen kẽ, đạt flicker = 0 (QCV-22). Thuộc tính không đổi theo thời gian (`lane.style`, `lane.color`, `traffic_sign.group`) giữ nguyên suốt track. Ví dụ: frame … · v0.

Quy ước hình học: khung ôm sát phần nhìn thấy; polyline đặt giữa vạch, điểm cách đều nhau theo chiều dọc; không để khung hoặc đường nhảy > 10 px giữa hai frame liền nhau khi xe không đổi hướng (QCV-23). `lane.position`: L1/R1 là vạch trái/phải gần nhất của làn xe quay đang chạy, L2/R2 là vạch kế tiếp ra ngoài, xa hơn nữa ghi `other`.

Thuộc tính (theo `cvat/labels.json`): chọn đủ thuộc tính ngay ở frame đầu của track, không để giá trị mặc định (`lane` L1/solid/white/single, `traffic_sign` prohibitory, `traffic_light` vehicle/unknown). `lane.color=other` khi vạch không trắng, không vàng. `traffic_light.type`: `vehicle` đèn cho xe, `pedestrian` đèn hình người, `beacon` đèn vàng nhấp nháy đứng riêng.

## 3. Ca chưa rõ (để ngỏ, ghi vào edge_cases.csv)

- Đèn đếm ngược bên cạnh đèn tín hiệu: gán chung một khung hay bỏ qua?
- Biển phụ gắn dưới biển chính: một khung (group của biển chính) hay hai khung (thêm `supplementary`)?
- Lane ban đêm (`clip_086`) bị đèn xe phản chiếu hoặc mờ: khi nào dừng vẽ?
- Mép đường bị xe máy đỗ che kéo dài > 5 frame (`clip_198`, `clip_224`, `clip_227`): giữ ID hay mở track mới?
- Đèn vàng nhấp nháy: ghi `type=beacon` hay `vehicle`, và `color` đổi giữa `yellow`/`off` theo từng frame hay giữ `yellow`?
