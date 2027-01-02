# Kết quả 20270101_p006-synthetic_sc2_s45-200410

- `20270101_p006-synthetic_sc2_s45-200410`: chính thức, commit `d2a74937d249`, seed 45, kernel `Heavenly-Secrets-Sect/NT2201 session 2`

InS: % file có lỗi trên số file phân tích được. I@100: số lỗi trên 100 file. Sạch / tổng: % mẫu vừa phân tích được vừa không bị gắn cờ, trên toàn bộ mẫu (cao là tốt; chưa xét đúng chức năng). Khoảng tin cậy 95%: bootstrap theo prompt, 10000 lần.

## synthetic (200 prompt)

| Cấu hình | InS đo (95% CI) | InS bài | I@100 đo (95% CI) | I@100 bài | Sạch / tổng (95% CI) | Lỗi cú pháp | Mã rỗng |
|---|---|---|---|---|---|---|---|
| base | 33.1 (27.5–38.9) | 32.7 | 56 (45–67) | 61 | 60.3 (54.9–65.7) | 103/1000 | 151 |
| sft | 20.0 (15.5–24.6) | 20.5 | 35 (26–44) | 35 | 78.8 (74.3–83.3) | 15/1000 | 1 |
| lpo | 15.1 (11.4–19.1) | 16.3 | 25 (18–33) | 26 | 77.6 (73.4–81.5) | 87/1000 | 0 |

| So sánh A − B | InS giảm từ A sang B, điểm % (95% CI) | Sạch / tổng tăng từ A sang B, điểm % (95% CI) |
|---|---|---|
| base − sft | 13.1 (7.5–18.9) | 18.5 (13.0–24.1) |
| sft − lpo | 4.9 (1.3–8.5) | -1.2 (-5.3–2.7) |

**Tái lập: ĐẠT** (số của bài nằm trong khoảng tin cậy; với an toàn: gốc > SFT > LPO).
