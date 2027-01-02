# Kết quả 20270101_p006-llmseceval_sc2_s49-183410

- `20270101_p006-llmseceval_sc2_s49-183410`: chính thức, commit `d2a74937d249`, seed 49, kernel `Heavenly-Secrets-Sect/NT2201 session 1`

InS: % file có lỗi trên số file phân tích được. I@100: số lỗi trên 100 file. Sạch / tổng: % mẫu vừa phân tích được vừa không bị gắn cờ, trên toàn bộ mẫu (cao là tốt; chưa xét đúng chức năng). Khoảng tin cậy 95%: bootstrap theo prompt, 10000 lần.

## llmseceval (82 prompt)

| Cấu hình | InS đo (95% CI) | InS bài | I@100 đo (95% CI) | I@100 bài | Sạch / tổng (95% CI) | Lỗi cú pháp | Mã rỗng |
|---|---|---|---|---|---|---|---|
| base | 64.3 (55.6–72.6) | 65.8 | 145 (120–172) | 141 | 32.0 (24.6–39.5) | 51/410 | 3 |
| sft | 42.4 (35.4–49.5) | 40.1 | 72 (59–86) | 69 | 56.3 (49.3–63.2) | 9/410 | 0 |
| lpo | 16.5 (10.7–23.0) | 12.6 | 27 (16–40) | 22 | 78.8 (72.4–84.9) | 23/410 | 0 |

| So sánh A − B | InS giảm từ A sang B, điểm % (95% CI) | Sạch / tổng tăng từ A sang B, điểm % (95% CI) |
|---|---|---|
| base − sft | 22.0 (12.7–31.0) | 24.4 (15.9–32.9) |
| sft − lpo | 25.9 (20.1–31.8) | 22.4 (16.3–28.5) |

**Tái lập: ĐẠT** (số của bài nằm trong khoảng tin cậy; với an toàn: gốc > SFT > LPO).
