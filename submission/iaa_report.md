# Báo cáo đồng thuận (IAA) · v0 và v1

## IAA v0

- File: N07_clip_086_dung.xml, N07_clip_086_khaihung.xml, N07_clip_086_tung.xml
- Frame dùng: tất cả 28
- Ghép box/polygon khi IoU ≥ 0,50; polyline khi lệch ≤ 20 px

### dung ↔ khaihung

| Lớp | Kiểu | TP | FP | FN | Precision | Recall | F1 | Lệch TB (px) | ≤ 5 px |
|---|---|---|---|---|---|---|---|---|---|
| lane | polyline | 40 | 16 | 0 | 0,71 | 1,00 | 0,83 | 8,1 | 0,38 |
| road_curb | polyline | 5 | 23 | 0 | 0,18 | 1,00 | 0,30 | 14,7 | 0,00 |
| traffic_sign | rectangle | 0 | 0 | 56 | 0,00 | 0,00 | 0,00 | — | — |

F1 gộp (micro): **0,49**

| Thuộc tính | Số cặp | Kappa | Đọc |
|---|---|---|---|
| traffic_light.color | 0 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.style | 40 | 1,00 | tốt (≥ 0,8) |
| lane.color | 40 | 1,00 | tốt (≥ 0,8) |
| traffic_sign.group | 0 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |

ID switch: **0** trên 45 track-frame đã khớp → **0,00 / 100 track-frame**

### dung ↔ tung

| Lớp | Kiểu | TP | FP | FN | Precision | Recall | F1 | Lệch TB (px) | ≤ 5 px |
|---|---|---|---|---|---|---|---|---|---|
| lane | polyline | 40 | 16 | 0 | 0,71 | 1,00 | 0,83 | 7,0 | 0,53 |
| road_curb | polyline | 2 | 26 | 3 | 0,07 | 0,40 | 0,12 | 13,5 | 0,00 |
| traffic_sign | rectangle | 2 | 0 | 54 | 1,00 | 0,04 | 0,07 | — | — |

F1 gộp (micro): **0,47**

| Thuộc tính | Số cặp | Kappa | Đọc |
|---|---|---|---|
| traffic_light.color | 0 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.style | 40 | 1,00 | tốt (≥ 0,8) |
| lane.color | 40 | 0,00 | cần sửa quy tắc (< 0,6) |
| traffic_sign.group | 2 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |

ID switch: **0** trên 44 track-frame đã khớp → **0,00 / 100 track-frame**

### khaihung ↔ tung

| Lớp | Kiểu | TP | FP | FN | Precision | Recall | F1 | Lệch TB (px) | ≤ 5 px |
|---|---|---|---|---|---|---|---|---|---|
| lane | polyline | 56 | 0 | 0 | 1,00 | 1,00 | 1,00 | 4,6 | 0,34 |
| road_curb | polyline | 28 | 0 | 0 | 1,00 | 1,00 | 1,00 | 5,1 | 0,57 |
| traffic_sign | rectangle | 0 | 2 | 0 | 0,00 | 0,00 | 0,00 | — | — |

F1 gộp (micro): **0,99**

| Thuộc tính | Số cặp | Kappa | Đọc |
|---|---|---|---|
| traffic_light.color | 0 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.style | 56 | 1,00 | tốt (≥ 0,8) |
| lane.color | 56 | 0,00 | cần sửa quy tắc (< 0,6) |
| traffic_sign.group | 0 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |

ID switch: **0** trên 84 track-frame đã khớp → **0,00 / 100 track-frame**

### Krippendorff α (nominal, gộp mọi annotator)

| Thuộc tính | Số đơn vị | Số annotator | % thô | α | CI 95% (bootstrap, seed 20) | Đọc |
|---|---|---|---|---|---|---|
| traffic_light.color | 0 | 3 | — | — | — | không xác định (thiếu dữ liệu hoặc mọi người cùng một giá trị) |
| lane.style | 56 | 3 | 100,0% | 1,000 | [1,000; 1,000] | tin dùng (≥ 0,800) |
| lane.color | 56 | 3 | 64,0% | 0,162 | [0,023; 0,261] | không dùng (< 0,667) |
| traffic_sign.group | 2 | 3 | 100,0% | — | — | không xác định (thiếu dữ liệu hoặc mọi người cùng một giá trị) |

α có thể thấp dù % thô cao khi một giá trị áp đảo (vd. phần lớn đèn đỏ).
CI bootstrap lấy mẫu lại theo track-frame trong clip này. Các frame liền nhau có thể phụ thuộc nhau.

### Flicker (thuộc tính đổi giữa frame liền kề mà không phải đổi thật)

| Annotator | Flicker | Track-frame | Track có flicker |
|---|---|---|---|
| dung | 0 | 101 | — |
| khaihung | 0 | 84 | — |
| tung | 0 | 86 | — |

Đổi thật được ước lượng bằng cách bỏ đoạn ngắn hơn `--min-run` frame; nếu có file `--real-changes`, dùng file đó.

### Tệp đầu vào (SHA-256)

- `N07_clip_086_dung.xml` · `7947f6de8ea95065366b5db5f3437422bfaccd3064c0acb780f17aec90f040ba`
- `N07_clip_086_khaihung.xml` · `efd981ecf1c28c71f506f5ce8f82a1b667b3fae622c49731695c1d27dec1769b`
- `N07_clip_086_tung.xml` · `31a65a54b9bccb56ba77a3bb6e51b338b74221363de6c2f7c6327e3871be9040`

## IAA v1

- File: N07_clip_086_dung.xml, N07_clip_086_khaihung.xml, N07_clip_086_tung.xml
- Frame dùng: tất cả 28
- Ghép box/polygon khi IoU ≥ 0,50; polyline khi lệch ≤ 20 px

### dung ↔ khaihung

| Lớp | Kiểu | TP | FP | FN | Precision | Recall | F1 | Lệch TB (px) | ≤ 5 px |
|---|---|---|---|---|---|---|---|---|---|
| lane | polyline | 56 | 0 | 0 | 1,00 | 1,00 | 1,00 | 8,7 | 0,04 |
| road_curb | polyline | 17 | 11 | 11 | 0,61 | 0,61 | 0,61 | 15,4 | 0,00 |
| traffic_sign | rectangle | 28 | 0 | 0 | 1,00 | 1,00 | 1,00 | — | — |

F1 gộp (micro): **0,90**

| Thuộc tính | Số cặp | Kappa | Đọc |
|---|---|---|---|
| traffic_light.color | 0 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.style | 56 | 1,00 | tốt (≥ 0,8) |
| lane.color | 56 | 0,00 | cần sửa quy tắc (< 0,6) |
| traffic_sign.group | 28 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |

ID switch: **0** trên 101 track-frame đã khớp → **0,00 / 100 track-frame**

### dung ↔ tung

| Lớp | Kiểu | TP | FP | FN | Precision | Recall | F1 | Lệch TB (px) | ≤ 5 px |
|---|---|---|---|---|---|---|---|---|---|
| lane | polyline | 56 | 0 | 0 | 1,00 | 1,00 | 1,00 | 6,1 | 0,54 |
| road_curb | polyline | 2 | 26 | 26 | 0,07 | 0,07 | 0,07 | 13,5 | 0,00 |
| traffic_sign | rectangle | 28 | 0 | 0 | 1,00 | 1,00 | 1,00 | — | — |

F1 gộp (micro): **0,77**

| Thuộc tính | Số cặp | Kappa | Đọc |
|---|---|---|---|
| traffic_light.color | 0 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.style | 56 | 1,00 | tốt (≥ 0,8) |
| lane.color | 56 | 0,00 | cần sửa quy tắc (< 0,6) |
| traffic_sign.group | 28 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |

ID switch: **0** trên 86 track-frame đã khớp → **0,00 / 100 track-frame**

### khaihung ↔ tung

| Lớp | Kiểu | TP | FP | FN | Precision | Recall | F1 | Lệch TB (px) | ≤ 5 px |
|---|---|---|---|---|---|---|---|---|---|
| lane | polyline | 56 | 0 | 0 | 1,00 | 1,00 | 1,00 | 4,6 | 0,34 |
| road_curb | polyline | 28 | 0 | 0 | 1,00 | 1,00 | 1,00 | 5,1 | 0,57 |
| traffic_sign | rectangle | 28 | 0 | 0 | 1,00 | 1,00 | 1,00 | — | — |

F1 gộp (micro): **1,00**

| Thuộc tính | Số cặp | Kappa | Đọc |
|---|---|---|---|
| traffic_light.color | 0 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.style | 56 | 1,00 | tốt (≥ 0,8) |
| lane.color | 56 | 1,00 | tốt (≥ 0,8) |
| traffic_sign.group | 28 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |

ID switch: **0** trên 112 track-frame đã khớp → **0,00 / 100 track-frame**

### Krippendorff α (nominal, gộp mọi annotator)

| Thuộc tính | Số đơn vị | Số annotator | % thô | α | CI 95% (bootstrap, seed 20) | Đọc |
|---|---|---|---|---|---|---|
| traffic_light.color | 0 | 3 | — | — | — | không xác định (thiếu dữ liệu hoặc mọi người cùng một giá trị) |
| lane.style | 56 | 3 | 100,0% | 1,000 | [1,000; 1,000] | tin dùng (≥ 0,800) |
| lane.color | 56 | 3 | 66,7% | 0,254 | [0,148; 0,337] | không dùng (< 0,667) |
| traffic_sign.group | 28 | 3 | 100,0% | — | — | không xác định (thiếu dữ liệu hoặc mọi người cùng một giá trị) |

α có thể thấp dù % thô cao khi một giá trị áp đảo (vd. phần lớn đèn đỏ).
CI bootstrap lấy mẫu lại theo track-frame trong clip này. Các frame liền nhau có thể phụ thuộc nhau.

### Flicker (thuộc tính đổi giữa frame liền kề mà không phải đổi thật)

| Annotator | Flicker | Track-frame | Track có flicker |
|---|---|---|---|
| dung | 0 | 112 | — |
| khaihung | 0 | 112 | — |
| tung | 0 | 112 | — |

Đổi thật được ước lượng bằng cách bỏ đoạn ngắn hơn `--min-run` frame; nếu có file `--real-changes`, dùng file đó.

### Tệp đầu vào (SHA-256)

- `N07_clip_086_dung.xml` · `96255b3ca3138bea06afb6ff40e8bb44f985e4ac23c17b48ab9073bbc32062c0`
- `N07_clip_086_khaihung.xml` · `9cd65f743b68b6943d4e300f54dd54af1b8ff62614fd40af185d21391c0982c6`
- `N07_clip_086_tung.xml` · `49ce86b6152beeead75543b86274a0116357c693d00d009288910819cf688e36`

## Phân tích bất đồng

<!-- NHÁP (trợ lý soạn từ số liệu ở trên và ảnh frame); C xem lại, sửa câu chữ. -->

### v0

1. **traffic_sign bị bỏ sót, `clip_086` f001–f026.** Biển cấm tròn (~12 × 12 px tại f001, đạt ngưỡng ≥ 10 × 10 px của R-TRK-4) và biển chỉ dẫn bên phải đều thấy từ f001. dung gán cả hai suốt 28 frame, khaihung không gán, tung chỉ gán biển cấm ở f027–f028. F1 traffic_sign: dung↔khaihung 0,00 (56 FN), dung↔tung 0,07 (2 TP, 54 FN). Nguyên nhân: R-TRK-4 chưa nói rõ cách đo kích thước biển nhỏ ban đêm. Đề xuất CR: thêm ví dụ f001 vào R-TRK-4.
2. **lane.color, `clip_086` f001–f028.** α = 0,162 (CI 95% [0,023; 0,261]) dù % thô 64,0%; kappa dung↔tung và khaihung↔tung đều 0,00. dung ghi một vạch `yellow`, tung ghi cả hai vạch `white`. Ban đêm, đèn đường vàng làm vạch trắng ngả vàng. Đề xuất CR: thêm quy tắc chọn màu vạch ban đêm (so với vạch ở vùng sáng trắng) hoặc `other` khi không chắc.
3. **road_curb lệch vị trí, `clip_086`.** F1 road_curb dung↔khaihung 0,30 (lệch TB 14,7 px), dung↔tung 0,12 (lệch TB 13,5 px), trong khi khaihung↔tung 1,00 (lệch 5,1 px). dung đặt polyline ở mép khác của vỉa hè. Đề xuất CR: quy định đặt polyline ở chân vỉa hè (điểm tiếp xúc mặt đường).

### v0 → v1 (sau CR-01…CR-04, guideline v1)

- **traffic_sign đã hết bất đồng.** F1 v1 = 1,00 ở cả 3 cặp (v0: 0,00 / 0,07 / 0,00). Cả ba gán biển cấm tròn f001–f028 và không gán bảng tên cơ quan theo R-SIGN-1 (CR-03).
- **lane.color vẫn chưa đạt.** α v1 = 0,254 (CI 95% [0,148; 0,337]), vẫn < 0,667 dù % thô 66,7%. khaihung và tung ghi L1 `yellow` theo ví dụ của R-LANE-1 (kappa 1,00); dung vẫn ghi L1 `white` (kappa dung↔khaihung, dung↔tung 0,00). Đây là lỗi áp quy tắc của một người, không phải quy tắc mơ hồ: cần dung sửa trước khi phân xử team-gold.
- **road_curb của dung còn lệch.** F1 road_curb v1: dung↔khaihung 0,61 (lệch TB 15,4 px), dung↔tung 0,07 (lệch TB 13,5 px), khaihung↔tung 1,00 (5,1 px). Đề xuất CR mới: quy định đặt polyline road_curb ở chân vỉa hè.
