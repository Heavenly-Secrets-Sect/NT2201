# 01 – Bảo mật LLM agent

[← Tổng quan các hướng](../README.md)

**Câu hỏi trung tâm:** Làm sao giới hạn thiệt hại khi agent đọc dữ liệu không tin cậy và có quyền gọi tool?

## Bài báo

Sắp theo thời điểm đăng arXiv lần đầu.

| Đăng | Bài báo | Nơi công bố | Nội dung chính |
|---|---|---|---|
| 2022-05 | Eunbi Choi và cs., [Prompt Injection: Parameterization of Fixed Inputs](https://arxiv.org/abs/2206.11349) | Preprint | Công trình sớm về prompt injection, đề xuất tham số hóa đầu vào cố định để giảm rủi ro chèn lệnh. |
| 2023-02 | Kai Greshake và cs., [Not what you've signed up for: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection](https://arxiv.org/abs/2302.12173) | Proceedings of the 16th ACM Workshop on Artificial Intelligence and Security, 2023 ([DOI](https://doi.org/10.1145/3605764.3623985)) | Bài nền tảng về **indirect prompt injection**: lệnh độc nằm trong dữ liệu mà ứng dụng truy xuất; có taxonomy tác động và demo trên hệ thống thật (Bing Chat). |
| 2023-06 | Yi Liu và cs., [Prompt Injection attack against LLM-integrated Applications](https://arxiv.org/abs/2306.05499) | Preprint | Khảo sát prompt injection trên ứng dụng thực tế tích hợp LLM, nền tảng cho nhiều nghiên cứu sau này. |
| 2023-07 | Alexander Wei và cs., [Jailbroken: How Does LLM Safety Training Fail?](https://arxiv.org/abs/2307.02483) | Advances in Neural Information Processing Systems 36, 2023 ([DOI](https://doi.org/10.52202/075280-3508)) | Phân tích vì sao huấn luyện an toàn của LLM có thể bị vượt qua bằng jailbreak. |
| 2023-07 | Gelei Deng và cs., [MasterKey: Automated Jailbreak Across Multiple Large Language Model Chatbots](https://arxiv.org/abs/2307.08715) | Preprint | Tự động hóa jailbreak trên nhiều chatbot LLM, công bố tại NDSS 2024. |
| 2023-08 | Rodrigo Pedro và cs., [From Prompt Injections to SQL Injection Attacks: How Protected is Your LLM-Integrated Web Application?](https://arxiv.org/abs/2308.01990) | Preprint | Cho thấy prompt injection có thể dẫn tới SQL injection trong ứng dụng web tích hợp LLM. |
| 2023-08 | Xinyue Shen và cs., ["Do Anything Now": Characterizing and Evaluating In-The-Wild Jailbreak Prompts on Large Language Models](https://arxiv.org/abs/2308.03825) | Proceedings of the 2024 on ACM SIGSAC Conference on Computer and Communications Security ([DOI](https://doi.org/10.1145/3658644.3670388)) | Đặc trưng hóa các jailbreak prompt thu thập ngoài thực tế trên LLM. |
| 2023-09 | Tong Liu và cs., [Demystifying RCE Vulnerabilities in LLM-Integrated Apps](https://arxiv.org/abs/2309.02926) | Proceedings of the 2024 on ACM SIGSAC Conference on Computer and Communications Security ([DOI](https://doi.org/10.1145/3658644.3690338)) | Phân tích lỗ hổng thực thi mã từ xa (RCE) trong các ứng dụng tích hợp LLM. |
| 2023-10 | Yupei Liu và cs., [Formalizing and Benchmarking Prompt Injection Attacks and Defenses](https://arxiv.org/abs/2310.12815) | USENIX Security 2024 *(theo tác giả)* | Hình thức hoá prompt injection; đánh giá 5 tấn công, 10 phòng thủ, 10 LLM, 7 tác vụ. |
| 2023-12 | Tian Dong và cs., [The Philosopher's Stone: Trojaning Plugins of Large Language Models](https://arxiv.org/abs/2312.00374) | Proceedings 2025 Network and Distributed System Security Symposium ([DOI](https://doi.org/10.14722/ndss.2025.230164)) | Trình bày cách cài trojan vào plugin của LLM, một bề mặt tấn công của hệ agent. |
| 2023-12 | Jingwei Yi và cs., [Benchmarking and Defending Against Indirect Prompt Injection Attacks on Large Language Models](https://arxiv.org/abs/2312.14197) | Proceedings of the 31st ACM SIGKDD Conference on Knowledge Discovery and Data Mining V.1, 2025 ([DOI](https://doi.org/10.1145/3690624.3709179)) | Nghiên cứu prompt injection gián tiếp qua nội dung bên ngoài và đề xuất hướng phòng thủ. |
| 2024-02 | Sizhe Chen và cs., [StruQ: Defending Against Prompt Injection with Structured Queries](https://arxiv.org/abs/2402.06363) | USENIX Security 2025 *(theo tác giả)* | Tách kênh lệnh và dữ liệu bằng front-end định dạng và LLM fine-tune. |
| 2024-03 | Yuhao Wu và cs., [IsolateGPT: An Execution Isolation Architecture for LLM-Based Agentic Systems](https://arxiv.org/abs/2403.04960) | Proceedings 2025 Network and Distributed System Security Symposium ([DOI](https://doi.org/10.14722/ndss.2025.241131)) | Kiến trúc cô lập thực thi giữa các app trong hệ thống LLM. |
| 2024-06 | Edoardo Debenedetti và cs., [AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents](https://arxiv.org/abs/2406.13352) | Advances in Neural Information Processing Systems 37, 2024 ([DOI](https://doi.org/10.52202/079017-2636)) | Môi trường đánh giá agent dùng tool: 97 tác vụ, 629 test case bảo mật. |
| 2025-03 | Edoardo Debenedetti và cs., [Defeating Prompt Injections by Design](https://arxiv.org/abs/2503.18813) | 2026 IEEE Conference on Secure and Trustworthy Machine Learning (SaTML) ([DOI](https://doi.org/10.1109/satml68715.2026.00040)) | **CaMeL**: tách luồng điều khiển và dữ liệu, dùng capability. Giải 77% tác vụ AgentDojo với bảo đảm bảo mật (không phòng thủ: 84%). |
| 2025-08 | Zhiqiang Wang và cs., [MCPTox: A Benchmark for Tool Poisoning Attack on Real-World MCP Servers](https://arxiv.org/abs/2508.14925) | Proceedings of the AAAI Conference on Artificial Intelligence, 2026 ([DOI](https://doi.org/10.1609/aaai.v40i42.40895)) | Benchmark tool poisoning trên 45 MCP server thật, 353 tool, 20 agent; tỷ lệ tấn công cao nhất 72,8%. |
| 2025-10 | Milad Nasr và cs., [The Attacker Moves Second: Stronger Adaptive Attacks Bypass Defenses Against Llm Jailbreaks and Prompt Injections](https://arxiv.org/abs/2510.09023) | Preprint | Tấn công thích nghi vượt qua 12 phòng thủ, phần lớn đạt tỷ lệ thành công trên 90%. **Bắt buộc đọc nếu định đề xuất phòng thủ.** |
| 2026-01 | Zimo Ji và cs., [Taming Various Privilege Escalation in LLM-Based Agent Systems: A Mandatory Access Control Framework](https://arxiv.org/abs/2601.11893) | Preprint | **SEAgent**: kiểm soát truy cập bắt buộc dựa trên ABAC và đồ thị luồng thông tin, chống leo thang đặc quyền. |
| 2026-05 | Sahar Abdelnabi & Eugene Bagdasarian, [AI Agents May Always Fall for Prompt Injections](https://arxiv.org/abs/2605.17634) | NeurIPS 2026 *(theo tác giả)* | Dùng Contextual Integrity để lập luận rằng tách lệnh/dữ liệu là chưa đủ; nêu lập luận bất khả thi. |
| 2026-06 | Zixin Rao và cs., [FragFuse: Bypassing Access Control of Large Language Model Agents via Memory-Based Query Fragmentation and Fusion](https://arxiv.org/abs/2606.15609) | USENIX Security 2026 *(theo tác giả)* | Vượt kiểm soát truy cập bằng cách chia nhỏ truy vấn qua bộ nhớ dài hạn của agent. |
| 2026-10 | Md Nazmul Islam Ananto và cs., [ToFu: Exploiting and Fuzzing the LLM-Orchestrator-Tool Trust Boundary](https://arxiv.org/abs/2610.13651) | Preprint | Tự sinh kiểm tra ngữ nghĩa và fuzz harness cho tool: 273 MCP server, 3405 tool; lỗi đã xác minh ở 343 tool. |

## Tình hình

- Phòng thủ chuyển dần từ *phát hiện prompt độc* sang *giới hạn quyền ở mức hệ thống* (CaMeL, IsolateGPT, SEAgent).
- Nhiều phòng thủ có kết quả tốt trong bài gốc nhưng bị tấn công thích nghi phá (2510.09023).

## Câu hỏi còn mở (giả thuyết)

- Đo cái giá thực tế của cơ chế phân quyền: agent mất bao nhiêu tác vụ, người dùng phải viết bao nhiêu chính sách?
- Kiểm tra độ bền của phòng thủ mức hệ thống trước tấn công qua bộ nhớ dài hạn (FragFuse).

## Rủi ro

Rất đông, nhiều nhóm lớn tham gia. Khó cạnh tranh nếu đề xuất thêm một phòng thủ mới.
