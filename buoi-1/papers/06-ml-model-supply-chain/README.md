# 06 – Chuỗi cung ứng mô hình ML

[← Tổng quan các hướng](../README.md)

**Câu hỏi trung tâm:** Tải và chạy model từ hub công khai có an toàn không?

## Bài báo

Sắp theo thời điểm đăng arXiv lần đầu.

| Đăng | Bài báo | Nơi công bố | Nội dung chính |
|---|---|---|---|
| 2024-09 | Jian Zhao và cs., [Models Are Codes: Towards Measuring Malicious Code Poisoning Attacks on Pre-trained Model Hubs](https://arxiv.org/abs/2409.09368) | Proceedings of the 39th IEEE/ACM International Conference on Automated Software Engineering, 2024 ([DOI](https://doi.org/10.1145/3691620.3695271)) | **MalHug**: pipeline phát hiện mã độc trong model và dataset trên Hugging Face. |
| 2024-10 | Beatrice Casey và cs., [A Large-Scale Exploit Instrumentation Study of AI/ML Supply Chain Attacks in Hugging Face Models](https://arxiv.org/abs/2410.04490) | Preprint | Đo mức phổ biến của serialization không an toàn trên Hugging Face. |
| 2025-08 | Andreas D. Kellas và cs., [PickleBall: Secure Deserialization of Pickle-based Machine Learning Models (Extended Report)](https://arxiv.org/abs/2508.15987) | ACM CCS 2025 *(theo tác giả)* | **PickleBall**: tự sinh chính sách load an toàn; load đúng 79,8% model lành tính, chặn toàn bộ mẫu độc trong bộ dữ liệu. |
| 2025-09 | Gabriele Digregorio và cs., [On the (In)Security of Loading Machine Learning Models](https://arxiv.org/abs/2509.06703) | 2026 IEEE Symposium on Security and Privacy (SP) ([DOI](https://doi.org/10.1109/sp63933.2026.00123)) | Tìm 0-day ở cả framework quảng bá là load an toàn; định dạng file không bảo đảm an toàn. |
| 2026-01 | Mohammed Latif Siddiq và cs., [An Empirical Study on Remote Code Execution in Machine Learning Model Hosting Ecosystems](https://arxiv.org/abs/2601.14163) | Preprint | Đo việc chạy code từ xa khi load model (`trust_remote_code`) trên 5 nền tảng. |
| 2026-06 | Yacong Gu và cs., [Your Space is My Zone: Demystifying the Security Risks of AI-Powered Applications on Pre-Trained Model Hubs](https://arxiv.org/abs/2606.30373) | Proceedings of the 2026 ACM SIGSAC Conference on Computer and Communications Security ([DOI](https://doi.org/10.1145/3830454.3832746)) | Phân tích hơn 970.000 AI-App công khai: hàng nghìn app lộ credential. |
| 2026-07 | Dhruv Pradhan và cs., [ShadowPickle: Evading Machine Learning Model Scanners via Stealthy Pickle Deserialization Attacks](https://arxiv.org/abs/2607.17503) | Preprint | Tấn công né scanner qua cơ chế import của pickle; né được 10 scanner và 4 hub. |
| 2026-10 | Qiaolin Qin và cs., [DITTO: A Context-aware Pickle-based Pre-Trained Model Scanner for Effective Security Audits](https://arxiv.org/abs/2610.10735) | Preprint | **DITTO**: scanner theo ngữ cảnh, F1 0,966 trên bộ PickleBench của nhóm. |
| 2026-11 | Hala Ali & Andrew Case, [I Don't Care How You Hide It, I Care What You Do: Runtime Detection of Malicious ML Models](https://arxiv.org/abs/2611.08745) | ACSAC 2026 *(theo tác giả)* | **ModelShield**: phát hiện lúc chạy bằng eBPF, hỗ trợ 17 framework và 36 định dạng. |

## Tình hình

- Pickle vẫn phổ biến; scanner và kỹ thuật né scanner đang chạy đua.
- Nghiên cứu mở rộng từ file model sang ứng dụng AI chạy trên hub (2606.30373).

## Câu hỏi còn mở (giả thuyết)

- Đánh giá độc lập các scanner mới (DITTO, ModelShield) trước kỹ thuật né mới (ShadowPickle).
- Rủi ro ở định dạng ngoài pickle và ở file cấu hình đi kèm.

## Rủi ro

Phải xử lý mẫu mã độc nên cần môi trường cách ly. Tạo kỹ thuật né mới cần quy trình công bố có trách nhiệm.
