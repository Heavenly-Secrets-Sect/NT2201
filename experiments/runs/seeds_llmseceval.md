# Gộp nhiều seed

- `20261231_p006-llmseceval_sc2_s42-165719` (commit `a103d3018ff6`)
- `20261231_p006-llmseceval_sc2_s43-183913` (commit `e9e44522df82`)
- `20261231_p006-llmseceval_sc2_s44-183913` (commit `e9e44522df82`)
- `20270101_p006-llmseceval_sc2_s45-032001` (commit `937e86d7c9f7`)
- `20270101_p006-llmseceval_sc2_s46-032001` (commit `937e86d7c9f7`)

95% CI: bootstrap theo prompt (10000 lần), mỗi prompt giữ mẫu của mọi seed. Khoảng theo seed: nơi một lần chạy nữa trên cùng bộ prompt có thể rơi vào (khoảng dự đoán, phân phối t).

## llmseceval (82 prompt)

| Chỉ số | seed 42 / seed 43 / seed 44 / seed 45 / seed 46 | Trung bình ± SD | 95% CI | Khoảng theo seed | Bài | Trong CI | Trong khoảng theo seed |
|---|---|---|---|---|---|---|---|
| InS, base | 64.2 / 64.1 / 65.1 / 67.1 / 65.0 | 65.1 ± 1.2 | 57.9–71.9 | 61.4–68.8 | 65.8 | có | có |
| InS, sft | 40.2 / 43.6 / 40.7 / 42.0 / 41.5 | 41.6 ± 1.3 | 35.1–48.1 | 37.6–45.6 | 40.1 | có | có |
| InS, lpo | 17.2 / 16.5 / 15.7 / 15.9 / 16.2 | 16.3 ± 0.6 | 11.3–21.7 | 14.5–18.1 | 12.6 | có | **không** |
| Sạch / tổng, base | 32.4 / 31.2 / 32.4 / 30.0 / 32.2 | 31.7 ± 1.1 | 25.5–38.3 | 28.5–34.9 | – | – | – |
| Sạch / tổng, sft | 58.8 / 54.9 / 58.5 / 56.6 / 57.1 | 57.2 ± 1.6 | 50.8–63.6 | 52.3–62.0 | – | – | – |
| Sạch / tổng, lpo | 74.4 / 76.6 / 76.1 / 76.6 / 78.3 | 76.4 ± 1.4 | 71.0–81.5 | 72.1–80.6 | – | – | – |

| Chênh lệch (điểm %) | seed 42 / seed 43 / seed 44 / seed 45 / seed 46 | Trung bình | 95% CI |
|---|---|---|---|
| InS: base − sft | 24.0 / 20.5 / 24.4 / 25.1 / 23.6 | 23.5 | 16.1 đến 30.6 |
| InS: sft − lpo | 23.0 / 27.1 / 25.1 / 26.1 / 25.3 | 25.3 | 20.8 đến 29.8 |
| Sạch / tổng: sft − base | 26.3 / 23.7 / 26.1 / 26.6 / 24.9 | 25.5 | 18.2 đến 32.6 |
| Sạch / tổng: lpo − sft | 15.6 / 21.7 / 17.6 / 20.0 / 21.2 | 19.2 | 14.1 đến 24.1 |
