# So với team-gold và quyết định

Team-gold: `N07_clip_086_team-gold.xml`

| Annotator | F1 (micro) | Điểm F1 /15 | ID switch | IDsw/100 track-frame |
|---|---|---|---|---|
| N07_clip_086_dung | 1,00 | 15,0 | 0 | 0,00 |
| N07_clip_086_khaihung | 1,00 | 15,0 | 0 | 0,00 |
| N07_clip_086_tung | 1,00 | 15,0 | 0 | 0,00 |

F1 theo lớp:

| Annotator | Lớp | TP | FP | FN | F1 |
|---|---|---|---|---|---|
| N07_clip_086_dung | lane | 56 | 0 | 0 | 1,00 |
| N07_clip_086_dung | road_curb | 28 | 0 | 0 | 1,00 |
| N07_clip_086_dung | traffic_sign | 28 | 0 | 0 | 1,00 |
| N07_clip_086_khaihung | lane | 56 | 0 | 0 | 1,00 |
| N07_clip_086_khaihung | road_curb | 28 | 0 | 0 | 1,00 |
| N07_clip_086_khaihung | traffic_sign | 28 | 0 | 0 | 1,00 |
| N07_clip_086_tung | lane | 56 | 0 | 0 | 1,00 |
| N07_clip_086_tung | road_curb | 28 | 0 | 0 | 1,00 |
| N07_clip_086_tung | traffic_sign | 28 | 0 | 0 | 1,00 |

Kappa thuộc tính trên cặp khớp với gold (n = số cặp):

| Annotator | Thuộc tính | n | kappa |
|---|---|---|---|
| N07_clip_086_dung | lane.style | 56 | 1,00 |
| N07_clip_086_dung | lane.color | 56 | 1,00 |
| N07_clip_086_dung | traffic_sign.group | 28 | — |
| N07_clip_086_khaihung | lane.style | 56 | 1,00 |
| N07_clip_086_khaihung | lane.color | 56 | 1,00 |
| N07_clip_086_khaihung | traffic_sign.group | 28 | — |
| N07_clip_086_tung | lane.style | 56 | 1,00 |
| N07_clip_086_tung | lane.color | 56 | 1,00 |
| N07_clip_086_tung | traffic_sign.group | 28 | — |

## Tệp đầu vào (SHA-256)

- `N07_clip_086_dung.xml` · `dea214ae2af07030c0a657fab0ded86eb0cf8c62825c5fc2c41488626f61721c`
- `N07_clip_086_khaihung.xml` · `9cd65f743b68b6943d4e300f54dd54af1b8ff62614fd40af185d21391c0982c6`
- `N07_clip_086_team-gold.xml` · `f58a2e52f96a2c9a0de4a0706aaf43707f9c47c26231c091dd677f80f992d043`
- `N07_clip_086_tung.xml` · `49ce86b6152beeead75543b86274a0116357c693d00d009288910819cf688e36`

## Phiếu QC 2 và quyết định

> `gold_compare --qc … --session-report submission/session.md` dừng với lỗi "thiếu XML v1 để kiểm QC cho clip_092, clip_157, clip_158, clip_198, clip_224, clip_227" (nhóm gán 6 dải frame khác bảng phân clip). Số dưới đây tính bằng `svmlab.gold_compare.read_qc` + `decide` trên `submission/qc2_sheet.csv`, đối chiếu từng dòng với XML v1 của 7 clip nhóm đã gán.

Mẫu kiểm: 46 nhãn (cần ≥ 60) · lỗi nặng: 0 · lỗi chính: 2 (4,3%) · lỗi nhẹ: 0 · ca mơ hồ chờ duyệt: 0

| Clip | Nhãn trong XML v1 | Đã kiểm |
|---|---|---|
| clip_086 (team-gold) | 112 | 14 |
| clip_354 | 145 | 7 |
| clip_406 | 45 | 4 |
| clip_052 | 42 | 7 |
| clip_084 | 207 | 14 |
| clip_004 | 87 | 0 |
| clip_011 | 103 | 0 |

Lỗi chính: QC1-09 `clip_084` #1 traffic_sign f14 (R-SIGN-1); QCV-24 `clip_406` #2 road_curb f14 (R-TRK-4).

Quyết định theo `decide`: **Kiểm thêm** — mẫu mới 46 nhãn, cần ≥ 60; `clip_004`, `clip_011` chưa có mẫu.
