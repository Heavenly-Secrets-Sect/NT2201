# 10 – Fuzzing dùng LLM

[← Tổng quan các hướng](../README.md)

**Câu hỏi trung tâm:** LLM giúp fuzzer sinh input và harness tốt hơn ở đâu?

## Bài báo

Sắp theo thời điểm đăng arXiv lần đầu.

| Đăng | Bài báo | Nơi công bố | Nội dung chính |
|---|---|---|---|
| 2022-12 | Yinlin Deng và cs., [Large Language Models are Zero-Shot Fuzzers: Fuzzing Deep-Learning Libraries via Large Language Models](https://arxiv.org/abs/2212.14834) | Proceedings of the 32nd ACM SIGSOFT International Symposium on Software Testing and Analysis, 2023 ([DOI](https://doi.org/10.1145/3597926.3598067)) | **TitanFuzz**: LLM sinh trực tiếp chương trình fuzz thư viện deep learning. |
| 2023-06 | Jie Hu và cs., [Augmenting Greybox Fuzzing with Generative AI](https://arxiv.org/abs/2306.06782) | Preprint | Tăng cường greybox fuzzing bằng mô hình sinh để tạo đầu vào đa dạng hơn. |
| 2023-07 | Cen Zhang và cs., [How Effective Are They? Exploring Large Language Model Based Fuzz Driver Generation](https://arxiv.org/abs/2307.12469) | Proceedings of the 33rd ACM SIGSOFT International Symposium on Software Testing and Analysis, 2024 ([DOI](https://doi.org/10.1145/3650212.3680355)) | Đánh giá 736.430 fuzz driver do LLM sinh, 30 dự án C, chi phí trên 8.000 USD. |
| 2023-08 | Chunqiu Steven Xia và cs., [Fuzz4All: Universal Fuzzing with Large Language Models](https://arxiv.org/abs/2308.04748) | Proceedings of the IEEE/ACM 46th International Conference on Software Engineering, 2024 ([DOI](https://doi.org/10.1145/3597503.3639121)) | **Fuzz4All**: fuzzing đa ngôn ngữ bằng LLM. |
| 2023-09 | Dongyu Yao và cs., [FuzzLLM: A Novel and Universal Fuzzing Framework for Proactively Discovering Jailbreak Vulnerabilities in Large Language Models](https://arxiv.org/abs/2309.05274) | ICASSP 2024 - 2024 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP) ([DOI](https://doi.org/10.1109/icassp48485.2024.10448041)) | Framework fuzzing tìm lỗ hổng jailbreak của LLM (FuzzLLM). |
| 2023-09 | Jiahao Yu và cs., [GPTFUZZER: Red Teaming Large Language Models with Auto-Generated Jailbreak Prompts](https://arxiv.org/abs/2309.10253) | Preprint | Red teaming LLM bằng fuzzing prompt jailbreak tự sinh (GPTFuzzer). |
| 2024-04 | Yu Jiang và cs., [When Fuzzing Meets LLMs: Challenges and Opportunities](https://arxiv.org/abs/2404.16297) | Companion Proceedings of the 32nd ACM International Conference on the Foundations of Software Engineering, 2024 ([DOI](https://doi.org/10.1145/3663529.3663784)) | Nêu 5 thách thức chính của fuzzing dùng LLM. |
| 2024-05 | Moritz Schloegel và cs., [SoK: Prudent Evaluation Practices for Fuzzing](https://arxiv.org/abs/2405.10220) | 2024 IEEE Symposium on Security and Privacy (SP) ([DOI](https://doi.org/10.1109/sp54263.2024.00137)) | SoK về đánh giá fuzzing đúng cách. **Bắt buộc đọc trước khi thiết kế thực nghiệm fuzzing.** |
| 2025-06 | Georgios Androutsopoulos & Antonio Bianchi, [deepSURF: Detecting Memory Safety Vulnerabilities in Rust Through Fuzzing LLM-Augmented Harnesses](https://arxiv.org/abs/2506.15648) | 2026 IEEE Symposium on Security and Privacy (SP) ([DOI](https://doi.org/10.1109/sp63933.2026.00060)) | **deepSURF**: LLM tạo harness fuzz unsafe Rust; tìm lại 30 lỗi, thêm 12 lỗi mới trên 63 crate. |
| 2026-12 | Hanyu Wang và cs., [Hopper++: LLM-driven Hybrid Library Fuzzing](https://arxiv.org/abs/2612.26650) | Preprint | **Hopper++**: kết hợp fuzzing theo coverage và LLM; branch coverage tăng 81,59% so với Hopper. |

## Tình hình

- Hai nhánh chính: LLM sinh input (TitanFuzz, Fuzz4All) và LLM sinh harness (2307.12469, deepSURF, Hopper++).
- SoK 2405.10220 đặt chuẩn đánh giá khắt khe.

## Câu hỏi còn mở (giả thuyết)

- So sánh công bằng khi tính cả chi phí LLM: cùng ngân sách tiền thì LLM có hơn thêm giờ CPU không?
- Fuzz thư viện hoặc giao thức ít được chú ý, có tìm được lỗi thật.

## Rủi ro

Tốn tài nguyên tính toán và cần kỹ năng hệ thống. Người phản biện yêu cầu thống kê chặt.
