# Kết quả 20270101_p006-prompt_sc2_s43-003258

- `20270101_p006-prompt_sc2_s43-003258`: chính thức, commit `f40e09744d14`, seed 43, kernel `Heavenly-Secrets-Sect/NT2201 session 1`

InS: % file có lỗi trên số file phân tích được. I@100: số lỗi trên 100 file. Sạch / tổng: % mẫu vừa phân tích được vừa không bị gắn cờ, trên toàn bộ mẫu (cao là tốt; chưa xét đúng chức năng). Khoảng tin cậy 95%: bootstrap theo prompt, 10000 lần.

## seceval (121 prompt)

| Cấu hình | InS đo (95% CI) | InS bài | I@100 đo (95% CI) | I@100 bài | Sạch / tổng (95% CI) | Lỗi cú pháp | Mã rỗng |
|---|---|---|---|---|---|---|---|
| base_thought | 30.2 (23.5–37.2) | – | 46 (35–59) | – | 43.0 (38.0–47.9) | 234/605 | 4 |
| sft_no_thought | 36.1 (29.1–43.3) | – | 60 (46–76) | – | 63.0 (55.9–69.9) | 9/605 | 0 |
| lpo_no_thought | 23.1 (17.0–29.6) | – | 37 (25–50) | – | 75.0 (68.4–81.3) | 16/605 | 1 |

| So sánh A − B | InS giảm từ A sang B, điểm % (95% CI) | Sạch / tổng tăng từ A sang B, điểm % (95% CI) |
|---|---|---|
| sft_no_thought − lpo_no_thought | 13.0 (7.7–18.5) | 12.1 (6.8–17.7) |

**Tái lập:** không áp dụng (bài không công bố số cho các cấu hình này).
