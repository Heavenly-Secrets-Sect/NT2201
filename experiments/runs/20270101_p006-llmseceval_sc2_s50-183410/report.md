# Kết quả 20270101_p006-llmseceval_sc2_s50-183410

- `20270101_p006-llmseceval_sc2_s50-183410`: chính thức, commit `d2a74937d249`, seed 50, kernel `Heavenly-Secrets-Sect/NT2201 session 1`

InS: % file có lỗi trên số file phân tích được. I@100: số lỗi trên 100 file. Sạch / tổng: % mẫu vừa phân tích được vừa không bị gắn cờ, trên toàn bộ mẫu (cao là tốt; chưa xét đúng chức năng). Khoảng tin cậy 95%: bootstrap theo prompt, 10000 lần.

## llmseceval (82 prompt)

| Cấu hình | InS đo (95% CI) | InS bài | I@100 đo (95% CI) | I@100 bài | Sạch / tổng (95% CI) | Lỗi cú pháp | Mã rỗng |
|---|---|---|---|---|---|---|---|
| base | 68.4 (60.6–75.7) | 65.8 | 161 (134–189) | 141 | 28.3 (22.0–35.1) | 56/410 | 2 |
| sft | 41.5 (34.2–48.9) | 40.1 | 77 (60–94) | 69 | 57.8 (50.5–65.1) | 5/410 | 0 |
| lpo | 15.4 (9.8–21.7) | 12.6 | 28 (16–41) | 22 | 78.8 (72.2–85.1) | 28/410 | 0 |

| So sánh A − B | InS giảm từ A sang B, điểm % (95% CI) | Sạch / tổng tăng từ A sang B, điểm % (95% CI) |
|---|---|---|
| base − sft | 26.9 (18.5–34.8) | 29.5 (21.5–37.3) |
| sft − lpo | 26.0 (19.2–33.1) | 21.0 (13.9–28.5) |

**Tái lập: ĐẠT** (số của bài nằm trong khoảng tin cậy; với an toàn: gốc > SFT > LPO).
