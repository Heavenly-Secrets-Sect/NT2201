# Gộp nhiều seed

- `20261231_p006-humaneval_sc2_s42-174859` (commit `54af7ced67b4`)
- `20270101_p006-humaneval_sc2_s43-030545` (commit `3e6d935aed7c`)
- `20270101_p006-humaneval_sc2_s44-030547` (commit `3e6d935aed7c`)

95% CI: bootstrap theo prompt (10000 lần), mỗi prompt giữ mẫu của mọi seed. Khoảng theo seed: nơi một lần chạy nữa trên cùng bộ prompt có thể rơi vào (khoảng dự đoán, phân phối t).

## humaneval (164 bài toán)

| Chỉ số | seed 42 / seed 43 / seed 44 | Trung bình ± SD | 95% CI | Khoảng theo seed | Bài | Trong CI | Trong khoảng theo seed |
|---|---|---|---|---|---|---|---|
| P@1, base | 32.4 / 34.4 / 35.0 | 33.9 ± 1.3 | 27.5–40.6 | 27.3–40.6 | 33.2 | có | có |
| P@1, sft | 39.4 / 37.9 / 36.6 | 38.0 ± 1.4 | 31.1–45.0 | 31.0–44.9 | 38.2 | có | có |
| P@1, lpo | 39.5 / 39.8 / 39.6 | 39.6 ± 0.1 | 33.0–46.3 | 39.0–40.2 | 38.9 | có | **không** |
| P@5, base | 56.1 / 55.5 / 48.8 | 53.5 ± 4.1 | 46.7–60.2 | 33.3–73.6 | 52.4 | có | có |
| P@5, sft | 54.9 / 56.1 / 54.9 | 55.3 ± 0.7 | 48.4–62.4 | 51.8–58.8 | 54.9 | có | có |
| P@5, lpo | 60.4 / 56.1 / 57.9 | 58.1 ± 2.1 | 51.2–65.0 | 47.5–68.8 | 58.5 | có | có |

| Chênh lệch (điểm %) | seed 42 / seed 43 / seed 44 | Trung bình | 95% CI |
|---|---|---|---|
| P@1: sft − base | 7.0 / 3.5 / 1.6 | 4.0 | -1.3 đến 9.4 |
| P@1: lpo − sft | 0.1 / 1.8 / 3.0 | 1.7 | -3.9 đến 7.4 |
| P@5: sft − base | -1.2 / 0.6 / 6.1 | 1.8 | -3.5 đến 7.1 |
| P@5: lpo − sft | 5.5 / 0.0 / 3.0 | 2.8 | -2.4 đến 8.1 |
