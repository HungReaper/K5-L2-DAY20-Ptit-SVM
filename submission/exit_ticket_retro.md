# Exit ticket và retro · Day 20

Nếu Coach thu trong repo, sao chép mẫu vào `submission/exit_ticket_retro.md`. Mỗi thành viên điền phần tự chấm dưới tên tài khoản GitHub của mình. Nhóm trả lời retro một lần. Nếu Coach phát form, dùng câu hỏi và nơi nộp do Coach cung cấp.

## Tự chấm (7 điểm)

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

1. Bước nào trong quy trình nhóm muốn giữ lại? Vì sao?
2. Bước nào khiến nhóm mất thời gian hoặc bất đồng nhiều nhất? Nêu một tình huống cụ thể.
3. Lần sau nhóm sẽ đổi việc gì và ai sẽ phụ trách?
