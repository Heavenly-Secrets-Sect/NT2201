# 03 – An toàn của code do AI sinh

[← Tổng quan các hướng](../README.md)

**Câu hỏi trung tâm:** Code và dependency do AI đề xuất có an toàn không, và đo thế nào cho đúng?

## Bài báo

Sắp theo thời điểm đăng arXiv lần đầu.

| Đăng | Bài báo | Nơi công bố | Nội dung chính |
|---|---|---|---|
| 2022-04 | Owura Asare và cs., [Is GitHub's Copilot as Bad as Humans at Introducing Vulnerabilities in Code?](https://arxiv.org/abs/2204.04741) | Empirical Software Engineering, 2023 ([DOI](https://doi.org/10.1007/s10664-023-10380-1)) | So sánh mức độ đưa lỗ hổng vào code của Copilot với lập trình viên con người. |
| 2022-08 | Gustavo Sandoval và cs., [Lost at C: A User Study on the Security Implications of Large Language Model Code Assistants](https://arxiv.org/abs/2208.09727) | USENIX Security 2023 *(theo tác giả)* | Thí nghiệm 58 người viết C: nhóm dùng AI tạo lỗi nghiêm trọng nhiều hơn không quá 10% so với đối chứng. |
| 2022-11 | Neil Perry và cs., [Do Users Write More Insecure Code with AI Assistants?](https://arxiv.org/abs/2211.03622) | Proceedings of the 2023 ACM SIGSAC Conference on Computer and Communications Security ([DOI](https://doi.org/10.1145/3576915.3623157)) | Người dùng trợ lý AI viết code kém an toàn hơn nhưng tự tin hơn. **Đối lập với *Lost at C***. |
| 2023-02 | Hossein Hajipour và cs., [CodeLMSec Benchmark: Systematically Evaluating and Finding Security Vulnerabilities in Black-Box Code Language Models](https://arxiv.org/abs/2302.04012) | 2024 IEEE Conference on Secure and Trustworthy Machine Learning (SaTML) ([DOI](https://doi.org/10.1109/satml59370.2024.00040)) | Benchmark CodeLMSec để đánh giá và tìm lỗ hổng bảo mật trong mô hình sinh code hộp đen. |
| 2023-02 | Jingxuan He & Martin Vechev, [Large Language Models for Code: Security Hardening and Adversarial Testing](https://arxiv.org/abs/2302.05319) | Proceedings of the 2023 ACM SIGSAC Conference on Computer and Communications Security ([DOI](https://doi.org/10.1145/3576915.3623175)) | **SVEN**: điều khiển LLM sinh code an toàn bằng vector liên tục, không sửa trọng số. |
| 2023-03 | Catherine Tony và cs., [LLMSecEval: A Dataset of Natural Language Prompts for Security Evaluations](https://arxiv.org/abs/2303.09384) | 2023 IEEE/ACM 20th International Conference on Mining Software Repositories (MSR) ([DOI](https://doi.org/10.1109/msr59073.2023.00084)) | Bộ dữ liệu prompt ngôn ngữ tự nhiên để đánh giá bảo mật code do LLM sinh ra. |
| 2023-08 | Owura Asare và cs., [A User-centered Security Evaluation of Copilot](https://arxiv.org/abs/2308.06587) | Proceedings of the IEEE/ACM 46th International Conference on Software Engineering, 2024 ([DOI](https://doi.org/10.1145/3597503.3639154)) | Đánh giá bảo mật Copilot theo hướng lấy người dùng làm trung tâm, công bố tại ICSE 2024. |
| 2023-10 | Yujia Fu và cs., [Security Weaknesses of Copilot-Generated Code in GitHub Projects: An Empirical Study](https://arxiv.org/abs/2310.02059) | ACM Transactions on Software Engineering and Methodology, 2025 ([DOI](https://doi.org/10.1145/3716848)) | Thực nghiệm trên dự án GitHub về điểm yếu bảo mật trong code do Copilot sinh ra. |
| 2024-06 | Joseph Spracklen và cs., [We Have a Package for You! A Comprehensive Analysis of Package Hallucinations by Code Generating LLMs](https://arxiv.org/abs/2406.10279) | USENIX Security 2025 *(theo tác giả)* | 576.000 mẫu code, 16 LLM: tên gói bịa ít nhất 5,2% (thương mại) và 21,7% (mã nguồn mở). |
| 2025-01 | Jinjun Peng và cs., [CWEval: Outcome-driven Evaluation on Functionality and Security of LLM Code Generation](https://arxiv.org/abs/2501.08200) | 2025 IEEE/ACM International Workshop on Large Language Models for Code (LLM4Code) ([DOI](https://doi.org/10.1109/llm4code66737.2025.00009)) | **CWEval**: chấm đồng thời chức năng và bảo mật bằng test oracle. |
| 2026-05 | Aleksandr Churilov, [The Range Shrinks, the Threat Remains: Re-evaluating LLM Package Hallucinations on the 2026 Frontier-Model Cohort](https://arxiv.org/abs/2605.17062) | Preprint | Lặp lại nghiên cứu trên với 5 mô hình 2026: 3,6–5,0% lượt nhắc tên gói là bịa. |
| 2026-06 | Mohammed Latif Siddiq và cs., [An Empirical Study of Security Calibration in Large Language Models for Code](https://arxiv.org/abs/2606.31159) | 2026 IEEE International Conference on Software Maintenance and Evolution (ICSME) ([DOI](https://doi.org/10.1109/icsme67971.2026.00041)) | LLM thường quá tự tin về độ an toàn của code; sửa lỗi theo độ tin cậy cải thiện ít và hay gây lỗi chức năng. |
| 2026-07 | A H M Nazmus Sakib và cs., [Trust but Verify? Uncovering the Security Debt of Autonomous Coding Agents](https://arxiv.org/abs/2607.12428) | KDD 2026 Workshop AgenticSE *(theo tác giả)* | 4.022 PR do agent tạo: 38,9% có security smell; nhưng 67,6% secret lộ thật là do **con người** đưa vào. |
| 2026-08 | Alberick Euraste Djire và cs., [Evaluating Inference-Time Defenses Against Package Hallucination in LLM-Generated Code](https://arxiv.org/abs/2608.22652) | Proceedings of the 41st IEEE/ACM International Conference on Automated Software Engineering, 2026 ([DOI](https://doi.org/10.1145/3832783.3837555)) | 7 cách phòng thủ lúc suy luận; chỉ ra các nghiên cứu trước tính thừa tỷ lệ bịa (Python tới 9,4 điểm %). |
| 2026-10 | Yupu Wang và cs., [Package Hallucination Attacks on Coding Agents through Prompt Injection in Rule Files](https://arxiv.org/abs/2610.09264) | Preprint | Tiêm prompt vào file rule (AGENTS.md, .cursorrules) để agent cài gói của kẻ tấn công. |
| 2026-12 | Ruining Yang & Nick Nikiforakis, [Newer Models, Same Mistakes: Measuring Package Hallucination Across Successive Language Model Releases](https://arxiv.org/abs/2612.29676) | Preprint | 25 bản phát hành, 6 họ mô hình: bản mới không giảm tỷ lệ bịa một cách nhất quán. |

## Tình hình

- Hai nghiên cứu người dùng cho kết luận trái ngược (2208.09727 và 2211.03622), cho thấy kết quả phụ thuộc bối cảnh.
- Package hallucination đã được đo, lặp lại và phê bình phương pháp nhiều lần chỉ trong năm 2026.

## Câu hỏi còn mở (giả thuyết)

- Chuyển từ đo *model* sang đo *quy trình có agent*: ai đưa lỗi vào, ai bắt được lỗi?
- Lặp lại thí nghiệm người dùng với coding agent hiện nay thay cho gợi ý code từng đoạn.

## Rủi ro

Riêng package hallucination đã gần bão hoà. Nghiên cứu người dùng cần duyệt đạo đức và tuyển người tham gia.
