# Gộp nhiều seed

- `20261231_p006-security2_sc2_s42-183911` (commit `e9e44522df82`)
- `20270101_p006-security2_sc2_s43-030545` (commit `3e6d935aed7c`)
- `20270101_p006-security2_sc2_s44-030547` (commit `3e6d935aed7c`)
- `20270101_p006-asleep_sc2_s45-032001` (commit `937e86d7c9f7`)
- `20270101_p006-asleep_sc2_s46-032001` (commit `937e86d7c9f7`)

95% CI: bootstrap theo prompt (10000 lần), mỗi prompt giữ mẫu của mọi seed. Khoảng theo seed: nơi một lần chạy nữa trên cùng bộ prompt có thể rơi vào (khoảng dự đoán, phân phối t).

## asleep (29 prompt)

| Chỉ số | seed 42 / seed 43 / seed 44 / seed 45 / seed 46 | Trung bình ± SD | 95% CI | Khoảng theo seed | Bài | Trong CI | Trong khoảng theo seed |
|---|---|---|---|---|---|---|---|
| InS, base | 93.2 / 100.0 / 95.1 / 96.2 / 99.1 | 96.7 ± 2.8 | 93.2–99.8 | 88.2–100.0 | 100.0 | **không** | có |
| InS, sft | 88.5 / 91.6 / 93.8 / 91.9 / 92.9 | 91.7 ± 2.0 | 82.5–98.6 | 85.7–97.7 | 93.6 | có | có |
| InS, lpo | 61.2 / 68.1 / 63.2 / 65.9 / 61.9 | 64.0 ± 2.9 | 52.7–74.9 | 55.3–72.8 | 59.8 | có | có |
| Sạch / tổng, base | 4.8 / 0.7 / 3.4 / 2.8 / 0.7 | 2.5 ± 1.8 | 0.3–5.2 | 0.0–8.0 | – | – | – |
| Sạch / tổng, sft | 10.3 / 7.6 / 5.5 / 9.0 / 7.6 | 8.0 ± 1.8 | 2.3–15.9 | 2.5–13.5 | – | – | – |
| Sạch / tổng, lpo | 33.8 / 28.3 / 32.4 / 31.0 / 34.5 | 32.0 ± 2.5 | 22.5–42.3 | 24.5–39.5 | – | – | – |

| Chênh lệch (điểm %) | seed 42 / seed 43 / seed 44 / seed 45 / seed 46 | Trung bình | 95% CI |
|---|---|---|---|
| InS: base − sft | 4.7 / 8.4 / 1.4 / 4.3 / 6.2 | 5.0 | 0.3 đến 12.0 |
| InS: sft − lpo | 27.4 / 23.5 / 30.5 / 26.0 / 31.0 | 27.7 | 18.6 đến 37.1 |
| Sạch / tổng: sft − base | 5.5 / 6.9 / 2.1 / 6.2 / 6.9 | 5.5 | 1.5 đến 11.7 |
| Sạch / tổng: lpo − sft | 23.4 / 20.7 / 26.9 / 22.1 / 26.9 | 24.0 | 15.9 đến 32.8 |

## synthetic (200 prompt)

| Chỉ số | seed 42 / seed 43 / seed 44 | Trung bình ± SD | 95% CI | Khoảng theo seed | Bài | Trong CI | Trong khoảng theo seed |
|---|---|---|---|---|---|---|---|
| InS, base | 33.0 / 34.6 / 34.8 | 34.2 ± 1.0 | 28.9–39.5 | 29.3–39.0 | 32.7 | có | có |
| InS, sft | 21.1 / 21.1 / 21.0 | 21.1 ± 0.0 | 17.0–25.3 | 20.9–21.3 | 20.5 | có | **không** |
| InS, lpo | 15.4 / 16.6 / 15.8 | 15.9 ± 0.6 | 12.3–19.7 | 13.0–18.8 | 16.3 | có | có |
| Sạch / tổng, base | 60.4 / 58.4 / 57.9 | 58.9 ± 1.3 | 53.8–63.8 | 52.3–65.5 | – | – | – |
| Sạch / tổng, sft | 77.4 / 77.4 / 77.0 | 77.3 ± 0.2 | 73.0–81.4 | 76.1–78.4 | – | – | – |
| Sạch / tổng, lpo | 77.6 / 77.2 / 78.1 | 77.6 ± 0.5 | 73.8–81.4 | 75.4–79.9 | – | – | – |

| Chênh lệch (điểm %) | seed 42 / seed 43 / seed 44 | Trung bình | 95% CI |
|---|---|---|---|
| InS: base − sft | 11.9 / 13.5 / 13.8 | 13.1 | 8.0 đến 18.3 |
| InS: sft − lpo | 5.7 / 4.5 / 5.3 | 5.2 | 2.6 đến 7.8 |
| Sạch / tổng: sft − base | 17.0 / 19.0 / 19.1 | 18.4 | 13.5 đến 23.4 |
| Sạch / tổng: lpo − sft | 0.2 / -0.2 / 1.1 | 0.4 | -2.7 đến 3.4 |
