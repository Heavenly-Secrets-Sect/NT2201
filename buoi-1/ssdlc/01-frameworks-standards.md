# 01 – Frameworks và tiêu chuẩn SSDLC

> Môn: An toàn ứng dụng và hệ thống – NT2201 (Cao học UIT)
> Tài liệu cha: [Lý thuyết SSDLC](../ssdlc-theory.md)
> Thông tin được kiểm chứng đến ngày **23/12/2026** từ nguồn chính thức (nist.gov, owasp.org, microsoft.com, cisa.gov, iso.org, isa.org, pcisecuritystandards.org, blackduck.com, whitehouse.gov). Những điểm chỉ xác nhận được qua nguồn thứ cấp hoặc không kiểm chứng được được ghi rõ **(nguồn thứ cấp)** hoặc **(chưa xác minh)**.

---

## 0. Tổng quan nhanh

| Framework / Tiêu chuẩn | Chủ quản | Phiên bản hiện hành (12/2026) | Bản chất |
|---|---|---|---|
| Microsoft SDL | Microsoft | Bộ **10 practices** hiện hành (cập nhật liên tục, "continuous SDL" từ 2024; mở rộng cho AI từ 02/2026) | Quy trình/thực hành của nhà sản xuất (prescriptive) |
| NIST SSDF (SP 800-218) | NIST | **v1.1 (Final, 03/02/2022)**; **v1.2 = SP 800-218 Rev. 1 – Initial Public Draft (17/12/2025)**, chưa có bản final | Bộ thực hành cấp cao, trung lập về SDLC (outcome-based) |
| NIST SP 800-218A | NIST | Final, 26/07/2024 | SSDF Community Profile cho Generative AI & dual-use foundation models |
| OWASP SAMM | OWASP | **v2** (phát hành 31/01/2020; các bản cập nhật nội dung v2.1.0 – 09/2024, tag v2.2.0 – 07/2026 trên GitHub) | Mô hình trưởng thành (prescriptive), tự đánh giá |
| BSIMM | Black Duck (trước là Cigital → Synopsys) | **BSIMM16** (công bố 04/02/2026, 111 tổ chức, 128 hoạt động) | Mô hình trưởng thành mô tả (descriptive), benchmark |
| ISO/IEC 27001:2022 | ISO/IEC | 2022 (+ Amd 1:2024) | Hệ thống quản lý ATTT (ISMS), có thể chứng nhận; Annex A 8.25–8.31 cho phát triển |
| ISO/IEC 27034 | ISO/IEC | Nhiều phần (2011–2018) | Khung bảo mật ứng dụng (ONF/ANF, ASC) |
| IEC 62443-4-1 | IEC / ISA | Ed. 1.0 (2018) | Yêu cầu vòng đời phát triển sản phẩm an toàn cho IACS/OT, 8 practices |
| PCI Software Security Framework | PCI SSC | Secure Software Standard **v2.0 (01/2026)**; Secure SLC Standard **v2.0 (09/2026, nguồn thứ cấp)** | Chuẩn đánh giá cho phần mềm/nhà cung cấp phần mềm thanh toán |
| CISA Secure by Design | CISA + đối tác quốc tế | Hướng dẫn 04/2023, cập nhật 10/2023; Pledge 05/2024 | Nguyên tắc/cam kết tự nguyện cho nhà sản xuất |

---

## 1. Microsoft Security Development Lifecycle (SDL)

### 1.1. Lịch sử
- Bắt nguồn từ sáng kiến **Trustworthy Computing** (bản ghi nhớ của Bill Gates, 01/2002). Microsoft đã có bài "Celebrating 20 Years of Trustworthy Computing" (21/01/2022). [MS-TwC]
- SDL được giới thiệu năm **2004**: bài blog ngày 07/03/2024 nói đã "20 năm kể từ khi chúng tôi giới thiệu Microsoft SDL". [MS-SDL-2024]
- Các tài liệu công khai cổ điển (sách *The Security Development Lifecycle*, Howard & Lipner, 2006; *SDL Process Guidance* v5.x) mô tả SDL theo **các pha**: Training → Requirements → Design → Implementation → Verification → Release → Response. Mô hình theo pha này là **mô hình lịch sử**. Trang SDL hiện tại không còn trình bày theo cách đó. (Chi tiết phiên bản v5.2 được nhắc theo trí nhớ, **chưa xác minh** trên trang chính thức hiện hành.)
- **11/2023**: Microsoft công bố **Secure Future Initiative (SFI)** và cam kết chuyển sang **"dynamic SDL" (dSDL)**, tức tích hợp kiểm soát bảo mật liên tục theo kiểu CI/CD. [MS-SFI]
- **07/03/2024**: bài "Evolving Microsoft SDL" giới thiệu **continuous SDL**: đo trạng thái bảo mật thường xuyên hơn và trong suốt vòng đời; SDL là một trụ cột của SFI. Bài viết nêu rằng năm 2023 Microsoft đã thêm 6 yêu cầu mới, loại bỏ 6 yêu cầu và cập nhật lớn 19 yêu cầu. [MS-SDL-2024]
- **03/02/2026**: bài "Microsoft SDL: Evolving security practices for an AI-powered world" mở rộng SDL cho AI với 6 lĩnh vực: threat modeling cho AI, AI system observability, AI memory protections, agent identity & RBAC enforcement, AI model publishing, AI shutdown mechanisms. [MS-SDL-AI-2026]

### 1.2. Các thực hành hiện hành (trang SDL Practices)
Trang chính thức liệt kê **10 practices** và ghi rằng chúng "sẽ được cập nhật khi SDL, bài học, best practice và công cụ thay đổi". Trang không có số phiên bản. [MS-SDL-Practices]

| # | Practice (nguyên văn) | Nội dung chính |
|---|---|---|
| 1 | Establish security standards, metrics, and governance | Chính sách, tiêu chuẩn bảo mật, chỉ số đo, cơ chế quản trị và ngoại lệ |
| 2 | Require use of proven security features, languages, and frameworks | Dùng tính năng bảo mật, ngôn ngữ an toàn bộ nhớ và framework đã được kiểm chứng; không tự chế |
| 3 | Perform security design review and threat modeling | Review thiết kế, threat modeling (STRIDE...) |
| 4 | Define and use cryptography standards | Chuẩn mật mã, quản lý khóa, crypto agility |
| 5 | Secure the software supply chain | Quản lý thành phần bên thứ ba, OSS, SBOM (liên hệ S2C2F) |
| 6 | Secure the engineering environment | Bảo vệ môi trường kỹ thuật, CI/CD, danh tính kỹ sư |
| 7 | Perform security testing | SAST, DAST, fuzzing, pentest... |
| 8 | Ensure operational platform security | Bảo mật nền tảng vận hành (host, cloud, container) |
| 9 | Implement security monitoring and response | Giám sát, phát hiện và ứng cứu sự cố |
| 10 | Provide security training | Đào tạo bảo mật theo vai trò |

> **Nhận xét:** Danh sách hiện hành tổ chức theo **lĩnh vực kiểm soát** chứ không theo pha tuần tự. Nó bổ sung rõ hai mảng mà mô hình 7 pha cũ không có: **chuỗi cung ứng** và **môi trường kỹ thuật** (bài học từ SolarWinds và các vụ xâm nhập hạ tầng build).

---

## 2. NIST Secure Software Development Framework (SSDF) – SP 800-218

### 2.1. Phiên bản và trạng thái
| Tài liệu | Trạng thái | Ngày |
|---|---|---|
| SP 800-218 – SSDF **Version 1.1** | **Final** (bản hiện hành) | 03/02/2022 |
| SP 800-218 **Rev. 1** – SSDF **Version 1.2** | **Initial Public Draft** (góp ý đến 30/01/2026, đã đóng) | 17/12/2025 |
| SP 800-218A – Secure Software Development Practices for Generative AI and Dual-Use Foundation Models: An SSDF Community Profile | Final | 26/07/2024 |

Theo trang SSDF Publications (cập nhật 06/10/2026), đến nay **chưa có bản final của v1.2** (tức đã quá hạn 120 ngày mà EO 14306 đặt ra). [NIST-SSDF-Pubs] [NIST-218r1]

**Bản draft v1.2 có gì mới** (theo "Note to Reviewers" của bản IPD): [NIST-218r1-PDF]
- Được soạn theo **Executive Order 14306** (06/2025). EO này yêu cầu cập nhật "practices, procedures, controls, and implementation examples regarding the secure and reliable development and delivery of software as well as the security of the software itself".
- Thêm **2 practice mới**:
  - **PO.6 – Define and Implement a Continuous Process Improvement Plan**: cải tiến liên tục quy trình, công cụ và quy trình ứng phó lỗ hổng (tasks PO.6.1–PO.6.3).
  - **PS.4 – Ensure Software Updates Are Robust and Reliable**: chiến lược cập nhật phần mềm tin cậy, được kiểm thử, ưu tiên cho phép khách hàng kiểm soát việc cập nhật, có thể dùng chương trình "early access".
- Chỉnh sửa và bổ sung nhiều implementation example.

### 2.2. Cấu trúc
SSDF gồm 4 nhóm. Mỗi nhóm có các **practice**, mỗi practice có các **task** (ví dụ PO.1.1), kèm **Notional Implementation Examples** và **References** (ánh xạ sang BSIMM, OWASP SAMM, IEC 62443, PCI SSLC, SP 800-53...). Lưu ý: cột References trong SSDF (cả v1.2 draft) vẫn trích **OWASP SAMM v1.5 (2017)** và **BSIMM12 (2021)**, nên các mã SAMM trong SSDF (DR, IR, OE, EH...) là mã của SAMM 1.5, **không** phải SAMM v2. [NIST-218r1-PDF]

### 2.3. Danh sách đầy đủ các practice
Tên practice giữ nguyên tiếng Anh theo văn bản NIST. Các practice có trong cả v1.1 và v1.2 draft giữ nguyên tên.

**PO – Prepare the Organization**

| ID | Tên practice | Mô tả ngắn |
|---|---|---|
| PO.1 | Define Security Requirements for Software Development | Xác định và duy trì yêu cầu bảo mật cho hạ tầng/quy trình phát triển và cho phần mềm, kể cả yêu cầu với bên thứ ba |
| PO.2 | Implement Roles and Responsibilities | Mọi người trong và ngoài tổ chức tham gia SDLC đều có vai trò rõ ràng, được đào tạo, có cam kết của lãnh đạo |
| PO.3 | Implement Supporting Toolchains | Dùng tự động hóa và toolchain để giảm công sức thủ công, tăng độ chính xác và khả năng lặp lại |
| PO.4 | Define and Use Criteria for Software Security Checks | Định nghĩa tiêu chí kiểm tra bảo mật (security gate) và theo dõi trong suốt SDLC |
| PO.5 | Implement and Maintain Secure Environments for Software Development | Bảo vệ mọi thành phần của môi trường phát triển (phân tách môi trường, endpoint, kiểm soát truy cập) |
| PO.6 *(mới, v1.2 draft)* | Define and Implement a Continuous Process Improvement Plan | Liên tục cải tiến quy trình và thủ tục an ninh trên mọi practice của SSDF |

**PS – Protect the Software**

| ID | Tên practice | Mô tả ngắn |
|---|---|---|
| PS.1 | Protect All Forms of Code from Unauthorized Access and Tampering | Ngăn sửa đổi trái phép mã nguồn, mã thực thi, cấu hình (least privilege, ký commit...) |
| PS.2 | Provide a Mechanism for Verifying Software Release Integrity | Cho bên mua xác minh tính toàn vẹn của bản phát hành (hash, chữ ký số) |
| PS.3 | Archive and Protect Each Software Release | Lưu trữ và bảo vệ từng bản phát hành và dữ liệu provenance (SBOM) để phân tích lỗ hổng về sau |
| PS.4 *(mới, v1.2 draft)* | Ensure Software Updates Are Robust and Reliable | Cập nhật được kiểm thử kỹ và phát hành có trách nhiệm, giảm gián đoạn cho khách hàng |

**PW – Produce Well-Secured Software**

| ID | Tên practice | Mô tả ngắn |
|---|---|---|
| PW.1 | Design Software to Meet Security Requirements and Mitigate Security Risks | Thiết kế dựa trên yêu cầu bảo mật và phân tích rủi ro (threat modeling, attack surface) |
| PW.2 | Review the Software Design to Verify Compliance with Security Requirements and Risk Information | Review thiết kế xem có đáp ứng yêu cầu bảo mật và xử lý được rủi ro không |
| PW.3 | *(Moved to PW.4)* | Đã gộp từ v1.1: "Verify Third-Party Software Complies with Security Requirements"; PW.3.1 → PO.1.3, PW.3.2 → PW.4.4 |
| PW.4 | Reuse Existing, Well-Secured Software When Feasible Instead of Duplicating Functionality | Tái sử dụng thành phần đã được bảo mật tốt, kiểm tra thành phần bên thứ ba |
| PW.5 | Create Source Code by Adhering to Secure Coding Practices | Lập trình theo chuẩn secure coding (validate input, encode output, tránh hàm không an toàn) |
| PW.6 | Configure the Compilation, Interpreter, and Build Processes to Improve Executable Security | Cấu hình compiler/interpreter/build với các tùy chọn tăng cường bảo mật |
| PW.7 | Review and/or Analyze Human-Readable Code to Identify Vulnerabilities and Verify Compliance with Security Requirements | Code review và SAST |
| PW.8 | Test Executable Code to Identify Vulnerabilities and Verify Compliance with Security Requirements | DAST, fuzzing, pentest |
| PW.9 | Configure Software to Have Secure Settings by Default | Cấu hình mặc định an toàn (secure by default) |

**RV – Respond to Vulnerabilities**

| ID | Tên practice | Mô tả ngắn |
|---|---|---|
| RV.1 | Identify and Confirm Vulnerabilities on an Ongoing Basis | Thu thập thông tin lỗ hổng liên tục (người dùng, nghiên cứu viên, nguồn công khai), có VDP/PSIRT |
| RV.2 | Assess, Prioritize, and Remediate Vulnerabilities | Đánh giá, ưu tiên theo rủi ro và khắc phục |
| RV.3 | Analyze Vulnerabilities to Identify Their Root Causes | Phân tích nguyên nhân gốc để ngăn lỗi tái diễn |

> Như vậy: **SSDF v1.1 có 19 practice có hiệu lực** (PO.1–5, PS.1–3, PW.1–2, PW.4–9, RV.1–3; PW.3 chỉ còn là chỗ giữ mã). **Bản draft v1.2 có 21 practice** (thêm PO.6, PS.4).

### 2.4. SP 800-218A (AI)
- Tên đầy đủ: *Secure Software Development Practices for Generative AI and Dual-Use Foundation Models: An SSDF Community Profile*. Final, 26/07/2024. [NIST-SSDF-Pubs]
- Đây là một **Community Profile** của SSDF: giữ khung PO/PS/PW/RV và bổ sung practice/task/khuyến nghị đặc thù cho vòng đời phát triển mô hình AI (dữ liệu huấn luyện, trọng số mô hình...). Tài liệu được soạn theo EO 14110 (về AI, 10/2023). EO 14110 sau đó đã bị thu hồi năm 2025; việc thu hồi **không** làm SP 800-218A mất hiệu lực, vì nó vẫn là ấn phẩm final trên CSRC. (Chi tiết về EO 14110: **chưa xác minh** trong lượt kiểm tra này.)

### 2.5. Mối liên hệ với EO 14028, M-22-18 và CISA Attestation Form
Chuỗi sự kiện pháp lý (Mỹ):

1. **EO 14028** *Improving the Nation's Cybersecurity* (12/05/2021), Section 4 (Enhancing Software Supply Chain Security): yêu cầu NIST ban hành hướng dẫn thực hành phát triển an toàn. Mục 4(e) liệt kê các yêu cầu tối thiểu (môi trường phát triển an toàn, provenance, công cụ tự động kiểm tra lỗ hổng...). SSDF v1.1 là sản phẩm trực tiếp của yêu cầu này. [NIST-EO14028]
2. **OMB M-22-18** (09/2022) và **M-23-16** (06/2023): bắt buộc cơ quan liên bang chỉ dùng phần mềm khi nhà sản xuất đã **tự chứng thực (self-attest)** tuân thủ các thực hành dựa trên SSDF.
3. **CISA Secure Software Development Attestation Form**: phát hành **11/03/2024**, xây dựng cùng OMB và dựa trên SSDF; số kiểm soát OMB 1670-0052. Nộp qua **Repository for Software Attestations and Artifacts (RSAA)**. Form gồm 4 nhóm yêu cầu tối thiểu, ánh xạ tới EO 14028 §4(e) và các task SSDF tương ứng: [CISA-Form] [CISA-Form-News] [CISA-RSAA]
   - (1) Phần mềm được phát triển và build trong **môi trường an toàn** (phân tách môi trường, kiểm toán quan hệ tin cậy, MFA, giảm thiểu dịch vụ...);
   - (2) Nỗ lực thiện chí duy trì **chuỗi cung ứng mã nguồn tin cậy**;
   - (3) Duy trì **dữ liệu provenance** cho mã nội bộ và mã bên thứ ba;
   - (4) Dùng **công cụ tự động** (hoặc quy trình tương đương) để kiểm tra lỗ hổng, kèm chính sách VDP.
   - Form do CEO hoặc người được ủy quyền ký **(nguồn thứ cấp)**.
4. **EO 14306** (06/06/2025), *Sustaining Select Efforts to Strengthen the Nation's Cybersecurity and Amending Executive Order 13694 and Executive Order 14144*: sửa đổi **EO 13694 và EO 14144** (không trực tiếp sửa EO 14028), bỏ yêu cầu nộp attestation/artifact qua RSAA của EO 14144, đồng thời yêu cầu NIST công bố bản cập nhật sơ bộ SSDF trước 01/12/2025 và bản final trong vòng 120 ngày sau đó. Đây là lý do có SP 800-218r1/SSDF v1.2 draft. [NIST-EO14306] [NIST-218r1]
5. **OMB M-26-05** *Adopting a Risk-based Approach to Software and Hardware Security* (**23/01/2026**): **thu hồi M-22-18 và M-23-16**. Cơ quan liên bang tự xây dựng chính sách bảo đảm phần mềm/phần cứng theo rủi ro; **có thể (không bắt buộc)** tiếp tục dùng Attestation Form; có thể yêu cầu SBOM qua hợp đồng; tham chiếu NIST SP 800-218. [OMB-M-26-05]

> **Hệ quả:** Từ 01/2026, CISA Attestation Form **không còn là yêu cầu bắt buộc chung** đối với nhà cung cấp phần mềm cho chính phủ Mỹ. SSDF vẫn là tài liệu tham chiếu chính.

---

## 3. OWASP SAMM v2 (Software Assurance Maturity Model)

### 3.1. Phiên bản
- SAMM v2.0 phát hành **31/01/2020**. [SAMM-v2-Release]
- **v2.1.0** (GitHub release 18/09/2024) không đổi cấu trúc model, chủ yếu bổ sung tài nguyên: hướng dẫn Agile, bộ câu hỏi đánh giá, stream guidance, framework mappings, báo cáo benchmark đầu tiên, bản PDF... Repo `owaspsamm/core` có GitHub release **v2.2.0 (06/07/2026)** nhưng phần release notes để trống, nên nội dung thay đổi **chưa xác minh**. [SAMM-GH]

### 3.2. Cấu trúc: 5 Business Functions × 3 Security Practices × 2 Streams × 3 Maturity Levels
Tổng cộng **15 practices, 30 streams, 90 activities** (mỗi stream có 1 activity cho mỗi level). Bộ câu hỏi đánh giá cũng gồm **90 câu**. [SAMM-Model] [SAMM-GH] [SAMM-AssessGuide]

| Business Function | Security Practice | Stream A | Stream B |
|---|---|---|---|
| **Governance** | Strategy & Metrics | Create and Promote | Measure and Improve |
| | Policy & Compliance | Policy and Standards | Compliance Management |
| | Education & Guidance | Training and Awareness | Organization and Culture |
| **Design** | Threat Assessment | Application Risk Profile | Threat Modeling |
| | Security Requirements | Software Requirements | Supplier Security |
| | Secure Architecture | Architecture Design | Technology Management |
| **Implementation** | Secure Build | Build Process | Software Dependencies |
| | Secure Deployment | Deployment Process | Secret Management |
| | Defect Management | Defect Tracking | Metrics and Feedback |
| **Verification** | Architecture Assessment | Architecture Validation | Architecture Mitigation |
| | Requirements-driven Testing | Control Verification | Misuse/Abuse Testing |
| | Security Testing | Scalable Baseline | Deep Understanding |
| **Operations** | Incident Management | Incident Detection | Incident Response |
| | Environment Management | Configuration Hardening | Patching and Updating |
| | Operational Management | Data Protection | System Decommissioning / Legacy Management |

*Tên stream lấy trực tiếp từ các file YAML của model chính thức (repo `owaspsamm/core`, thư mục `model/streams`).*

**Ý nghĩa 3 maturity level** (ví dụ với Strategy & Metrics, nguyên văn objective): [SAMM-SM]
- **Level 1**: hiểu ban đầu, thực hiện ad-hoc ("Identify objectives and means of measuring effectiveness of the security program").
- **Level 2**: tăng hiệu quả/hiệu suất, có hệ thống ("Establish a unified strategic roadmap...").
- **Level 3**: tối ưu ở quy mô tổ chức ("Align security efforts with the relevant organizational indicators and asset values").
- Level 0 ngầm hiểu là chưa thực hiện practice.

### 3.3. Cách đánh giá và tính điểm
- Đánh giá bằng **SAMM Toolbox** (Excel/Google Sheets), **SAMMwise** hoặc **SAMMY**. Có hai hình thức: **self-assessment** (nhanh, rẻ) và **expert assessment** (chính xác hơn); OWASP khuyến nghị kết hợp cả hai. [SAMM-AssessGuide]
- Mỗi activity có **quality criteria**. Nếu chưa đáp ứng **đầy đủ** các tiêu chí đó thì phải trả lời "No". [SAMM-Assessment]
- **Thang điểm cho mỗi activity** (theo blog chính thức của SAMM, 21/01/2025): [SAMM-Scoring]

| Câu trả lời | Điểm |
|---|---|
| No | 0 |
| Yes, for some (applications) | 0,25 |
| Yes, for (at least) half | 0,5 |
| Yes, for most (or all) | 1,0 |

  (Ở một số câu hỏi không tính theo ứng dụng, cách diễn đạt câu trả lời có thể khác, nhưng giá trị số vẫn giữ như trên.)
- **Stream score** = tổng điểm 3 activity (tối đa 3,0).
- **Practice score** = trung bình cộng điểm 2 stream (tối đa 3,0). Điểm có thể lẻ, ví dụ 1,25.
- Chỉ số bổ sung (2025):
  - *Percent to Target* = 1 − (tổng khoảng cách đến mục tiêu / tổng điểm mục tiêu);
  - *Progress to Date* = (Current − Baseline) / (Target − Baseline).
- **Quy trình áp dụng 6 bước** (Quick Start Guide): Prepare → Assess → Set the Target → Define the Plan → Implement → Roll Out. Bước 1–4 là lập kế hoạch, một người có thể làm trong 1–2 ngày; bước 5–6 kéo dài nhiều tháng qua nhiều giai đoạn. [SAMM-QuickStart]

---

## 4. BSIMM (Building Security In Maturity Model)

### 4.1. Phiên bản mới nhất: BSIMM16
- Black Duck công bố BSIMM16 ngày **04/02/2026** (báo cáo ghi "Report 2026"). [BD-BSIMM16-PR] [BD-BSIMM16]
- Dữ liệu từ **111 tổ chức** (16 tổ chức mới, 26 tổ chức bị loại do dữ liệu cũ). Các tổ chức này có khoảng **3.700 thành viên SSG** và **6.500 security champions**; tuổi trung bình của SSI là **5,6 năm**. Thông cáo báo chí bổ sung: khoảng 91.200 ứng dụng và 223.700 lập trình viên. [BD-BSIMM16] [BD-BSIMM16-PR]
- **128 activities** trong **12 practices** thuộc **4 domains**. Lần đầu tiên trong lịch sử BSIMM, framework **không có thay đổi nào** so với năm trước.
- Lịch sử: BSIMM1 ra đời cuối năm 2008, gồm 9 công ty và 110 activities. Đến nay đã thêm 19 activities và bỏ 1 activity. Bên phát triển ban đầu là Cigital, sau thuộc Synopsys, và từ 2024 thuộc Black Duck (sau khi tách khỏi Synopsys). [BD-BSIMM16]
- Xu hướng nổi bật (thông cáo báo chí): số tổ chức dùng attack intelligence theo dõi lỗ hổng AI tăng 10%; risk-ranking để quyết định nơi được triển khai code do LLM sinh tăng 12%; tổ chức tạo SBOM tăng gần 30%; tự động xác minh bảo mật hạ tầng tăng hơn 50%. [BD-BSIMM16-PR]

### 4.2. Software Security Framework: 4 domains × 12 practices

| Domain | Practices (viết tắt) |
|---|---|
| **Governance** | Strategy & Metrics (SM), Compliance & Policy (CP), Training (T) |
| **Intelligence** | Attack Models (AM), Security Features & Design (SFD), Standards & Requirements (SR) |
| **SSDL Touchpoints** | Architecture Analysis (AA), Code Review (CR), Security Testing (ST) |
| **Deployment** | Penetration Testing (PT), Software Environment (SE), Configuration Management & Vulnerability Management (CMVM) |

Activities được chia thành **Level 1/2/3 theo tần suất quan sát**: level 1 phổ biến nhất, level 3 hiếm nhất. Activity mới luôn được xếp vào level 3. Như vậy level trong BSIMM phản ánh **mức phổ biến**, không phải "tốt hơn" hay "nên làm". [BD-BSIMM16]

### 4.3. "Top 10" activities phổ biến nhất trong BSIMM16
Do có các tỷ lệ bằng nhau nên danh sách có 12 activity: [BD-BSIMM16]

| Tỷ lệ | Activity |
|---|---|
| 87,6% | [CMVM1.1] Create or interface with incident response |
| 82,6% | [SM1.4] Implement security checkpoints and associated governance |
| 79,3% | [SE1.2] Ensure host and network security basics are in place |
| 78,5% | [CR1.4] Use automated code review tools |
| 78,5% | [PT1.1] Use external penetration testers to find problems |
| 77,7% | [CP1.2] Identify privacy obligations |
| 76,9% | [ST1.1] Perform edge/boundary value condition testing during QA |
| 76,0% | [CP1.3] Create policy |
| 73,6% | [AA1.1] Perform security feature review |
| 72,7% | [CP1.1] Unify regulatory pressures |
| 72,7% | [SR1.2] Create a security portal |
| 72,7% | [SR1.5] Identify open source |

---

## 5. Các tiêu chuẩn ISO/IEC và ngành

### 5.1. ISO/IEC 27001:2022 – Annex A (nhóm Technological controls)
ISO/IEC 27001:2022 có **93 controls** chia thành 4 nhóm: Organizational, People, Physical, Technological. Nhóm control về phát triển phần mềm như sau. Văn bản chuẩn có phí, nên tên control được đối chiếu qua nhiều nguồn thứ cấp thống nhất (ISMS.online, Advisera, DQS): [ISMS-825] [Advisera-825] [DQS-825]

| Control | Tên chính xác | Ý chính |
|---|---|---|
| 8.25 | **Secure development life cycle** | Thiết lập và áp dụng quy tắc phát triển an toàn cho phần mềm và hệ thống |
| 8.26 | **Application security requirements** | Xác định, đặc tả và phê duyệt yêu cầu bảo mật khi phát triển hoặc mua ứng dụng |
| 8.27 | **Secure system architecture and engineering principles** | Thiết lập, lập tài liệu, duy trì và áp dụng nguyên tắc kỹ thuật hệ thống an toàn |
| 8.28 | **Secure coding** | Áp dụng nguyên tắc lập trình an toàn (control **mới** trong bản 2022) |
| 8.29 | **Security testing in development and acceptance** | Kiểm thử bảo mật trong quá trình phát triển và nghiệm thu |
| 8.30 | **Outsourced development** | Chỉ đạo, giám sát và review hoạt động phát triển thuê ngoài |
| 8.31 | **Separation of development, test and production environments** | Tách biệt và bảo vệ các môi trường |

Các control liên quan khác: 8.4 *Access to source code*, 8.8 *Management of technical vulnerabilities*, 8.9 *Configuration management*, 8.32 *Change management*, 8.33 *Test information*. Hướng dẫn chi tiết cho từng control nằm ở **ISO/IEC 27002:2022**. (Danh sách control liên quan dựa trên kiến thức chung, **chưa đối chiếu từng control** trong lượt kiểm tra này.)

### 5.2. ISO/IEC 27034 – Application security
Bộ tiêu chuẩn nhiều phần: [ISO-27034-1] [ISO-27034-2] [ISO-27034-3] [ISO-27034-5] [ISO-27034-6] [ISO-27034-7]

| Phần | Tên | Năm |
|---|---|---|
| 27034-1 | Overview and concepts | 2011 |
| 27034-2 | Organization normative framework | 2015 |
| 27034-3 | Application security management process | 2018 |
| 27034-4 | Validation and verification | **(chưa xác minh trạng thái, có thể chưa xuất bản)** |
| 27034-5 | Protocols and application security controls data structure | 2017 |
| 27034-6 | Case studies | 2016 |
| 27034-7 | Assurance prediction framework | 2018 |

Khái niệm chính:
- **ONF** (Organization Normative Framework): kho tri thức bảo mật ứng dụng ở cấp tổ chức.
- **ANF** (Application Normative Framework): tập con của ONF áp dụng cho từng ứng dụng.
- **ASC** (Application Security Control): đơn vị kiểm soát có cấu trúc dữ liệu chuẩn theo Phần 5.
- **Level of Trust**: mức tin cậy mục tiêu (*Expected*) và mức thực tế (*Actual*) của ứng dụng.

27034 **không chứng nhận được** như 27001. Nó định hướng quy trình nhiều hơn là liệt kê thực hành kỹ thuật cụ thể.

### 5.3. IEC 62443-4-1:2018 – Secure product development lifecycle requirements (IACS/OT)
- Tên đầy đủ: *Security for industrial automation and control systems – Part 4-1: Secure product development lifecycle requirements*, Ed. 1.0, 2018 (ISA phát hành song song với tên ISA-62443-4-1). [IEC-62443-4-1] [ISA-62443-4-1-TOC]
- **8 practices** (theo mục lục chính thức của ISA): [ISA-62443-4-1-TOC]
  1. **Practice 1 – Security management (SM)**
  2. **Practice 2 – Specification of security requirements (SR)**
  3. **Practice 3 – Secure by design (SD)**
  4. **Practice 4 – Secure implementation (SI)**
  5. **Practice 5 – Security verification and validation testing (SVV)**
  6. **Practice 6 – Management of security-related issues (DM)**
  7. **Practice 7 – Security update management (SUM)**
  8. **Practice 8 – Security guidelines (SG)**
- Có **maturity model** (mục 4.2, Table 1 – Maturity levels) gồm 4 mức. Theo hiểu biết chung, 4 mức này phỏng theo CMMI: Initial, Managed, Defined/Practiced, Improving **(tên các mức chưa xác minh)**. Tiêu chuẩn cũng quy định mức độc lập tối thiểu giữa tester và developer (Table 3).
- Dùng làm cơ sở cho chứng nhận **ISASecure SDLA** và chứng nhận theo IECEE **(chưa xác minh chi tiết chương trình)**.

### 5.4. PCI Software Security Framework (SSF)
- **PA-DSS** bị **retire ngày 28/10/2022**, thay bằng 2 tiêu chuẩn thuộc PCI SSF: [PCI-PADSS]
  - **PCI Secure Software Standard**: đánh giá **sản phẩm** phần mềm thanh toán. **v1.2** (12/2022) bổ sung Web Software Module. **v2.0 công bố 15/01/2026**, với các thay đổi: tài liệu đi kèm *Sensitive Asset Identification*; cho phép đánh giá SDK (kể cả EMVCo 3DS SDK, về sau sẽ thay PCI 3DS SDK Standard); wildcard cho thay đổi không ảnh hưởng bảo mật; quy trình delta change mới. Có giai đoạn chuyển tiếp 12 tháng từ v1.2.1, tính từ khi có đào tạo assessor. [PCI-SSS-v2] [PCI-SSS-v12]
  - **PCI Secure SLC Standard**: đánh giá **quy trình vòng đời phát triển** của nhà cung cấp (governance, threat identification, phát hiện và giảm thiểu lỗ hổng, security testing, change management, cập nhật an toàn, giao tiếp với stakeholder). Draft v2.0 lấy ý kiến 15/05–15/06/2026. **v2.0 phát hành 28/09/2026** theo usd AG (một tổ chức đánh giá PCI), **(nguồn thứ cấp; chưa xác minh trên trang PCI SSC)**. Các thay đổi được nêu: thêm vai trò SSLC Steward, thêm Security Objective 8 về secure software retirement, yêu cầu mới về công cụ AI và rủi ro chuỗi cung ứng. [PCI-SSLC-RFC] [usd-SSLC-v2]

### 5.5. CISA Secure by Design
- Hướng dẫn *Shifting the Balance of Cybersecurity Risk: Principles and Approaches for Secure by Design Software*: bản đầu **04/2023**, bản cập nhật **16/10/2023**. Bản cập nhật do CISA, NSA, FBI và các đối tác quốc tế đồng ký, có bổ sung khuyến nghị cho phần mềm và mô hình AI. [CISA-SbD-Update] [CISA-SbD-PDF]
- **3 nguyên tắc cốt lõi:**
  1. **Take ownership of customer security outcomes**: nhà sản xuất chịu trách nhiệm về kết quả bảo mật của khách hàng, không đẩy gánh nặng cho khách hàng; bảo mật mặc định, không tính thêm phí.
  2. **Embrace radical transparency and accountability**: minh bạch, công bố CVE/advisory đầy đủ và chính xác (có CWE, CPE), chia sẻ bài học.
  3. **Lead from the top**: lãnh đạo cấp cao trực tiếp dẫn dắt. Trong PDF, đề mục của nguyên tắc này là "Build organizational structure and leadership to achieve these goals".
- Kèm theo là **Secure by Design tactics** và **Secure by Default tactics** (bỏ mật khẩu mặc định, MFA mặc định, SSO không thu phí, audit log mặc định...), cùng chuỗi **Secure by Design Alerts** (ví dụ loại bỏ XSS, OS command injection, buffer overflow).
- **Secure by Design Pledge** (công bố **05/2024** tại RSA Conference, ban đầu có 68 nhà sản xuất; đến cuối 2024 có **hơn 250 công ty** ký). Pledge là cam kết **tự nguyện, không ràng buộc pháp lý**, áp dụng cho phần mềm doanh nghiệp (on-prem, cloud, SaaS). Doanh nghiệp ký cam kết chứng minh **tiến bộ đo được trong vòng 1 năm** với **7 mục tiêu**: [CISA-Pledge-PDF] [CISA-Pledge-News] [CISA-2024YIR]

| # | Mục tiêu | Nội dung |
|---|---|---|
| 1 | Multi-factor authentication (MFA) | Tăng đo được mức sử dụng MFA trên các sản phẩm |
| 2 | Default passwords | Giảm đo được mật khẩu mặc định dùng chung (dùng mật khẩu khởi tạo ngẫu nhiên, duy nhất cho từng instance) |
| 3 | Reducing entire classes of vulnerability | Giảm đáng kể ít nhất một lớp lỗ hổng (SQLi, XSS, memory safety...) |
| 4 | Security patches | Tăng đo được tỷ lệ khách hàng cài bản vá (ví dụ bật auto-update) |
| 5 | Vulnerability disclosure policy | Công bố VDP cho phép thử nghiệm thiện chí, cam kết không kiện nhà nghiên cứu |
| 6 | CVEs | Minh bạch trong báo cáo lỗ hổng: CVE có trường CWE và CPE chính xác; phát hành CVE kịp thời cho lỗ hổng critical/high |
| 7 | Evidence of intrusions | Tăng đo được khả năng của khách hàng trong việc thu thập bằng chứng xâm nhập (log...) |

- Ghi chú: Trang cisa.gov chặn truy cập tự động (HTTP 403) trong lượt kiểm tra. Nội dung trên được xác minh qua kết quả tìm kiếm trỏ tới chính PDF của Pledge và thông cáo của CISA. Trạng thái chương trình SbD năm 2025–2026 (sau thay đổi nhân sự và chính sách của CISA) **chưa xác minh**.

---

## 6. So sánh tổng hợp

| Tiêu chí | Microsoft SDL | NIST SSDF | OWASP SAMM v2 | BSIMM16 | ISO/IEC 27001:2022 | IEC 62443-4-1 | PCI SSF |
|---|---|---|---|---|---|---|---|
| Loại | Bộ thực hành của nhà sản xuất | Bộ thực hành cấp cao (outcome-based) | Maturity model **prescriptive** | Maturity model **descriptive** (quan sát) | Hệ thống quản lý (ISMS) | Yêu cầu quy trình phát triển sản phẩm | Tiêu chuẩn đánh giá sản phẩm và quy trình |
| Đơn vị cấu trúc | 10 practices | 4 nhóm, 19 practices (v1.1) / 21 (v1.2 draft), có tasks | 5 functions, 15 practices, 30 streams, 90 activities | 4 domains, 12 practices, 128 activities | 93 controls (8.25–8.31 cho phát triển) | 8 practices, 4 maturity levels | Control objectives |
| Cách đánh giá | Nội bộ Microsoft | Tự chứng thực/đối chiếu (từng gắn với CISA Form) | Tự đánh giá/expert, điểm 0–3 | Đánh giá bởi Black Duck, so với data pool | Audit chứng nhận bên thứ ba | Chứng nhận (ISASecure SDLA, IECEE) | Đánh giá bởi assessor được PCI công nhận |
| Chứng nhận | Không | Không | Không | Không (có scorecard) | **Có** | **Có** | **Có** (listing PCI) |
| Chi phí tài liệu | Miễn phí | Miễn phí | Miễn phí, mã nguồn mở | Báo cáo miễn phí (đăng ký), đánh giá có phí | Có phí | Có phí | Miễn phí tài liệu; đánh giá có phí |
| Đối tượng chính | Nhà sản xuất phần mềm nói chung | Nhà cung cấp cho chính phủ Mỹ; mọi tổ chức | Mọi tổ chức, nhất là muốn lập lộ trình | Tổ chức lớn muốn benchmark | Mọi tổ chức cần ISMS | Nhà sản xuất thiết bị/phần mềm ICS/OT | Nhà cung cấp phần mềm thanh toán |

---

## 7. Bảng ánh xạ (mapping) giữa các framework ở mức thực hành chính

> **Cách đọc:** Cột BSIMM ghi các activity mà chính SSDF dẫn chiếu trong cột References (bản v1.2 draft; NIST dẫn chiếu theo BSIMM12). Theo chính báo cáo BSIMM16 (Table 3), từ khi SSDF ra đời có 13 activity đã đổi level nên **đổi mã**, ảnh hưởng 16 task SSDF (ví dụ SM2.2 → SM1.7, SE2.2 → SE1.4, CMVM2.1 → CMVM1.4, CMVM2.2 → CMVM1.3, AA1.3 → AA2.4, SR2.4 → SR1.5, SR3.1 → SR2.7, CR1.6 → CR2.8); mã BSIMM16 tương ứng được ghi trong ngoặc. Cột SAMM v2 là ánh xạ **do tác giả tài liệu này lập** theo tên practice/stream, vì SSDF dẫn chiếu theo mã SAMM 1.5. Nên dùng bảng ánh xạ chính thức của OWASP SAMM (owaspsamm.org/resources/mappings) để đối chiếu. Cột ISO 27001 là ánh xạ gần đúng tới Annex A.

| SSDF | SAMM v2 (practice – stream) | BSIMM (theo SSDF References, chọn lọc) | ISO/IEC 27001:2022 Annex A |
|---|---|---|---|
| PO.1 Security requirements | Policy & Compliance; Security Requirements (Software Req., Supplier Security) | CP1.1, CP1.3, SR1.1, SR2.2, SM1.4 | 8.25, 8.26, 5.19–5.21 (supplier) |
| PO.2 Roles & responsibilities | Education & Guidance; Strategy & Metrics | SM1.1, SM2.3, T1.1, T1.7, CR1.7 | 5.2, 6.3 |
| PO.3 Toolchains | Secure Build – Build Process | CR1.4, ST1.4, SE2.7 | 8.25 |
| PO.4 Criteria for security checks | Strategy & Metrics – Measure and Improve; Defect Mgmt – Metrics and Feedback | SM1.4, SM2.1, SM2.2 (BSIMM16: SM1.7), CP2.2 | 8.25, 8.29 |
| PO.5 Secure dev environments | Secure Build; Environment Management | *(không có BSIMM trong SSDF)*; BSIMM16 đề xuất (không chính thức) SE3.10 cho PO.5, SE3.9 cho PO.1/PO.3 | 8.31, 8.4, 8.1 |
| PO.6 Continuous improvement *(draft)* | Strategy & Metrics – Measure and Improve | *(không dẫn chiếu)* | 10.1 (Continual improvement, phần thân ISO 27001) |
| PS.1 Protect code | Secure Build; Secure Deployment – Secret Mgmt | SE2.4 | 8.4, 8.32 |
| PS.2 Release integrity | Secure Deployment – Deployment Process | SE2.4 | 8.32 |
| PS.3 Archive releases / provenance | Secure Build – Software Dependencies | SE3.6 | 8.32, 8.9 |
| PS.4 Robust updates *(draft)* | Environment Mgmt – Patching and Updating | *(không dẫn chiếu)* | 8.8, 8.32 |
| PW.1 Secure design / threat modeling | Threat Assessment; Secure Architecture | AA1.1–AA2.2, AM1.2, SFD1.1, SFD2.1, SR1.1 | 8.27, 8.26 |
| PW.2 Design review | Architecture Assessment | AA1.1, AA1.2, AA1.3 (BSIMM16: AA2.4), AA2.1, AA3.1 | 8.27 |
| PW.4 Reuse well-secured software / third-party | Secure Build – Software Dependencies; Secure Architecture – Technology Mgmt | SFD2.1, SR1.1, SR2.4 (BSIMM16: SR1.5), SR3.1 (BSIMM16: SR2.7), SE3.6 | 8.25, 8.30, 5.21 |
| PW.5 Secure coding | Education & Guidance; Security Requirements | SR3.3, CR1.4, CR3.5 | **8.28** |
| PW.6 Build/compiler hardening | Secure Build – Build Process | SE2.4, SE3.2 | 8.25, 8.28 |
| PW.7 Code review / SAST | Security Testing (Scalable Baseline); Defect Management | CR1.2, CR1.4, CR1.5, CR1.6 (BSIMM16: CR2.8), CR2.6 | 8.28, 8.29 |
| PW.8 Test executable (DAST, fuzz, pentest) | Security Testing; Requirements-driven Testing | ST1.1, ST1.3, ST2.4, PT1.1, PT1.2, PT1.3 | **8.29** |
| PW.9 Secure defaults | Environment Mgmt – Configuration Hardening | SE2.2 (BSIMM16: SE1.4) | 8.9, 8.27 |
| RV.1 Identify vulnerabilities | Incident Mgmt – Incident Detection; Defect Mgmt | CMVM1.1, CMVM1.2, CMVM2.1 (BSIMM16: CMVM1.4), CMVM3.4, AM1.5 | 8.8, 5.24–5.26 |
| RV.2 Assess & remediate | Defect Management; Environment Mgmt – Patching | CMVM1.2, CMVM2.1 (BSIMM16: CMVM1.4), CMVM2.2 (BSIMM16: CMVM1.3) | 8.8 |
| RV.3 Root cause analysis | Incident Mgmt; Defect Mgmt – Metrics and Feedback | CMVM3.1, CMVM3.2, CP3.3, CR3.3 | 5.27 (Learning from incidents), 10.2 |

Ánh xạ phụ (theo SSDF References): IEC 62443-4-1 được dẫn chiếu ở hầu hết practice. Ví dụ: PO.1 → SM-7, SM-9; PW.4 → SM-9, SM-10; PW.6 → SI-2; RV.2 → DM-2, DM-3. [NIST-218r1-PDF]

---

## 8. Hướng dẫn chọn framework theo loại tổ chức

| Loại tổ chức / bối cảnh | Lựa chọn chính | Bổ trợ | Lý do |
|---|---|---|---|
| Startup / SME, đội nhỏ, chưa có chương trình AppSec | **OWASP SAMM** (đặt target level 1 cho các practice ưu tiên) + **OWASP ASVS** | Microsoft SDL 10 practices làm checklist | Miễn phí, có công cụ tự đánh giá, lộ trình từng bước |
| Nhà cung cấp phần mềm cho chính phủ Mỹ / chuỗi cung ứng | **NIST SSDF** (theo dõi v1.2 khi final) | SAMM để đo trưởng thành; SLSA và SBOM cho PS.* | SSDF vẫn là tham chiếu chính trong M-26-05; nhiều hợp đồng vẫn có thể yêu cầu attestation |
| Doanh nghiệp cần chứng nhận ISMS (ngân hàng, viễn thông, outsourcing tại Việt Nam) | **ISO/IEC 27001:2022** (8.25–8.31) | SSDF/SAMM để triển khai chi tiết nội dung các control | 27001 chỉ yêu cầu "có quy tắc"; SSDF/SAMM cho biết "làm gì, làm thế nào" |
| Tổ chức lớn, nhiều BU, muốn so với ngành | **BSIMM** | SAMM cho đánh giá nội bộ giữa các kỳ | Dữ liệu benchmark của 111 tổ chức, theo ngành |
| Nhà sản xuất thiết bị/phần mềm OT, ICS, IoT công nghiệp | **IEC 62443-4-1** (+ 4-2 cho yêu cầu kỹ thuật component) | SSDF (đã ánh xạ sẵn sang 62443) | Yêu cầu của khách hàng ngành công nghiệp, có chứng nhận |
| Nhà cung cấp phần mềm thanh toán | **PCI Secure Software Standard v2.0** + **Secure SLC Standard** | PCI DSS v4.x (Req. 6) cho bên triển khai | Bắt buộc để được liệt kê trong danh sách của PCI SSC |
| Nhà sản xuất bán sản phẩm số vào EU | **SSDF hoặc IEC 62443-4-1** làm nền | CISA Secure by Design (nguyên tắc), SAMM | Đáp ứng yêu cầu thiết yếu và nghĩa vụ xử lý lỗ hổng của EU CRA (xem tài liệu riêng về CRA) |
| Phát triển hệ thống/mô hình AI | **SP 800-218A** + SDL for AI (Microsoft, 2026) | OWASP Top 10 for LLM, NIST AI RMF | Bổ sung thực hành đặc thù cho dữ liệu và mô hình |

**Nguyên tắc kết hợp được khuyến nghị:** dùng **SSDF làm "ngôn ngữ chung"** (outcome) → **SAMM để đo và lập lộ trình** → **BSIMM để benchmark** (nếu có ngân sách) → **ISO 27001 / IEC 62443 / PCI để chứng nhận** theo yêu cầu thị trường. SSDF đã có sẵn cột References tới hầu hết các framework khác, nên có thể làm "xương sống" cho bảng ánh xạ nội bộ.

---

## 9. Nguồn tham khảo

**Microsoft**
- [MS-SDL-Practices] Microsoft SDL Practices: https://www.microsoft.com/en-us/securityengineering/sdl/practices
- [MS-SDL] Microsoft SDL: https://www.microsoft.com/en-us/securityengineering/sdl
- [MS-SDL-2024] Evolving Microsoft SDL (07/03/2024): https://www.microsoft.com/en-us/security/blog/2024/03/07/evolving-microsoft-security-development-lifecycle-sdl-how-continuous-sdl-can-help-you-build-more-secure-software/
- [MS-SDL-AI-2026] Microsoft SDL: Evolving security practices for an AI-powered world (03/02/2026): https://www.microsoft.com/en-us/security/blog/2026/02/03/microsoft-sdl-evolving-security-practices-for-an-ai-powered-world/
- [MS-SFI] Announcing Microsoft Secure Future Initiative (02/11/2023): https://www.microsoft.com/en-us/security/blog/2023/11/02/announcing-microsoft-secure-future-initiative-to-advance-security-engineering/
- [MS-TwC] Celebrating 20 Years of Trustworthy Computing (21/01/2022): https://www.microsoft.com/en-us/security/blog/2022/01/21/celebrating-20-years-of-trustworthy-computing/

**NIST / chính phủ Mỹ**
- [NIST-SSDF-Pubs] SSDF Publications: https://csrc.nist.gov/projects/ssdf/publications
- [NIST-218] SP 800-218 v1.1 (Final): https://csrc.nist.gov/pubs/sp/800/218/final
- [NIST-218r1] SP 800-218r1 ipd (SSDF v1.2 draft): https://csrc.nist.gov/pubs/sp/800/218/r1/ipd
- [NIST-218r1-PDF] https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218r1.ipd.pdf
- [NIST-218r1-News] https://csrc.nist.gov/news/2025/draft-ssdf-version-1-2
- [NIST-218A] SP 800-218A: https://csrc.nist.gov/pubs/sp/800/218/a/final
- [NIST-EO14028] NIST – EO 14028 Software Supply Chain Security Guidance: https://www.nist.gov/itl/executive-order-14028-improving-nations-cybersecurity/software-supply-chain-security-guidance-10
- [NIST-EO14306] https://csrc.nist.gov/Topics/Laws-and-Regulations/executive-documents/Executive-Order-14306
- [OMB-M-26-05] OMB M-26-05 (23/01/2026): https://www.whitehouse.gov/wp-content/uploads/2026/01/M-26-05-Adopting-a-Risk-based-Approach-to-Software-and-Hardware-Security.pdf
- [CISA-Form] Secure Software Development Attestation Form: https://www.cisa.gov/secure-software-attestation-form
- [CISA-Form-News] https://www.cisa.gov/news-events/news/effort-bolster-government-cybersecurity-biden-administration-takes-step-ensure-secure-development
- [CISA-RSAA] https://www.cisa.gov/news-events/news/cisa-publishes-repository-software-attestation-and-artifacts
- (Nguồn thứ cấp về ánh xạ Form ↔ SSDF) Chainguard: https://edu.chainguard.dev/software-security/secure-software-development/minimum-attestation-references/

**OWASP SAMM**
- [SAMM-Model] https://owaspsamm.org/model/
- [SAMM-SM] https://owaspsamm.org/model/governance/strategy-and-metrics/
- [SAMM-GH] https://github.com/owaspsamm/core (model/streams/*.yml; releases)
- [SAMM-v2-Release] https://owaspsamm.org/blog/2020/01/31/samm2-release
- [SAMM-Assessment] https://owaspsamm.org/assessment/
- [SAMM-AssessGuide] https://owaspsamm.org/docs/assessment/guide/
- [SAMM-Scoring] https://owaspsamm.org/blog/samm-relative-scoring/
- [SAMM-QuickStart] https://owaspsamm.org/docs/getting-started/

**BSIMM**
- [BD-BSIMM16] BSIMM16 Report 2026: https://www.blackduck.com/resources/analyst-reports/bsimm.html (PDF: https://blackduck.com/content/dam/black-duck/en-us/reports/bsimm-report.pdf)
- [BD-BSIMM16-PR] https://news.blackduck.com/2026-02-04-Black-Duck-Releases-BSIMM16-Revealing-AI-and-Regulatory-Compliance-Reshaping-Application-Security-Processes

**ISO/IEC, IEC**
- [ISMS-825] https://www.isms.online/iso-27001/annex-a-2022/8-25-secure-development-life-cycle-2022/
- [Advisera-825] https://advisera.com/iso27001/control-8-25-secure-development-life-cycle/
- [DQS-825] https://www.dqsglobal.com/en/explore/blog/architecting-secure-software-with-iso-27001-controls-a.8.25-–-a.8.27
- [ISO-27034-1] https://www.iso.org/standard/44378.html
- [ISO-27034-2] https://www.iso.org/standard/55582.html
- [ISO-27034-3] https://www.iso.org/standard/55583.html
- [ISO-27034-5] https://www.iso.org/standard/55585.html
- [ISO-27034-6] https://www.iso.org/standard/60804.html
- [ISO-27034-7] https://www.iso.org/standard/66229.html
- [IEC-62443-4-1] https://webstore.iec.ch/en/publication/33615
- [ISA-62443-4-1-TOC] https://www.isa.org/getmedia/99afef02-46b1-4d75-9b46-4c4531fd1c34/isa-62443-4-1-toc.pdf

**PCI SSC**
- [PCI-PADSS] https://www.pcisecuritystandards.org/standards/pa-dss/
- [PCI-SSS-v12] https://blog.pcisecuritystandards.org/just-published-new-pci-software-security-standards
- [PCI-SSS-v2] https://blog.pcisecuritystandards.org/pci-ssc-releases-version-2.0-of-the-pci-secure-software-standard
- [PCI-SSLC-RFC] https://blog.pcisecuritystandards.org/request-for-comments-draft-pci-secure-slc-standard-v2.0
- [usd-SSLC-v2] (nguồn thứ cấp) https://www.usd.de/en/pci-secure-software-lifecycle-standard-v2-0-update/

**CISA Secure by Design**
- [CISA-SbD] https://www.cisa.gov/securebydesign
- [CISA-SbD-Update] https://www.cisa.gov/news-events/alerts/2023/10/16/cisa-nsa-fbi-and-international-partners-release-updated-secure-design-guidance
- [CISA-SbD-PDF] https://www.cisa.gov/sites/default/files/2023-10/SecureByDesign_1025_508c.pdf
- [CISA-Pledge-PDF] https://www.cisa.gov/sites/default/files/2024-05/CISA%20Secure%20by%20Design%20Pledge_508c.pdf
- [CISA-Pledge-News] https://www.cisa.gov/news-events/news/cisa-announces-secure-design-commitments-leading-technology-providers
- [CISA-2024YIR] https://www.cisa.gov/about/2024YIR

---

## Ghi chú kiểm định

- Ngày kiểm định: 23/12/2026 (kiểm định độc lập).
- Đã kiểm khoảng 95 khẳng định, đối chiếu trực tiếp với: trang Microsoft SDL Practices và 2 blog SDL (2024, 2026); PDF NIST SP 800-218 v1.1 và SP 800-218r1 ipd (tên practice, PO.6/PS.4, ghi chú PW.3, cột References BSIMM/SAMM/IEC 62443); trang CSRC SSDF Publications; văn bản EO 14306 (govinfo/whitehouse.gov); PDF OMB M-26-05; repo GitHub owaspsamm/core (30 stream, release v2.1.0/v2.2.0); blog SAMM scoring; thông cáo và PDF báo cáo BSIMM16; blog PCI SSC (Secure Software Standard v2.0); kết quả tìm kiếm cho CISA SbD, Pledge, ISO/IEC 27034.
- Số lỗi đã sửa: 5
  1. EO 14306 sửa đổi EO 13694 và EO 14144, không phải "EO 14144 và EO 14028"; bổ sung hạn chót SSDF.
  2. Bảng ánh xạ, dòng PW.4: SSDF không dẫn chiếu CR1.4 cho PW.4; thay bằng SE3.6 (đúng theo SSDF References).
  3. Bảng ánh xạ: khẳng định "mã activity nhìn chung vẫn còn trong BSIMM16" sai một phần; BSIMM16 Table 3 cho thấy 13 activity đã đổi mã. Đã bổ sung mã BSIMM16 tương ứng.
  4. Dòng PO.5: SE3.9 được BSIMM16 đề xuất cho PO.1/PO.3, không phải PO.5 (PO.5 là SE3.10).
  5. URL ISO/IEC 27034-2 và 27034-3 bị tráo (27034-2 = 55582, 27034-3 = 55583).
  - Chỉnh nhỏ: SAMM v2.2.0 là GitHub release (release notes để trống), không chỉ là tag.
- Còn để ngỏ: ngày phát hành PCI Secure SLC v2.0 (28/09/2026) vẫn chỉ có nguồn thứ cấp; tên 4 maturity level của IEC 62443-4-1; số "hơn 250 công ty" ký Pledge lấy từ blog CISA (không ghi ngày); các ánh xạ SAMM v2 và ISO 27001 do tác giả tự suy ra (hợp lý nhưng không có nguồn chính thức).

