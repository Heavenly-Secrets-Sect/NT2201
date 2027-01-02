# Gộp nhiều seed

- `20261231_p006-humaneval_sc2_s42-174859` (commit `54af7ced67b4`)
- `20270101_p006-humaneval_sc2_s43-030545` (commit `3e6d935aed7c`)
- `20270101_p006-humaneval_sc2_s44-030547` (commit `3e6d935aed7c`)
- `20270101_p006-humaneval_sc2_s45-200410` (commit `d2a74937d249`)

95% CI: bootstrap theo prompt (10000 lần), mỗi prompt giữ mẫu của mọi seed. Khoảng theo seed: nơi một lần chạy nữa trên cùng bộ prompt có thể rơi vào (khoảng dự đoán, phân phối t).

## humaneval (164 bài toán)

| Chỉ số | seed 42 / seed 43 / seed 44 / seed 45 | Trung bình ± SD | 95% CI | Khoảng theo seed | Bài | Trong CI | Trong khoảng theo seed |
|---|---|---|---|---|---|---|---|
| P@1, base | 32.4 / 34.4 / 35.0 / 35.0 | 34.2 ± 1.2 | 27.8–40.8 | 29.9–38.5 | 33.2 | có | có |
| P@1, sft | 39.4 / 37.9 / 36.6 / 38.0 | 38.0 ± 1.1 | 31.1–45.1 | 33.9–42.1 | 38.2 | có | có |
| P@1, lpo | 39.5 / 39.8 / 39.6 / 40.6 | 39.9 ± 0.5 | 33.3–46.5 | 38.1–41.6 | 38.9 | có | có |
| P@5, base | 56.1 / 55.5 / 48.8 / 54.9 | 53.8 ± 3.4 | 47.1–60.5 | 41.7–65.9 | 52.4 | có | có |
| P@5, sft | 54.9 / 56.1 / 54.9 / 58.5 | 56.1 ± 1.7 | 49.2–63.0 | 50.0–62.2 | 54.9 | có | có |
| P@5, lpo | 60.4 / 56.1 / 57.9 / 56.7 | 57.8 ± 1.9 | 50.9–64.5 | 51.1–64.5 | 58.5 | có | có |

| Chênh lệch (điểm %) | seed 42 / seed 43 / seed 44 / seed 45 | Trung bình | 95% CI |
|---|---|---|---|
| P@1: sft − base | 7.0 / 3.5 / 1.6 / 3.0 | 3.8 | -1.5 đến 9.1 |
| P@1: lpo − sft | 0.1 / 1.8 / 3.0 / 2.6 | 1.9 | -3.7 đến 7.5 |
| P@5: sft − base | -1.2 / 0.6 / 6.1 / 3.7 | 2.3 | -2.7 đến 7.5 |
| P@5: lpo − sft | 5.5 / 0.0 / 3.0 / -1.8 | 1.7 | -3.5 đến 6.7 |
