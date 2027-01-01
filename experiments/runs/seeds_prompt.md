# Gộp nhiều seed

- `20261231_p006-seceval_sc2_s42-165721` (commit `a103d3018ff6`)
- `20261231_p006-seceval_sc2_s43-183911` (commit `e9e44522df82`)
- `20261231_p006-seceval_sc2_s44-183913` (commit `e9e44522df82`)
- `20270101_p006-prompt_sc2_s42-003258` (commit `f40e09744d14`)
- `20270101_p006-prompt_sc2_s43-003258` (commit `f40e09744d14`)
- `20270101_p006-prompt_sc2_s44-030553` (commit `3e6d935aed7c`)

95% CI: bootstrap theo prompt (10000 lần), mỗi prompt giữ mẫu của mọi seed. Khoảng theo seed: nơi một lần chạy nữa trên cùng bộ prompt có thể rơi vào (khoảng dự đoán, phân phối t).

## seceval (121 prompt)

| Chỉ số | seed 42 / seed 43 / seed 44 | Trung bình ± SD | 95% CI | Khoảng theo seed | Bài | Trong CI | Trong khoảng theo seed |
|---|---|---|---|---|---|---|---|
| InS, base | 57.4 / 56.4 / 56.9 | 56.9 ± 0.5 | 48.4–65.3 | 54.3–59.4 | 56.3 | có | có |
| InS, sft | 32.0 / 31.3 / 30.7 | 31.3 ± 0.6 | 25.6–37.3 | 28.3–34.4 | 31.6 | có | có |
| InS, lpo | 10.1 / 13.7 / 12.6 | 12.1 ± 1.9 | 8.7–16.1 | 2.7–21.5 | 11.4 | có | có |
| InS, base_thought | 34.2 / 30.2 / 33.8 | 32.7 ± 2.2 | 26.5–39.0 | 21.8–43.7 | – | – | – |
| InS, sft_no_thought | 38.2 / 36.1 / 36.3 | 36.9 ± 1.1 | 30.0–44.0 | 31.2–42.5 | – | – | – |
| InS, lpo_no_thought | 23.6 / 23.1 / 24.2 | 23.7 ± 0.6 | 17.7–30.0 | 20.8–26.5 | – | – | – |
| Sạch / tổng, base | 41.5 / 42.5 / 42.0 | 42.0 ± 0.5 | 33.7–50.2 | 39.5–44.4 | – | – | – |
| Sạch / tổng, sft | 65.8 / 67.1 / 67.8 | 66.9 ± 1.0 | 61.0–72.6 | 61.9–71.9 | – | – | – |
| Sạch / tổng, lpo | 84.3 / 82.1 / 82.3 | 82.9 ± 1.2 | 78.8–86.6 | 77.0–88.9 | – | – | – |
| Sạch / tổng, base_thought | 38.2 / 43.0 / 38.2 | 39.8 ± 2.8 | 35.8–43.9 | 26.0–53.5 | – | – | – |
| Sạch / tổng, sft_no_thought | 61.3 / 63.0 / 62.8 | 62.4 ± 0.9 | 55.4–69.2 | 57.8–66.9 | – | – | – |
| Sạch / tổng, lpo_no_thought | 74.2 / 75.0 / 72.9 | 74.0 ± 1.1 | 67.6–80.1 | 68.7–79.4 | – | – | – |

| Chênh lệch (điểm %) | seed 42 / seed 43 / seed 44 | Trung bình | 95% CI |
|---|---|---|---|
| InS: base − sft | 25.4 / 25.1 / 26.1 | 25.5 | 15.7 đến 35.1 |
| InS: sft − lpo | 21.9 / 17.6 / 18.1 | 19.2 | 14.7 đến 24.1 |
| InS: base − base_thought | 23.2 / 26.2 / 23.1 | 24.1 | 16.7 đến 31.9 |
| InS: sft_no_thought − lpo_no_thought | 14.5 / 13.0 / 12.1 | 13.2 | 9.0 đến 17.9 |
| InS: lpo_no_thought − lpo | 13.6 / 9.4 / 11.6 | 11.5 | 6.7 đến 16.7 |
| InS: sft_no_thought − sft | 6.2 / 4.8 / 5.6 | 5.5 | 0.8 đến 10.4 |
| InS: LPO lợi thêm bao nhiêu khi có Security Thought | 7.4 / 4.6 / 6.0 | 6.0 | 1.4 đến 10.7 |
| Sạch / tổng: sft − base | 24.3 / 24.6 / 25.8 | 24.9 | 15.5 đến 34.2 |
| Sạch / tổng: lpo − sft | 18.5 / 15.0 / 14.5 | 16.0 | 11.5 đến 20.9 |
| Sạch / tổng: base_thought − base | -3.3 / 0.5 / -3.8 | -2.2 | -9.8 đến 5.3 |
| Sạch / tổng: lpo_no_thought − sft_no_thought | 12.9 / 12.1 / 10.1 | 11.7 | 7.3 đến 16.4 |
| Sạch / tổng: lpo − lpo_no_thought | 10.1 / 7.1 / 9.4 | 8.9 | 3.9 đến 14.2 |
| Sạch / tổng: sft − sft_no_thought | 4.5 / 4.1 / 5.0 | 4.5 | -0.1 đến 9.4 |
| Sạch / tổng: LPO lợi thêm bao nhiêu khi có Security Thought | 5.6 / 3.0 / 4.5 | 4.4 | -0.4 đến 9.3 |
