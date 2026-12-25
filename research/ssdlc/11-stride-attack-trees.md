# 11 – STRIDE và Cây tấn công (Attack Trees) chuyên sâu

> Môn: An toàn ứng dụng và hệ thống – NT2201 (Cao học UIT)
> Tài liệu liên quan: [02 §4.3](02-requirements-design.md#43-stride-và-stride-per-element) (STRIDE cơ bản), [02 §4.6](02-requirements-design.md#46-attack-trees-bruce-schneier) (attack tree cơ bản), [08](08-threat-modeling-practice.md) (quy trình, risk rating, ADTree/ADTool, công cụ TMaC, gamification), [09](09-threat-modeling-domains.md) (theo loại hệ thống), [10](10-trust-boundary-vulnerability.md) (trust boundary, vulnerability), [06](06-ai-llm-secure-development.md) (AI/LLM).
> Cập nhật: 24/12/2026. Tên paper, tác giả, năm, venue, CWE/CAPEC/ATT&CK ID và phiên bản công cụ được đối chiếu với nguồn chính thức. CWE đối chiếu với **CWE 5.1 (16/12/2026)**, CAPEC với **CAPEC 3.9 (24/01/2023)**, ATT&CK với **Enterprise ATT&CK v20.2 (23/12/2026)** (tải từ `mitre-attack/attack-stix-data`). Điều gì chưa đối chiếu được ghi **(chưa xác minh)**. Số liệu trong các ví dụ attack tree là **giả định để minh họa**, không phải số đo thực tế; mọi phép tính đã được kiểm lại bằng script.

---

## Mục lục

**Phần A – STRIDE**
1. [Lịch sử và nguồn gốc](#1-lịch-sử-và-nguồn-gốc-stride)
2. [Từng loại S/T/R/I/D/E chi tiết](#2-từng-loại-stride-chi-tiết)
3. [STRIDE-per-element và STRIDE-per-interaction](#3-stride-per-element-và-stride-per-interaction)
4. [Áp dụng STRIDE từng bước: ví dụ mobile banking hoàn chỉnh](#4-áp-dụng-stride-từng-bước-ví-dụ-mobile-banking)
5. [Mở rộng, biến thể và ánh xạ](#5-mở-rộng-biến-thể-và-ánh-xạ)
6. [Hạn chế, phê bình và nghiên cứu thực nghiệm](#6-hạn-chế-phê-bình-và-nghiên-cứu-thực-nghiệm)

**Phần B – Attack Trees**
7. [Lịch sử](#7-lịch-sử-attack-tree)
8. [Cấu trúc](#8-cấu-trúc-attack-tree)
9. [Định lượng bottom-up và ví dụ tính số](#9-định-lượng-bottom-up)
10. [Attack-Defense Tree, attack graph, fault tree](#10-attack-defense-tree-attack-graph-và-fault-tree)
11. [Xây dựng attack tree trong thực tế và công cụ](#11-xây-dựng-attack-tree-trong-thực-tế)
12. [Hai ví dụ hoàn chỉnh](#12-hai-ví-dụ-attack-tree-hoàn-chỉnh)
13. [Kết hợp STRIDE + attack tree](#13-kết-hợp-stride-và-attack-tree)
14. [Bài tập có lời giải](#14-bài-tập-có-lời-giải)
15. [Nguồn tham khảo](#15-nguồn-tham-khảo)

---

> **Phần đã có ở 02 (không lặp lại).** 02 §4.3 đã có bảng 6 loại STRIDE ↔ thuộc tính, bảng STRIDE-per-element (MSDN 2006) và ghi chú của LeBlanc về việc các loại chồng chéo. 02 §4.6 đã tóm tắt bài *Attack Trees* của Schneier (Dr. Dobb's, 12/1999): OR/AND, quy tắc chi phí, ví dụ két sắt, và cây "thanh toán không trả đủ tiền". File này đi sâu hơn: nguồn gốc, dạng con, ánh xạ CWE/CAPEC/ATT&CK, per-interaction, ví dụ đầy đủ, định lượng, hình thức hóa và bài tập.

---

# PHẦN A – STRIDE

## 1. Lịch sử và nguồn gốc STRIDE

### 1.1. Bài báo gốc của Kohnfelder và Garg (1999): đã xác minh

- **Loren Kohnfelder và Praerit Garg**, *"The Threats to Our Products"*, đăng ngày **01/04/1999** trên **Interface**, tạp chí **nội bộ** của Microsoft. Bài này **không công khai trong hơn mười năm**. Adam Shostack gọi đây là công trình đầu tiên đưa cấu trúc vào việc *tìm* threat: nó gom các kiểu tấn công vào một mô hình (STRIDE) để giúp người ta tìm ra vấn đề ([Shostack, "20 Years of STRIDE: Looking Back, Looking Forward", 01/04/2019](https://shostack.org/blog/20-years-of-stride-looking-back-looking-forward/); bản đăng lại trên [Dark Reading](https://www.darkreading.com/20-years-of-stride-looking-back-looking-forward/a/d-id/1334275)).
- Chính Kohnfelder viết bài hồi tưởng *"Threat Modeling Retrospective"* trên Medium, liệt kê sáu loại theo cách gọi ban đầu: *Spoofing identity, Tampering data, Repudiation, Information disclosure, Denial of Service, Elevation of privilege* ([Medium](https://medium.com/@lorenkohnfelder/threat-modeling-retrospective-72910908533c); nội dung chi tiết bài Medium chỉ đọc qua trích đoạn kết quả tìm kiếm, **chưa đọc toàn văn**).
- Kohnfelder cũng là người đề xuất khái niệm **certificate** (luận văn cử nhân MIT 1978); chi tiết này là kiến thức phổ biến, **không phải trọng tâm và chưa kiểm lại nguồn gốc** trong file này.

> **Kết luận cho 02 §4.3:** nhãn "(chưa xác minh từ tài liệu gốc)" có thể thay bằng: *Kohnfelder & Garg, "The Threats to Our Products", Microsoft Interface (nội bộ), 01/04/1999 – xác nhận qua Shostack (2019) và hồi tưởng của Kohnfelder*. Bản thân tài liệu gốc vẫn không công khai.

### 1.2. Từ STRIDE đến SDL

| Mốc | Sự kiện | Nguồn |
|---|---|---|
| 01/04/1999 | Kohnfelder & Garg đưa ra STRIDE (nội bộ Microsoft) | Shostack 2019 |
| 12/2002 | **Writing Secure Code, 2nd Edition** – Michael Howard & David LeBlanc, Microsoft Press. Microsoft Press Store ghi ngày xuất bản **04/12/2002**; một số danh mục ghi 01/2003 (bản in/năm bản quyền 2003). ISBN-10 0735617228 / ISBN-13 978-0735617223. Ấn bản 2 có chương threat modeling, phổ biến STRIDE và DREAD ra bên ngoài Microsoft | [Microsoft Press Store](https://www.microsoftpressstore.com/store/writing-secure-code-9780735635500), [O'Reilly](https://www.oreilly.com/library/view/writing-secure-code/0735617228/) |
| 01/2002 → 2004 | Bill Gates gửi bản ghi nhớ Trustworthy Computing (01/2002); Microsoft SDL trở thành bắt buộc nội bộ từ 2004 (mốc 2004 theo [Microsoft SDL](https://www.microsoft.com/en-us/securityengineering/sdl); chi tiết lịch sử **chưa đối chiếu từng mốc**) | |
| 2006 | Howard & Lipner, *The Security Development Lifecycle* (Microsoft Press) – chứa bộ **STRIDE threat trees** mà Shostack (2014, Phụ lục B) ghi là nền tảng cho các cây của ông | [Shostack, Appendix B (PDF)](https://shostack.org/files/tmbookchapters/AppendixB-ThreatTrees-web.pdf) |
| 11/2006 | Hernan, Lambert, Ostwald, Shostack, *Uncover Security Design Flaws Using The STRIDE Approach*, MSDN Magazine – bảng STRIDE-per-element | [MSDN](https://learn.microsoft.com/en-us/archive/msdn-magazine/2006/november/uncover-security-design-flaws-using-the-stride-approach) |
| 09/2007 | Loạt blog của Larry Osterman (STRIDE-per-element, STRIDE mitigations) | [Osterman – STRIDE mitigations](https://learn.microsoft.com/en-us/archive/blogs/larryosterman/threat-modeling-again-stride-mitigations) |
| 2010 | Trò chơi **Elevation of Privilege** (Shostack) | §5.4 |
| 15/04/2014 | **Microsoft Threat Modeling Tool 2014** chuyển sang **STRIDE-per-interaction** | §3.2 |
| 02/2014 | Shostack, *Threat Modeling: Designing for Security* (Wiley) | |
| 01/2027 (dự kiến) | Shostack, *Threat Modeling: Designing for Security in an AI World*, 2nd Edition (theo ghi chú trên các phụ lục PDF của shostack.org) | shostack.org |

**Lưu ý thuật ngữ.** STRIDE ban đầu là danh sách *kiểu tấn công* (góc nhìn kẻ tấn công). Về sau Microsoft gắn mỗi chữ với một **thuộc tính bảo mật** (authentication, integrity, non-repudiation, confidentiality, availability, authorization), như Table B-0 của Shostack. Hai góc nhìn này bù cho nhau: một bên giúp *tìm* threat, một bên giúp *chọn* mitigation.

---

## 2. Từng loại STRIDE chi tiết

Danh mục mitigation dưới đây theo cấu trúc **chương 8 "Defensive Tactics and Technologies"** của Shostack (2014, tr. 145–166). Chương này được sắp xếp theo STRIDE, với các mục *Authentication: Mitigating Spoofing*, *Integrity: Mitigating Tampering*, *Non-Repudiation: Mitigating Repudiation*, *Confidentiality: Mitigating Information Disclosure*, *Availability: Mitigating Denial of Service*, *Authorization: Mitigating Elevation of Privilege* (tiêu đề và số trang đối chiếu qua mục lục Wiley/O'Reilly; **chưa đọc toàn văn chương 8**, nên các công nghệ cụ thể trong bảng là người viết bổ sung theo thực hành hiện hành). Bổ sung thêm danh sách "mitigation chuẩn" của Osterman (2007): S → authentication; T → chữ ký số, MAC, ACL, input validation; R → secure log/audit kết hợp xác thực mạnh; I → mã hóa, ACL; D → ACL, firewall, quota, thiết kế high availability; E → ACL/kiểm tra quyền, input validation.

Dạng con (sub-threats) lấy từ các **threat tree STRIDE-per-element** trong Phụ lục B của Shostack (ví dụ Figure B-1 "Spoofing an external entity (client)": *obtain existing credentials* (transit, federation, change management, storage), *backup authentication* (KBA, e-mail, chained authentication), *authentication UI*...; Figure B-2 "Spoofing a process": *name squatting, load path, remote system spoofing*; Figure B-4 "Tampering with a process": *corrupt state, call chain, subprocess or dependency*; Figure B-12 "Denial of service against a process": *consume application resource, consume fundamental resource, input validation failures, hold locks*; Figure B-15 "Elevation of privilege against a process": *dynamic corruption (input validation failure, access to memory)*...).

> Từ ATT&CK **v19.0** (vẫn giữ nguyên ở v20.2) có thay đổi đáng chú ý: tactic **TA0005 nay tên là "Stealth"** (trước là Defense Evasion), có tactic mới **TA0112 "Defense Impairment"**; T1562 *Impair Defenses* bị **revoke**, thay bằng **T1685 "Disable or Modify Tools"**; T1070.001 → T1685.005; T1656 *Impersonation* → **T1684.001**. Tài liệu cũ dùng ID cũ cần cập nhật.

### 2.1. S – Spoofing (giả mạo danh tính)

| Mục | Nội dung |
|---|---|
| Định nghĩa | Giả làm một người, một process, một máy hay một nguồn dữ liệu khác |
| Thuộc tính vi phạm | **Authentication** |
| Dạng con | Đánh cắp/đoán credential (phishing, stuffing, brute force); đánh cắp/giả session token, cookie, JWT; giả process/binary (DLL search-order, name squatting, `PATH`); giả máy/endpoint (DNS, ARP, rogue AP, CA giả); giả nguồn dữ liệu (IP spoof, email spoof, webhook giả); lạm dụng cơ chế khôi phục (reset mật khẩu, SIM swap) |
| Ví dụ web | Credential stuffing vào `/login`; JWT `alg=none`; session fixation |
| Ví dụ mobile | Ứng dụng repackaged gọi API thay app thật; đăng ký cùng custom URI scheme để chặn OAuth code |
| Ví dụ cloud | Dùng access key bị lộ; giả workload identity khi IMDSv1 bị SSRF |
| Ví dụ OS | DLL hijacking; giả named pipe/socket trước service thật (EoP card "2 of Spoofing") |
| CWE | CWE-287 Improper Authentication; CWE-290 Authentication Bypass by Spoofing; CWE-294 Authentication Bypass by Capture-replay; CWE-307 Improper Restriction of Excessive Authentication Attempts; CWE-347 Improper Verification of Cryptographic Signature; CWE-384 Session Fixation; CWE-640 Weak Password Recovery Mechanism for Forgotten Password; CWE-798 Use of Hard-coded Credentials; CWE-940 Improper Verification of Source of a Communication Channel |
| CAPEC | CAPEC-151 Identity Spoofing; CAPEC-600 Credential Stuffing; CAPEC-16 Dictionary-based Password Attack; CAPEC-49 Password Brute Forcing; CAPEC-593 Session Hijacking; CAPEC-61 Session Fixation; CAPEC-196 Session Credential Falsification through Forging; CAPEC-98 Phishing; CAPEC-194 Fake the Source of Data |
| ATT&CK | TA0006 Credential Access: T1110.004 Credential Stuffing, T1539 Steal Web Session Cookie, T1606.001 Forge Web Credentials: Web Cookies, T1621 MFA Request Generation, T1111 MFA Interception; TA0001: T1566.002 Spearphishing Link, T1078 Valid Accounts; T1684.001 Impersonation (tactic Stealth) |
| Mitigation (Shostack ch.8: *Authentication*) | Xác thực người: MFA chống phishing (FIDO2/WebAuthn, passkey), kiểm tra mật khẩu bị lộ, rate limit; xác thực máy/dịch vụ: mTLS, SPIFFE/SPIRE, workload identity (OIDC federation); xác thực mã: code signing (Authenticode, Sigstore), app attestation (Play Integrity, App Attest); xác thực dữ liệu: HMAC webhook, DKIM/SPF/DMARC; token: ký và kiểm `alg`/`aud`/`iss`/`exp`, token gắn khóa (DPoP RFC 9449, mTLS-bound) |

### 2.2. T – Tampering (sửa đổi trái phép)

| Mục | Nội dung |
|---|---|
| Định nghĩa | Sửa dữ liệu (trên đường truyền, khi lưu, trong bộ nhớ) hoặc sửa mã/cấu hình |
| Thuộc tính vi phạm | **Integrity** |
| Dạng con | Sửa message trên kênh (MITM); sửa tham số do client kiểm soát (giá, role, ID ẩn); injection (SQL, NoSQL, command, template) làm thay đổi ý nghĩa lệnh; sửa file/registry/config; sửa bộ nhớ process (hooking, Frida); sửa thứ tự/thời điểm (replay, race, TOCTOU); sửa mã/phụ thuộc trong chuỗi cung ứng; cache poisoning |
| Ví dụ web | Sửa `price` trong request; SQLi `UPDATE`; prototype pollution |
| Ví dụ mobile | Patch APK bỏ kiểm tra root; hook hàm kiểm tra PIN |
| Ví dụ cloud | Sửa object S3 khi bucket cho phép ghi công khai; sửa Terraform state |
| Ví dụ OS | Ghi đè binary service có ACL yếu; sửa `/etc/ld.so.preload` |
| CWE | CWE-345 Insufficient Verification of Data Authenticity; CWE-353 Missing Support for Integrity Check; CWE-924 Improper Enforcement of Message Integrity During Transmission in a Communication Channel; CWE-89 (SQLi); CWE-79 (XSS); CWE-602 Client-Side Enforcement of Server-Side Security; CWE-642 External Control of Critical State Data; CWE-915 Improperly Controlled Modification of Dynamically-Determined Object Attributes; CWE-494 Download of Code Without Integrity Check; CWE-502 Deserialization of Untrusted Data |
| CAPEC | CAPEC-94 Adversary in the Middle (AiTM); CAPEC-66 SQL Injection; CAPEC-676 NoSQL Injection; CAPEC-248 Command Injection; CAPEC-153 Input Data Manipulation; CAPEC-39 Manipulating Opaque Client-based Data Tokens; CAPEC-141 Cache Poisoning; CAPEC-26 Leveraging Race Conditions; CAPEC-184 Software Integrity Attack; CAPEC-538 Open-Source Library Manipulation |
| ATT&CK | TA0040 Impact: T1565.001 Stored Data Manipulation, T1565.002 Transmitted Data Manipulation; T1557 Adversary-in-the-Middle; T1195.001/.002 Supply Chain Compromise; T1677 Poisoned Pipeline Execution (Execution) |
| Mitigation (*Integrity*) | Kênh: TLS 1.3, mTLS; message: chữ ký số, MAC (HMAC-SHA-256), AEAD; dữ liệu lưu: ACL/IAM ghi tối thiểu, checksum, object lock/immutable storage; mã: code signing, SLSA provenance, pin dependency theo hash, verify chữ ký artifact; logic: không tin client, kiểm tra phía server, parameterized query, allow-list thuộc tính (chống mass assignment), idempotency key + nonce (chống replay) |

### 2.3. R – Repudiation (chối bỏ)

| Mục | Nội dung |
|---|---|
| Định nghĩa | Một bên (người dùng hoặc kẻ tấn công) chối đã thực hiện hành động mà hệ thống không chứng minh được điều ngược lại |
| Thuộc tính vi phạm | **Non-repudiation** (OWASP: accountability) |
| Dạng con | Không ghi log hành động quan trọng; log thiếu trường cần thiết (ai, lúc nào, từ đâu, cái gì); log bị sửa/xóa/bị chèn dòng giả (log injection); tài khoản dùng chung nên không quy được trách nhiệm; đồng hồ không đồng bộ; chiếm tài khoản (account takeover) để hành động "dưới tên" nạn nhân; chối đã gửi/nhận message (Figure B-7, B-8 của Shostack: *message repudiation, account takeover, transaction repudiation, attacks through logs*) |
| Ví dụ web | Khách chối đã đặt đơn; admin xóa dòng audit |
| Ví dụ mobile | Chối đã duyệt giao dịch trên app (không có bằng chứng thiết bị/khóa nào ký) |
| Ví dụ cloud | Kẻ tấn công tắt CloudTrail/Activity Log trước khi hành động |
| Ví dụ OS | Xóa Windows Event Log / `/var/log/auth.log` |
| CWE | CWE-778 Insufficient Logging; CWE-223 Omission of Security-relevant Information; CWE-117 Improper Output Neutralization for Logs |
| CAPEC | CAPEC-268 Audit Log Manipulation; CAPEC-93 Log Injection-Tampering-Forging |
| ATT&CK | TA0005 Stealth: T1070 Indicator Removal; TA0112 Defense Impairment: T1685 Disable or Modify Tools, T1685.002 Disable or Modify Cloud Log, T1685.005 Clear Windows Event Logs, T1685.006 Clear Linux or Mac System Logs |
| Mitigation (*Non-Repudiation*) | Audit log có cấu trúc, đủ trường; log gửi ngay ra hệ thống tách biệt (SIEM) mà người bị ghi không có quyền xóa; lưu WORM (S3 Object Lock, Azure immutable blob); hash chain/Merkle tree, transparency log; đồng bộ thời gian (NTP, timestamp có ký – RFC 3161); **chữ ký số của người dùng** trên giao dịch (khóa trong secure enclave); mỗi người một tài khoản; xác thực mạnh (repudiation chỉ chặn được nếu spoofing đã được chặn) |

> Lưu ý: nghiên cứu của Scandariato và cộng sự (§6.2) cho thấy **R là loại bị hiểu sai nhiều nhất** (nhiều false positive nhất). Mẹo: chỉ ghi threat R khi mô tả được cụ thể *ai chối cái gì* và *vì sao hệ thống không có bằng chứng*.

### 2.4. I – Information disclosure (lộ thông tin)

| Mục | Nội dung |
|---|---|
| Định nghĩa | Người không được phép đọc được thông tin |
| Thuộc tính vi phạm | **Confidentiality** |
| Dạng con | Nghe lén kênh; đọc trực tiếp data store (ACL sai, bucket public, backup không mã hóa); truy cập object của người khác (IDOR/BOLA); lộ qua thông báo lỗi, log, metadata, header; side channel (timing, cache, độ dài nén); lộ secret trong mã/ảnh container/CI log; suy diễn (aggregation); lộ qua tính năng (export, search, autocomplete) |
| Ví dụ web | `GET /api/orders/1002` trả đơn của người khác; stack trace |
| Ví dụ mobile | Token trong `SharedPreferences` dạng rõ; ảnh chụp màn hình app switcher lộ số dư |
| Ví dụ cloud | Bucket S3 public; secret trong biến môi trường đọc được qua SSRF |
| Ví dụ OS | Core dump chứa key; Spectre/Meltdown (side channel) |
| CWE | CWE-200 Exposure of Sensitive Information to an Unauthorized Actor; CWE-209 Generation of Error Message Containing Sensitive Information; CWE-312 Cleartext Storage of Sensitive Information; CWE-319 Cleartext Transmission of Sensitive Information; CWE-532 Insertion of Sensitive Information into Log File; CWE-639 Authorization Bypass Through User-Controlled Key; CWE-359 Exposure of Private Personal Information to an Unauthorized Actor; CWE-922 Insecure Storage of Sensitive Information; CWE-668 Exposure of Resource to Wrong Sphere |
| CAPEC | CAPEC-116 Excavation; CAPEC-117 Interception; CAPEC-157 Sniffing Attacks; CAPEC-37 Retrieve Embedded Sensitive Data; CAPEC-111 JSON Hijacking |
| ATT&CK | TA0009 Collection: T1530 Data from Cloud Storage, T1213 Data from Information Repositories; T1040 Network Sniffing; T1552.001 Credentials In Files; TA0010 Exfiltration: T1048, T1041, T1567 |
| Mitigation (*Confidentiality*) | Mã hóa khi truyền (TLS 1.3) và khi lưu (AES-GCM, KMS/HSM, envelope encryption); kiểm soát truy cập theo object (owner check, ABAC/ReBAC); tối thiểu hóa dữ liệu trả về và lưu trữ; redaction log; secret manager + secret scanning; xử lý lỗi chung chung; constant-time compare; Keychain/Keystore trên mobile |

### 2.5. D – Denial of Service (từ chối dịch vụ)

| Mục | Nội dung |
|---|---|
| Định nghĩa | Làm hệ thống hoặc một phần của nó không phục vụ được người dùng hợp lệ |
| Thuộc tính vi phạm | **Availability** |
| Dạng con | Cạn tài nguyên ứng dụng (thread, connection pool, queue) và tài nguyên nền tảng (CPU, RAM, disk, băng thông); thuật toán có độ phức tạp xấu (ReDoS, hash flooding, zip bomb, GraphQL lồng sâu); lỗi input làm crash; giữ lock; khóa tài khoản người khác; xóa/hỏng dữ liệu; "denial of wallet" (làm tốn tiền cloud/SMS/LLM); khuếch đại (amplification) |
| Ví dụ web | HTTP flood; regex thảm họa trong validate email |
| Ví dụ mobile | Bom OTP SMS ("SMS pumping"); push spam |
| Ví dụ cloud | Autoscale chạy theo flood → hóa đơn lớn; xóa tài nguyên bằng key lộ |
| Ví dụ OS | Fork bomb; làm đầy `/var` |
| CWE | CWE-400 Uncontrolled Resource Consumption; CWE-770 Allocation of Resources Without Limits or Throttling; CWE-1333 Inefficient Regular Expression Complexity; CWE-645 Overly Restrictive Account Lockout Mechanism; CWE-799 Improper Control of Interaction Frequency |
| CAPEC | CAPEC-125 Flooding; CAPEC-469 HTTP DoS; CAPEC-492 Regular Expression Exponential Blowup; CAPEC-2 Inducing Account Lockout |
| ATT&CK | TA0040 Impact: T1498 Network Denial of Service, T1499 Endpoint Denial of Service (T1499.003 Application Exhaustion Flood), T1489 Service Stop, T1485 Data Destruction, T1531 Account Access Removal, T1496 Resource Hijacking |
| Mitigation (*Availability*) | Rate limit/quota theo user, IP, tenant; timeout, circuit breaker, bulkhead; giới hạn kích thước/độ sâu input; regex engine tuyến tính (RE2); CDN/anti-DDoS; autoscale có trần ngân sách; backup + khôi phục đã thử; lockout tăng dần (progressive delay) thay vì khóa cứng; CAPTCHA/proof-of-work cho endpoint đắt |

### 2.6. E – Elevation of Privilege (leo thang đặc quyền)

| Mục | Nội dung |
|---|---|
| Định nghĩa | Làm được việc mà mình không được phép làm (quyền cao hơn, quyền của người khác, thực thi mã) |
| Thuộc tính vi phạm | **Authorization** |
| Dạng con | Thiếu/ sai kiểm tra quyền (vertical: user → admin; horizontal: user A → user B); tin dữ liệu client về role; mass assignment; confused deputy; thực thi mã từ input (RCE qua injection, deserialization, memory corruption); lạm dụng cơ chế nâng quyền (sudo, setuid, UAC); escape sandbox/container; lạm dụng quyền quá rộng của service account (CI token, IAM role) |
| Ví dụ web | Gọi `/admin/users` không có kiểm tra; sửa JWT `role` khi server không kiểm chữ ký |
| Ví dụ mobile | Exported Activity/ContentProvider không bảo vệ cho phép app khác gọi chức năng nội bộ |
| Ví dụ cloud | `iam:PassRole` cho phép tạo Lambda với role admin; container escape lên node |
| Ví dụ OS | Dirty Pipe (CVE-2022-0847); sudo Baron Samedit (CVE-2021-3156) |
| CWE | CWE-269 Improper Privilege Management; CWE-862 Missing Authorization; CWE-863 Incorrect Authorization; CWE-639; CWE-915; CWE-250 Execution with Unnecessary Privileges; CWE-284 Improper Access Control; CWE-94 Improper Control of Generation of Code; CWE-502 |
| CAPEC | CAPEC-233 Privilege Escalation; CAPEC-122 Privilege Abuse; CAPEC-1 Accessing Functionality Not Properly Constrained by ACLs; CAPEC-180 Exploiting Incorrectly Configured Access Control Security Levels; CAPEC-58 Restful Privilege Elevation; CAPEC-30 Hijacking a Privileged Thread of Execution |
| ATT&CK | TA0004 Privilege Escalation: T1068 Exploitation for Privilege Escalation, T1548 Abuse Elevation Control Mechanism, T1611 Escape to Host; T1078.004 Cloud Accounts; T1098 Account Manipulation (Persistence) |
| Mitigation (*Authorization*) | Kiểm tra quyền ở server tại mọi request, deny-by-default, chính sách tập trung (OPA/Cedar); RBAC/ABAC/ReBAC; least privilege cho process/service account; sandbox (seccomp, AppArmor, gVisor), chạy non-root; memory-safe language; input validation (Osterman: "hiệu quả nhất" chống EoP); tách đặc quyền (privilege separation) |

### 2.7. Chồng chéo giữa các loại (nhắc lại ngắn)

02 §4.3 đã dẫn LeBlanc: STRIDE không phải phân loại loại trừ lẫn nhau. Ví dụ thực tế: đánh cắp session cookie qua XSS vừa là **T** (chèn script), **I** (đọc cookie), **S** (dùng cookie mạo danh), và có thể dẫn tới **E**. Quy tắc thực hành: ghi threat theo **tác động trực tiếp nhất** (ở đây: S) và ghi chú các loại liên quan; không cần tranh luận "đúng loại", vì mục tiêu là **không bỏ sót** chứ không phải phân loại đúng.

---

## 3. STRIDE-per-element và STRIDE-per-interaction

### 3.1. STRIDE-per-element (nhắc lại và bổ sung)

Bảng chuẩn đã có ở 02 §4.3. Bổ sung từ **Table B-0** của Shostack (Phụ lục B, 2014): ông ghi R cho **external entity và process** (cây B-7) và cho **data store khi dữ liệu là log** (B-8); ngoài ra có cây thử nghiệm **"Spoofing of a data flow" (B-3)**, kèm ghi chú rằng việc này "trái với cách STRIDE-per-element thường được dạy" và các threat nó sinh ra thường trùng với spoofing client hoặc tampering data flow. (Đã đối chiếu: ghi chú về R cho data store ở 02 §4.3 là **đúng**.)

Cách làm: lấy từng phần tử, với mỗi ô X hỏi "threat này có thể xảy ra với phần tử này như thế nào?".

### 3.2. STRIDE-per-interaction

- **Xác minh:** bài công bố *"New Microsoft Threat Modeling Tool 2014 Now Available"* (Microsoft Security Blog, **15/04/2014**) viết rằng công cụ mới *"uses STRIDE per interaction for threat generation"*, trong khi các phiên bản trước *"used STRIDE per element"* ([nguồn](https://www.microsoft.com/en-us/security/blog/2014/04/15/new-microsoft-threat-modeling-tool-2014-now-available/)). Tài liệu Microsoft Learn hiện nay về TMT cho biết engine *xem xét từng phần tử và các phần tử được nối với nó* để quyết định sinh threat nào; trang tổng quan tính năng lại ghi "STRIDE per Element" ở một chỗ – nên coi đây là cách gọi không nhất quán của tài liệu; hành vi sinh threat theo **cặp nguồn–đích của data flow** là đặc trưng của TMT từ 2014 ([Microsoft Threat Modeling Tool](https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool)).
- **Ý tưởng:** đơn vị phân tích là **tương tác** = bộ (nguồn, data flow, đích). Với mỗi tương tác, xét threat lên **nguồn**, lên **kênh**, và lên **đích**, có tính đến *loại* của hai đầu và việc kênh có vượt trust boundary hay không. Ví dụ tương tác "external entity → process qua HTTP vượt boundary" sinh: S của external entity (đích có thể bị gọi bởi kẻ giả mạo), R của external entity, T/I/D của data flow, và các threat của process đích khi nhận input (T qua injection, D, E).
- Shostack (2014, chương 3) trình bày per-interaction như một biến thể của STRIDE, kèm bảng tương tác mẫu; việc ghi công cho Larry Osterman và Douglas MacIver cùng chi tiết bảng **chưa xác minh** (chưa đọc được toàn văn chương 3).

### 3.3. So sánh

| Tiêu chí | Per-element | Per-interaction |
|---|---|---|
| Đơn vị | Phần tử DFD | Cặp phần tử nối bằng data flow |
| Số mục cần xét | ~ Σ (số ô X theo loại) | ~ số data flow × (threat ở nguồn + kênh + đích) → thường **nhiều hơn** |
| Ngữ cảnh | Ít: xét process "trong chân không" | Nhiều: biết dữ liệu đến từ đâu, có vượt boundary không |
| Trùng lặp | Ít trùng | Dễ trùng (cùng process xuất hiện trong nhiều tương tác) |
| Hợp với | Làm tay, nhóm mới học | Công cụ tự động sinh (TMT), hệ thống nhiều tích hợp |
| Nhược | Bỏ sót threat phụ thuộc ngữ cảnh (ví dụ process chỉ nhận input nội bộ) | Danh sách dài, nhiều threat "noise" cần triage |

**Bằng chứng thực nghiệm:** Tuma & Scandariato, *"Two Architectural Threat Analysis Techniques Compared"*, **ECSA 2018**, LNCS 11048, tr. 347–363 (doi:10.1007/978-3-030-00761-4_23) so sánh đúng hai biến thể này. Theo số liệu được Mbaka & Tuma trích lại trong bản replication (arXiv:2208.01524, 2022): với 110 sinh viên, per-element đạt trung bình **4,35 TP/giờ, precision 0,62**; per-interaction **3,27 TP/giờ, precision 0,58** – khác biệt về productivity và precision **không có ý nghĩa thống kê**, có khác biệt có ý nghĩa về recall (con số recall không được trích). Bản replication (45 sinh viên thạc sĩ) cho kết quả ngược chiều nhẹ (per-interaction 3,57 TP/h, precision 0,43 so với per-element 2,5 TP/h, 0,40), cũng không có ý nghĩa thống kê. Kết luận: **không có biến thể nào vượt trội rõ ràng**; chọn theo bối cảnh.

### 3.4. Cùng một DFD, hai danh sách khác nhau

DFD nhỏ: `Người dùng (EE)` →(DF1, vượt boundary Internet)→ `Web API (P)` →(DF2)→ `DB (DS)`; và `Batch job nội bộ (P2)` →(DF3)→ `DB`.

```mermaid
flowchart LR
  U["Người dùng (EE)"] -->|"DF1: HTTPS, vượt TB"| API(("Web API (P)"))
  API -->|"DF2: SQL"| DB[("DB (DS)")]
  JOB(("Batch job (P2)")) -->|"DF3: SQL"| DB
  subgraph TB1["Trust boundary: hạ tầng nội bộ"]
    API
    DB
    JOB
  end
```

| | Per-element | Per-interaction |
|---|---|---|
| Người dùng | S, R (2) | xuất hiện trong tương tác DF1 → S, R |
| Web API | S,T,R,I,D,E (6) | trong DF1 (đích, nhận input từ vùng không tin cậy): T (injection), D, E, I (lỗi trả về); trong DF2 (nguồn): S (DB có tin danh tính API?), R |
| Batch job | S,T,R,I,D,E (6) – phải xét đủ dù chỉ chạy nội bộ | chỉ trong DF3 (cùng boundary): S (ai giả batch job?), E (quyền DB quá rộng); T/D từ input nội bộ được hạ ưu tiên |
| DB | T, I, D (3) | là đích của DF2 và DF3: T, I, D **cho từng nguồn** → phân biệt "API ghi sai" và "batch job ghi sai" |
| DF1, DF2, DF3 | T, I, D mỗi flow (9) | DF1 vượt boundary: T, I, D ưu tiên cao; DF2, DF3 nội bộ: ưu tiên thấp |
| **Tổng ô** | 2+6+6+3+9 = **26** | ~ **20–30 mục**, nhưng **đã có ngữ cảnh và ưu tiên** |

Điểm khác cốt lõi: per-element buộc xét 6 loại cho batch job (dễ sinh threat vô nghĩa), còn per-interaction gắn **"DB bị sửa sai bởi batch job có quyền quá rộng"** thành một mục riêng – điều per-element thường gộp chung.

---

## 4. Áp dụng STRIDE từng bước: ví dụ mobile banking

### 4.1. Quy trình 7 bước

1. **Phạm vi và tài sản**: xác định hệ thống, tài sản (tiền, dữ liệu tài khoản, token, uy tín), giả định (xem [08 §1.3](08-threat-modeling-practice.md#13-xác-định-phạm-vi-scoping)).
2. **Vẽ DFD** mức 1, đánh dấu **trust boundary** ([02 §4.2](02-requirements-design.md#42-dfd-và-trust-boundary), [10](10-trust-boundary-vulnerability.md)).
3. **Liệt kê phần tử** và gán ID (EE, P, DS, DF, TB).
4. **Lập bảng element × STRIDE** (per-element, hoặc per-interaction cho các flow vượt boundary).
5. **Sinh threat** cho từng ô: dùng threat tree (Phụ lục B Shostack), CAPEC, OWASP API/MASVS làm gợi ý; viết threat statement ([12](12-threat-statement.md)).
6. **Ánh xạ** CWE/CAPEC, chọn mitigation (theo §2), xếp hạng rủi ro ([08 §3](08-threat-modeling-practice.md#3-đánh-giá-và-ưu-tiên-rủi-ro-của-threat)).
7. **Theo dõi trạng thái** (Open / Mitigated / Partially / Accepted / Transferred) và kiểm chứng (test case, pentest).

### 4.2. Hệ thống "VBank Mobile"

Ứng dụng mobile banking (iOS/Android) cho phép xem số dư và chuyển tiền. Đăng nhập theo **OAuth 2.0 Authorization Code + PKCE** với **OpenID Connect** (theo RFC 8252 "OAuth 2.0 for Native Apps" và RFC 9700 "Best Current Practice for OAuth 2.0 Security", 01/2025). App gọi **REST API** qua API Gateway; Transfer Service ghi vào Accounts DB, ghi audit log, phát sự kiện cho Notification Service; Notification Service gửi push qua **dịch vụ push bên thứ ba** (FCM/APNs); chuyển khoản liên ngân hàng qua một hệ thống bên ngoài.

```mermaid
flowchart LR
  EE1["EE1: Khách hàng"]
  EE2["EE2: Push provider (FCM/APNs)"]
  EE3["EE3: Hệ thống chuyển khoản liên ngân hàng"]

  subgraph TB1["TB1: Thiết bị người dùng (không tin cậy)"]
    P1(("P1: Mobile app"))
    DS1[("DS1: Keychain/Keystore")]
  end

  subgraph TB2["TB2: DMZ"]
    P2(("P2: API Gateway"))
    P3(("P3: Auth Server OAuth2/OIDC"))
  end

  subgraph TB3["TB3: Vùng dịch vụ nội bộ"]
    P4(("P4: Transfer Service"))
    P5(("P5: Notification Service"))
  end

  subgraph TB4["TB4: Vùng dữ liệu"]
    DS2[("DS2: Accounts DB")]
    DS3[("DS3: Audit log append-only")]
    DS4[("DS4: User/credential store")]
  end

  EE1 -->|"DF1: PIN, mật khẩu, lệnh chuyển"| P1
  P1 <-->|"DF2: đọc/ghi refresh token"| DS1
  P1 -->|"DF3: authorize + token request (PKCE)"| P3
  P3 -->|"DF4: access/ID/refresh token"| P1
  P1 -->|"DF5: REST + Bearer token (TLS)"| P2
  P2 -->|"DF6: chuyển tiếp (mTLS)"| P4
  P2 -->|"DF14: JWKS/introspection"| P3
  P3 <-->|"DF13: tra cứu credential"| DS4
  P4 <-->|"DF7: đọc/ghi số dư"| DS2
  P4 -->|"DF8: ghi audit"| DS3
  P4 -->|"DF9: sự kiện giao dịch"| P5
  P5 -->|"DF10: push payload"| EE2
  EE2 -->|"DF11: push notification"| P1
  P4 -->|"DF12: lệnh liên ngân hàng"| EE3
```

### 4.3. Danh sách phần tử

| ID | Loại | Phần tử | Ghi chú boundary |
|---|---|---|---|
| EE1 | External entity | Khách hàng | Ngoài hệ thống |
| EE2 | External entity | Push provider (FCM/APNs) | Bên thứ ba |
| EE3 | External entity | Hệ thống liên ngân hàng | Bên thứ ba có hợp đồng |
| P1 | Process | Mobile app | Chạy trên thiết bị **không tin cậy** (TB1) |
| P2 | Process | API Gateway | DMZ (TB2) |
| P3 | Process | Auth Server | DMZ (TB2) |
| P4 | Process | Transfer Service | Nội bộ (TB3) |
| P5 | Process | Notification Service | Nội bộ (TB3) |
| DS1 | Data store | Keychain/Keystore | TB1 |
| DS2 | Data store | Accounts DB | TB4 |
| DS3 | Data store | Audit log | TB4 (là **log** → có R) |
| DS4 | Data store | User/credential store | TB4 |
| DF1–DF14 | Data flow | như sơ đồ | Vượt boundary: DF3, DF4, DF5 (TB1↔TB2), DF6, DF14 (TB2↔TB3/TB2), DF7, DF8, DF13 (→TB4), DF10, DF11, DF12 (↔ bên thứ ba) |

### 4.4. Bảng element × STRIDE (per-element)

| Phần tử | S | T | R | I | D | E | Số ô |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| EE1, EE2, EE3 | X | | X | | | | 3 × 2 = 6 |
| P1, P2, P3, P4, P5 | X | X | X | X | X | X | 5 × 6 = 30 |
| DS1, DS2, DS4 | | X | | X | X | | 3 × 3 = 9 |
| DS3 (log) | | X | X | X | X | | 4 |
| DF1 … DF14 | | X | | X | X | | 14 × 3 = 42 |
| **Tổng** | | | | | | | **91 ô** |

91 ô không có nghĩa 91 threat: nhiều ô gộp lại (ví dụ T/I/D của DF7, DF8, DF13 cùng được TLS nội bộ xử lý), nhiều ô không khả thi trong giả định (ví dụ T của DF2 trong cùng sandbox app). Bảng dưới chỉ giữ các threat có ý nghĩa.

### 4.5. Bảng threat

Trạng thái: **M** = Mitigated (đã có control và test), **P** = Partially, **O** = Open, **A** = Accepted (chấp nhận rủi ro, có lý do).

| ID | Phần tử | STRIDE | Mô tả threat | CWE / CAPEC | Mitigation | TT |
|---|---|:-:|---|---|---|:-:|
| T01 | EE1 → P3 (DF3) | S | Kẻ tấn công dùng danh sách mật khẩu lộ để **credential stuffing** đăng nhập | CWE-307 / CAPEC-600 | Rate limit theo IP+tài khoản+thiết bị, kiểm tra mật khẩu bị lộ, bắt buộc MFA gắn thiết bị (device binding) cho giao dịch | M |
| T02 | P1 | S | **App repackaged** hoặc script giả app gọi trực tiếp API | CWE-290 / CAPEC-151 | App attestation (Play Integrity, App Attest) kiểm tra ở P2; mọi kiểm tra bảo mật ở server | P |
| T03 | DF3/DF4 | S, I | App độc hại đăng ký **cùng custom URI scheme** để chặn authorization code | CWE-940 / CAPEC-151 | PKCE (RFC 7636, `S256`); dùng claimed HTTPS redirect (App Links/Universal Links) theo RFC 8252; dùng system browser, không WebView | M |
| T04 | DS1 | I | Refresh token lưu dạng rõ trong `SharedPreferences`/`UserDefaults`, đọc được trên máy root/jailbreak hoặc qua backup | CWE-312, CWE-922 / CAPEC-37 | Keystore/Keychain (khóa phần cứng, `ThisDeviceOnly`), loại khỏi backup, refresh token rotation + phát hiện tái sử dụng | M |
| T05 | DF5 | T, I | **MITM** qua Wi-Fi công cộng với CA giả được cài trên máy | CWE-295 / CAPEC-94 | TLS 1.3, kiểm tra chứng chỉ chuẩn; certificate/public-key pinning có kế hoạch xoay khóa; Network Security Config chặn user CA | M |
| T06 | P2 | S, E | **JWT giả**: `alg=none`, đổi RS256→HS256, `kid` trỏ khóa của kẻ tấn công | CWE-347 / CAPEC-196 | Allow-list thuật toán, lấy khóa từ JWKS cố định của P3, kiểm `iss`, `aud`, `exp`, `nbf` | M |
| T07 | P4 | E, I | **BOLA/IDOR**: `POST /transfers` với `fromAccount` của người khác | CWE-639 / CAPEC-1 | Kiểm tra tài khoản nguồn thuộc `sub` trong token tại P4 (không chỉ ở gateway); test tự động cho mọi endpoint | O |
| T08 | P4 | T | **Sửa số tiền/tài khoản đích** sau khi người dùng đã xác nhận OTP (OTP không gắn với nội dung giao dịch) | CWE-642, CWE-602 / CAPEC-153 | **Dynamic linking**: OTP/chữ ký thiết bị tính trên (số tiền, đích, nonce); server lưu bản tóm tắt đã duyệt và so khớp | M |
| T09 | DF5/P4 | T | **Replay** một request chuyển tiền hợp lệ | CWE-294 / CAPEC-60 | Idempotency key + nonce + timestamp ±60 s; DPoP (RFC 9449) gắn token với khóa thiết bị | M |
| T10 | EE1 | R | Khách **chối đã chuyển tiền** ("không phải tôi") | CWE-778 / – | Giao dịch ký bằng khóa trong secure enclave của thiết bị đã đăng ký; audit log có device ID, IP, thời gian NTP | M |
| T11 | DS3 | T, R | Người có quyền DB **sửa/xóa audit log** để xóa dấu vết gian lận | CWE-778 / CAPEC-268 | Ghi log sang kho WORM (object lock) + SIEM tách quyền; hash chain theo ngày; cảnh báo khi luồng log ngắt | P |
| T12 | DS3 | I | Log chứa **OTP, access token, số tài khoản đầy đủ** | CWE-532 / – | Thư viện logging có redaction; test kiểm tra mẫu PII/token trong log | O |
| T13 | P2 | I | Lỗi trả **stack trace**/tên bảng DB | CWE-209 / CAPEC-116 | Error handler chung, mã lỗi tham chiếu (correlation ID) | M |
| T14 | DF10/EE2 | I | **Push payload chứa số dư/OTP** đi qua hạ tầng FCM/APNs của bên thứ ba và hiện trên màn hình khóa | CWE-359 / CAPEC-117 | Push "rỗng" ("Bạn có thông báo mới"), app tự gọi API lấy nội dung; nếu cần nội dung thì mã hóa payload đầu-cuối | M |
| T15 | EE2/P5 | S | **Push giả** do lộ credential gửi push (server key nhúng trong app/repo) | CWE-798 / CAPEC-151 | FCM HTTP v1 dùng service account OAuth, key trong secret manager; không nhúng key trong app; secret scanning | M |
| T16 | DF11 | S | Push/SMS **phishing** "xác nhận giao dịch tại link…" | – / CAPEC-98 | App không bao giờ thực hiện hành động từ link push; mọi xác nhận trong app sau xác thực; giáo dục người dùng | P |
| T17 | P3 | D | **Flood** token endpoint/đăng nhập | CWE-770 / CAPEC-125 | WAF/anti-DDoS, rate limit, autoscale có trần | M |
| T18 | EE1/P3 | D | **Khóa tài khoản người khác** bằng cách nhập sai PIN nhiều lần | CWE-645 / CAPEC-2 | Progressive delay + CAPTCHA thay vì khóa cứng; mở khóa qua kênh đã xác thực | A |
| T19 | P4 | D | **Bom OTP SMS** (SMS pumping) làm tốn chi phí và làm phiền khách | CWE-799 / – | Giới hạn OTP/tài khoản/giờ, ưu tiên OTP trong app (soft token), giám sát chi phí | M |
| T20 | DS2 | T, I | **SQL injection** qua tham số tìm kiếm lịch sử giao dịch | CWE-89 / CAPEC-66 | Parameterized query/ORM; tài khoản DB least privilege; SAST/DAST | M |
| T21 | DS2 | T | **Insider/DBA sửa số dư** trực tiếp trong DB | CWE-284 / CAPEC-122 | Ledger double-entry bất biến, đối soát định kỳ, PAM + ghi phiên, tách nhiệm vụ | P |
| T22 | P3 | E | Client yêu cầu **scope vượt quyền** (`admin`, `transfer:unlimited`) | CWE-863 / CAPEC-233 | Allow-list scope theo client; consent; P4 kiểm tra scope | M |
| T23 | P1 | T, E | App chạy trên máy **root/jailbreak**, dùng hooking (Frida) **bỏ qua kiểm tra hạn mức phía client** | CWE-602 / CAPEC-153 | Mọi hạn mức và rule kiểm ở P4; RASP/phát hiện root chỉ là defense in depth | A |
| T24 | DF6 | S | Service nội bộ khác (đã bị chiếm) **giả làm API Gateway** gọi Transfer Service | CWE-306 / CAPEC-151 | mTLS + workload identity (SPIFFE ID), authorization policy ở service mesh | M |
| T25 | DF12 | T, I | **Sửa/đọc lệnh chuyển khoản liên ngân hàng** trên kênh | CWE-924, CWE-319 / CAPEC-94 | mTLS kênh riêng, ký message bằng khóa trong HSM, đối soát cuối ngày | M |
| T26 | P4 | E | **Mass assignment**: client gửi thêm `dailyLimit` trong body cập nhật hồ sơ | CWE-915 / – | DTO allow-list; schema validation (OpenAPI) ở gateway | O |
| T27 | DS4 | I | Hash mật khẩu yếu (SHA-1 không salt) khi DB credential bị lộ | CWE-916 / CAPEC-16 | Argon2id/scrypt theo OWASP Password Storage CS ([02 §8.2](02-requirements-design.md#82-lưu-trữ-mật-khẩu-owasp-password-storage-cheat-sheet)) | M |
| T28 | P5 | D, T | Dữ liệu sự kiện độc hại làm **Notification Service** crash hoặc gửi push sai người | CWE-20 / CAPEC-153 | Schema validation trên queue, dead-letter queue, gửi theo `userId` tra từ DB thay vì tin payload | P |

**Nhận xét:** 28 threat, 3 Open (T07, T12, T26) – cả ba là lỗi **authorization/thiết kế API**, trùng với nhóm rủi ro hàng đầu của OWASP API Top 10 ([09 §2.1](09-threat-modeling-domains.md#21-owasp-api-security-top-10-2023-dùng-làm-danh-mục-threat)). T07 và T08 là ứng viên phân tích sâu bằng attack tree (§13).

---

## 5. Mở rộng, biến thể và ánh xạ

### 5.1. STRIDE ↔ CIA+ (thuộc tính bảo mật)

| STRIDE | Thuộc tính (Shostack Table B-0, MSDN 2006) | Nhóm CIA mở rộng | Câu hỏi kiểm tra |
|---|---|---|---|
| S | Authentication | (A) Authenticity | "Làm sao biết bên kia đúng là X?" |
| T | Integrity | **I** | "Ai có thể sửa dữ liệu/mã này?" |
| R | Non-repudiation | Accountability | "Nếu X chối, ta có bằng chứng gì?" |
| I | Confidentiality | **C** | "Ai có thể đọc được?" |
| D | Availability | **A** | "Điều gì làm nó ngừng phục vụ?" |
| E | Authorization | (Access control) | "Ai có thể làm việc mà họ không được phép?" |

CIA chỉ phủ T, I, D; ba thuộc tính còn lại (authentication, non-repudiation, authorization) là lý do STRIDE hữu ích hơn khi dùng làm "checklist thiết kế": nó nhắc tới các **cơ chế** (xác thực, nhật ký, phân quyền), còn CIA chỉ nói về **dữ liệu**.

### 5.2. STRIDE ↔ LINDDUN (privacy)

LINDDUN (đã giới thiệu ở [02 §4.5](02-requirements-design.md#45-linddun-privacy-threat-modeling)) chạy trên cùng DFD. Ánh xạ (tổng hợp của người viết):

| LINDDUN | Gần với STRIDE | Khác biệt cốt lõi |
|---|---|---|
| Linking, Identifying, Detecting | I (một phần) | Có thể xảy ra **dù không có truy cập trái phép** (suy diễn từ dữ liệu hợp lệ, metadata) |
| **Non-repudiation** | **Ngược với R** | STRIDE coi khả năng chối bỏ là threat; LINDDUN coi việc *không chối được* là threat với privacy (người tố giác, bỏ phiếu). Hai mục tiêu **mâu thuẫn**: thiết kế phải chọn theo từng luồng dữ liệu |
| Data Disclosure | I | LINDDUN tính cả việc **thu thập/chia sẻ quá mức** dù hợp lệ về quyền |
| Unawareness & Unintervenability, Non-compliance | Không có | Thuộc về quyền của chủ thể dữ liệu và tuân thủ (GDPR, NĐ 13/2023) |

Ví dụ trên VBank: T10 (chống chối bỏ bằng chữ ký thiết bị) tốt cho bảo mật nhưng tạo ra dữ liệu định danh mạnh về hành vi – LINDDUN sẽ hỏi thời gian lưu và ai được truy vấn log đó.

### 5.3. STRIDE cho AI/LLM

[06 §3.2](06-ai-llm-secure-development.md#32-các-lớp-mối-đe-doạ-chính-ánh-xạ-stride-và-owasp) đã có bảng ánh xạ threat LLM → STRIDE → OWASP. Ở đây đảo chiều: **từ mỗi chữ STRIDE, hỏi gì cho thành phần LLM** (ID theo OWASP Top 10 for LLM Applications 2025; bản 2026 đổi thứ tự, xem 06 §2.1):

| STRIDE | Câu hỏi cho LLM app/agent | OWASP LLM 2025 | CWE gợi ý |
|---|---|---|---|
| S | Agent/tool có xác thực được *ai* đưa ra chỉ thị không? Nội dung RAG/email có "giả làm" system prompt? | LLM01 Prompt Injection | CWE-1427 Improper Neutralization of Input Used for LLM Prompting |
| T | Ai sửa được dữ liệu huấn luyện, vector store, memory, model file? | LLM04 Data and Model Poisoning; LLM08 Vector and Embedding Weaknesses; LLM03 Supply Chain | CWE-494, CWE-502 (pickle) |
| R | Có log đủ prompt, tool call, quyết định của agent để truy vết không? | (không có mục riêng) | CWE-778 |
| I | Model có lộ PII, secret, system prompt, dữ liệu tenant khác? | LLM02 Sensitive Information Disclosure; LLM07 System Prompt Leakage | CWE-200, CWE-359 |
| D | Prompt dài/vòng lặp agent làm cạn quota, "denial of wallet"? | LLM10 Unbounded Consumption | CWE-400, CWE-770 |
| E | Output LLM có được thực thi (SQL, shell, HTML)? Agent có quyền tool quá rộng? | LLM05 Improper Output Handling; LLM06 Excessive Agency | CWE-1426 Improper Validation of Generative AI Output, CWE-250 |
| (ngoài STRIDE) | Thông tin sai gây hại | LLM09 Misinformation | – |

LLM09 là ví dụ cho thấy STRIDE **không phủ** threat về chất lượng/độ tin cậy nội dung; với agent, xem thêm MAESTRO, OWASP Agentic ([09 §5](09-threat-modeling-domains.md#5-aillm-agent)).

### 5.4. Elevation of Privilege – trò chơi bài STRIDE

- Do **Adam Shostack** phát triển khi làm ở Microsoft, ra mắt tại **RSA Conference 2010** (theo [shostack.org/eop](https://shostack.org/eop) và blog Microsoft SDL về RSA 2010), dạng chơi "ăn nước" (trick-taking): **6 chất (suit) chính là 6 chữ STRIDE**; ván bắt đầu bằng lá **"3 of Tampering"**; mỗi lá là một gợi ý threat, người chơi ghi điểm khi nêu được threat khả tín trên hệ thống đang xét; **Ace** của mỗi chất là *"You've invented a new type of attack"* ([Microsoft TechNet Wiki](https://learn.microsoft.com/en-us/archive/technet-wiki/285.elevation-of-privilege-the-game); [Shostack, Phụ lục D](https://shostack.org/files/tmbookchapters/AppendixD-ElevationofPrivilegeTheCards-web.pdf)).
- **Cấu trúc bộ bài (đã kiểm từ Phụ lục D):** không có lá **2 of Tampering**, không có **2, 3, 4 of Elevation of Privilege** ("không tìm được threat đủ tổng quát"). Do đó: S 2–A (13 lá), T 3–A (12), R 2–A (13), I 2–A (13), D 2–A (13), E 5–A (10) → **74 lá**, khớp con số 74 lá thường được nêu.
- Ví dụ lá: *2 of Spoofing* – kẻ tấn công chiếm trước (squat) port/socket ngẫu nhiên mà server định dùng; *King of Spoofing* – hệ thống xuất xưởng với mật khẩu admin mặc định; *King of Repudiation* – hệ thống không có log; *2 of Denial of Service* – làm hệ thống xác thực không dùng được.
- Các trò chơi khác (OWASP Cornucopia, LINDDUN GO, Security Cards) và cách tổ chức: xem [08 §5.4](08-threat-modeling-practice.md#54-gamification-trò-chơi-threat-modeling).

### 5.5. Các biến thể khác (chỉ dẫn link)

- **STRIDE-LM** (thêm Lateral Movement): [08 §2.5](08-threat-modeling-practice.md#25-stride-lm).
- **STRIDE + kill chain**: [08 §2.7](08-threat-modeling-practice.md#27-cyber-kill-chain-và-unified-kill-chain-trong-threat-modeling).
- **eSTRIDE** (Tuma và cộng sự – STRIDE "risk-first", chỉ phân tích sâu phần liên quan tài sản ưu tiên): xem §6.2.

---

## 6. Hạn chế, phê bình và nghiên cứu thực nghiệm

### 6.1. Hạn chế đã biết

1. **Chồng chéo loại** (LeBlanc, đã nêu ở 02 §4.3): một tấn công thường thuộc nhiều chữ → tranh cãi phân loại tốn thời gian, threat bị ghi trùng.
2. **Không ưu tiên rủi ro**: STRIDE chỉ trả lời "điều gì có thể sai", không nói "cái nào quan trọng" → phải ghép với risk rating ([08 §3](08-threat-modeling-practice.md#3-đánh-giá-và-ưu-tiên-rủi-ro-của-threat)) hoặc attack tree định lượng (§9).
3. **Phụ thuộc chất lượng DFD**: phần tử hoặc data flow không vẽ thì không được phân tích (ví dụ quên vẽ luồng backup, CI/CD, admin console). Trust boundary đặt sai → ưu tiên sai ([10 §3.3](10-trust-boundary-vulnerability.md#33-lỗi-thường-gặp)).
4. **Bùng nổ số lượng** khi hệ thống lớn: 91 ô cho một hệ thống 26 phần tử (§4.4); per-interaction còn nhiều hơn.
5. **Thiếu threat ngoài mô hình**: privacy (→ LINDDUN), an toàn nội dung AI (LLM09), lạm dụng logic nghiệp vụ hợp lệ (abuse case – [02 §2.3](02-requirements-design.md#23-abuse-case-và-misuse-case)), threat từ con người/quy trình.
6. **Không mô tả chuỗi tấn công**: mỗi threat là một "ô", trong khi tấn công thật là chuỗi bước → cần attack tree/attack graph.

### 6.2. Nghiên cứu thực nghiệm

| Nghiên cứu | Thiết kế | Kết quả chính |
|---|---|---|
| **R. Scandariato, K. Wuyts, W. Joosen**, *"A descriptive study of Microsoft's threat modeling technique"*, **Requirements Engineering 20(2):163–180, 2015** (online 12/2013), doi:[10.1007/s00766-013-0195-2](https://doi.org/10.1007/s00766-013-0195-2) | Descriptive study, **57 sinh viên** năm cuối thạc sĩ KU Leuven (2 năm đầu: 41 SV/10 nhóm; năm 3 lặp lại: 16 SV/4 nhóm), phân tích một *digital publishing system* bằng STRIDE + threat tree | Productivity tốt nhất **1,8 threat đúng/giờ** (không tính thời gian viết tài liệu; tính cả: 1,2/giờ). FP trung bình **4,9** threat, **precision 0,81**. FN trung bình **38,7** threat, **recall 0,36**. Tóm tắt của tác giả: threat sai chiếm **19–24%**, threat bị bỏ sót chiếm **64–69%** tổng số threat. **R** có nhiều FP nhất (số threat sai ≈ số threat đúng); **D** và **I** có nhiều FN nhất (FN của D gần **3 lần** TP). Năm 3 (hệ thống đã có cơ chế bảo mật, DFD 47,25 phần tử so với 14,3): productivity giảm còn 0,5/giờ, precision 0,76, recall 0,31. *(Các con số nằm trong thân bài §6–§8; abstract chỉ nêu thiết kế nghiên cứu và 57 sinh viên, không có số liệu.)* |
| **K. Tuma, R. Scandariato**, *"Two Architectural Threat Analysis Techniques Compared"*, **ECSA 2018**, LNCS 11048:347–363 | Thí nghiệm có kiểm soát, per-element vs per-interaction | Xem §3.3: không khác biệt có ý nghĩa về productivity/precision |
| **W. Mbaka, K. Tuma**, *"A replication of a controlled experiment with two STRIDE variants"*, arXiv:2208.01524 (2022; venue **chưa xác minh**) | Replication, 45 SV thạc sĩ | Per-interaction nhỉnh hơn nhẹ, không có ý nghĩa thống kê |
| **K. Tuma, G. Çalikli, R. Scandariato**, *"Threat analysis of software systems: A systematic literature review"*, **Journal of Systems and Software 144:275–294, 2018**, doi:10.1016/j.jss.2018.06.073 | SLR so sánh **26** phương pháp | Quy trình phân tích thường **định nghĩa không chặt**, đảm bảo chất lượng đầu ra yếu, công cụ và validation hạn chế |
| **K. Tuma, C. Sandberg, U. Thorsson, M. Widman, R. Scandariato**, *"Finding Security Threats That Matter: An Industrial Case Study"*, arXiv:1910.03422 (2019; bản tạp chí **chưa xác minh**) | Chuyên gia ô tô, so sánh kỹ thuật risk-first (eSTRIDE) và risk-last (STRIDE) | Không khác biệt về productivity; nhóm risk-first tìm được **khoảng gấp đôi** threat ưu tiên cao |
| **N. Shevchenko và cộng sự**, *"Threat Modeling: A Summary of Available Methods"*, SEI/CMU white paper, 2018 | Tổng quan 12 phương pháp | Không có phương pháp nào được khuyến nghị tuyệt đối; nên **kết hợp** phương pháp |

**Hàm ý giảng dạy:** (i) người mới dùng STRIDE thường **tự tin quá mức** – bỏ sót khoảng 2/3 threat; nên kết hợp threat tree/CAPEC/checklist; (ii) dành thời gian giải thích R và D; (iii) đo thời gian: ~33 phút/threat đúng là chi phí thực tế khi lập kế hoạch.

---

# PHẦN B – ATTACK TREES

## 7. Lịch sử attack tree

| Năm | Công trình | Đóng góp | Kiểm chứng |
|---|---|---|---|
| 1991 | **J. D. Weiss**, *"A System Security Engineering Process"*, **14th National Computer Security Conference**, Washington DC (kỷ yếu vol. 2 lưu trên csrc.nist.gov) | **Threat logic trees** – được các survey coi là kỹ thuật mô hình hóa tấn công dạng đồ họa đầu tiên; ví dụ nổi tiếng là cây "chiếm quyền admin UNIX" | Qua survey Kordy et al. 2014 và Wikipedia; **chưa đọc bản gốc**. Wikipedia còn ghi mốc 1982 cho Weiss – mâu thuẫn, **không dùng** |
| 1994 | **E. G. Amoroso**, *Fundamentals of Computer Security Technology*, Prentice Hall, ISBN 0-13-108929-3 | Chương 2 "Threat Trees": threat tree, ví dụ hệ thống bệnh viện và máy bay, dùng cây để tính toán | Mục lục sách (qua danh mục thư viện) |
| 12/1999 | **B. Schneier**, *"Attack Trees"*, Dr. Dobb's Journal | Phổ biến tên "attack tree", OR/AND, giá trị Boolean và liên tục ở lá, ví dụ két sắt và PGP (đã tóm tắt ở 02 §4.6) | [schneier.com](https://www.schneier.com/academic/archives/1999/12/attack_trees.html) |
| 2005 | **S. Mauw, M. Oostdijk**, *"Foundations of Attack Trees"*, **ICISC 2005**, LNCS 3935, tr. 186–198, Springer, doi:[10.1007/11734727_17](https://doi.org/10.1007/11734727_17) | **Ngữ nghĩa hình thức**: một cây được hiểu là một *attack suite* (tập các multiset bước cơ bản); định nghĩa phép biến đổi tương đương, *attribute* và *projection*; điều kiện để phép tính bottom-up đúng (cặp phép toán phải tạo *semiring*) | [dblp](https://dblp.org/rec/conf/icisc/MauwO05.html) |
| 2010/2014 | **B. Kordy, S. Mauw, S. Radomirović, P. Schweitzer**, *"Foundations of Attack–Defense Trees"*, **FAST 2010**, LNCS 6561, tr. 80–95 (Springer 2011); bản tạp chí *"Attack–defense trees"*, **Journal of Logic and Computation 24(1):55–87, 2014** (online 21/06/2012) | **ADTree**: nút phòng thủ ở bất kỳ mức nào, ngữ nghĩa và đánh giá thuộc tính | [doi:10.1007/978-3-642-19751-2_6](https://doi.org/10.1007/978-3-642-19751-2_6) |
| 2013/2016 | ADTool (QEST 2013, LNCS 8054:173–176); **ADTool 2.0** (Gadyatskaya, Jhawar, Kordy, Lounis, Mauw, Trujillo-Rasua, QEST 2016) | Công cụ vẽ và tính ADTree; 2.0 hỗ trợ SAND và xếp hạng kịch bản | §11.3 |
| 2014 | **B. Kordy, L. Piètre-Cambacédès, P. Schweitzer**, *"DAG-based attack and defense modeling: Don't miss the forest for the attack trees"*, **Computer Science Review 13–14:1–38, 2014**, doi:[10.1016/j.cosrev.2014.07.001](https://doi.org/10.1016/j.cosrev.2014.07.001) (preprint arXiv:1303.7397) | Survey **hơn 30** hình thức dựa trên DAG, phân loại và so sánh | [arXiv](https://arxiv.org/abs/1303.7397) |
| 2015 | **R. Jhawar, B. Kordy, S. Mauw, S. Radomirović, R. Trujillo-Rasua**, *"Attack Trees with Sequential Conjunction"*, **IFIP SEC 2015**, IFIP AICT 455, tr. 339–353, doi:[10.1007/978-3-319-18467-8_23](https://doi.org/10.1007/978-3-319-18467-8_23) | **SAND** (sequential AND); ngữ nghĩa bằng tập *series-parallel graph*, tiên đề hóa đầy đủ | Springer, HAL |

---

## 8. Cấu trúc attack tree

### 8.1. Thành phần

| Thành phần | Ý nghĩa | Ví dụ |
|---|---|---|
| **Root (goal)** | Mục tiêu của kẻ tấn công, viết như một **kết quả** cụ thể | "Chuyển tiền từ tài khoản người khác" |
| **Sub-goal** (nút trong) | Mục tiêu trung gian, được **refine** thành nút con | "Chiếm session của nạn nhân" |
| **Leaf / basic attack step (BAS)** | Hành động đủ cụ thể để ước lượng thuộc tính (cost, p, skill, time) và ánh xạ CAPEC/ATT&CK | "Credential stuffing (CAPEC-600)" |
| **OR** (disjunctive refinement) | Chỉ cần **một** con thành công | các cách khác nhau để lấy credential |
| **AND** (conjunctive refinement) | **Tất cả** con phải thành công, không quy định thứ tự | có lỗ hổng **và** có tài khoản |
| **SAND** (sequential AND) | Tất cả con thành công **theo đúng thứ tự trái → phải** (Jhawar et al. 2015) | trinh sát → khai thác → leo quyền |
| **Countermeasure node** | Biện pháp phòng thủ gắn vào nút tấn công; nút tấn công đó chỉ thành công nếu countermeasure bị vượt (ADTree, §10) | "MFA chống phishing" gắn vào "phishing" |

### 8.2. Tree hay DAG

Trong thực tế, cùng một bước (ví dụ "có tài khoản user thường") xuất hiện ở nhiều nhánh. Có hai cách: **nhân bản** nút (vẫn là cây, nhưng khi tính xác suất sẽ tính trùng → sai) hoặc **chia sẻ** nút (thành **DAG**). Kordy et al. (2014) khảo sát chính các mô hình dạng DAG. Khi nút được chia sẻ, phép tính bottom-up đơn giản (§9) **không còn chính xác** cho xác suất (các nhánh không độc lập) – cần tính trên tập kịch bản (attack suite) hoặc dùng BDD. Với chi phí theo kịch bản rẻ nhất, nút chia sẻ có thể bị cộng hai lần trong AND → phải tính trên tập bước cơ bản của kịch bản.

### 8.3. Ký hiệu trong file này (mermaid)

```mermaid
flowchart TD
  G["GOAL: mục tiêu kẻ tấn công (OR)"]
  G --> A["Sub-goal A (AND)"]
  G --> B["Sub-goal B (SAND: 1 rồi 2)"]
  G --> L3["Leaf 3"]
  A --> L1["Leaf 1"]
  A --> L2["Leaf 2"]
  B --> L4["1. Leaf 4"]
  B --> L5["2. Leaf 5"]
  L3 -.-> CM{{"Countermeasure"}}
```

Quy ước: nhãn ghi rõ **(OR)/(AND)/(SAND)**; lá ghi `[cost, p, skill]`; countermeasure là hình lục giác nối bằng nét đứt.

---

## 9. Định lượng bottom-up

### 9.1. Quy tắc lan truyền

| Thuộc tính (domain) | Lá | OR | AND | SAND | Ghi chú |
|---|---|---|---|---|---|
| **Feasibility** (Boolean) | possible/impossible | ∨ | ∧ | ∧ | Schneier 1999 |
| **Cost** (chi phí tối thiểu) | số tiền | **min** | **sum** | sum | Schneier 1999 |
| **Probability** thành công | pᵢ | **1 − ∏(1 − pᵢ)** | **∏ pᵢ** | ∏ pᵢ | **Giả định độc lập** giữa các lá và kẻ tấn công **thử tất cả** nhánh OR. Nếu kẻ tấn công chỉ chọn **một** nhánh, dùng **max** thay cho công thức OR |
| **Time** (thời gian tối thiểu) | ngày | min | **max** nếu làm song song / **sum** nếu tuần tự | **sum** | SAND buộc tuần tự |
| **Skill** (kỹ năng tối thiểu, thang 1–5) | mức | **min** | **max** | max | Cần người có kỹ năng cao nhất trong các bước |
| **Special equipment** | có/không | ∧ (cần thiết bị chỉ khi mọi cách đều cần) | ∨ | ∨ | Schneier: lọc "không cần thiết bị đặc biệt" |

**Attacker profile**: trước khi tính, **cắt bỏ** mọi lá vượt năng lực của profile (ví dụ skill > 2, hoặc cost > ngân sách), rồi tính lại. Đây chính là thao tác Schneier mô tả ("cheapest attack requiring no special equipment").

**Cảnh báo về tính đúng:** Mauw & Oostdijk (2005) định nghĩa *attribute domain* gồm một phép cho OR (∇) và một phép cho AND (Δ), và chỉ ra rằng phép tính bottom-up cho kết quả không phụ thuộc cách viết cây (tương thích với ngữ nghĩa attack suite) khi hai phép này có các tính chất đại số kiểu semiring (giao hoán, kết hợp, phân phối) – ví dụ (min, +) cho cost thỏa mãn. Công thức xác suất ở trên **không** thỏa điều này khi có nút chia sẻ (DAG); với cây thuần và lá độc lập thì dùng được. (Diễn giải của người viết dựa trên bản PDF của bài; chi tiết định lý **nên đối chiếu bản gốc**.)

### 9.2. Ví dụ tính số: "Lấy được dữ liệu khách hàng" (cây 3 tầng)

```mermaid
flowchart TD
  G["G: Lấy được dữ liệu khách hàng (OR)"]
  G --> A["A: Khai thác SQLi (AND)"]
  G --> B["B: Chiếm credential DBA (OR)"]
  G --> C["C: Lấy bản backup DB (AND)"]
  A --> A1["A1: Tìm endpoint dính SQLi [500, 0.6, 2]"]
  A --> A2["A2: Vượt WAF [1500, 0.5, 3]"]
  A --> A3["A3: Dump bảng customers [200, 0.9, 2]"]
  B --> B1["B1: Spear-phishing DBA [1000, 0.3, 2]"]
  B --> B2["B2: Mua credential trên chợ đen [3000, 0.2, 1]"]
  C --> C1["C1: Tìm bucket backup public [300, 0.2, 1]"]
  C --> C2["C2: Backup không mã hóa, đọc được [100, 0.9, 1]"]
```

Bảng lá (cost USD, xác suất thành công, skill 1–5, time ngày – **giả định**):

| Lá | Cost | p | Skill | Time |
|---|---:|---:|---:|---:|
| A1 | 500 | 0,6 | 2 | 3 |
| A2 | 1 500 | 0,5 | 3 | 5 |
| A3 | 200 | 0,9 | 2 | 1 |
| B1 | 1 000 | 0,3 | 2 | 7 |
| B2 | 3 000 | 0,2 | 1 | 2 |
| C1 | 300 | 0,2 | 1 | 2 |
| C2 | 100 | 0,9 | 1 | 1 |

**Bước 1 – tầng 2:**

| Nút | Cost | p | Skill | Time (AND tuần tự = sum) |
|---|---|---|---|---|
| A (AND) | 500 + 1 500 + 200 = **2 200** | 0,6 × 0,5 × 0,9 = **0,27** | max(2,3,2) = **3** | 3 + 5 + 1 = **9** |
| B (OR) | min(1 000; 3 000) = **1 000** (qua B1) | 1 − (0,7 × 0,8) = 1 − 0,56 = **0,44** | min(2,1) = **1** (qua B2) | min(7,2) = **2** (qua B2) |
| C (AND) | 300 + 100 = **400** | 0,2 × 0,9 = **0,18** | max(1,1) = **1** | 2 + 1 = **3** |

**Bước 2 – gốc G (OR):**
- Cost = min(2 200; 1 000; 400) = **400 USD**, đường rẻ nhất = **C1 → C2** (bucket backup public), xác suất của riêng kịch bản này = **0,18**.
- p(G) = 1 − (1 − 0,27)(1 − 0,44)(1 − 0,18) = 1 − 0,73 × 0,56 × 0,82 = 1 − 0,335216 = **0,664784 ≈ 66,5%** (nếu kẻ tấn công thử cả ba hướng, lá độc lập).
- Time tối thiểu = min(9; 2; 3) = **2 ngày** – qua **B2** (mua credential), **không phải** đường rẻ nhất: các thuộc tính khác nhau chỉ ra kịch bản khác nhau.
- Skill tối thiểu = **1**: kẻ tấn công nghiệp dư vẫn làm được.

**Bước 3 – attacker profile "script kiddie" (skill ≤ 2):** loại A2 (skill 3) → A không khả thi. p(G) = 1 − (1 − 0,44)(1 − 0,18) = 1 − 0,56 × 0,82 = 1 − 0,4592 = **0,5408**. Cost vẫn 400. Nghĩa là hầu hết rủi ro **không đến từ** kẻ tấn công giỏi.

**Bước 4 – tác động của countermeasure:**

| Kịch bản phòng thủ | Thay đổi ở lá | Cost(G), đường rẻ nhất | p(G) |
|---|---|---|---|
| Ban đầu | – | 400 (C1+C2) | 0,6648 |
| CM-a: **mã hóa backup** (chỉ giảm p) | C2: p 0,9 → 0,02 | **400** (không đổi!) | 1 − 0,73 × 0,56 × (1 − 0,004) = **0,5928** |
| CM-b: **Block Public Access** cho bucket (loại bỏ C1) | C không khả thi | **1 000** (B1) | 1 − 0,73 × 0,56 = 1 − 0,4088 = **0,5912** |
| CM-b + CM-c: **FIDO2/passkey cho DBA** (loại bỏ B1) | C, B1 không khả thi | **2 200** (A) | 1 − 0,73 × 0,8 = 1 − 0,584 = **0,416** |

Bài học: (i) countermeasure chỉ giảm **xác suất** không làm thay đổi "cost tối thiểu" – nếu báo cáo chỉ dùng cost sẽ không thấy tác dụng; (ii) countermeasure **loại bỏ** một nhánh đẩy chi phí tối thiểu từ 400 lên 1 000 rồi 2 200 USD (gấp 5,5 lần); (iii) sau CM-b + CM-c, đóng góp lớn nhất còn lại là **SQLi (0,27)** → tiếp theo nên đầu tư parameterized query (giảm A1), không phải WAF (A2 chỉ là lớp phụ).

---

## 10. Attack-Defense Tree, attack graph và fault tree

### 10.1. Attack-Defense Tree (ADTree)

Định nghĩa, ADTool và một ví dụ ADTree cho "giả mạo xác nhận thanh toán" đã có ở [08 §2.8](08-threat-modeling-practice.md#28-attack-defense-trees-và-adtool). Ở đây chỉ bổ sung cách **định lượng** khi có nút phòng thủ:

- Một nút tấn công `a` có countermeasure `d` (ký hiệu `c(a, d)`): tấn công thành công khi `a` thành công **và** `d` thất bại/bị vượt. Với xác suất độc lập: p = p(a) × (1 − p(d)). Với cost: kẻ tấn công phải trả thêm chi phí **vượt** phòng thủ (nếu mô hình hóa thành nút tấn công con của `d`).
- Nút phòng thủ có thể bị "phản công" (counter-countermeasure), tạo cấu trúc xen kẽ nhiều tầng (Kordy et al. 2014, JLC).
- Ví dụ số: lá "AiTM phishing" p = 0,25; countermeasure "passkey/FIDO2 cho admin" hiệu quả 0,92 → p = 0,25 × 0,08 = **0,02** (đây là giá trị dùng ở §12.1).

### 10.2. Attack graph

**O. Sheyner, J. Haines, S. Jha, R. Lippmann, J. M. Wing**, *"Automated Generation and Analysis of Attack Graphs"*, **IEEE Symposium on Security and Privacy 2002** (12–15/05/2002), tr. 273–284 ([IEEE Xplore 1004377](https://ieeexplore.ieee.org/document/1004377)): sinh attack graph **tự động** bằng **symbolic model checking** trên mô hình mạng (host, lỗ hổng, kết nối, quyền); phân tích (i) **tập tối thiểu** các tấn công nguyên tử cần chặn để kẻ tấn công không đạt mục tiêu, (ii) phân tích độ tin cậy xác suất (mô hình MDP). Tác giả nhận xét làm tay trở nên bất khả thi khi vượt khoảng trăm nút.

| | Attack tree | Attack graph |
|---|---|---|
| Nút | Mục tiêu / bước tấn công | **Trạng thái** hệ thống (hoặc điều kiện + exploit) |
| Cạnh | Refinement (OR/AND) | **Chuyển trạng thái** do một exploit |
| Xây dựng | Thủ công, top-down từ mục tiêu | Thường **tự động** từ quét lỗ hổng + topology (Sheyner 2002; MulVAL…) |
| Mức trừu tượng | Thiết kế, logic nghiệp vụ | Hạ tầng mạng, lateral movement |
| Kích thước | Nhỏ, đọc được | Rất lớn (bùng nổ trạng thái) |
| Dùng trong SSDLC | Giai đoạn thiết kế, ưu tiên mitigation | Vận hành, đánh giá mạng, red team |

### 10.3. Quan hệ với fault tree (FTA) trong safety

**Fault Tree Analysis** là tiền thân ý tưởng: cây có **top event** (sự cố không mong muốn), cổng **AND/OR**, **basic event** có xác suất hỏng; tính **minimal cut set** (tập tối thiểu basic event gây ra top event). Tài liệu chuẩn: **W. E. Vesely, F. F. Goldberg, N. H. Roberts, D. F. Haasl**, *Fault Tree Handbook*, **NUREG-0492**, U.S. NRC, 01/1981 ([NRC](https://www.nrc.gov/reading-rm/doc-collections/nuregs/staff/sr0492/index.html)).

| | Fault tree | Attack tree |
|---|---|---|
| Nguyên nhân | Hỏng hóc **ngẫu nhiên** | Hành động **có chủ đích** của đối thủ thích nghi |
| Xác suất | Ước lượng từ dữ liệu hỏng hóc (tương đối khách quan) | Ước lượng chủ quan; đối thủ **chọn** đường tốt nhất → xác suất không ổn định |
| Độc lập | Thường giả định, có phân tích common-cause failure | Thường **không** độc lập (cùng một kẻ tấn công) |
| Tương ứng | Minimal cut set | **Attack scenario** tối thiểu (attack suite của Mauw & Oostdijk) |

Hướng kết hợp safety–security (ví dụ ô tô: ISO/SAE 21434 cạnh ISO 26262) xem [09 §4.3](09-threat-modeling-domains.md#43-automotive-isosae-21434-tara-và-un-r155).

---

## 11. Xây dựng attack tree trong thực tế

### 11.1. Quy trình

1. **Chọn root từ threat STRIDE rủi ro cao** (§13). Root phải là **kết quả tác động** cụ thể ("chuyển tiền từ tài khoản người khác"), không phải kỹ thuật ("SQLi").
2. **Phân rã top-down**: hỏi "kẻ tấn công cần gì để đạt điều này?" → OR các cách khác nhau; AND các điều kiện cùng cần. Mỗi tầng nên cùng mức trừu tượng.
3. **Lấy lá từ thư viện**: CAPEC (mẫu tấn công ứng dụng), ATT&CK (kỹ thuật vận hành), threat tree của Shostack (Phụ lục B), OWASP API/MASVS, sự cố thật (ví dụ tj-actions).
4. **Điều kiện dừng phân rã** (khuyến nghị của người viết):
   - lá đủ cụ thể để **ước lượng** cost/p/skill mà hai người đánh giá gần nhau; hoặc
   - lá ánh xạ được tới **một** CAPEC/ATT&CK technique hoặc **một** mitigation; hoặc
   - phân rã thêm không làm thay đổi quyết định mitigation.
   Thường **3–5 tầng** là đủ cho thiết kế.
5. **Tái sử dụng cây con**: các cây con chung ("chiếm tài khoản", "đánh cắp secret CI", "RCE trên server") làm thành **thư viện** dùng chung giữa các dự án (Schneier 1999 đã gợi ý ghép cây con, ví dụ cây PGP). Ghi phiên bản cho cây con.
6. **Gán thuộc tính** và **tính** (§9); thử các attacker profile.
7. **Review**: một người không xây cây đọc lại, hỏi "có cách nào khác không?" ở mỗi OR; thêm nhánh "Other" (như các cây của Shostack) để nhắc cây không bao giờ đầy đủ.
8. **Gắn countermeasure**, tính lại, chọn biện pháp giảm rủi ro nhiều nhất trên chi phí.

### 11.2. Lỗi thường gặp

- Root quá chung ("hack hệ thống") → cây vô hạn.
- Trộn **mục tiêu** và **phương tiện** ở cùng tầng.
- AND thực ra là SAND nhưng tính thời gian song song.
- Nhân bản nút chung rồi cộng xác suất (đếm trùng) – xem §8.2.
- Số liệu lá "chính xác giả tạo" (0,137) – nên dùng thang thô và **phân tích độ nhạy**.

### 11.3. Công cụ (trạng thái kiểm tra 12/2026)

| Công cụ | Mô tả | Trạng thái |
|---|---|---|
| **ADTool** (University of Luxembourg) | Vẽ và tính ADTree; ADTool 2.0 hỗ trợ SAND, xếp hạng kịch bản | Trang dự án ghi **ADTool 2.2.2 (beta)**, "new version is being developed", cần JDK 7+ ([trang](http://satoss.uni.lu/members/piotr/adtool/)); repo [tahti/ADTool2](https://github.com/tahti/ADTool2) push lần cuối **15/11/2017**, release mới nhất trên GitHub **2.0.2 (21/03/2016)** → coi như **không còn phát triển tích cực** |
| **Deciduous** (Kelly Shortridge & Ryan Petrich) | Web app vẽ **attack decision tree** từ văn bản thuần (YAML-like), xuất Graphviz; gắn với sách *Security Chaos Engineering* | [rpetrich/deciduous](https://github.com/rpetrich/deciduous), GPL-2.0; bản online [deciduous.app](https://www.deciduous.app/); release v2.0 (01/2022), push lần cuối 07/2024 |
| **OWASP pytm** | Threat modeling as code (DFD, sequence, report) | v1.4.1 (01/11/2026); README **không có** tính năng attack tree – dùng kết quả threat của pytm làm root rồi vẽ cây bằng công cụ khác ([08 §5.1](08-threat-modeling-practice.md#51-owasp-pytm-ví-dụ-chạy-được)) |
| **Threagile** | Threat modeling as code bằng YAML, sinh rủi ro theo rule | v0.9.1 (30/07/2024); README **không có** attack tree, chỉ có risk tracking ([08 §5.2](08-threat-modeling-practice.md#52-threagile-ví-dụ-yaml-rút-gọn)) |
| **Mermaid / Graphviz** | Vẽ cây dạng văn bản, lưu trong git, review qua PR | Dùng trong file này; phù hợp "attack tree as code" |
| Thương mại (SecurITree, AttackTree của Isograph…) | Có tính toán định lượng | **chưa xác minh** phiên bản hiện hành |

Ví dụ Graphviz tối thiểu (dùng `dot -Tpng`):

```dot
digraph AT {
  rankdir=TB; node [shape=box];
  G [label="Chiếm quyền admin (OR)"];
  P [label="Chiếm credential (OR)"];
  P2 [label="Credential stuffing\n[300, 0.05, 1]"];
  G -> P; P -> P2;
  CM [label="MFA chống phishing", shape=hexagon, style=dashed];
  P2 -> CM [style=dashed];
}
```

---

## 12. Hai ví dụ attack tree hoàn chỉnh

Quy ước chung: lá ghi `[cost USD, p, skill 1–5]`; OR dùng 1 − ∏(1 − pᵢ) (lá độc lập, kẻ tấn công thử mọi nhánh); AND = ∏pᵢ, cost cộng, skill max. Số liệu là **giả định để minh họa**. Ngoài cost tối thiểu, dùng thêm chỉ số **cost/p** (chi phí kỳ vọng cho một lần thành công) để xếp hạng nhánh nguy hiểm.

### 12.1. Ví dụ (a): "Chiếm quyền admin của ứng dụng web"

```mermaid
flowchart TD
  G["G: Chiếm quyền admin web app (OR)"]
  G --> P["P: Chiếm credential admin (OR)"]
  G --> X["X: Chiếm session admin qua XSS (AND)"]
  G --> E["E: Leo quyền từ user thường (AND)"]
  G --> S["S: Supply chain (OR)"]
  P --> P1["P1: AiTM phishing admin [2000, 0.25, 3]"]
  P --> P2["P2: Credential stuffing tài khoản admin [300, 0.05, 1]"]
  X --> X1["X1: Tìm stored XSS ở trang admin xem [1500, 0.3, 3]"]
  X --> X2["X2: Token đọc được bằng JS [0, 0.5, 1]"]
  X --> X3["X3: Admin mở trang chứa payload [100, 0.7, 1]"]
  E --> E1["E1: Tự đăng ký tài khoản user [0, 1.0, 1]"]
  E --> E2["E2: Lỗi authorization (OR)"]
  E2 --> E2a["E2a: Mass assignment role=admin [500, 0.10, 2]"]
  E2 --> E2b["E2b: API admin thiếu kiểm tra quyền (BFLA/IDOR) [800, 0.15, 2]"]
  S --> S1["S1: Package typosquat được dev cài [3000, 0.02, 3]"]
  S --> S2["S2: Chiếm tài khoản maintainer dependency [20000, 0.05, 4]"]
  P1 -.-> CM1{{"CM: passkey/FIDO2 cho admin"}}
  E2 -.-> CM2{{"CM: policy authZ tập trung + DTO allow-list"}}
  X2 -.-> CM3{{"CM: cookie HttpOnly + CSP"}}
```

**Bảng lá:**

| Lá | Mô tả | CAPEC / ATT&CK | Cost | p | Skill | cost/p |
|---|---|---|---:|---:|---:|---:|
| P1 | AiTM phishing (proxy đánh cắp cookie sau MFA) | CAPEC-98, CAPEC-94 / T1566.002, T1557 | 2 000 | 0,25 | 3 | 8 000 |
| P2 | Credential stuffing | CAPEC-600 / T1110.004 | 300 | 0,05 | 1 | 6 000 |
| X1 | Stored XSS | CAPEC-63 / – (CWE-79) | 1 500 | 0,3 | 3 | – |
| X2 | Session token không HttpOnly / nằm trong localStorage | CWE-1004 / T1539 | 0 | 0,5 | 1 | – |
| X3 | Admin xem trang có payload | – | 100 | 0,7 | 1 | – |
| E1 | Tự đăng ký | – | 0 | 1,0 | 1 | – |
| E2a | Mass assignment | CWE-915 / – | 500 | 0,10 | 2 | – |
| E2b | Thiếu kiểm tra quyền | CWE-862, CAPEC-1 / – | 800 | 0,15 | 2 | – |
| S1 | Typosquat | CAPEC-630 TypoSquatting, CAPEC-538 / T1195.001 | 3 000 | 0,02 | 3 | 150 000 |
| S2 | Chiếm maintainer | CAPEC-538 / T1195.002 | 20 000 | 0,05 | 4 | 400 000 |

**Tính toán:**

| Nút | Cost | p | Skill | cost/p |
|---|---|---|---|---:|
| P (OR) | min(2 000; 300) = **300** (P2) | 1 − 0,75 × 0,95 = **0,2875** | 1 | – |
| X (AND) | 1 500 + 0 + 100 = **1 600** | 0,3 × 0,5 × 0,7 = **0,105** | 3 | 15 238 |
| E2 (OR) | min(500; 800) = 500 | 1 − 0,90 × 0,85 = 0,235 | 2 | – |
| E (AND) | 0 + 500 = **500** | 1,0 × 0,235 = **0,235** | 2 | 5 000 (qua E2a: 500/0,10) |
| S (OR) | min(3 000; 20 000) = **3 000** | 1 − 0,98 × 0,95 = **0,069** | 3 | – |
| **G (OR)** | min(300; 1 600; 500; 3 000) = **300** (P2) | 1 − 0,7125 × 0,895 × 0,765 × 0,931 = 1 − 0,454171 = **0,5458** | 1 | – |

Đọc kết quả: **đường rẻ nhất** là credential stuffing (300 USD) nhưng xác suất thấp (0,05); **đường hiệu quả nhất** theo cost/p là **E – leo quyền qua mass assignment** (5 000 USD/thành công), tiếp theo là P2 (6 000) và P1 (8 000). Với profile skill ≤ 2 (loại P1, X1, S1, S2): p(G) = 1 − 0,95 × 0,765 = **0,2733** – một nửa rủi ro đến từ kẻ tấn công kỹ năng thấp.

**Countermeasure theo thứ tự ưu tiên (tác động cộng dồn):**

| Bước | Countermeasure | Thay đổi lá | p(G) |
|---|---|---|---:|
| 0 | Ban đầu | – | 0,5458 |
| 1 | Policy authorization tập trung (deny-by-default) + DTO allow-list + test BOLA/BFLA | E2a, E2b: cost 5 000, p 0,01 → E = 0,0199 | **0,4181** |
| 2 | Passkey/FIDO2 cho mọi tài khoản admin + chặn mật khẩu bị lộ | P1: p 0,02; P2: p 0,001 → P = 1 − 0,98 × 0,999 = 0,02098 | **0,2005** |
| 3 | Cookie `HttpOnly; Secure; SameSite`, CSP chặt | X2: p 0,05 → X = 0,0105 | **0,1161** |
| 4 (tiếp theo) | Lockfile + SCA + chặn package mới < N ngày, review dependency | giảm S1, S2 | (nhánh S = 0,069 là phần lớn nhất còn lại) |

Sau ba bước đầu, p(G) giảm từ 54,6% xuống **11,6%**; "cost tối thiểu" vẫn là 300 USD (P2) – minh họa lại bài học ở §9.2: phải báo cáo **cả p, cost và cost/p**.

### 12.2. Ví dụ (b): "Đưa mã độc vào artifact phát hành qua CI/CD"

Bối cảnh sự cố: ngày 14–15/03/2025, các tag v1–v45.0.7 của GitHub Action `tj-actions/changed-files` bị sửa trỏ tới commit độc; payload **in secret CI ra workflow log** (CVE-2025-30066, CVSS 3.1 = 8,6 theo NVD, CISA KEV 18/03/2025); nguyên nhân gốc có thể là compromise `reviewdog/action-setup@v1` (CVE-2025-30154) trước đó – chi tiết ở [04 §3.6](04-release-supply-chain-operations.md#36-tj-actionschanged-files--cve-2025-30066-2025). Lưu ý: sự cố thật **gây lộ secret**, không phải chèn mã vào artifact; nhánh A dưới đây mô hình hóa việc **cùng vị trí đó** (mã của bên thứ ba chạy trong job release) đủ để sửa artifact. Các nhánh khác: pwn request với `pull_request_target` ([GitHub docs](https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target); [GitHub Security Lab](https://securitylab.github.com/research/github-actions-preventing-pwn-requests)), dependency confusion (Alex Birsan, 02/2021). Xem thêm SLSA và OWASP CI/CD Top 10 ở [09 §6](09-threat-modeling-domains.md#6-software-supply-chain-và-cicd).

```mermaid
flowchart TD
  G["G: Mã độc trong artifact phát hành (OR)"]
  G --> T["T: Dùng token có quyền push/release (AND)"]
  G --> R["R: Pwn request qua pull_request_target (AND)"]
  G --> C["C: Dependency confusion (AND)"]
  G --> A["A: Compromise GitHub Action bên thứ ba (AND)"]
  T --> T1["T1: Lấy token (OR)"]
  T1 --> T1a["T1a: PAT lộ trong repo/log [200, 0.10, 1]"]
  T1 --> T1b["T1b: Phishing maintainer [2000, 0.20, 3]"]
  T --> T2["T2: Không có branch protection/required review [0, 0.4, 1]"]
  R --> R1["R1: Workflow pull_request_target checkout code PR [300, 0.15, 2]"]
  R --> R2["R2: Job có secret hoặc GITHUB_TOKEN write [0, 0.6, 1]"]
  R --> R3["R3: Viết payload sửa build/cache [500, 0.8, 3]"]
  C --> C1["C1: Biết tên package nội bộ [200, 0.5, 2]"]
  C --> C2["C2: Resolver ưu tiên registry public [0, 0.2, 1]"]
  C --> C3["C3: Publish version cao hơn [50, 0.95, 1]"]
  A --> A1["A1: Chiếm action upstream (OR)"]
  A1 --> A1a["A1a: Token bot/maintainer upstream [5000, 0.1, 4]"]
  A1 --> A1b["A1b: Qua action phụ thuộc của upstream, kiểu reviewdog [8000, 0.1, 4]"]
  A --> A2["A2: Workflow dùng tag mutable, không pin SHA [0, 0.9, 1]"]
  A --> A3["A3: Action chạy trong job release có quyền ghi artifact [500, 0.7, 3]"]
  A2 -.-> CMa{{"CM: pin full commit SHA"}}
  R1 -.-> CMb{{"CM: bỏ pull_request_target, permissions read-only"}}
  T2 -.-> CMc{{"CM: branch protection + required review"}}
  C2 -.-> CMd{{"CM: scoped registry, namespace nội bộ"}}
```

**Bảng lá và ánh xạ:**

| Lá | CAPEC / CWE / ATT&CK | Cost | p | Skill |
|---|---|---:|---:|---:|
| T1a | CWE-798, CWE-532 / T1552.001 | 200 | 0,10 | 1 |
| T1b | CAPEC-98 / T1566 | 2 000 | 0,20 | 3 |
| T2 | CWE-284 | 0 | 0,4 | 1 |
| R1 | CWE-829 / T1677 Poisoned Pipeline Execution | 300 | 0,15 | 2 |
| R2 | CWE-250 | 0 | 0,6 | 1 |
| R3 | CAPEC-184 | 500 | 0,8 | 3 |
| C1 | CAPEC-169 Footprinting | 200 | 0,5 | 2 |
| C2 | CWE-1357, CWE-829 | 0 | 0,2 | 1 |
| C3 | CAPEC-538 / T1195.001 | 50 | 0,95 | 1 |
| A1a | CAPEC-538 / T1195.002 | 5 000 | 0,1 | 4 |
| A1b | CAPEC-538 / T1195.002 | 8 000 | 0,1 | 4 |
| A2 | CWE-494, CWE-829 | 0 | 0,9 | 1 |
| A3 | CWE-250 | 500 | 0,7 | 3 |

**Tính toán:**

| Nút | Cost | p | Skill | cost/p (đường rẻ nhất trong nút) |
|---|---|---|---|---:|
| T1 (OR) | 200 (T1a) | 1 − 0,9 × 0,8 = 0,28 | 1 | – |
| T (AND) | 200 + 0 = **200** | 0,28 × 0,4 = **0,112** | 1 | 200 / (0,1 × 0,4) = 5 000 |
| R (AND) | 300 + 0 + 500 = **800** | 0,15 × 0,6 × 0,8 = **0,072** | 3 | 11 111 |
| C (AND) | 200 + 0 + 50 = **250** | 0,5 × 0,2 × 0,95 = **0,095** | 2 | **2 632** |
| A1 (OR) | 5 000 (A1a) | 1 − 0,9 × 0,9 = 0,19 | 4 | – |
| A (AND) | 5 000 + 0 + 500 = **5 500** | 0,19 × 0,9 × 0,7 = **0,1197** | 4 | 5 500 / (0,1 × 0,9 × 0,7) = 87 302 |
| **G (OR)** | **200** (T1a + T2) | 1 − 0,888 × 0,928 × 0,905 × 0,8803 = 1 − 0,656508 = **0,3435** | 1 | – |

Đọc kết quả: đường **rẻ nhất** là token lộ + thiếu branch protection (200 USD); đường **hiệu quả nhất** là **dependency confusion** (2 632 USD/thành công); nhánh **A (tj-actions)** đắt nhất với kẻ tấn công nhưng có **p cao nhất** (0,1197) vì một khi upstream bị chiếm, mọi repo dùng tag mutable đều trúng – đây là rủi ro **hệ thống** (một kẻ tấn công, hàng nghìn nạn nhân). Profile skill ≤ 2: chỉ còn T (qua T1a: 0,1 × 0,4 = 0,04) và C (0,095) → p(G) = 1 − 0,96 × 0,905 = **0,1312**.

**Tác động của từng countermeasure riêng lẻ** (giữ nguyên các lá khác):

| Countermeasure | Lá thay đổi | p(G) | Giảm |
|---|---|---:|---:|
| Pin action theo full commit SHA (+ Dependabot cho `github-actions`) | A2: 0,9 → 0,01 | **0,2552** | −0,0883 |
| Branch protection/rulesets + required review + ký commit | T2: 0,4 → 0,05 | 0,2710 | −0,0725 |
| Scoped registry / namespace nội bộ, cấu hình resolver | C2: 0,2 → 0,01 | 0,2780 | −0,0655 |
| Bỏ `pull_request_target` hoặc không checkout code PR; `permissions:` read-only | R1: 0,02; R2: 0,05 | 0,2931 | −0,0504 |
| Secret scanning + push protection | T1a: 0,10 → 0,01 | 0,3222 | −0,0213 |

**Thứ tự ưu tiên** (cộng dồn): pin SHA → 0,2552; + bỏ pwn request → 0,1981; + branch protection và scoped registry → **0,0208**. Bốn biện pháp chủ yếu là **cấu hình** (chi phí thấp) giảm xác suất từ 34% xuống ~2%. Phần còn lại lớn nhất là T1 (lấy được token) → bước tiếp theo: thay PAT dài hạn bằng **OIDC/Trusted Publishing** và provenance có ký (SLSA) để artifact build ngoài pipeline chính thức bị phát hiện khi verify.

---

## 13. Kết hợp STRIDE và attack tree

```mermaid
flowchart LR
  S1["1. DFD + trust boundary"] --> S2["2. STRIDE per-element/per-interaction: danh sách threat rộng"]
  S2 --> S3["3. Risk rating sơ bộ (08 §3)"]
  S3 --> S4{"Rủi ro cao?"}
  S4 -->|"Không"| S7["7. Mitigation chuẩn theo §2, ghi trạng thái"]
  S4 -->|"Có"| S5["5. Attack tree: root = tác động của threat"]
  S5 --> S6["6. Định lượng, attacker profile, countermeasure tối ưu"]
  S6 --> S7
  S7 --> S8["8. Test case, theo dõi, cập nhật khi thiết kế đổi"]
  S8 --> S1
```

**STRIDE** cho **độ rộng** (không bỏ sót loại threat ở mọi phần tử); **attack tree** cho **độ sâu** (chuỗi bước, điều kiện kết hợp, đường rẻ nhất, tác dụng thật của từng countermeasure). Nguyên tắc: không vẽ attack tree cho mọi threat – chỉ cho **3–5 mục tiêu** có tác động lớn nhất.

**Ví dụ trên VBank (§4):** gộp T01, T07, T08 thành root *"Chuyển tiền trái phép từ tài khoản người khác"*.

```mermaid
flowchart TD
  G["G: Chuyển tiền trái phép từ tài khoản người khác (OR)"]
  G --> A["A: Chiếm tài khoản rồi chuyển (AND)"]
  G --> B["B: BOLA trên POST /transfers, T07 [p 0.15]"]
  G --> C["C: Sửa giao dịch sau khi OTP được duyệt, T08 (AND)"]
  A --> A1["A1: Credential stuffing, T01 [p 0.05]"]
  A --> A2["A2: Vượt device binding/MFA [p 0.1]"]
  C --> C1["C1: Hook app hoặc MITM trên máy nạn nhân [p 0.3]"]
  C --> C2["C2: OTP không gắn nội dung giao dịch [p 0.1]"]
```

- A = 0,05 × 0,1 = 0,005; C = 0,3 × 0,1 = 0,03; p(G) = 1 − 0,995 × 0,85 × 0,97 = **0,1796**.
- Sửa **T07** (kiểm tra sở hữu tài khoản nguồn tại P4, B: 0,15 → 0,01): p(G) = 1 − 0,995 × 0,99 × 0,97 = **0,0445**.
- Thêm **dynamic linking** cho T08 (C2: 0,1 → 0,01, C = 0,003): p(G) = 1 − 0,995 × 0,99 × 0,997 = **0,0179**.
- Kết luận đưa ngược vào bảng threat: T07 từ "O" thành ưu tiên **P1 của sprint**, kèm test case BOLA tự động; T01 dù xuất hiện đầu bảng nhưng đóng góp nhỏ (0,005) vì A2 đã chặn.

---

## 14. Bài tập có lời giải

**Bài 1 – Nhận diện STRIDE.** Gán loại chính cho mỗi tình huống: (a) kẻ tấn công gửi request đổi `"role":"admin"` trong body cập nhật hồ sơ và được chấp nhận; (b) ứng dụng ghi log lệnh chuyển tiền nhưng log nằm trên cùng DB mà nhân viên vận hành có quyền `DELETE`; (c) API trả về `passwordHash` trong JSON hồ sơ; (d) regex validate email chạy hàng chục giây với input dài; (e) dịch vụ nội bộ chấp nhận mọi request có header `X-User-Id`; (f) gói npm nội bộ bị thay bằng gói cùng tên trên registry public.

*Lời giải:* (a) **E** (mass assignment, CWE-915), kèm T; (b) **R** (log sửa được – CAPEC-268), kèm T trên data store log; (c) **I** (CWE-200); (d) **D** (ReDoS, CWE-1333, CAPEC-492); (e) **S** (tin danh tính do client cung cấp, CWE-290), dẫn tới E; (f) **T** (sửa mã trong chuỗi cung ứng, CAPEC-538), dẫn tới E.

**Bài 2 – Đếm ô per-element.** DFD có 2 external entity, 3 process, 2 data store (một trong đó là audit log), 6 data flow. Có bao nhiêu ô cần xét theo bảng STRIDE-per-element (tính R cho data store log)?

*Lời giải:* EE: 2 × 2 = 4; process: 3 × 6 = 18; data store thường: 1 × 3 = 3; data store log: 1 × 4 = 4; data flow: 6 × 3 = 18. Tổng = 4 + 18 + 3 + 4 + 18 = **47**.

**Bài 3 – Per-element hay per-interaction.** Một process chỉ nhận dữ liệu từ một data store nội bộ và không vượt boundary nào. Vì sao per-element có thể sinh nhiều "noise" hơn per-interaction cho process này?

*Lời giải:* Per-element buộc xét cả 6 loại cho process bất kể nguồn input; per-interaction biết input đến từ data store cùng vùng tin cậy nên hạ ưu tiên T (injection) và D từ input, và tập trung vào threat thực sự của tương tác (S: ai giả process này với data store; E: quyền DB của process). Tuy vậy, nếu data store đó có thể bị ghi từ nơi khác (bị đầu độc), threat "dữ liệu lưu trữ độc hại" vẫn phải giữ – đó là lý do cần xét cả chuỗi.

**Bài 4 – Tính cost và xác suất.** Root (AND) gồm X (OR: a [100, 0,4], b [300, 0,6]) và c [50, 0,5]. Tính cost tối thiểu và xác suất của root.

*Lời giải:* X: cost = min(100; 300) = 100; p = 1 − 0,6 × 0,4 = 0,76. Root: cost = 100 + 50 = **150**; p = 0,76 × 0,5 = **0,38**. Đường rẻ nhất: a + c, xác suất của riêng đường này = 0,4 × 0,5 = 0,2.

**Bài 5 – Giả định độc lập và nút chia sẻ.** Hai nhánh OR đều cần "có credential VPN" (p = 0,2) rồi khai thác server A (p = 0,5) hoặc server B (p = 0,5). Nếu vẽ thành cây nhân bản nút VPN, xác suất root là bao nhiêu? Giá trị đúng là bao nhiêu?

*Lời giải:* Cây nhân bản: mỗi nhánh 0,2 × 0,5 = 0,1; OR → 1 − 0,9 × 0,9 = **0,19** (sai, vì đếm hai lần sự kiện VPN). Đúng (DAG, nút chung): 0,2 × [1 − (1 − 0,5)(1 − 0,5)] = 0,2 × 0,75 = **0,15**. Sai số 0,04 (≈ 27%) – minh họa §8.2.

**Bài 6 – Attacker profile theo ngân sách.** Trên cây §9.2, kẻ tấn công có ngân sách **500 USD cho cả kịch bản**. Những kịch bản nào khả thi và xác suất thành công?

*Lời giải:* Kịch bản A = 2 200, B1 = 1 000, B2 = 3 000, C = 400. Chỉ **C** (C1 + C2 = 400 ≤ 500) khả thi → p = 0,2 × 0,9 = **0,18**. Lưu ý: lọc theo ngân sách phải xét **tổng chi phí của kịch bản**, không lọc từng lá (lọc từng lá sẽ giữ cả A1, A3 nhưng A vẫn không khả thi vì cần A2).

**Bài 7 – SAND và thời gian.** Một nhánh gồm trinh sát (2 ngày), khai thác (3 ngày), leo quyền (1 ngày). Tính thời gian tối thiểu nếu là AND cho phép làm song song và nếu là SAND.

*Lời giải:* AND song song: max(2, 3, 1) = **3 ngày** (không thực tế vì khai thác cần kết quả trinh sát). SAND: 2 + 3 + 1 = **6 ngày**. Đây là lý do Jhawar et al. (2015) đưa ra SAND: ràng buộc thứ tự thay đổi kết quả định lượng.

**Bài 8 – Chọn countermeasure.** Trong §12.2, nếu chỉ được làm **một** biện pháp trong tuần này, chọn biện pháp nào? Nếu đối thủ là kẻ tấn công kỹ năng thấp (skill ≤ 2)?

*Lời giải:* Với mọi đối thủ: **pin SHA** (p(G) giảm 0,0883 – lớn nhất, chi phí thấp). Với skill ≤ 2: nhánh A, R không khả thi; p(G) = 0,1312 do T (0,04) và C (0,095) → chọn **scoped registry** (C2 → 0,01): p = 1 − 0,96 × (1 − 0,5 × 0,01 × 0,95) = 1 − 0,96 × 0,99525 = **0,0446**; còn branch protection (T2 → 0,05) cho p = 1 − (1 − 0,1 × 0,05) × 0,905 = 1 − 0,995 × 0,905 = **0,0995**. Kết luận: **lựa chọn tối ưu phụ thuộc attacker profile**.

---

## 15. Nguồn tham khảo

**STRIDE – lịch sử và Microsoft**
- A. Shostack, "20 Years of STRIDE: Looking Back, Looking Forward", 01/04/2019: https://shostack.org/blog/20-years-of-stride-looking-back-looking-forward/
- L. Kohnfelder, "Threat Modeling Retrospective" (Medium): https://medium.com/@lorenkohnfelder/threat-modeling-retrospective-72910908533c
- L. Kohnfelder, P. Garg, "The Threats to Our Products", Microsoft Interface (nội bộ), 01/04/1999 – không công khai; xác nhận qua hai nguồn trên.
- M. Howard, D. LeBlanc, *Writing Secure Code*, 2nd ed., Microsoft Press, 12/2002 (ISBN 978-0735617223): https://www.microsoftpressstore.com/store/writing-secure-code-9780735635500
- M. Howard, S. Lipner, *The Security Development Lifecycle*, Microsoft Press, 2006.
- S. Hernan, S. Lambert, T. Ostwald, A. Shostack, "Uncover Security Design Flaws Using The STRIDE Approach", MSDN Magazine, 11/2006: https://learn.microsoft.com/en-us/archive/msdn-magazine/2006/november/uncover-security-design-flaws-using-the-stride-approach
- L. Osterman, "Threat Modeling Again, STRIDE Mitigations" (09/2007): https://learn.microsoft.com/en-us/archive/blogs/larryosterman/threat-modeling-again-stride-mitigations
- Microsoft Security Blog, "New Microsoft Threat Modeling Tool 2014 Now Available", 15/04/2014: https://www.microsoft.com/en-us/security/blog/2014/04/15/new-microsoft-threat-modeling-tool-2014-now-available/
- Microsoft Threat Modeling Tool: https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool
- A. Shostack, *Threat Modeling: Designing for Security*, Wiley, 2014 (ch. 3 STRIDE; ch. 8 Defensive Tactics and Technologies, tr. 145–166); Phụ lục B (Threat Trees): https://shostack.org/files/tmbookchapters/AppendixB-ThreatTrees-web.pdf ; Phụ lục D (EoP cards): https://shostack.org/files/tmbookchapters/AppendixD-ElevationofPrivilegeTheCards-web.pdf
- Elevation of Privilege – The Game (TechNet Wiki): https://learn.microsoft.com/en-us/archive/technet-wiki/285.elevation-of-privilege-the-game

**Nghiên cứu thực nghiệm về STRIDE**
- R. Scandariato, K. Wuyts, W. Joosen, "A descriptive study of Microsoft's threat modeling technique", Requirements Engineering 20(2):163–180, 2015, doi:10.1007/s00766-013-0195-2 – dblp: https://dblp.org/rec/journals/re/ScandariatoWJ15.html ; full text: https://lirias.kuleuven.be/retrieve/245643
- K. Tuma, R. Scandariato, "Two Architectural Threat Analysis Techniques Compared", ECSA 2018, LNCS 11048:347–363, doi:10.1007/978-3-030-00761-4_23
- W. Mbaka, K. Tuma, "A replication of a controlled experiment with two STRIDE variants", arXiv:2208.01524, 2022: https://arxiv.org/abs/2208.01524
- K. Tuma, G. Çalikli, R. Scandariato, "Threat analysis of software systems: A systematic literature review", JSS 144:275–294, 2018, doi:10.1016/j.jss.2018.06.073
- K. Tuma, C. Sandberg, U. Thorsson, M. Widman, R. Scandariato, "Finding Security Threats That Matter: An Industrial Case Study", arXiv:1910.03422, 2019: https://arxiv.org/abs/1910.03422
- N. Shevchenko et al., "Threat Modeling: A Summary of Available Methods", SEI/CMU, 2018: https://www.sei.cmu.edu/library/threat-modeling-a-summary-of-available-methods

**Attack tree, ADTree, attack graph, fault tree**
- J. D. Weiss, "A System Security Engineering Process", 14th National Computer Security Conference, 1991 (kỷ yếu trên csrc.nist.gov – chưa đọc bản gốc).
- E. G. Amoroso, *Fundamentals of Computer Security Technology*, Prentice Hall, 1994, ISBN 0-13-108929-3.
- B. Schneier, "Attack Trees", Dr. Dobb's Journal, 12/1999: https://www.schneier.com/academic/archives/1999/12/attack_trees.html
- S. Mauw, M. Oostdijk, "Foundations of Attack Trees", ICISC 2005, LNCS 3935:186–198, doi:10.1007/11734727_17 – https://dblp.org/rec/conf/icisc/MauwO05.html
- B. Kordy, S. Mauw, S. Radomirović, P. Schweitzer, "Foundations of Attack–Defense Trees", FAST 2010, LNCS 6561:80–95, doi:10.1007/978-3-642-19751-2_6 ; "Attack–defense trees", Journal of Logic and Computation 24(1):55–87, 2014.
- B. Kordy, L. Piètre-Cambacédès, P. Schweitzer, "DAG-based attack and defense modeling: Don't miss the forest for the attack trees", Computer Science Review 13–14:1–38, 2014, doi:10.1016/j.cosrev.2014.07.001 ; arXiv:1303.7397
- R. Jhawar, B. Kordy, S. Mauw, S. Radomirović, R. Trujillo-Rasua, "Attack Trees with Sequential Conjunction", IFIP SEC 2015, IFIP AICT 455:339–353, doi:10.1007/978-3-319-18467-8_23
- B. Kordy, P. Kordy, S. Mauw, P. Schweitzer, "ADTool: Security Analysis with Attack–Defense Trees", QEST 2013, LNCS 8054:173–176; O. Gadyatskaya et al., "Attack Trees for Practical Security Assessment: Ranking of Attack Scenarios with ADTool 2.0", QEST 2016. Trang công cụ: http://satoss.uni.lu/members/piotr/adtool/ ; mã nguồn: https://github.com/tahti/ADTool2
- O. Sheyner, J. Haines, S. Jha, R. Lippmann, J. M. Wing, "Automated Generation and Analysis of Attack Graphs", IEEE S&P 2002, tr. 273–284: https://ieeexplore.ieee.org/document/1004377
- W. E. Vesely, F. F. Goldberg, N. H. Roberts, D. F. Haasl, *Fault Tree Handbook*, NUREG-0492, U.S. NRC, 01/1981: https://www.nrc.gov/reading-rm/doc-collections/nuregs/staff/sr0492/index.html
- Deciduous: https://github.com/rpetrich/deciduous ; https://www.deciduous.app/
- OWASP pytm: https://github.com/OWASP/pytm ; Threagile: https://github.com/Threagile/threagile

**Danh mục và chuẩn**
- MITRE CWE (5.1, 16/12/2026): https://cwe.mitre.org/ ; CAPEC (3.9): https://capec.mitre.org/ ; ATT&CK Enterprise v20.2 (23/12/2026): https://attack.mitre.org/ (dữ liệu STIX: https://github.com/mitre-attack/attack-stix-data)
- OWASP Top 10 for LLM Applications: https://genai.owasp.org/llm-top-10/
- IETF RFC 7636 (PKCE), RFC 8252 (OAuth 2.0 for Native Apps), RFC 9449 (DPoP), RFC 9700 (OAuth 2.0 Security BCP, 01/2025): https://www.rfc-editor.org/info/rfc9700
- NVD CVE-2025-30066: https://nvd.nist.gov/vuln/detail/CVE-2025-30066 ; CISA alert 18/03/2025: https://www.cisa.gov/news-events/alerts/2025/03/18/supply-chain-compromise-third-party-github-action-cve-2025-30066
- GitHub Docs, "Securely using pull_request_target": https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target ; GitHub Security Lab, "Preventing pwn requests": https://securitylab.github.com/research/github-actions-preventing-pwn-requests
- A. Birsan, "Dependency Confusion: How I Hacked Into Apple, Microsoft and Dozens of Other Companies", 02/2021 (đưa tin: https://www.bleepingcomputer.com/news/security/researcher-hacks-microsoft-apple-more-in-novel-supply-chain-attack/)

---

## Ghi chú kiểm định

- Ngày: 24/12/2026 (bản đầu); **kiểm định độc lập lần 2: 25/12/2026** – đã kiểm ~190 khẳng định (≈150 ID CWE/CAPEC/ATT&CK, ~25 phép tính attack tree/bài tập, ~15 paper/sự kiện lịch sử, công cụ, link/anchor, 8 sơ đồ mermaid render thành công bằng mmdc); **sửa 4 lỗi**: (1) ATT&CK v20.1 → **v20.2 (23/12/2026)** ở header và nguồn tham khảo; (2) ghi chú đổi tên TA0005/T1562→T1685 được ghi đúng mốc **từ v19.0** (không phải 'v20.1'); (3) trang của Sheyner et al. 2002: 254–265 → **273–284** (Crossref doi:10.1109/SECPRI.2002.1004377); (4) năm EoP 2010 được nâng từ 'nguồn thứ cấp' thành đã xác minh (RSA 2010). Toàn bộ phép tính khớp khi tính lại.
- **Đã xác minh:** Kohnfelder & Garg 01/04/1999 (Interface, nội bộ); Writing Secure Code 2nd ed. 12/2002; TMT 2014 dùng STRIDE-per-interaction; Table B-0 và tên các threat tree trong Phụ lục B Shostack; cấu trúc 74 lá EoP (Phụ lục D); số liệu Scandariato et al. (đọc toàn văn bản lưu ở KU Leuven); venue và trang của Mauw & Oostdijk, Kordy et al. (FAST/JLC/CSR), Jhawar et al., Sheyner et al., NUREG-0492; trạng thái ADTool, Deciduous, pytm, Threagile (GitHub API). Mọi ID CWE (theo XML CWE 5.1), CAPEC (XML CAPEC 3.9) và ATT&CK (STIX v20.2) trong file được kiểm tên từng mục; **CWE-613 đã bị deprecate ở CWE 5.0** (28/10/2026; mô tả mới: "Consider CWE-1462 and its descendants" – tức CWE-1462 Improper Session Management và các con CWE-1463/1464) nên không dùng.
- **Chưa xác minh / chỉ qua nguồn thứ cấp:** nội dung chi tiết chương 3 và chương 8 sách Shostack (chỉ đối chiếu mục lục); ghi công per-interaction cho Osterman & MacIver; bản gốc Weiss 1991; venue của Mbaka & Tuma 2022 và bản tạp chí của Tuma et al. 2019; số recall trong ECSA 2018 (chỉ qua trích dẫn lại); phiên bản công cụ attack tree thương mại.
- **Phép tính:** tất cả giá trị cost/p/skill/time trong §9, §12, §13, §14 được tính lại bằng script Python (quy tắc ở §9.1).
