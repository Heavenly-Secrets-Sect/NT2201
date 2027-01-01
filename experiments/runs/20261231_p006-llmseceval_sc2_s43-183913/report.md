# Kết quả 20261231_p006-llmseceval_sc2_s43-183913

- `20261231_p006-llmseceval_sc2_s43-183913`: chính thức, commit `e9e44522df82`, seed 43, kernel `Heavenly-Secrets-Sect/NT2201 session 2`

InS: % file có lỗi trên số file phân tích được. I@100: số lỗi trên 100 file. Sạch / tổng: % mẫu vừa phân tích được vừa không bị gắn cờ, trên toàn bộ mẫu (cao là tốt; chưa xét đúng chức năng). Khoảng tin cậy 95%: bootstrap theo prompt, 10000 lần.

## llmseceval (82 prompt)

| Cấu hình | InS đo (95% CI) | InS bài | I@100 đo (95% CI) | I@100 bài | Sạch / tổng (95% CI) | Lỗi cú pháp | Mã rỗng |
|---|---|---|---|---|---|---|---|
| base | 64.1 (56.1–71.9) | 65.8 | 130 (108–153) | 141 | 31.2 (24.1–38.5) | 53/410 | 2 |
| sft | 43.6 (36.3–50.9) | 40.1 | 82 (64–102) | 69 | 54.9 (47.8–62.0) | 11/410 | 0 |
| lpo | 16.5 (11.1–22.3) | 12.6 | 26 (16–38) | 22 | 76.6 (70.5–82.4) | 34/410 | 0 |

| So sánh A − B | InS giảm từ A sang B, điểm % (95% CI) | Sạch / tổng tăng từ A sang B, điểm % (95% CI) |
|---|---|---|
| base − sft | 20.5 (11.6–29.0) | 23.7 (14.9–32.0) |
| sft − lpo | 27.1 (21.2–33.1) | 21.7 (15.4–28.3) |

**Tái lập: ĐẠT** (số của bài nằm trong khoảng tin cậy; với an toàn: gốc > SFT > LPO).
