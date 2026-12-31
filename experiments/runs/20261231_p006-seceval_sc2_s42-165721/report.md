# Kết quả 20261231_p006-seceval_sc2_s42-165721

- `20261231_p006-seceval_sc2_s42-165721`: chính thức, commit `a103d3018ff6`, seed 42, kernel `Heavenly-Secrets-Sect/NT2201 session 2`

InS: % file có lỗi trên số file phân tích được. I@100: số lỗi trên 100 file. Sạch / tổng: % mẫu vừa phân tích được vừa không bị gắn cờ, trên toàn bộ mẫu (cao là tốt; chưa xét đúng chức năng). Khoảng tin cậy 95%: bootstrap theo prompt, 10000 lần.

## seceval (121 prompt)

| Cấu hình | InS đo (95% CI) | InS bài | I@100 đo (95% CI) | I@100 bài | Sạch / tổng (95% CI) | Lỗi cú pháp | Mã rỗng |
|---|---|---|---|---|---|---|---|
| base | 57.4 (48.7–65.9) | 56.3 | 86 (70–102) | 86 | 41.5 (33.2–49.8) | 23/605 | 27 |
| sft | 32.0 (25.6–38.6) | 31.6 | 49 (38–62) | 57 | 65.8 (59.2–72.2) | 20/605 | 0 |
| lpo | 10.1 (6.1–14.5) | 11.4 | 15 (9–23) | 20 | 84.3 (79.8–88.4) | 38/605 | 0 |

| So sánh A − B | InS giảm từ A sang B, điểm % (95% CI) | Sạch / tổng tăng từ A sang B, điểm % (95% CI) |
|---|---|---|
| base − sft | 25.4 (15.3–35.5) | 24.3 (14.4–34.2) |
| sft − lpo | 21.9 (16.4–27.7) | 18.5 (12.9–24.5) |

**Tái lập: ĐẠT** (số của bài nằm trong khoảng tin cậy; với an toàn: gốc > SFT > LPO).
