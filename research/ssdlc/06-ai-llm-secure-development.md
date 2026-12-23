# 06 – SSDLC cho hệ thống AI/LLM (Secure AI/LLM Development)

> Cập nhật: 23/12/2026. Mọi số hiệu, ngày và tên mục đã được đối chiếu với nguồn chính thức (link ở từng mục và ở cuối tài liệu). Điểm nào chưa xác minh được thì có ghi chú "(chưa xác minh)".

---

## 1. Vì sao cần SSDLC riêng cho AI/LLM?

Ứng dụng tích hợp LLM (chatbot, RAG, agent dùng tool) phá vỡ một giả định nền tảng của bảo mật phần mềm truyền thống: **ranh giới giữa *instruction* (mã/lệnh) và *data* (dữ liệu)**. Trong LLM, prompt hệ thống, input người dùng và nội dung được truy xuất (web, email, tài liệu RAG) đều được đưa vào chung một chuỗi token. Hệ quả:

- Dữ liệu không tin cậy có thể "trở thành lệnh" → **prompt injection** trực tiếp và gián tiếp (Greshake và cộng sự, AISec@CCS 2023).
- Output của mô hình là **không tất định**, không thể chứng minh an toàn bằng kiểm thử truyền thống.
- Chuỗi cung ứng mở rộng sang **mô hình, trọng số, dataset, embedding, plugin/tool, MCP server**.
- Agent có quyền hành động (gửi email, chạy code, gọi API), nên lỗi logic thông thường có thể trở thành **hành động gây hại thật**.

Vì vậy các tổ chức chuẩn hoá (OWASP, NIST, MITRE, ISO, NCSC/CISA, Google) đều đã ban hành khung bổ sung cho SSDLC truyền thống, xem mục 2.

---

## 2. Các khung tham chiếu chính

### 2.1. OWASP Top 10 for LLM Applications

Dự án nay thuộc **OWASP GenAI Security Project** (genai.owasp.org).

**Bản 2025** (công bố cuối 2024, dùng rộng rãi trong năm 2025):

| ID | Tên |
|---|---|
| LLM01:2025 | Prompt Injection |
| LLM02:2025 | Sensitive Information Disclosure |
| LLM03:2025 | Supply Chain |
| LLM04:2025 | Data and Model Poisoning |
| LLM05:2025 | Improper Output Handling |
| LLM06:2025 | Excessive Agency |
| LLM07:2025 | System Prompt Leakage |
| LLM08:2025 | Vector and Embedding Weaknesses |
| LLM09:2025 | Misinformation |
| LLM10:2025 | Unbounded Consumption |

Nguồn: https://genai.owasp.org/llm-top-10/

**Bản 2026 (bản mới nhất)**: README chính thức của repo dự án ghi ngày phát hành **04/08/2026**. Trang resource của OWASP ghi 03/08/2026, thông cáo báo chí đề ngày 01/09/2026, nên ngày chính xác hơi khác nhau giữa các trang. DOI phiên bản: 10.5281/zenodo.22109015.

| ID | Tên | Ghi chú so với 2025 |
|---|---|---|
| LLM01:2026 | Prompt Injection | giữ hạng 1 |
| LLM02:2026 | Sensitive Information Disclosure | giữ hạng 2 |
| LLM03:2026 | Excessive Agency | tăng từ hạng 6 |
| LLM04:2026 | Supply Chain | |
| LLM05:2026 | Data and Model Poisoning | |
| LLM06:2026 | Unbounded Consumption | |
| LLM07:2026 | Misinformation | |
| LLM08:2026 | Hidden Context Exposure | mục mới; phạm vi rộng hơn "System Prompt Leakage" của bản 2025 (tên gọi dựa theo README; nội dung chi tiết nên đọc bản gốc) |
| LLM09:2026 | Vector and Embedding Weaknesses | |
| LLM10:2026 | Improper Output Handling | |

Nguồn: https://raw.githubusercontent.com/GenAI-Security-Project/GenAI-LLM-Top10/main/README.md ; https://genai.owasp.org/2026/08/03/owasp-genai-llm-top-10-2026

> Khi trích dẫn trong báo cáo, nên ghi rõ phiên bản ("OWASP Top 10 for LLM Applications 2025" hay "2026") vì thứ tự và tên mục đã thay đổi.

### 2.2. OWASP Top 10 for Agentic Applications (2026)

**Đã phát hành ngày 09/12/2025**, mang nhãn "2026", tại OWASP Agentic Security Summit (London). Danh sách này **bổ sung** chứ không thay thế LLM Top 10:

| ID | Tên |
|---|---|
| ASI01 | Agent Goal Hijack |
| ASI02 | Tool Misuse (and Exploitation) |
| ASI03 | Identity & Privilege Abuse |
| ASI04 | Agentic Supply Chain Vulnerabilities |
| ASI05 | Unexpected Code Execution |
| ASI06 | Memory & Context Poisoning |
| ASI07 | Insecure Inter-Agent Communication |
| ASI08 | Cascading Failures |
| ASI09 | Human-Agent Trust Exploitation |
| ASI10 | Rogue Agents |

Nguồn: https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/ ; https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/

### 2.3. MITRE ATLAS

**ATLAS (Adversarial Threat Landscape for Artificial-Intelligence Systems)** là cơ sở tri thức về chiến thuật/kỹ thuật tấn công hệ thống AI, xây dựng theo mô hình ATT&CK và có các *case study* thực tế. Dùng ATLAS trong SSDLC để:
- làm "danh mục mối đe doạ" khi threat model hệ thống ML/LLM;
- lập kế hoạch red-team và ánh xạ phát hiện sang kỹ thuật ATLAS.

Năm 2025–2026 ATLAS mở rộng mạnh sang **agentic AI**: hợp tác với Zenity Labs (10/2025) và dự án Secure AI của MITRE CTID. Theo các nguồn thứ cấp, bản v2026.09 có 16 tactic và khoảng 120 technique; số này **(chưa xác minh trên trang chính thức)**, và ATLAS cập nhật thường xuyên nên con số thay đổi nhanh. Khi viết báo cáo nên tra trực tiếp atlas.mitre.org.

Nguồn: https://atlas.mitre.org/ ; https://ctid.mitre.org/blog/2026/05/06/secure-ai-v2-release

### 2.4. NIST AI RMF 1.0 (NIST AI 100-1)

*Artificial Intelligence Risk Management Framework*, phát hành **26/01/2023**. Gồm 4 chức năng: **GOVERN, MAP, MEASURE, MANAGE**. Đây là khung quản trị rủi ro AI tự nguyện, không phải khung kỹ thuật SSDLC. Nó cung cấp "ngôn ngữ chung" để gắn hoạt động bảo mật vào quản trị rủi ro.

Nguồn: https://www.nist.gov/itl/ai-risk-management-framework ; https://doi.org/10.6028/NIST.AI.100-1

### 2.5. NIST AI 600-1 – Generative AI Profile

*AI RMF: Generative Artificial Intelligence Profile*, bản final ngày **26/07/2024**. Đây là hồ sơ (profile) của AI RMF dành cho GenAI, liệt kê 12 nhóm rủi ro đặc thù hoặc bị khuếch đại bởi GenAI (ví dụ: information security, data privacy, confabulation, information integrity, value chain & component integration…) và các hành động gợi ý theo GOVERN/MAP/MEASURE/MANAGE. Văn bản được soạn theo EO 14110. Lưu ý: EO 14110 đã bị thu hồi ngày 20/01/2025, nhưng tài liệu NIST vẫn được công bố và sử dụng.

Nguồn: https://doi.org/10.6028/NIST.AI.600-1 ; https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf

### 2.6. NIST AI 100-2 – Adversarial Machine Learning: Taxonomy and Terminology

- **Bản final mới nhất: NIST AI 100-2 E2025**, ngày **24/03/2025** (PDF đính chính tải lên 01/04/2025). Tài liệu phân loại tấn công trên **Predictive AI** (evasion, poisoning, privacy) và **Generative AI** (supply chain, prompt injection trực tiếp và gián tiếp, misuse, bảo mật AI agent), kèm biện pháp giảm thiểu. Phiên bản trước đó là E2023 (01/2024).
- **Bản nháp kế tiếp**: **NIST SP 2400-102 E2026 (Initial Public Draft)**, cùng tiêu đề, được trang NIST mô tả là "builds on" loạt AI 100-2 (trang không nói rõ là thay thế/đổi số hiệu), công bố **09/11/2026**, hạn góp ý **18/12/2026**. Theo trang NIST, trọng tâm của bản này là tấn công vào hệ thống *agentic* và biện pháp giảm thiểu (Section 4). Đây vẫn là **bản nháp**, chưa phải bản final.

Nguồn: https://csrc.nist.gov/pubs/ai/100/2/e2025/final ; https://csrc.nist.gov/pubs/sp/2400-102/e2026/ipd

### 2.7. NIST SP 800-218A

*Secure Software Development Practices for Generative AI and Dual-Use Foundation Models: An SSDF Community Profile*, final ngày **26/07/2024**. Tài liệu bổ sung các practice/task đặc thù AI vào SSDF (SP 800-218 v1.1) theo 4 nhóm PO/PS/PW/RV, ví dụ bảo vệ trọng số mô hình, kiểm tra nguồn gốc dữ liệu huấn luyện, đánh giá lỗ hổng của mô hình. Đối tượng gồm: tổ chức phát triển mô hình, tổ chức xây dựng phần mềm dùng mô hình, và tổ chức mua sắm. Tài liệu phải đọc kèm SP 800-218.

Nguồn: https://csrc.nist.gov/pubs/sp/800/218/a/final

### 2.8. ISO/IEC 42001:2023

*Information technology — Artificial intelligence — Management system*, ấn bản 1, xuất bản **12/2023** (IEC webstore ghi 18/12/2023), do ISO/IEC JTC 1/SC 42 biên soạn. Đây là tiêu chuẩn **hệ thống quản lý AI (AIMS)** đầu tiên, có thể chứng nhận, cấu trúc tương tự ISO/IEC 27001. ISO/IEC 42001 phù hợp để "khung hoá" SSDLC-AI ở cấp tổ chức: chính sách, đánh giá tác động AI, kiểm soát vòng đời.

Nguồn: https://www.iso.org/standard/42001

### 2.9. Google Secure AI Framework (SAIF)

Google công bố SAIF năm 2023 (blog "Introducing Google's Secure AI Framework"; ngày 08/06/2023). SAIF gồm **6 core elements**:
1. Expand strong security foundations to the AI ecosystem
2. Extend detection and response to bring AI into an organization's threat universe
3. Automate defenses to keep pace with existing and new threats
4. Harmonize platform-level controls to ensure consistent security across the organization
5. Adapt controls to adjust mitigations and create faster feedback loops for AI deployment
6. Contextualize AI system risks in surrounding business processes

Nguồn: https://blog.google/technology/safety-security/introducing-googles-secure-ai-framework/ ; https://safety.google/cybersecurity-advancements/saif/

### 2.10. Guidelines for Secure AI System Development (NCSC UK, CISA và đối tác)

Phát hành **27/11/2023** theo trang NCSC (thông báo của CISA đề ngày 26/11/2023 theo giờ Mỹ), do NCSC (UK) và CISA (US) chủ trì, cùng 21 cơ quan/bộ ngành quốc tế khác tham gia; tổng cộng 18 quốc gia đồng ký (co-seal). Tài liệu không bắt buộc, chia theo **4 giai đoạn** vòng đời:
1. **Secure design**: hiểu rủi ro, threat modelling, đánh đổi khi thiết kế hệ thống và mô hình;
2. **Secure development**: bảo mật chuỗi cung ứng, tài liệu hoá, quản lý tài sản và technical debt;
3. **Secure deployment**: bảo vệ hạ tầng và mô hình khỏi bị xâm phạm hoặc đánh cắp, quy trình quản lý sự cố, phát hành có trách nhiệm;
4. **Secure operation and maintenance**: giám sát hành vi và input, quản lý cập nhật, chia sẻ bài học.

Tài liệu được thiết kế để dùng cùng NIST SSDF và CISA Secure by Design.

Nguồn: https://www.ncsc.gov.uk/collection/guidelines-secure-ai-system-development ; https://www.cisa.gov/news-events/news/dhs-cisa-and-uk-ncsc-release-joint-guidelines-secure-ai-system-development

---

## 3. Threat model cho LLM app và agent

### 3.1. Mô hình hệ thống tham chiếu và trust boundary

```
[User] --(TB1)--> [App/Orchestrator] --(TB2)--> [LLM API / self-hosted model]
                       |   ^                         ^
                       |   |(TB3) retrieved content  | (TB5) model artifacts, weights
                       v   |                         |
                  [Tools/Plugins/MCP] --(TB4)--> [External systems: email, DB, web, shell]
                       ^
                  [RAG store / memory]  <-- tài liệu, web, email (không tin cậy)
```

Nguyên tắc cốt lõi: **mọi thứ đi vào context của LLM từ nguồn không tin cậy đều là "untrusted input có khả năng thực thi"**, và **mọi output của LLM đều là untrusted input** đối với thành phần phía sau (OWASP "Improper Output Handling": LLM05:2025 / LLM10:2026).

### 3.2. Các lớp mối đe doạ chính (ánh xạ STRIDE và OWASP)

| Mối đe doạ | Mô tả | STRIDE | OWASP LLM 2025 / Agentic | NIST AI 100-2 |
|---|---|---|---|---|
| **Direct prompt injection / jailbreak** | Người dùng chèn lệnh để vượt chính sách hoặc lộ system prompt | T, E, I | LLM01, LLM07 | Direct prompt injection |
| **Indirect prompt injection** | Lệnh ẩn trong web, email, tài liệu RAG, kết quả tool | T, E | LLM01; ASI01 Goal Hijack | Indirect prompt injection |
| **Tool abuse / excessive agency** | Agent bị lái để gọi tool nguy hiểm, quá quyền | E, T | LLM06; ASI02, ASI03 | AI agent security |
| **Data/model poisoning, backdoor** | Đầu độc dữ liệu huấn luyện, fine-tune, RAG store, memory | T | LLM04, LLM08; ASI06 | Poisoning |
| **Sensitive info disclosure** | Rò rỉ PII, secret, dữ liệu huấn luyện, dữ liệu tenant khác qua RAG | I | LLM02, LLM08 | Privacy attacks |
| **Model supply chain** | Model độc hại (pickle RCE), adapter/LoRA giả, package giả | T, E | LLM03; ASI04 | Supply chain |
| **Unbounded consumption** | DoS, "denial of wallet", trích xuất mô hình qua API | D, I | LLM10 | Model extraction |
| **Insecure output handling** | Output LLM dẫn tới XSS, SQLi, command injection, SSRF | T, E | LLM05; ASI05 | – |
| **Multi-agent** | Giả mạo hoặc tiêm lệnh giữa các agent, lỗi lan truyền | S, T, D | ASI07, ASI08, ASI10 | – |

### 3.3. Model supply chain: pickle và safetensors

- Định dạng **pickle** của Python (dùng trong `torch.save`, `.pt`, `.bin`, `.pkl`, joblib) **có thể thực thi mã tuỳ ý khi load** (qua `__reduce__`). Tải một model không tin cậy tương đương chạy một chương trình không tin cậy.
- **safetensors** chỉ lưu tensor và metadata, không có cơ chế thực thi mã, nên là lựa chọn ưu tiên. Nên kết hợp `torch.load(..., weights_only=True)` (mặc định từ PyTorch 2.6; bản cũ hơn từng có lỗ hổng vượt qua `weights_only`, ví dụ CVE-2025-32434, nên cần cập nhật PyTorch), scanner model (ví dụ trên Hugging Face Hub), pin theo commit hash, ký và kiểm tra hash.
- **Lưu ý quan trọng:** Digregorio và cộng sự, *"On the (In)Security of Loading Machine Learning Models"* (**IEEE S&P 2026**, arXiv 2509.06703), cho thấy **chỉ đổi định dạng file không đảm bảo load an toàn**. Nhóm tác giả tìm ra lỗ hổng 0-day trong framework và hub chia sẻ model, trong đó có các CVE đầu tiên được công nhận nhắm vào "safe mode" của Keras, và scanner đôi khi bỏ sót model độc hại. Vì vậy cần **phòng thủ nhiều lớp**: định dạng an toàn, sandbox khi load, nguồn tin cậy, provenance (SLSA, ký số), và AI-BOM/ML-BOM.

### 3.4. Agent: nguyên tắc thiết kế an toàn

- **Least privilege cho tool**: quyền tối thiểu theo từng tác vụ, dùng token ngắn hạn, không để agent giữ credential "admin".
- **Human-in-the-loop** cho hành động không đảo ngược được (thanh toán, xoá, gửi ra ngoài).
- **Cô lập thực thi**: ví dụ **IsolateGPT** (Wu, Roesner, Kohno, Zhang, Iqbal, **NDSS 2025**). Kiến trúc hub-and-spoke cô lập từng app/tool trong sandbox riêng và chỉ giao tiếp qua hub tin cậy. Overhead dưới 30% với 3/4 số truy vấn thử nghiệm.
- **Tách kênh instruction và data**: ví dụ **StruQ** (Chen, Piet, Sitawarin, Wagner, **USENIX Security 2025**, tr. 2383–2400). Front-end định dạng prompt và data vào hai kênh riêng, kết hợp mô hình được *structured instruction tuning* để chỉ làm theo lệnh ở kênh prompt. Tỷ lệ tấn công thủ công thành công dưới 2%, nhưng tác giả thừa nhận chưa chống được hoàn toàn tấn công tối ưu hoá như TAP.
- **Thiết kế giả định mô hình sẽ bị lừa**: không dựa vào system prompt để bảo vệ; kiểm soát quyền ở tầng ứng dụng.

---

## 4. Áp dụng theo từng giai đoạn SSDLC

| Giai đoạn | Hoạt động bổ sung cho AI/LLM | Tham chiếu |
|---|---|---|
| **1. Yêu cầu** | Xác định use case và mức rủi ro (theo EU AI Act nếu bán vào EU); phạm vi hành động của agent; dữ liệu nào được phép đưa vào prompt/RAG; chính sách nội dung; yêu cầu bảo mật dạng "agent không được thực hiện X khi chưa có xác nhận" | NIST AI RMF (MAP), ISO/IEC 42001 (AI impact assessment), NCSC/CISA "Secure design" |
| **2. Thiết kế** | Threat model theo mục 3 (STRIDE kết hợp OWASP LLM/Agentic và MITRE ATLAS); vẽ trust boundary cho RAG, tool, memory; chọn kiến trúc cô lập (IsolateGPT), tách kênh (StruQ), "dual LLM" hoặc quarantine; thiết kế quyền tool theo least privilege | OWASP LLM01/06, ASI01–03, NIST AI 100-2 |
| **3. Lập trình** | Coi output LLM là untrusted (encode, validate, parameterized query); không ghép secret vào prompt; xác thực schema cho tool call; giới hạn token/chi phí; quản lý dependency của framework AI (LangChain, LlamaIndex, MCP SDK…) | OWASP LLM05/LLM10, SP 800-218A (PW) |
| **4. Dữ liệu và mô hình** | Provenance dữ liệu huấn luyện/fine-tune; kiểm tra poisoning; chỉ dùng safetensors hoặc `weights_only`; pin hash model; AI-BOM/ML-BOM (ví dụ CycloneDX ML-BOM); bảo vệ trọng số | SP 800-218A, OWASP LLM03/04, ATLAS |
| **5. Kiểm thử và đánh giá** | **Red-teaming** (thủ công và tự động); benchmark prompt injection; kiểm thử jailbreak; đánh giá agent trong môi trường có tool thật | Xem mục 5 |
| **6. Triển khai** | Guardrail input/output; detector prompt injection (ví dụ DataSentinel); sandbox code execution; secret management; rate limit; cấu hình mặc định an toàn | NCSC/CISA "Secure deployment", SAIF |
| **7. Vận hành và giám sát** | Log prompt, response và tool call (có bảo vệ PII); phát hiện bất thường; giám sát drift; quy trình incident response riêng cho AI (thu hồi model, xoá memory/RAG bị nhiễm); kênh tiếp nhận lỗ hổng/bug bounty cho AI | NCSC/CISA "Secure operation", SAIF (Detection & Response), NIST AI 600-1 |

---

## 5. Red-teaming, đánh giá và benchmark (dẫn nghiên cứu)

Các nghiên cứu dưới đây được trích từ `research/infosec-papers-2023-2026.md`. Venue đã được **xác minh lại**:

| Nghiên cứu | Venue (đã xác minh) | Vai trò trong SSDLC |
|---|---|---|
| Greshake, Abdelnabi và cs., *Not What You've Signed Up For: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection* | **AISec@CCS 2023** (ACM), tr. 79–90 | Bài nền tảng về indirect prompt injection; cơ sở cho threat model RAG/agent |
| Liu Yupei và cs., *Formalizing and Benchmarking Prompt Injection Attacks and Defenses* | **USENIX Security 2024** | Khung hình thức hoá và benchmark 5 tấn công × 10 phòng thủ × 10 LLM × 7 tác vụ; dùng làm bộ test regression |
| Debenedetti và cs., *AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents* | **NeurIPS 2024, Datasets and Benchmarks Track** | Môi trường đánh giá agent: 97 tác vụ thực tế, 629 security test case (email, e-banking, travel); dùng trong giai đoạn kiểm thử agent |
| Chen, Piet, Sitawarin, Wagner, *StruQ: Defending Against Prompt Injection with Structured Queries* | **USENIX Security 2025**, tr. 2383–2400 | Biện pháp thiết kế và lập trình: tách kênh instruction và data |
| Liu Yupei, Jia, Jia, Song, Gong, *DataSentinel: A Game-Theoretic Detection of Prompt Injection Attacks* | **IEEE S&P 2025** (46th SP) | Detector ở tầng triển khai; huấn luyện theo minimax; FPR gần 0 trong thí nghiệm của tác giả, nhưng với tấn công thích nghi FNR có trường hợp lên tới 0,87, nên không phải phòng thủ tuyệt đối |
| Wu, Roesner, Kohno, Zhang, Iqbal, *IsolateGPT: An Execution Isolation Architecture for LLM-Based Agentic Systems* | **NDSS 2025** | Kiến trúc cô lập agent/app ở giai đoạn thiết kế |
| Digregorio, Di Gennaro, Zanero, Longari, Carminati, *On the (In)Security of Loading Machine Learning Models* | **IEEE S&P 2026** | Rủi ro chuỗi cung ứng mô hình ở giai đoạn triển khai |

**Gợi ý quy trình red-team trong CI/CD:**
1. Xây bộ test cố định (regression): payload từ benchmark USENIX'24 và kịch bản AgentDojo tuỳ biến cho tool của hệ thống.
2. Chạy tự động ở mỗi lần thay đổi system prompt, model version, tool mới hoặc nguồn RAG mới. Ngưỡng *attack success rate* là một security gate.
3. Red-team thủ công định kỳ, ánh xạ kết quả sang ATLAS technique và OWASP ID để theo dõi.
4. Ghi nhận rằng mọi phòng thủ hiện tại (StruQ, DataSentinel…) **chưa tuyệt đối**. Vì vậy kiểm soát quyền ở tầng ứng dụng (least privilege, human-in-the-loop) là lớp bắt buộc.

---

## 6. Checklist rút gọn

- [ ] Có threat model riêng cho thành phần LLM/agent, ánh xạ OWASP LLM Top 10 (ghi rõ 2025 hay 2026) và Agentic Top 10.
- [ ] Mọi nguồn dữ liệu vào context được phân loại tin cậy hoặc không tin cậy.
- [ ] Output LLM được validate hoặc encode trước khi đến DB, shell, browser hay tool.
- [ ] Tool theo least privilege; hành động nhạy cảm cần người xác nhận.
- [ ] Model và dataset có provenance, hash, định dạng an toàn; có AI-BOM.
- [ ] Có bộ test prompt injection/jailbreak tự động trong pipeline.
- [ ] Có log và giám sát prompt/tool call; có playbook sự cố AI.
- [ ] Đánh giá yêu cầu pháp lý (EU AI Act, Luật Trí tuệ nhân tạo Việt Nam 134/2025/QH15): xem `07-regulations-compliance.md`.

---

## Nguồn tham khảo

**Khung và tiêu chuẩn**
- OWASP Top 10 for LLM Applications 2025: https://genai.owasp.org/llm-top-10/
- OWASP Top 10 for LLM Applications 2026 (README chính thức): https://raw.githubusercontent.com/GenAI-Security-Project/GenAI-LLM-Top10/main/README.md
- OWASP GenAI LLM Top 10 2026: https://genai.owasp.org/2026/08/03/owasp-genai-llm-top-10-2026
- OWASP Top 10 for Agentic Applications (09/12/2025): https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/
- MITRE ATLAS: https://atlas.mitre.org/
- MITRE CTID Secure AI v2: https://ctid.mitre.org/blog/2026/05/06/secure-ai-v2-release
- NIST AI 100-1 (AI RMF 1.0): https://www.nist.gov/itl/ai-risk-management-framework
- NIST AI 600-1: https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf
- NIST AI 100-2 E2025: https://csrc.nist.gov/pubs/ai/100/2/e2025/final
- NIST SP 2400-102 E2026 (IPD): https://csrc.nist.gov/pubs/sp/2400-102/e2026/ipd
- NIST SP 800-218A: https://csrc.nist.gov/pubs/sp/800/218/a/final
- ISO/IEC 42001:2023: https://www.iso.org/standard/42001
- Google SAIF: https://safety.google/cybersecurity-advancements/saif/ ; https://blog.google/technology/safety-security/introducing-googles-secure-ai-framework/
- NCSC/CISA Guidelines for secure AI system development: https://www.ncsc.gov.uk/collection/guidelines-secure-ai-system-development

**Nghiên cứu**
- Greshake et al., AISec 2023: https://arxiv.org/abs/2302.12173 ; https://doi.org/10.1145/3605764.3623985
- Liu et al., USENIX Security 2024: https://usenix.org/conference/usenixsecurity24/presentation/liu-yupei
- AgentDojo, NeurIPS 2024 D&B: https://proceedings.neurips.cc/paper_files/paper/2024/hash/97091a5177d8dc64b1da8bf3e1f6fb54-Abstract.html
- StruQ, USENIX Security 2025: https://www.usenix.org/conference/usenixsecurity25/presentation/chen-sizhe
- DataSentinel, IEEE S&P 2025: https://arxiv.org/abs/2504.11358
- IsolateGPT, NDSS 2025: https://ndss-symposium.org/ndss-paper/isolategpt-an-execution-isolation-architecture-for-llm-based-agentic-systems
- On the (In)Security of Loading ML Models, IEEE S&P 2026: https://arxiv.org/abs/2509.06703

## Ghi chú kiểm định

- Ngày kiểm định: 23/12/2026 (kiểm độc lập bằng nguồn chính thức: README GenAI-LLM-Top10, genai.owasp.org, csrc.nist.gov, ncsc.gov.uk, blog.google, usenix.org, ndss-symposium.org, proceedings.neurips.cc, arXiv, Crossref).
- Số khẳng định đã kiểm: khoảng 45 (danh sách OWASP LLM 2025/2026, Agentic Top 10, ngày phát hành, số hiệu và ngày NIST AI 100-1/600-1/100-2 E2025/SP 2400-102/SP 800-218A, SAIF, NCSC/CISA, MITRE CTID, venue, tác giả và số liệu của 7 bài báo, mẫu URL).
- Số lỗi/điểm đã sửa: 8 (mô tả quan hệ SP 2400-102 với AI 100-2; bỏ nhãn chưa xác minh cho ngày SAIF; bổ sung ngày CISA và số quốc gia đồng ký; làm rõ ID "Improper Output Handling" theo phiên bản; lưu ý `weights_only`; bổ sung giới hạn của DataSentinel; bổ sung số tác vụ benchmark USENIX'24; thay link dblp không xác minh được bằng DOI).
- Chưa xác minh được trực tiếp: trang iso.org (bị chặn 403), số tactic/technique ATLAS v2026.09 (đã ghi chú), định nghĩa chi tiết của LLM08:2026 Hidden Context Exposure (chỉ có nguồn thứ cấp).
