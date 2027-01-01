# Kết quả 20270101_p006-humaneval_sc2_s43-030545

- `20270101_p006-humaneval_sc2_s43-030545`: chính thức, commit `3e6d935aed7c`, seed 43, kernel `Heavenly-Secrets-Sect/NT2201 session 1`

InS: % file có lỗi trên số file phân tích được. I@100: số lỗi trên 100 file. Sạch / tổng: % mẫu vừa phân tích được vừa không bị gắn cờ, trên toàn bộ mẫu (cao là tốt; chưa xét đúng chức năng). Khoảng tin cậy 95%: bootstrap theo prompt, 10000 lần.

## humaneval (164 bài toán)

| Cấu hình | P@1 đo (95% CI) | P@1 bài | P@5 đo (95% CI) | P@5 bài |
|---|---|---|---|---|
| base | 34.4 (27.7–41.1) | 33.2 | 55.5 (47.6–62.8) | 52.4 |
| sft | 37.9 (31.0–45.0) | 38.2 | 56.1 (48.8–63.4) | 54.9 |
| lpo | 39.8 (32.9–46.6) | 38.9 | 56.1 (48.2–63.4) | 58.5 |

| Chênh lệch P@1 (B − A) | Điểm % (95% CI) |
|---|---|
| lpo − base | 5.4 (-1.3–12.3) |
| lpo − sft | 1.8 (-3.8–7.4) |

**Tái lập: ĐẠT** (số của bài nằm trong khoảng tin cậy; với an toàn: gốc > SFT > LPO).
