# 20270101_p006-train-sft_sc2_s42-055347: so với adapter tác giả công bố

Train: 592 bước, 0 bước bị bỏ do tràn số fp16, 5.5 giờ, loss trung bình 30 bước đầu 1.682, 30 bước cuối 0.445.

| Tập | Chỉ số | Nhóm tự train | Adapter công khai (số seed) | Chênh lệch (95% CI) |
|---|---|---|---|---|
| seceval | InS | 33.0 | 31.3 (3) | +1.7 (-2.0 đến 5.2) |
| seceval | Sạch / tổng | 65.5 | 66.9 (3) | -1.4 (-4.9 đến 2.1) |
| llmseceval | InS | 42.3 | 41.6 (5) | +0.7 (-4.6 đến 6.0) |
| llmseceval | Sạch / tổng | 56.6 | 57.2 (5) | -0.6 (-5.9 đến 4.7) |
