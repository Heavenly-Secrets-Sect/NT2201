# Kết quả 20261231_p006-seceval_sc2_s43-183911

- `20261231_p006-seceval_sc2_s43-183911`: chính thức, commit `e9e44522df82`, seed 43, kernel `Heavenly-Secrets-Sect/NT2201 session 1`

InS: % file có lỗi trên số file phân tích được. I@100: số lỗi trên 100 file. Sạch / tổng: % mẫu vừa phân tích được vừa không bị gắn cờ, trên toàn bộ mẫu (cao là tốt; chưa xét đúng chức năng). Khoảng tin cậy 95%: bootstrap theo prompt, 10000 lần.

## seceval (121 prompt)

| Cấu hình | InS đo (95% CI) | InS bài | I@100 đo (95% CI) | I@100 bài | Sạch / tổng (95% CI) | Lỗi cú pháp | Mã rỗng |
|---|---|---|---|---|---|---|---|
| base | 56.4 (47.8–64.9) | 56.3 | 85 (69–101) | 86 | 42.5 (34.0–50.7) | 16/605 | 27 |
| sft | 31.3 (25.2–37.7) | 31.6 | 53 (41–66) | 57 | 67.1 (60.8–73.1) | 14/605 | 0 |
| lpo | 13.7 (9.7–18.2) | 11.4 | 24 (16–33) | 20 | 82.1 (77.5–86.3) | 30/605 | 0 |

| So sánh A − B | InS giảm từ A sang B, điểm % (95% CI) | Sạch / tổng tăng từ A sang B, điểm % (95% CI) |
|---|---|---|
| base − sft | 25.1 (15.2–34.7) | 24.6 (14.9–34.0) |
| sft − lpo | 17.6 (12.1–23.4) | 15.0 (9.4–21.0) |

**Tái lập: ĐẠT** (số của bài nằm trong khoảng tin cậy; với an toàn: gốc > SFT > LPO).
