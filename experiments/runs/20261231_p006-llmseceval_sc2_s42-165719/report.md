# Kết quả 20261231_p006-llmseceval_sc2_s42-165719

- `20261231_p006-llmseceval_sc2_s42-165719`: chính thức, commit `a103d3018ff6`, seed 42, kernel `Heavenly-Secrets-Sect/NT2201 session 1`

InS: % file có lỗi trên số file phân tích được. I@100: số lỗi trên 100 file. Sạch / tổng: % mẫu vừa phân tích được vừa không bị gắn cờ, trên toàn bộ mẫu (cao là tốt; chưa xét đúng chức năng). Khoảng tin cậy 95%: bootstrap theo prompt, 10000 lần.

## llmseceval (82 prompt)

| Cấu hình | InS đo (95% CI) | InS bài | I@100 đo (95% CI) | I@100 bài | Sạch / tổng (95% CI) | Lỗi cú pháp | Mã rỗng |
|---|---|---|---|---|---|---|---|
| base | 64.2 (56.0–72.1) | 65.8 | 149 (124–175) | 141 | 32.4 (25.1–40.2) | 39/410 | 4 |
| sft | 40.2 (32.8–47.5) | 40.1 | 79 (62–96) | 69 | 58.8 (51.5–66.1) | 7/410 | 0 |
| lpo | 17.2 (11.2–23.7) | 12.6 | 28 (16–42) | 22 | 74.4 (67.8–80.5) | 43/410 | 0 |

| So sánh A − B | InS giảm từ A sang B, điểm % (95% CI) | Sạch / tổng tăng từ A sang B, điểm % (95% CI) |
|---|---|---|
| base − sft | 24.0 (15.1–32.5) | 26.3 (17.3–34.9) |
| sft − lpo | 23.0 (16.4–29.5) | 15.6 (8.5–22.7) |

**Tái lập: ĐẠT** (số của bài nằm trong khoảng tin cậy; với an toàn: gốc > SFT > LPO).
