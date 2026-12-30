# 05 – Bảo mật CI/CD và Infrastructure as Code

[← Tổng quan các hướng](../README.md)

**Câu hỏi trung tâm:** Phát hiện và sửa cấu hình pipeline không an toàn mà không phá pipeline?

## Bài báo

Sắp theo thời điểm đăng arXiv lần đầu.

| Đăng | Bài báo | Nơi công bố | Nội dung chính |
|---|---|---|---|
| 2022-01 | Nicholas Pecka và cs., [Making Secure Software Insecure without Changing Its Code: The Possibilities and Impacts of Attacks on the DevOps Pipeline](https://arxiv.org/abs/2201.12879) | , None ([DOI](https://doi.org/10.31274/td-20240329-487)) | Phân tích cách lợi dụng pipeline DevOps để biến ứng dụng được phát triển an toàn thành ứng dụng không an toàn. |
| 2022-05 | Nuno Saavedra & João F. Ferreira, [GLITCH: Automated Polyglot Security Smell Detection in Infrastructure as Code](https://arxiv.org/abs/2205.14371) | Proceedings of the 37th IEEE/ACM International Conference on Automated Software Engineering, 2022 ([DOI](https://doi.org/10.1145/3551349.3556945)) | **GLITCH**: phát hiện security smell độc lập công nghệ; 196.755 script IaC. |
| 2022-05 | Thijs Klooster và cs., [Effectiveness and Scalability of Fuzzing Techniques in CI/CD Pipelines](https://arxiv.org/abs/2205.14964) | Preprint | Đánh giá hiệu quả và khả năng mở rộng của fuzzing khi tích hợp vào pipeline CI/CD; là kiểm thử bảo mật, không phải cứng hóa CI/CD. |
| 2022-06 | Michele Chiari và cs., [Static Analysis of Infrastructure as Code: a Survey](https://arxiv.org/abs/2206.10344) | 2022 IEEE 19th International Conference on Software Architecture Companion (ICSA-C) ([DOI](https://doi.org/10.1109/icsa-c54293.2022.00049)) | Khảo sát các công cụ phân tích tĩnh cho Infrastructure as Code, bao gồm phát hiện lỗi bảo mật trong script IaC. |
| 2022-08 | Giacomo Benedetti và cs., [Automatic Security Assessment of GitHub Actions Workflows](https://arxiv.org/abs/2208.03837) | Proceedings of the 2022 ACM Workshop on Software Supply Chain Offensive Research and Ecosystem Defenses ([DOI](https://doi.org/10.1145/3560835.3564554)) | **GHAST**: đánh giá bảo mật workflow, 24.905 vấn đề trên 50 dự án. |
| 2022-11 | B. M. Reichert & R. R. Obelheiro, [An Integrity-Focused Threat Model for Software Development Pipelines](https://arxiv.org/abs/2211.06249) | Preprint | Đề xuất mô hình đe dọa tập trung vào tính toàn vẹn của pipeline phát triển phần mềm, từ nhà phát triển đến người dùng. |
| 2023-05 | Jessy Ayala & Joshua Garcia, [An Empirical Study on Workflows and Security Policies in Popular GitHub Repositories](https://arxiv.org/abs/2305.16120) | 2023 IEEE/ACM 1st International Workshop on Software Vulnerability (SVM) ([DOI](https://doi.org/10.1109/svm59160.2023.00006)) | Khảo sát hơn 173 nghìn repo: 37% bật workflow, 7% có security policy. |
| 2023-08 | Alexandre Verdet và cs., [Exploring Security Practices in Infrastructure as Code: An Empirical Study](https://arxiv.org/abs/2308.03952) | Preprint | Nghiên cứu thực nghiệm các thực hành bảo mật trong Infrastructure as Code (quy mô lớn, nhiều công cụ IaC). |
| 2023-08 | Nuno Saavedra và cs., [Polyglot Code Smell Detection for Infrastructure as Code with GLITCH](https://arxiv.org/abs/2308.09458) | 2023 38th IEEE/ACM International Conference on Automated Software Engineering (ASE) ([DOI](https://doi.org/10.1109/ase56229.2023.00162)) | Trình bày GLITCH, framework phát hiện code smell đa ngôn ngữ trong script IaC (bao gồm smell liên quan bảo mật). |
| 2025-09 | Aicha War và cs., [Security smells in infrastructure as code: a taxonomy update beyond the seven sins](https://arxiv.org/abs/2509.18761) | Preprint | Mở rộng taxonomy security smell của IaC từ 7 lên 62 loại, trên 7 công cụ. |
| 2026-01 | Madjda Fares và cs., [Unpacking Security Scanners for GitHub Actions Workflows](https://arxiv.org/abs/2601.14455) | Preprint | So sánh 9 scanner cho GitHub Actions trên 2.722 workflow: các công cụ khác nhau lớn về loại và số điểm yếu báo cáo. |
| 2026-05 | Edward Abrokwah & Taher A. Ghaleb, [How Compliant Are GitHub Actions Workflows? A Checklist-Based Study with LLM-Assisted Auditing](https://arxiv.org/abs/2605.02091) | EASE 2026 *(theo tác giả)* | Checklist 30 tiêu chí, 95 workflow Java: mức tuân thủ chung 28%, riêng quyền (permissions) 4%. |
| 2026-05 | Shenao Wang và cs., [Demystifying and Detecting Agentic Workflow Injection Vulnerabilities in GitHub Actions](https://arxiv.org/abs/2605.07135) | Preprint | **Agentic Workflow Injection**: 13.392 workflow có agent, 496 lỗ hổng xác nhận khai thác được theo threat model của bài. |
| 2026-06 | Manar Alsaid và cs., [Empirical Software Engineering TerraProbe: A Layered-Oracle Framework for Detecting Deceptive Fixes in LLM-Assisted Terraform](https://arxiv.org/abs/2606.26590) | Preprint | **TerraProbe**: 71,4% bản sửa Terraform (trong nhóm so sánh được plan) là **sửa giả**: qua kiểm tra tự động nhưng lỗ hổng còn nguyên. |
| 2026-11 | Anderson Uchôa và cs., [GHA-SmellFix: Taking Action with Agentic LLMs for Detecting and Refactoring GitHub Actions Workflow Smells](https://arxiv.org/abs/2611.14963) | Preprint | **GHA-SmellFix**: agent phát hiện và sửa 19 loại smell; đánh giá tĩnh, không chạy workflow. **Đối thủ gần nhất của đề xuất A.** |
| 2026-11 | Chengyan Ma và cs., [Missing Security-Fix Backporting for GitHub Actions Workflows](https://arxiv.org/abs/2611.22519) | ICSE 2027 *(theo tác giả)* | 224.392/474.490 nhánh release còn lỗ hổng đã vá ở nhánh chính; **WorkflowBP** tự backport, kiểm bằng scanner. |
| 2026-12 | Mojtaba Moazen và cs., [Playing with Fire: A Systematic Study of Infrastructure-as-Code Security and its Ecosystem](https://arxiv.org/abs/2612.29095) | USENIX Security 2027 *(theo tác giả)* | Phân tích hệ sinh thái Terraform, 5 lớp mối đe doạ; **TFlow** đạt precision 88,9%. |
| 2026-12 | Nithin Malireddy & Ram Karthik, [How Safe Is Your Terraform Pipeline? A Study of CI/CD Gating Practices in Public GitHub Workflows](https://arxiv.org/abs/2612.39463) | Preprint | 127 workflow Terraform: 40,9% không thấy bước người duyệt; quét bảo mật chỉ có ở 7,0% repo. |

## Tình hình

- Phát hiện đã có nhiều scanner, nhưng kết quả lệch nhau lớn (2601.14455).
- Phần *sửa* mới bắt đầu. Với Terraform, nhiều bản sửa chỉ làm scanner im lặng (TerraProbe).

## Câu hỏi còn mở (giả thuyết)

- Bản sửa workflow do LLM tạo có thật sự hết lỗ hổng và giữ nguyên hành vi không? (xem **đề xuất A**)
- Workflow có AI agent: quyền tối thiểu cần thiết là gì so với quyền đang được cấp?

## Rủi ro

Có 5 bài sát chủ đề chỉ trong 11–12/2026, nên cần làm nhanh.
