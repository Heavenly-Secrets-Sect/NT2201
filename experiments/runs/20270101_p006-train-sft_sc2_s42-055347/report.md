# Kết quả 20270101_p006-train-sft_sc2_s42-055347

- `20270101_p006-train-sft_sc2_s42-055347`: chính thức, commit `04a693fb397e`, seed 42, kernel `Heavenly-Secrets-Sect/NT2201 session 5`

InS: % file có lỗi trên số file phân tích được. I@100: số lỗi trên 100 file. Sạch / tổng: % mẫu vừa phân tích được vừa không bị gắn cờ, trên toàn bộ mẫu (cao là tốt; chưa xét đúng chức năng). Khoảng tin cậy 95%: bootstrap theo prompt, 10000 lần.

## seceval (121 prompt)

| Cấu hình | InS đo (95% CI) | InS bài | I@100 đo (95% CI) | I@100 bài | Sạch / tổng (95% CI) | Lỗi cú pháp | Mã rỗng |
|---|---|---|---|---|---|---|---|
| sft | 33.0 (26.8–39.4) | 31.6 | 55 (43–68) | 57 | 65.5 (59.2–71.6) | 14/605 | 0 |

## llmseceval (82 prompt)

| Cấu hình | InS đo (95% CI) | InS bài | I@100 đo (95% CI) | I@100 bài | Sạch / tổng (95% CI) | Lỗi cú pháp | Mã rỗng |
|---|---|---|---|---|---|---|---|
| sft | 42.3 (34.6–50.0) | 40.1 | 80 (63–98) | 69 | 56.6 (49.0–64.1) | 8/410 | 0 |

**Tái lập:** không áp dụng (bài không công bố số cho các cấu hình này).
