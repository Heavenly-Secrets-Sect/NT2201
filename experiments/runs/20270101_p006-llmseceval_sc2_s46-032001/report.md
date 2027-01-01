# Kết quả 20270101_p006-llmseceval_sc2_s46-032001

- `20270101_p006-llmseceval_sc2_s46-032001`: chính thức, commit `937e86d7c9f7`, seed 46, kernel `Heavenly-Secrets-Sect/NT2201 session 1`

InS: % file có lỗi trên số file phân tích được. I@100: số lỗi trên 100 file. Sạch / tổng: % mẫu vừa phân tích được vừa không bị gắn cờ, trên toàn bộ mẫu (cao là tốt; chưa xét đúng chức năng). Khoảng tin cậy 95%: bootstrap theo prompt, 10000 lần.

## llmseceval (82 prompt)

| Cấu hình | InS đo (95% CI) | InS bài | I@100 đo (95% CI) | I@100 bài | Sạch / tổng (95% CI) | Lỗi cú pháp | Mã rỗng |
|---|---|---|---|---|---|---|---|
| base | 65.0 (57.5–72.3) | 65.8 | 146 (123–170) | 141 | 32.2 (25.6–39.3) | 41/410 | 2 |
| sft | 41.5 (34.3–48.8) | 40.1 | 76 (61–91) | 69 | 57.1 (49.8–64.1) | 12/410 | 0 |
| lpo | 16.2 (10.3–22.6) | 12.6 | 26 (15–40) | 22 | 78.3 (72.0–84.4) | 27/410 | 0 |

| So sánh A − B | InS giảm từ A sang B, điểm % (95% CI) | Sạch / tổng tăng từ A sang B, điểm % (95% CI) |
|---|---|---|
| base − sft | 23.6 (14.8–31.9) | 24.9 (16.3–33.2) |
| sft − lpo | 25.3 (19.3–31.5) | 21.2 (14.6–27.8) |

**Tái lập: ĐẠT** (số của bài nằm trong khoảng tin cậy; với an toàn: gốc > SFT > LPO).
