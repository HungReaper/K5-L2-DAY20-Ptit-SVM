# Changelog guideline v0 → v1

Mỗi dòng trỏ tới một đề xuất (CR) đã được Coach duyệt. Chi tiết và câu chữ đầy đủ trong `cr_form.csv`.

| Rule ID | Thay đổi (thêm / sửa / bỏ) | CR | Lý do (có số liệu) |
|---|---|---|---|
| R-LANE-1 | thêm: đọc lane.color ở frame vạch sáng rõ nhất, dự phòng theo chức năng vạch | CR-01 | α lane.color v0 = 0,162 (CI 95% [0,023; 0,261]); kappa dung↔tung và khaihung↔tung 0,00; L1 của tung trùng đủ 4 giá trị mặc định ở 28/28 frame (EC1) |
| R-LIGHT-1 | sửa: bỏ câu "Thuộc tính không đổi theo thời gian…"; lane.style, traffic_sign.group chuyển sang đoạn Thuộc tính | CR-01 | lane.color nay do R-LANE-1 quy định |
| R-LIGHT-2 | thêm: khung traffic_light không ôm ô số đếm ngược, không gán ô số | CR-02 | v0 để ngỏ; clip_084 f9 ô số 20×16 px cạnh khung đèn 22 px (EC5) |
| R-SIGN-1 | thêm: chỉ gán traffic_sign cho biển QCVN 41 có hình/màu chuẩn và gắn trên cột/giá | CR-03 | F1 traffic_sign v0: dung↔khaihung 0,00, dung↔tung 0,07; bảng tên cơ quan bị gán information ở 28 frame (EC6) |
| R-LANE-2 | thêm: vạch đứt giữ track qua khoảng hở và khi bị che, tối đa 10 frame | CR-04 | R1 clip_086 kết thúc ở f18 / f27 / f27; khoảng hở dài nhất không bị che 5 frame (EC7) |
| R-TRK-2 | sửa: thêm ngoại lệ vạch lane bị che giữ track tối đa 10 frame | CR-04 | đoạn che f22–f27 dài 6 frame > ngưỡng 5 |
| R-TRK-3 | sửa: thêm ngoại lệ khoảng hở giữa hai đoạn vạch đứt chưa phải kết thúc | CR-04 | khoảng hở f7–f11 (5 frame) |
