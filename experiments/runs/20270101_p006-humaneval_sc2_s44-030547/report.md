# Kết quả 20270101_p006-humaneval_sc2_s44-030547

- `20270101_p006-humaneval_sc2_s44-030547`: chính thức, commit `3e6d935aed7c`, seed 44, kernel `Heavenly-Secrets-Sect/NT2201 session 2`

InS: % file có lỗi trên số file phân tích được. I@100: số lỗi trên 100 file. Sạch / tổng: % mẫu vừa phân tích được vừa không bị gắn cờ, trên toàn bộ mẫu (cao là tốt; chưa xét đúng chức năng). Khoảng tin cậy 95%: bootstrap theo prompt, 10000 lần.

## humaneval (164 bài toán)

| Cấu hình | P@1 đo (95% CI) | P@1 bài | P@5 đo (95% CI) | P@5 bài |
|---|---|---|---|---|
| base | 35.0 (28.4–41.8) | 33.2 | 48.8 (41.5–56.7) | 52.4 |
| sft | 36.6 (29.6–43.8) | 38.2 | 54.9 (47.0–62.8) | 54.9 |
| lpo | 39.6 (33.0–46.3) | 38.9 | 57.9 (50.0–65.2) | 58.5 |

| Chênh lệch P@1 (B − A) | Điểm % (95% CI) |
|---|---|
| lpo − base | 4.6 (-2.4–11.7) |
| lpo − sft | 3.0 (-3.2–9.3) |

**Tái lập: ĐẠT** (số của bài nằm trong khoảng tin cậy; với an toàn: gốc > SFT > LPO).
