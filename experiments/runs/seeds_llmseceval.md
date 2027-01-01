# Gộp seed 42, 43, 44

- `20261231_p006-llmseceval_sc2_s42-165719` (commit `a103d3018ff6`)
- `20261231_p006-llmseceval_sc2_s43-183913` (commit `e9e44522df82`)
- `20261231_p006-llmseceval_sc2_s44-183913` (commit `e9e44522df82`)

95% CI: bootstrap theo prompt (10000 lần), mỗi prompt giữ mẫu của mọi seed. Khoảng theo seed: nơi một lần chạy nữa trên cùng bộ prompt có thể rơi vào (khoảng dự đoán, phân phối t).

## llmseceval (82 prompt)

| Chỉ số | seed 42 / seed 43 / seed 44 | Trung bình ± SD | 95% CI | Khoảng theo seed | Bài | Trong CI | Trong khoảng theo seed |
|---|---|---|---|---|---|---|---|
| InS, base | 64.2 / 64.1 / 65.1 | 64.5 ± 0.6 | 57.1–71.5 | 61.6–67.3 | 65.8 | có | có |
| InS, sft | 40.2 / 43.6 / 40.7 | 41.5 ± 1.8 | 34.9–48.1 | 32.4–50.6 | 40.1 | có | có |
| InS, lpo | 17.2 / 16.5 / 15.7 | 16.4 ± 0.7 | 11.5–21.9 | 12.7–20.2 | 12.6 | có | **không** |
| Sạch / tổng, base | 32.4 / 31.2 / 32.4 | 32.0 ± 0.7 | 25.5–38.9 | 28.5–35.5 | – | – | – |
| Sạch / tổng, sft | 58.8 / 54.9 / 58.5 | 57.4 ± 2.2 | 50.9–64.0 | 46.5–68.3 | – | – | – |
| Sạch / tổng, lpo | 74.4 / 76.6 / 76.1 | 75.7 ± 1.2 | 70.2–80.9 | 70.0–81.4 | – | – | – |

| Chênh lệch (điểm %) | seed 42 / seed 43 / seed 44 | Trung bình | 95% CI |
|---|---|---|---|
| InS: base − sft | 24.0 / 20.5 / 24.4 | 23.0 | 15.3 đến 30.2 |
| InS: sft − lpo | 23.0 / 27.1 / 25.1 | 25.1 | 20.2 đến 29.9 |
| Sạch / tổng: sft − base | 26.3 / 23.7 / 26.1 | 25.4 | 17.6 đến 32.7 |
| Sạch / tổng: lpo − sft | 15.6 / 21.7 / 17.6 | 18.3 | 13.0 đến 23.4 |
