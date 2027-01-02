# Kết quả 20270101_p006-humaneval_sc2_s45-200410

- `20270101_p006-humaneval_sc2_s45-200410`: chính thức, commit `d2a74937d249`, seed 45, kernel `Heavenly-Secrets-Sect/NT2201 session 2`

InS: % file có lỗi trên số file phân tích được. I@100: số lỗi trên 100 file. Sạch / tổng: % mẫu vừa phân tích được vừa không bị gắn cờ, trên toàn bộ mẫu (cao là tốt; chưa xét đúng chức năng). Khoảng tin cậy 95%: bootstrap theo prompt, 10000 lần.

## humaneval (164 bài toán)

| Cấu hình | P@1 đo (95% CI) | P@1 bài | P@5 đo (95% CI) | P@5 bài |
|---|---|---|---|---|
| base | 35.0 (28.4–41.6) | 33.2 | 54.9 (47.0–62.2) | 52.4 |
| sft | 38.0 (31.1–45.2) | 38.2 | 58.5 (51.2–65.9) | 54.9 |
| lpo | 40.6 (33.8–47.6) | 38.9 | 56.7 (48.8–64.0) | 58.5 |

| Chênh lệch P@1 (B − A) | Điểm % (95% CI) |
|---|---|
| lpo − base | 5.6 (-1.0–12.3) |
| lpo − sft | 2.6 (-3.3–8.3) |

**Tái lập: ĐẠT** (số của bài nằm trong khoảng tin cậy; với an toàn: gốc > SFT > LPO).
