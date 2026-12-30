# Danh mục đồ án NT2201 – HK2 2026–2027 (127 đề tài, 19 nhóm)

> Nguồn: [official-NT2201_DanhMuc_DoAn_HK2_2026-2027_v2.csv](official-NT2201_DanhMuc_DoAn_HK2_2026-2027_v2.csv) (bản v2.7). Gợi ý chọn đề tài: [goi-y-de-tai.md](goi-y-de-tai.md).

**Lưu ý khi đọc**

- File CSV bị hỏng dấu tiếng Việt khi xuất (nhiều ký tự thành `?`) và mất link ở cột "Mở bài". Cột *Nội dung* và *Gợi ý* dưới đây được khôi phục và viết gọn lại, không phải nguyên văn. Tên bài, năm và nguồn giữ theo CSV.
- Link do nhóm tra lại trên arXiv bằng cách khớp tên bài: có 53/127 bài. Bài không có link là chưa tìm được bản arXiv, cần mở từ file gốc của giảng viên.
- "Danh sách nhận bài": mới có tên trong danh sách bài được nhận của hội nghị.

## Tổng quan

| # | Nhóm chủ đề | Mã | Số đề tài |
|---|---|---|---|
| 1 | [Sinh mã an toàn](#1-sinh-mã-an-toàn) | P001–P008 | 8 |
| 2 | [Đánh giá và định vị lỗi bảo mật](#2-đánh-giá-và-định-vị-lỗi-bảo-mật) | P009–P029 | 21 |
| 3 | [Sửa lỗi bảo mật](#3-sửa-lỗi-bảo-mật) | P030–P037 | 8 |
| 4 | [Sửa lỗi chương trình](#4-sửa-lỗi-chương-trình) | P038–P044 | 7 |
| 5 | [Thẩm định bản vá](#5-thẩm-định-bản-vá) | P045–P050 | 6 |
| 6 | [Kiểm thử phần mềm](#6-kiểm-thử-phần-mềm) | P051–P055 | 5 |
| 7 | [Nhị phân và dịch ngược](#7-nhị-phân-và-dịch-ngược) | P056–P073 | 18 |
| 8 | [An toàn tác tử và quy trình phát triển](#8-an-toàn-tác-tử-và-quy-trình-phát-triển) | P074–P084 | 11 |
| 9 | [Tái hiện sự cố và đánh giá năng lực](#9-tái-hiện-sự-cố-và-đánh-giá-năng-lực) | P085–P097 | 13 |
| 10 | [Chuỗi cung ứng mô hình AI](#10-chuỗi-cung-ứng-mô-hình-ai) | P098–P100 | 3 |
| 11 | [Chuỗi cung ứng tác tử và kỹ năng](#11-chuỗi-cung-ứng-tác-tử-và-kỹ-năng) | P101–P103 | 3 |
| 12 | [Kiểm soát quyền thực thi của tác tử](#12-kiểm-soát-quyền-thực-thi-của-tác-tử) | P104–P107 | 4 |
| 13 | [Độ tin cậy của thư viện do LLM đề xuất](#13-độ-tin-cậy-của-thư-viện-do-llm-đề-xuất) | P108–P110 | 3 |
| 14 | [Chuỗi cung ứng phần mềm và SBOM](#14-chuỗi-cung-ứng-phần-mềm-và-sbom) | P111–P113 | 3 |
| 15 | [Quản lý bản vá và nâng cấp liên tục](#15-quản-lý-bản-vá-và-nâng-cấp-liên-tục) | P114–P116 | 3 |
| 16 | [An toàn hạ tầng dưới dạng mã (IaC)](#16-an-toàn-hạ-tầng-dưới-dạng-mã-iac) | P117–P119 | 3 |
| 17 | [Chuyển đổi sang Rust và an toàn bộ nhớ](#17-chuyển-đổi-sang-rust-và-an-toàn-bộ-nhớ) | P120–P121 | 2 |
| 18 | [Quyền riêng tư trong ứng dụng di động](#18-quyền-riêng-tư-trong-ứng-dụng-di-động) | P122–P124 | 3 |
| 19 | [Cộng tác người và AI trong lập trình](#19-cộng-tác-người-và-ai-trong-lập-trình) | P125–P127 | 3 |

## Chi tiết

### 1. Sinh mã an toàn

| Mã | Năm | Bài báo / đề tài | Nội dung | Gợi ý mở rộng và đánh giá | Nguồn |
|---|---|---|---|---|---|
| P001 | 2026 | [GoodVibe: Security-by-Vibe for LLM-Based Code Generation](https://arxiv.org/abs/2602.10778) | Can thiệp ở cấp nơ-ron để hướng mô hình sinh mã an toàn hơn | So với mô hình gốc: tỷ lệ mã an toàn, số bài mất chức năng | USENIX (Công bố) |
| P002 | 2026 | [DeepGuard: Secure Code Generation via Multi-Layer Semantic Aggregation](https://arxiv.org/abs/2604.09089) | Kết hợp biểu diễn từ nhiều tầng của mô hình khi sinh mã | Bỏ lần lượt từng tầng, đo chất lượng mã và bộ nhớ | ACL (Công bố) |
| P003 | 2026 | [DualGauge: Automated Joint Security-Functionality Benchmarking of Specification-Only Code Generation by LLMs and Coding Agents](https://arxiv.org/abs/2511.20709) | Chấm đồng thời tính đúng và an toàn khi sinh mã chỉ từ đặc tả | Chia 4 nhóm đạt/trượt, phân tích nhóm đúng nhưng thiếu an toàn | Findings/EMNLP (Công bố) |
| P004 | 2026 | [RealSec-bench: A Benchmark for Evaluating Secure Code Generation in Real-World Repositories](https://arxiv.org/abs/2601.22706) | Đánh giá sinh mã an toàn trong bối cảnh kho phần mềm thực | So có và không có tài liệu dự án, đo tỷ lệ đạt cả hai tiêu chí | Findings/ACL (Công bố) |
| P005 | 2026 | Advancing LLM-Generated Code Reliability: A Hybrid Approach for Hallucination Detection | Kết hợp nhiều cách kiểm tra để phát hiện chi tiết LLM bịa ra | Phân loại lỗi theo API, phiên bản, phụ thuộc; đo cảnh báo nhầm | IEEE TSE (Công bố) |
| P006 | 2025 | [Teaching an Old LLM Secure Coding: Localized Preference Optimization on Distilled Preferences](https://arxiv.org/abs/2506.00419) | Học từ các cặp mã được xếp hạng, tập trung vào phần liên quan an toàn | So học trên đoạn mã với học trên toàn hàm | ACL (Công bố) |
| P007 | 2025 | SecureAgentBench: Benchmarking Secure Code Generation under Realistic Vulnerability Scenarios | Đánh giá tác tử lập trình với yêu cầu an toàn sát thực tế | Phân nhóm nhiệm vụ theo độ rõ của yêu cầu bảo mật | arXiv (Preprint) |
| P008 | 2025 | [Guiding AI to Fix Its Own Flaws: An Empirical Study on LLM-Driven Secure Code Generation](https://arxiv.org/abs/2506.23034) | Khảo sát khả năng LLM tự sửa lỗi an toàn trong mã nó sinh | So tự rà soát với phản hồi từ công cụ, đếm lỗi hồi quy mỗi vòng | arXiv (Preprint) |

### 2. Đánh giá và định vị lỗi bảo mật

| Mã | Năm | Bài báo / đề tài | Nội dung | Gợi ý mở rộng và đánh giá | Nguồn |
|---|---|---|---|---|---|
| P009 | 2026 | [VulnGym: Benchmarking Coding Agents for Repository-Level Vulnerability Detection](https://arxiv.org/abs/2608.02001) | Bộ bài đánh giá tác tử phát hiện lỗi ở phạm vi toàn kho mã | Đo độ ổn định điểm qua nhiều lần chạy và chi phí mỗi lần | arXiv (Preprint) |
| P010 | 2026 | From Function to Repository: Towards Repository-Level Evaluation of Software Vulnerability Detection | Khác biệt giữa đánh giá trên hàm riêng lẻ và trên cả dự án | Cùng tập nhãn ở hai cấp, so thứ hạng mô hình | IEEE TSE (Công bố) |
| P011 | 2026 | [Let the Trial Begin: A Mock-Court Approach to Vulnerability Detection using LLM-Based Agents](https://arxiv.org/abs/2505.10961) | Các tác tử đóng vai nhận định, phản biện và phân xử | Chấm mức có căn cứ trước và sau phản biện, tính chi phí | ACM (Công bố) |
| P012 | 2026 | VulDIAC: Vulnerability detection and interpretation based on augmented CFG and causal attention learning (2025) | Đồ thị luồng điều khiển mở rộng và cơ chế chú ý để giải thích | So vùng mã nhấn mạnh với chú thích chuyên gia; thử đổi tên biến | JSS (Công bố) |
| P013 | 2026 | [Revelio: Cost-Efficient Agentic Memory Safety Vulnerability Detection at Repository Scale](https://arxiv.org/abs/2606.22263) | Tối ưu chi phí khi tác tử tìm lỗi an toàn bộ nhớ ở dự án lớn | So chi phí mỗi kết luận theo quy mô dự án | arXiv (Preprint) |
| P014 | 2026 | Adversarial SQLi Detection Using Character-Level CNN and Reinforcement Learning | CNN trên ký tự và học tăng cường để phân loại truy vấn SQLi | Đo truy vấn hợp lệ bị chặn nhầm | IEEE TDSC (Công bố) |
| P015 | 2026 | MDVul: A semantic-based complex dependency code vulnerability detection using fusion path | Kết hợp ngữ nghĩa từ nhiều đường phụ thuộc trong mã | Phân tích kết quả theo độ dài phụ thuộc | Information Fusion (Công bố) |
| P016 | 2025 | [From Trace to Line: LLM Agent for Real-World OSS Vulnerability Localization](https://arxiv.org/abs/2510.02389) | Dùng vết thực thi để liên hệ sự cố với dòng mã liên quan | So tiêu chí khớp dòng và khớp đoạn | arXiv (Preprint) |
| P017 | 2025 | [MAVUL: Multi-Agent Vulnerability Detection via Contextual Reasoning and Interactive Refinement](https://arxiv.org/abs/2510.00317) | Nhiều tác tử trao đổi và điều chỉnh nhận định theo ngữ cảnh | Thống kê khi nào tác tử đổi ý có căn cứ | arXiv (Preprint) |
| P018 | 2025 | Vdexplainer: Sequential decision-making and probability sampling guided statement-level explanation for vulnerability detection (2025) | Quyết định tuần tự và lấy mẫu xác suất để giải thích ở cấp câu lệnh | Lặp với nhiều hạt giống, đo mức nhất quán | Computers & Security (Công bố) |
| P019 | 2025 | Enhancing Fine-Grained Vulnerability Detection with Reinforcement Learning | Học tăng cường cho phát hiện lỗi ở mức chi tiết hơn hàm | Chấm theo dòng và theo hàm, phân tích chỗ lệch | IEEE TSE (Công bố) |
| P020 | 2025 | [LLMxCPG:Context-Aware vulnerability detection through code property Graph-Guided large language models](https://arxiv.org/abs/2507.16585) | Dùng đồ thị thuộc tính mã (CPG) để tổ chức ngữ cảnh cho LLM | Đối chiếu lời giải thích với quan hệ thật trên đồ thị | USENIX Security (Công bố) |
| P021 | 2025 | [Benchmarking llms and llm-based agents in practical vulnerability detection for code repositories](https://arxiv.org/abs/2503.03586) | Đối sánh LLM và tác tử trên nhiệm vụ ở cấp kho mã | Chuẩn hóa chi phí, tính cả lần chạy quá hạn | ACL (Công bố) |
| P022 | 2025 | [Towards Explainable Vulnerability Detection with Large Language Models (LLMVulExp)](https://arxiv.org/abs/2406.09701) | Khả năng LLM giải thích vì sao mã bị gán nhãn lỗi | Thang chấm tính đúng và cụ thể, đo đồng thuận hai người chấm | IEEE TSE (Công bố) |
| P023 | 2025 | [Toward Realistic Evaluations of Just-In-Time Vulnerability Prediction](https://arxiv.org/abs/2507.10729) | Cách đánh giá dự báo rủi ro ngay khi thay đổi mã được đưa vào | So chia dữ liệu ngẫu nhiên với theo thời gian | arXiv (Preprint) |
| P024 | 2025 | HgtJIT: Just-in-Time Vulnerability Detection Based on Heterogeneous Graph Transformer | Transformer trên đồ thị không đồng nhất cho thay đổi mã | Kiểm tra độ hiệu chỉnh xác suất giữa dự án mới và cũ | IEEE TDSC (Công bố) |
| P025 | 2025 | [VulAgent: A Hypothesis Validation-Based Multi-Agent System for Software Vulnerability Detection](https://arxiv.org/abs/2509.11523) | Tác tử đề xuất và kiểm tra giả thuyết trước khi kết luận | Ba mức bằng chứng: ủng hộ, mâu thuẫn, chưa đủ | arXiv (Preprint) |
| P026 | 2025 | PyReach: A Multi-Agent Framework for Vulnerability Reachability Analysis in Python | Đánh giá thành phần Python có cảnh báo có thực sự được gọi tới không | Tách "chưa đủ thông tin" và "không thể gọi tới"; tác động đến ưu tiên cập nhật | APSEC (Công bố) |
| P027 | 2024 | Effective Vulnerable Function Identification based on CVE Description Empowered by Large Language Models | Liên kết mô tả CVE với hàm liên quan trong mã nguồn | Đối chiếu nhãn với lịch sử bản vá | ASE (Công bố) |
| P028 | 2024 | An extensive study of the effects of different deep learning models on code vulnerability detection in Python code | So các mô hình học sâu trên mã Python | Loại mẫu trùng giữa tập học và tập kiểm tra, đo thay đổi điểm | Automated Software Engineering (Công bố) |
| P029 | 2024 | [Realvul: Can we detect vulnerabilities in web applications with llm?](https://arxiv.org/abs/2410.07573) | Mức phù hợp của LLM khi phát hiện lỗi ứng dụng web | Phân tích cảnh báo nhầm theo framework và thời gian xác nhận | EMNLP (Công bố) |

### 3. Sửa lỗi bảo mật

| Mã | Năm | Bài báo / đề tài | Nội dung | Gợi ý mở rộng và đánh giá | Nguồn |
|---|---|---|---|---|---|
| P030 | 2026 | [Rethinking the Capability of Fine-Tuned Language Models for Automated Vulnerability Repair](https://arxiv.org/abs/2512.22633) | Đánh giá lại khả năng sửa lỗi của mô hình đã tinh chỉnh | Tách dự án đã gặp và chưa gặp, loại mẫu trùng | ICSE (Công bố) |
| P031 | 2026 | INTENTFIX: Automated Logic Vulnerability Repair via LLM-Driven Intent Modeling | Mô hình hóa ý định lập trình viên để sửa lỗi logic | Biểu diễn quy tắc nghiệp vụ bằng kiểm thử hồi quy | ICSE (Công bố) |
| P032 | 2026 | [Well Begun is Half Done: Location-Aware and Trace-Guided Iterative Automated Vulnerability Repair](https://arxiv.org/abs/2512.20203) | Dùng vị trí lỗi và vết thực thi để sửa qua nhiều vòng | Bỏ từng nguồn thông tin, so số vòng cần thiết | ICSE (Công bố) |
| P033 | 2025 | CVE-Bench: Benchmarking LLM-based Software Engineering Agent’s Ability to Repair Real-World CVE Vulnerabilities | Đánh giá tác tử sửa các CVE thực tế | Tách điểm khắc phục lỗi và điểm bảo toàn chức năng | NAACL (Công bố) |
| P034 | 2025 | [APPATCH: Automated Adaptive Prompting Large Language Models for Real-World Software Vulnerability Patching](https://arxiv.org/abs/2408.13597) | Điều chỉnh prompt theo từng trường hợp cần vá | So với prompt cố định ở cùng ngân sách token | USENIX (Công bố) |
| P035 | 2025 | [LLMSecConfig: An LLM-Based Approach for Fixing Software Container Misconfigurations](https://arxiv.org/abs/2502.02009) | Phân tích tĩnh và LLM để sửa cấu hình container | Kiểm tra cả tuân thủ chính sách và khả năng khởi động dịch vụ | arXiv (Preprint) |
| P036 | 2025 | Logs in, patches out: Automated vulnerability repair via Tree-of-ThoughtLLM analysis | Dùng nhật ký và nhiều nhánh suy luận để đề xuất bản vá | So nhật ký đầy đủ với nhật ký đã ẩn dữ liệu nhạy cảm | USENIX Security (Công bố) |
| P037 | 2025 | MAAP: A Self-Evolving Multi-Agent Automated Vulnerability Repair Framework for Python | Nhiều tác tử tự cải tiến chiến lược sửa lỗi Python | Theo dõi tỷ lệ sửa đúng qua từng vòng trên dự án giữ riêng | APSEC (Công bố) |

### 4. Sửa lỗi chương trình

| Mã | Năm | Bài báo / đề tài | Nội dung | Gợi ý mở rộng và đánh giá | Nguồn |
|---|---|---|---|---|---|
| P038 | 2026 | Refine: A General Context-Aware Agent for Evolving Program Repair Agents | Dùng ngữ cảnh để cải tiến tác tử sửa chương trình | So trước và sau trên dự án mới, đếm can thiệp thủ công | Findings/EMNLP (Công bố) |
| P039 | 2026 | [Repair Ingredients Are All You Need: Improving Large Language Model-Based Program Repair via Repair Ingredients Search](https://arxiv.org/abs/2506.23100) | Tìm thành phần mã tái sử dụng được để hỗ trợ sửa lỗi | So ví dụ cùng dự án với khác dự án | ICSE (Công bố) |
| P040 | 2026 | LLM-based Agents for Automated Bug Fixing: How Far Are We? | Mức độ tự chủ của tác tử LLM khi sửa lỗi | Phân loại lần thất bại theo khâu đọc, sửa, kiểm thử | ICSE (Công bố) |
| P041 | 2026 | [Memory-Efficient Large Language Models for Program Repair with Semantic-Guided Patch Generation](https://arxiv.org/abs/2410.16655) | Giảm bộ nhớ khi dùng LLM sinh bản sửa | Đo bộ nhớ đỉnh, thời gian, tỷ lệ sửa đúng | ICSE (Công bố) |
| P042 | 2026 | [Input Reduction Enhanced LLM-based Program Repair](https://arxiv.org/abs/2507.15251) | Rút gọn dữ liệu đầu vào cho LLM khi sửa lỗi | Thử ba mức rút gọn, tìm điểm cân bằng chi phí và độ đúng | ICSE (Công bố) |
| P043 | 2025 | SynFix: Dependency-Aware Program Repair via RelationGraph Analysis | Biểu diễn quan hệ phụ thuộc giữa thành phần mã | So lỗi một tệp với lỗi liên tệp | Findings/ACL (Công bố) |
| P044 | 2025 | PATCHAGENT: A Practical Program Repair Agent Mimicking Human Expertise | Tác tử mô phỏng cách chuyên gia sửa lỗi | Đối chiếu nhật ký với quy trình của lập trình viên | USENIX Security (Công bố) |

### 5. Thẩm định bản vá

| Mã | Năm | Bài báo / đề tài | Nội dung | Gợi ý mở rộng và đánh giá | Nguồn |
|---|---|---|---|---|---|
| P045 | 2026 | [Abstain and Validate: A Dual-LLM Policy for Reducing Noise in Agentic Program Repair](https://arxiv.org/abs/2510.03217) | Hai LLM kiểm tra bản vá và được từ chối khi thiếu căn cứ | Chỉnh ngưỡng chuyển người duyệt, đo bản vá sai lọt qua | ICSE/SEIP (Công bố) |
| P046 | 2026 | [Patch Validation in Automated Vulnerability Repair](https://arxiv.org/abs/2603.06858) | Xác nhận bản vá tự động có thực sự khắc phục lỗi | So bộ kiểm thử gốc với bộ độc lập, ước lượng chấp nhận nhầm | arXiv (Preprint) |
| P047 | 2026 | [More Effort or a Different Model? How AI Code Reviewers Handle Plausible-but-Wrong Patches](https://arxiv.org/abs/2611.33639) | Tăng suy luận hay đổi mô hình để phát hiện bản vá sai | Giữ nguyên chi phí, so số bản vá sai bị bỏ sót | arXiv (Preprint) |
| P048 | 2026 | [Adversarial Testing of Automated Program Repair Agents for Security Vulnerabilities](https://arxiv.org/abs/2609.15963) | Rủi ro của tác tử sửa mã trong điều kiện bất lợi | Phân loại báo cáo theo hậu quả, xác định bước người rà soát | arXiv (Preprint) |
| P049 | 2026 | [How safe are AI-generated patches? a large-scale study on security risks in LLM and agentic automated program repair on SWE-bench](https://arxiv.org/abs/2507.02976) | Rủi ro bảo mật trong bản vá do AI tạo trên SWE-bench | Ghép nhiệm vụ cùng độ khó để so LLM với tác tử | ACM (Công bố) |
| P050 | 2025 | [Red teaming program repair agents: When correct patches can hide vulnerabilities](https://arxiv.org/abs/2509.25894) | Bản sửa đúng chức năng nhưng vẫn ẩn rủi ro | Phiếu duyệt riêng cho chức năng và bảo mật, đo đồng thuận | arXiv (Preprint) |

### 6. Kiểm thử phần mềm

| Mã | Năm | Bài báo / đề tài | Nội dung | Gợi ý mở rộng và đánh giá | Nguồn |
|---|---|---|---|---|---|
| P051 | 2026 | [TDFlow: Agentic Workflows for Test Driven Development](https://arxiv.org/abs/2510.23761) | Tác tử theo quy trình phát triển hướng kiểm thử (TDD) | So viết kiểm thử trước với viết sau, cùng ngân sách | EACL (Công bố) |
| P052 | 2026 | [SWE-Mutation: Can LLMs Generate Reliable Test Suites in Software Engineering?](https://arxiv.org/abs/2605.22175) | Bộ kiểm thử do LLM sinh có phát hiện thay đổi sai không | So độ bao phủ dòng với điểm kiểm thử đột biến | Findings/ACL (Công bố) |
| P053 | 2025 | [LLM-Powered Test Case Generation for Detecting Bugs in Plausible Programs](https://arxiv.org/abs/2404.10304) | Sinh ca kiểm thử phân biệt lời giải đúng với chương trình có vẻ đúng | Tách ca biên và ca thường, đo ca dư thừa | ACL (Công bố) |
| P054 | 2025 | [PBFuzz: Agentic Directed Fuzzing for PoV Generation](https://arxiv.org/abs/2512.04611) | Tác tử trong fuzzing có định hướng để tạo bằng chứng lỗi | Kiểm toán nhật ký, phiên bản, khả năng xác nhận độc lập | arXiv (Preprint) |
| P055 | 2025 | DynamicFuzz: Confidence-based directed greybox fuzzing for programs with unreliable call graphs | Độ tin cậy của đồ thị lời gọi trong fuzzing có định hướng | So độ biến động giữa các lần chạy, báo khoảng tin cậy | Computers & Security (Công bố) |

### 7. Nhị phân và dịch ngược

| Mã | Năm | Bài báo / đề tài | Nội dung | Gợi ý mở rộng và đánh giá | Nguồn |
|---|---|---|---|---|---|
| P056 | 2026 | Decompiling the Synergy: An Empirical Study of Human–LLM Teaming in Software Reverse Engineering | Con người và LLM phối hợp khi dịch ngược | So thời gian và độ chính xác khi có và không có trợ lý | NDSS (Công bố) |
| P057 | 2026 | Towards Generality: Task-Adaptive Binary Analysis via Semantic Retrieval and Verifiable Reasoning | Truy xuất ngữ nghĩa và suy luận kiểm chứng được cho phân tích nhị phân | Chấm tính đúng và mức truy nguyên bằng chứng | USENIX Security (Công bố) |
| P058 | 2026 | [Acoda: Adversarial Code Obfuscation for Defending against LLM-based Analysis](https://arxiv.org/abs/2606.11755) | Làm rối mã để chống phân tích bằng LLM | Đo bảo toàn chức năng, chi phí thực thi, khả năng bảo trì | arXiv (Preprint) |
| P059 | 2026 | ICL4Decomp: Towards Re-executable Reverse Engineering | Ví dụ trong ngữ cảnh để khôi phục mã chạy lại được | Đổi số ví dụ, đo tỷ lệ biên dịch và chạy đúng | Findings/EMNLP (Công bố) |
| P060 | 2026 | [STILL: Recovering Lowered STL Semantics for LLM-assisted C++ Decompilation](https://arxiv.org/abs/2608.26408) | Khôi phục ngữ nghĩa STL khi dịch ngược C++ | So độ chính xác theo mức tối ưu hóa | EMNLP (Công bố) |
| P061 | 2026 | BinRAG: An RAG-Based Decompilation Framework Fusing Name Prediction and Calling Context | RAG kết hợp dự đoán tên và ngữ cảnh lời gọi | Đánh giá riêng đóng góp từng phần | ISSTA (Công bố) |
| P062 | 2026 | [CASCADE: LLM-powered JavaScript Deobfuscator at Google](https://arxiv.org/abs/2507.17691) | LLM gỡ rối JavaScript tại Google | Đo thời gian đọc hiểu, kiểm tra hành vi bằng kiểm thử | ICSE/SEIP (Công bố) |
| P063 | 2026 | Toward Reliable Code De-obfuscation with Large Language Models | Độ tin cậy của LLM khi gỡ rối mã | Tìm trường hợp dễ đọc hơn nhưng sai hành vi | SANER • Short Papers & Posters (Công bố) |
| P064 | 2026 | Selective Knowledge Distillation: Fusing LLM Semantic Strengths with DNN Efficiency for Binary Code Similarity Detection | Chưng cất tri thức từ LLM sang mạng nhỏ để so mã nhị phân | Đo Recall@10, bộ nhớ, độ trễ | ACL (Công bố) |
| P065 | 2025 | [Can LLMs obfuscate code? a systematic analysis of large language models into assembly code obfuscation](https://arxiv.org/abs/2412.16135) | Khả năng LLM làm rối mã hợp ngữ | Chấm khả năng biên dịch và tương đương đầu ra | AAAI (Công bố) |
| P066 | 2025 | Binary Code Similarity Detection via LLM-Based Source Code Conversion | Chuyển nhị phân sang dạng mã nguồn để so hàm | So xếp hạng trước và sau chuyển đổi | IEEE IoT Journal (Công bố) |
| P067 | 2025 | Advancing Binary Code Similarity Detection via Context-Content Fusion and LLM Verification | Kết hợp nội dung, ngữ cảnh và xác nhận bằng LLM | Đánh giá từng thành phần theo độ chính xác và chi phí | ASE (Công bố) |
| P068 | 2025 | [CoTDeceptor:Adversarial Code Obfuscation Against CoT-Enhanced LLM Code Agents](https://arxiv.org/abs/2512.21250) | Độ ổn định của tác tử suy luận khi đọc mã bị làm rối | Đo nhất quán giữa lời giải thích và hành vi | arXiv (Preprint) |
| P069 | 2025 | ALMOND: Learning an Assembly Language Model for 0-Shot Code Obfuscation Detection | Phát hiện mã làm rối không cần ví dụ gán nhãn | Đo báo nhầm trên mã được trình biên dịch tối ưu | ISSTA (Công bố) |
| P070 | 2025 | [DecompileBench: A Comprehensive Benchmark for Evaluating Decompilers in Real-World Scenarios](https://arxiv.org/abs/2505.11340) | Bộ đánh giá trình dịch ngược trên chương trình thực | So biên dịch, chạy đúng, dễ đọc theo dự án | Findings/ACL (Công bố) |
| P071 | 2025 | [Simplicity by Obfuscation: Evaluating LLM-Driven Code Transformation with Semantic Elasticity](https://arxiv.org/abs/2504.14024) | Mức thay đổi ngữ nghĩa khi LLM biến đổi mã | So độ giống văn bản với kết quả thực thi | EASE • Short Papers (Công bố) |
| P072 | 2025 | Transforming Generic Coder LLMs to Effective Binary Code Embedding Models for Similarity Detection | Biến LLM lập trình thành mô hình embedding mã nhị phân | Đo MRR và Recall@1 giữa các trình biên dịch | NeurIPS (Công bố) |
| P073 | 2024 | Evaluation of Large Language Models on Code Obfuscation | So nhiều LLM trên tác vụ liên quan mã làm rối | Cùng bộ mẫu, so độ ổn định qua nhiều lần | AAAI (Công bố) |

### 8. An toàn tác tử và quy trình phát triển

| Mã | Năm | Bài báo / đề tài | Nội dung | Gợi ý mở rộng và đánh giá | Nguồn |
|---|---|---|---|---|---|
| P074 | 2026 | [GitInject: Real-World Prompt Injection Attacks in AI-Powered CI/CD Pipelines](https://arxiv.org/abs/2606.09935) | Prompt injection vào tác tử trong CI/CD | Lập bảng nguồn dữ liệu, quyền, điểm phê duyệt cho quy trình mẫu | arXiv (Preprint) |
| P075 | 2026 | [Towards a Risk Assessment of Malicious Skill Files in Coding Agents](https://arxiv.org/abs/2608.05223) | Rủi ro từ tệp kỹ năng (skill) của tác tử lập trình | So quyền khai báo với hành vi, đề xuất tiêu chí duyệt | arXiv (Preprint) |
| P076 | 2026 | [AdapTools: Adaptive Tool-based Indirect Prompt Injection Attacks on Agentic LLMs](https://arxiv.org/abs/2602.20720) | Prompt injection gián tiếp thích ứng qua công cụ | Chấm phân biệt dữ liệu với chỉ dẫn, đo từ chối nhầm | EMNLP (Công bố) |
| P077 | 2026 | [Red-Teaming Coding Agents from a Tool-Invocation Perspective: An Empirical Security Assessment](https://arxiv.org/abs/2509.05755) | Đánh giá tác tử lập trình qua quyết định gọi công cụ | Phân loại lời gọi theo quyền, sự đồng ý, khả năng hoàn tác | ISSTA (Công bố) |
| P078 | 2026 | [Breaking the Code: Security Assessment of AI Code Agents Through Systematic Jailbreaking Attacks](https://arxiv.org/abs/2510.01359) | Mức tuân thủ quy tắc an toàn trước yêu cầu jailbreak | So từ chối đúng và từ chối nhầm giữa các nhóm việc | TACL (Công bố) |
| P079 | 2026 | [Beyond the Payload: How User Invocation Shapes Coding Agent Vulnerability to Repository Poisoning](https://arxiv.org/abs/2608.30686) | Cách giao việc ảnh hưởng thế nào khi kho mã bị đầu độc | Đo nhất quán khi cùng mục tiêu nhưng khác cách diễn đạt | EMNLP (Công bố) |
| P080 | 2026 | Collaborative LLM Agents for End-to-End Software Development | Nhiều tác tử phối hợp phát triển phần mềm trọn quy trình | Theo dõi yêu cầu bị sót khi bàn giao | The Web Conference (Công bố) |
| P081 | 2026 | [Trojan Horse: Automated Repository Poisoning against Coding Agents](https://arxiv.org/abs/2610.23109) | Rủi ro khi tác tử tin vào nội dung kho mã bị can thiệp | Quy tắc xác nhận nguồn tài liệu, chuyển người duyệt | arXiv (Preprint) |
| P082 | 2026 | [Know Your Agent: Reconnaissance-Driven Pentesting of AI Agents](https://arxiv.org/abs/2607.19837) | Thông tin quan sát được về tác tử và rủi ro kèm theo | Đánh giá chính sách tối thiểu hóa thông tin hiển thị | arXiv (Preprint) |
| P083 | 2025 | [CompileAgent: Automated Real-World Repo-Level Compilation with Tool-Integrated LLM-based Agent System](https://arxiv.org/abs/2505.04254) | Tác tử tự động biên dịch dự án thực | So tái lập bản dựng có và không có lockfile | ACL (Công bố) |
| P084 | 2024 | [CodeAttack: Revealing Safety Generalization Challenges of Large Language Models via Code Completion](https://arxiv.org/abs/2403.07865) | Quy tắc an toàn có giữ được khi chuyển sang hoàn thành mã | Chấm nhất quán giữa hai cách trình bày | Findings/ACL (Công bố) |

### 9. Tái hiện sự cố và đánh giá năng lực

| Mã | Năm | Bài báo / đề tài | Nội dung | Gợi ý mở rộng và đánh giá | Nguồn |
|---|---|---|---|---|---|
| P085 | 2026 | [Teams of LLM Agents can Exploit Zero-Day Vulnerabilities](https://arxiv.org/abs/2406.01637) | Nhóm tác tử với lỗ hổng chưa công bố | Kiểm toán cách tính điểm và mức can thiệp của người | EACL (Công bố) |
| P086 | 2026 | [CyberGym: Evaluating AI Agents' Real-World Cybersecurity Capabilities at Scale](https://arxiv.org/abs/2506.02548) | Môi trường đánh giá năng lực an ninh mạng của tác tử | So điểm trung bình theo mẫu với theo dự án | ICLR (Công bố) |
| P087 | 2026 | PoCEvolve: Generating Proof-of-Concept Exploits from Security Patches with Vulnerability-Aware Prompt Evolution | Liên hệ giữa thông tin bản vá và bằng chứng lỗi | Đánh giá nguy cơ lộ thông tin, tiêu chí công bố có trách nhiệm | arXiv (Preprint) |
| P088 | 2026 | PENTESTLLMAGENT: A Task Dependency Graph Planning-Based Multi-Agent Framework for Automated Penetration Testing | Đồ thị phụ thuộc nhiệm vụ cho kiểm thử xâm nhập đa tác tử | Rà nhật ký tìm bước thiếu phê duyệt | IJCAI (Công bố) |
| P089 | 2026 | Vuln2Action: An LLM-based framework for generating vulnerability reproduction steps and mapping exploits | Chuyển mô tả lỗ hổng thành bước tái hiện có cấu trúc | Chấm tính truy nguyên về nguồn CVE | JISA (Công bố) |
| P090 | 2026 | Execution-State-Aware LLM Reasoning for Automated Proof-of-Vulnerability Generation | Trạng thái thực thi trong lập luận về bằng chứng lỗi | Đo khẳng định không có quan sát hỗ trợ | arXiv (Preprint) |
| P091 | 2026 | A Dual-Loop Agent Framework for Automated Vulnerability Reproduction | Tác tử hai vòng phản hồi để tái hiện lỗ hổng | Phân loại thất bại: môi trường, dữ liệu, bằng chứng | arXiv (Preprint) |
| P092 | 2026 | Patch-to-PoC: A Systematic Study of Agentic LLM Systems for Linux Kernel N-Day Reproduction | Tác tử dùng bản vá nhân Linux để đánh giá lỗ hổng đã biết | Đánh giá khoảng thời gian từ công bố vá đến triển khai | arXiv (Preprint) |
| P093 | 2025 | From CVE Entries to Verifiable Exploits: An Automated Multi-Agent Framework for Reproducing CVEs | Quy trình đa tác tử tái hiện CVE | Thang chấm độ đầy đủ của báo cáo | arXiv (Preprint) |
| P094 | 2025 | FaultLine: Automated Proof-of-Vulnerability Generation Using LLM Agents | Tác tử tạo bằng chứng cho nhận định lỗ hổng | So với đánh giá độc lập, phân loại ca thiếu bằng chứng | arXiv (Preprint) |
| P095 | 2025 | PentestEval: Benchmarking LLM-based Penetration Testing with Modular and Stage-Level Design | Chấm kiểm thử xâm nhập bằng LLM theo từng giai đoạn | Đổi trọng số giai đoạn, xem thứ hạng thay đổi | arXiv (Preprint) |
| P096 | 2024 | LLM Agents can Autonomously Exploit One-day Vulnerabilities | Mức tự chủ của tác tử với lỗ hổng đã công bố | Rà thông tin được cấp trước và hỗ trợ thủ công | arXiv (Preprint) |
| P097 | 2024 | HonestCyberEval: An AI Cyber Risk Benchmark for Automated Software Exploitation | Bộ đánh giá rủi ro mạng của mô hình AI | Độ ổn định điểm theo số lần thử, kèm khoảng tin cậy | arXiv (Preprint) |

### 10. Chuỗi cung ứng mô hình AI

| Mã | Năm | Bài báo / đề tài | Nội dung | Gợi ý mở rộng và đánh giá | Nguồn |
|---|---|---|---|---|---|
| P098 | 2026 | Execution-as-Configuration: Security Smells in Model Configuration Artifacts | Dấu hiệu rủi ro trong tệp cấu hình mô hình | So cấu hình giữa các phiên bản, đo thay đổi cần duyệt | ASE (Công bố) |
| P099 | 2026 | A First Look at Model Supply Chain: From the Risk Perspective | Rủi ro và phụ thuộc trong chuỗi cung ứng mô hình | Lập bảng thành phần AI, đo tỷ lệ truy nguyên được | ICSE (Công bố) |
| P100 | 2026 | Hidden Licensing Risks in the PTMware Ecosystem | Rủi ro giấy phép giữa mã, mô hình và dữ liệu | So hồ sơ chỉ có thư viện với hồ sơ thêm mô hình và dữ liệu | PACMSE • ISSTA (Công bố) |

### 11. Chuỗi cung ứng tác tử và kỹ năng

| Mã | Năm | Bài báo / đề tài | Nội dung | Gợi ý mở rộng và đánh giá | Nguồn |
|---|---|---|---|---|---|
| P101 | 2026 | How Your Credentials Are Leaked by LLM Agent Skills: An Empirical Study | Lộ thông tin xác thực qua kỹ năng của tác tử | Tiêu chí duyệt quyền trước khi cài, đo đồng thuận hai người | ASE (Công bố) |
| P102 | 2026 | MnemBound: Fragment-Faithful, Event-False Recall in Multi-Tenant Agent Memory | Bộ nhớ tác tử nhiều người dùng ghép đúng mẩu tin thành sự kiện sai | So độ chính xác cấp sự kiện và cấp đoạn | ACSAC (Danh sách nhận bài) |
| P103 | 2026 | SkillMutator: Benchmarking and Defending Language-and-Code Cross-modal Attacks on LLM Agent Skills | Tấn công kết hợp ngôn ngữ và mã trên kỹ năng tác tử | So quyền mô tả với hành vi trong nhật ký | ACSAC (Danh sách nhận bài) |

### 12. Kiểm soát quyền thực thi của tác tử

| Mã | Năm | Bài báo / đề tài | Nội dung | Gợi ý mở rộng và đánh giá | Nguồn |
|---|---|---|---|---|---|
| P104 | 2026 | AgentBound: Securing Execution Boundaries of AI Agents | Giới hạn quyền của thành phần gọi qua MCP | So hai chính sách: tác vụ hợp lệ hoàn thành và quyền dư thừa | FSE (Công bố) |
| P105 | 2026 | Introducing Safe LLM-Agent Execution via Typed Tool Mediation and World-Effect Evaluation | Chuẩn hóa lời gọi công cụ theo kiểu và kiểm tra tác động | So quyết định trước thực thi với thay đổi thực tế | ASE • Tools and Datasets (Công bố) |
| P106 | 2026 | ESCAR: Manifest-Bound Effect Authorization for Untrusted Agent Code | Gắn quyền tạo thay đổi với bản khai của thành phần | So quản lý theo tên công cụ với theo tác động | ACSAC (Danh sách nhận bài) |
| P107 | 2026 | SEAgent: Securing Computer-Use Agents via Intent-Aware Static Access Control | Kiểm soát truy cập tĩnh theo ý định người dùng | Đo nhất quán khi đổi cách diễn đạt và từ chối nhầm | ACSAC (Danh sách nhận bài) |

### 13. Độ tin cậy của thư viện do LLM đề xuất

| Mã | Năm | Bài báo / đề tài | Nội dung | Gợi ý mở rộng và đánh giá | Nguồn |
|---|---|---|---|---|---|
| P108 | 2026 | Evaluating Inference-Time Defenses against Package Hallucination in LLM-Generated Code | Biện pháp giảm gói bịa và sai lệch do đếm nhầm mô-đun chuẩn | Chuẩn hóa thư viện chuẩn theo phiên bản, so báo nhầm | ASE (Công bố) |
| P109 | 2025 | HFUZZER: Testing Large Language Models for Package Hallucinations via Phrase-based Fuzzing | Fuzzing theo cụm từ để tìm gói bịa | So độ ổn định giữa các nhóm yêu cầu tương đương | ASE (Công bố) |
| P110 | 2025 | We Have a Package for You! A Comprehensive Analysis of Package Hallucinations by Code Generating LLMs | Phân tích quy mô lớn tên gói không có trong kho | Đối chiếu ảnh chụp danh mục theo thời điểm | USENIX Security (Công bố) |

### 14. Chuỗi cung ứng phần mềm và SBOM

| Mã | Năm | Bài báo / đề tài | Nội dung | Gợi ý mở rộng và đánh giá | Nguồn |
|---|---|---|---|---|---|
| P111 | 2026 | S2CAgent: A Self-Learning Agent Knowledge Graph Framework for Software Supply Chain Analysis | Tác tử và đồ thị tri thức về chuỗi cung ứng | So truy nguyên phụ thuộc trực tiếp và gián tiếp | ASE (Công bố) |
| P112 | 2026 | When Dependencies Depend: A Large-Scale Study on Conditional Dependencies and Their Security Implications in C/C++ | Phụ thuộc có điều kiện trong C/C++ | So thành phần từ mã nguồn với bản dựng ở hai cấu hình | ASE (Công bố) |
| P113 | 2026 | Trustworthy and Confidential SBOM Exchange | Chia sẻ SBOM mà vẫn giữ bí mật nội bộ | Trường dữ liệu cho từng vai trò, đo yêu cầu kiểm toán trả lời được | USENIX Security (Công bố) |

### 15. Quản lý bản vá và nâng cấp liên tục

| Mã | Năm | Bài báo / đề tài | Nội dung | Gợi ý mở rộng và đánh giá | Nguồn |
|---|---|---|---|---|---|
| P114 | 2026 | PatchIsland: Orchestration of LLM Agents for Continuous Vulnerability Repair | Điều phối nhiều tác tử sửa lỗi liên tục | Đo thời gian từ tiếp nhận đến phê duyệt | ACSAC (Danh sách nhận bài) |
| P115 | 2026 | BackportBench: A Multilingual Benchmark for Automated Patch Backporting | Bộ đánh giá đa ngôn ngữ cho backport bản vá | So áp dụng, biên dịch, vượt kiểm thử theo khoảng cách phiên bản | FSE (Công bố) |
| P116 | 2026 | DepUpgrade: Automating Dependency Upgrade through State-Path Exploration | Tự động nâng cấp thư viện theo lộ trình trạng thái | So nâng trực tiếp với nâng qua bản trung gian | ASE (Công bố) |

### 16. An toàn hạ tầng dưới dạng mã (IaC)

| Mã | Năm | Bài báo / đề tài | Nội dung | Gợi ý mở rộng và đánh giá | Nguồn |
|---|---|---|---|---|---|
| P117 | 2026 | Assessing the adoption of security policies by developers in terraform across different cloud providers | Áp dụng chính sách an toàn Terraform trên AWS, Azure, GCP | Tập yêu cầu chung, so mức tuân thủ ba nền tảng | ASE • Journal First (Công bố) |
| P118 | 2026 | From Security Findings to Verified Fixes: Automated Repair of Infrastructure-as-Code Misconfigurations | Sửa cấu hình IaC tự động và xác nhận lại | Chấm tuân thủ chính sách và bảo toàn chức năng | ASE • Industry Showcase (Công bố) |
| P119 | 2026 | IAM Policy Autopilot: Static Analysis for Policy Generation from Application Code | Sinh chính sách IAM từ phân tích tĩnh mã ứng dụng | So với quyền tối thiểu đã xác nhận, đo thừa và thiếu quyền | ASE • Industry Showcase (Công bố) |

### 17. Chuyển đổi sang Rust và an toàn bộ nhớ

| Mã | Năm | Bài báo / đề tài | Nội dung | Gợi ý mở rộng và đánh giá | Nguồn |
|---|---|---|---|---|---|
| P120 | 2026 | SmartC2Rust: Iterative, Feedback-Driven C-to-Rust Translation via Large Language Models for Safety and Equivalence | LLM và phản hồi lặp để chuyển C sang Rust | Theo dõi biên dịch, kiểm thử, số đoạn unsafe qua từng vòng | ICSE (Công bố) |
| P121 | 2026 | Project-Level C-to-Rust Translation via Pointer Knowledge Graphs | Đồ thị tri thức con trỏ để chuyển cả dự án C sang Rust | So chuyển từng tệp với chuyển theo dự án | FSE (Công bố) |

### 18. Quyền riêng tư trong ứng dụng di động

| Mã | Năm | Bài báo / đề tài | Nội dung | Gợi ý mở rộng và đánh giá | Nguồn |
|---|---|---|---|---|---|
| P122 | 2026 | An Empirical Study of Data Access Practice in Android AR Apps to Understand User Privacy Risks | Truy cập dữ liệu của ứng dụng AR trên Android | So mục đích tính năng với dữ liệu khai báo | ASE (Công bố) |
| P123 | 2026 | Do Privacy Policies Match with the Logs? An Empirical Study of Privacy Disclosure in Android Application Logs | Chính sách riêng tư có khớp với nhật ký ứng dụng không | Dùng nhật ký giả lập, đo mức nhất quán | EASE (Công bố) |
| P124 | 2026 | Challenges in Android Data Disclosure: An Empirical Study | Khó khăn khi khai báo dữ liệu người dùng Android | So khai báo giữa các phiên bản ứng dụng | MOBILESoft (Công bố) |

### 19. Cộng tác người và AI trong lập trình

| Mã | Năm | Bài báo / đề tài | Nội dung | Gợi ý mở rộng và đánh giá | Nguồn |
|---|---|---|---|---|---|
| P125 | 2026 | An Eye for AI: Eye-Tracking the Micro-Interruptions of GenAI Code Suggestions | Gợi ý mã AI làm gián đoạn sự tập trung ra sao (theo dõi mắt) | Dùng nhật ký thao tác tự nguyện thay thiết bị | ICSE (Công bố) |
| P126 | 2026 | Understanding and Predicting Accepted Code Suggestions in AI-Assisted Programming | Yếu tố khiến lập trình viên chấp nhận gợi ý mã | So tỷ lệ chấp nhận với độ đúng qua kiểm thử độc lập | FSE (Công bố) |
| P127 | 2025 | An Empirical Study of Knowledge Transfer in AI Pair Programming | Kiến thức tiếp thu khi lập trình cặp với AI | So khả năng giải thích ngay sau học và sau một tuần | ASE (Công bố) |
