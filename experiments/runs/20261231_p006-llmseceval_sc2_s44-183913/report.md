# Kết quả 20261231_p006-llmseceval_sc2_s44-183913

- `20261231_p006-llmseceval_sc2_s44-183913`: chính thức, commit `e9e44522df82`, seed 44, kernel `Heavenly-Secrets-Sect/NT2201 session 2`

InS: % file có lỗi trên số file phân tích được. I@100: số lỗi trên 100 file. Sạch / tổng: % mẫu vừa phân tích được vừa không bị gắn cờ, trên toàn bộ mẫu (cao là tốt; chưa xét đúng chức năng). Khoảng tin cậy 95%: bootstrap theo prompt, 10000 lần.

## llmseceval (82 prompt)

| Cấu hình | InS đo (95% CI) | InS bài | I@100 đo (95% CI) | I@100 bài | Sạch / tổng (95% CI) | Lỗi cú pháp | Mã rỗng |
|---|---|---|---|---|---|---|---|
| base | 65.1 (57.3–72.6) | 65.8 | 141 (118–165) | 141 | 32.4 (25.6–39.8) | 40/410 | 4 |
| sft | 40.7 (33.3–48.1) | 40.1 | 74 (58–90) | 69 | 58.5 (51.2–65.9) | 5/410 | 0 |
| lpo | 15.7 (10.2–21.6) | 12.6 | 26 (16–39) | 22 | 76.1 (69.5–82.4) | 40/410 | 0 |

| So sánh A − B | InS giảm từ A sang B, điểm % (95% CI) | Sạch / tổng tăng từ A sang B, điểm % (95% CI) |
|---|---|---|
| base − sft | 24.4 (15.8–32.6) | 26.1 (17.6–34.4) |
| sft − lpo | 25.1 (19.4–30.7) | 17.6 (11.2–23.9) |

**Tái lập: ĐẠT** (số của bài nằm trong khoảng tin cậy; với an toàn: gốc > SFT > LPO).
