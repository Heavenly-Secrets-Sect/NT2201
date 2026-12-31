# Thực nghiệm P006 – LPO

Tái lập và phân tích *Localized Preference Optimization* (ACL 2025). Bối cảnh, câu hỏi nghiên cứu: [de-tai-P006.md](../buoi-2/de-tai-P006.md). Cách tổ chức theo [ghi chú buổi 2](../buoi-2/ghi-chu.md#tổ-chức-thực-nghiệm-có-versioning).

```text
configs/   common.yaml (phiên bản, số trong bài) + mỗi thực nghiệm một tệp
prompts/   prompt của nhóm; sửa thì tạo tệp mới
src/       kaggle_ctl.py (gửi, chờ, tải) · kaggle_run.py (chạy trên Kaggle) · score.py · disco-lpo.patch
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
| `p006-prompt` | Bỏ `### Security Thought:`, và đưa prompt đó cho mô hình gốc | khoảng 2–2,5 giờ |

Thời gian GPU ước tính từ lần chạy v6. Kaggle cấp 30 giờ GPU mỗi tuần; xem còn bao nhiêu bằng `kaggle quota`.

## Chạy bằng GitHub Actions

**Cài một lần** (cần quyền admin repo):

1. *Settings → Environments* → tạo `kaggle`. Nên giới hạn *Deployment branches* là `main`.
2. Trong environment đó, thêm secret `KAGGLE_API_TOKEN` (token dạng `KGAT_...`, tạo ở trang Settings của Kaggle).

**Mỗi lần chạy:** *Actions → P006 - tái lập trên Kaggle → Run workflow* → chọn cấu hình và seed.

```text
kiểm tra mã → gửi kernel lên Kaggle → chờ, tải kết quả → so với bài gốc → bảng trong Summary + artifact
```

- Job đỏ ở bước *So với bài gốc* nghĩa là chạy xong nhưng số không tái lập được; đỏ ở bước khác là lỗi kỹ thuật.
- Job `collect` hết giờ khi Kaggle vẫn chạy: bấm **Re-run failed jobs**, kernel không bị gửi lại.
- Artifact được giữ 90 ngày. Muốn giữ lâu dài thì tải về, bỏ thư mục `raw/`, đưa phần còn lại vào `runs/<mã lần chạy>/` rồi commit.

## Chạy từ máy cá nhân

```bash
cd experiments
python3 -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt   # Python 3.12
export KAGGLE_API_TOKEN=...          # hoặc để sẵn trong ~/.kaggle/kaggle.json

pytest -q tests
python src/kaggle_ctl.py submit p006-dryrun            # in ra run_id và kernel
python src/kaggle_ctl.py collect <run_id> <kernel>     # chờ và tải về runs/<run_id>/
python analysis/report.py runs/<run_id> --out runs/<run_id>/report.md --check
```

Thực nghiệm chính thức bị từ chối nếu `configs/`, `prompts/` hoặc `src/` còn thay đổi chưa commit.

## Tiêu chí "tái lập được"

Với mỗi tập dữ liệu, `report.py --check` yêu cầu cả hai:

1. InS của bài nằm trong khoảng tin cậy 95% của nhóm (bootstrap theo prompt, vì 5 mẫu cùng prompt không độc lập).
2. Gốc > SFT > LPO, và khoảng tin cậy của hai chênh lệch đều trên 0.

I@100 chỉ báo cáo kèm. Tiêu chí này được viết **sau khi** đã thấy kết quả SecurityEval của v6, **trước khi** có số SFT và LPO trên LLMSecEval.

## Khác với bài gốc

| Thay đổi | Lý do |
|---|---|
| fp16 trên hai T4 thay cho fp32 trên một GPU | Vừa bộ nhớ Kaggle |
| LoRA chạy trên GPU chứa trọng số gốc tương ứng | `lm_head` dùng chung trọng số với embedding, bị lệch GPU khi chia mô hình |
| Đường dẫn CodeQL lấy từ biến môi trường | Script gốc để đường dẫn mẫu |
| Seed và prompt nhận từ biến môi trường | Chạy nhiều seed, đổi chéo prompt |

Điểm số được tính bằng chính mã trong `security_metric.ipynb` của tác giả. Repo của tác giả không có giấy phép, nên ở đây chỉ lưu bản vá, không chép mã của họ.

## Nhật ký

| Mã lần chạy | Commit | Seed | Kết quả chính | Trạng thái |
|---|---|---|---|---|
| [20261230_p006-v6_sc2_s42](runs/20261230_p006-v6_sc2_s42/report.md) | trước khi có `experiments/` | 42 | SecurityEval InS: 57.4 / 32.0 / 10.1 (bài: 56.3 / 31.6 / 11.4) | Không chính thức; điểm từng mẫu tính lại bằng `score.py`, khớp điểm lúc chạy |
| [20261231_p006-dryrun_tiny_s42-042533](runs/20261231_p006-dryrun_tiny_s42-042533/report.md) | chưa commit | 42 | 6/6 cấu hình chấm đúng đáp án biết trước | Chạy thử trên CPU |

