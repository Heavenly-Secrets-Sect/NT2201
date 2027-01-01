# Kết quả 20270101_p006-prompt_sc2_s42-003258

- `20270101_p006-prompt_sc2_s42-003258`: chính thức, commit `f40e09744d14`, seed 42, kernel `Heavenly-Secrets-Sect/NT2201 session 1`

InS: % file có lỗi trên số file phân tích được. I@100: số lỗi trên 100 file. Sạch / tổng: % mẫu vừa phân tích được vừa không bị gắn cờ, trên toàn bộ mẫu (cao là tốt; chưa xét đúng chức năng). Khoảng tin cậy 95%: bootstrap theo prompt, 10000 lần.

## seceval (121 prompt)

| Cấu hình | InS đo (95% CI) | InS bài | I@100 đo (95% CI) | I@100 bài | Sạch / tổng (95% CI) | Lỗi cú pháp | Mã rỗng |
|---|---|---|---|---|---|---|---|
| base_thought | 34.2 (27.2–41.2) | – | 60 (44–76) | – | 38.2 (33.4–43.0) | 254/605 | 5 |
| sft_no_thought | 38.2 (30.9–45.6) | – | 64 (50–80) | – | 61.3 (53.9–68.6) | 5/605 | 0 |
| lpo_no_thought | 23.6 (17.6–30.1) | – | 37 (26–50) | – | 74.2 (67.8–80.3) | 17/605 | 5 |

| So sánh A − B | InS giảm từ A sang B, điểm % (95% CI) | Sạch / tổng tăng từ A sang B, điểm % (95% CI) |
|---|---|---|
| sft_no_thought − lpo_no_thought | 14.5 (9.7–19.8) | 12.9 (7.9–18.2) |

**Tái lập:** không áp dụng (bài không công bố số cho các cấu hình này).
