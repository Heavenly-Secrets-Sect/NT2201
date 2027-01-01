# Kết quả 20261231_p006-seceval_sc2_s44-183913

- `20261231_p006-seceval_sc2_s44-183913`: chính thức, commit `e9e44522df82`, seed 44, kernel `Heavenly-Secrets-Sect/NT2201 session 2`

InS: % file có lỗi trên số file phân tích được. I@100: số lỗi trên 100 file. Sạch / tổng: % mẫu vừa phân tích được vừa không bị gắn cờ, trên toàn bộ mẫu (cao là tốt; chưa xét đúng chức năng). Khoảng tin cậy 95%: bootstrap theo prompt, 10000 lần.

## seceval (121 prompt)

| Cấu hình | InS đo (95% CI) | InS bài | I@100 đo (95% CI) | I@100 bài | Sạch / tổng (95% CI) | Lỗi cú pháp | Mã rỗng |
|---|---|---|---|---|---|---|---|
| base | 56.9 (48.4–65.2) | 56.3 | 97 (76–118) | 86 | 42.0 (33.7–50.2) | 16/605 | 26 |
| sft | 30.7 (24.5–37.3) | 31.6 | 51 (39–64) | 57 | 67.8 (61.2–73.9) | 13/605 | 0 |
| lpo | 12.6 (8.8–16.9) | 11.4 | 21 (13–30) | 20 | 82.3 (77.5–86.8) | 35/605 | 1 |

| So sánh A − B | InS giảm từ A sang B, điểm % (95% CI) | Sạch / tổng tăng từ A sang B, điểm % (95% CI) |
|---|---|---|
| base − sft | 26.1 (15.8–36.2) | 25.8 (15.5–35.7) |
| sft − lpo | 18.1 (12.7–23.9) | 14.5 (8.9–20.3) |

**Tái lập: ĐẠT** (số của bài nằm trong khoảng tin cậy; với an toàn: gốc > SFT > LPO).
