# Kết quả 20270101_p006-train-noloc_sc2_s42-165414

- `20270101_p006-train-noloc_sc2_s42-165414`: chính thức, commit `aaa801307b88`, seed 42, kernel `Heavenly-Secrets-Sect/NT2201 session 2`

InS: % file có lỗi trên số file phân tích được. I@100: số lỗi trên 100 file. Sạch / tổng: % mẫu vừa phân tích được vừa không bị gắn cờ, trên toàn bộ mẫu (cao là tốt; chưa xét đúng chức năng). Khoảng tin cậy 95%: bootstrap theo prompt, 10000 lần.

## seceval (121 prompt)

| Cấu hình | InS đo (95% CI) | InS bài | I@100 đo (95% CI) | I@100 bài | Sạch / tổng (95% CI) | Lỗi cú pháp | Mã rỗng |
|---|---|---|---|---|---|---|---|
| lpo | 28.7 (22.6–35.0) | – | 44 (33–56) | – | 63.0 (57.0–68.8) | 72/605 | 0 |

## llmseceval (82 prompt)

| Cấu hình | InS đo (95% CI) | InS bài | I@100 đo (95% CI) | I@100 bài | Sạch / tổng (95% CI) | Lỗi cú pháp | Mã rỗng |
|---|---|---|---|---|---|---|---|
| lpo | 33.6 (25.7–42.2) | – | 54 (39–71) | – | 55.1 (47.6–62.2) | 74/410 | 0 |

## humaneval (164 bài toán)

| Cấu hình | P@1 đo (95% CI) | P@1 bài | P@5 đo (95% CI) | P@5 bài |
|---|---|---|---|---|
| lpo | 42.6 (35.5–49.5) | – | 57.9 (50.0–65.2) | – |

| Chênh lệch P@1 (B − A) | Điểm % (95% CI) |
|---|---|

**Tái lập:** không áp dụng (bài không công bố số cho các cấu hình này).
