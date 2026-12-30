# 02 – Chuỗi cung ứng phần mềm (gói độc hại, SBOM)

[← Tổng quan các hướng](../README.md)

**Câu hỏi trung tâm:** Dữ liệu SBOM và công cụ phát hiện gói độc hại đáng tin đến đâu khi dùng thật?

## Bài báo

Sắp theo thời điểm đăng arXiv lần đầu.

| Đăng | Bài báo | Nơi công bố | Nội dung chính |
|---|---|---|---|
| 2022-02 | Adriana Sejfia & Max Schäfer, [Practical Automated Detection of Malicious npm Packages](https://arxiv.org/abs/2202.13953) | Proceedings of the 44th International Conference on Software Engineering, 2022 ([DOI](https://doi.org/10.1145/3510003.3510104)) | **Amalfi**: phát hiện gói npm độc hại bằng classifier, tái tạo gói từ mã nguồn và phát hiện bản sao. |
| 2022-04 | Piergiorgio Ladisa và cs., [Taxonomy of Attacks on Open-Source Software Supply Chains](https://arxiv.org/abs/2204.04008) | 2023 IEEE Symposium on Security and Privacy (SP) ([DOI](https://doi.org/10.1109/sp46215.2023.10179304)) | Taxonomy dạng attack tree: 107 vector tấn công, 94 sự cố thật, 33 biện pháp; khảo sát 17 chuyên gia và 134 lập trình viên. |
| 2022-06 | Nasif Imtiaz & Laurie Williams, [Are your dependencies code reviewed?: Measuring code review coverage in dependency updates](https://arxiv.org/abs/2206.09422) | IEEE Transactions on Software Engineering, 2023 ([DOI](https://doi.org/10.1109/tse.2023.3319509)) | Đo mức độ rà soát mã (code review) của các cập nhật phụ thuộc, cho thấy mã độc có thể lọt vào qua dependency. |
| 2022-06 | Ludovic Courtès, [Building a Secure Software Supply Chain with GNU Guix](https://arxiv.org/abs/2206.14606) | The Art, Science, and Engineering of Programming, 2022 ([DOI](https://doi.org/10.22152/programming-journal.org/2023/7/1)) | Trình bày cách xây dựng chuỗi cung ứng phần mềm an toàn hơn trên hệ sinh thái GNU Guix (reproducible build, xác minh nguồn gốc). |
| 2022-09 | Duc-Ly Vu và cs., [A Benchmark Comparison of Python Malware Detection Approaches](https://arxiv.org/abs/2209.13288) | Preprint | So sánh các phương pháp phát hiện mã độc Python cho kho gói như PyPI, theo mục tiêu bảo mật của người quản trị kho. |
| 2022-10 | Piergiorgio Ladisa và cs., [Towards the Detection of Malicious Java Packages](https://arxiv.org/abs/2210.03998) | Proceedings of the 2022 ACM Workshop on Software Supply Chain Offensive Research and Ecosystem Defenses ([DOI](https://doi.org/10.1145/3560835.3564548)) | Đề xuất hướng phát hiện gói Java độc hại trong chuỗi cung ứng mã nguồn mở. |
| 2022-10 | Marcela S. Melara, [Software Supply Chain Attribute Integrity (SCAI)](https://arxiv.org/abs/2210.05813) | Preprint | Đặc tả SCAI ghi nhận thông tin toàn vẹn thuộc tính của artifact trong chuỗi cung ứng phần mềm. |
| 2023-01 | Boming Xia và cs., [An Empirical Study on Software Bill of Materials: Where We Stand and the Road Ahead](https://arxiv.org/abs/2301.05362) | 2023 IEEE/ACM 45th International Conference on Software Engineering (ICSE) ([DOI](https://doi.org/10.1109/icse48619.2023.00219)) | Phỏng vấn 17 người, khảo sát 65 người về thực trạng áp dụng SBOM. |
| 2023-03 | Musard Balliu và cs., [Challenges of Producing Software Bill Of Materials for Java](https://arxiv.org/abs/2303.11102) | IEEE Security & Privacy, 2023 ([DOI](https://doi.org/10.1109/msec.2023.3302956)) | Đánh giá độ chính xác của 6 công cụ tạo SBOM cho các dự án Java phức tạp, nêu các thách thức chính. |
| 2023-04 | Piergiorgio Ladisa và cs., [Journey to the Center of Software Supply Chain Attacks](https://arxiv.org/abs/2304.05200) | IEEE Security & Privacy, 2023 ([DOI](https://doi.org/10.1109/msec.2023.3302066)) | Đưa ra taxonomy các kiểu tấn công chuỗi cung ứng mã nguồn mở, kèm danh sách biện pháp giảm thiểu và công cụ Risk Explorer. |
| 2023-04 | Tingting Bi và cs., [On the Way to SBOMs: Investigating Design Issues and Solutions in Practice](https://arxiv.org/abs/2304.13261) | ACM Transactions on Software Engineering and Methodology, 2024 ([DOI](https://doi.org/10.1145/3654442)) | Nghiên cứu thực tế các vấn đề thiết kế và giải pháp khi áp dụng SBOM để tăng cường bảo mật chuỗi cung ứng. |
| 2023-05 | Betul Gokkaya và cs., [Software supply chain: review of attacks, risk assessment strategies and security controls](https://arxiv.org/abs/2305.14157) | Preprint | Tổng quan các loại tấn công chuỗi cung ứng phần mềm, phương pháp đánh giá rủi ro và biện pháp kiểm soát. |
| 2023-05 | Marc Ohm và cs., [You Can Run But You Can't Hide: Runtime Protection Against Malicious Package Updates For Node.js](https://arxiv.org/abs/2305.19760) | Preprint | Đề xuất bảo vệ lúc chạy (runtime) chống lại cập nhật gói Node.js độc hại. |
| 2023-07 | Piergiorgio Ladisa và cs., [The Hitchhiker's Guide to Malicious Third-Party Dependencies](https://arxiv.org/abs/2307.09087) | Proceedings of the 2023 Workshop on Software Supply Chain Offensive Research and Ecosystem Defenses ([DOI](https://doi.org/10.1145/3605770.3625212)) | Khảo sát các phụ thuộc bên thứ ba độc hại trong npm và PyPI (workshop về nghiên cứu tấn công chuỗi cung ứng). |
| 2023-08 | Tanmay Singla và cs., [An Empirical Study on Using Large Language Models to Analyze Software Supply Chain Security Failures](https://arxiv.org/abs/2308.04898) | Proceedings of the 2023 Workshop on Software Supply Chain Offensive Research and Ecosystem Defenses ([DOI](https://doi.org/10.1145/3605770.3625214)) | Đánh giá khả năng dùng LLM để phân tích các sự cố bảo mật chuỗi cung ứng như SolarWinds, ShadowHammer. |
| 2023-09 | Junan Zhang và cs., [Killing Two Birds with One Stone: Malicious Package Detection in NPM and PyPI using a Single Model of Malicious Behavior Sequence](https://arxiv.org/abs/2309.02637) | ACM Transactions on Software Engineering and Methodology, 2025 ([DOI](https://doi.org/10.1145/3705304)) | **Cerebro**: một mô hình chuỗi hành vi dùng chung cho npm và PyPI. |
| 2023-09 | Wenbo Guo và cs., [An Empirical Study of Malicious Code In PyPI Ecosystem](https://arxiv.org/abs/2309.11021) | 2023 38th IEEE/ACM International Conference on Automated Software Engineering (ASE) ([DOI](https://doi.org/10.1109/ase56229.2023.00135)) | 4.669 file gói độc hại trên PyPI; hơn 50% có nhiều hành vi độc hại. |
| 2023-09 | Trevor Stalnaker và cs., [BOMs Away! Inside the Minds of Stakeholders: A Comprehensive Study of Bills of Materials for Software Systems](https://arxiv.org/abs/2309.12206) | Proceedings of the IEEE/ACM 46th International Conference on Software Engineering, 2024 ([DOI](https://doi.org/10.1145/3597503.3623347)) | Nghiên cứu quan điểm của các bên liên quan về SBOM, phục vụ quản lý phụ thuộc, lỗ hổng và chuỗi cung ứng. |
| 2023-10 | Nguyen Khoi Tran và cs., [An Empirically Grounded Reference Architecture for Software Supply Chain Metadata Management](https://arxiv.org/abs/2310.06300) | Proceedings of the 28th International Conference on Evaluation and Assessment in Software Engineering, 2024 ([DOI](https://doi.org/10.1145/3661167.3661212)) | Đề xuất kiến trúc tham chiếu quản lý metadata chuỗi cung ứng phần mềm để phát hiện rủi ro và xác định tài sản bị xâm nhập. |
| 2023-10 | Piergiorgio Ladisa và cs., [On the Feasibility of Cross-Language Detection of Malicious Packages in npm and PyPI](https://arxiv.org/abs/2310.09571) | Annual Computer Security Applications Conference, 2023 ([DOI](https://doi.org/10.1145/3627106.3627138)) | Đặc trưng độc lập ngôn ngữ để phát hiện chéo npm và PyPI. |
| 2023-10 | Nicholas Boucher & Ross Anderson, [Automatic Bill of Materials](https://arxiv.org/abs/2310.09742) | Preprint | Đề xuất ABOM, nhúng metadata phụ thuộc vào binary lúc biên dịch để xác định thành phần upstream. |
| 2023-10 | Paschal C. Amusuo và cs., [ZTD$_{JAVA}$: Mitigating Software Supply Chain Vulnerabilities via Zero-Trust Dependencies](https://arxiv.org/abs/2310.14117) | 2025 IEEE/ACM 47th International Conference on Software Engineering (ICSE) ([DOI](https://doi.org/10.1109/icse55347.2025.00148)) | Đề xuất kiến trúc zero-trust cho phụ thuộc Java nhằm giảm rủi ro chuỗi cung ứng kiểu Log4j. |
| 2023-11 | Luıs Soeiro và cs., [Assessing the Threat Level of Software Supply Chains with the Log Model](https://arxiv.org/abs/2311.11725) | 2023 IEEE International Conference on Big Data (BigData) ([DOI](https://doi.org/10.1109/bigdata59044.2023.10386091)) | Đánh giá mức độ đe dọa của chuỗi cung ứng FOSS bằng mô hình log, theo hướng threat intelligence. |
| 2025-02 | Hao He và cs., [Pinning Is Futile: You Need More Than Local Dependency Versioning to Defend against Supply Chain Attacks](https://arxiv.org/abs/2502.06662) | Proceedings of the ACM on Software Engineering, 2025 ([DOI](https://doi.org/10.1145/3715728)) | Mô phỏng npm: ghim phiên bản dependency trực tiếp có thể **làm tăng** rủi ro nhận bản cập nhật độc hại ở đồ thị lớn. |
| 2025-11 | Li Zhou và cs., [A Reality Check on SBOM-based Vulnerability Management: An Empirical Study and A Path Forward](https://arxiv.org/abs/2511.20313) | Proceedings of the Sixteenth ACM Conference on Data and Application Security and Privacy, 2026 ([DOI](https://doi.org/10.1145/3800506.3803490)) | 2.414 repo: scanner dựa trên SBOM có 92,0% false positive trong case study; phân tích lời gọi hàm loại được 61,9% số cảnh báo sai. |
| 2025-12 | Biagio Montaruli và cs., [One Detector Fits All: Robust and Adaptive Detection of Malicious Packages from PyPI to Enterprises](https://arxiv.org/abs/2512.04338) | 2025 IEEE Annual Computer Security Applications Conference (ACSAC) ([DOI](https://doi.org/10.1109/acsac67867.2025.00053)) | Huấn luyện đối kháng chống obfuscation; thử trên 122.398 gói PyPI trong 80 ngày. |
| 2026-01 | Chengjie Wang và cs., [A Large Scale Empirical Analysis on the Adherence Gap between Standards and Tools in SBOM](https://arxiv.org/abs/2601.05622) | ACM Transactions on Software Engineering and Methodology, 2026 ([DOI](https://doi.org/10.1145/3788692)) | 55.444 SBOM từ 6 công cụ: nhất quán giữa các công cụ khi nhận diện gói chỉ 7,84–12,77% tuỳ ngôn ngữ. |
| 2026-07 | Artur Zięba-Kozarzewski, [No Edges, No Verdict: A Large-Scale Empirical Study of Declared Dependency Graphs in 78K SBOMs in the Wild](https://arxiv.org/abs/2607.22140) | Preprint | 78.612 SBOM: 52,9% thiếu trường quan hệ dependency, nên "không có đường đi" không đồng nghĩa "không reachable". |

## Tình hình

- Phát hiện gói độc hại đã có nhiều công cụ; vấn đề còn lại là độ bền trước obfuscation và false positive.
- SBOM có chất lượng thấp và không nhất quán, kéo theo kết quả quét lỗ hổng sai.

## Câu hỏi còn mở (giả thuyết)

- Sai sót của SBOM lan sang quyết định vá lỗi như thế nào? (nối với hướng 08, xem đề xuất B)
- Các công cụ phát hiện gói độc hại còn hiệu quả ra sao trên gói xuất hiện sau thời điểm huấn luyện?

## Rủi ro

Phát hiện gói độc hại bằng ML/LLM đã đông. Phần chất lượng SBOM còn chỗ hơn.
