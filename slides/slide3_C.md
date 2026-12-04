<!-- Nháp slide 3 (C). Bản trình bày: slides/slide3_C.pptx. Nguồn số: submission/iaa_report.md -->
# Slide 3 · Đồng thuận v0 → v1 trên overlap clip_086 (28 frame, 3 annotator)

| Chỉ số | v0 | v1 |
|---|---|---|
| F1 micro dung↔khaihung | 0,49 | 0,90 |
| F1 micro dung↔tung | 0,47 | 0,77 |
| F1 micro khaihung↔tung | 0,99 | 1,00 |
| F1 traffic_sign (3 cặp) | 0,00 / 0,07 / 0,00 | 1,00 / 1,00 / 1,00 |
| α lane.style | 1,000 | 1,000 |
| α lane.color | 0,162 → không dùng | 0,254 → không dùng |
| ID switch / 100 track-frame | 0,00 | 0,00 |
| Flicker | 0 / 0 / 0 | 0 / 0 / 0 |

Bất đồng còn lại ở v1:
- lane.color: dung ghi L1 white, khaihung và tung ghi yellow theo R-LANE-1
- road_curb của dung lệch 13,5–15,4 px (F1 0,61 / 0,07)
