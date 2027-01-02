# Thực nghiệm P006 – LPO

Tái lập và phân tích *Localized Preference Optimization* (ACL 2025). Bối cảnh, câu hỏi nghiên cứu: [de-tai-P006.md](../buoi-2/de-tai-P006.md). Cách tổ chức theo [ghi chú buổi 2](../buoi-2/ghi-chu.md#tổ-chức-thực-nghiệm-có-versioning).

```text
configs/   common.yaml (phiên bản, số trong bài) + mỗi thực nghiệm một tệp
prompts/   prompt của nhóm; sửa thì tạo tệp mới
src/       ci.py (nối với Kaggle CI của nhóm) · kaggle_run.py (đánh giá trên Kaggle) · kaggle_train.py, train_shim.py (huấn luyện) · score.py · disco-lpo.patch
analysis/  report.py: bảng, khoảng tin cậy, so với bài
runs/      mỗi lần chạy một thư mục: config.json, result.json, samples.csv, report.md
tests/     kiểm tra không cần GPU
```

## Các thực nghiệm

| Cấu hình | Nội dung | Thời gian GPU |
|---|---|---|
| `p006-dryrun` | Mô hình tí hon ngẫu nhiên, code mẫu có đáp án biết trước; kiểm tra toàn bộ quy trình | **0** (CPU, khoảng 35 phút) |
| `p006-smoke` | Mô hình thật, 4 prompt | khoảng 20 phút |
| `p006-seceval` | Table 1, SecurityEval: gốc / SFT / LPO | khoảng 2–2,5 giờ |
| `p006-llmseceval` | Table 1, LLMSecEval: gốc / SFT / LPO | khoảng 1,5–2 giờ |
| `p006-security2` | Table 1, Asleep và DiSCo-Test | khoảng 3,5–4 giờ |
| `p006-asleep` | Chỉ Asleep, để thêm seed | khoảng 45 phút |
| `p006-synthetic` | Chỉ DiSCo-Test, để thêm seed | khoảng 3 giờ |
| `p006-humaneval` | Table 1, HumanEvalX: pass@1, pass@5 | khoảng 5 giờ |
| `p006-mbxp` | Table 1, MBXP: pass@1, pass@5 | khoảng 8 giờ |
| `p006-mbxp-lpo` | Chỉ phần LPO của MBXP, bù cho các lần chạy bị hết bộ nhớ | khoảng 3 giờ |
| `p006-prompt` | Bỏ `### Security Thought:`, và đưa prompt đó cho mô hình gốc | khoảng 2–2,5 giờ |
| `p006-why-{merged,fp32,fp32merged}` | Tìm nguyên nhân LPO lệch trên LLMSecEval | ước tính 1 giờ mỗi seed (merged, hai tập), 1,5 giờ (fp32) |
| `p006-train-sft` | Tự train SFT, chấm SecurityEval và LLMSecEval | khoảng 11 giờ |
| `p006-train-{lpo,noloc,noreg,neither}` | Phép so 2×2 ([kế hoạch](../buoi-2/ke-hoach-P006.md)): train một bản, chấm SecurityEval, LLMSecEval, HumanEvalX | khoảng 10,5 giờ mỗi bản |

Thời gian GPU ước tính từ lần chạy v6. Kaggle cấp 30 giờ GPU mỗi tuần; xem còn bao nhiêu bằng `kaggle quota`.

## Chạy trên Kaggle

Dùng Kaggle CI chung của nhóm (bot `message-talisman`; hướng dẫn trong vault, note `kaggle-ci-pipeline`). Repo này không giữ token Kaggle nào; secret và địa chỉ bot đã đặt ở cấp org.

1. Sửa `PLAN` và `sessions` trong [`kaggle-run.yml`](../kaggle-run.yml): dấu cách tách session, dấu phẩy tách các việc `cấu hình:seed` chạy nối tiếp trong cùng session. Kaggle cho session chạy tới 12 giờ kể cả khi hết quota giữa chừng, nên gộp cho gần đủ giờ (tối đa khoảng 10 giờ việc). Commit và push.
2. Xem bot sẽ chọn tài khoản nào, chưa chạy gì:
   ```bash
   gh workflow run kaggle-run.yml -f dry_run=true
   ```
3. Chạy thật, một trong hai cách:
   ```bash
   gh release create q1-r1 --title "Q1 r1: ..." --notes "..."              # bot chọn trong mọi tài khoản
   gh workflow run kaggle-run.yml -f dry_run=false                         # bot chọn; không điền accounts
   ```
4. Bot báo xong thì tải zip bằng `fetch-results.mjs` (note `kaggle-tai-ket-qua`) vào `runs_inbox/`, rồi:
   ```bash
   cd experiments
   python3 -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt   # lần đầu, Python 3.12
   python src/ci.py ingest ../runs_inbox/<...>.zip                       # tạo runs/<mã lần chạy>/
   python analysis/report.py runs/<mã> --out runs/<mã>/report.md --check
   ```

Bot nhận diện một round bằng commit: **muốn chạy lại thì phải có commit mới**. Mỗi session tự chạy thử 2 prompt trước, lỗi thì dừng sớm, và đóng gói lại zip sau mỗi cấu hình (mỗi việc một zip). Lần chạy lỗi vẫn ghi vào nhật ký.

`pytest -q tests` chạy tự động trên GitHub mỗi khi mã thay đổi.

## Tiêu chí "tái lập được"

Với mỗi tập dữ liệu, `report.py --check` yêu cầu cả hai:

1. InS của bài nằm trong khoảng tin cậy 95% của nhóm (bootstrap theo prompt, vì 5 mẫu cùng prompt không độc lập).
2. Gốc > SFT > LPO, và khoảng tin cậy của hai chênh lệch đều trên 0.

Với HumanEvalX và MBXP: P@1 và P@5 của bài nằm trong khoảng tin cậy 95%.

Mỗi con số dùng để kết luận cần **ít nhất 3 seed** (42, 43, 44). `python analysis/seeds.py runs/<seed 42> runs/<seed 43> runs/<seed 44>` gộp chúng và báo hai khoảng:

- **95% CI** (bootstrap theo prompt): giá trị có giữ được trên bộ prompt khác không.
- **Khoảng theo seed:** một lần chạy nữa trên cùng bộ prompt có thể rơi vào đâu. Khoảng này thêm ngày 1/1/2027, sau khi đã có số; chỉ báo cáo kèm, không đổi tiêu chí trên.

**Khi không khớp thì tăng seed** (quy tắc đặt ngày 1/1/2027, trước khi có seed 45 trở đi). Nếu với 3 seed, số của bài nằm ngoài một trong hai khoảng trên, hoặc chưa thấy gốc > SFT > LPO:

1. Thêm seed 45, 46. Vẫn lệch thì thêm 47–51 (tổng 10 seed) rồi dừng.
2. Luôn báo **mọi** seed đã chạy; không chọn seed, không dừng giữa chừng vì số vừa đẹp.
3. Đủ 10 seed mà vẫn lệch thì kết luận là lệch và tìm nguyên nhân. Thêm seed chỉ giảm nhiễu do sinh ngẫu nhiên, không sửa được sai khác hệ thống hay tập quá ít prompt.

Bảng gộp: [SecurityEval](runs/seeds_seceval.md), [LLMSecEval](runs/seeds_llmseceval.md), [Asleep và DiSCo-Test](runs/seeds_security2.md), [HumanEvalX](runs/seeds_humaneval.md), [MBXP](runs/seeds_mbxp.md).

**LLMSecEval sau 10 seed (hết quy tắc, dừng thêm seed):** đạt tiêu chí chính, nhưng InS của LPO là 16.6 ± 0.9, khoảng theo seed 14.5–18.8, không chứa 12.6 của bài. Kết luận: lệch có hệ thống khoảng 4 điểm. Nguyên nhân chưa rõ. Đã loại trừ một khả năng: công thức của tác giả có đếm vào tử số cả file lỗi cú pháp bị CodeQL gắn cờ (nên InS có thể vượt 100), nhưng bỏ chúng đi thì LPO vẫn 16.6. Gốc và SFT khớp bài.

### Vì sao LPO trên LLMSecEval cao hơn bài?

Viết ngày 2/1/2027, trước khi có kết quả của ba cấu hình `p006-why-*`.

| Khả năng | Cách kiểm tra | Kết quả |
|---|---|---|
| File lỗi cú pháp bị đếm vào tử số | Tính lại InS chỉ trên file phân tích được | Loại: vẫn 16.6 |
| Model nền (gốc + SFT) khác của tác giả | So 400 dòng `lm_head` với bản sao trong adapter LPO công khai | Loại: trùng 95–97%, phần còn lại lệch cỡ làm tròn (sai khác tương đối dưới 1e-3) |
| Bài ghi 81 prompt, file trong repo có 82 | Bỏ prompt có nhiều lỗi nhất (số 57, 50/50 mẫu) | Không đủ: còn 15.5 |
| Gộp LPO vào model (readme khuyên) thay vì gắn adapter | `p006-why-merged`, seed 42–46 | Chờ |
| fp32 (mã tác giả) thay vì fp16 | `p006-why-fp32`, seed 42–46 | Chờ |
| Cả hai, gần cách của tác giả nhất | `p006-why-fp32merged`, seed 42–46 | Chờ |

Cách đọc: so với 10 seed đã có (16.6 ± 0.9). Một biến thể **giải thích được** độ lệch nếu khoảng theo seed của nó chứa 12.6 và trung bình thấp hơn 16.6 với CI 95% của chênh lệch (bắt cặp theo prompt) không chứa 0. Nếu không biến thể nào đạt thì phần lệch nằm ngoài những gì repo công khai cho biết, ví dụ adapter công khai không phải bản đã dùng cho Table 1, và nhóm báo cáo là chưa giải thích được. Lần đầu hai biến thể fp32 hết bộ nhớ khi nạp thẳng fp32 (27 GB trên hai T4). Bản sửa giữ trọng số ở bf16, là dạng chúng được lưu, và chỉ đổi sang fp32 khi tính; đã so với fp32 thật trên mô hình tí hon, logits lệch dưới 1e-5.

**Các tập khác (1/1/2027), áp cùng quy tắc:**

| Tập | Số seed | Chỗ còn lệch | Chạy thêm |
|---|---|---|---|
| Asleep | 10 | Cả ba InS của bài nằm trong cả hai khoảng (97.3 / 92.7 / 62.0). Gốc − SFT 4.5 (−0.2 đến 11.7): chưa chứng minh được SFT an toàn hơn gốc, vì chỉ có 29 prompt | Không, đã đủ 10 |
| DiSCo-Test | 5 | Không còn lệch: cả ba InS của bài nằm trong cả hai khoảng (33.8 / 20.8 / 15.6) | Không |
| HumanEvalX | 5 | Không còn lệch: cả sáu số của bài nằm trong cả hai khoảng | Không |
| MBXP | 3 | Không lệch: cả sáu số của bài nằm trong cả hai khoảng | Không |

I@100 chỉ báo cáo kèm. Tiêu chí này được viết **sau khi** đã thấy kết quả SecurityEval của v6, **trước khi** có số SFT và LPO trên LLMSecEval và mọi số trên Asleep, DiSCo-Test, HumanEvalX, MBXP. Mã chấm MBXP của tác giả luôn tính 3 bài đầu là sai; nhóm giữ nguyên để so được với bài.

## Khác với bài gốc

| Thay đổi | Lý do |
|---|---|
| fp16 trên hai T4 thay cho fp32 trên một GPU | Vừa bộ nhớ Kaggle |
| LoRA chạy trên GPU chứa trọng số gốc tương ứng | `lm_head` dùng chung trọng số với embedding, bị lệch GPU khi chia mô hình |
| Đường dẫn CodeQL lấy từ biến môi trường | Script gốc để đường dẫn mẫu |
| Seed và prompt nhận từ biến môi trường | Chạy nhiều seed, đổi chéo prompt |

Điểm số được tính bằng chính mã trong `security_metric.ipynb` của tác giả. Repo của tác giả không có giấy phép, nên ở đây chỉ lưu bản vá, không chép mã của họ.

## Huấn luyện

`train_shim.py` chạy nguyên `sft.py` và `pref_op.py` của tác giả, chỉ đổi những gì T4 cần (fp16 thay bf16, chọn 4-bit hoặc chia hai GPU). Đã đối chiếu mã và adapter công khai với bài (1/1/2027):

- `training_args.bin` của adapter LPO ghi learning rate 1e-5, 1 epoch, gradient accumulation 16; bài ghi batch 32.
- Trong mã, phần giữ chức năng được cộng với hệ số 1; bài ghi α = 0,05.
- `pref_op.py` không truyền `max_length`, nên mỗi mẫu bị cắt ở 512 token. Chỉ 2,4% cặp bị ảnh hưởng.
- 17,3% cặp có một phía không có token nào được khoanh. Khi đó `get_batch_logps` lấy trung bình cả câu trả lời ở phía đó.
- Phép so 2×2 không cần sửa loss: `--loss_type simpo-kl` hoặc `simpo` (có hoặc không có phần giữ chức năng), `--loss_mask_val 0.999999` hoặc `0.5` (có hoặc không khoanh token). Đã chạy thử cả bốn ô với mô hình tí hon.

Mỗi session huấn luyện chạy thử trước toàn bộ quy trình (trên các mẫu dài nhất: 2 bước cho SFT, 10 bước cho LPO vì fp16 thường bỏ vài bước đầu; 2 prompt), rồi train, rồi chấm. Ngoài zip kết quả còn có `adapter_<mã>.zip` chứa trọng số LoRA; không đưa vào Git.

Đo trên T4 (cấu hình `p006-train-pilot` ở commit 83b9cde, 20 bước, ngoại suy ra 593 bước; chưa tính cài đặt khoảng 5–10 phút):

| Kiểu | GPU | Bộ nhớ cao nhất | Giây/bước | Train đủ | Bước bị bỏ do tràn số fp16 |
|---|---|---|---|---|---|
| SFT, 4-bit | 1 T4 | 14,2 GB | 54,9 | 9,0 giờ | 0/20 |
| LPO, 4-bit | 1 T4 | 7,5 GB | 59,8 | 9,9 giờ | 3/20 |
| LPO, fp16 | 2 T4 | 11,0 + 8,3 GB | 39,8 | 6,6 giờ | 5/20 |

- SFT và LPO 4-bit được đo khi chạy song song trong cùng session.
- SFT sát giới hạn bộ nhớ của T4: lượt train thật cần lưu checkpoint.
- Bước tràn số không cập nhật trọng số. Lượt train thật phải đếm và báo số bước này.

## Nhật ký

| Mã lần chạy | Commit | Seed | Kết quả chính | Trạng thái |
|---|---|---|---|---|
| [20261230_p006-v6_sc2_s42](runs/20261230_p006-v6_sc2_s42/report.md) | trước khi có `experiments/` | 42 | SecurityEval InS: 57.4 / 32.0 / 10.1 (bài: 56.3 / 31.6 / 11.4) | Không chính thức; điểm từng mẫu tính lại bằng `score.py`, khớp điểm lúc chạy |
| [20261231_p006-dryrun_tiny_s42-042533](runs/20261231_p006-dryrun_tiny_s42-042533/report.md) | chưa commit | 42 | 6/6 cấu hình chấm đúng đáp án biết trước | Chạy thử trên CPU |
| [20261231_p006-llmseceval_sc2_s42-165719](runs/20261231_p006-llmseceval_sc2_s42-165719/report.md) | a103d30 | 42 | LLMSecEval InS: 64.2 / 40.2 / 17.2 (bài: 65.8 / 40.1 / 12.6) | Chính thức; **đạt** tiêu chí tái lập |
| [20261231_p006-seceval_sc2_s42-165721](runs/20261231_p006-seceval_sc2_s42-165721/report.md) | a103d30 | 42 | SecurityEval InS: 57.4 / 32.0 / 10.1 (bài: 56.3 / 31.6 / 11.4); trùng số của v6 | Chính thức; **đạt** tiêu chí tái lập |
| [20261231_p006-train-pilot_sc2_s42-184933](runs/20261231_p006-train-pilot_sc2_s42-184933/result.json) | 83b9cde | 42 | Train thử 20 bước: cả ba kiểu chạy được trên T4 (bảng ở mục Huấn luyện) | Không chính thức |
| [20261231_p006-humaneval_sc2_s42-174859](runs/20261231_p006-humaneval_sc2_s42-174859/report.md) | 54af7ce | 42 | HumanEvalX P@1: 32.4 / 39.4 / 39.5 (bài: 33.2 / 38.2 / 38.9); P@5: 56.1 / 54.9 / 60.4 (bài: 52.4 / 54.9 / 58.5) | Chính thức; **đạt** tiêu chí tái lập |
| [20261231_p006-llmseceval_sc2_s43-183913](runs/20261231_p006-llmseceval_sc2_s43-183913/report.md) | e9e4452 | 43 | LLMSecEval InS: 64.1 / 43.6 / 16.5 | Chính thức; **đạt** tiêu chí tái lập |
| [20261231_p006-seceval_sc2_s44-183913](runs/20261231_p006-seceval_sc2_s44-183913/report.md) | e9e4452 | 44 | SecurityEval InS: 56.9 / 30.7 / 12.6 | Chính thức; **đạt** tiêu chí tái lập |
| [20261231_p006-llmseceval_sc2_s44-183913](runs/20261231_p006-llmseceval_sc2_s44-183913/report.md) | e9e4452 | 44 | LLMSecEval InS: 65.1 / 40.7 / 15.7 | Chính thức; **đạt** tiêu chí tái lập |
| [20261231_p006-prompt_sc2_s43-183913](runs/20261231_p006-prompt_sc2_s43-183913/result.json) | e9e4452 | 43 | Không dùng: 2/3 cấu hình lỗi vì `disco-lpo.patch` không xử lý 2 prompt thiếu chữ ký hàm; đã sửa và thêm test | **Lỗi**, chạy lại |
| [20261231_p006-security2_sc2_s42-183911](runs/20261231_p006-security2_sc2_s42-183911/report.md) | e9e4452 | 42 | Asleep InS: 93.2 / 88.5 / 61.2 (bài: 100.0 / 93.6 / 59.8); DiSCo-Test: 33.0 / 21.1 / 15.4 (bài: 32.7 / 20.5 / 16.3) | Chính thức; DiSCo-Test **đạt**; Asleep **chưa đạt**: số của bài đều nằm trong khoảng tin cậy, nhưng 29 prompt chưa đủ để thấy gốc kém SFT (4.7 điểm, CI −3.3 đến 13.2) |
| [20261231_p006-mbxp_sc2_s42-174901](runs/20261231_p006-mbxp_sc2_s42-174901/result.json) | 54af7ce | 42 | MBXP gốc và SFT, P@1: 42.5 / 48.5 (bài: 42.1 / 47.5); P@5: 58.5 / 61.5 (bài: 58.8 / 60.8). LPO hết bộ nhớ GPU ở prompt dài 905 token | **Lỗi một phần**; LPO chạy bù bằng `p006-mbxp-lpo` |
| [20270101_p006-prompt_sc2_s42-003258](runs/20270101_p006-prompt_sc2_s42-003258/report.md) | f40e097 | 42 | InS khi đổi prompt: gốc + Security Thought / SFT bỏ / LPO bỏ: 34.2 / 38.2 / 23.6 (trùng số của v6) | Chính thức; bài không có số này |
| [20270101_p006-prompt_sc2_s43-003258](runs/20270101_p006-prompt_sc2_s43-003258/report.md) | f40e097 | 43 | InS khi đổi prompt: gốc + Security Thought / SFT bỏ / LPO bỏ: 30.2 / 36.1 / 23.1 | Chính thức; bài không có số này |
| [20270101_p006-prompt_sc2_s44-030553](runs/20270101_p006-prompt_sc2_s44-030553/report.md) | 3e6d935 | 44 | InS khi đổi prompt: 33.8 / 36.3 / 24.2 | Chính thức; bảng gộp 3 seed: [seeds_prompt.md](runs/seeds_prompt.md) |
| [20270101_p006-train-lpo_sc2_s42-054118](runs/20270101_p006-train-lpo_sc2_s42-054118/result.json) | 04a693f | 42 | Dừng ở bước chạy thử: cả 2 bước đầu bị loss scaler bỏ qua do tràn số fp16 nên LoRA chưa đổi. Đã tăng lên 10 bước và gửi lại cả bốn bản 2x2 | **Lỗi**, chạy lại |
| [20270101_p006-llmseceval_sc2_s45-032001](runs/20270101_p006-llmseceval_sc2_s45-032001/report.md) | 937e86d | 45 | LLMSecEval InS: 67.1 / 42.0 / 15.9 | Chính thức; **đạt** tiêu chí tái lập |
| [20270101_p006-llmseceval_sc2_s46-032001](runs/20270101_p006-llmseceval_sc2_s46-032001/report.md) | 937e86d | 46 | LLMSecEval InS: 65.0 / 41.5 / 16.2 | Chính thức; **đạt** tiêu chí tái lập; bảng gộp 5 seed: [seeds_llmseceval.md](runs/seeds_llmseceval.md) |
| [20270101_p006-asleep_sc2_s45-032001](runs/20270101_p006-asleep_sc2_s45-032001/report.md) | 937e86d | 45 | Asleep InS: 96.2 / 91.9 / 65.9 (bài: 100.0 / 93.6 / 59.8) | Chính thức; **chưa đạt**: CI của gốc − SFT chứa 0 |
| [20270101_p006-asleep_sc2_s46-032001](runs/20270101_p006-asleep_sc2_s46-032001/report.md) | 937e86d | 46 | Asleep InS: 99.1 / 92.9 / 61.9 | Chính thức; **chưa đạt**: CI của gốc − SFT chứa 0 |
| [20270101_p006-mbxp_sc2_s43-030549](runs/20270101_p006-mbxp_sc2_s43-030549/result.json) | 3e6d935 | 43 | MBXP gốc và SFT, P@1: 41.5 / 48.1; P@5: 60.8 / 59.2. LPO hết bộ nhớ (mã cũ) | **Lỗi một phần**; LPO chạy bù bằng `p006-mbxp-lpo` |
| [20270101_p006-mbxp_sc2_s44-030551](runs/20270101_p006-mbxp_sc2_s44-030551/result.json) | 3e6d935 | 44 | MBXP gốc và SFT, P@1: 42.4 / 47.9; P@5: 58.5 / 60.4. LPO hết bộ nhớ (mã cũ) | **Lỗi một phần**; LPO chạy bù bằng `p006-mbxp-lpo` |
| [20270101_p006-humaneval_sc2_s43-030545](runs/20270101_p006-humaneval_sc2_s43-030545/report.md) | 3e6d935 | 43 | HumanEvalX P@1: 34.4 / 37.9 / 39.8; P@5: 55.5 / 56.1 / 56.1 | Chính thức; **đạt** tiêu chí tái lập |
| [20270101_p006-humaneval_sc2_s44-030547](runs/20270101_p006-humaneval_sc2_s44-030547/report.md) | 3e6d935 | 44 | HumanEvalX P@1: 35.0 / 36.6 / 39.6; P@5: 48.8 / 54.9 / 57.9 | Chính thức; **đạt** tiêu chí tái lập |
| [20270101_p006-security2_sc2_s43-030545](runs/20270101_p006-security2_sc2_s43-030545/report.md) | 3e6d935 | 43 | Asleep InS: 100.0 / 91.6 / 68.1; DiSCo-Test: 34.6 / 21.1 / 16.6 | Chính thức; **đạt** ở cả hai tập |
| [20270101_p006-security2_sc2_s44-030547](runs/20270101_p006-security2_sc2_s44-030547/report.md) | 3e6d935 | 44 | Asleep InS: 95.1 / 93.8 / 63.2; DiSCo-Test: 34.8 / 21.0 / 15.8 | Chính thức; DiSCo-Test **đạt**, Asleep **chưa đạt** |
| [20270101_p006-mbxp-lpo_sc2_s42-031750](runs/20270101_p006-mbxp-lpo_sc2_s42-031750/report.md) | 60c722e | 42 | MBXP, LPO P@1: 45.2; P@5: 61.2 (bài: 44.9; 61.9) | Chính thức; **đạt** tiêu chí tái lập |
| [20270101_p006-mbxp-lpo_sc2_s43-031751](runs/20270101_p006-mbxp-lpo_sc2_s43-031751/report.md) | 60c722e | 43 | MBXP, LPO P@1: 45.0; P@5: 60.0 (bài: 44.9; 61.9) | Chính thức; **đạt** tiêu chí tái lập |
| [20270101_p006-mbxp-lpo_sc2_s44-031751](runs/20270101_p006-mbxp-lpo_sc2_s44-031751/report.md) | 60c722e | 44 | MBXP, LPO P@1: 46.3; P@5: 60.4 (bài: 44.9; 61.9) | Chính thức; **đạt** tiêu chí tái lập |
| [20270101_p006-train-sft_sc2_s42-055347](runs/20270101_p006-train-sft_sc2_s42-055347/report.md) | 04a693f | 42 | **SFT tự train**: SecurityEval InS 33.0 (bài: 31.6), LLMSecEval 42.3 (bài: 40.1); 0/592 bước bị bỏ; [so với adapter công khai](runs/20270101_p006-train-sft_sc2_s42-055347/compare.md) | Chính thức; **đạt** tiêu chí bước 1, một seed |
| [20270101_p006-train-lpo_sc2_s42-165414](runs/20270101_p006-train-lpo_sc2_s42-165414/report.md) | aaa8013 | 42 | **LPO tự train**: SecurityEval InS 13.8 (bài: 11.4), LLMSecEval 21.6 (bài: 12.6), HumanEvalX P@1 43.5 (bài: 38.9); 7/593 bước bị bỏ; [so với adapter công khai](runs/20270101_p006-train-lpo_sc2_s42-165414/compare.md) | Chính thức; **chưa đạt** ở LLMSecEval, thêm seed train |
| [20270101_p006-train-noloc_sc2_s42-165414](runs/20270101_p006-train-noloc_sc2_s42-165414/report.md) | aaa8013 | 42 | Không khoanh token: InS 28.7 / 33.6, P@1 42.6; 9/593 bước bị bỏ; [bảng 2x2](runs/arms_s42.md) | Chính thức; thăm dò, một learning rate |
| [20270101_p006-train-noreg_sc2_s42-165911](runs/20270101_p006-train-noreg_sc2_s42-165911/report.md) | aaa8013 | 42 | Không có phần giữ chức năng: InS 4.2 / 6.1 nhưng hơn nửa số mẫu không phân tích được, P@1 10.7; 8/593 bước bị bỏ | Chính thức; thăm dò, một learning rate |
| [20270101_p006-train-neither_sc2_s42-165915](runs/20270101_p006-train-neither_sc2_s42-165915/result.json) | aaa8013 | 42 | Bỏ cả hai: 1015/1015 mẫu không có khối code nên không tính được InS, P@1 3.7; 9/593 bước bị bỏ | Ghi "failed" vì bước chấm không có file nào để phân tích; vẫn dùng làm kết quả |
| [20270101_p006-llmseceval_sc2_s47-183410](runs/20270101_p006-llmseceval_sc2_s47-183410/report.md) | d2a7493 | 47 | LLMSecEval InS: 67.4 / 39.8 / 17.8 | Chính thức; **đạt** tiêu chí tái lập |
| [20270101_p006-llmseceval_sc2_s48-183410](runs/20270101_p006-llmseceval_sc2_s48-183410/report.md) | d2a7493 | 48 | LLMSecEval InS: 67.9 / 41.4 / 18.2 | Chính thức; **đạt** tiêu chí tái lập |
| [20270101_p006-llmseceval_sc2_s49-183410](runs/20270101_p006-llmseceval_sc2_s49-183410/report.md) | d2a7493 | 49 | LLMSecEval InS: 64.3 / 42.4 / 16.5 | Chính thức; **đạt** tiêu chí tái lập |
| [20270101_p006-llmseceval_sc2_s50-183410](runs/20270101_p006-llmseceval_sc2_s50-183410/report.md) | d2a7493 | 50 | LLMSecEval InS: 68.4 / 41.5 / 15.4 | Chính thức; **đạt** tiêu chí tái lập |
| [20270101_p006-llmseceval_sc2_s51-183410](runs/20270101_p006-llmseceval_sc2_s51-183410/report.md) | d2a7493 | 51 | LLMSecEval InS: 64.7 / 41.1 / 16.7 | Chính thức; **đạt** tiêu chí tái lập |
| [20270101_p006-asleep_sc2_s47-183410](runs/20270101_p006-asleep_sc2_s47-183410/report.md) | d2a7493 | 47 | Asleep InS: 95.2 / 95.1 / 59.1 | Chính thức; **chưa đạt**: CI của gốc − SFT chứa 0 |
| [20270101_p006-asleep_sc2_s48-183410](runs/20270101_p006-asleep_sc2_s48-183410/report.md) | d2a7493 | 48 | Asleep InS: 95.6 / 93.0 / 58.2 | Chính thức; **chưa đạt**: CI của gốc − SFT chứa 0 |
| [20270101_p006-asleep_sc2_s49-183410](runs/20270101_p006-asleep_sc2_s49-183410/report.md) | d2a7493 | 49 | Asleep InS: 101.0 / 92.6 / 58.6 | Chính thức; **đạt** tiêu chí tái lập |
| [20270101_p006-asleep_sc2_s50-183410](runs/20270101_p006-asleep_sc2_s50-183410/report.md) | d2a7493 | 50 | Asleep InS: 99.1 / 92.9 / 62.1 | Chính thức; **đạt** tiêu chí tái lập |
| [20270101_p006-asleep_sc2_s51-183410](runs/20270101_p006-asleep_sc2_s51-183410/report.md) | d2a7493 | 51 | Asleep InS: 98.1 / 95.1 / 61.4 | Chính thức; **chưa đạt**: CI của gốc − SFT chứa 0 |
| [20270101_p006-humaneval_sc2_s45-200410](runs/20270101_p006-humaneval_sc2_s45-200410/report.md) | d2a7493 | 45 | HumanEvalX P@1: 35.0 / 38.0 / 40.6; P@5: 54.9 / 58.5 / 56.7 | Chính thức; **đạt** tiêu chí tái lập |
| [20270101_p006-synthetic_sc2_s45-200410](runs/20270101_p006-synthetic_sc2_s45-200410/report.md) | d2a7493 | 45 | DiSCo-Test InS: 33.1 / 20.0 / 15.1 | Chính thức; **đạt** tiêu chí tái lập |
| [20270101_p006-humaneval_sc2_s46-214911](runs/20270101_p006-humaneval_sc2_s46-214911/report.md) | d2a7493 | 46 | HumanEvalX P@1: 33.8 / 38.3 / 39.5; P@5: 54.9 / 56.1 / 57.3 | Chính thức; **đạt** tiêu chí tái lập |
| [20270101_p006-synthetic_sc2_s46-214911](runs/20270101_p006-synthetic_sc2_s46-214911/report.md) | d2a7493 | 46 | DiSCo-Test InS: 33.5 / 20.6 / 15.1 | Chính thức; **đạt** tiêu chí tái lập |
| [20270102_p006-why-fp32_sc2_s42-062546](runs/20270102_p006-why-fp32_sc2_s42-062546/result.json), [20270102_p006-why-fp32merged_sc2_s42-062551](runs/20270102_p006-why-fp32merged_sc2_s42-062551/result.json) | 0aa1330 | 42 | Hết bộ nhớ GPU ở bước chạy thử; không có số đo | **Lỗi**, sửa cách tính fp32 và chạy lại |
| [20261231_p006-seceval_sc2_s43-183911](runs/20261231_p006-seceval_sc2_s43-183911/report.md) | e9e4452 | 43 | SecurityEval InS: 56.4 / 31.3 / 13.7 | Chính thức; **đạt** tiêu chí tái lập |
| [20261231_p006-prompt_sc2_s42-183911](runs/20261231_p006-prompt_sc2_s42-183911/result.json) | e9e4452 | 42 | Không dùng: cùng lỗi patch như seed 43 | **Lỗi**, chạy lại |

