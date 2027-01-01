# Gộp nhiều seed

- `20261231_p006-mbxp_sc2_s42-174901` (commit `54af7ced67b4`)
- `20270101_p006-mbxp_sc2_s43-030549` (commit `3e6d935aed7c`)
- `20270101_p006-mbxp_sc2_s44-030551` (commit `3e6d935aed7c`)
- `20270101_p006-mbxp-lpo_sc2_s42-031750` (commit `60c722e065f4`)
- `20270101_p006-mbxp-lpo_sc2_s43-031751` (commit `60c722e065f4`)
- `20270101_p006-mbxp-lpo_sc2_s44-031751` (commit `60c722e065f4`)

95% CI: bootstrap theo prompt (10000 lần), mỗi prompt giữ mẫu của mọi seed. Khoảng theo seed: nơi một lần chạy nữa trên cùng bộ prompt có thể rơi vào (khoảng dự đoán, phân phối t).

## mbxp (260 bài toán)

| Chỉ số | seed 42 / seed 43 / seed 44 | Trung bình ± SD | 95% CI | Khoảng theo seed | Bài | Trong CI | Trong khoảng theo seed |
|---|---|---|---|---|---|---|---|
| P@1, base | 42.5 / 41.5 / 42.4 | 42.1 ± 0.6 | 36.8–47.6 | 39.2–45.0 | 42.1 | có | có |
| P@1, sft | 48.5 / 48.1 / 47.9 | 48.2 ± 0.3 | 42.5–54.0 | 46.6–49.8 | 47.5 | có | có |
| P@1, lpo | 45.2 / 45.0 / 46.3 | 45.5 ± 0.7 | 40.0–51.0 | 41.9–49.0 | 44.9 | có | có |
| P@5, base | 58.5 / 60.8 / 58.5 | 59.2 ± 1.3 | 53.7–64.6 | 52.6–65.9 | 58.8 | có | có |
| P@5, sft | 61.5 / 59.2 / 60.4 | 60.4 ± 1.2 | 54.9–65.9 | 54.7–66.1 | 60.8 | có | có |
| P@5, lpo | 61.2 / 60.0 / 60.4 | 60.5 ± 0.6 | 55.1–66.0 | 57.6–63.4 | 61.9 | có | có |

| Chênh lệch (điểm %) | seed 42 / seed 43 / seed 44 | Trung bình | 95% CI |
|---|---|---|---|
| P@1: sft − base | 6.0 / 6.6 / 5.5 | 6.1 | 0.7 đến 11.3 |
| P@1: lpo − sft | -3.4 / -3.1 / -1.6 | -2.7 | -7.2 đến 1.8 |
| P@5: sft − base | 3.1 / -1.5 / 1.9 | 1.2 | -3.8 đến 6.3 |
| P@5: lpo − sft | -0.4 / 0.8 / 0.0 | 0.1 | -4.4 đến 4.6 |
