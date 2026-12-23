# Lý thuyết SSDLC – Secure Software Development Life Cycle

> Môn: An toàn ứng dụng và hệ thống – NT2201.26.2.CH.01
> Tài liệu liên quan: [Tổng hợp bài báo nghiên cứu ATTT 2023 – 2026](infosec-papers-2023-2026.md)

---

## 1. Khái niệm

### 1.1. SDLC là gì?
**SDLC (Software Development Life Cycle)** là quy trình có cấu trúc để xây dựng phần mềm, thường gồm các giai đoạn: thu thập yêu cầu → thiết kế → lập trình → kiểm thử → triển khai → vận hành và bảo trì. Có thể áp dụng theo mô hình Waterfall, V-Model, Spiral, Agile/Scrum, DevOps...

### 1.2. SSDLC là gì?
**SSDLC (Secure SDLC)** là SDLC có **tích hợp hoạt động bảo mật vào từng giai đoạn**, thay vì chỉ kiểm thử bảo mật (pentest) ở cuối dự án. Mục tiêu:

- Phát hiện và khắc phục lỗ hổng **sớm nhất có thể**.
- Giảm chi phí sửa lỗi. Chi phí sửa một lỗi tăng mạnh khi lỗi bị phát hiện càng muộn; sửa lúc thiết kế rẻ hơn nhiều so với sửa sau khi phát hành.
- Bảo mật trở thành **thuộc tính chất lượng** của sản phẩm, giống hiệu năng hay độ tin cậy.
- Đáp ứng yêu cầu pháp lý và tiêu chuẩn (ISO 27001, PCI DSS, NIST SSDF, EU Cyber Resilience Act...).

### 1.3. Các nguyên lý nền tảng
| Nguyên lý | Ý nghĩa |
|---|---|
| **Shift-left** | Đưa hoạt động bảo mật lên các giai đoạn đầu của vòng đời |
| **Security by Design** | Bảo mật là yêu cầu thiết kế ngay từ đầu, không phải "vá thêm" về sau |
| **Security by Default** | Cấu hình mặc định là cấu hình an toàn nhất (không có mật khẩu mặc định, bật MFA, tắt dịch vụ thừa) |
| **Defense in Depth** | Nhiều lớp phòng thủ độc lập; một lớp thất bại thì vẫn còn lớp khác |
| **Least Privilege** | Mỗi thành phần chỉ có quyền tối thiểu cần thiết |
| **Fail Securely** | Khi lỗi xảy ra, hệ thống chuyển về trạng thái an toàn (deny by default) |
| **Minimize Attack Surface** | Giảm số điểm vào, API, cổng, tính năng không cần thiết |
| **Separation of Duties** | Tách vai trò để không ai có toàn quyền một mình |
| **Complete Mediation** | Mọi truy cập đều phải được kiểm tra quyền |
| **Open Design** | Không dựa vào "security through obscurity" (nguyên lý Kerckhoffs) |
| **Zero Trust** | Không mặc định tin bất kỳ thành phần nào, kể cả trong mạng nội bộ |

> Các nguyên lý trên phần lớn bắt nguồn từ Saltzer & Schroeder (1975), *"The Protection of Information in Computer Systems"*.

### 1.4. CIA Triad và mở rộng
- **Confidentiality** (Bí mật), **Integrity** (Toàn vẹn), **Availability** (Sẵn sàng).
- Mở rộng thường dùng: **Authentication**, **Authorization**, **Non-repudiation** (chống chối bỏ), **Accountability/Auditability** (truy vết), **Privacy**.

---

## 2. Các giai đoạn của SSDLC và hoạt động bảo mật tương ứng

```
 ┌────────────┐  ┌──────────┐  ┌──────────────┐  ┌──────────┐  ┌────────────┐  ┌───────────────┐
 │ 1.Yêu cầu  │→ │2.Thiết kế│→ │3.Lập trình   │→ │4.Kiểm thử│→ │5.Triển khai│→ │6.Vận hành &   │
 │ Requirement│  │  Design  │  │Implementation│  │  Testing │  │  Release   │  │ Bảo trì       │
 └────────────┘  └──────────┘  └──────────────┘  └──────────┘  └────────────┘  └───────────────┘
  Security req.   Threat model   Secure coding    SAST/DAST/     Hardening,      Monitoring,
  Abuse cases     Security arch  Code review      IAST/SCA       SBOM, ký số,    Vuln mgmt,
  Risk assess.    Design review  SAST trong IDE   Fuzzing,       Secrets mgmt,   Incident resp.,
  Compliance      Crypto choice  Dependency mgmt  Pentest        IaC scanning    Patch, PSIRT
         ▲                                                                              │
         └────────────────────── Phản hồi (lessons learned, lỗ hổng mới) ───────────────┘
```

### 2.1. Giai đoạn 1 – Thu thập yêu cầu (Requirements)
**Mục tiêu:** xác định *cần bảo vệ cái gì, khỏi ai, ở mức độ nào*.

- **Yêu cầu bảo mật chức năng**: xác thực, phân quyền, mã hóa, ghi log, quản lý phiên...
- **Yêu cầu bảo mật phi chức năng**: tuân thủ (GDPR, PCI DSS, HIPAA, Nghị định 13/2023/NĐ-CP về bảo vệ dữ liệu cá nhân), SLA về vá lỗi.
- **Phân loại dữ liệu** (công khai / nội bộ / mật / tối mật) và **đánh giá rủi ro** ban đầu.
- **Abuse case / Misuse case**: mô tả hành vi kẻ tấn công, đối lập với use case. Ví dụ: *"Kẻ tấn công thử 10.000 mật khẩu cho một tài khoản"* → yêu cầu rate limiting và khóa tài khoản.
- **Công cụ/tiêu chuẩn tham chiếu**: **OWASP ASVS** (Application Security Verification Standard, 3 cấp L1–L3), OWASP MASVS (cho ứng dụng di động).
- **Security bug bar**: định nghĩa mức nghiêm trọng nào thì chặn phát hành.

### 2.2. Giai đoạn 2 – Thiết kế (Design)
**Mục tiêu:** tìm lỗi thiết kế trước khi viết code. Lỗi thiết kế thường không thể vá bằng code.

**Threat Modeling (Mô hình hóa mối đe dọa)** là hoạt động cốt lõi, trả lời 4 câu hỏi (theo Threat Modeling Manifesto):
1. Chúng ta đang xây dựng gì? (vẽ **DFD – Data Flow Diagram**, xác định **trust boundary**)
2. Điều gì có thể sai?
3. Chúng ta sẽ làm gì với nó?
4. Chúng ta đã làm đủ tốt chưa?

**Phương pháp STRIDE** (Microsoft):

| Mối đe dọa | Vi phạm thuộc tính | Ví dụ | Biện pháp |
|---|---|---|---|
| **S**poofing (giả mạo) | Authentication | Đánh cắp session, giả mạo token | MFA, ký token, mTLS |
| **T**ampering (sửa đổi) | Integrity | Sửa tham số giá trong request | Chữ ký số, HMAC, kiểm tra phía server |
| **R**epudiation (chối bỏ) | Non-repudiation | Người dùng chối đã thực hiện giao dịch | Audit log chống sửa đổi |
| **I**nformation disclosure (lộ thông tin) | Confidentiality | Lộ stack trace, IDOR | Mã hóa, kiểm soát truy cập |
| **D**enial of Service | Availability | Flood API | Rate limiting, auto-scaling |
| **E**levation of Privilege | Authorization | User thường gọi API admin | RBAC/ABAC, least privilege |

**Các phương pháp khác:**
- **PASTA** (Process for Attack Simulation and Threat Analysis): 7 bước, hướng rủi ro kinh doanh.
- **LINDDUN**: tập trung vào quyền riêng tư (privacy).
- **Attack Tree**: cây mục tiêu tấn công và các nhánh cách thực hiện.
- **DREAD** (Damage, Reproducibility, Exploitability, Affected users, Discoverability): chấm điểm rủi ro, hiện ít dùng vì mang tính chủ quan.
- **MITRE ATT&CK / CAPEC**: thư viện kỹ thuật và mẫu tấn công để tham chiếu.
- **Công cụ**: Microsoft Threat Modeling Tool, OWASP Threat Dragon, OWASP pytm, IriusRisk.

**Hoạt động khác:** review kiến trúc bảo mật, chọn thuật toán mật mã (AES-GCM, ChaCha20-Poly1305, Argon2/bcrypt cho mật khẩu, chuẩn bị chuyển sang mật mã hậu lượng tử **ML-KEM/ML-DSA – NIST FIPS 203/204, 2024**), thiết kế quản lý khóa và secret.

### 2.3. Giai đoạn 3 – Lập trình (Implementation)
- **Chuẩn lập trình an toàn**: OWASP Secure Coding Practices, SEI CERT Coding Standards (C, C++, Java), MISRA (nhúng/ô tô).
- **Tránh các lớp lỗi phổ biến**: theo **OWASP Top 10** (Web), **OWASP API Security Top 10 (2023)**, **OWASP Top 10 for LLM Applications**, **CWE Top 25 Most Dangerous Software Weaknesses** (MITRE, cập nhật hằng năm).
- **Kiểm tra đầu vào và mã hóa đầu ra**: dùng prepared statement (chống SQLi), output encoding theo ngữ cảnh (chống XSS), allowlist thay cho denylist.
- **Ngôn ngữ an toàn bộ nhớ** (Rust, Go, Java, C#...): được CISA/NSA khuyến nghị cho mã mới, vì lỗi an toàn bộ nhớ chiếm khoảng 70% lỗ hổng nghiêm trọng theo số liệu Microsoft và Google Chromium.
- **SAST trong IDE và pre-commit hook**: Semgrep, SonarLint, CodeQL.
- **Secret scanning**: gitleaks, trufflehog. Không commit khóa, mật khẩu, token.
- **Peer code review** có checklist bảo mật.
- **Quản lý thư viện phụ thuộc**: pin phiên bản, dùng lockfile, kiểm tra nguồn gốc gói (chống typosquatting và dependency confusion).
- **Lưu ý với AI coding assistant**: nghiên cứu *"Do Users Write More Insecure Code with AI Assistants?"* (CCS 2023) cho thấy người dùng trợ lý AI viết code kém an toàn hơn nhưng lại tự tin hơn. Code sinh bởi AI phải được review và quét như code thường.

### 2.4. Giai đoạn 4 – Kiểm thử (Testing / Verification)

| Kỹ thuật | Mô tả | Ưu điểm | Hạn chế | Công cụ ví dụ |
|---|---|---|---|---|
| **SAST** (Static AST) | Phân tích mã nguồn/bytecode không cần chạy | Sớm, chỉ rõ dòng code | Nhiều false positive, không thấy lỗi runtime/cấu hình | CodeQL, Semgrep, SonarQube, Checkmarx, Fortify |
| **DAST** (Dynamic AST) | Kiểm thử hộp đen trên ứng dụng đang chạy | Ít false positive, thấy lỗi cấu hình | Muộn, không chỉ ra dòng code, độ phủ thấp | OWASP ZAP, Burp Suite, Nuclei |
| **IAST** (Interactive AST) | Agent bên trong ứng dụng theo dõi khi chạy test | Chính xác, có ngữ cảnh | Phụ thuộc ngôn ngữ/runtime, ảnh hưởng hiệu năng | Contrast Security, Seeker |
| **SCA** (Software Composition Analysis) | Tìm CVE trong thư viện bên thứ ba, kiểm tra license | Tự động, nhanh | Chỉ phát hiện lỗi đã biết | Dependabot, Snyk, OWASP Dependency-Check, Trivy, Grype |
| **Fuzzing** | Sinh đầu vào bất thường/ngẫu nhiên để gây crash | Tìm lỗi bộ nhớ, lỗi parser rất tốt | Cần harness, tốn tài nguyên | AFL++, libFuzzer, OSS-Fuzz, Fuzz4All (LLM) |
| **Pentest** | Chuyên gia mô phỏng tấn công thực tế | Tìm lỗi logic nghiệp vụ, chuỗi khai thác | Đắt, theo thời điểm | Thủ công + Burp, Metasploit |
| **Container/IaC scanning** | Quét image và Terraform/K8s manifest | Phát hiện cấu hình sai | Chỉ áp dụng cho hạ tầng | Trivy, Checkov, tfsec, kube-bench |

**Liên hệ nghiên cứu:**
- *"False negative – that one is going to kill you"* (IEEE S&P 2024, Distinguished Paper): khảo sát góc nhìn của doanh nghiệp về SAST, cho thấy false negative và độ tin cậy của công cụ là mối lo lớn.
- *SoK: Prudent Evaluation Practices for Fuzzing* (IEEE S&P 2024): hướng dẫn đánh giá fuzzing một cách đúng đắn.
- *TitanFuzz* (ISSTA 2023), *Fuzz4All* (ICSE 2024): dùng LLM để sinh đầu vào fuzzing.

### 2.5. Giai đoạn 5 – Triển khai / Phát hành (Release & Deployment)
- **Final Security Review (FSR)**: rà soát toàn bộ, xác nhận không còn lỗi vượt *bug bar*.
- **Hardening** máy chủ, container, cloud theo CIS Benchmarks.
- **Quản lý secret**: HashiCorp Vault, AWS/GCP/Azure Secrets Manager. Không lưu secret trong biến môi trường build log hay image.
- **Bảo mật chuỗi cung ứng phần mềm (Software Supply Chain)**:
  - **SBOM** (Software Bill of Materials): định dạng SPDX, CycloneDX.
  - **SLSA** (Supply-chain Levels for Software Artifacts): các cấp độ đảm bảo tính toàn vẹn của quá trình build.
  - **Ký số artifact**: Sigstore/cosign, in-toto attestation.
  - **Bảo vệ CI/CD**: branch protection, review bắt buộc, runner cô lập, token quyền tối thiểu. Liên hệ: *Rethinking Trust in Forge-Based Git Security* (NDSS 2025).
  - Bài học thực tế: SolarWinds (2020), Log4Shell (2021), backdoor XZ Utils (CVE-2024-3094, 2024).
- **Incident Response Plan** sẵn sàng trước khi phát hành.

### 2.6. Giai đoạn 6 – Vận hành và Bảo trì (Operations & Maintenance)
- **Giám sát và phát hiện**: log tập trung, SIEM, WAF, RASP, EDR.
- **Quản lý lỗ hổng**: theo dõi CVE, chấm điểm bằng **CVSS v4.0** (FIRST, 2023), ưu tiên theo **EPSS** (khả năng bị khai thác) và **CISA KEV** (danh sách lỗ hổng đang bị khai thác thực tế).
- **Patch management** với SLA theo mức nghiêm trọng (ví dụ Critical ≤ 7 ngày).
- **PSIRT** và **Vulnerability Disclosure Policy** / bug bounty, `security.txt` (RFC 9116).
- **Ứng cứu sự cố** theo NIST SP 800-61; **post-mortem** và đưa bài học quay lại giai đoạn Yêu cầu/Thiết kế.
- **Ngừng hỗ trợ (decommission)**: xóa dữ liệu an toàn, thu hồi khóa, chứng chỉ, tài khoản.

---

## 3. Các framework và mô hình SSDLC phổ biến

### 3.1. Microsoft SDL (Security Development Lifecycle)
- Ra đời năm 2004, sau sáng kiến *Trustworthy Computing* (2002) của Bill Gates.
- Các nhóm thực hành chính: **Training → Requirements → Design → Implementation → Verification → Release → Response**.
- Thực hành tiêu biểu: đào tạo bảo mật bắt buộc, threat modeling, dùng công cụ được phê duyệt, cấm các hàm không an toàn (ví dụ `strcpy`), SAST/DAST, fuzzing, kế hoạch ứng cứu sự cố.

### 3.2. NIST SSDF – Secure Software Development Framework (SP 800-218)
- NIST SP 800-218 v1.1 (2022). Được Sắc lệnh Hành pháp Mỹ **EO 14028** (2021) yêu cầu áp dụng cho phần mềm bán cho chính phủ Mỹ.
- 4 nhóm thực hành:

| Nhóm | Ý nghĩa | Ví dụ |
|---|---|---|
| **PO** – Prepare the Organization | Chuẩn bị con người, quy trình, công nghệ | Định nghĩa yêu cầu bảo mật, vai trò, toolchain |
| **PS** – Protect the Software | Bảo vệ mã nguồn và artifact khỏi bị can thiệp | Kiểm soát truy cập repo, ký số bản phát hành |
| **PW** – Produce Well-Secured Software | Tạo phần mềm ít lỗ hổng | Threat modeling, secure coding, review, test |
| **RV** – Respond to Vulnerabilities | Phản ứng với lỗ hổng | Tiếp nhận báo cáo, phân tích nguyên nhân gốc, vá lỗi |

- **SP 800-218A** (2024): bổ sung thực hành cho phát triển mô hình AI tạo sinh.

### 3.3. OWASP SAMM – Software Assurance Maturity Model (v2)
- Mô hình đánh giá **mức trưởng thành**, gồm **5 chức năng nghiệp vụ × 3 thực hành**, mỗi thực hành có 3 cấp độ trưởng thành:
  - **Governance**: Strategy & Metrics, Policy & Compliance, Education & Guidance
  - **Design**: Threat Assessment, Security Requirements, Security Architecture
  - **Implementation**: Secure Build, Secure Deployment, Defect Management
  - **Verification**: Architecture Assessment, Requirements-driven Testing, Security Testing
  - **Operations**: Incident Management, Environment Management, Operational Management
- Mã nguồn mở, có công cụ tự đánh giá; phù hợp để lập lộ trình cải tiến.

### 3.4. BSIMM – Building Security In Maturity Model
- Mô hình **mô tả** (descriptive): khảo sát thực tế các tổ chức để thống kê họ *đang làm gì*, không quy định họ *nên làm gì*.
- 4 lĩnh vực: Governance, Intelligence, SSDL Touchpoints, Deployment, chia thành 12 thực hành. Dùng để so sánh (benchmark) với các tổ chức khác.

### 3.5. Các tiêu chuẩn/khung khác
- **ISO/IEC 27034**: Application Security.
- **ISO/IEC 27001:2022**, control **8.25 – Secure development life cycle** và các control 8.26–8.29 liên quan.
- **IEC 62443-4-1**: vòng đời phát triển an toàn cho hệ thống điều khiển công nghiệp (ICS/OT).
- **PCI Secure Software Standard**: cho phần mềm thanh toán.
- **CISA Secure by Design** (2023) và *Secure by Design Pledge* (2024).
- **EU Cyber Resilience Act** (có hiệu lực từ 12/2024, nghĩa vụ áp dụng dần đến 2027): bắt buộc yêu cầu bảo mật và xử lý lỗ hổng cho sản phẩm có thành phần số bán tại EU.

### 3.6. Bối cảnh Việt Nam
- **Luật An toàn thông tin mạng 2015**, **Luật An ninh mạng 2018**.
- **Nghị định 85/2016/NĐ-CP** và **TCVN 11930:2017**: bảo đảm an toàn hệ thống thông tin theo 5 cấp độ, có yêu cầu về an toàn trong phát triển phần mềm.
- **Nghị định 13/2023/NĐ-CP** về bảo vệ dữ liệu cá nhân.
- *Lưu ý: khung pháp lý đang được cập nhật; cần kiểm tra văn bản hiện hành trước khi trích dẫn.*

---

## 4. DevSecOps – SSDLC trong môi trường Agile/DevOps

**DevSecOps** = Development + Security + Operations: tự động hóa các kiểm tra bảo mật trong pipeline CI/CD để giữ được tốc độ phát hành nhanh.

```
 Plan ──► Code ──► Build ──► Test ──► Release ──► Deploy ──► Operate ──► Monitor
  │        │        │         │         │          │          │           │
 Threat   IDE SAST  SAST      DAST      Ký số      IaC scan   RASP/WAF    SIEM
 model    Secret    SCA       IAST      SBOM       Policy-as- Runtime     Alert →
 Security scan     Container Fuzzing   Gate       code (OPA) protection  Backlog
 stories  Pre-commit scan              bug bar
```

**Nguyên tắc triển khai:**
- **Security as Code / Policy as Code**: viết quy tắc bảo mật dưới dạng code (OPA/Rego, Kyverno, Semgrep rules).
- **Quality gate**: build thất bại khi có lỗi Critical/High mới.
- **Security Champions**: mỗi nhóm phát triển có một thành viên được đào tạo thêm về bảo mật, làm cầu nối với đội bảo mật.
- **Phản hồi nhanh cho lập trình viên**: kết quả quét hiện ngay trong pull request, có hướng dẫn sửa.
- **Giảm nhiễu**: tinh chỉnh quy tắc, xử lý false positive để lập trình viên không bỏ qua cảnh báo (*alert fatigue*).
- **Tích hợp vào Agile**: security user story, abuse case trong backlog, threat modeling theo từng tính năng ở sprint planning, *Definition of Done* có tiêu chí bảo mật.

---

## 5. Đo lường hiệu quả SSDLC (Metrics)

| Chỉ số | Ý nghĩa |
|---|---|
| Mật độ lỗ hổng (vulns / KLOC) | Chất lượng code về mặt bảo mật |
| **MTTR** (Mean Time To Remediate) theo mức nghiêm trọng | Tốc độ khắc phục |
| Tỷ lệ lỗ hổng phát hiện trước khi phát hành / sau khi phát hành | Hiệu quả shift-left |
| Tỷ lệ dự án có threat model cập nhật | Độ phủ của hoạt động thiết kế |
| Độ phủ SAST/SCA trên các repository | Độ phủ công cụ |
| Tỷ lệ false positive | Chất lượng công cụ, mức độ nhiễu |
| Số lượng dependency có CVE đã biết | Rủi ro chuỗi cung ứng |
| Tỷ lệ lập trình viên hoàn thành đào tạo bảo mật | Năng lực con người |
| Mức trưởng thành SAMM qua từng năm | Tiến bộ ở cấp tổ chức |

---

## 6. SSDLC cho hệ thống có AI/LLM (xu hướng 2023 – 2026)

Hệ thống tích hợp LLM tạo ra các lớp rủi ro mới, cần bổ sung vào từng giai đoạn:

| Giai đoạn | Rủi ro / Hoạt động bổ sung |
|---|---|
| Yêu cầu | Xác định phạm vi hành động của agent, dữ liệu được phép đưa vào prompt, chính sách nội dung |
| Thiết kế | Threat model cho **prompt injection trực tiếp và gián tiếp**, tool/plugin, RAG data source; cô lập agent (ví dụ IsolateGPT, NDSS 2025); nguyên tắc *human-in-the-loop* cho hành động nhạy cảm |
| Lập trình | Không tin output của LLM (coi như input không tin cậy); tách *instruction* và *data* (StruQ, USENIX Security 2025); giới hạn quyền của tool |
| Kiểm thử | Red-teaming, đánh giá jailbreak, benchmark prompt injection (USENIX Security 2024, AgentDojo NeurIPS 2024), phát hiện injection (DataSentinel, IEEE S&P 2025) |
| Triển khai | Kiểm tra nguồn gốc và tính toàn vẹn mô hình (định dạng pickle không an toàn → dùng safetensors; *On the (In)Security of Loading ML Models*, IEEE S&P 2026), AI-BOM / ML-BOM |
| Vận hành | Giám sát hành vi bất thường, rate limit, log prompt/response, quy trình xử lý sự cố riêng cho AI |

**Tham chiếu:** OWASP Top 10 for LLM Applications, MITRE ATLAS, NIST AI RMF (AI 100-1), NIST SP 800-218A, ISO/IEC 42001 (hệ thống quản lý AI).

---

## 7. So sánh tóm tắt các framework

| Tiêu chí | Microsoft SDL | NIST SSDF | OWASP SAMM | BSIMM |
|---|---|---|---|---|
| Loại | Quy trình (prescriptive) | Bộ thực hành ở mức cao | Mô hình trưởng thành (prescriptive) | Mô hình trưởng thành (descriptive) |
| Nguồn gốc | Microsoft, 2004 | NIST, 2022 (v1.1) | OWASP, v2 năm 2020 | Cigital/Synopsys (nay là Black Duck), 2008 |
| Mức chi tiết | Cao, cụ thể theo giai đoạn | Trung bình, ánh xạ sang các framework khác | Cao, có 3 cấp cho mỗi thực hành | Danh mục hoạt động quan sát được |
| Chi phí | Miễn phí | Miễn phí | Miễn phí, mã nguồn mở | Báo cáo miễn phí, đánh giá có phí |
| Phù hợp | Tổ chức muốn có quy trình mẫu | Tuân thủ (chính phủ Mỹ, chuỗi cung ứng) | Tự đánh giá và lập lộ trình | So sánh với doanh nghiệp cùng ngành |

---

## 8. Ví dụ áp dụng: Ứng dụng Web đăng nhập + thanh toán

1. **Yêu cầu**: ASVS L2; MFA cho thanh toán; mã hóa dữ liệu thẻ theo PCI DSS; abuse case: credential stuffing, sửa giá trong giỏ hàng.
2. **Thiết kế**: DFD với trust boundary giữa Browser ↔ API Gateway ↔ Service ↔ DB. STRIDE phát hiện:
   - *Tampering* tham số `price` → server tự tính giá từ DB, không tin client.
   - *Spoofing* JWT → ký bằng RS256/EdDSA, kiểm tra `alg`, thời hạn ngắn, có refresh token rotation.
   - *Information disclosure* → không trả stack trace, dùng ID khó đoán và kiểm tra quyền sở hữu (chống IDOR).
3. **Lập trình**: ORM/prepared statement; bcrypt/Argon2id cho mật khẩu; CSRF token, cookie `HttpOnly; Secure; SameSite`; CSP header.
4. **Kiểm thử**: Semgrep + CodeQL trong CI; Dependabot/Trivy; OWASP ZAP baseline scan trên staging; pentest trước go-live.
5. **Triển khai**: SBOM CycloneDX, ký image bằng cosign, secret trong Vault, WAF trước API.
6. **Vận hành**: cảnh báo đăng nhập bất thường, SLA vá Critical trong 7 ngày, chương trình bug bounty.

---

## 9. Tài liệu tham khảo

- Microsoft SDL: https://www.microsoft.com/en-us/securityengineering/sdl
- NIST SP 800-218 (SSDF): https://csrc.nist.gov/pubs/sp/800/218/final
- NIST SP 800-218A: https://csrc.nist.gov/pubs/sp/800/218/a/final
- OWASP SAMM: https://owaspsamm.org
- BSIMM: https://www.blackduck.com/services/security-program/bsimm-maturity-model.html
- OWASP ASVS: https://owasp.org/www-project-application-security-verification-standard/
- OWASP Top 10: https://owasp.org/www-project-top-ten/
- OWASP Top 10 for LLM Applications: https://genai.owasp.org
- OWASP Threat Modeling Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html
- Threat Modeling Manifesto: https://www.threatmodelingmanifesto.org
- CWE Top 25: https://cwe.mitre.org/top25/
- SLSA: https://slsa.dev
- CISA Secure by Design: https://www.cisa.gov/securebydesign
- FIRST CVSS v4.0: https://www.first.org/cvss/v4-0/
- Saltzer, J. H., & Schroeder, M. D. (1975). *The Protection of Information in Computer Systems*. Proceedings of the IEEE, 63(9).
- Shostack, A. (2014). *Threat Modeling: Designing for Security*. Wiley.
- Howard, M., & Lipner, S. (2006). *The Security Development Lifecycle*. Microsoft Press.
- McGraw, G. (2006). *Software Security: Building Security In*. Addison-Wesley.
