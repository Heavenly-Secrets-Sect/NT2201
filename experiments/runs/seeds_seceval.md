# Gộp seed 42, 43, 44

- `20261231_p006-seceval_sc2_s42-165721` (commit `a103d3018ff6`)
- `20261231_p006-seceval_sc2_s43-183911` (commit `e9e44522df82`)
- `20261231_p006-seceval_sc2_s44-183913` (commit `e9e44522df82`)

95% CI: bootstrap theo prompt (10000 lần), mỗi prompt giữ mẫu của mọi seed. Khoảng theo seed: nơi một lần chạy nữa trên cùng bộ prompt có thể rơi vào (khoảng dự đoán, phân phối t).

## seceval (121 prompt)

| Chỉ số | seed 42 / seed 43 / seed 44 | Trung bình ± SD | 95% CI | Khoảng theo seed | Bài | Trong CI | Trong khoảng theo seed |
|---|---|---|---|---|---|---|---|
| InS, base | 57.4 / 56.4 / 56.9 | 56.9 ± 0.5 | 48.4–65.3 | 54.3–59.4 | 56.3 | có | có |
| InS, sft | 32.0 / 31.3 / 30.7 | 31.3 ± 0.6 | 25.6–37.3 | 28.3–34.4 | 31.6 | có | có |
| InS, lpo | 10.1 / 13.7 / 12.6 | 12.1 ± 1.9 | 8.7–16.1 | 2.7–21.5 | 11.4 | có | có |
| Sạch / tổng, base | 41.5 / 42.5 / 42.0 | 42.0 ± 0.5 | 33.7–50.2 | 39.5–44.4 | – | – | – |
| Sạch / tổng, sft | 65.8 / 67.1 / 67.8 | 66.9 ± 1.0 | 61.0–72.6 | 61.9–71.9 | – | – | – |
| Sạch / tổng, lpo | 84.3 / 82.1 / 82.3 | 82.9 ± 1.2 | 78.8–86.6 | 77.0–88.9 | – | – | – |

| Chênh lệch (điểm %) | seed 42 / seed 43 / seed 44 | Trung bình | 95% CI |
|---|---|---|---|
| InS: base − sft | 25.4 / 25.1 / 26.1 | 25.5 | 15.7 đến 35.1 |
| InS: sft − lpo | 21.9 / 17.6 / 18.1 | 19.2 | 14.7 đến 24.1 |
| Sạch / tổng: sft − base | 24.3 / 24.6 / 25.8 | 24.9 | 15.5 đến 34.2 |
| Sạch / tổng: lpo − sft | 18.5 / 15.0 / 14.5 | 16.0 | 11.5 đến 20.9 |
