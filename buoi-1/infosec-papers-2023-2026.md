# Tổng hợp bài báo nghiên cứu An toàn thông tin (2023 – 2026)

> Môn: An toàn ứng dụng và hệ thống – NT2201.26.2.CH.01
> Ngày tổng hợp: 23/12/2026
> Phạm vi: các bài báo đã được công bố tại hội nghị và tạp chí khoa học uy tín trong lĩnh vực An toàn thông tin.

## 1. Phương pháp tổng hợp

- **Hội nghị chính (Big-4, CORE A\*)**: IEEE S&P (Oakland), USENIX Security, ACM CCS, NDSS.
- **Hội nghị liên quan**: IEEE EuroS&P, ICSE, ISSTA, NeurIPS (mảng AI security).
- **Tạp chí**: IEEE TIFS, IEEE TDSC, Elsevier Computers & Security.
- Ưu tiên các bài đạt **Distinguished/Best Paper Award** (tiêu chí chất lượng khách quan), bổ sung các bài có ảnh hưởng lớn theo chủ đề.
- Cột **"Nguồn xác minh"** ghi link trang chính thức hoặc trang tin của trường/viện công bố giải thưởng. Danh sách giải thưởng **không đầy đủ**: chỉ ghi những bài đã xác minh được; xem danh sách đầy đủ tại trang chính thức của từng hội nghị.

---

## 2. Bài báo theo hội nghị và năm

### 2.1. IEEE Symposium on Security and Privacy (S&P)

| Năm | Bài báo | Chủ đề | Ghi chú | Nguồn xác minh |
|---|---|---|---|---|
| 2023 | MEGA: Malleable Encryption Goes Awry | Mật mã ứng dụng, lưu trữ đám mây | Distinguished Paper | [SP2023 Awards](https://sp2023.ieee-security.org/program-awards.html) |
| 2023 | Practically-exploitable Cryptographic Vulnerabilities in Matrix | Bảo mật giao thức nhắn tin E2EE | Distinguished Paper | [SP2023 Awards](https://sp2023.ieee-security.org/program-awards.html) |
| 2023 | Weak Fiat-Shamir Attacks on Modern Proof Systems | Zero-knowledge proof | Distinguished Paper; phát hiện 36 lỗi trong 12 hệ thống | [UMich](https://cse.engin.umich.edu/stories/paul-grubbs-and-coauthors-win-ieee-sp-distinguished-paper-award-for-research-on-security-risks-in-modern-zero-knowledge-proof-systems/) |
| 2023 | Typing High-Speed Cryptography against Spectre v1 | Side-channel, mật mã | Distinguished Paper | [SP2023 Awards](https://sp2023.ieee-security.org/program-awards.html) |
| 2023 | It's (DOM) Clobbering Time: Attack Techniques, Prevalence, and Defenses | Bảo mật Web | Distinguished Paper | [SP2023 Awards](https://sp2023.ieee-security.org/program-awards.html) |
| 2023 | Space Odyssey: An Experimental Software Security Analysis of Satellites | Bảo mật firmware vệ tinh | Distinguished Paper | [RUB CASA](https://casa.rub.de/en/news/casa/news/three-distinguished-paper-awards-at-the-ieee-sp-23) |
| 2024 | SoK: Prudent Evaluation Practices for Fuzzing | Fuzzing, phương pháp đánh giá | Distinguished Paper | [RUB](https://math.ruhr-uni-bochum.de/fileadmin/content/Mathematik/Arbeitsbereiche/Gruppe_Dette/Paper_ohne_ArXiv_Link/Distinguished_paper_award.pdf) |
| 2024 | "False negative – that one is going to kill you": Understanding Industry Perspectives of Static Analysis based Security Testing | SAST, nghiên cứu người dùng | Distinguished Paper | [W&M](https://cybersecurity.wm.edu/news/2024/07/19/ieee-sp-2024-distinguished-paper-award.html) |
| 2024 | Poisoning Web-Scale Training Datasets is Practical (Carlini et al.) | Đầu độc dữ liệu ML | Bài có ảnh hưởng lớn | IEEE S&P 2024 proceedings |
| 2024 | Nightshade: Prompt-Specific Poisoning Attacks on Text-to-Image Generative Models | AI security, bảo vệ bản quyền | Bài có ảnh hưởng lớn | IEEE S&P 2024 proceedings |
| 2024 | TrojanPuzzle: Covertly Poisoning Code-Suggestion Models | Đầu độc mô hình sinh code | Bài có ảnh hưởng lớn | IEEE S&P 2024 proceedings |
| 2025 | CipherSteal (HKUST) | Rò rỉ mô hình NN trong TEE | Distinguished Paper | [HKUST](https://cse.hkust.edu.hk/News/IEEESP2025/) |
| 2025 | SLAP: Data Speculation Attacks via Load Address Prediction on Apple Silicon | Side-channel CPU (Apple M2/A15) | Distinguished Paper | [LinkedIn tác giả](https://il.linkedin.com/in/amontavor) |
| 2025 | Follow My Flow: Unveiling Client-Side Prototype Pollution Gadgets from One Million Real-World Websites | Bảo mật Web/JavaScript | Distinguished Paper | [JHU](https://isi.jhu.edu/2025/06/06/yinzhi-cao-receives-distinguished-paper-award-and-test-of-time-award-at-ieee-security-and-privacy-2025/) |
| 2025 | DataSentinel: A Game-Theoretic Detection of Prompt Injection Attacks | Bảo mật LLM | Tr. 2190–2208 | IEEE S&P 2025 proceedings |
| 2026 | Your Compiler is Backdooring Your Model | Backdoor do compiler DL gây ra | Distinguished Paper | [Columbia](https://www.cs.columbia.edu/2026/security-research-recognized-at-ieee-sp-2026/) |
| 2026 | On the (In)Security of Loading Machine Learning Models | Chuỗi cung ứng mô hình ML | Có artifact badge | [SP2026 Artifacts](https://www.ieee-security.org/TC/SP2026/accepted-artifacts.html) |
| 2026 | Papers, Please: A First Look at Age Verification on the Web | Quyền riêng tư, xác minh tuổi | Có artifact badge | [SP2026 Artifacts](https://www.ieee-security.org/TC/SP2026/accepted-artifacts.html) |
| 2026 | One Tap to Hijack Them All: A Security Analysis of the Google Fast Pair Protocol | Bảo mật Bluetooth/IoT | Có artifact badge | [SP2026 Artifacts](https://www.ieee-security.org/TC/SP2026/accepted-artifacts.html) |

### 2.2. USENIX Security Symposium

| Năm | Bài báo | Chủ đề | Ghi chú | Nguồn xác minh |
|---|---|---|---|---|
| 2023 | Glaze: Protecting Artists from Style Mimicry by Text-to-Image Models | AI security, bảo vệ tác phẩm | Distinguished Paper + Internet Defense Prize | [UChicago](https://cs.uchicago.edu/news/uchicago-researchers-win-internet-defense-prize-and-distinguished-paper-awards-at-usenix-security/) |
| 2023 | A Two-Decade Retrospective Analysis of a University's Vulnerability to Attacks Exploiting Reused Passwords | Xác thực, mật khẩu | Distinguished Paper | [CMU CyLab](https://cylab.cmu.edu/news/2023/08/09-usenix-security.html) |
| 2023 | BotScreen: Trust Everybody, but Cut the Aimbots Yourself | Chống gian lận game | Distinguished Paper | [CMU CyLab](https://cylab.cmu.edu/news/2023/08/09-usenix-security.html) |
| 2023 | Hash Gone Bad: Automated Discovery of Protocol Attacks that Exploit Hash Function Weaknesses | Phân tích giao thức hình thức | Distinguished Paper | [Security Boulevard](https://securityboulevard.com/tag/distinguished-paper-award/) |
| 2023 | Account Security Interfaces: Important, Unintuitive, and Untrustworthy | Usable security | Distinguished Paper | [Security Boulevard](https://securityboulevard.com/2024/05/usenix-security-23-account-security-interfaces-important-unintuitive-and-untrustworth-distinguished-paper-award-winner/) |
| 2023 | Downfall: Exploiting Speculative Data Gathering | Side-channel CPU Intel | Bài có ảnh hưởng lớn | USENIX Security 2023 proceedings |
| 2023 | Extracting Training Data from Diffusion Models | Quyền riêng tư ML | Bài có ảnh hưởng lớn | USENIX Security 2023 proceedings |
| 2024 | Don't Listen To Me: Understanding and Exploring Jailbreak Prompts of Large Language Models | Jailbreak LLM | Distinguished Paper; tr. 4675–4692 | [USENIX](https://usenix.org/conference/usenixsecurity24/presentation/yu-zhiyuan) |
| 2024 | Formalizing and Benchmarking Prompt Injection Attacks and Defenses | Prompt injection | Benchmark 5 tấn công, 10 phòng thủ, 10 LLM | [USENIX](https://usenix.org/conference/usenixsecurity24/presentation/liu-yupei) |
| 2024 | PentestGPT: Evaluating and Harnessing Large Language Models for Automated Penetration Testing | LLM cho pentest | Bài có ảnh hưởng lớn | USENIX Security 2024 proceedings |
| 2024 | Terrapin Attack: Breaking SSH Channel Integrity by Sequence Number Manipulation | Bảo mật giao thức SSH | Bài có ảnh hưởng lớn | USENIX Security 2024 proceedings |
| 2024 | GoFetch: Breaking Constant-Time Cryptographic Implementations Using Data Memory-Dependent Prefetchers | Side-channel Apple Silicon | Bài có ảnh hưởng lớn | USENIX Security 2024 proceedings |
| 2025 | Branch Privilege Injection: Compromising Spectre v2 Hardware Mitigations by Exploiting Branch Predictor Race Conditions | Side-channel CPU | Distinguished Paper | [USENIX Sec'25 addendum](https://www.usenix.org/sites/default/files/sec25_message_addendum.pdf) |
| 2025 | Confusing Value with Enumeration: Studying the Use of CVEs in Academia | Phương pháp nghiên cứu, CVE | Distinguished Paper | [USENIX Sec'25 addendum](https://www.usenix.org/sites/default/files/sec25_message_addendum.pdf) |
| 2025 | Stack Overflow Meets Replication: Security Research Amid Evolving Code Snippets | Bảo mật code snippet | Distinguished Paper | [USENIX Sec'25 addendum](https://www.usenix.org/sites/default/files/sec25_message_addendum.pdf) |
| 2025 | Analyzing the AI Nudification Application Ecosystem | Lạm dụng AI | Honorable Mention | [USENIX Sec'25](https://www.usenix.org/sites/default/files/sec25_honorable_mentions.pdf) |
| 2025 | StruQ: Defending Against Prompt Injection with Structured Queries | Phòng thủ prompt injection | Bài có ảnh hưởng lớn | USENIX Security 2025 proceedings |
| 2026 | Bridges to Self: Silent Web-to-App Tracking on Mobile via Localhost | Theo dõi người dùng (Meta/Yandex) trên Android | Distinguished Paper + Internet Defense Prize | [IMDEA Networks](https://networks.imdea.org/imdea-networks-research-receives-2026-usenix-internet-defense-prize-and-distinguished-paper-award/) |
| 2026 | Analyzing the WebRTC Ecosystem and Breaking Authentication in DTLS-SRTP | Bảo mật WebRTC | Runner-up | [USENIX Sec'26](https://www.usenix.org/sites/default/files/sec26_runners_up.pdf) |
| 2026 | BlockMeNot (IMDEA Software) | Quyền riêng tư Web | Runner-up | [IMDEA Software](https://software.imdea.org/news/2026/09-03-usenix/) |

### 2.3. ACM Conference on Computer and Communications Security (CCS)

| Năm | Bài báo | Chủ đề | Ghi chú | Nguồn xác minh |
|---|---|---|---|---|
| 2023 | CoCo: Efficient Browser Extension Vulnerability Detection via Coverage-guided, Concurrent Abstract Interpretation | Lỗ hổng extension trình duyệt | Distinguished Paper | [JHU](https://www.cs.jhu.edu/news/cao-team-receives-2023-distinguished-paper-award-at-acm-sigsac) |
| 2023 | Security Verification of Low-Trust Architectures | Kiểm chứng phần cứng | Distinguished Paper | [UMich](https://ece.engin.umich.edu/stories/cse-researchers-win-distinguished-paper-award-at-ccs-2023) |
| 2023 | Batchman and Robin: Batched and Non-batched Branching for Interactive ZK | Zero-knowledge | Distinguished Paper | [SIGSAC](https://www.sigsac.org/ccs/CCS_awards/ccs-bestpaper.html) |
| 2023 | STAR: Secret Sharing for Private Threshold Aggregation Reporting | Thu thập dữ liệu bảo vệ riêng tư | Distinguished Paper | [SIGSAC](https://www.sigsac.org/ccs/CCS_awards/ccs-bestpaper.html) |
| 2023 | Do Users Write More Insecure Code with AI Assistants? | AI coding assistant | Bài có ảnh hưởng lớn | CCS 2023 proceedings |
| 2023 | Large Language Models for Code: Security Hardening and Adversarial Testing (SVEN) | Sinh code an toàn | Bài có ảnh hưởng lớn | CCS 2023 proceedings |
| 2024 | "Better Be Computer or I'm Dumb": A Large-Scale Evaluation of Humans as Audio Deepfake Detectors | Deepfake âm thanh | Distinguished Paper | [CCS 2024 Awards](https://www.sigsac.org/ccs/CCS2024/program/awards.html) |
| 2024 | Cross-silo Federated Learning with Record-level Personalized Differential Privacy | Federated learning, DP | Distinguished Paper | [CCS 2024 Awards](https://www.sigsac.org/ccs/CCS2024/program/awards.html) |
| 2024 | Lutris: A Blockchain Combining Broadcast and Consensus | Blockchain | Distinguished Paper | [CCS 2024 Awards](https://www.sigsac.org/ccs/CCS2024/program/awards.html) |
| 2024 | Distributed Backdoor Attacks on Federated Graph Learning and Certified Defenses | Backdoor, GNN | Distinguished Paper | [UConn](https://computing.engineering.uconn.edu/?p=12269) |
| 2025 | On the Security of SSH Client Signatures | Bảo mật SSH | Distinguished Paper | [Paderborn](https://cs.uni-paderborn.de/en/syssec/news/news-entry/distinguished-paper-artifact-and-poster-awards-for-our-group-at-acm-ccs) |
| 2025 | Leaky Apps: Large-scale Analysis of Secrets Distributed in Android and iOS Apps | Rò rỉ secret trong ứng dụng di động (10.331 app) | Distinguished Paper | [Univie](https://sec.cs.univie.ac.at/news-events/detail/news/distinguished-paper-award-at-acm-ccs-2025) |
| 2025 | Harnessing Vital Sign Vibration Harmonics for Effortless and Inbuilt XR User Authentication | Xác thực XR | Distinguished Paper | [TAMU](https://spies.engr.tamu.edu/2025/10/20/tamu-spies-lab-wins-ccs-2025-distinguished-paper-award/) |
| 2025 | The OCH Authenticated Encryption Scheme | Mật mã AEAD | Distinguished Paper | [Cornell Tech](https://tech.cornell.edu/news/thomas-ristenpart-test-of-time-award-acm-ccs) |
| 2025 | CITesting: Systematic Testing of Context Integrity Violations in LTE Core Networks | Bảo mật mạng di động | Distinguished Paper | [LinkedIn tác giả](https://ch.linkedin.com/in/aubergeon) |

### 2.4. Network and Distributed System Security Symposium (NDSS)

| Năm | Bài báo | Chủ đề | Ghi chú | Nguồn xác minh |
|---|---|---|---|---|
| 2025 | DUMPLING: Fine-grained Differential JavaScript Engine Fuzzing | Fuzzing JS engine | Distinguished Paper | [NDSS 2025 Awards](https://ndss-symposium.org/wp-content/uploads/NDSS-2025-Awards-NDSS2026.pdf) |
| 2025 | type++: Prohibiting Type Confusion with Inline Type Information | An toàn bộ nhớ C++ | Distinguished Paper | [NDSS 2025 Awards](https://ndss-symposium.org/wp-content/uploads/NDSS-2025-Awards-NDSS2026.pdf) |
| 2025 | Rethinking Trust in Forge-Based Git Security | Chuỗi cung ứng phần mềm | Distinguished Paper | [NDSS 2025 Awards](https://ndss-symposium.org/wp-content/uploads/NDSS-2025-Awards-NDSS2026.pdf) |
| 2025 | Blindfold: Confidential Memory Management by Untrusted Operating System | Confidential computing | Distinguished Paper | [Yale](https://engineering.yale.edu/news-and-events/news/cs-team-wins-ndss-distinguished-paper-award) |
| 2025 | PropertyGPT: LLM-driven Formal Verification of Smart Contracts through Retrieval-Augmented Property Generation | LLM + kiểm chứng smart contract | Distinguished Paper | [NDSS 2025 Awards](https://ndss-symposium.org/wp-content/uploads/NDSS-2025-Awards-NDSS2026.pdf) |
| 2025 | DiStefano: Decentralized Infrastructure for Sharing Trusted Encrypted Facts and Nothing More | TLS oracle, ZK | Distinguished Paper | [NDSS 2025 Awards](https://ndss-symposium.org/wp-content/uploads/NDSS-2025-Awards-NDSS2026.pdf) |
| 2025 | VoiceRadar: Voice Deepfake Detection using Micro-Frequency and Compositional Analysis | Phát hiện deepfake giọng nói | Distinguished Paper | [TU Darmstadt](https://www.informatik.tu-darmstadt.de/systemsecurity/system_security_lab_sys/news_sys/news_sys_details_315329.en.jsp) |
| 2025 | SafeSplit: A Novel Defense Against Client-Side Backdoor Attacks in Split Learning | Backdoor trong split learning | Distinguished Paper | [TU Darmstadt](https://www.informatik.tu-darmstadt.de/systemsecurity/system_security_lab_sys/news_sys/news_sys_details_315329.en.jsp) |
| 2025 | ReThink: Reveal the Threat of Electromagnetic Interference on Power Inverters | Bảo mật CPS/năng lượng | Distinguished Paper | [NDSS](https://ndss-symposium.org/?p=17913) |
| 2025 | IsolateGPT: An Execution Isolation Architecture for LLM-Based Agentic Systems | Bảo mật LLM agent | Bài có ảnh hưởng lớn | NDSS 2025 proceedings |
| 2026 | Peering Inside the Black-Box: Long-Range and Scalable Model Architecture Snooping via GPU Electromagnetic Side-Channel | Side-channel EM trên GPU | Best Paper | [NDSS 2026](https://www.ndss-symposium.org/ndss2026) |
| 2026 | Small Cell, Big Risk: A Security Assessment of 4G LTE Femtocells in the Wild | Bảo mật mạng di động | Best Paper | [NDSS 2026](https://www.ndss-symposium.org/ndss2026) |
| 2026 | OCCUPY+PROBE (Tsinghua University) | Bảo mật mạng | Best/Distinguished Paper | [Tsinghua](https://www.tsinghua.edu.cn/en/info/1245/14732.htm) |

> Danh sách bài được chấp nhận NDSS 2026: https://www.ndss-symposium.org/ndss2026/accepted-papers/

### 2.5. Hội nghị Kỹ nghệ phần mềm / AI (liên quan bảo mật)

| Năm | Hội nghị | Bài báo | Chủ đề | Ghi chú |
|---|---|---|---|---|
| 2023 | ISSTA | Large Language Models Are Zero-Shot Fuzzers: Fuzzing Deep-Learning Libraries via LLMs (TitanFuzz) | LLM fuzzing | 65 lỗi, 41 (bản arXiv) hoặc 44 (bản ISSTA/artifact) lỗi mới; [arXiv 2212.14834](https://arxiv.org/pdf/2212.14834.pdf) |
| 2024 | ICSE | Fuzz4All: Universal Fuzzing with Large Language Models | LLM fuzzing | 98 lỗi trong GCC, Clang, Z3, OpenJDK...; [arXiv 2308.04748](https://arxiv.org/abs/2308.04748) |
| 2023 | NeurIPS | Jailbroken: How Does LLM Safety Training Fail? | Jailbreak LLM | Bài có ảnh hưởng lớn |
| 2024 | NeurIPS (D&B) | AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents | Benchmark bảo mật LLM agent | Bài có ảnh hưởng lớn |
| 2023 | AISec @ CCS | Not What You've Signed Up For: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection | Indirect prompt injection | Bài nền tảng của chủ đề |

### 2.6. Tạp chí khoa học

| Năm | Tạp chí | Bài báo / Nội dung | Chủ đề | Nguồn |
|---|---|---|---|---|
| 2025 | Computers & Security (Elsevier), Vol. 149 | Trust my IDS: An explainable AI integrated deep learning-based transparent threat detection system for industrial networks (Ansong et al.) | IDS + XAI | [dblp vol.149](https://dblp.org/db/journals/compsec/compsec149) |
| 2025 | Computers & Security, Vol. 154 | FC-Trans: Deep learning methods for network intrusion detection in big data environments (Ren et al.) | IDS, Transformer | [dblp vol.154](https://dblp.org/db/journals/compsec/compsec154) |
| 2025 | Computers & Security, Vol. 154 | Quantum machine learning cho phát hiện xâm nhập dựa trên PCA (Bellante et al.) | IDS, QML | [dblp vol.154](https://dblp.org/db/journals/compsec/compsec154) |
| 2025 | Computers & Security, Vol. 150 | Bio-inspired capsule network cho phát hiện xâm nhập (Liu et al.) | IDS | [dblp vol.150](https://dblp.org/db/journals/compsec/compsec150) |
| 2025 | Computers & Security, Vol. 148 | Deep learning threat-hunting framework cho software-defined IoT | IoT security | [dblp vol.148](https://dblp.org/db/journals/compsec/compsec148) |

> **Lưu ý**: Không tìm được kết quả xác minh trực tiếp cho IEEE TIFS / IEEE TDSC qua công cụ tìm kiếm web. Nên tra cứu trực tiếp trên [IEEE Xplore](https://ieeexplore.ieee.org) (lọc theo tên tạp chí và năm 2023–2026) hoặc dblp: `dblp.org/db/journals/tifs`, `dblp.org/db/journals/tdsc`.

---

## 3. Survey / SoK tham khảo (preprint, dùng để tìm thêm tài liệu)

| Tên | Link |
|---|---|
| Large Language Models for Cyber Security: A Systematic Literature Review | [arXiv 2405.04760](https://arxiv.org/pdf/2405.04760) |
| A Systematic Literature Review on Detecting Software Vulnerabilities with LLMs (227–263 nghiên cứu, 2020–2025) | [arXiv 2507.22659](https://arxiv.org/abs/2507.22659) |
| LLMs in Software Security: A Survey of Vulnerability Detection Techniques and Insights | [arXiv 2502.07049](https://arxiv.org/abs/2502.07049) |
| Large Language Model for Vulnerability Detection and Repair: Literature Review and the Road Ahead | [arXiv 2404.02525](https://arxiv.org/pdf/2404.02525) |
| When Fuzzing Meets LLMs: Challenges and Opportunities | [arXiv 2404.16297](https://arxiv.org/pdf/2404.16297) |
| Deep Learning-based Intrusion Detection Systems: A Survey | [arXiv 2504.07839](https://arxiv.org/pdf/2504.07839) |
| Transformers and LLMs for Efficient Intrusion Detection Systems: A Comprehensive Survey | [arXiv 2408.07583](https://arxiv.org/pdf/2408.07583) |

---

## 4. Xu hướng nghiên cứu nổi bật 2023 – 2026

1. **Bảo mật AI/LLM**: jailbreak, prompt injection (trực tiếp và gián tiếp), bảo mật LLM agent, đầu độc dữ liệu/backdoor, chuỗi cung ứng mô hình (tải model không an toàn, backdoor do compiler).
2. **LLM cho bảo mật**: fuzzing bằng LLM (TitanFuzz, Fuzz4All), pentest tự động (PentestGPT), kiểm chứng smart contract (PropertyGPT), phát hiện lỗ hổng.
3. **Side-channel phần cứng**: Downfall, GoFetch, SLAP, Branch Privilege Injection, side-channel EM trên GPU.
4. **Bảo mật giao thức và mật mã ứng dụng**: Terrapin (SSH), chữ ký SSH client, MEGA, Matrix, WebRTC/DTLS-SRTP, Zero-knowledge proof.
5. **Bảo mật Web và di động**: DOM clobbering, prototype pollution, rò rỉ secret trong app, theo dõi web-to-app qua localhost.
6. **Mạng di động/CPS**: LTE core, femtocell, power inverter, firmware vệ tinh.
7. **Deepfake và lạm dụng AI**: phát hiện deepfake giọng nói, đánh giá khả năng con người phát hiện deepfake, hệ sinh thái app "nudify".
8. **Phương pháp nghiên cứu**: SoK đánh giá fuzzing, việc dùng CVE trong giới học thuật, khả năng tái lập nghiên cứu.

---

## 5. Nguồn tra cứu chính thức

- IEEE S&P: https://sp2023.ieee-security.org · https://sp2025.ieee-security.org · https://sp2026.ieee-security.org
- USENIX Security: https://www.usenix.org/conference/usenixsecurity25/technical-sessions
- ACM CCS: https://www.sigsac.org/ccs/CCS_awards/ccs-bestpaper.html · https://dblp.org/db/conf/ccs/ccs2024.html
- NDSS: https://www.ndss-symposium.org/ndss2026/accepted-papers/
- IEEE EuroS&P 2026: https://eurosp2026.ieee-security.org/accepted_and_awards.html
- dblp (tra cứu theo hội nghị/tạp chí): https://dblp.org
- Xếp hạng hội nghị: CORE Rankings (https://portal.core.edu.au/conf-ranks/), CSRankings (https://csrankings.org)

---

*Ghi chú độ tin cậy: các bài ghi "Distinguished/Best Paper" đã đối chiếu với trang chính thức hoặc trang tin của trường/viện. Các bài ghi "Bài có ảnh hưởng lớn" được liệt kê theo hội nghị đã công bố; nên kiểm tra lại trên dblp trước khi trích dẫn chính thức.*
