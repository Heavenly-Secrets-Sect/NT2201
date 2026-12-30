# 09 – Quyền riêng tư ứng dụng di động

[← Tổng quan các hướng](../README.md)

**Câu hỏi trung tâm:** App có làm đúng những gì đã khai báo và đúng luật không?

## Bài báo

Sắp theo thời điểm đăng arXiv lần đầu.

| Đăng | Bài báo | Nơi công bố | Nội dung chính |
|---|---|---|---|
| 2022-02 | Md Rashedur Rahman và cs., [Intent-Aware Permission Architecture: A Model for Rethinking Informed Consent for Android Apps](https://arxiv.org/abs/2202.06995) | Proceedings of the 8th International Conference on Information Systems Security and Privacy, 2022 ([DOI](https://doi.org/10.5220/0010882900003120)) | Đề xuất mô hình quyền truy cập theo mục đích để xem xét lại việc đồng ý có hiểu biết trong ứng dụng Android. |
| 2022-08 | Abhishek Tiwari và cs., [Our fingerprints don't fade from the Apps we touch: Fingerprinting the Android WebView](https://arxiv.org/abs/2208.01968) | Preprint | Nghiên cứu theo dõi và định danh người dùng qua dấu vân tay trong Android WebView. |
| 2022-08 | Faysal Hossain Shezan và cs., [NL2GDPR: Automatically Develop GDPR Compliant Android Application Features from Natural Language](https://arxiv.org/abs/2208.13361) | 2022 IEEE Conference on Communications and Network Security (CNS) ([DOI](https://doi.org/10.1109/cns56114.2022.10273858)) | Tự động phát triển tính năng ứng dụng Android tuân thủ GDPR từ mô tả ngôn ngữ tự nhiên. |
| 2022-12 | Kaifa Zhao và cs., [A Fine-grained Chinese Software Privacy Policy Dataset for Sequence Labeling and Regulation Compliant Identification](https://arxiv.org/abs/2212.04357) | Proceedings of the 2022 Conference on Empirical Methods in Natural Language Processing ([DOI](https://doi.org/10.18653/v1/2022.emnlp-main.700)) | Bộ dữ liệu chính sách quyền riêng tư phần mềm tiếng Trung, phục vụ gán nhãn và kiểm tra tuân thủ quy định. |
| 2023-01 | Kaifa Zhao và cs., [Demystifying Privacy Policy of Third-Party Libraries in Mobile Apps](https://arxiv.org/abs/2301.12348) | 2023 IEEE/ACM 45th International Conference on Software Engineering (ICSE) ([DOI](https://doi.org/10.1109/icse48619.2023.00137)) | Đối chiếu chính sách riêng tư và hành vi của thư viện bên thứ ba. |
| 2023-03 | Feiyang Tang & Bjarte M. Østvold, [Analytics for "interaction with the service": Surreptitious Collection of User Interaction Data](https://arxiv.org/abs/2303.06927) | Preprint | Nghiên cứu việc thu thập dữ liệu tương tác người dùng qua SDK phân tích, thường không được công bố rõ. |
| 2023-03 | Rishabh Khandelwal và cs., [The Overview of Privacy Labels and their Compatibility with Privacy Policies](https://arxiv.org/abs/2303.08213) | Preprint | Tổng quan nhãn quyền riêng tư và mức độ tương thích với chính sách quyền riêng tư. |
| 2023-03 | Mugdha Khedkar, [Static Analysis for Android GDPR Compliance Assurance](https://arxiv.org/abs/2303.09606) | 2023 IEEE/ACM 45th International Conference on Software Engineering: Companion Proceedings (ICSE-Companion) ([DOI](https://doi.org/10.1109/icse-companion58688.2023.00054)) | Đề cương luận án: phân tích tĩnh hỗ trợ tuân thủ GDPR. |
| 2023-04 | Nikita Samarin và cs., [Lessons in VCR Repair: Compliance of Android App Developers with the California Consumer Privacy Act (CCPA)](https://arxiv.org/abs/2304.00944) | Proceedings on Privacy Enhancing Technologies, 2023 ([DOI](https://doi.org/10.56553/popets-2023-0072)) | Đánh giá mức tuân thủ CCPA của nhà phát triển ứng dụng Android. |
| 2023-05 | Shidong Pan và cs., [Is It a Trap? A Large-scale Empirical Study And Comprehensive Assessment of Online Automated Privacy Policy Generators for Mobile Apps](https://arxiv.org/abs/2305.03271) | Preprint | Đánh giá quy mô và độ chính xác của các công cụ tạo chính sách quyền riêng tư tự động. |
| 2023-06 | Rishabh Khandelwal và cs., [Unpacking Privacy Labels: A Measurement and Developer Perspective on Google's Data Safety Section](https://arxiv.org/abs/2306.08111) | Preprint | Đo lường và phân tích phần Data Safety của Google Play, trực tiếp liên quan đến chủ đề quyền riêng tư di động. |
| 2023-06 | Feiyang Tang & Bjarte M. Østvold, [Transparency in App Analytics: Analyzing the Collection of User Interaction Data](https://arxiv.org/abs/2306.11447) | 2023 20th Annual International Conference on Privacy, Security and Trust (PST) ([DOI](https://doi.org/10.1109/pst58708.2023.10320181)) | Phân tích tính minh bạch của việc thu thập dữ liệu tương tác người dùng trong SDK phân tích ứng dụng. |
| 2023-12 | Yanzi Lin và cs., [Data Safety vs. App Privacy: Comparing the Usability of Android and iOS Privacy Labels](https://arxiv.org/abs/2312.03918) | Proceedings on Privacy Enhancing Technologies, 2024 ([DOI](https://doi.org/10.56553/popets-2024-0047)) | So sánh khả năng sử dụng của nhãn quyền riêng tư trên Android (Data Safety) và iOS. |
| 2024-07 | Sebastian Zimmeck và cs., [Exercising the CCPA Opt-out Right on Android: Legally Mandated but Practically Challenging](https://arxiv.org/abs/2407.14938) | Proceedings on Privacy Enhancing Technologies, 2026 ([DOI](https://doi.org/10.56553/popets-2026-0065)) | Thực thi quyền từ chối theo CCPA: chỉ 48/100 app có thiết lập tương ứng. |
| 2024-09 | Mugdha Khedkar và cs., [Do Android App Developers Accurately Report Collection of Privacy-Related Data?](https://arxiv.org/abs/2409.04167) | Proceedings of the 39th IEEE/ACM International Conference on Automated Software Engineering Workshops, 2024 ([DOI](https://doi.org/10.1145/3691621.3694949)) | So khai báo Data Safety với code thật: 70 app xem thủ công, 20 app dùng công cụ. |
| 2024-09 | Mark Huasong Meng và cs., [Assessing Privacy Compliance of Android Third-Party SDKs](https://arxiv.org/abs/2409.10411) | IEEE Transactions on Software Engineering, 2026 ([DOI](https://doi.org/10.1109/tse.2026.3676979)) | 158 SDK: 338 trường hợp gửi dữ liệu riêng tư; trên 30% không có chính sách riêng tư. |
| 2026-01 | Mugdha Khedkar và cs., [Challenges in Android Data Disclosure: An Empirical Study](https://arxiv.org/abs/2601.20459) | Proceedings of the IEEE/ACM 13th International Conference on Mobile Software Engineering and Systems, 2026 ([DOI](https://doi.org/10.1145/3795077.3795118)) | Khảo sát 41 lập trình viên và 172 thảo luận về khó khăn khi khai Data Safety. |
| 2026-02 | Zhiyuan Chen và cs., [Is Your Private Information Logged? An Empirical Study on Android App Logs](https://arxiv.org/abs/2602.07893) | Preprint | Rò rỉ dữ liệu riêng tư trong log của app Android; chủ yếu do lập trình viên không nhận ra. |
| 2026-07 | Mst Eshita Khatun và cs., [Disclosure Divergence: Measuring Privacy Policy and Data Safety Misalignment at Scale](https://arxiv.org/abs/2607.14442) | Proceedings on Privacy Enhancing Technologies, 2026 ([DOI](https://doi.org/10.56553/popets-2026-0117)) | 6.051 app: chính sách riêng tư và nhãn Data Safety lệch nhau, nhất là phần chia sẻ. **Đối thủ gần nhất của đề xuất C.** |

**Ngoài arXiv:** Nguyen, Cam, Van Nguyen, *"XLMR4MD: New Vietnamese dataset and framework for detecting the consistency of description and permission in Android applications using large language models"*, **Computers & Security** 140, 103814, 2024 ([DOI](https://doi.org/10.1016/j.cose.2024.103814)). Bộ dữ liệu tiếng Việt so mô tả app với quyền được yêu cầu: tiền đề trực tiếp cho đề xuất C. Bài này không có trong `papers.json`.

## Tình hình

- Nghiên cứu tập trung vào GDPR và CCPA.
- Khai báo Data Safety thường không khớp với code hoặc với chính sách riêng tư.

## Câu hỏi còn mở (giả thuyết)

- App phổ biến tại Việt Nam so với yêu cầu của Luật BVDLCN 91/2025/QH15 (xem **đề xuất C**).
- Công cụ trích xuất từ chính sách riêng tư **tiếng Việt** đáng tin đến đâu?

## Rủi ro

Cần người hiểu luật để chuyển điều luật thành tiêu chí đo. Cẩn trọng khi nêu tên app vi phạm.
