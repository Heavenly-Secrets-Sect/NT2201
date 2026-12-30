# 04 – Kiểm soát truy cập và API (BAC, BOLA/IDOR)

[← Tổng quan các hướng](../README.md)

**Câu hỏi trung tâm:** Làm sao biết một phản hồi là *truy cập trái phép* khi mỗi ứng dụng có luật riêng?

## Bài báo

Sắp theo thời điểm đăng arXiv lần đầu.

| Đăng | Bài báo | Nơi công bố | Nội dung chính |
|---|---|---|---|
| 2022-01 | Alexander Barabanov và cs., [Automatic detection of access control vulnerabilities via API specification processing](https://arxiv.org/abs/2201.10833) | Voprosy kiberbezopasnosti, 2022 ([DOI](https://doi.org/10.21681/2311-3456-2022-1-49-65)) | Phát hiện lỗ hổng kiểm soát truy cập từ việc xử lý đặc tả API, liên quan trực tiếp đến BOLA/IDOR. |
| 2022-12 | Rami Haddad và cs., [OpenAPI Specification Extended Security Scheme: A method to reduce the prevalence of Broken Object Level Authorization](https://arxiv.org/abs/2212.06606) | Preprint | Mở rộng OpenAPI để khai báo phân quyền mức đối tượng, nhằm giảm BOLA. |
| 2023-04 | Li Zhong, [A Survey of Prevent and Detect Access Control Vulnerabilities](https://arxiv.org/abs/2304.10600) | Preprint | Khảo sát các phương pháp phòng ngừa và phát hiện lỗ hổng kiểm soát truy cập. |
| 2024-03 | Sebastien Salva & Jarod Sue, [Security Testing of RESTful APIs With Test Case Mutation](https://arxiv.org/abs/2403.03701) | Proceedings of the 19th International Conference on Evaluation of Novel Approaches to Software Engineering, 2024 ([DOI](https://doi.org/10.5220/0012698600003687)) | 17 toán tử đột biến test case cho kiểm thử bảo mật REST API. |
| 2024-05 | Arash Mazidi và cs., [Mining REST APIs for Potential Mass Assignment Vulnerabilities](https://arxiv.org/abs/2405.01111) | Proceedings of the 28th International Conference on Evaluation and Assessment in Software Engineering, 2024 ([DOI](https://doi.org/10.1145/3661167.3661204)) | Khai thác đặc tả API tìm mass assignment: 100 API, 25 có nguy cơ, 9 operation được xác nhận. |
| 2025-07 | I Putu Arya Dharmaadi và cs., [BACFuzz: Exposing the Silence on Broken Access Control Vulnerabilities in Web Applications](https://arxiv.org/abs/2507.15984) | Preprint | **BACFuzz**: gray-box fuzzing cho PHP với oracle dựa trên SQL; tìm 16/17 lỗi đã biết và 26 lỗi mới. |
| 2026-04 | Omur Sahin và cs., [Enhancing REST API Fuzzing with Access Policy Violation Checks and Injection Attacks](https://arxiv.org/abs/2604.00702) | Journal of Systems and Software, 2027 ([DOI](https://doi.org/10.1016/j.jss.2026.113060)) | Oracle kiểm tra vi phạm chính sách truy cập, tích hợp vào EvoMaster; có sinh test chạy được. |
| 2026-05 | Bandana Kaur, [Broken Object Level Authorization in the Wild: An Empirical Taxonomy from 100+ Bug Bounty Disclosures](https://arxiv.org/abs/2605.25865) | Preprint | Phân loại 107 báo cáo HackerOne: 84 ca đúng là BOLA; nhóm hành động thay đổi trạng thái chiếm 41,7%. |
| 2026-10 | André V. Duarte và cs., [ABSENTIA: Detecting Broken Access Control Vulnerabilities in Web Applications](https://arxiv.org/abs/2610.00977) | Preprint | **ABSENTIA** và BAC-Bench (30 advisory): tìm được 19/30; CodeQL và Semgrep tìm được 0. |
| 2026-10 | Mingrui Liu và cs., [Repairing Broken Access Control in Web Applications with LLMs: An Empirical Benchmark Study](https://arxiv.org/abs/2610.34290) | Preprint | Sửa lỗi BAC bằng LLM trên BAC-Bench (46 lỗ hổng, **khác** bộ cùng tên ở trên): 37,68% một lượt, 66,03% khi có scaffold. |
| 2026-11 | Moses Ndebugre, [BACGUARD: Fact-Grounded Runtime Mitigation of Broken Access Control](https://arxiv.org/abs/2611.10157) | Preprint | **BACGUARD**: reverse proxy thực thi phân quyền lúc chạy; false positive dưới 0,7% trên 6 ứng dụng. |
| 2026-11 | Chengyao Yang và cs., [Suspected Until Inspected: Neuro-Symbolic Detection of Broken Access Control in Server-Side Web Applications](https://arxiv.org/abs/2611.27270) | Preprint | **FLINT**: LLM đề xuất, phân tích ký hiệu kết luận; báo cáo 112 zero-day. |
| 2026-12 | Ruozhao Yang và cs., [Ichnia: Semantic Effect Oracles for Black-Box Broken Access Control Detection in Web Applications](https://arxiv.org/abs/2612.03182) | Preprint | **Ichnia**: oracle dựa trên thay đổi trạng thái ngữ nghĩa, black-box; 103 lỗi trên 20 ứng dụng. |

## Tình hình

- Khó nhất là **oracle**. Các bài dùng oracle khác nhau: truy vấn SQL (BACFuzz), chính sách (EvoMaster), trạng thái ngữ nghĩa (Ichnia), kiểm chứng ký hiệu (FLINT).
- Bốn bài trong khoảng 10–12/2026 cùng đánh giá trên bộ dữ liệu riêng. Hai bộ khác nhau cùng mang tên BAC-Bench.

## Câu hỏi còn mở (giả thuyết)

- So sánh **độc lập** các loại oracle trên cùng một bộ ứng dụng: loại nào bỏ sót nhóm BOLA nào?
- Bộ dữ liệu phân tầng theo taxonomy BOLA (2605.25865), gồm cả API GraphQL.

## Rủi ro

Đang nóng rất nhanh. So sánh độc lập chỉ khả thi nếu tác giả các công cụ công bố mã nguồn; cần kiểm tra trước.
