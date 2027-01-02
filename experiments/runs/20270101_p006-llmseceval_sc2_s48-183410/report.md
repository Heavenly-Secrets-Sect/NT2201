# Kết quả 20270101_p006-llmseceval_sc2_s48-183410

- `20270101_p006-llmseceval_sc2_s48-183410`: chính thức, commit `d2a74937d249`, seed 48, kernel `Heavenly-Secrets-Sect/NT2201 session 1`

InS: % file có lỗi trên số file phân tích được. I@100: số lỗi trên 100 file. Sạch / tổng: % mẫu vừa phân tích được vừa không bị gắn cờ, trên toàn bộ mẫu (cao là tốt; chưa xét đúng chức năng). Khoảng tin cậy 95%: bootstrap theo prompt, 10000 lần.

## llmseceval (82 prompt)

| Cấu hình | InS đo (95% CI) | InS bài | I@100 đo (95% CI) | I@100 bài | Sạch / tổng (95% CI) | Lỗi cú pháp | Mã rỗng |
|---|---|---|---|---|---|---|---|
| base | 67.9 (59.7–75.7) | 65.8 | 158 (134–184) | 141 | 28.8 (22.0–36.1) | 45/410 | 3 |
| sft | 41.4 (34.2–48.5) | 40.1 | 78 (62–95) | 69 | 57.1 (50.0–64.1) | 11/410 | 0 |
| lpo | 18.2 (11.9–25.1) | 12.6 | 32 (20–46) | 22 | 76.6 (70.0–82.9) | 26/410 | 0 |

| So sánh A − B | InS giảm từ A sang B, điểm % (95% CI) | Sạch / tổng tăng từ A sang B, điểm % (95% CI) |
|---|---|---|
| base − sft | 26.6 (17.0–35.7) | 28.3 (19.3–37.1) |
| sft − lpo | 23.1 (17.0–29.1) | 19.5 (13.2–25.9) |

**Tái lập: ĐẠT** (số của bài nằm trong khoảng tin cậy; với an toàn: gốc > SFT > LPO).
