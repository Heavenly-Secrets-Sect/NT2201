# Gộp nhiều seed

- `20261231_p006-humaneval_sc2_s42-174859` (commit `54af7ced67b4`)
- `20270101_p006-humaneval_sc2_s43-030545` (commit `3e6d935aed7c`)
- `20270101_p006-humaneval_sc2_s44-030547` (commit `3e6d935aed7c`)
- `20270101_p006-humaneval_sc2_s45-200410` (commit `d2a74937d249`)
- `20270101_p006-humaneval_sc2_s46-214911` (commit `d2a74937d249`)

95% CI: bootstrap theo prompt (10000 lần), mỗi prompt giữ mẫu của mọi seed. Khoảng theo seed: nơi một lần chạy nữa trên cùng bộ prompt có thể rơi vào (khoảng dự đoán, phân phối t).

## humaneval (164 bài toán)

| Chỉ số | seed 42 / seed 43 / seed 44 / seed 45 / seed 46 | Trung bình ± SD | 95% CI | Khoảng theo seed | Bài | Trong CI | Trong khoảng theo seed |
|---|---|---|---|---|---|---|---|
| P@1, base | 32.4 / 34.4 / 35.0 / 35.0 / 33.8 | 34.1 ± 1.1 | 27.6–40.8 | 30.9–37.4 | 33.2 | có | có |
| P@1, sft | 39.4 / 37.9 / 36.6 / 38.0 / 38.3 | 38.0 ± 1.0 | 31.2–45.1 | 35.0–41.1 | 38.2 | có | có |
| P@1, lpo | 39.5 / 39.8 / 39.6 / 40.6 / 39.5 | 39.8 ± 0.5 | 33.2–46.5 | 38.4–41.2 | 38.9 | có | có |
| P@5, base | 56.1 / 55.5 / 48.8 / 54.9 / 54.9 | 54.0 ± 3.0 | 47.4–60.6 | 45.0–63.1 | 52.4 | có | có |
| P@5, sft | 54.9 / 56.1 / 54.9 / 58.5 / 56.1 | 56.1 ± 1.5 | 49.3–62.9 | 51.6–60.6 | 54.9 | có | có |
| P@5, lpo | 60.4 / 56.1 / 57.9 / 56.7 / 57.3 | 57.7 ± 1.6 | 50.7–64.3 | 52.7–62.7 | 58.5 | có | có |

| Chênh lệch (điểm %) | seed 42 / seed 43 / seed 44 / seed 45 / seed 46 | Trung bình | 95% CI |
|---|---|---|---|
| P@1: sft − base | 7.0 / 3.5 / 1.6 / 3.0 / 4.5 | 3.9 | -1.4 đến 9.4 |
| P@1: lpo − sft | 0.1 / 1.8 / 3.0 / 2.6 / 1.2 | 1.8 | -3.8 đến 7.3 |
| P@5: sft − base | -1.2 / 0.6 / 6.1 / 3.7 / 1.2 | 2.1 | -2.9 đến 7.2 |
| P@5: lpo − sft | 5.5 / 0.0 / 3.0 / -1.8 / 1.2 | 1.6 | -3.4 đến 6.5 |
