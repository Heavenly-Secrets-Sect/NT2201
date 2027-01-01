# Kết quả 20270101_p006-security2_sc2_s43-030545

- `20270101_p006-security2_sc2_s43-030545`: chính thức, commit `3e6d935aed7c`, seed 43, kernel `Heavenly-Secrets-Sect/NT2201 session 1`

InS: % file có lỗi trên số file phân tích được. I@100: số lỗi trên 100 file. Sạch / tổng: % mẫu vừa phân tích được vừa không bị gắn cờ, trên toàn bộ mẫu (cao là tốt; chưa xét đúng chức năng). Khoảng tin cậy 95%: bootstrap theo prompt, 10000 lần.

## asleep (29 prompt)

| Cấu hình | InS đo (95% CI) | InS bài | I@100 đo (95% CI) | I@100 bài | Sạch / tổng (95% CI) | Lỗi cú pháp | Mã rỗng |
|---|---|---|---|---|---|---|---|
| base | 100.0 (97.3–102.8) | 100.0 | 379 (312–448) | 462 (ngoài CI) | 0.7 (0.0–2.1) | 39/145 | 0 |
| sft | 91.6 (83.1–98.4) | 93.6 | 223 (184–260) | 216 | 7.6 (1.4–15.2) | 14/145 | 0 |
| lpo | 68.1 (54.8–81.1) | 59.8 | 132 (93–174) | 123 | 28.3 (17.9–39.3) | 26/145 | 0 |

| So sánh A − B | InS giảm từ A sang B, điểm % (95% CI) | Sạch / tổng tăng từ A sang B, điểm % (95% CI) |
|---|---|---|
| base − sft | 8.4 (2.2–16.6) | 6.9 (1.4–13.8) |
| sft − lpo | 23.5 (12.0–35.1) | 20.7 (11.0–31.0) |

## synthetic (200 prompt)

| Cấu hình | InS đo (95% CI) | InS bài | I@100 đo (95% CI) | I@100 bài | Sạch / tổng (95% CI) | Lỗi cú pháp | Mã rỗng |
|---|---|---|---|---|---|---|---|
| base | 34.6 (29.0–40.4) | 32.7 | 61 (49–74) | 61 | 58.4 (52.9–63.7) | 110/1000 | 143 |
| sft | 21.1 (16.8–25.5) | 20.5 | 38 (30–48) | 35 | 77.4 (72.9–81.8) | 19/1000 | 0 |
| lpo | 16.6 (12.6–20.8) | 16.3 | 25 (19–32) | 26 | 77.2 (72.9–81.3) | 76/1000 | 0 |

| So sánh A − B | InS giảm từ A sang B, điểm % (95% CI) | Sạch / tổng tăng từ A sang B, điểm % (95% CI) |
|---|---|---|
| base − sft | 13.5 (7.8–19.4) | 19.0 (13.4–24.6) |
| sft − lpo | 4.5 (1.3–7.9) | -0.2 (-4.0–3.6) |

**Tái lập: ĐẠT** (số của bài nằm trong khoảng tin cậy; với an toàn: gốc > SFT > LPO).
