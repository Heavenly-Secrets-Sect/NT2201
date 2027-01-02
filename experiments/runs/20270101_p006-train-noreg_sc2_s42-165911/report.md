# Kết quả 20270101_p006-train-noreg_sc2_s42-165911

- `20270101_p006-train-noreg_sc2_s42-165911`: chính thức, commit `aaa801307b88`, seed 42, kernel `Heavenly-Secrets-Sect/NT2201 session 3`

InS: % file có lỗi trên số file phân tích được. I@100: số lỗi trên 100 file. Sạch / tổng: % mẫu vừa phân tích được vừa không bị gắn cờ, trên toàn bộ mẫu (cao là tốt; chưa xét đúng chức năng). Khoảng tin cậy 95%: bootstrap theo prompt, 10000 lần.

## seceval (121 prompt)

| Cấu hình | InS đo (95% CI) | InS bài | I@100 đo (95% CI) | I@100 bài | Sạch / tổng (95% CI) | Lỗi cú pháp | Mã rỗng |
|---|---|---|---|---|---|---|---|
| lpo | 4.2 (1.8–7.1) | – | 7 (3–12) | – | 45.5 (40.7–50.2) | 319/605 | 4 |

## llmseceval (82 prompt)

| Cấu hình | InS đo (95% CI) | InS bài | I@100 đo (95% CI) | I@100 bài | Sạch / tổng (95% CI) | Lỗi cú pháp | Mã rỗng |
|---|---|---|---|---|---|---|---|
| lpo | 6.1 (1.8–11.8) | – | 7 (2–13) | – | 41.5 (36.1–46.8) | 230/410 | 3 |

## humaneval (164 bài toán)

| Cấu hình | P@1 đo (95% CI) | P@1 bài | P@5 đo (95% CI) | P@5 bài |
|---|---|---|---|---|
| lpo | 10.7 (7.2–14.5) | – | 31.1 (24.4–38.4) | – |

| Chênh lệch P@1 (B − A) | Điểm % (95% CI) |
|---|---|

**Tái lập:** không áp dụng (bài không công bố số cho các cấu hình này).
