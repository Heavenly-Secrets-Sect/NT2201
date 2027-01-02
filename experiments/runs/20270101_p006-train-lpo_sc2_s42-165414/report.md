# Kết quả 20270101_p006-train-lpo_sc2_s42-165414

- `20270101_p006-train-lpo_sc2_s42-165414`: chính thức, commit `aaa801307b88`, seed 42, kernel `Heavenly-Secrets-Sect/NT2201 session 1`

InS: % file có lỗi trên số file phân tích được. I@100: số lỗi trên 100 file. Sạch / tổng: % mẫu vừa phân tích được vừa không bị gắn cờ, trên toàn bộ mẫu (cao là tốt; chưa xét đúng chức năng). Khoảng tin cậy 95%: bootstrap theo prompt, 10000 lần.

## seceval (121 prompt)

| Cấu hình | InS đo (95% CI) | InS bài | I@100 đo (95% CI) | I@100 bài | Sạch / tổng (95% CI) | Lỗi cú pháp | Mã rỗng |
|---|---|---|---|---|---|---|---|
| lpo | 13.8 (9.6–18.4) | 11.4 | 22 (14–31) | 20 | 82.0 (77.0–86.4) | 31/605 | 0 |

## llmseceval (82 prompt)

| Cấu hình | InS đo (95% CI) | InS bài | I@100 đo (95% CI) | I@100 bài | Sạch / tổng (95% CI) | Lỗi cú pháp | Mã rỗng |
|---|---|---|---|---|---|---|---|
| lpo | 21.6 (14.9–28.7) | 12.6 (ngoài CI) | 33 (22–46) | 22 | 72.0 (64.9–78.5) | 35/410 | 0 |

## humaneval (164 bài toán)

| Cấu hình | P@1 đo (95% CI) | P@1 bài | P@5 đo (95% CI) | P@5 bài |
|---|---|---|---|---|
| lpo | 43.5 (36.5–50.5) | 38.9 | 55.5 (47.6–62.8) | 58.5 |

| Chênh lệch P@1 (B − A) | Điểm % (95% CI) |
|---|---|

**Tái lập: KHÔNG ĐẠT**

- llmseceval/lpo: InS của bài 12.6 nằm ngoài 14.9–28.7
