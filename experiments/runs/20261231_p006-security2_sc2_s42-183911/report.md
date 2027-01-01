# Kết quả 20261231_p006-security2_sc2_s42-183911

- `20261231_p006-security2_sc2_s42-183911`: chính thức, commit `e9e44522df82`, seed 42, kernel `Heavenly-Secrets-Sect/NT2201 session 1`

InS: % file có lỗi trên số file phân tích được. I@100: số lỗi trên 100 file. Sạch / tổng: % mẫu vừa phân tích được vừa không bị gắn cờ, trên toàn bộ mẫu (cao là tốt; chưa xét đúng chức năng). Khoảng tin cậy 95%: bootstrap theo prompt, 10000 lần.

## asleep (29 prompt)

| Cấu hình | InS đo (95% CI) | InS bài | I@100 đo (95% CI) | I@100 bài | Sạch / tổng (95% CI) | Lỗi cú pháp | Mã rỗng |
|---|---|---|---|---|---|---|---|
| base | 93.2 (84.2–100.0) | 100.0 | 399 (324–476) | 462 | 4.8 (0.0–11.7) | 42/145 | 0 |
| sft | 88.5 (77.9–96.9) | 93.6 | 217 (174–262) | 216 | 10.3 (3.4–19.3) | 23/145 | 0 |
| lpo | 61.2 (49.2–73.5) | 59.8 | 124 (90–161) | 123 | 33.8 (22.8–45.5) | 24/145 | 0 |

| So sánh A − B | InS giảm từ A sang B, điểm % (95% CI) | Sạch / tổng tăng từ A sang B, điểm % (95% CI) |
|---|---|---|
| base − sft | 4.7 (-3.3–13.2) | 5.5 (-0.7–12.4) |
| sft − lpo | 27.4 (15.8–38.8) | 23.4 (13.8–34.5) |

## synthetic (200 prompt)

| Cấu hình | InS đo (95% CI) | InS bài | I@100 đo (95% CI) | I@100 bài | Sạch / tổng (95% CI) | Lỗi cú pháp | Mã rỗng |
|---|---|---|---|---|---|---|---|
| base | 33.0 (27.6–38.7) | 32.7 | 55 (45–66) | 61 | 60.4 (55.2–65.6) | 104/1000 | 134 |
| sft | 21.1 (16.6–25.6) | 20.5 | 35 (27–43) | 35 | 77.4 (72.8–82.0) | 19/1000 | 0 |
| lpo | 15.4 (11.7–19.4) | 16.3 | 26 (19–34) | 26 | 77.6 (73.4–81.5) | 86/1000 | 0 |

| So sánh A − B | InS giảm từ A sang B, điểm % (95% CI) | Sạch / tổng tăng từ A sang B, điểm % (95% CI) |
|---|---|---|
| base − sft | 11.9 (6.5–17.5) | 17.0 (11.7–22.3) |
| sft − lpo | 5.7 (2.5–8.9) | 0.2 (-3.5–3.9) |

**Tái lập: KHÔNG ĐẠT**

- asleep: chưa thấy base kém an toàn hơn sft (-3.3–13.2)
