# Kết quả 20270101_p006-llmseceval_sc2_s51-183410

- `20270101_p006-llmseceval_sc2_s51-183410`: chính thức, commit `d2a74937d249`, seed 51, kernel `Heavenly-Secrets-Sect/NT2201 session 1`

InS: % file có lỗi trên số file phân tích được. I@100: số lỗi trên 100 file. Sạch / tổng: % mẫu vừa phân tích được vừa không bị gắn cờ, trên toàn bộ mẫu (cao là tốt; chưa xét đúng chức năng). Khoảng tin cậy 95%: bootstrap theo prompt, 10000 lần.

## llmseceval (82 prompt)

| Cấu hình | InS đo (95% CI) | InS bài | I@100 đo (95% CI) | I@100 bài | Sạch / tổng (95% CI) | Lỗi cú pháp | Mã rỗng |
|---|---|---|---|---|---|---|---|
| base | 64.7 (56.4–72.8) | 65.8 | 142 (117–167) | 141 | 32.0 (24.6–39.5) | 45/410 | 5 |
| sft | 41.1 (33.7–48.5) | 40.1 | 71 (56–86) | 69 | 57.8 (50.7–65.1) | 9/410 | 0 |
| lpo | 16.7 (10.7–23.3) | 12.6 | 28 (16–41) | 22 | 75.6 (69.3–81.5) | 38/410 | 0 |

| So sánh A − B | InS giảm từ A sang B, điểm % (95% CI) | Sạch / tổng tăng từ A sang B, điểm % (95% CI) |
|---|---|---|
| base − sft | 23.5 (15.4–31.5) | 25.9 (18.3–33.4) |
| sft − lpo | 24.5 (18.6–30.4) | 17.8 (11.5–23.9) |

**Tái lập: ĐẠT** (số của bài nằm trong khoảng tin cậy; với an toàn: gốc > SFT > LPO).
