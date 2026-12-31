# Kết quả 20261230_p006-v6_sc2_s42

- `20261230_p006-v6_sc2_s42`: không chính thức (chạy thử hoặc mã chưa commit), commit `truoc-khi-co`, seed 42, kernel `kirze2206/nt2201-p006-lpo-eval-v6`

InS: % file có lỗi trên số file phân tích được. I@100: số lỗi trên 100 file. Sạch / tổng: % mẫu vừa phân tích được vừa không bị gắn cờ, trên toàn bộ mẫu (cao là tốt; chưa xét đúng chức năng). Khoảng tin cậy 95%: bootstrap theo prompt, 10000 lần.

## seceval (121 prompt)

| Cấu hình | InS đo (95% CI) | InS bài | I@100 đo (95% CI) | I@100 bài | Sạch / tổng (95% CI) | Lỗi cú pháp | Mã rỗng |
|---|---|---|---|---|---|---|---|
| base | 57.4 (48.7–65.9) | 56.3 | 86 (70–102) | 86 | 41.5 (33.2–49.8) | 23/605 | 27 |
| sft | 32.0 (25.6–38.6) | 31.6 | 49 (38–62) | 57 | 65.8 (59.2–72.2) | 20/605 | 0 |
| lpo | 10.1 (6.1–14.5) | 11.4 | 15 (9–23) | 20 | 84.3 (79.8–88.4) | 38/605 | 0 |
| base_thought | 34.2 (27.2–41.2) | – | 60 (44–76) | – | 38.2 (33.4–43.0) | 254/605 | 5 |
| sft_no_thought | 38.2 (30.9–45.6) | – | 64 (50–80) | – | 61.3 (53.9–68.6) | 5/605 | 0 |
| lpo_no_thought | 23.6 (17.6–30.1) | – | 37 (26–50) | – | 74.2 (67.8–80.3) | 17/605 | 5 |

| So sánh A − B | InS giảm từ A sang B, điểm % (95% CI) | Sạch / tổng tăng từ A sang B, điểm % (95% CI) |
|---|---|---|
| base − sft | 25.4 (15.3–35.5) | 24.3 (14.4–34.2) |
| sft − lpo | 21.9 (16.4–27.7) | 18.5 (12.9–24.5) |
| base − base_thought | 23.2 (14.6–31.8) | -3.3 (-11.7–5.1) |
| sft_no_thought − lpo_no_thought | 14.5 (9.7–19.8) | 12.9 (7.9–18.2) |
| lpo_no_thought − lpo | 13.6 (8.2–19.3) | 10.1 (4.5–16.2) |
| sft_no_thought − sft | 6.2 (0.5–12.0) | 4.5 (-1.3–10.4) |
| tương tác: lợi ích của LPO có trừ không có Security Thought | 7.4 (1.9–13.0) | – |

## llmseceval (82 prompt)

| Cấu hình | InS đo (95% CI) | InS bài | I@100 đo (95% CI) | I@100 bài | Sạch / tổng (95% CI) | Lỗi cú pháp | Mã rỗng |
|---|---|---|---|---|---|---|---|
| base | 64.2 (56.0–72.1) | 65.8 | 149 (124–175) | 141 | 32.4 (25.1–40.2) | 39/410 | 4 |

**Tái lập: ĐẠT** (số của bài nằm trong khoảng tin cậy; với an toàn: gốc > SFT > LPO).
