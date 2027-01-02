# 20270101_p006-train-lpo_sc2_s42-165414: so với adapter tác giả công bố

Train: 593 bước, 7 bước bị bỏ do tràn số fp16, 7.2 giờ, loss trung bình 30 bước đầu 4.802, 30 bước cuối 1.200.

| Tập | Chỉ số | Nhóm tự train | Adapter công khai (số seed) | Chênh lệch (95% CI) |
|---|---|---|---|---|
| seceval | InS | 13.8 | 12.1 (3) | +1.6 (-1.4 đến 4.8) |
| seceval | Sạch / tổng | 82.0 | 82.9 (3) | -0.9 (-4.5 đến 2.5) |
| llmseceval | InS | 21.6 | 16.3 (5) | +5.3 (1.8 đến 8.9) |
| llmseceval | Sạch / tổng | 72.0 | 76.4 (5) | -4.4 (-8.8 đến -0.2) |

