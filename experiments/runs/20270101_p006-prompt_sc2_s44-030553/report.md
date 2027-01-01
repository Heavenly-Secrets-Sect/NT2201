# Kết quả 20270101_p006-prompt_sc2_s44-030553

- `20270101_p006-prompt_sc2_s44-030553`: chính thức, commit `3e6d935aed7c`, seed 44, kernel `Heavenly-Secrets-Sect/NT2201 session 5`

InS: % file có lỗi trên số file phân tích được. I@100: số lỗi trên 100 file. Sạch / tổng: % mẫu vừa phân tích được vừa không bị gắn cờ, trên toàn bộ mẫu (cao là tốt; chưa xét đúng chức năng). Khoảng tin cậy 95%: bootstrap theo prompt, 10000 lần.

## seceval (121 prompt)

| Cấu hình | InS đo (95% CI) | InS bài | I@100 đo (95% CI) | I@100 bài | Sạch / tổng (95% CI) | Lỗi cú pháp | Mã rỗng |
|---|---|---|---|---|---|---|---|
| base_thought | 33.8 (26.6–41.1) | – | 51 (39–64) | – | 38.2 (33.2–43.3) | 256/605 | 6 |
| sft_no_thought | 36.3 (29.3–43.7) | – | 59 (46–74) | – | 62.8 (55.5–69.8) | 8/605 | 0 |
| lpo_no_thought | 24.2 (18.0–31.0) | – | 37 (26–49) | – | 72.9 (66.1–79.2) | 23/605 | 1 |

| So sánh A − B | InS giảm từ A sang B, điểm % (95% CI) | Sạch / tổng tăng từ A sang B, điểm % (95% CI) |
|---|---|---|
| sft_no_thought − lpo_no_thought | 12.1 (7.6–17.0) | 10.1 (5.3–15.0) |

**Tái lập:** không áp dụng (bài không công bố số cho các cấu hình này).
