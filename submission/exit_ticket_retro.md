# Exit ticket và retro · Day 20

Nếu Coach thu trong repo, sao chép mẫu vào `submission/exit_ticket_retro.md`. Mỗi thành viên điền phần tự chấm dưới tên tài khoản GitHub của mình. Nhóm trả lời retro một lần. Nếu Coach phát form, dùng câu hỏi và nơi nộp do Coach cung cấp.

## Tự chấm (7 điểm)

### Duc Hung (nhóm trưởng · QA)

1. Chỉ số thay đổi rõ nhất là **F1 micro dung↔tung** trên overlap `clip_086`: **0,47** (v0) → **1,00** (v1). Phần lớn mức tăng đến từ traffic_sign: F1 cặp này từ **0,07** (2 TP, 54 FN) lên **1,00** sau CR-03 (R-SIGN-1). So với team-gold, cả 3 bản v1 độc lập đều đạt F1 **1,00**, tức **15,0/15**.
2. Ca khó nhất khi phân xử team-gold là **EC8 (R-TRK-3), `clip_086` f3–f27**: mép vỉa hè phải bị xe ba gác rồi xe máy che một phần trong 25 frame. Ở v1, ba người bật `occluded` ở ba đoạn khác nhau: dung f5–f13, khaihung f3–f27, tung không bật. Team-gold chốt một ID f0–f27 và `occluded` f3–f27. Lý do: phần còn thấy luôn ≥ 50 px nên chưa lần nào dưới ngưỡng R-TRK-4, và giới hạn 5 frame của R-TRK-2 không áp dụng vì không có frame nào bị che kín.
3. **⏸ Hold.** Mẫu QC có 46 nhãn trên 5/7 clip, dưới mức 60, và `clip_004`, `clip_011` chưa có mẫu, nên `gold_compare` ra "Kiểm thêm" và chưa đủ căn cứ Release. Mẫu có 0 lỗi nặng và 2 lỗi chính (QC1-09 `clip_084` #1, QCV-24 `clip_406` #2), tức 2/46 = 4,3% ≤ 5%, nên chưa đến mức Rework. Nhóm giữ bộ nhãn lại đến khi kiểm thêm ≥ 14 nhãn trên hai clip còn thiếu.

### Sy Tung

1. Chỉ số thay đổi cần theo dõi rõ nhất là α của `lane.color`: v0 = **0,162** (CI 95% [0,023; 0,261]) → v1 = **1,000** (CI 95% [1,000; 1,000]), vượt mục tiêu ≥ 0,800 của CR-01 sau khi cả ba annotator ghi L1 `yellow` theo R-LANE-1.
2. Ca khó nhất là **CR-02, `clip_084` f9** (ảnh `f010`): ô số đếm ngược riêng 20×16 px nằm sát cụm đèn tín hiệu, dễ làm khung `traffic_light` ôm lẫn ô số. Quy tắc v1 yêu cầu chỉ ôm cụm bóng và không gán ô số thành track riêng.
3. **Chưa xác định được quyết định Release / Hold / Rework.** Trong workspace hiện tại chưa có `qc2_sheet.csv` đã điền hoặc `gold_report.md` để đối chiếu cỡ mẫu và số liệu QC; cần bổ sung các số liệu đó trước khi chốt.

### NKHung151

1. Chỉ số thay đổi rõ nhất là **F1 traffic_sign** trên overlap `clip_086`: cặp dung↔khaihung từ **0,00** (v0, 56 FN) lên **1,00** (v1, 28 TP), và cả 3 cặp đều đạt 1,00 ở v1. Kéo theo F1 micro dung↔khaihung tăng từ **0,49** lên **1,00**. α `lane.color` cũng tăng từ **0,162** (v0) lên **1,000** (v1, CI 95% [1,000; 1,000]) sau khi cả ba annotator ghi L1 `yellow` theo R-LANE-1.
2. Ca khó nhất với tôi là **EC2 (R-TRK-4), `clip_086` f0**: biển cấm tròn ban đêm chỉ khoảng 12×12 px, sát ngưỡng 10×10 px, nên ở v0 tôi bỏ sót cả track (F1 0,00). Ở v1 tôi gán track f0–f27, khung 11×11 px ở f0, bật occluded ở đoạn bị che từ f18.
3. *(Chờ `qc2_sheet.csv` và `gold_report.md`.)* Phần QC của tôi: 21 nhãn trên `clip_052` và `clip_084` của C, 1 lỗi chính (QC1-09, sai group biển BRT ở `clip_084` #1).

### Thanh Tan (D) 

1. Chỉ số thay đổi rõ nhất là α lane.color: v0 0,162 (CI 95% [0,023; 0,261]) → v1 độc lập 0,254 (CI 95% [0,148; 0,337]), vẫn < 0,667. Nguyên nhân: L1 của dung để nguyên đủ 4 giá trị mặc định ở 28/28 frame. Sau khi dung sửa L1 sang yellow theo R-LANE-1, α đạt 1,000.
2. Ca khó nhất là EC7 → CR-04 (R-LANE-2), clip_086 R1 f18–f27: ba người kết thúc vạch đứt ở ba frame khác nhau (f18 / f27 / f27). Tôi phải đo theo ngưỡng 50 px để phân biệt khoảng hở (f7–f11, 5 frame) với đoạn bị xe máy che (f22–f27, 6 frame), rồi chốt ngưỡng 10 frame.
3. … <!-- Release / Hold / Rework + cỡ mẫu và số liệu QC: điền sau khi có gold_report.md -->

## Retro nhóm (3 điểm)

Nhóm trưởng tổng hợp một lần.

1. **Giữ lại: triage A/B/C rồi mới gửi CR kèm số liệu.** 9 ca khó được chia thành 5 ca A (lỗi người gán, không đổi quy tắc) và 4 ca B (quy tắc mơ hồ). Chỉ 4 ca B thành CR, và **4/4 CR được duyệt**. Nhờ vậy guideline v1 chỉ thêm hoặc sửa 7 dòng changelog. F1 micro ở cả 3 cặp lên **1,00**, α lane.color lên **1,000** (v0: 0,162).
2. **Mất thời gian nhất: màu vạch L1 ban đêm (lane.color, R-LANE-1).** Ở v0, tung để L1 đủ 4 giá trị mặc định của CVAT (L1/solid/white/single) ở 28/28 frame, kéo α xuống **0,162**. Sau CR-01, bản v1 độc lập vẫn chỉ đạt α **0,254**, vì L1 của dung lại để mặc định ở 28/28 frame. Nhóm phải sửa lại và chạy IAA thêm một lần.
3. **Lần sau đổi hai việc:**
   - **Duc Hung + Tri Dung** đối chiếu danh sách clip và số frame của mọi task CVAT với `session.md` trước khi bắt đầu gán. Lần này 4/6 dải frame riêng nằm ngoài bảng phân clip, và mọi XML chỉ có 28–29/50 frame.
   - **Sy Tung** thêm bước kiểm "track lane trùng đủ 4 giá trị mặc định" trước khi export, để lỗi giá trị mặc định bị bắt trước vòng IAA.
