# P006: kế hoạch thực nghiệm

> Viết ngày 1/1/2027, **trước khi** có số của bất kỳ bản tự train nào. Đề tài: [de-tai-P006.md](de-tai-P006.md). Mã và nhật ký: [experiments/](../experiments/README.md).

## Câu hỏi

Khoanh token có thật sự làm LPO tốt hơn không, tốt hơn ở điểm nào, và có phải nó làm mô hình viết sai cú pháp nhiều hơn không?

**Vì sao còn là câu hỏi:** Table 3 của bài so LPO (InS 11.4) với "w/o localization" (32.0). Theo Appendix F, hai bản còn khác β, γ và phần giữ chức năng; learning rate của bản không khoanh không được ghi rõ. Nhóm cũng đo được LPO viết sai cú pháp 4.6% số mẫu, SFT 0.9% ([chi tiết](de-tai-P006.md)).

## Các bước

| Bước | Việc | Session | Đi tiếp khi |
|---|---|---|---|
| 0 | Tái lập phần đánh giá: 6 tập, ít nhất 3 seed | đang chạy | Đủ seed cho mọi tập |
| 1 | Train bốn bản 2×2 và SFT, seed 42 | 5 | Bản LPO tự train đạt tiêu chí bên dưới |
| 2 | Dò learning rate cho từng bản, cùng số lần thử, chọn trên tập dev | khoảng 8 | Mỗi bản có learning rate tốt nhất của nó |
| 3 | Bốn bản với learning rate đã chọn, seed 42, 43, 44 | khoảng 12 | Trả lời được H1, H2 |
| 4 | Xem các bản khác nhau ở khối layer nào; thử cách sửa | chưa ước tính | Sau bước 3 |

Mỗi session khoảng 10–11 giờ trên 2×T4, train và chấm một bản. Bước 2 cần chọn tập dev tách khỏi các tập chấm; chưa chọn.

## Phép so 2×2

Cùng mô hình xuất phát (SFT công khai), dữ liệu, số bước, seed, β = 10, γ = 5.4, learning rate 1e-5. Chỉ hai thứ thay đổi:

| | Có phần giữ chức năng | Không có |
|---|---|---|
| **Khoanh token** | `p006-train-lpo` | `p006-train-noreg` |
| **Không khoanh** | `p006-train-noloc` | `p006-train-neither` |

- "Không khoanh" là `loss_mask_val = 0.5`: mọi token có trọng số bằng nhau trong preference loss. Phần giữ chức năng vẫn tính trên các token không khác nhau, giống nhau ở cả hai cột.
- Cùng siêu tham số **chưa** chắc là công bằng: lấy trung bình trên mọi token làm gradient nhỏ hơn. Vì vậy bước 1 chỉ để thăm dò, kết luận dựa trên bước 3.

## Giả thuyết và cách bác bỏ

| | Giả thuyết | Số đo | Bác bỏ khi |
|---|---|---|---|
| H1 | Khoanh token làm code an toàn hơn | "Sạch / tổng" trên SecurityEval và LLMSecEval, `lpo` so với `noloc` | CI 95% của chênh lệch chứa 0 hoặc ngược chiều |
| H2 | Khoanh token làm tăng lỗi cú pháp | Tỷ lệ viết xong nhưng sai cú pháp, `lpo` so với `noloc` | CI 95% của chênh lệch chứa 0 hoặc ngược chiều |

Báo kèm InS như bài gốc và HumanEvalX P@1. Kết quả nào cũng dùng được: nếu H1 bị bác bỏ thì bản không khoanh, khi chỉnh đúng, ngang LPO.

## Tiêu chí của bước 1

- **LPO tự train:** InS của bài (11.4 và 12.6) nằm trong CI 95% của nhóm, và thấp hơn SFT công khai với CI của chênh lệch không chứa 0.
- **SFT tự train:** InS của bài (31.6 và 40.1) nằm trong CI 95% của nhóm.
- **Số bước bị bỏ do tràn số fp16** dưới 5% (30/593 bước). Nhiều hơn thì chỉnh cách chạy fp16 rồi train lại.
- Không đạt: tăng seed theo [quy tắc chung](../experiments/README.md#tiêu-chí-tái-lập-được), rồi tìm nguyên nhân (fp16, batch 16 hay 32, hệ số 1 hay 0.05).

## Kết quả bước 1

- **SFT tự train, seed 42 (1/1/2027): đạt.** InS 33.0 trên SecurityEval (95% CI 26.8–39.4, bài 31.6) và 42.3 trên LLMSecEval (34.6–50.0, bài 40.1); không bước nào bị bỏ. Chưa thấy khác adapter công khai ([so sánh](../experiments/runs/20270101_p006-train-sft_sc2_s42-055347/compare.md)). Mới một seed train.
- **LPO tự train, seed 42 (2/1/2027): chưa đạt.** SecurityEval 13.8 (95% CI 9.6–18.4, bài 11.4) khớp; LLMSecEval 21.6 (14.9–28.7) không chứa 12.6 của bài, và cao hơn adapter công khai 5.3 điểm (1.8–8.9). Vẫn thấp hơn hẳn SFT. Chỉ 7/593 bước bị bỏ (1.2%). Theo tiêu chí, thêm seed train 43, 44 trước khi sang bước 2.
- **Bốn bản 2×2, seed 42, cùng learning rate 1e-5** ([bảng](../experiments/runs/arms_s42.md)). Chỉ thăm dò: một seed, và chưa dò learning rate riêng cho từng bản.

| Gộp SecurityEval và LLMSecEval, 1015 mẫu | `lpo` | `noloc` | `noreg` | `neither` |
|---|---|---|---|---|
| Sạch / tổng | 77.9 | 59.8 | 43.8 | 0.0 |
| Viết xong nhưng sai cú pháp | 4.9 | 12.7 | 13.9 | 0.0 |
| Không có khối code | 0.0 | 0.0 | 30.9 | 100.0 |
| HumanEvalX P@1 | 43.5 | 42.6 | 10.7 | 3.7 |

  - H1: `lpo` hơn `noloc` 18.1 điểm "sạch / tổng" (13.9–22.4), đúng chiều dự đoán.
  - H2: **ngược chiều.** `lpo` sai cú pháp ít hơn `noloc` 7.8 điểm (4.8–10.7). Việc khoanh token không phải nguyên nhân LPO sai cú pháp nhiều hơn SFT.
  - Bỏ phần giữ chức năng (`noreg`): InS giảm nhưng khả năng lập trình sụp, cùng chiều với Table 3 của bài. InS 4.2 / 6.1 ở đây gây hiểu nhầm, vì hơn nửa số mẫu bị loại khỏi mẫu số.
  - Dòng "w/o localization" của bài là SimPO, tức bỏ cả khoanh token lẫn phần giữ chức năng (và đổi β, γ). Ở cùng siêu tham số, `neither` hỏng hẳn còn `noloc` thì không, nên một phần thiệt hại bài quy cho khoanh token có thể đến từ phần giữ chức năng. Cần learning rate riêng cho từng bản mới kết luận được.

## Khác với bài gốc

- Chạy fp16, tác giả dùng bf16. SFT dùng 4-bit như tác giả; LPO không nén.
- Batch 16 theo `training_args.bin` của adapter công khai (bài ghi 32). Hệ số phần giữ chức năng là 1 theo mã (bài ghi 0.05).
- Một seed cho mỗi bản ở bước 1, nên chưa kết luận được về dao động giữa các lần train.
