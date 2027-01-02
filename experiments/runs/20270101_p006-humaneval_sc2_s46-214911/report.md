# Kết quả 20270101_p006-humaneval_sc2_s46-214911

- `20270101_p006-humaneval_sc2_s46-214911`: chính thức, commit `d2a74937d249`, seed 46, kernel `Heavenly-Secrets-Sect/NT2201 session 3`

InS: % file có lỗi trên số file phân tích được. I@100: số lỗi trên 100 file. Sạch / tổng: % mẫu vừa phân tích được vừa không bị gắn cờ, trên toàn bộ mẫu (cao là tốt; chưa xét đúng chức năng). Khoảng tin cậy 95%: bootstrap theo prompt, 10000 lần.

## humaneval (164 bài toán)

| Cấu hình | P@1 đo (95% CI) | P@1 bài | P@5 đo (95% CI) | P@5 bài |
|---|---|---|---|---|
| base | 33.8 (27.1–40.6) | 33.2 | 54.9 (47.0–62.2) | 52.4 |
| sft | 38.3 (31.2–45.4) | 38.2 | 56.1 (48.2–63.4) | 54.9 |
| lpo | 39.5 (32.8–46.2) | 38.9 | 57.3 (49.4–64.6) | 58.5 |

| Chênh lệch P@1 (B − A) | Điểm % (95% CI) |
|---|---|
| lpo − base | 5.7 (-1.3–12.8) |
| lpo − sft | 1.2 (-4.5–7.0) |

**Tái lập: ĐẠT** (số của bài nằm trong khoảng tin cậy; với an toàn: gốc > SFT > LPO).
