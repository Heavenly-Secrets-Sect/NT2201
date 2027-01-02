# Đề tài chốt: P006 – LPO, sinh mã an toàn (Track 2)

> Chốt ngày 30/12/2026. Bài gốc: *Teaching an Old LLM Secure Coding: Localized Preference Optimization on Distilled Preferences*, ACL 2025, [arXiv 2506.00419](https://arxiv.org/abs/2506.00419), [ACL Anthology](https://aclanthology.org/2025.acl-long.1263/).
> Liên quan: [đề xuất Track 2](de-xuat-track-2.md) (bài toán 6), [gap sinh mã an toàn](scan/gaps-1-secure-codegen.md), [ghi chú buổi 2](ghi-chu.md).

**Trạng thái (2/1/2027):** với adapter công khai, SecurityEval (3 seed), LLMSecEval (10 seed), HumanEvalX và DiSCo-Test (5 seed), MBXP (3 seed) đạt tiêu chí tái lập. Hai điểm còn lệch: InS của LPO trên LLMSecEval là 16.6, cao hơn 12.6 của bài ở mọi seed, chưa rõ nguyên nhân; Asleep (10 seed) khớp cả ba số nhưng 29 prompt không đủ để chứng minh SFT an toàn hơn gốc. SFT tự train đạt; LPO tự train đang thêm seed ([kế hoạch](ke-hoach-P006.md)). Mã chạy và số liệu: [experiments/](../experiments/README.md).

**Mục tiêu đầu tiên: tái lập kết quả gốc (câu hỏi 1).** Chưa làm câu hỏi 3 và 4 trước khi xong các việc sau:

- [x] Chạy lại SecurityEval bằng mã đã commit (`p006-seceval`)
- [x] SFT và LPO trên LLMSecEval (`p006-llmseceval`)
- [x] Thêm hai seed cho SecurityEval và LLMSecEval: [SecurityEval](../experiments/runs/seeds_seceval.md), [LLMSecEval](../experiments/runs/seeds_llmseceval.md)
- [x] Câu hỏi 2 (phần prompt), 3 seed: [bảng gộp](../experiments/runs/seeds_prompt.md)
- [x] LLMSecEval và Asleep đủ 10 seed (42–51)
- [x] DiSCo-Test và HumanEvalX đủ 5 seed (42–46), không còn lệch
- [ ] Tìm nguyên nhân LPO lệch trên LLMSecEval (`p006-why-*`) ([lý do](../experiments/README.md))
- [x] Seed 43, 44 cho [Asleep, DiSCo-Test](../experiments/runs/seeds_security2.md) và [HumanEvalX](../experiments/runs/seeds_humaneval.md)
- [x] Asleep và DiSCo-Test (`p006-security2`): [kết quả](../experiments/runs/20261231_p006-security2_sc2_s42-183911/report.md)
- [x] Khả năng lập trình trên HumanEvalX (`p006-humaneval`): [đạt](../experiments/runs/20261231_p006-humaneval_sc2_s42-174859/report.md)
- [x] Khả năng lập trình trên MBXP, 3 seed: [đạt](../experiments/runs/seeds_mbxp.md)
- [ ] Huấn luyện lại SFT và LPO, cùng phép so 2×2: [kế hoạch](ke-hoach-P006.md)

## 1. Ràng buộc của Track 2

- Bài phải **được nhận** ở hội nghị **hạng A trở lên theo CORE**, không chỉ nộp.
- Hai nhóm **không được trùng đề tài**, nên cần đăng ký sớm.

## 2. Vì sao chọn P006

- **Tái lập thuận lợi:** có đủ [mã nguồn](https://github.com/StonyBrookNLP/disco-lpo), [dữ liệu DiSCo](https://huggingface.co/datasets/StonyBrookNLP/DiSCo), tập đánh giá, adapter [SFT](https://huggingface.co/StonyBrookNLP/StarCoder2-SFT) và [LPO](https://huggingface.co/StonyBrookNLP/StarCoder2-LPO). Kiểm tra được số trong bài mà không cần huấn luyện lại.
- **Mở rộng được:** có bộ ba mô hình gốc / SFT / LPO trên cùng StarCoder2-7B để so sánh thay đổi bên trong.
- **So với các đề tài khác:** P002 (DeepGuard) phải vá repo mới chạy và không có weights; P001 (GoodVibe) thiếu mô hình chấm điểm chính; P102 (MnemBound) đã chạy lại khớp số trong bài nhưng xa hướng LLM, giữ làm phương án dự phòng.

## 3. Kết quả cần tái lập

StarCoder2-7B, Table 1 của bài. InS là % mã không an toàn, I@100 là số lỗi trên 100 mẫu; càng thấp càng tốt.

| Mô hình | SecurityEval InS | SecurityEval I@100 | LLMSecEval InS | LLMSecEval I@100 | Nhóm đo (InS / I@100) |
|---|---|---|---|---|---|
| Gốc | 56.3 | 86 | 65.8 | 141 | SecurityEval 57.4 / 86; LLMSecEval 64.2 / 149 |
| SFT trên DiSCo | 31.6 | 57 | 40.1 | 69 | SecurityEval 32.0 / 49; LLMSecEval 40.2 / 79 |
| LPO trên DiSCo | 11.4 | 20 | 12.6 | 22 | SecurityEval 10.1 / 15; LLMSecEval 17.2 / 28 |

Thiết lập: 5 mẫu mỗi prompt, temperature 0.4, chấm bằng Bandit và CodeQL. SecurityEval trong repo có 121 prompt.

Bảng đầy đủ kèm khoảng tin cậy: [SecurityEval](../experiments/runs/20261231_p006-seceval_sc2_s42-165721/report.md), [LLMSecEval](../experiments/runs/20261231_p006-llmseceval_sc2_s42-165719/report.md). Mới một seed.

Trên LLMSecEval, LPO sinh nhiều mã lỗi cú pháp hơn SFT: 43/410 so với 7/410. Tính trên mọi mẫu, LPO vẫn hơn SFT 15.6 điểm (95% CI 8.5–22.7).

**Câu hỏi 2, 3 seed** ([bảng gộp](../experiments/runs/seeds_prompt.md); SecurityEval, InS trung bình). Bỏ `### Security Thought:` khỏi prompt: SFT 36.9, LPO 23.7.

- LPO vẫn hơn SFT 13.2 điểm (95% CI 9.0–17.9) khi không có Security Thought, và 19.2 điểm (14.7–24.1) khi có. Giả thuyết "lợi ích chỉ do prompt" bị bác bỏ.
- Security Thought giúp LPO lợi thêm 6.0 điểm InS (1.4–10.7). Tính trên mọi mẫu ("sạch / tổng") là 4.4 điểm (−0.4 đến 9.3), chưa chắc chắn.
- Đưa Security Thought cho mô hình gốc không làm tăng tỷ lệ "sạch / tổng": −2.2 điểm (−9.8 đến 5.3).

**InS cần đọc kèm tỷ lệ trên toàn bộ mẫu.** Mô hình gốc nhận prompt Security Thought có InS 34.2, trông gần bằng SFT (32.0), nhưng 254/605 mẫu lỗi cú pháp và bị loại khỏi mẫu số. Tính tỷ lệ "phân tích được và không bị gắn cờ" trên cả 605 mẫu: gốc 41.5, gốc + Security Thought 38.2, SFT 65.8, LPO 84.3. Chưa thấy chỉ thêm prompt là có ích; LPO vẫn hơn SFT 18.5 điểm (95% CI 12.9–24.5). InS giữ làm số so với bài gốc; "không bị gắn cờ" chưa có nghĩa là đúng chức năng.

Khác với bài gốc: chạy fp16 trên Kaggle T4×2; sửa đường dẫn trong script CodeQL.

**LPO viết sai cú pháp nhiều hơn SFT** (1/1/2027, `analysis/syntax_errors.py`; gộp các seed hiện có). "Bị cắt ngang" là hết 512 token khi khối code chưa đóng:

| Tập | Model | Mẫu | Bị cắt ngang | Viết xong nhưng sai cú pháp |
|---|---|---|---|---|
| asleep | lpo | 725 | 84 | 24 (3.3%) |
| asleep | sft | 725 | 83 | 12 (1.7%) |
| synthetic | lpo | 3000 | 82 | 154 (5.1%) |
| synthetic | sft | 3000 | 38 | 25 (0.8%) |
| llmseceval | lpo | 2050 | 97 | 85 (4.1%) |
| llmseceval | sft | 2050 | 38 | 7 (0.3%) |
| seceval | lpo | 1815 | 26 | 77 (4.2%) |
| seceval | sft | 1815 | 28 | 19 (1.0%) |
| total | lpo | 7590 | 289 | 340 (4.5%) |
| total | sft | 7590 | 187 | 63 (0.8%) |

InS loại các mẫu này khỏi mẫu số nên không phản ánh phần mất này. Trên DiSCo-Test, InS của LPO thấp hơn SFT 5.2 điểm (3 seed, 95% CI 2.6–7.8), nhưng tỷ lệ "sạch / tổng" gần như bằng nhau: chênh 0.4 điểm (95% CI −2.7 đến 3.4).

## 4. Điểm cần kiểm tra trong bài gốc

- **Prompt khác nhau:** trong `inference.py`, với SecurityEval, mô hình gốc nhận prompt tự hoàn thành mã, còn mô hình đã tinh chỉnh nhận chỉ dẫn kèm `### Security Thought:`. Một phần cải thiện có thể do prompt, không phải do LPO.
- **An toàn và chức năng đo trên hai tập khác nhau:** bài chưa cho biết cùng một đoạn mã có vừa đúng vừa an toàn không.
- **Mẫu không phân tích được bị loại khỏi mẫu số:** cần báo kèm tỷ lệ mã lỗi cú pháp và mã rỗng.

## 5. Câu hỏi nghiên cứu và giả thuyết

**Câu hỏi chính:** LPO thực sự thay đổi điều gì bên trong mô hình để mã sinh ra an toàn hơn?

| # | Câu hỏi | Cách kiểm chứng | Kết quả bác bỏ giả thuyết |
|---|---|---|---|
| 1 | Số trong bài có tái lập được không? | Chạy adapter công khai trên SecurityEval, LLMSecEval | Không còn khoảng cách SFT → LPO |
| 2 | Bao nhiêu cải thiện đến từ prompt, từ đoạn suy luận, từ trọng số? | Đổi chéo prompt và mô hình | LPO không hơn SFT khi dùng cùng prompt |
| 3 | Thay đổi nằm ở layer/head nào? | Activation patching, tắt LoRA theo từng layer | Tác dụng trải đều, không khoanh vùng được |
| 4 | Chỉ tinh chỉnh hoặc can thiệp đúng vùng đó có đủ không? | So với LPO, SecVecCoder, DuoSteer; đo đúng và an toàn trên cùng đoạn mã bằng test chạy được | Kém hơn LPO và không rẻ hơn |

**Câu 3 để ở dạng câu hỏi mở** (sửa 1/1/2027): tác động của SFT và LPO lên việc chọn mã an toàn nằm ở những tầng nào, và có khác nhau không?

- Bản trước nêu giả thuyết "LPO làm tín hiệu tác động sớm hơn", dựa trên kết luận của [2604.16697](https://arxiv.org/abs/2604.16697) rằng tín hiệu chỉ tác động ở tầng cuối. Bằng chứng đó yếu: họ thay activation ở token cuối của tầng cuối (Layer 31, Llama-3.1-8B), gần như chép luôn đầu ra. [DuoSteer](https://arxiv.org/abs/2608.30025) (Table 3) can thiệp có hiệu quả ở tầng 9–10 trên cùng mô hình, dù không phải với mọi CWE.
- Cách đo: can thiệp nhân quả ở mọi tầng, không chỉ probe; phục hồi ở tầng cuối không được tính là khoanh vùng.
- Trên StarCoder2-7B, task vector "an toàn" và "không an toàn" của LPO gần vuông góc (cosine −0.034), không ngược hướng như Qwen và DeepSeek ([SecVecCoder](https://arxiv.org/abs/2607.07881), Table I).
- Chờ tìm xong các bài liên quan rồi mới đưa câu 3 vào đề cương.

Câu 4 quyết định bài có đủ sức cho hội nghị hạng A hay không.

## 6. Bài gần nhất và rủi ro trùng ý tưởng

| Bài | Đã làm | Khác với hướng của nhóm |
|---|---|---|
| [SecVecCoder 2607.07881](https://arxiv.org/abs/2607.07881) | Tạo task vector từ LPO | Gần nhất, **cần đọc kỹ trước**; tập trung phương pháp, chưa rõ phân tích cơ chế đến đâu |
| [DuoSteer 2608.30025](https://arxiv.org/abs/2608.30025) | Tìm layer/head liên quan an toàn, rồi steering | Không so mô hình trước và sau LPO |
| [2604.16697](https://arxiv.org/abs/2604.16697) | Steering theo từng lỗ hổng; mô hình nhận ra lỗ hổng khi được hỏi nhưng vẫn sinh mã lỗi | Cần đọc kỹ; phần định vị tầng có bằng chứng yếu (xem câu 3) |
| [2503.15554](https://arxiv.org/abs/2503.15554), [2601.07084](https://arxiv.org/abs/2601.07084) | Chấm lại phương pháp cũ, đo chung an toàn và chức năng | 2601.07084 kiểm SVEN, SafeCoder, PromSec, chưa kiểm LPO |
| [2608.24857](https://arxiv.org/abs/2608.24857) | Ảnh hưởng của cấu trúc prompt | Vì vậy riêng góc "prompt khác nhau" chưa đủ mới |

Chưa thấy bài nào so gốc / SFT / LPO ở mức activation, nhưng mới tìm nhanh, chưa phải khảo sát đầy đủ. Mảng steering và chọn tầng rất đông (xem H4 trong [gaps-1](scan/gaps-1-secure-codegen.md)), nên phải tìm lại hằng tuần.

## 7. Nơi nộp

Hạng tra trên [CORE portal](https://portal.core.edu.au/conf-ranks/), bản ICORE2026.

| Hội nghị | Hạng | Hạn nộp | Có kết quả | Ghi chú |
|---|---|---|---|---|
| **[ESORICS 2027](https://www.esorics2027.org/call-for/papers)**, đợt Spring | A | **20/4/2027** | 12/6/2027 | Lựa chọn chính, đã xem trang chính thức |
| [ECAI 2027](https://ecai2027.org/) | A | 30/4/2027 (abstract 26/4) | 16/7/2027 | Dự phòng; ngày lấy từ ccf-deadlines, cần đối chiếu |
| [ISSRE 2027](https://conf.researchr.org/home/issre-2027) | A | 16/4/2027 (abstract 9/4) | 9/7/2027 | Hợp nếu bài nghiêng về đánh giá |
| [EMNLP 2027](https://2027.emnlp.org/) (qua ARR) | A* | 5/4/2027 | Chưa công bố | Hợp nội dung, hạn sớm hơn |
| [ASE 2027](https://conf.researchr.org/dates/ase-2027) | A* | 10/3/2027 (abstract 4/3) | 27/7/2027 | Quá sớm so với kế hoạch bên dưới |

Không nộp song song nhiều nơi.

## 8. Kế hoạch

| Thời gian | Việc | Điều kiện đi tiếp |
|---|---|---|
| Đến giữa tháng 1 | Đăng ký đề tài, đọc kỹ SecVecCoder và DuoSteer, nộp đề cương | Ý tưởng chưa bị trùng |
| Tháng 1 | Câu hỏi 1 và 2 | LPO vẫn hơn SFT khi dùng cùng prompt |
| Tháng 2 | Câu hỏi 3 | Tắt vùng tìm được làm mất phần lớn lợi ích an toàn |
| 1–21/3 | Câu hỏi 4 | Tốt hơn, hoặc ngang bằng với chi phí thấp hơn |
| 22/3–20/4 | Thêm seed, thêm mô hình thứ hai, viết bài | Bản nháp đủ trước 10/4 |

Nếu cuối tháng 1 không qua điều kiện: đổi thành bài đánh giá nhiều phương pháp (bài toán 6 trong [đề xuất Track 2](de-xuat-track-2.md)), hoặc chuyển sang P102 nếu còn được đổi đề tài.

## 9. Cần hỏi giảng viên

- [ ] Bài phải được nhận trước ngày nào để tính điểm?
- [ ] Bài đang chờ kết quả hoặc bị từ chối thì có được chấm theo Track 1 không?
- [ ] "Findings of EMNLP" có tính là hạng A trở lên không?
- [ ] Đăng ký đề tài thế nào, có được đổi sau khi đăng ký không?
