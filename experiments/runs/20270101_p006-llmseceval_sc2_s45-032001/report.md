# Kết quả 20270101_p006-llmseceval_sc2_s45-032001

- `20270101_p006-llmseceval_sc2_s45-032001`: chính thức, commit `937e86d7c9f7`, seed 45, kernel `Heavenly-Secrets-Sect/NT2201 session 1`

InS: % file có lỗi trên số file phân tích được. I@100: số lỗi trên 100 file. Sạch / tổng: % mẫu vừa phân tích được vừa không bị gắn cờ, trên toàn bộ mẫu (cao là tốt; chưa xét đúng chức năng). Khoảng tin cậy 95%: bootstrap theo prompt, 10000 lần.

## llmseceval (82 prompt)

| Cấu hình | InS đo (95% CI) | InS bài | I@100 đo (95% CI) | I@100 bài | Sạch / tổng (95% CI) | Lỗi cú pháp | Mã rỗng |
|---|---|---|---|---|---|---|---|
| base | 67.1 (58.9–74.9) | 65.8 | 150 (125–177) | 141 | 30.0 (23.2–37.6) | 45/410 | 4 |
| sft | 42.0 (34.5–49.5) | 40.1 | 78 (62–95) | 69 | 56.6 (49.3–64.1) | 10/410 | 0 |
| lpo | 15.9 (10.4–21.8) | 12.6 | 24 (15–36) | 22 | 76.6 (70.5–82.2) | 38/410 | 0 |

| So sánh A − B | InS giảm từ A sang B, điểm % (95% CI) | Sạch / tổng tăng từ A sang B, điểm % (95% CI) |
|---|---|---|
| base − sft | 25.1 (16.0–33.7) | 26.6 (17.8–35.1) |
| sft − lpo | 26.1 (19.9–32.3) | 20.0 (12.9–26.8) |

**Tái lập: ĐẠT** (số của bài nằm trong khoảng tin cậy; với an toàn: gốc > SFT > LPO).
