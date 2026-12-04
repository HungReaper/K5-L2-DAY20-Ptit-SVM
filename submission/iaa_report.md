# Báo cáo đồng thuận (IAA)

- File: N07_clip_086_dung.xml, N07_clip_086_khaihung.xml, N07_clip_086_tung.xml
- Frame dùng: tất cả 28
- Ghép box/polygon khi IoU ≥ 0,50; polyline khi lệch ≤ 20 px

## dung ↔ khaihung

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

## dung ↔ tung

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

## khaihung ↔ tung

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

## Krippendorff α (nominal, gộp mọi annotator)

| Thuộc tính | Số đơn vị | Số annotator | % thô | α | CI 95% (bootstrap, seed 20) | Đọc |
|---|---|---|---|---|---|---|
| traffic_light.color | 0 | 3 | — | — | — | không xác định (thiếu dữ liệu hoặc mọi người cùng một giá trị) |
| lane.style | 56 | 3 | 100,0% | 1,000 | [1,000; 1,000] | tin dùng (≥ 0,800) |
| lane.color | 56 | 3 | 64,0% | 0,162 | [0,023; 0,261] | không dùng (< 0,667) |
| traffic_sign.group | 2 | 3 | 100,0% | — | — | không xác định (thiếu dữ liệu hoặc mọi người cùng một giá trị) |

α có thể thấp dù % thô cao khi một giá trị áp đảo (vd. phần lớn đèn đỏ).
CI bootstrap lấy mẫu lại theo track-frame trong clip này. Các frame liền nhau có thể phụ thuộc nhau.

## Flicker (thuộc tính đổi giữa frame liền kề mà không phải đổi thật)

| Annotator | Flicker | Track-frame | Track có flicker |
|---|---|---|---|
| dung | 0 | 101 | — |
| khaihung | 0 | 84 | — |
| tung | 0 | 86 | — |

Đổi thật được ước lượng bằng cách bỏ đoạn ngắn hơn `--min-run` frame; nếu có file `--real-changes`, dùng file đó.

## Phân tích bất đồng

<!-- NHÁP vòng v0 (trợ lý soạn từ số liệu ở trên và ảnh frame); C xem lại, sửa câu chữ, bổ sung v0 → v1 sau khi có XML v1. -->

1. **traffic_sign bị bỏ sót, `clip_086` f001–f026.** Biển cấm tròn (~12 × 12 px tại f001, đạt ngưỡng ≥ 10 × 10 px của R-TRK-4) và biển chỉ dẫn bên phải đều thấy từ f001. dung gán cả hai suốt 28 frame, khaihung không gán, tung chỉ gán biển cấm ở f027–f028. F1 traffic_sign: dung↔khaihung 0,00 (56 FN), dung↔tung 0,07 (2 TP, 54 FN). Nguyên nhân: R-TRK-4 chưa nói rõ cách đo kích thước biển nhỏ ban đêm. Đề xuất CR: thêm ví dụ f001 vào R-TRK-4.
2. **lane.color, `clip_086` f001–f028.** α = 0,162 (CI 95% [0,023; 0,261]) dù % thô 64,0%; kappa dung↔tung và khaihung↔tung đều 0,00. dung ghi một vạch `yellow`, tung ghi cả hai vạch `white`. Ban đêm, đèn đường vàng làm vạch trắng ngả vàng. Đề xuất CR: thêm quy tắc chọn màu vạch ban đêm (so với vạch ở vùng sáng trắng) hoặc `other` khi không chắc.
3. **road_curb lệch vị trí, `clip_086`.** F1 road_curb dung↔khaihung 0,30 (lệch TB 14,7 px), dung↔tung 0,12 (lệch TB 13,5 px), trong khi khaihung↔tung 1,00 (lệch 5,1 px). dung đặt polyline ở mép khác của vỉa hè. Đề xuất CR: quy định đặt polyline ở chân vỉa hè (điểm tiếp xúc mặt đường).
