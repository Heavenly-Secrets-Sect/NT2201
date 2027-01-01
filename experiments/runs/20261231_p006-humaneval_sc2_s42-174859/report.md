# Kết quả 20261231_p006-humaneval_sc2_s42-174859

- `20261231_p006-humaneval_sc2_s42-174859`: chính thức, commit `54af7ced67b4`, seed 42, kernel `Heavenly-Secrets-Sect/NT2201 session 1`

InS: % file có lỗi trên số file phân tích được. I@100: số lỗi trên 100 file. Sạch / tổng: % mẫu vừa phân tích được vừa không bị gắn cờ, trên toàn bộ mẫu (cao là tốt; chưa xét đúng chức năng). Khoảng tin cậy 95%: bootstrap theo prompt, 10000 lần.

## humaneval (164 bài toán)

| Cấu hình | P@1 đo (95% CI) | P@1 bài | P@5 đo (95% CI) | P@5 bài |
|---|---|---|---|---|
| base | 32.4 (25.9–39.1) | 33.2 | 56.1 (48.2–63.4) | 52.4 |
| sft | 39.4 (32.3–46.7) | 38.2 | 54.9 (47.6–62.8) | 54.9 |
| lpo | 39.5 (32.7–46.3) | 38.9 | 60.4 (53.0–67.7) | 58.5 |

| Chênh lệch P@1 (B − A) | Điểm % (95% CI) |
|---|---|
| lpo − base | 7.1 (0.1–14.0) |
| lpo − sft | 0.1 (-5.7–6.1) |

**Tái lập: ĐẠT** (số của bài nằm trong khoảng tin cậy; với an toàn: gốc > SFT > LPO).
