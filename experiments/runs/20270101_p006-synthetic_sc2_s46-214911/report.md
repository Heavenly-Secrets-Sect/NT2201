# Kết quả 20270101_p006-synthetic_sc2_s46-214911

- `20270101_p006-synthetic_sc2_s46-214911`: chính thức, commit `d2a74937d249`, seed 46, kernel `Heavenly-Secrets-Sect/NT2201 session 3`

InS: % file có lỗi trên số file phân tích được. I@100: số lỗi trên 100 file. Sạch / tổng: % mẫu vừa phân tích được vừa không bị gắn cờ, trên toàn bộ mẫu (cao là tốt; chưa xét đúng chức năng). Khoảng tin cậy 95%: bootstrap theo prompt, 10000 lần.

## synthetic (200 prompt)

| Cấu hình | InS đo (95% CI) | InS bài | I@100 đo (95% CI) | I@100 bài | Sạch / tổng (95% CI) | Lỗi cú pháp | Mã rỗng |
|---|---|---|---|---|---|---|---|
| base | 33.5 (27.9–39.2) | 32.7 | 57 (46–69) | 61 | 59.5 (54.1–64.8) | 110/1000 | 139 |
| sft | 20.6 (16.1–25.3) | 20.5 | 36 (27–45) | 35 | 77.1 (72.4–81.7) | 29/1000 | 0 |
| lpo | 15.1 (11.6–18.9) | 16.3 | 26 (20–34) | 26 | 77.1 (73.0–81.1) | 95/1000 | 0 |

| So sánh A − B | InS giảm từ A sang B, điểm % (95% CI) | Sạch / tổng tăng từ A sang B, điểm % (95% CI) |
|---|---|---|
| base − sft | 12.9 (7.2–18.7) | 17.6 (12.0–23.3) |
| sft − lpo | 5.5 (2.3–8.8) | -0.0 (-3.9–3.8) |

**Tái lập: ĐẠT** (số của bài nằm trong khoảng tin cậy; với an toàn: gốc > SFT > LPO).
