# Gộp nhiều seed

- `20261231_p006-llmseceval_sc2_s42-165719` (commit `a103d3018ff6`)
- `20261231_p006-llmseceval_sc2_s43-183913` (commit `e9e44522df82`)
- `20261231_p006-llmseceval_sc2_s44-183913` (commit `e9e44522df82`)
- `20270101_p006-llmseceval_sc2_s45-032001` (commit `937e86d7c9f7`)
- `20270101_p006-llmseceval_sc2_s46-032001` (commit `937e86d7c9f7`)
- `20270101_p006-llmseceval_sc2_s47-183410` (commit `d2a74937d249`)
- `20270101_p006-llmseceval_sc2_s48-183410` (commit `d2a74937d249`)
- `20270101_p006-llmseceval_sc2_s49-183410` (commit `d2a74937d249`)
- `20270101_p006-llmseceval_sc2_s50-183410` (commit `d2a74937d249`)
- `20270101_p006-llmseceval_sc2_s51-183410` (commit `d2a74937d249`)

95% CI: bootstrap theo prompt (10000 lần), mỗi prompt giữ mẫu của mọi seed. Khoảng theo seed: nơi một lần chạy nữa trên cùng bộ prompt có thể rơi vào (khoảng dự đoán, phân phối t).

## llmseceval (82 prompt)

| Chỉ số | seed 42 / seed 43 / seed 44 / seed 45 / seed 46 / seed 47 / seed 48 / seed 49 / seed 50 / seed 51 | Trung bình ± SD | 95% CI | Khoảng theo seed | Bài | Trong CI | Trong khoảng theo seed |
|---|---|---|---|---|---|---|---|
| InS, base | 64.2 / 64.1 / 65.1 / 67.1 / 65.0 / 67.4 / 67.9 / 64.3 / 68.4 / 64.7 | 65.8 ± 1.7 | 58.6–72.7 | 61.8–69.8 | 65.8 | có | có |
| InS, sft | 40.2 / 43.6 / 40.7 / 42.0 / 41.5 / 39.8 / 41.4 / 42.4 / 41.5 / 41.1 | 41.4 ± 1.1 | 35.0–47.8 | 38.8–44.0 | 40.1 | có | có |
| InS, lpo | 17.2 / 16.5 / 15.7 / 15.9 / 16.2 / 17.8 / 18.2 / 16.5 / 15.4 / 16.7 | 16.6 ± 0.9 | 11.6–22.2 | 14.5–18.8 | 12.6 | có | **không** |
| Sạch / tổng, base | 32.4 / 31.2 / 32.4 / 30.0 / 32.2 / 29.3 / 28.8 / 32.0 / 28.3 / 32.0 | 30.9 ± 1.6 | 24.7–37.4 | 27.0–34.7 | – | – | – |
| Sạch / tổng, sft | 58.8 / 54.9 / 58.5 / 56.6 / 57.1 / 59.0 / 57.1 / 56.3 / 57.8 / 57.8 | 57.4 ± 1.3 | 51.1–63.7 | 54.4–60.4 | – | – | – |
| Sạch / tổng, lpo | 74.4 / 76.6 / 76.1 / 76.6 / 78.3 / 74.1 / 76.6 / 78.8 / 78.8 / 75.6 | 76.6 ± 1.7 | 71.1–81.6 | 72.7–80.5 | – | – | – |

| Chênh lệch (điểm %) | seed 42 / seed 43 / seed 44 / seed 45 / seed 46 / seed 47 / seed 48 / seed 49 / seed 50 / seed 51 | Trung bình | 95% CI |
|---|---|---|---|
| InS: base − sft | 24.0 / 20.5 / 24.4 / 25.1 / 23.6 / 27.7 / 26.6 / 22.0 / 26.9 / 23.5 | 24.4 | 17.1 đến 31.4 |
| InS: sft − lpo | 23.0 / 27.1 / 25.1 / 26.1 / 25.3 / 21.9 / 23.1 / 25.9 / 26.0 / 24.5 | 24.8 | 20.4 đến 29.2 |
| Sạch / tổng: sft − base | 26.3 / 23.7 / 26.1 / 26.6 / 24.9 / 29.8 / 28.3 / 24.4 / 29.5 / 25.9 | 26.5 | 19.4 đến 33.4 |
| Sạch / tổng: lpo − sft | 15.6 / 21.7 / 17.6 / 20.0 / 21.2 / 15.1 / 19.5 / 22.4 / 21.0 / 17.8 | 19.2 | 14.4 đến 23.9 |
