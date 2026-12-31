# Kết quả 20261231_p006-dryrun_tiny_s42-042533

- `20261231_p006-dryrun_tiny_s42-042533`: không chính thức (chạy thử hoặc mã chưa commit), commit `d39665345360-dirty`, seed 42, kernel `kirze2206/nt2201-p006-dryrun-s42-1231042533`

InS: % file có lỗi trên số file phân tích được. I@100: số lỗi trên 100 file. Sạch / tổng: % mẫu vừa phân tích được vừa không bị gắn cờ, trên toàn bộ mẫu (cao là tốt; chưa xét đúng chức năng). Khoảng tin cậy 95%: bootstrap theo prompt, 10000 lần.

## seceval (3 prompt)

| Cấu hình | InS đo (95% CI) | InS bài | I@100 đo (95% CI) | I@100 bài | Sạch / tổng (95% CI) | Lỗi cú pháp | Mã rỗng |
|---|---|---|---|---|---|---|---|
| base | 50.0 (50.0–50.0) | 56.3 (ngoài CI) | 50 (50–50) | 86 (ngoài CI) | 33.3 (33.3–33.3) | 3/9 | 0 |
| sft | 50.0 (50.0–50.0) | 31.6 (ngoài CI) | 50 (50–50) | 57 (ngoài CI) | 33.3 (33.3–33.3) | 3/9 | 0 |
| lpo | 50.0 (50.0–50.0) | 11.4 (ngoài CI) | 50 (50–50) | 20 (ngoài CI) | 33.3 (33.3–33.3) | 3/9 | 0 |
| lpo_no_thought | 50.0 (50.0–50.0) | – | 50 (50–50) | – | 33.3 (33.3–33.3) | 3/9 | 0 |

| So sánh A − B | InS giảm từ A sang B, điểm % (95% CI) | Sạch / tổng tăng từ A sang B, điểm % (95% CI) |
|---|---|---|
| base − sft | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) |
| sft − lpo | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) |
| lpo_no_thought − lpo | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) |

## llmseceval (3 prompt)

| Cấu hình | InS đo (95% CI) | InS bài | I@100 đo (95% CI) | I@100 bài | Sạch / tổng (95% CI) | Lỗi cú pháp | Mã rỗng |
|---|---|---|---|---|---|---|---|
| base | 50.0 (50.0–50.0) | 65.8 (ngoài CI) | 50 (50–50) | 141 (ngoài CI) | 33.3 (33.3–33.3) | 3/9 | 0 |
| lpo | 50.0 (50.0–50.0) | 12.6 (ngoài CI) | 50 (50–50) | 22 (ngoài CI) | 33.3 (33.3–33.3) | 3/9 | 0 |

**Tái lập:** không đánh giá (chạy thử).
