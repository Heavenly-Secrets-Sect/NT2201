# SSDLC – Giai đoạn Lập trình (Implementation) và Kiểm thử bảo mật (Security Testing)

> Môn: An toàn ứng dụng và hệ thống (NT2201), cao học UIT.
> Tài liệu chi tiết cho mục 2.3 và 2.4 của `research/ssdlc-theory.md`.
> Ngày kiểm chứng nguồn: 23/12/2026. Mọi số liệu, phiên bản đều có link nguồn. Chỗ nào không kiểm chứng được thì ghi "(chưa xác minh)".

---

## Mục lục

1. [Vai trò của hai giai đoạn trong SSDLC](#1-vai-trò-của-hai-giai-đoạn-trong-ssdlc)
2. [Secure coding: các danh mục rủi ro và chuẩn tham chiếu](#2-secure-coding-các-danh-mục-rủi-ro-và-chuẩn-tham-chiếu)
3. [Ví dụ code SAI / ĐÚNG](#3-ví-dụ-code-sai--đúng)
4. [Memory safety](#4-memory-safety)
5. [Secret management, pre-commit hook, code review](#5-secret-management-pre-commit-hook-code-review)
6. [Rủi ro của AI coding assistant](#6-rủi-ro-của-ai-coding-assistant)
7. [Các kỹ thuật kiểm thử bảo mật](#7-các-kỹ-thuật-kiểm-thử-bảo-mật)
8. [Bảng so sánh tổng hợp](#8-bảng-so-sánh-tổng-hợp)
9. [Công cụ open-source tiêu biểu và trạng thái (12/2026)](#9-công-cụ-open-source-tiêu-biểu-và-trạng-thái-122026)
10. [Liên hệ nghiên cứu](#10-liên-hệ-nghiên-cứu)
11. [Gợi ý pipeline áp dụng](#11-gợi-ý-pipeline-áp-dụng)
12. [Nguồn tham khảo](#12-nguồn-tham-khảo)

---

## 1. Vai trò của hai giai đoạn trong SSDLC

- **Implementation**: biến thiết kế, gồm cả các security requirement và kết quả threat model, thành mã nguồn. Mục tiêu là **không đưa lỗ hổng vào** (prevention): chuẩn secure coding, chọn ngôn ngữ và framework an toàn, quản lý secret và dependency, review code.
- **Testing / Verification**: **phát hiện** những lỗ hổng vẫn lọt qua (detection): phân tích tĩnh, phân tích động, fuzzing, pentest, regression test cho lỗi đã sửa.
- Theo tinh thần *shift-left*, nhiều kỹ thuật kiểm thử (SAST, SCA, secret scanning, fuzzing trên PR) được chạy ngay trong giai đoạn lập trình, ngay trong IDE hoặc CI. Vì vậy hai giai đoạn này được trình bày chung.
- Trong NIST SSDF (SP 800-218), các hoạt động này nằm chủ yếu trong nhóm **PW (Produce Well-Secured Software)**, ví dụ PW.5 (tuân thủ secure coding), PW.7 (review/phân tích code), PW.8 (kiểm thử executable code). Mảng framework xem chi tiết ở tài liệu khác.

---

## 2. Secure coding: các danh mục rủi ro và chuẩn tham chiếu

### 2.1. OWASP Top 10 – phiên bản mới nhất là **2025**

- **Phiên bản hiện hành: OWASP Top 10:2025.** Danh sách được công bố tại OWASP Global AppSec USA, tháng 11/2025. The Register (11/11/2025) dẫn lời hai co-lead Neil Smithline và Tanya Janca: "The list is final", còn phần mô tả chính thức lúc đó vẫn ở dạng preview. Một số nguồn thứ cấp ghi bản release candidate ra ngày 06/11/2025. Trang chính thức không ghi ngày phát hành cụ thể, nên ngày phát hành bản write-up cuối cùng **(chưa xác minh)**.
- **Dữ liệu**: hơn 2,8 triệu ứng dụng, 589 CWE được phân tích; 10 hạng mục bao gồm 248 CWE. Dữ liệu do Veracode, Semgrep, Sonar, Bugcrowd và một số tổ chức ẩn danh đóng góp. Hai hạng mục (A03, A09) được đưa vào nhờ khảo sát cộng đồng, không phải thuần dữ liệu. Nguồn: [Introduction – OWASP Top 10:2025](https://top10.owasp.org/2025/0x00_2025-Introduction/).

| Mã 2025 | Tên hạng mục | So với 2021 |
|---|---|---|
| **A01:2025** | Broken Access Control | Giữ hạng #1; **SSRF (A10:2021) được gộp vào** |
| **A02:2025** | Security Misconfiguration | Tăng từ #5 lên #2 |
| **A03:2025** | Software Supply Chain Failures | **Mới (mở rộng)** từ A06:2021 *Vulnerable and Outdated Components*; được bình chọn nhiều nhất trong khảo sát |
| **A04:2025** | Cryptographic Failures | Giảm từ #2 xuống #4 |
| **A05:2025** | Injection | Giảm từ #3 xuống #5 (XSS vẫn thuộc nhóm này) |
| **A06:2025** | Insecure Design | Giảm từ #4 xuống #6 |
| **A07:2025** | Authentication Failures | Giữ #7; **đổi tên** từ *Identification and Authentication Failures* |
| **A08:2025** | Software or Data Integrity Failures | Giữ #8 |
| **A09:2025** | Security Logging and Alerting Failures | Giữ #9; **đổi tên** từ *Security Logging and Monitoring Failures* |
| **A10:2025** | Mishandling of Exceptional Conditions | **Hạng mục mới hoàn toàn** (xử lý lỗi/ngoại lệ sai, fail-open...) |

Nguồn: [OWASP Top 10:2025](https://top10.owasp.org/2025/) · [Introduction 2025](https://top10.owasp.org/2025/0x00_2025-Introduction/) · [The Register, 11/11/2025](https://www.theregister.com/2025/11/11/new_owasp_top_ten_broken/).

> Tóm tắt thay đổi: **2 hạng mục mới** (A03 Software Supply Chain Failures, A10 Mishandling of Exceptional Conditions), **1 lần gộp** (SSRF vào A01), **2 lần đổi tên** (A07, A09). Hệ quả cho SSDLC: quản lý chuỗi cung ứng (SCA, SBOM, ký artifact) giờ là rủi ro top 3, và xử lý ngoại lệ an toàn (fail-safe defaults) được nêu thành một hạng mục riêng.

### 2.2. OWASP API Security Top 10 – 2023 (vẫn là bản mới nhất)

| Mã | Tên |
|---|---|
| API1:2023 | Broken Object Level Authorization (BOLA, tức IDOR ở mức API) |
| API2:2023 | Broken Authentication |
| API3:2023 | Broken Object Property Level Authorization (gộp Excessive Data Exposure và Mass Assignment của bản 2019) |
| API4:2023 | Unrestricted Resource Consumption |
| API5:2023 | Broken Function Level Authorization |
| API6:2023 | Unrestricted Access to Sensitive Business Flows |
| API7:2023 | Server Side Request Forgery |
| API8:2023 | Security Misconfiguration |
| API9:2023 | Improper Inventory Management |
| API10:2023 | Unsafe Consumption of APIs |

Nguồn: [OWASP API Security Top 10 2023](https://api-security.owasp.org/editions/2023/en/0x11-t10). (Ghi chú về việc gộp từ bản 2019 lấy theo trang "What's new" của dự án, **chưa đối chiếu chi tiết**.)

### 2.3. CWE Top 25 Most Dangerous Software Weaknesses – bản mới nhất **2026**

- MITRE/CISA đã công bố **2026 CWE Top 25** (trang cập nhật ngày 15/12/2026). Dữ liệu: **81.550 CVE Record** công bố từ **01/10/2025 đến 30/09/2026** ([Methodology](https://cwe.mitre.org/top25/archive/2026/2026_methodology.html)). Ngày công bố chính thức của danh sách **(chưa xác minh)**; trang chỉ ghi ngày cập nhật.
- Top 10 ([2026 CWE Top 25](https://cwe.mitre.org/top25/archive/2026/2026_cwe_top25.html)):

| Hạng | CWE | Tên | Score | Thay đổi so với 2025 | Số CVE trong KEV |
|---|---|---|---|---|---|
| 1 | CWE-79 | Improper Neutralization of Input During Web Page Generation (XSS) | 44.24 | giữ nguyên | 3 |
| 2 | CWE-78 | OS Command Injection | 44.19 | ↑7 (từ #9) | 16 |
| 3 | CWE-89 | SQL Injection | 39.93 | ↓1 (từ #2) | 7 |
| 4 | CWE-306 | Missing Authentication for Critical Function | 39.09 | ↑17 (từ #21) | 13 |
| 5 | CWE-284 | Improper Access Control | 38.28 | ↑14 (từ #19) | 7 |
| 6 | CWE-94 | Code Injection | 37.99 | ↑4 (từ #10) | 14 |
| 7 | CWE-22 | Path Traversal | 37.73 | ↓1 (từ #6) | 10 |
| 8 | CWE-502 | Deserialization of Untrusted Data | 36.47 | ↑7 (từ #15) | 11 |
| 9 | CWE-416 | Use After Free | 34.84 | ↓2 (từ #7) | 5 |
| 10 | CWE-862 | Missing Authorization | 33.73 | ↓6 (từ #4) | 2 |

> Nhận xét: lỗi kiểm soát truy cập/xác thực (CWE-306, 284, 862) và lỗi injection chiếm phần lớn top 10. CWE-416 (use after free) là lỗi an toàn bộ nhớ duy nhất trong top 10. Các CWE có nhiều CVE bị khai thác thực tế (KEV) nhất là CWE-78, CWE-94, CWE-306.

### 2.4. Chuẩn secure coding

| Chuẩn | Trạng thái (12/2026) | Ghi chú |
|---|---|---|
| **SEI CERT Coding Standards** (C, C++, Java, Android, Perl) | Duy trì trên wiki của SEI/CMU | Quy tắc chi tiết theo ngôn ngữ, mỗi rule có mức độ rủi ro. Bản PDF CERT C 2016 Edition là bản in lớn gần nhất **(chưa xác minh bản mới hơn)**. [SEI CERT](https://wiki.sei.cmu.edu/confluence/display/seccode) |
| **OWASP Secure Coding Practices – Quick Reference Guide** | **Đã archive**. Bản cuối là v2.x; checklist đã được chuyển vào **OWASP Developer Guide** | [Project page](https://owasp.org/www-project-secure-coding-practices-quick-reference-guide/) · [Developer Guide](https://owasp.org/www-project-developer-guide/) |
| **OWASP Top 10 Proactive Controls** | Bản hiện hành là **2024** | C1 Implement Access Control · C2 Use Cryptography to Protect Data · C3 Validate all Input & Handle Exceptions · C4 Address Security from the Start · C5 Secure By Default Configurations · C6 Keep your Components Secure · C7 Secure Digital Identities · C8 Leverage Browser Security Features · C9 Implement Security Logging and Monitoring · C10 Stop Server Side Request Forgery. [top10proactive.owasp.org](https://top10proactive.owasp.org/) |
| **OWASP Cheat Sheet Series** | Cập nhật liên tục | Hướng dẫn cụ thể cho từng chủ đề (SQLi, XSS, deserialization...). [cheatsheetseries.owasp.org](https://cheatsheetseries.owasp.org/) |
| **MISRA C/C++** | Dùng trong ô tô và hệ nhúng | Thương mại, không mở |

---

## 3. Ví dụ code SAI / ĐÚNG

Các ví dụ dưới đây ngắn gọn, minh họa nguyên tắc chứ chưa phải code production.

### 3.1. SQL Injection (CWE-89, A05:2025)

```python
# SAI: nối chuỗi đầu vào vào câu lệnh SQL
cur.execute("SELECT * FROM users WHERE name = '" + name + "'")
# name = "' OR '1'='1" → trả về toàn bộ bảng

# ĐÚNG: parameterized query / prepared statement
cur.execute("SELECT * FROM users WHERE name = %s", (name,))
```
Nguyên tắc: tách dữ liệu khỏi lệnh. ORM chỉ an toàn khi không dùng raw query nối chuỗi. Tên bảng/cột (không tham số hóa được) phải đi qua allowlist.

### 3.2. Cross-Site Scripting (CWE-79, A05:2025)

```javascript
// SAI: chèn dữ liệu người dùng thẳng vào DOM dưới dạng HTML
el.innerHTML = "Xin chào " + params.get("name");

// ĐÚNG: dùng API coi dữ liệu là text, hoặc template engine có auto-escape
el.textContent = "Xin chào " + params.get("name");
// Nếu buộc phải cho phép HTML: sanitize bằng thư viện chuyên dụng (vd. DOMPurify)
// Bổ sung phòng thủ chiều sâu: Content-Security-Policy, cookie HttpOnly.
```

### 3.3. Path Traversal (CWE-22)

```python
# SAI
return open(os.path.join(BASE_DIR, filename)).read()   # filename = "../../etc/passwd"

# ĐÚNG: chuẩn hóa đường dẫn rồi kiểm tra vẫn nằm trong thư mục cho phép
base = Path(BASE_DIR).resolve()
target = (base / filename).resolve()
if not target.is_relative_to(base):        # Python 3.9+
    abort(400)
return target.read_text()
# Tốt hơn: không nhận tên file từ người dùng, mà nhận ID rồi tra bảng ánh xạ.
```

### 3.4. Insecure Deserialization (CWE-502, A08:2025)

```python
# SAI: unpickle dữ liệu không tin cậy, có thể dẫn tới RCE
obj = pickle.loads(request.data)

# ĐÚNG: dùng định dạng chỉ chứa dữ liệu, rồi validate bằng schema
data = json.loads(request.data)
order = OrderSchema().load(data)   # vd. marshmallow / pydantic
```
```java
// Java: nếu buộc phải dùng ObjectInputStream thì đặt allowlist class (JEP 290)
ObjectInputFilter f = ObjectInputFilter.Config.createFilter("com.example.dto.*;!*");
ois.setObjectInputFilter(f);
```

### 3.5. Server-Side Request Forgery (CWE-918, nay thuộc A01:2025; API7:2023)

```python
# SAI: server fetch bất kỳ URL nào người dùng gửi
requests.get(request.args["url"])  # url = http://169.254.169.254/latest/meta-data/

# ĐÚNG (tối thiểu):
u = urlparse(request.args["url"])
if u.scheme != "https" or u.hostname not in ALLOWED_HOSTS:
    abort(400)
ip = ipaddress.ip_address(socket.gethostbyname(u.hostname))
if ip.is_private or ip.is_loopback or ip.is_link_local:
    abort(400)
requests.get(u.geturl(), allow_redirects=False, timeout=5)
# Lưu ý DNS rebinding: phải kết nối tới đúng IP đã kiểm tra. Ở tầng mạng, chặn egress
# tới metadata service; trên AWS bật IMDSv2.
```

### 3.6. IDOR / BOLA (CWE-639, CWE-862; A01:2025; API1:2023)

```python
# SAI: chỉ kiểm tra đã đăng nhập, không kiểm tra quyền sở hữu
@app.get("/invoices/<int:inv_id>")
@login_required
def get_invoice(inv_id):
    return Invoice.query.get_or_404(inv_id).to_json()   # đổi inv_id là xem hóa đơn người khác

# ĐÚNG: kiểm tra quyền trên từng object (object-level authorization)
@app.get("/invoices/<int:inv_id>")
@login_required
def get_invoice(inv_id):
    inv = Invoice.query.filter_by(id=inv_id, owner_id=current_user.id).first_or_404()
    return inv.to_json()
# ID khó đoán (UUID) chỉ là biện pháp bổ trợ, KHÔNG thay được bước kiểm tra quyền.
```

---

## 4. Memory safety

### 4.1. Số liệu "~70%" (đã xác minh, nhưng phải trích đúng phạm vi)

| Nguồn | Phát biểu chính xác | Link |
|---|---|---|
| **Microsoft MSRC**, blog "A proactive approach to more secure code", 16/07/2019 (Gavin Thomas) | "~70% of the vulnerabilities Microsoft assigns a CVE each year continue to be memory safety issues", tức 70% **số CVE Microsoft cấp mỗi năm**, không phải "70% lỗ hổng nghiêm trọng" | [msrc blog](https://www.microsoft.com/en-us/msrc/blog/2019/07/a-proactive-approach-to-more-secure-code) |
| **Chromium Project**, trang "Memory safety" | Khoảng 70% **lỗi bảo mật mức high/critical** là lỗi memory unsafety. Mẫu gồm 912 lỗi high/critical ảnh hưởng kênh Stable, tính từ 2015 | [chromium.org](https://www.chromium.org/Home/chromium-security/memory-safety/) |

### 4.2. Tài liệu chính phủ Mỹ về memory-safe languages (MSL)

| Tài liệu | Cơ quan | Ngày | Link |
|---|---|---|---|
| *Software Memory Safety* (Cybersecurity Information Sheet) | NSA | 10/11/2022 (v1.1 cập nhật 04/2023) | [PDF](https://media.defense.gov/2022/Nov/10/2003112742/-1/-1/0/CSI_SOFTWARE_MEMORY_SAFETY.PDF) · [NSA news](https://www.nsa.gov/Press-Room/News-Highlights/Article/Article/3215760/nsa-releases-guidance-on-how-to-protect-against-software-memory-safety-issues/) |
| *The Case for Memory Safe Roadmaps* | CISA, NSA, FBI cùng cơ quan an ninh mạng Úc, Canada, Anh, New Zealand | 06/12/2023 | [CISA](https://www.cisa.gov/resources-tools/resources/case-memory-safe-roadmaps) · [PDF](https://media.defense.gov/2023/Dec/06/2003352724/-1/-1/0/THE-CASE-FOR-MEMORY-SAFE-ROADMAPS-TLP-CLEAR.PDF) |
| *Memory Safe Languages: Reducing Vulnerabilities in Modern Software Development* (CSI) | NSA và CISA | 24/06/2025 | [CISA alert](https://www.cisa.gov/news-events/alerts/2025/06/24/new-guidance-released-reducing-memory-related-vulnerabilities) · [PDF](https://media.defense.gov/2025/Jun/23/2003742198/-1/-1/0/CSI_MEMORY_SAFE_LANGUAGES_REDUCING_VULNERABILITIES_IN_MODERN_SOFTWARE_DEVELOPMENT.PDF) |

Các tài liệu này liệt kê ví dụ MSL gồm C#, Go, Java, Python, Rust, Swift (bản NSA 2022 có thêm Ada; theo AdaCore, CSI 2025 cũng nêu Ada). Chúng **không** yêu cầu viết lại toàn bộ code cũ. Khuyến nghị là: viết code **mới** bằng MSL, ưu tiên chuyển các thành phần rủi ro cao (parser, network-facing), và với code C/C++ còn lại thì hardening bằng compiler flag, sanitizer, ASLR/DEP.

### 4.3. Số liệu Android và Rust (Google)

- **25/09/2024**, "Eliminating Memory Safety Vulnerabilities at the Source": tỷ lệ lỗ hổng memory safety trong Android giảm từ **76% (2019) xuống 24% (2024)**, "well below the 70% industry norm". Lý do chính là code **mới** được viết bằng ngôn ngữ memory-safe; lỗ hổng tập trung ở code mới, còn code cũ "già" đi thì ít lỗi dần. [Google Security Blog](https://security.googleblog.com/2024/09/eliminating-memory-safety-vulnerabilities-Android.html)
- **13/11/2025**, "Rust in Android: move fast and fix things" (Jeff Vander Stoep): năm 2025, lỗ hổng memory safety lần đầu **dưới 20%** tổng số lỗ hổng Android. Mật độ lỗ hổng memory safety của code Rust thấp hơn khoảng **1000 lần** so với C/C++ của Android. Thay đổi Rust tốn ít hơn khoảng 25% thời gian code review, và với thay đổi cỡ vừa/lớn thì tỷ lệ rollback thấp hơn khoảng 4 lần so với C++. [blog.google](https://blog.google/security/rust-in-android-move-fast-fix-things/)

### 4.4. Biện pháp cho code C/C++ hiện có

- Compiler hardening: `-fstack-protector-strong`, `-D_FORTIFY_SOURCE`, PIE/RELRO, CFI.
- Sanitizer khi test/fuzz: ASan, UBSan, MSan, TSan.
- Thay API nguy hiểm (`strcpy`, `sprintf`, `gets`) bằng API có giới hạn độ dài; với C++ thì dùng smart pointer, `std::span`.
- Áp dụng SEI CERT C/C++ và các check memory của SAST (CodeQL, clang-tidy).

---

## 5. Secret management, pre-commit hook, code review

### 5.1. Secret trong code

- **Nguyên tắc**: không bao giờ hard-code mật khẩu, API key, private key hay token. Secret được nạp lúc runtime từ secret manager (HashiCorp Vault, AWS Secrets Manager, GCP Secret Manager, Azure Key Vault) hoặc dùng workload identity / OIDC để loại bỏ secret tĩnh.
- File `.env` phải nằm trong `.gitignore`; cung cấp `.env.example` không chứa giá trị thật.
- **Khi lộ secret**: xóa khỏi lịch sử git là *chưa đủ*. Phải **thu hồi và cấp lại (rotate) ngay**, vì secret có thể đã bị clone hoặc thu thập tự động.
- Công cụ quét: **gitleaks**, **TruffleHog** (có xác minh secret còn hiệu lực), GitHub Secret Scanning và Push Protection; SonarQube Community Build/IDE chỉ phát hiện các loại secret phổ biến ([Sonar](https://community.sonarsource.com/t/updates-to-sonar-s-community-functionality/130732)).

### 5.2. Pre-commit hook (ví dụ với framework `pre-commit`)

```yaml
# .pre-commit-config.yaml (ví dụ; nên pin bằng commit SHA hoặc tag đã kiểm tra)
repos:
  - repo: https://github.com/gitleaks/gitleaks
    rev: v8.30.1
    hooks:
      - id: gitleaks
  - repo: https://github.com/semgrep/pre-commit
    rev: v1.190.0
    hooks:
      - id: semgrep
        args: ["--config", "p/owasp-top-ten", "--error"]
```
Hook ở client có thể bị bỏ qua bằng `git commit --no-verify`. Vì vậy **phải lặp lại cùng kiểm tra trong CI** (server-side) và bật push protection.

### 5.3. Checklist security code review (rút gọn)

| Nhóm | Câu hỏi kiểm tra |
|---|---|
| Input / Output | Mọi đầu vào từ ngoài (HTTP, file, message queue, env) có được validate theo allowlist không? Output có được encode theo ngữ cảnh (HTML, JS, URL, SQL, shell) không? |
| AuthN / AuthZ | Endpoint mới có yêu cầu xác thực không? Có kiểm tra quyền **trên từng object** (chống IDOR) và từng function không? Quyết định quyền có được thực hiện ở server không? |
| Dữ liệu nhạy cảm | Có log mật khẩu, token, PII không? Có dùng mật mã chuẩn (AES-GCM, Argon2/bcrypt) thay vì tự viết không? |
| Xử lý lỗi | Có fail-closed không (A10:2025)? Thông báo lỗi có lộ stack trace không? |
| Dependency | Thư viện mới có cần thiết không, có được duy trì không, đã pin phiên bản và cập nhật lockfile chưa? |
| Secret / cấu hình | Có secret, URL nội bộ, cờ debug nào bị commit không? |
| Concurrency / memory | (C/C++) Có kiểm tra biên, ownership, race condition không? |
| Test | Đã có security unit/regression test cho lỗi vừa sửa chưa? |

Tham khảo: [OWASP Code Review Guide](https://owasp.org/www-project-code-review-guide/), [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/).

### 5.4. Dependency hygiene khi lập trình

Pin phiên bản và commit lockfile; kiểm tra nguồn gốc gói (typosquatting, dependency confusion); trong CI, pin GitHub Action bằng **commit SHA** thay vì tag. Sự cố Trivy tháng 3/2026 bên dưới là ví dụ thực tế cho việc này. Các nội dung này gắn với A03:2025 Software Supply Chain Failures.

---

## 6. Rủi ro của AI coding assistant

| Nghiên cứu | Venue | Thiết kế | Kết quả chính |
|---|---|---|---|
| **Pearce, Ahmad, Tan, Dolan-Gavitt, Karri**, *Asleep at the Keyboard? Assessing the Security of GitHub Copilot's Code Contributions* | **IEEE S&P 2022** (đã xác minh) | 89 kịch bản gắn với các CWE nguy hiểm, sinh 1.689 chương trình bằng Copilot | Khoảng **40%** chương trình có lỗ hổng. [arXiv 2108.09293](https://arxiv.org/abs/2108.09293) |
| **Perry, Srivastava, Kumar, Boneh**, *Do Users Write More Insecure Code with AI Assistants?* | **ACM CCS 2023**, tr. 2785–2799 (đã xác minh) | User study quy mô lớn; trợ lý dựa trên `codex-davinci-002` | Nhóm có trợ lý AI viết code **kém an toàn hơn đáng kể** nhưng lại **tin rằng code của mình an toàn hơn**. Người ít tin AI và chủ động chỉnh prompt thì tạo ít lỗ hổng hơn. [arXiv 2211.03622](https://arxiv.org/abs/2211.03622) |

Hệ quả cho SSDLC:
- Code do AI sinh phải qua **cùng pipeline** (review, SAST, SCA, test) như code người viết. Không được miễn kiểm tra.
- Kiểm tra gói được AI gợi ý có tồn tại thật không (rủi ro "package hallucination", hay *slopsquatting*).
- Không dán secret hay code bí mật vào công cụ AI ngoài chính sách công ty.
- Với AI agent có quyền chạy lệnh hoặc sửa repo: áp dụng least privilege, sandbox, yêu cầu người duyệt PR.

---

## 7. Các kỹ thuật kiểm thử bảo mật

### 7.1. SAST – Static Application Security Testing
- **Cách làm**: phân tích mã nguồn/bytecode mà không chạy chương trình, dùng pattern matching, data-flow/taint analysis (source → sink), symbolic execution.
- **Ưu**: chạy sớm (ngay trong IDE/PR), chỉ ra đúng dòng code, bao phủ cả nhánh code ít khi chạy.
- **Nhược**: **false positive cao** do không biết ngữ cảnh runtime. **False negative** với lỗi logic nghiệp vụ, lỗi cấu hình, lỗi đi qua framework/reflection mà engine không mô hình hóa được. Cần cấu hình riêng cho từng ngôn ngữ.
- **Khi nào dùng**: mọi PR, chặn merge với các rule có độ tin cậy cao; full scan định kỳ.

### 7.2. DAST – Dynamic Application Security Testing
- **Cách làm**: kiểm thử hộp đen trên ứng dụng đang chạy, gồm crawl/spider rồi gửi payload tấn công và phân tích phản hồi.
- **Ưu**: độc lập ngôn ngữ, phát hiện lỗi cấu hình/runtime (header, TLS, session), ít false positive hơn SAST với các lỗi có thể xác nhận bằng phản hồi.
- **Nhược**: chạy muộn (cần môi trường staging), không chỉ ra dòng code, độ phủ phụ thuộc khả năng crawl (SPA, API, chức năng cần đăng nhập). Dễ bỏ sót lỗi cần chuỗi nhiều bước.
- **Khi nào dùng**: baseline scan trong CI trên môi trường ephemeral; full/active scan trên staging trước release.

### 7.3. IAST – Interactive Application Security Testing
- **Cách làm**: agent cài vào runtime (JVM, .NET, Node...) theo dõi luồng dữ liệu thật trong khi chạy test chức năng hoặc DAST.
- **Ưu**: kết hợp ngữ cảnh của SAST (dòng code) với bằng chứng runtime của DAST, nên false positive thấp.
- **Nhược**: phụ thuộc ngôn ngữ/runtime, có overhead hiệu năng, độ phủ chỉ bằng độ phủ của bộ test. Gần như chỉ có sản phẩm thương mại (Contrast, Seeker...).

### 7.4. RASP – Runtime Application Self-Protection
- **Không phải kỹ thuật kiểm thử** mà là **cơ chế bảo vệ lúc vận hành**: agent trong ứng dụng phát hiện và **chặn** tấn công (ví dụ query SQL bị thay đổi cấu trúc) ở production.
- **Ưu**: có ngữ cảnh ứng dụng, chính xác hơn WAF. **Nhược**: overhead, rủi ro ảnh hưởng ổn định, vendor lock-in. Là lớp phòng thủ chiều sâu, không thay thế việc sửa lỗi.

### 7.5. SCA – Software Composition Analysis
- **Cách làm**: phân tích manifest/lockfile/binary/container image để liệt kê dependency (SBOM), đối chiếu với CSDL lỗ hổng (NVD, GitHub Advisory, OSV), kiểm tra license.
- **Ưu**: tự động, nhanh, bao phủ phần lớn codebase hiện đại (phần lớn code là thư viện bên thứ ba).
- **Nhược**: **chỉ phát hiện lỗi đã biết** (có CVE/advisory). Nhiều cảnh báo "không thể khai thác" vì hàm lỗi không được gọi; reachability analysis giúp giảm nhiễu. Chất lượng phụ thuộc CSDL; ví dụ Dependency-Check cần NVD API key.
- **Khi nào dùng**: mọi build; theo dõi liên tục sau release vì CVE mới xuất hiện cả khi code không đổi.

### 7.6. Fuzzing
- **Mutation-based, coverage-guided** (AFL++, libFuzzer, honggfuzz): đột biến input, giữ lại input làm tăng code coverage. Rất mạnh với parser và thư viện C/C++ khi chạy kèm sanitizer.
- **Generation/grammar-based** (ví dụ Grammarinator, Domato, các fuzzer theo grammar/protobuf như libprotobuf-mutator): sinh input hợp lệ về cú pháp để đi sâu qua bước parse. Phù hợp cho compiler, JS engine, giao thức.
- **LLM-based** (TitanFuzz, Fuzz4All): dùng LLM sinh chương trình/input. Xem mục 10.
- **Dịch vụ**:
  - **OSS-Fuzz** (Google, từ 2016): fuzzing liên tục miễn phí cho dự án mã nguồn mở quan trọng. *Tính đến tháng 5/2025, OSS-Fuzz đã giúp tìm và sửa **hơn 13.000 lỗ hổng và 50.000 lỗi** trên khoảng **1.000 dự án*** ([README OSS-Fuzz](https://github.com/google/oss-fuzz)). Từ 2023–2024, OSS-Fuzz dùng LLM để tự sinh fuzz target; Google công bố 26 lỗ hổng mới tìm bằng cách này, trong đó có CVE-2024-9143 của OpenSSL ([Google Security Blog, 20/11/2024](https://security.googleblog.com/2024/11/leveling-up-fuzzing-finding-more.html)).
  - **ClusterFuzzLite**: bản rút gọn của ClusterFuzz chạy trong CI (GitHub Actions...), fuzz từng pull request, có batch fuzzing và coverage report. Hỗ trợ C, C++, Java/JVM, Go, Python, Rust, Swift ([ClusterFuzzLite](https://google.github.io/clusterfuzzlite/)).
- **Nhược**: cần viết harness, tốn CPU, khó với logic nghiệp vụ/web. Cần đánh giá đúng phương pháp (xem SoK S&P 2024).

Ví dụ harness libFuzzer tối thiểu:
```c
#include <stdint.h>
#include <stddef.h>
int parse_image(const uint8_t *buf, size_t len);   // hàm cần test
int LLVMFuzzerTestOneInput(const uint8_t *data, size_t size) {
    parse_image(data, size);
    return 0;
}
// clang -g -O1 -fsanitize=fuzzer,address harness.c image.c -o fuzz && ./fuzz corpus/
```

### 7.7. Penetration testing
- **PTES (Penetration Testing Execution Standard)** gồm 7 phần: Pre-engagement Interactions → Intelligence Gathering → Threat Modeling → Vulnerability Analysis → Exploitation → Post Exploitation → Reporting ([pentest-standard.readthedocs.io](https://pentest-standard.readthedocs.io/)). Lưu ý PTES ít được cập nhật trong nhiều năm **(chưa xác minh)**; trang IBM về phương pháp pentest chỉ ghi ISSAF là "no longer maintained", không nói vậy về PTES ([IBM](https://www.ibm.com/think/insights/pen-testing-methodology)).
- **OWASP WSTG (Web Security Testing Guide)**: bản **stable là v4.2 (03/12/2020)**; **v5.0 đang phát triển** ([WSTG](https://owasp.org/www-project-web-security-testing-guide/), [GitHub](https://github.com/OWASP/wstg)). Mỗi test case có ID dạng `WSTG-<category>-<nn>`, ví dụ `WSTG-INPV-05` (SQL Injection).
- Khác: OSSTMM, NIST SP 800-115, OWASP MASTG (mobile). Đo mức đạt yêu cầu theo OWASP ASVS.
- **Ưu**: tìm được lỗi logic nghiệp vụ và chuỗi khai thác mà công cụ tự động bỏ sót. **Nhược**: đắt, chỉ chụp tại một thời điểm, phụ thuộc kỹ năng người làm.

### 7.8. Security unit test và regression test
- Viết test cho **abuse case** sinh ra từ threat model, ví dụ: user A không đọc được hóa đơn của user B; input `../` bị từ chối; token hết hạn bị từ chối.
- **Mỗi lỗ hổng đã sửa phải có một regression test** để lỗi không quay lại.
- Có thể dùng DAST/ZAP qua API trong test tích hợp, hoặc property-based testing (Hypothesis, jqwik) cho validator.

```python
def test_idor_invoice(client, user_a, user_b):
    inv = create_invoice(owner=user_b)
    client.login(user_a)
    assert client.get(f"/invoices/{inv.id}").status_code == 404   # không lộ sự tồn tại

def test_path_traversal_rejected(client):
    assert client.get("/files?name=../../etc/passwd").status_code == 400
```

---

## 8. Bảng so sánh tổng hợp

| Tiêu chí | SAST | DAST | IAST | RASP | SCA | Fuzzing | Pentest |
|---|---|---|---|---|---|---|---|
| Loại | White-box, tĩnh | Black-box, động | Grey-box, động | Bảo vệ runtime | Phân tích thành phần | Động, tự động | Thủ công + công cụ |
| Cần mã nguồn? | Có | Không | Không (cần agent) | Không (cần agent) | Manifest/binary | Thường có (harness) | Tùy (black/grey/white) |
| Cần app chạy? | Không | Có | Có | Có (production) | Không | Có | Có |
| Thời điểm SDLC | Code, PR | Test, staging | Test/QA | Vận hành | Code → vận hành | Code, test, liên tục | Trước release, định kỳ |
| False positive | **Cao** | Thấp–trung bình | Thấp | Thấp (có thể chặn nhầm) | Trung bình (lỗi không reachable) | **Rất thấp** (crash là bằng chứng) | Thấp |
| False negative | Lỗi logic, cấu hình, runtime | Code không crawl tới, lỗi cần nhiều bước | Code không được test chạy qua | Kiểu tấn công chưa mô hình hóa | Zero-day, code tự viết | Nhánh khó đạt, lỗi không gây crash | Phụ thuộc phạm vi, thời gian |
| Chỉ ra dòng code | Có | Không | Có | Có (stack) | Có (gói/phiên bản) | Có (stack trace) | Thường không |
| Lớp lỗi mạnh | Injection, taint, API nguy hiểm | Cấu hình, header, injection phản hồi | Injection, taint thực tế | Injection lúc runtime | CVE thư viện, license | Memory corruption, parser, DoS | Logic nghiệp vụ, authZ, chuỗi khai thác |
| Chi phí | Thấp–trung bình | Trung bình | Cao (thương mại) | Cao | Thấp | Trung bình (CPU, harness) | Cao |
| OSS tiêu biểu | Semgrep CE/Opengrep, CodeQL*, SonarQube Community Build, Bandit, gosec | ZAP, Nuclei | (hầu như không) | (hầu như không) | Trivy, Grype + Syft, OWASP Dependency-Check, OSV-Scanner | AFL++, libFuzzer, honggfuzz, OSS-Fuzz, ClusterFuzzLite | Metasploit, ZAP, sqlmap, Nmap |

\* CodeQL miễn phí cho repo public/OSS và nghiên cứu học thuật; dùng cho repo private thương mại cần license GitHub Code Security/Advanced Security ([GitHub Docs](https://docs.github.com/en/code-security/codeql-cli/getting-started-with-the-codeql-cli/about-the-codeql-cli), [LICENSE](https://github.com/github/codeql-cli-binaries/blob/main/LICENSE.md)).

**Kết luận thực hành**: không kỹ thuật nào đủ một mình. SAST + SCA + secret scanning chạy ở mọi PR; DAST và fuzzing chạy liên tục hoặc nightly; IAST nếu có ngân sách; pentest trước các release lớn; regression test cho mọi lỗi đã sửa.

---

## 9. Công cụ open-source tiêu biểu và trạng thái (12/2026)

Phiên bản lấy từ GitHub Releases API ngày 23/12/2026.

| Công cụ | Loại | Chủ quản / License | Bản mới nhất | Ghi chú trạng thái |
|---|---|---|---|---|
| **Semgrep CE** | SAST | Semgrep Inc.; engine LGPL-2.1 | v1.190.0 (17/12/2026) | 12/2024: bản OSS đổi tên thành *Semgrep Community Edition*; rule do Semgrep duy trì chuyển sang *Semgrep Rules License v1.0* (hạn chế dùng trong SaaS/sản phẩm cạnh tranh) ([InfoQ](https://www.infoq.com/news/2025/02/semgrep-forked-opengrep)) |
| **Opengrep** | SAST | Consortium (Aikido, Endor Labs, Jit, Orca...) | v2.2.0 (16/12/2026) | Fork của Semgrep CE, ra mắt 23/01/2025 ([The New Stack](https://thenewstack.io/opengrep-launches-as-free-fork-after-semgrep-license-shift/)) |
| **CodeQL** | SAST (truy vấn trên CSDL code) | GitHub | CLI v2.27.7 (14/12/2026) | Miễn phí cho OSS/nghiên cứu; private repo cần license |
| **SonarQube Community Build** | SAST + chất lượng code | SonarSource; LGPLv3, analyzer theo SSALv1 | Phát hành hằng tháng | 29/10/2024 đổi tên: SonarQube thành *SonarQube Server*, SonarCloud thành *SonarQube Cloud*, **SonarLint thành *SonarQube for IDE***, Community Edition thành *Community Build* ([Sonar](https://community.sonarsource.com/t/we-re-putting-the-sonarqube-brand-at-the-center-of-our-offering/129380)) |
| **ZAP** (Zed Attack Proxy) | DAST | **Checkmarx** ("ZAP by Checkmarx"), Apache-2.0 | v2.17.1 (29/11/2026) | Rời OWASP và gia nhập Software Security Project (Linux Foundation) năm 2023; từ **24/09/2024** gia nhập **Checkmarx**, công ty thuê cả 3 project lead. Vẫn là mã nguồn mở, cộng đồng phát triển. **Tên "OWASP ZAP" đã lỗi thời** ([ZAP blog](https://www.zaproxy.org/blog/2024-09-24-zap-has-joined-forces-with-checkmarx/), [ZAP Ownership](https://www.zaproxy.org/docs/zap-ownership/)) |
| **Trivy** | SCA, container/IaC/secret scanning | Aqua Security, Apache-2.0 | v0.77.0 (01/12/2026) | **Sự cố supply chain 19–20/03/2026**: kẻ tấn công (được gán tạm cho nhóm "TeamPCP"; Aqua lưu ý đây có thể là false flag) force-push 76/77 tag của `aquasecurity/trivy-action` và toàn bộ 7 tag của `setup-trivy` sang commit chứa mã đánh cắp secret CI. Có phát hành độc hại **Trivy v0.69.4** và image Docker Hub bị ảnh hưởng (CVE-2026-33634, GHSA-69fq-xp46-6x23). Bài học: pin Action bằng SHA ([Aqua](https://www.aquasec.com/blog/trivy-supply-chain-attack-what-you-need-to-know/), [Advisory](https://github.com/aquasecurity/trivy/security/advisories/GHSA-69fq-xp46-6x23)) |
| **Grype** (+ Syft cho SBOM) | SCA | Anchore, Apache-2.0 | v0.124.0 (17/12/2026) | Hoạt động tích cực |
| **OWASP Dependency-Check** | SCA | OWASP (Jeremy Long) | v13.1.0 (13/12/2026) | Repo cũ `jeremylong/DependencyCheck` **đã archive**; repo hiện tại là [`dependency-check/DependencyCheck`](https://github.com/dependency-check/DependencyCheck). Nên dùng NVD API key để cập nhật dữ liệu ổn định |
| **AFL++** | Fuzzer coverage-guided | Cộng đồng AFLplusplus, Apache-2.0 | v5.03c (02/09/2026) | Kế thừa AFL của Google; hỗ trợ QEMU/Frida/Unicorn mode cho binary không có source |
| **libFuzzer** | Fuzzer in-process | LLVM project | theo bản LLVM | Theo trang LLVM, các tác giả gốc đã dừng phát triển tích cực và chuyển sang Centipede. libFuzzer vẫn được sửa các lỗi quan trọng nhưng không có tính năng lớn mới. Vẫn dùng tốt (OSS-Fuzz hỗ trợ) ([LLVM libFuzzer](https://llvm.org/docs/LibFuzzer.html)) |
| **gitleaks / TruffleHog** | Secret scanning | Cộng đồng / Truffle Security | v8.30.1 / v3.101.0 | Dùng ở pre-commit và CI |

---

## 10. Liên hệ nghiên cứu

| Công trình | Venue (đã xác minh) | Nội dung chính | Ý nghĩa với SSDLC |
|---|---|---|---|
| **Schloegel et al.**, *SoK: Prudent Evaluation Practices for Fuzzing* | **IEEE S&P 2024** (DOI 10.1109/SP54263.2024.00137) | Khảo sát **150 bài fuzzing** (2018–2023) ở các venue A*; phát hiện việc thường xuyên bỏ qua hướng dẫn về kiểm định thống kê và lỗi hệ thống; thử tái lập kết quả của 8 bài; đưa ra guideline mới ([arXiv 2405.10220](https://arxiv.org/abs/2405.10220), [guidelines](https://github.com/fuzz-evaluator/guidelines)) | Khi chọn fuzzer, đừng tin các tuyên bố "tìm nhiều lỗi hơn" nếu đánh giá thiếu lặp lại hoặc thiếu kiểm định thống kê |
| **Ami, Moran, Poshyvanyk, Nadkarni**, *"False negative – that one is going to kill you": Understanding Industry Perspectives of Static Analysis based Security Testing* | **IEEE S&P 2024** | Phỏng vấn sâu **20 người làm thực tế** về giả định của họ với SAST; nhiều người chấp nhận false positive để tránh false negative, và tin rằng review thủ công sẽ bù cho phần SAST bỏ sót ([arXiv 2307.16325](https://arxiv.org/abs/2307.16325)) | Cần đo và công khai false negative của công cụ; không nên chỉ tối ưu để giảm cảnh báo nhiễu |
| **Deng et al.**, *Large Language Models Are Zero-Shot Fuzzers* (**TitanFuzz**) | **ISSTA 2023** | Dùng LLM sinh chương trình gọi API của thư viện deep learning (PyTorch, TensorFlow); tìm **65 lỗi**; bản arXiv ghi **41 lỗi đã xác nhận là mới**, còn abstract bản ISSTA/artifact ghi 44 ([arXiv 2212.14834](https://arxiv.org/abs/2212.14834)) | LLM có thể thay grammar viết tay cho input có cấu trúc phức tạp |
| **Xia et al.**, *Fuzz4All: Universal Fuzzing with Large Language Models* | **ICSE 2024** | Autoprompting và vòng fuzzing dùng LLM, áp dụng cho nhiều ngôn ngữ đầu vào; **98 lỗi** trong GCC, Clang, Z3, CVC5, OpenJDK, Qiskit, **64 lỗi được xác nhận là mới** ([arXiv 2308.04748](https://arxiv.org/abs/2308.04748)) | Fuzzing "đa năng" cho compiler/solver không cần viết fuzzer riêng |
| **Ding et al.**, *Vulnerability Detection with Code Language Models: How Far Are We?* (**PrimeVul**) | **ICSE 2025** | Dataset PrimeVul: **6.968 hàm có lỗ hổng, 228.800 hàm lành, 140 CWE**, nhãn chính xác hơn các dataset cũ. Một code LM 7B đạt **F1 68,26% trên BigVul nhưng chỉ 3,09% trên PrimeVul**; GPT-3.5/GPT-4 trong thiết lập nghiêm ngặt nhất cho kết quả gần như đoán ngẫu nhiên ([arXiv 2403.18624](https://arxiv.org/abs/2403.18624)) | Kết quả "phát hiện lỗ hổng bằng AI" trên benchmark cũ bị thổi phồng do nhãn nhiễu và rò rỉ dữ liệu. Hiện chưa thể thay SAST hoặc review bằng LLM |
| Pearce et al. (S&P 2022), Perry et al. (CCS 2023) | Xem mục 6 | | |
| Google OSS-Fuzz AI | Blog 11/2024 | LLM sinh fuzz target, tìm 26 lỗ hổng mới (có CVE-2024-9143 OpenSSL) | Áp dụng LLM ở quy mô công nghiệp, nhắm vào mức độ phủ harness |

Hướng mở cho đề tài cao học: (1) kết hợp SAST với LLM để lọc false positive; (2) LLM sinh fuzz harness, đánh giá theo guideline của SoK 2024; (3) benchmark phát hiện lỗ hổng có nhãn sạch theo kiểu PrimeVul cho ngôn ngữ khác C/C++; (4) đánh giá bảo mật của code do AI agent sinh.

---

## 11. Gợi ý pipeline áp dụng

```
IDE       : SonarQube for IDE / Semgrep LSP, gợi ý secure coding
pre-commit: gitleaks + Semgrep (rule nhanh)
PR / CI   : SAST (CodeQL hoặc Semgrep/Opengrep) · SCA (Trivy/Grype/Dependency-Check, SBOM bằng Syft)
            · secret scan · unit + security regression test · ClusterFuzzLite (code C/C++/Rust/Go)
            · pin mọi third-party Action bằng commit SHA
Nightly   : ZAP full scan trên staging · fuzzing dài · DAST API (OpenAPI)
Release   : pentest theo WSTG/PTES (release lớn) · kiểm tra không còn lỗi vượt bug bar
Vận hành  : SCA liên tục trên SBOM (CVE mới) · RASP/WAF (tùy chọn)
```

Quality gate gợi ý: chặn merge nếu có finding SAST mức High với độ tin cậy cao, secret mới, hoặc dependency có CVE Critical/KEV mà đã có bản vá; các mức thấp hơn đưa vào backlog có SLA.

---

## 12. Nguồn tham khảo

**Danh mục rủi ro và chuẩn**
1. OWASP Top 10:2025. https://top10.owasp.org/2025/
2. OWASP Top 10:2025 – Introduction (what's new). https://top10.owasp.org/2025/0x00_2025-Introduction/
3. The Register, "OWASP Top 10: Broken access control still tops app security list", 11/11/2025. https://www.theregister.com/2025/11/11/new_owasp_top_ten_broken/
4. OWASP API Security Top 10 2023. https://api-security.owasp.org/editions/2023/en/0x11-t10
5. MITRE, 2026 CWE Top 25. https://cwe.mitre.org/top25/archive/2026/2026_cwe_top25.html · Methodology: https://cwe.mitre.org/top25/archive/2026/2026_methodology.html
6. OWASP Top 10 Proactive Controls 2024. https://top10proactive.owasp.org/
7. OWASP Secure Coding Practices QRG (archived). https://owasp.org/www-project-secure-coding-practices-quick-reference-guide/ · OWASP Developer Guide: https://owasp.org/www-project-developer-guide/
8. SEI CERT Coding Standards. https://wiki.sei.cmu.edu/confluence/display/seccode
9. OWASP Cheat Sheet Series. https://cheatsheetseries.owasp.org/ · OWASP Code Review Guide: https://owasp.org/www-project-code-review-guide/

**Memory safety**
10. MSRC, "A proactive approach to more secure code", 16/07/2019. https://www.microsoft.com/en-us/msrc/blog/2019/07/a-proactive-approach-to-more-secure-code
11. Chromium, Memory safety. https://www.chromium.org/Home/chromium-security/memory-safety/
12. NSA, Software Memory Safety CSI, 10/11/2022. https://media.defense.gov/2022/Nov/10/2003112742/-1/-1/0/CSI_SOFTWARE_MEMORY_SAFETY.PDF
13. CISA et al., The Case for Memory Safe Roadmaps, 06/12/2023. https://www.cisa.gov/resources-tools/resources/case-memory-safe-roadmaps
14. NSA & CISA, Memory Safe Languages: Reducing Vulnerabilities in Modern Software Development, 24/06/2025. https://www.cisa.gov/news-events/alerts/2025/06/24/new-guidance-released-reducing-memory-related-vulnerabilities
15. Google Security Blog, "Eliminating Memory Safety Vulnerabilities at the Source", 25/09/2024. https://security.googleblog.com/2024/09/eliminating-memory-safety-vulnerabilities-Android.html
16. Google, "Rust in Android: move fast and fix things", 13/11/2025. https://blog.google/security/rust-in-android-move-fast-fix-things/

**Kiểm thử và công cụ**
17. OSS-Fuzz README. https://github.com/google/oss-fuzz
18. Google Security Blog, "Leveling Up Fuzzing: Finding more vulnerabilities with AI", 20/11/2024. https://security.googleblog.com/2024/11/leveling-up-fuzzing-finding-more.html
19. ClusterFuzzLite. https://google.github.io/clusterfuzzlite/
20. PTES. https://pentest-standard.readthedocs.io/
21. OWASP WSTG. https://owasp.org/www-project-web-security-testing-guide/ · https://github.com/OWASP/wstg
22. ZAP has joined forces with Checkmarx, 24/09/2024. https://www.zaproxy.org/blog/2024-09-24-zap-has-joined-forces-with-checkmarx/ · ZAP Ownership: https://www.zaproxy.org/docs/zap-ownership/
23. Aqua Security, Trivy supply chain attack. https://www.aquasec.com/blog/trivy-supply-chain-attack-what-you-need-to-know/ · GHSA-69fq-xp46-6x23: https://github.com/aquasecurity/trivy/security/advisories/GHSA-69fq-xp46-6x23
24. Semgrep/Opengrep: https://www.infoq.com/news/2025/02/semgrep-forked-opengrep · https://thenewstack.io/opengrep-launches-as-free-fork-after-semgrep-license-shift/
25. Sonar rebrand, 29/10/2024. https://community.sonarsource.com/t/we-re-putting-the-sonarqube-brand-at-the-center-of-our-offering/129380
26. CodeQL CLI. https://docs.github.com/en/code-security/codeql-cli/getting-started-with-the-codeql-cli/about-the-codeql-cli
27. OWASP Dependency-Check. https://github.com/dependency-check/DependencyCheck
28. AFL++. https://github.com/AFLplusplus/AFLplusplus · libFuzzer: https://llvm.org/docs/LibFuzzer.html

**Bài báo**
29. Pearce et al., Asleep at the Keyboard?, IEEE S&P 2022. https://arxiv.org/abs/2108.09293
30. Perry et al., Do Users Write More Insecure Code with AI Assistants?, ACM CCS 2023. https://arxiv.org/abs/2211.03622
31. Schloegel et al., SoK: Prudent Evaluation Practices for Fuzzing, IEEE S&P 2024. https://arxiv.org/abs/2405.10220
32. Ami et al., "False negative – that one is going to kill you", IEEE S&P 2024. https://arxiv.org/abs/2307.16325
33. Deng et al., TitanFuzz, ISSTA 2023. https://arxiv.org/abs/2212.14834
34. Xia et al., Fuzz4All, ICSE 2024. https://arxiv.org/abs/2308.04748
35. Ding et al., Vulnerability Detection with Code Language Models: How Far Are We? (PrimeVul), ICSE 2025. https://arxiv.org/abs/2403.18624

---

## Ghi chú kiểm định

- Ngày kiểm định: 23/12/2026 (kiểm định độc lập, đối chiếu nguồn chính thức: owasp.org, cwe.mitre.org, MSRC, chromium.org, Google blog, zaproxy.org, GitHub Releases API, GitHub advisory, arXiv, llvm.org, Sonar community).
- Số khẳng định đã kiểm: khoảng 50 (OWASP Top 10:2025 và API Top 10 2023, CWE Top 25 2026 top 10 cùng số liệu methodology, số liệu memory safety MSRC/Chromium/Android, các tài liệu NSA/CISA, phiên bản 11 công cụ, license/chủ quản, sự cố Trivy, OSS-Fuzz, venue và số liệu 7 bài báo, các ví dụ code).
- Số lỗi đã sửa: 5 (gồm cả việc ghi rõ trong bảng công cụ rằng gán sự cố Trivy cho TeamPCP chỉ là tạm thời). (1) TitanFuzz: số lỗi mới là 41 theo arXiv nhưng 44 theo abstract bản ISSTA/artifact, nay ghi cả hai. (2) PTES: nguồn IBM chỉ nói ISSAF không còn được duy trì, không nói về PTES, nên đã sửa và đánh dấu chưa xác minh. (3) Ví dụ IDOR "ĐÚNG" thiếu decorator route/`@login_required`, đã bổ sung. (4) Bổ sung ghi chú Ada cũng có trong CSI 2025.
- Còn nghi ngờ: việc gán sự cố Trivy cho "TeamPCP" chỉ là giả thuyết (Aqua cho biết có thể là false flag; advisory không nêu tên).
