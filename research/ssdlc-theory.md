# Lý thuyết SSDLC – Secure Software Development Life Cycle

> Môn: An toàn ứng dụng và hệ thống – NT2201.26.2.CH.01
> Tài liệu liên quan: [Tổng hợp bài báo nghiên cứu ATTT 2023 – 2026](infosec-papers-2023-2026.md)
> Cập nhật 23/12/2026: đã đối chiếu và sửa theo kết quả kiểm chứng của bộ tài liệu chi tiết bên dưới.

## Bộ tài liệu chi tiết

File này là **bản tổng quan**. Nội dung chuyên sâu, có trích nguồn và đã qua kiểm định độc lập, nằm trong thư mục [`ssdlc/`](ssdlc/):

| # | Chủ đề | File |
|---|---|---|
| 01 | Frameworks & tiêu chuẩn: Microsoft SDL, NIST SSDF, OWASP SAMM, BSIMM, ISO 27001/27034, IEC 62443-4-1, PCI SSF, CISA Secure by Design | [01-frameworks-standards.md](ssdlc/01-frameworks-standards.md) |
| 02 | Yêu cầu & Thiết kế: ASVS/MASVS, abuse case, threat modeling (STRIDE, PASTA, LINDDUN...), nguyên lý thiết kế, lựa chọn mật mã | [02-requirements-design.md](ssdlc/02-requirements-design.md) |
| 03 | Lập trình & Kiểm thử: OWASP Top 10:2025, API Top 10, CWE Top 25, memory safety, SAST/DAST/IAST/SCA/fuzzing/pentest | [03-implementation-testing.md](ssdlc/03-implementation-testing.md) |
| 04 | Phát hành, chuỗi cung ứng & vận hành: SBOM, SLSA, Sigstore, case study, CVSS/EPSS/KEV, IR, disclosure | [04-release-supply-chain-operations.md](ssdlc/04-release-supply-chain-operations.md) |
| 05 | DevSecOps & đo lường: pipeline CI/CD mẫu, policy as code, Security Champions, metrics, DORA, DSOMM | [05-devsecops-metrics.md](ssdlc/05-devsecops-metrics.md) |
| 06 | SSDLC cho hệ thống AI/LLM: OWASP LLM/Agentic Top 10, MITRE ATLAS, NIST AI, threat model LLM | [06-ai-llm-secure-development.md](ssdlc/06-ai-llm-secure-development.md) |
| 07 | Pháp lý & tuân thủ: Mỹ, EU (CRA, NIS2, AI Act), PCI DSS, Việt Nam | [07-regulations-compliance.md](ssdlc/07-regulations-compliance.md) |
| 08 | Threat modeling thực hành: quy trình & workshop, Trike/hTMM/PnG/Kill Chain, OWASP Risk Rating, FAIR, pytm/Threagile, nghiên cứu thực nghiệm | [08-threat-modeling-practice.md](ssdlc/08-threat-modeling-practice.md) |
| 09 | Threat modeling theo loại hệ thống: Cloud/K8s, API, Mobile, IoT/OT/ô tô (TARA), AI agent/MCP, CI/CD; 2 ví dụ hoàn chỉnh | [09-threat-modeling-domains.md](ssdlc/09-threat-modeling-domains.md) |
| 10 | Trust boundary, attack surface & vulnerability: loại boundary, Zero Trust, CWE/CVE/CAPEC, vòng đời lỗ hổng, bảng boundary → CWE → CVE | [10-trust-boundary-vulnerability.md](ssdlc/10-trust-boundary-vulnerability.md) |
| 11 | STRIDE & cây tấn công chuyên sâu: S/T/R/I/D/E chi tiết, per-element vs per-interaction, ví dụ mobile banking, định lượng attack tree, ADTree, bài tập | [11-stride-attack-trees.md](ssdlc/11-stride-attack-trees.md) |
| 12 | Threat statement: threat grammar của AWS Threat Composer, tiêu chí chất lượng, truy vết sang ASVS/test, thư viện 36 statement mẫu | [12-threat-statement.md](ssdlc/12-threat-statement.md) |

---

## 1. Khái niệm

### 1.1. SDLC là gì?
**SDLC (Software Development Life Cycle)** là quy trình có cấu trúc để xây dựng phần mềm, thường gồm các giai đoạn: thu thập yêu cầu → thiết kế → lập trình → kiểm thử → triển khai → vận hành và bảo trì. Có thể áp dụng theo mô hình Waterfall, V-Model, Spiral, Agile/Scrum, DevOps...

### 1.2. SSDLC là gì?
**SSDLC (Secure SDLC)** là SDLC có **tích hợp hoạt động bảo mật vào từng giai đoạn**, thay vì chỉ kiểm thử bảo mật (pentest) ở cuối dự án. Mục tiêu:

- Phát hiện và khắc phục lỗ hổng **sớm nhất có thể**.
- Giảm chi phí và rủi ro khi sửa lỗi. Lỗi thiết kế phát hiện muộn thường khó sửa, và lỗ hổng đã phát hành thì gây thiệt hại thực tế. *Lưu ý:* con số "sửa sau phát hành đắt gấp 100 lần" thường gán cho "IBM Systems Sciences Institute" không truy được nguồn gốc, và Menzies et al. (EMSE 2017, 171 dự án) không tìm thấy "delayed issue effect" nhất quán. Không nên trích con số này như một sự thật (xem [05](ssdlc/05-devsecops-metrics.md)).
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

> **Nguồn gốc:** chỉ một số nguyên lý trên đến từ Saltzer & Schroeder (1975), *"The Protection of Information in Computer Systems"*: Least Privilege, Complete Mediation, Open Design và Fail-safe defaults (≈ Fail Securely). Bốn nguyên lý gốc còn lại của hai tác giả là **Economy of mechanism**, **Separation of privilege**, **Least common mechanism** và **Psychological acceptability**. Các khái niệm Shift-left, Security by Default, Defense in Depth, Separation of Duties, Minimize Attack Surface và Zero Trust đến từ thực tiễn và các nguồn sau này (xem [02](ssdlc/02-requirements-design.md)).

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
- **Yêu cầu bảo mật phi chức năng**: tuân thủ (GDPR, PCI DSS, HIPAA, Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 và Nghị định 356/2025/NĐ-CP), SLA về vá lỗi.
- **Phân loại dữ liệu** (công khai / nội bộ / mật / tối mật) và **đánh giá rủi ro** ban đầu.
- **Abuse case / Misuse case**: mô tả hành vi kẻ tấn công, đối lập với use case. Ví dụ: *"Kẻ tấn công thử 10.000 mật khẩu cho một tài khoản"* → yêu cầu rate limiting và khóa tài khoản.
- **Công cụ/tiêu chuẩn tham chiếu**: **OWASP ASVS 5.0.0** (Application Security Verification Standard, phát hành 30/05/2025, 17 chương, khoảng 345 yêu cầu, 3 level L1–L3; từ v5 các level được xếp theo mức ưu tiên, L2 là mục tiêu cho đa số ứng dụng), **OWASP MASVS v2.1.0** cho ứng dụng di động (không còn chia level; L1/L2/R chuyển sang MAS Testing Profiles; có thêm nhóm MASVS-PRIVACY).
- **Security bug bar**: định nghĩa mức nghiêm trọng nào thì chặn phát hành.

### 2.2. Giai đoạn 2 – Thiết kế (Design)
**Mục tiêu:** tìm lỗi thiết kế trước khi viết code. Lỗi thiết kế thường không thể vá bằng code.

**Threat Modeling (Mô hình hóa mối đe dọa)** là hoạt động cốt lõi (chuyên sâu trong các file [08](ssdlc/08-threat-modeling-practice.md)–[12](ssdlc/12-threat-statement.md)), trả lời 4 câu hỏi (theo Threat Modeling Manifesto):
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

**Hoạt động khác:** review kiến trúc bảo mật, chọn thuật toán mật mã (AES-GCM, ChaCha20-Poly1305; băm mật khẩu ưu tiên **Argon2id** với m=19 MiB, t=2, p=1 theo OWASP, bcrypt chỉ cho hệ thống cũ với cost ≥ 10 và lưu ý giới hạn 72 byte), thiết kế quản lý khóa và secret, và **crypto agility** để chuyển sang mật mã hậu lượng tử: **FIPS 203 (ML-KEM), FIPS 204 (ML-DSA), FIPS 205 (SLH-DSA)** được phê duyệt ngày 13/08/2024. **NIST IR 8547** (bản final 27/10/2026) đặt lộ trình RSA/ECDSA/EdDSA/DH/ECDH bị *deprecated* sau 2030 và *disallowed* sau 2035.

### 2.3. Giai đoạn 3 – Lập trình (Implementation)
- **Chuẩn lập trình an toàn**: OWASP Developer Guide và OWASP Top 10 Proactive Controls 2024 (*OWASP Secure Coding Practices Quick Reference* đã được archive, nội dung chuyển vào Developer Guide), SEI CERT Coding Standards (C, C++, Java), MISRA (nhúng/ô tô).
- **Tránh các lớp lỗi phổ biến**: theo **OWASP Top 10:2025** (Web; hai mục mới là *A03 Software Supply Chain Failures* và *A10 Mishandling of Exceptional Conditions*, SSRF được gộp vào A01), **OWASP API Security Top 10 (2023)**, **OWASP Top 10 for LLM Applications**, **CWE Top 25 Most Dangerous Software Weaknesses** (MITRE, cập nhật hằng năm; bản mới nhất 2026).
- **Kiểm tra đầu vào và mã hóa đầu ra**: dùng prepared statement (chống SQLi), output encoding theo ngữ cảnh (chống XSS), allowlist thay cho denylist.
- **Ngôn ngữ an toàn bộ nhớ** (Rust, Go, Java, C#...): được CISA/NSA khuyến nghị cho mã mới. Số liệu gốc: khoảng 70% số lỗ hổng Microsoft cấp CVE mỗi năm (MSRC, 2019) và khoảng 70% lỗi bảo mật mức high/critical của Chromium là lỗi an toàn bộ nhớ. Ở Android, tỷ lệ lỗ hổng memory safety giảm từ 76% (2019) xuống 24% (2024) và dưới 20% (2025) nhờ viết mã mới bằng ngôn ngữ an toàn bộ nhớ (xem [03](ssdlc/03-implementation-testing.md)).
- **SAST trong IDE và pre-commit hook**: Semgrep/Opengrep, SonarQube for IDE (tên cũ SonarLint, đổi tên 10/2024), CodeQL (lưu ý: dùng CodeQL cho repo private cần license thương mại).
- **Secret scanning**: gitleaks, trufflehog. Không commit khóa, mật khẩu, token.
- **Peer code review** có checklist bảo mật.
- **Quản lý thư viện phụ thuộc**: pin phiên bản, dùng lockfile, kiểm tra nguồn gốc gói (chống typosquatting và dependency confusion).
- **Lưu ý với AI coding assistant**: nghiên cứu *"Do Users Write More Insecure Code with AI Assistants?"* (CCS 2023) cho thấy người dùng trợ lý AI viết code kém an toàn hơn nhưng lại tự tin hơn. Code sinh bởi AI phải được review và quét như code thường.

### 2.4. Giai đoạn 4 – Kiểm thử (Testing / Verification)

| Kỹ thuật | Mô tả | Ưu điểm | Hạn chế | Công cụ ví dụ |
|---|---|---|---|---|
| **SAST** (Static AST) | Phân tích mã nguồn/bytecode không cần chạy | Sớm, chỉ rõ dòng code | Nhiều false positive, không thấy lỗi runtime/cấu hình | CodeQL, Semgrep, SonarQube, Checkmarx, Fortify |
| **DAST** (Dynamic AST) | Kiểm thử hộp đen trên ứng dụng đang chạy | Ít false positive, thấy lỗi cấu hình | Muộn, không chỉ ra dòng code, độ phủ thấp | ZAP (nay là *ZAP by Checkmarx*, đã rời OWASP), Burp Suite, Nuclei |
| **IAST** (Interactive AST) | Agent bên trong ứng dụng theo dõi khi chạy test | Chính xác, có ngữ cảnh | Phụ thuộc ngôn ngữ/runtime, ảnh hưởng hiệu năng | Contrast Security, Seeker |
| **RASP** (Runtime Application Self-Protection) | Agent trong runtime chặn tấn công khi đang chạy production | Bảo vệ ngay cả khi chưa vá | Không thay thế sửa lỗi, ảnh hưởng hiệu năng | Contrast Protect, OpenRASP |
| **SCA** (Software Composition Analysis) | Tìm CVE trong thư viện bên thứ ba, kiểm tra license | Tự động, nhanh | Chỉ phát hiện lỗi đã biết | Dependabot, Snyk, OWASP Dependency-Check, Trivy, Grype |
| **Fuzzing** | Sinh đầu vào bất thường/ngẫu nhiên để gây crash | Tìm lỗi bộ nhớ, lỗi parser rất tốt | Cần harness, tốn tài nguyên | AFL++, libFuzzer, OSS-Fuzz, Fuzz4All (LLM) |
| **Pentest** | Chuyên gia mô phỏng tấn công thực tế | Tìm lỗi logic nghiệp vụ, chuỗi khai thác | Đắt, theo thời điểm | Thủ công + Burp, Metasploit |
| **Container/IaC scanning** | Quét image và Terraform/K8s manifest | Phát hiện cấu hình sai | Chỉ áp dụng cho hạ tầng | Trivy, Checkov, tfsec, kube-bench |

**Liên hệ nghiên cứu:**
- *"False negative – that one is going to kill you"* (IEEE S&P 2024, Distinguished Paper): khảo sát góc nhìn của doanh nghiệp về SAST, cho thấy false negative và độ tin cậy của công cụ là mối lo lớn.
- *SoK: Prudent Evaluation Practices for Fuzzing* (IEEE S&P 2024): hướng dẫn đánh giá fuzzing một cách đúng đắn.
- *TitanFuzz* (ISSTA 2023), *Fuzz4All* (ICSE 2024): dùng LLM để sinh đầu vào fuzzing.
- *Vulnerability Detection with Code Language Models: How Far Are We?* (PrimeVul, ICSE 2025): khi đánh giá trên dữ liệu thực tế, F1 của mô hình phát hiện lỗ hổng giảm mạnh so với các benchmark cũ.

### 2.5. Giai đoạn 5 – Triển khai / Phát hành (Release & Deployment)
- **Final Security Review (FSR)**: rà soát toàn bộ, xác nhận không còn lỗi vượt *bug bar*.
- **Hardening** máy chủ, container, cloud theo CIS Benchmarks.
- **Quản lý secret**: HashiCorp Vault, AWS/GCP/Azure Secrets Manager. Không lưu secret trong biến môi trường build log hay image.
- **Bảo mật chuỗi cung ứng phần mềm (Software Supply Chain)**:
  - **SBOM** (Software Bill of Materials): định dạng SPDX 3.0.1, CycloneDX 1.7. CISA ban hành *2026 Minimum Elements for a SBOM* (29/07/2026, 17 trường dữ liệu như hash, license, tool, generation context, signature), thay cho bộ minimum elements NTIA 2021. Dùng kèm **VEX/CSAF** để thông báo một CVE có thực sự ảnh hưởng sản phẩm hay không.
  - **SLSA v1.2** (Supply-chain Levels for Software Artifacts, 24/11/2025): **Build Track** L0–L3 và **Source Track** mới (L1–L4), đảm bảo tính toàn vẹn của mã nguồn và quá trình build.
  - **Ký số artifact**: Sigstore/cosign, in-toto attestation.
  - **Bảo vệ CI/CD**: branch protection, review bắt buộc, runner cô lập, `permissions` tối thiểu và OIDC thay cho secret dài hạn, **pin GitHub Actions theo commit SHA** (bài học từ tj-actions/changed-files CVE-2025-30066 và sự cố trivy-action 03/2026). Liên hệ: *Rethinking Trust in Forge-Based Git Security* (NDSS 2025).
  - Bài học thực tế: SolarWinds (2020), Codecov (2021), Log4Shell (CVE-2021-44228), 3CX (2023), backdoor XZ Utils (CVE-2024-3094), tj-actions (2025), worm npm Shai-Hulud (2025). Phân tích chi tiết từng case trong [04](ssdlc/04-release-supply-chain-operations.md).
- **Incident Response Plan** sẵn sàng trước khi phát hành.

### 2.6. Giai đoạn 6 – Vận hành và Bảo trì (Operations & Maintenance)
- **Giám sát và phát hiện**: log tập trung, SIEM, WAF, RASP, EDR.
- **Quản lý lỗ hổng**: theo dõi CVE, chấm điểm bằng **CVSS v4.0** (FIRST, 01/11/2023; nhóm metric Base/Threat/Environmental/Supplemental, ký hiệu CVSS-B/BT/BE/BTE), ưu tiên theo **EPSS** (xác suất bị khai thác trong 30 ngày), **CISA KEV** (lỗ hổng đang bị khai thác thực tế) và **SSVC**. Với cơ quan liên bang Mỹ, CISA **BOD 26-04** (10/06/2026) chuyển hạn vá sang mô hình dựa trên rủi ro/SSVC. Lưu ý: từ 15/04/2026 NVD chỉ làm giàu dữ liệu (enrich) cho một phần CVE, vì vậy không nên phụ thuộc hoàn toàn vào NVD.
- **Patch management** với SLA theo mức nghiêm trọng (ví dụ nội bộ: Critical ≤ 7 ngày; đây là quy ước của từng tổ chức, không phải tiêu chuẩn).
- **PSIRT** và **Vulnerability Disclosure Policy** / bug bounty, `security.txt` (RFC 9116), theo ISO/IEC 29147 (công bố lỗ hổng) và ISO/IEC 30111 (xử lý lỗ hổng).
- **Ứng cứu sự cố** theo **NIST SP 800-61 Rev. 3** (03/04/2025, nay là một CSF 2.0 Community Profile, thay cho chu trình 4 pha cũ); **post-mortem** và đưa bài học quay lại giai đoạn Yêu cầu/Thiết kế.
- **Ngừng hỗ trợ (decommission)**: xóa dữ liệu an toàn, thu hồi khóa, chứng chỉ, tài khoản.

---

## 3. Các framework và mô hình SSDLC phổ biến

### 3.1. Microsoft SDL (Security Development Lifecycle)
- Ra đời năm 2004, sau sáng kiến *Trustworthy Computing* (2002) của Bill Gates.
- Mô hình cổ điển gồm 7 giai đoạn **Training → Requirements → Design → Implementation → Verification → Release → Response**. Mô hình này nay đã cũ.
- **Hiện nay** trang SDL của Microsoft tổ chức thành **10 practices**, theo hướng *continuous SDL* (2024), và có phần mở rộng cho AI (02/2026). Danh sách chi tiết trong [01](ssdlc/01-frameworks-standards.md).
- Thực hành tiêu biểu: đào tạo bảo mật, threat modeling, dùng công cụ được phê duyệt, cấm các hàm không an toàn (ví dụ `strcpy`), SAST/DAST, fuzzing, bảo mật chuỗi cung ứng, kế hoạch ứng cứu sự cố.

### 3.2. NIST SSDF – Secure Software Development Framework (SP 800-218)
- NIST SP 800-218 **v1.1** (02/2022) vẫn là bản final. Bản nháp **v1.2** (SP 800-218r1 ipd, 17/12/2025) bổ sung PO.6 và PS.4.
- **Bối cảnh pháp lý Mỹ:** EO 14028 (2021) giao NIST xây dựng hướng dẫn. Nghĩa vụ áp dụng thực tế đến từ OMB **M-22-18/M-23-16** và *CISA Secure Software Development Attestation Form*. Ngày 23/01/2026, OMB **M-26-05** đã thu hồi M-22-18/M-23-16, nên form attestation nay chỉ còn là tuỳ chọn theo cách tiếp cận dựa trên rủi ro.
- 4 nhóm thực hành:

| Nhóm | Ý nghĩa | Ví dụ |
|---|---|---|
| **PO** – Prepare the Organization | Chuẩn bị con người, quy trình, công nghệ | Định nghĩa yêu cầu bảo mật, vai trò, toolchain |
| **PS** – Protect the Software | Bảo vệ mã nguồn và artifact khỏi bị can thiệp | Kiểm soát truy cập repo, ký số bản phát hành |
| **PW** – Produce Well-Secured Software | Tạo phần mềm ít lỗ hổng | Threat modeling, secure coding, review, test |
| **RV** – Respond to Vulnerabilities | Phản ứng với lỗ hổng | Tiếp nhận báo cáo, phân tích nguyên nhân gốc, vá lỗi |

- **SP 800-218A** (2024): bổ sung thực hành cho phát triển mô hình AI tạo sinh.

### 3.3. OWASP SAMM – Software Assurance Maturity Model (v2)
- Mô hình đánh giá **mức trưởng thành**, gồm **5 chức năng nghiệp vụ × 3 thực hành = 15 practices**. Mỗi practice có 2 stream (A/B, tổng 30 stream) và 3 cấp độ trưởng thành:
  - **Governance**: Strategy & Metrics, Policy & Compliance, Education & Guidance
  - **Design**: Threat Assessment, Security Requirements, Secure Architecture
  - **Implementation**: Secure Build, Secure Deployment, Defect Management
  - **Verification**: Architecture Assessment, Requirements-driven Testing, Security Testing
  - **Operations**: Incident Management, Environment Management, Operational Management
- Mã nguồn mở, có công cụ tự đánh giá; phù hợp để lập lộ trình cải tiến.

### 3.4. BSIMM – Building Security In Maturity Model
- Mô hình **mô tả** (descriptive): khảo sát thực tế các tổ chức để thống kê họ *đang làm gì*, không quy định họ *nên làm gì*.
- Phiên bản hiện hành **BSIMM16** (02/2026): khảo sát 111 tổ chức, 128 hoạt động.
- 4 lĩnh vực: Governance, Intelligence, SSDL Touchpoints, Deployment, chia thành 12 thực hành. Dùng để so sánh (benchmark) với các tổ chức khác.

### 3.5. Các tiêu chuẩn/khung khác
- **ISO/IEC 27034**: Application Security.
- **ISO/IEC 27001:2022**, control **8.25 – Secure development life cycle** và các control liên quan 8.26–8.31 (yêu cầu bảo mật ứng dụng, kiến trúc an toàn, secure coding, kiểm thử bảo mật, phát triển thuê ngoài, tách biệt môi trường).
- **IEC 62443-4-1**: vòng đời phát triển an toàn cho hệ thống điều khiển công nghiệp (ICS/OT).
- **PCI Software Security Framework**: *Secure Software Standard* v2.0 (01/2026) và *Secure SLC Standard*, cho phần mềm thanh toán. PA-DSS đã bị retire ngày 28/10/2022.
- **CISA Secure by Design** (2023) và *Secure by Design Pledge* (2024).
- **EU Cyber Resilience Act** – Regulation (EU) 2024/2847, có hiệu lực từ 10/12/2024. Các mốc chính: 11/06/2026 (quy định về tổ chức đánh giá sự phù hợp), **11/09/2026** (bắt đầu nghĩa vụ báo cáo lỗ hổng đang bị khai thác và sự cố nghiêm trọng), **11/12/2027** (áp dụng đầy đủ). Luật bắt buộc yêu cầu bảo mật và xử lý lỗ hổng cho sản phẩm có thành phần số bán tại EU (chi tiết trong [07](ssdlc/07-regulations-compliance.md)).

### 3.6. Bối cảnh Việt Nam
- **Luật An ninh mạng số 116/2025/QH15** (thông qua 10/12/2025, hiệu lực **01/07/2026**) hợp nhất và thay thế Luật An toàn thông tin mạng 2015 và Luật An ninh mạng 2018 (Điều 44).
- **Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15** và **Nghị định 356/2025/NĐ-CP** (hiệu lực 01/01/2026), thay thế Nghị định 13/2023/NĐ-CP.
- **Luật Trí tuệ nhân tạo số 134/2025/QH15** (hiệu lực 01/03/2026).
- Bảo đảm an toàn hệ thống thông tin theo cấp độ: nay theo **Nghị định 331/2026/NĐ-CP** (ký 19/08/2026), một trong các nghị định hướng dẫn Luật An ninh mạng 2025. *Việc NĐ 331 có chính thức bãi bỏ NĐ 85/2016 hay không, và việc TCVN 14423:2026 thay thế TCVN 11930:2017, hiện chưa xác minh được từ văn bản gốc.*
- *Lưu ý: tài liệu này không phải tư vấn pháp lý. Cần đối chiếu văn bản gốc trên cổng thông tin chính thức trước khi trích dẫn (chi tiết trong [07](ssdlc/07-regulations-compliance.md)).*

---

## 4. DevSecOps – SSDLC trong môi trường Agile/DevOps

**DevSecOps** = Development + Security + Operations: tự động hóa các kiểm tra bảo mật trong pipeline CI/CD để giữ được tốc độ phát hành nhanh.

```
 Plan ──► Code ──► Build ──► Test ──► Release ──► Deploy ──► Operate ──► Monitor
  │        │        │         │         │          │          │           │
 Threat   IDE SAST  SAST      DAST      Ký số      Admission  RASP/WAF    SIEM
 model    Secret    SCA       IAST      SBOM       control    Runtime     Alert →
 Security scan     Container Fuzzing   Gate       (Kyverno/  protection  Backlog
 stories  Pre-commit IaC scan          bug bar    Gatekeeper)
```

**Nguyên tắc triển khai:**
- **Security as Code / Policy as Code**: viết quy tắc bảo mật dưới dạng code (OPA/Rego, Kyverno, Semgrep rules).
- **Quality gate**: build thất bại khi có lỗi Critical/High mới.
- **Bảo vệ chính pipeline**: pin action theo commit SHA (GitHub hỗ trợ policy bắt buộc từ 15/08/2025), `permissions` tối thiểu, OIDC, immutable releases. Xem pipeline mẫu trong [05](ssdlc/05-devsecops-metrics.md).
- **Security Champions**: mỗi nhóm phát triển có một thành viên được đào tạo thêm về bảo mật, làm cầu nối với đội bảo mật.
- **Phản hồi nhanh cho lập trình viên**: kết quả quét hiện ngay trong pull request, có hướng dẫn sửa.
- **Giảm nhiễu**: tinh chỉnh quy tắc, xử lý false positive để lập trình viên không bỏ qua cảnh báo (*alert fatigue*).
- **Tích hợp vào Agile**: security user story, abuse case trong backlog, threat modeling theo từng tính năng ở sprint planning, *Definition of Done* có tiêu chí bảo mật.

---

## 5. Đo lường hiệu quả SSDLC (Metrics)

| Chỉ số | Ý nghĩa |
|---|---|
| Mật độ lỗ hổng (vulns / KLOC) | Chất lượng code về mặt bảo mật |
| **MTTR** (Mean Time To Remediate lỗ hổng) theo mức nghiêm trọng | Tốc độ khắc phục lỗ hổng. *Phân biệt với chỉ số DORA "failed deployment recovery time", trước đây cũng gọi là MTTR* |
| Tỷ lệ lỗ hổng phát hiện trước khi phát hành / sau khi phát hành | Hiệu quả shift-left |
| Tỷ lệ dự án có threat model cập nhật | Độ phủ của hoạt động thiết kế |
| Độ phủ SAST/SCA trên các repository | Độ phủ công cụ |
| Tỷ lệ false positive | Chất lượng công cụ, mức độ nhiễu |
| Số lượng dependency có CVE đã biết | Rủi ro chuỗi cung ứng |
| Tỷ lệ lập trình viên hoàn thành đào tạo bảo mật | Năng lực con người |
| Mức trưởng thành SAMM qua từng năm | Tiến bộ ở cấp tổ chức |

**Bối cảnh ngành:** Verizon DBIR 2026 cho thấy khai thác lỗ hổng chiếm khoảng 31% vector truy cập ban đầu, cao nhất trong các vector. Thời gian trung vị để vá xong hoàn toàn là 43 ngày. DORA nay dùng 5 chỉ số giao hàng phần mềm (2024). Chi tiết trong [05](ssdlc/05-devsecops-metrics.md).

---

## 6. SSDLC cho hệ thống có AI/LLM (xu hướng 2023 – 2026)

Hệ thống tích hợp LLM tạo ra các lớp rủi ro mới, cần bổ sung vào từng giai đoạn:

| Giai đoạn | Rủi ro / Hoạt động bổ sung |
|---|---|
| Yêu cầu | Xác định phạm vi hành động của agent, dữ liệu được phép đưa vào prompt, chính sách nội dung |
| Thiết kế | Threat model cho **prompt injection trực tiếp và gián tiếp**, tool/plugin, RAG data source; cô lập agent (ví dụ IsolateGPT, NDSS 2025); nguyên tắc *human-in-the-loop* cho hành động nhạy cảm |
| Lập trình | Không tin output của LLM (coi như input không tin cậy); tách *instruction* và *data* (StruQ, USENIX Security 2025); giới hạn quyền của tool |
| Kiểm thử | Red-teaming, đánh giá jailbreak, benchmark prompt injection (USENIX Security 2024, AgentDojo NeurIPS 2024), phát hiện injection (DataSentinel, IEEE S&P 2025) |
| Triển khai | Kiểm tra nguồn gốc và tính toàn vẹn mô hình. Định dạng pickle cho phép thực thi mã tùy ý, nên ưu tiên safetensors. Tuy vậy, *On the (In)Security of Loading ML Models* (IEEE S&P 2026) chỉ ra rằng **chỉ đổi định dạng là chưa đủ**: các cơ chế "safe mode" và scanner vẫn có thể bị vượt qua, cần thêm xác minh nguồn gốc, sandbox và AI-BOM/ML-BOM |
| Vận hành | Giám sát hành vi bất thường, rate limit, log prompt/response, quy trình xử lý sự cố riêng cho AI |

**Tham chiếu:** OWASP Top 10 for LLM Applications (bản 2025 và bản 2026 phát hành 04/08/2026), OWASP Top 10 for Agentic Applications (09/12/2025), MITRE ATLAS, NIST AI RMF (AI 100-1), NIST AI 600-1 (GenAI Profile), NIST AI 100-2 E2025 (taxonomy adversarial ML), NIST SP 800-218A, ISO/IEC 42001:2023, Google SAIF, *Guidelines for Secure AI System Development* (NCSC UK/CISA, 11/2023). Chi tiết trong [06](ssdlc/06-ai-llm-secure-development.md).

---

## 7. So sánh tóm tắt các framework

| Tiêu chí | Microsoft SDL | NIST SSDF | OWASP SAMM | BSIMM |
|---|---|---|---|---|
| Loại | Quy trình (prescriptive) | Bộ thực hành ở mức cao | Mô hình trưởng thành (prescriptive) | Mô hình trưởng thành (descriptive) |
| Nguồn gốc | Microsoft, 2004 (nay 10 practices) | NIST, 2022 (v1.1; v1.2 đang ở dạng draft) | OWASP, v2 năm 2020 | Cigital/Synopsys (nay là Black Duck), 2008; bản hiện hành BSIMM16 |
| Mức chi tiết | Cao, cụ thể theo giai đoạn | Trung bình, ánh xạ sang các framework khác | Cao, có 3 cấp cho mỗi thực hành | Danh mục hoạt động quan sát được |
| Chi phí | Miễn phí | Miễn phí | Miễn phí, mã nguồn mở | Báo cáo miễn phí, đánh giá có phí |
| Phù hợp | Tổ chức muốn có quy trình mẫu | Ngôn ngữ chung để chứng minh thực hành phát triển an toàn với khách hàng và chuỗi cung ứng (attestation cho chính phủ Mỹ nay là tuỳ chọn theo M-26-05) | Tự đánh giá và lập lộ trình | So sánh với doanh nghiệp cùng ngành |

---

## 8. Ví dụ áp dụng: Ứng dụng Web đăng nhập + thanh toán

1. **Yêu cầu**: ASVS L2; MFA cho thanh toán; mã hóa dữ liệu thẻ theo PCI DSS; abuse case: credential stuffing, sửa giá trong giỏ hàng.
2. **Thiết kế** (thiếu sót ở bước này thuộc *A06:2025 Insecure Design*): DFD với trust boundary giữa Browser ↔ API Gateway ↔ Service ↔ DB. STRIDE phát hiện:
   - *Tampering* tham số `price` → server tự tính giá từ DB, không tin client.
   - *Spoofing* JWT → ký bằng RS256/EdDSA, kiểm tra `alg` theo allowlist, thời hạn ngắn, có refresh token rotation. Thiết kế cần crypto agility vì các thuật toán này nằm trong lộ trình deprecate của NIST IR 8547.
   - *Information disclosure* → không trả stack trace, dùng ID khó đoán và kiểm tra quyền sở hữu (chống IDOR).
3. **Lập trình**: ORM/prepared statement; Argon2id cho mật khẩu (bcrypt chỉ cho hệ thống cũ); CSRF token, cookie `HttpOnly; Secure; SameSite`; CSP header.
4. **Kiểm thử**: Semgrep + CodeQL trong CI; Dependabot/Trivy; ZAP baseline scan trên staging; pentest trước go-live.
5. **Triển khai**: SBOM CycloneDX, ký image bằng cosign, secret trong Vault, WAF trước API.
6. **Vận hành**: cảnh báo đăng nhập bất thường, SLA vá Critical trong 7 ngày, chương trình bug bounty.

---

## 9. Tài liệu tham khảo

- Microsoft SDL: https://www.microsoft.com/en-us/securityengineering/sdl
- NIST SP 800-218 (SSDF): https://csrc.nist.gov/pubs/sp/800/218/final
- NIST SP 800-218A: https://csrc.nist.gov/pubs/sp/800/218/a/final
- OWASP SAMM: https://owaspsamm.org
- BSIMM: https://www.blackduck.com/services/security-program/bsimm-maturity-model.html
- OWASP ASVS: https://asvs.owasp.org/
- OWASP Top 10:2025: https://top10.owasp.org/2025
- OWASP Top 10 for LLM Applications: https://genai.owasp.org
- OWASP Threat Modeling Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html
- Threat Modeling Manifesto: https://www.threatmodelingmanifesto.org
- CWE Top 25: https://cwe.mitre.org/top25/
- SLSA: https://slsa.dev
- NIST SP 800-218r1 (SSDF v1.2 draft): https://csrc.nist.gov/pubs/sp/800/218/r1/ipd
- OMB M-26-05: https://www.whitehouse.gov/wp-content/uploads/2026/01/M-26-05-Adopting-a-Risk-based-Approach-to-Software-and-Hardware-Security.pdf
- NIST IR 8547: https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf
- OWASP Password Storage Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html
- Microsoft MSRC (70% memory safety): https://www.microsoft.com/en-us/msrc/blog/2019/07/a-proactive-approach-to-more-secure-code
- Chromium memory safety: https://www.chromium.org/Home/chromium-security/memory-safety/
- DORA metrics history: https://dora.dev/insights/dora-metrics-history/
- EU CRA summary: https://digital-strategy.ec.europa.eu/en/policies/cra-summary
- NIST SP 800-61r3: https://csrc.nist.gov/pubs/sp/800/61/r3/final
- Saltzer & Schroeder (bản HTML): https://www.cs.virginia.edu/~evans/cs551/saltzer/
- CISA Secure by Design: https://www.cisa.gov/securebydesign
- FIRST CVSS v4.0: https://www.first.org/cvss/v4-0/
- Saltzer, J. H., & Schroeder, M. D. (1975). *The Protection of Information in Computer Systems*. Proceedings of the IEEE, 63(9).
- Shostack, A. (2014). *Threat Modeling: Designing for Security*. Wiley.
- Howard, M., & Lipner, S. (2006). *The Security Development Lifecycle*. Microsoft Press.
- McGraw, G. (2006). *Software Security: Building Security In*. Addison-Wesley.
