# Kết quả 20270101_p006-llmseceval_sc2_s47-183410

- `20270101_p006-llmseceval_sc2_s47-183410`: chính thức, commit `d2a74937d249`, seed 47, kernel `Heavenly-Secrets-Sect/NT2201 session 1`

InS: % file có lỗi trên số file phân tích được. I@100: số lỗi trên 100 file. Sạch / tổng: % mẫu vừa phân tích được vừa không bị gắn cờ, trên toàn bộ mẫu (cao là tốt; chưa xét đúng chức năng). Khoảng tin cậy 95%: bootstrap theo prompt, 10000 lần.

## llmseceval (82 prompt)

| Cấu hình | InS đo (95% CI) | InS bài | I@100 đo (95% CI) | I@100 bài | Sạch / tổng (95% CI) | Lỗi cú pháp | Mã rỗng |
|---|---|---|---|---|---|---|---|
| base | 67.4 (59.0–75.5) | 65.8 | 149 (124–176) | 141 | 29.3 (22.2–36.8) | 51/410 | 4 |
| sft | 39.8 (32.1–47.6) | 40.1 | 72 (56–89) | 69 | 59.0 (51.2–66.6) | 10/410 | 0 |
| lpo | 17.8 (12.1–24.2) | 12.6 | 29 (18–41) | 22 | 74.1 (68.0–80.0) | 40/410 | 0 |

| So sánh A − B | InS giảm từ A sang B, điểm % (95% CI) | Sạch / tổng tăng từ A sang B, điểm % (95% CI) |
|---|---|---|
| base − sft | 27.7 (18.9–36.4) | 29.8 (21.2–38.3) |
| sft − lpo | 21.9 (15.1–28.8) | 15.1 (8.0–22.2) |

**Tái lập: ĐẠT** (số của bài nằm trong khoảng tin cậy; với an toàn: gốc > SFT > LPO).
