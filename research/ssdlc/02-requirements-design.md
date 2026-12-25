# SSDLC – Giai đoạn Yêu cầu & Thiết kế (Security Requirements, Threat Modeling, Secure Architecture)

> Môn: An toàn ứng dụng và hệ thống – NT2201 (Cao học UIT)
> Tài liệu tổng quan: [../ssdlc-theory.md](../ssdlc-theory.md) (mục 1.3, 2.1, 2.2, 8)
> Cập nhật: 23/12/2026. Các con số, phiên bản và ngày tháng đã được đối chiếu với nguồn chính thức (link ngay tại mục). Điều gì chưa đối chiếu được với nguồn gốc thì ghi **(chưa xác minh)**.

---

## Mục lục

1. [Vì sao bảo mật phải bắt đầu từ yêu cầu và thiết kế](#1-vì-sao-bảo-mật-phải-bắt-đầu-từ-yêu-cầu-và-thiết-kế)
2. [Security Requirements Engineering](#2-security-requirements-engineering)
3. [OWASP ASVS 5.0 và OWASP MASVS v2](#3-owasp-asvs-50-và-owasp-masvs-v2)
4. [Threat Modeling](#4-threat-modeling)
5. [Ví dụ threat model hoàn chỉnh: Web app có đăng nhập và thanh toán](#5-ví-dụ-threat-model-hoàn-chỉnh-web-app-có-đăng-nhập-và-thanh-toán)
6. [Secure design principles và security design patterns](#6-secure-design-principles-và-security-design-patterns)
7. [Công cụ threat modeling: trạng thái hiện tại](#7-công-cụ-threat-modeling-trạng-thái-hiện-tại)
8. [Lựa chọn mật mã ở giai đoạn thiết kế](#8-lựa-chọn-mật-mã-ở-giai-đoạn-thiết-kế)
9. [Checklist đầu ra của giai đoạn Yêu cầu & Thiết kế](#9-checklist-đầu-ra-của-giai-đoạn-yêu-cầu--thiết-kế)
10. [Nguồn tham khảo](#10-nguồn-tham-khảo)

---

## 1. Vì sao bảo mật phải bắt đầu từ yêu cầu và thiết kế

OWASP Top 10:2025 phân biệt hai loại lỗi ([A06:2025 Insecure Design](https://top10.owasp.org/2025/A06_2025-Insecure_Design/)):

- **Design flaw** (lỗi thiết kế): thiếu control hoặc control không hiệu quả. Lỗi phát sinh lúc thiết kế và phải sửa ở mức thiết kế.
- **Implementation defect** (lỗi hiện thực): code sai trên một thiết kế đúng. Sửa bằng cách sửa code.

OWASP nhấn mạnh: thiết kế an toàn vẫn có thể có bug hiện thực, nhưng **một thiết kế thiếu sót không thể được cứu bằng code hoàn hảo**, vì control cần thiết chưa bao giờ được thiết kế ra. Vì vậy hai giai đoạn đầu của SSDLC phải trả lời được:

| Câu hỏi | Hoạt động | Đầu ra |
|---|---|---|
| Bảo vệ cái gì, ở mức nào? | Phân loại dữ liệu, xác định asset, yêu cầu tuân thủ | Data classification, danh sách asset |
| Hệ thống phải làm gì để an toàn? | Security requirements, abuse/misuse case, chọn level ASVS/MASVS | Security requirements có ID, truy vết được |
| Điều gì có thể sai? | Threat modeling (STRIDE, LINDDUN, PASTA, attack tree...) | Threat model, danh sách threat và mitigation |
| Kiến trúc chống chịu thế nào? | Secure design principles, design patterns, chọn mật mã | Security architecture, quyết định thiết kế (ADR) |
| Lỗi nào chặn phát hành? | Security bug bar | Bug bar đã được duyệt |

---

## 2. Security Requirements Engineering

### 2.1. Phân loại security requirements

| Loại | Mô tả | Ví dụ |
|---|---|---|
| **Functional security requirements** (yêu cầu chức năng bảo mật) | Tính năng bảo mật hệ thống phải có, kiểm thử được bằng test chức năng | Đăng nhập có MFA; khóa phiên sau thời gian không hoạt động; người dùng chỉ xem được đơn hàng của mình |
| **Non-functional / quality requirements** (thuộc tính bảo mật) | Ràng buộc chất lượng: độ mạnh, hiệu năng của control, khả năng chịu tải | Mọi kết nối dùng TLS 1.2+; mật khẩu lưu bằng Argon2id; log bảo mật lưu ≥ 1 năm |
| **Negative requirements** ("hệ thống không được...") | Mô tả hành vi bị cấm, khó kiểm thử hơn, thường sinh ra từ abuse case | Không được tiết lộ email đã tồn tại khi reset mật khẩu; không trả stack trace cho client |
| **Compliance / regulatory requirements** | Đến từ luật, chuẩn ngành, hợp đồng | PCI DSS (dữ liệu thẻ), GDPR, Nghị định 13/2023/NĐ-CP về bảo vệ dữ liệu cá nhân (Việt Nam) |
| **Derived requirements** (yêu cầu dẫn xuất) | Sinh ra từ threat model hoặc quyết định thiết kế | Vì JWT được dùng → phải có allowlist thuật toán ký và kiểm tra `aud` |
| **Process / assurance requirements** | Yêu cầu về quy trình phát triển | Mọi PR thay đổi module thanh toán phải qua security review; SAST chạy trong CI |

Nguồn chuẩn để "lấy" yêu cầu thay vì tự nghĩ: **OWASP ASVS** (web/API), **OWASP MASVS** (mobile), NIST SP 800-53 (control cho hệ thống liên bang Mỹ), NIST SP 800-63B (xác thực). Microsoft SDL đặt việc định nghĩa security requirements là một trong các practice đầu tiên ([Microsoft SDL](https://www.microsoft.com/en-us/securityengineering/sdl)).

Một yêu cầu bảo mật tốt nên **SMART** và **truy vết được** (traceable): có ID riêng, có nguồn (ASVS ID, điều luật, threat ID), có tiêu chí kiểm chứng (test case).

### 2.2. Phân loại dữ liệu (Data classification)

Phân loại dữ liệu là đầu vào bắt buộc cho threat modeling và chọn control. ASVS 5.0 có yêu cầu riêng cho việc này: *"Verify that all sensitive data created and processed by the application has been identified and classified into protection levels"* (**v5.0.0-14.1.1**, L2) ([ASVS 5.0 V14](https://github.com/OWASP/ASVS/blob/master/5.0/en/0x23-V14-Data-Protection.md)).

Mô hình 4 mức thường dùng trong doanh nghiệp (tên gọi thay đổi theo tổ chức; đây là ví dụ, không phải chuẩn bắt buộc):

| Mức | Ví dụ trong app thương mại điện tử | Control tối thiểu |
|---|---|---|
| **Public** (công khai) | Danh mục sản phẩm, giá niêm yết | Bảo vệ tính toàn vẹn (chống deface) |
| **Internal** (nội bộ) | Báo cáo doanh thu nội bộ, cấu hình không bí mật | Xác thực nhân viên, không public |
| **Confidential** (mật) | Họ tên, địa chỉ, số điện thoại, lịch sử đơn hàng (dữ liệu cá nhân) | Mã hóa khi truyền và lưu, phân quyền theo object, log truy cập, che dữ liệu trong log |
| **Restricted / Secret** (tối mật) | Mật khẩu (dạng hash), secret key, token thanh toán, PAN (số thẻ) nếu buộc phải lưu | Mã hóa bằng khóa trong KMS/HSM, truy cập tối thiểu, tách vùng mạng, giám sát chặt, phạm vi PCI DSS |

Lưu ý thiết kế: cách tốt nhất để bảo vệ dữ liệu "Restricted" là **không lưu nó** – ví dụ dùng tokenization của cổng thanh toán để server không bao giờ chạm vào số thẻ (thu hẹp phạm vi PCI DSS).

### 2.3. Abuse case và misuse case

- **Abuse case**: do McDermott & Fox đề xuất tại ACSAC 1999 (*"Using Abuse Case Models for Security Requirements Analysis"*), là sự điều chỉnh kỹ thuật use case để mô tả tương tác gây hại cho hệ thống ([ACSAC 1999](https://www.acsac.org/1999/abstracts/wed-b-1030-john.html)).
- **Misuse case**: do Sindre & Opdahl phát triển (bài hội nghị đầu tiên *"Eliciting security requirements by misuse cases"*, TOOLS Pacific 2000, Sydney; bản tạp chí *"Eliciting security requirements with misuse cases"*, *Requirements Engineering* 10(1):34–44, 2005, DOI 10.1007/s00766-004-0194-4). Misuse case vẽ chung với use case trên một sơ đồ UML: tác nhân xấu (**misuser**, thường tô đen) và quan hệ **«threatens»** (misuse case đe dọa use case), **«mitigates»** (use case bảo mật giảm thiểu misuse case).
- OWASP có [Abuse Case Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Abuse_Case_Cheat_Sheet.html) hướng dẫn cách xây dựng abuse case trong dự án Agile.

**Ví dụ sơ đồ misuse case cho chức năng đăng nhập và thanh toán (mermaid):**

```mermaid
flowchart LR
    U([Khách hàng]):::actor
    A([Kẻ tấn công]):::misuser
    UC1((Đăng nhập))
    UC2((Thanh toán đơn hàng))
    MC1((Credential stuffing)):::mis
    MC2((Sửa giá trong request)):::mis
    MC3((Chiếm phiên / session hijacking)):::mis
    SC1((Rate limit + phát hiện bot)):::sec
    SC2((MFA / passkey)):::sec
    SC3((Server tự tính tổng tiền)):::sec
    U --> UC1
    U --> UC2
    A --> MC1
    A --> MC2
    A --> MC3
    MC1 -. threatens .-> UC1
    MC3 -. threatens .-> UC2
    MC2 -. threatens .-> UC2
    SC1 -. mitigates .-> MC1
    SC2 -. mitigates .-> MC1
    SC3 -. mitigates .-> MC2
    classDef misuser fill:#333,color:#fff
    classDef mis fill:#555,color:#fff
    classDef sec fill:#cfc
```

**Ví dụ abuse case dạng văn bản (template rút gọn):**

| Trường | Nội dung |
|---|---|
| **ID** | AC-01 |
| **Tên** | Credential stuffing vào trang đăng nhập |
| **Tác nhân** | Kẻ tấn công có danh sách hàng triệu cặp email/mật khẩu bị lộ từ dịch vụ khác, dùng botnet/proxy xoay vòng |
| **Tiền điều kiện** | Endpoint `/login` public; người dùng tái sử dụng mật khẩu |
| **Luồng tấn công** | 1. Bot gửi hàng nghìn request/phút, mỗi IP thử ít lần để né rate limit theo IP. 2. Phân tích phản hồi (mã lỗi, thời gian phản hồi) để biết tài khoản hợp lệ. 3. Đăng nhập thành công → đổi địa chỉ giao hàng, dùng thẻ đã lưu để mua hàng |
| **Tài sản bị ảnh hưởng** | Tài khoản khách hàng, phương thức thanh toán đã lưu, uy tín |
| **Yêu cầu bảo mật sinh ra** | SR-AUTH-01: chống credential stuffing/brute force theo tài liệu thiết kế (ASVS v5.0.0-6.1.1, 6.3.1). SR-AUTH-02: thông báo lỗi đăng nhập không phân biệt "sai email" và "sai mật khẩu", không lộ qua thời gian phản hồi (6.3.8). SR-AUTH-03: kiểm tra mật khẩu với danh sách mật khẩu bị lộ (6.2.12). SR-AUTH-04: hỗ trợ MFA, bắt buộc xác thực lại/MFA trước khi đổi địa chỉ giao hàng hoặc thanh toán. SR-LOG-01: log mọi lần đăng nhập thành công và thất bại (16.3.1) |
| **Test case** | Script gửi 1.000 lần đăng nhập sai từ 100 IP → hệ thống phải kích hoạt challenge/khóa mềm; thông báo lỗi giống nhau cho hai trường hợp |

Một số abuse case khác cho cùng hệ thống: sửa `price`/`quantity` âm trong giỏ hàng (business logic), gửi lại (replay) webhook "thanh toán thành công" giả, IDOR đổi `orderId` để xem đơn của người khác, dùng mã giảm giá nhiều lần bằng race condition, bot gom hàng (scalper) – đúng ví dụ OWASP nêu trong [A06:2025](https://top10.owasp.org/2025/A06_2025-Insecure_Design/).

### 2.4. Security user stories

Trong Agile, yêu cầu bảo mật được viết thành **security user story** hoặc **acceptance criteria** gắn vào story chức năng. OWASP A06:2025 khuyến nghị *"Integrate security language and controls into user stories"*.

Hai dạng thường gặp:

1. **Story bảo mật độc lập** (góc nhìn người dùng hợp pháp hoặc người vận hành):
   > *Là khách hàng, tôi muốn được thông báo qua email khi tài khoản của tôi đăng nhập từ thiết bị mới, để tôi phát hiện kịp nếu tài khoản bị chiếm.*
   > **Acceptance criteria:** (1) email gửi trong vòng 1 phút; (2) có link "Không phải tôi" thu hồi mọi phiên; (3) sự kiện được ghi log (ASVS v5.0.0-16.3.1).

2. **Evil user story / abuser story** (góc nhìn kẻ tấn công, sau đó chuyển thành tiêu chí chấp nhận):
   > *Là kẻ tấn công, tôi muốn sửa `orderId` trong URL `/api/orders/{id}` để xem đơn hàng của người khác.*
   > **Acceptance criteria của story "Xem đơn hàng":** server kiểm tra `order.ownerId == currentUser.id` ở tầng service; trả 404 cho đơn không thuộc người dùng; có test tự động cho trường hợp này (ASVS v5.0.0-8.2.2 – chống IDOR/BOLA; 8.3.1 – kiểm soát truy cập ở tầng tin cậy).

Mẹo thực hành: giữ một **backlog yêu cầu bảo mật dùng lại được** (lấy từ ASVS theo level đã chọn), và gắn vào **Definition of Done** của team: "story có xử lý dữ liệu Confidential phải có threat model cập nhật và test phân quyền".

### 2.5. Security bug bar

**Bug bar** là bảng định nghĩa trước mức nghiêm trọng của từng loại lỗ hổng và **ngưỡng không được phát hành** (ví dụ: không phát hành khi còn lỗi Critical/Important đã biết). Microsoft công bố mẫu [SDL Security Bug Bar (Sample)](https://learn.microsoft.com/en-us/security/engineering/security-bug-bar-sample) với 4 mức **Critical, Important, Moderate, Low**, chia theo **Server** và **Client**, và theo loại STRIDE. Một số dòng tiêu biểu (dịch từ mẫu):

| Mức (Server) | Ví dụ trong mẫu Microsoft |
|---|---|
| **Critical** | Network worm hoặc trường hợp server bị chiếm "không tránh được"; Elevation of privilege bởi **remote anonymous user**: thực thi mã tùy ý, ghi file tùy ý, SQL injection dẫn tới thực thi mã |
| **Important** | DoS "dễ khai thác" bởi người dùng ẩn danh (ví dụ một gói tin gây BSoD); Information disclosure có chủ đích (lộ PII như email, số điện thoại, thông tin thẻ); Spoofing thành **một thực thể cụ thể** do kẻ tấn công chọn; Tampering dữ liệu bền vững trong kịch bản mặc định (ví dụ SQL injection có xác thực) |
| **Moderate** | DoS tạm thời không khuếch đại; lộ thông tin có chủ đích ở vị trí cụ thể (sự tồn tại của file, số phiên bản); spoofing thành một thực thể **ngẫu nhiên** |
| **Low** | Lộ thông tin không chủ đích (rò rỉ heap ngẫu nhiên); tampering tạm thời trong kịch bản đặc thù |

Mẫu còn có **ma trận DoS** (Authenticated/Anonymous × Default/Scenario × Temporary/Permanent) và tiêu chí **NEAT** (Necessary, Explained, Actionable, Tested) cho cảnh báo phía client.

Khi áp dụng cho dự án: định nghĩa bug bar ngay ở giai đoạn yêu cầu, ánh xạ sang CVSS (ví dụ CVSS ≥ 9.0 → Critical) và SLA khắc phục (do tổ chức tự đặt, không phải chuẩn), và thống nhất ai có quyền chấp nhận rủi ro (risk acceptance).

---

## 3. OWASP ASVS 5.0 và OWASP MASVS v2

### 3.1. OWASP ASVS – phiên bản hiện hành

- **Phiên bản hiện hành: ASVS 5.0.0**, phát hành **30/05/2025** (trang chủ dự án ghi *"Published 30 May 2025"*; release `v5.0.0_release` trên GitHub ngày 2025-05-30) ([asvs.owasp.org](https://asvs.owasp.org/), [GitHub releases](https://github.com/OWASP/ASVS/releases)). Phiên bản trước là **4.0.3** (28/10/2021).
- ASVS 5.0 có **17 chương (V1–V17)**. Đếm trực tiếp trên mã nguồn (nhánh `master`, 12/2026) được **345 requirement**.

**Cấu trúc chương ASVS 5.0** ([thư mục 5.0/en](https://github.com/OWASP/ASVS/tree/master/5.0/en)):

| Chương | Tên | Số requirement* |
|---|---|---|
| V1 | Encoding and Sanitization | 30 |
| V2 | Validation and Business Logic | 13 |
| V3 | Web Frontend Security | 31 |
| V4 | API and Web Service | 16 |
| V5 | File Handling | 13 |
| V6 | Authentication | 47 |
| V7 | Session Management | 19 |
| V8 | Authorization | 13 |
| V9 | Self-contained Tokens | 7 |
| V10 | OAuth and OIDC | 36 |
| V11 | Cryptography | 24 |
| V12 | Secure Communication | 12 |
| V13 | Configuration | 21 |
| V14 | Data Protection | 13 |
| V15 | Secure Coding and Architecture | 21 |
| V16 | Security Logging and Error Handling | 17 |
| V17 | WebRTC | 12 |

\*Số liệu do người viết đếm các dòng requirement trong file markdown của nhánh `master` (có thể lệch nhẹ so với bản phát hành 5.0.0 nếu có sửa lỗi sau phát hành). Phụ lục gồm: A – Glossary, B – References, C – Cryptography, D – Recommendations, E – Contributors.

So với 4.0.3, ASVS 5.0 tách các chương mới như **V9 Self-contained Tokens**, **V10 OAuth and OIDC**, **V17 WebRTC**; chương "Architecture" (V1 của 4.0) không còn là chương riêng mà được thay bằng các **documentation requirement** rải trong từng chương (ví dụ 6.1.1, 8.1.1, 13.1.4 yêu cầu "tài liệu của ứng dụng phải định nghĩa...").

**Ý nghĩa 3 level trong ASVS 5.0** (trích chương "What is the ASVS?" ([nguồn](https://github.com/OWASP/ASVS/blob/master/5.0/en/0x03-What-is-the-ASVS.md))):

| Level | Định nghĩa của ASVS 5.0 | Tỷ lệ requirement |
|---|---|---|
| **L1** | *"the minimum requirements to consider when securing an application"*; yêu cầu "first-layer of defense" chống tấn công phổ biến không cần tiền điều kiện. Lưu ý: L1 **không nhất thiết pentest hộp đen được** nếu không có tài liệu/mã nguồn | ~20% |
| **L2** | *"Most applications should be striving to achieve this level"*; chống tấn công ít phổ biến hơn hoặc bảo vệ phức tạp hơn. Đạt L2 = đáp ứng L1 + L2 ≈ 70% requirement | ~50% |
| **L3** | Mục tiêu cho ứng dụng cần chứng minh mức bảo mật cao nhất; chủ yếu là defense-in-depth hoặc control khó triển khai | ~30% còn lại |

Điểm thay đổi quan trọng so với ASVS 4.0: level trong 5.0 được xếp theo **ưu tiên (risk reduction so với effort)**, không còn định nghĩa L1 là mức "kiểm thử hộp đen được" như 4.0. ASVS không áp đặt level cho từng loại ứng dụng; ví dụ chính ASVS đưa ra: startup thu ít dữ liệu nhạy cảm có thể bắt đầu với L1, còn ngân hàng trực tuyến *"may have difficulty justifying anything less than Level 3"*.

**Định dạng requirement ID:** `<chapter>.<section>.<requirement>`, ví dụ `1.2.5`. Vì ID có thể thay đổi giữa các phiên bản, ASVS khuyến nghị trích dẫn kèm phiên bản: **`v5.0.0-1.2.5`** (chữ "v" viết thường) ([asvs.owasp.org](https://asvs.owasp.org/)).

**Ví dụ requirement ASVS 5.0** (trích nguyên văn, cột cuối là level):

| ID | Nội dung (rút gọn) | L |
|---|---|---|
| v5.0.0-1.2.4 | Truy vấn DB dùng parameterized query/ORM để chống SQL/NoSQL injection | 1 |
| v5.0.0-2.2.2 | Input validation phải thực hiện ở trusted service layer; validation phía client không được coi là control bảo mật | 1 |
| v5.0.0-2.3.1 | Business logic flow chỉ được xử lý theo đúng thứ tự bước, không bỏ bước | 1 |
| v5.0.0-6.2.1 | Mật khẩu do người dùng đặt dài tối thiểu 8 ký tự, khuyến nghị mạnh tối thiểu 15 | 1 |
| v5.0.0-6.3.1 | Có control chống credential stuffing và brute force theo tài liệu bảo mật của ứng dụng | 1 |
| v5.0.0-8.2.2 | Truy cập theo từng data item chỉ cho chủ thể có quyền rõ ràng, chống IDOR/BOLA | 1 |
| v5.0.0-9.1.1 | Self-contained token (JWT...) phải được xác thực chữ ký/MAC trước khi dùng nội dung | 1 |
| v5.0.0-11.4.2 | Mật khẩu lưu bằng KDF tốn tài nguyên được phê duyệt ("password hashing function"), tham số theo hướng dẫn hiện hành | 2 |
| v5.0.0-16.5.1 | Trả thông báo lỗi chung chung, không lộ stack trace, query, secret | 2 |
| v5.0.0-2.3.5 | Luồng nghiệp vụ giá trị cao (chuyển tiền lớn...) yêu cầu phê duyệt nhiều người | 3 |

Cách dùng ASVS trong giai đoạn yêu cầu: (1) chọn level theo rủi ro; (2) lọc bỏ chương không áp dụng (ví dụ không dùng WebRTC → bỏ V17); ASVS khuyến khích tổ chức tạo **fork riêng** nhưng giữ truy vết ID; (3) chuyển requirement thành backlog/acceptance criteria; (4) dùng chính ID đó làm test case ở giai đoạn kiểm thử.

### 3.2. OWASP MASVS v2 (Mobile Application Security Verification Standard)

- **Phiên bản hiện hành: MASVS v2.1.0**, phát hành **18/01/2024**, bổ sung nhóm **MASVS-PRIVACY**. v2.0.0 phát hành 01/04/2023 ([GitHub releases](https://github.com/OWASP/masvs/releases), [mas.owasp.org/MASVS](https://mas.owasp.org/MASVS/)).
- Từ v2.0.0, MASVS **bỏ các level L1, L2, R** khỏi bản thân chuẩn; level được chuyển sang **MAS Testing Profiles** gắn với các test trong MASTG (Mobile Application Security Testing Guide). Lý do được nêu trong release note v2.0.0: cùng một control (ví dụ MASVS-STORAGE-1) có thể cần test khác nhau tùy profile – L1 có thể chấp nhận lưu dữ liệu không mã hóa trong internal storage, L2 thì yêu cầu mã hóa.

**8 nhóm control của MASVS v2.1:**

| Nhóm | Nội dung |
|---|---|
| **MASVS-STORAGE** | Lưu trữ an toàn dữ liệu nhạy cảm trên thiết bị (data at rest) |
| **MASVS-CRYPTO** | Dùng đúng mật mã và quản lý khóa |
| **MASVS-AUTH** | Xác thực và phân quyền (phối hợp với backend) |
| **MASVS-NETWORK** | Bảo mật kênh truyền (TLS, certificate pinning khi cần) |
| **MASVS-PLATFORM** | Tương tác an toàn với nền tảng: IPC, WebView, permission, UI |
| **MASVS-CODE** | Chất lượng mã, xử lý input, cập nhật thư viện và nền tảng |
| **MASVS-RESILIENCE** | Chống reverse engineering và tampering (anti-debug, anti-tamper, obfuscation) |
| **MASVS-PRIVACY** (mới trong v2.1.0) | PRIVACY-1 tối thiểu hóa truy cập dữ liệu; PRIVACY-2 chống định danh người dùng; PRIVACY-3 minh bạch về thu thập dữ liệu; PRIVACY-4 cho người dùng kiểm soát dữ liệu |

Control có ID dạng `MASVS-STORAGE-1`, `MASVS-PRIVACY-4`...

---

## 4. Threat Modeling

### 4.1. Threat Modeling Manifesto

[Threat Modeling Manifesto](https://www.threatmodelingmanifesto.org/) (2020) do một nhóm chuyên gia (trong đó có Adam Shostack, Izar Tarandach, Kim Wuyts...) soạn, định nghĩa threat modeling là phân tích các biểu diễn của hệ thống để chỉ ra mối lo về đặc tính security và privacy.

**4 câu hỏi cốt lõi** (nguyên văn):
1. *What are we working on?*
2. *What can go wrong?*
3. *What are we going to do about it?*
4. *Did we do a good enough job?*

**5 Values** (dạng "A hơn B", theo phong cách Agile Manifesto):
1. *A culture of finding and fixing design issues* over *checkbox compliance*.
2. *People and collaboration* over *processes, methodologies, and tools*.
3. *A journey of understanding* over *a security or privacy snapshot*.
4. *Doing threat modeling* over *talking about it*.
5. *Continuous refinement* over *a single delivery*.

**4 Principles:**
1. Cách dùng tốt nhất của threat modeling là cải thiện security và privacy của hệ thống thông qua phân tích **sớm và thường xuyên**.
2. Threat modeling phải **phù hợp với quy trình phát triển** của tổ chức và theo thay đổi thiết kế theo từng vòng lặp nhỏ.
3. Kết quả threat modeling có ý nghĩa khi **có giá trị với các bên liên quan**.
4. **Đối thoại** là chìa khóa để tạo hiểu biết chung dẫn tới giá trị; tài liệu ghi lại hiểu biết đó và cho phép đo lường.

**Patterns:** Systematic Approach, Informed Creativity, Varied Viewpoints, Useful Toolkit, Theory into Practice.
**Anti-patterns:** Hero Threat Modeler, Admiration for the Problem, Tendency to Overfocus, Perfect Representation.

### 4.2. DFD và trust boundary

DFD (Data Flow Diagram) là cách biểu diễn phổ biến nhất để trả lời câu hỏi 1. Theo bài báo kinh điển của Microsoft (Hernan, Lambert, Ostwald, Shostack – MSDN Magazine, 11/2006) ([nguồn](https://learn.microsoft.com/en-us/archive/msdn-magazine/2006/november/uncover-security-design-flaws-using-the-stride-approach)):

| Phần tử | Ký hiệu (Microsoft) | Ý nghĩa |
|---|---|---|
| **External entity / Interactor** | Hình chữ nhật | Người dùng, hệ thống bên ngoài, nằm ngoài phạm vi kiểm soát |
| **Process** | Hình tròn | Đoạn mã/chương trình xử lý dữ liệu |
| **Multi-process** (complex process) | Hai vòng tròn đồng tâm | Tập process sẽ được phân rã ở DFD chi tiết hơn |
| **Data store** | Hai đường kẻ ngang song song | File, DB, registry, cache, queue |
| **Data flow** | Mũi tên một chiều | Dữ liệu di chuyển (HTTP, RPC, pipe...) |
| **Trust boundary** | Đường nét đứt | Ranh giới giữa vùng tin cậy khác nhau (Internet ↔ DMZ, user mode ↔ kernel, tenant A ↔ tenant B) |

Quy tắc DFD tốt (cùng nguồn): không có dữ liệu "từ trên trời rơi xuống" hoặc "biến mất" (mỗi data store phải có process đọc/ghi); dữ liệu không đi thẳng từ người sang ổ đĩa mà phải qua process; gộp các phần tử giống nhau trong cùng trust boundary; dùng context diagram (mức 0) rồi phân rã (mức 1, 2). **Threat tập trung nhiều nhất ở chỗ data flow đi qua trust boundary.**

### 4.3. STRIDE và STRIDE-per-element

STRIDE do Loren Kohnfelder và Praerit Garg (Microsoft) đề xuất trong bài *"The Threats to Our Products"*, Microsoft Interface (tạp chí nội bộ), **01/04/1999**. Thông tin này được xác nhận qua blog "20 Years of STRIDE" của Shostack (2019) và bài hồi tưởng của chính Kohnfelder, chi tiết trong [11 §1.1](11-stride-attack-trees.md#11-bài-báo-gốc-của-kohnfelder-và-garg-1999-đã-xác-minh). Mỗi loại threat vi phạm một thuộc tính bảo mật ([MSDN 2006](https://learn.microsoft.com/en-us/archive/msdn-magazine/2006/november/uncover-security-design-flaws-using-the-stride-approach); [OWASP Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html)):

| Threat | Thuộc tính bị vi phạm | Ví dụ web | Nhóm mitigation chuẩn |
|---|---|---|---|
| **S**poofing | Authentication | Đánh cắp session token để mạo danh | Xác thực mạnh, MFA, ký token, mTLS |
| **T**ampering | Integrity | Sửa giá trong request, sửa dữ liệu DB | Kiểm tra phía server, MAC/chữ ký, phân quyền ghi |
| **R**epudiation | Non-repudiation (OWASP: accountability) | Người dùng chối đã đặt đơn; kẻ tấn công xóa log | Audit log chống sửa, đồng bộ thời gian, chữ ký |
| **I**nformation disclosure | Confidentiality | IDOR, lộ stack trace, nghe lén | Mã hóa, phân quyền, tối thiểu hóa dữ liệu trả về |
| **D**enial of Service | Availability | Flood API, khóa tài khoản người khác bằng đăng nhập sai | Rate limit, quota, timeout, autoscaling |
| **E**levation of Privilege | Authorization | User thường gọi API admin, sửa JWT đổi role | RBAC/ABAC, kiểm tra quyền ở server, least privilege |

**STRIDE-per-element:** không phải mọi threat áp dụng cho mọi loại phần tử. Bảng chuẩn của Microsoft (Figure 5 trong bài MSDN 2006; Larry Osterman giải thích thêm trên blog Microsoft năm 2007 ([nguồn](https://learn.microsoft.com/en-us/archive/blogs/larryosterman/threat-modeling-again-stride-per-element))):

| Phần tử DFD | S | T | R | I | D | E |
|---|:-:|:-:|:-:|:-:|:-:|:-:|
| **External entity (Interactor)** | X | | X | | | |
| **Process** | X | X | X | X | X | X |
| **Data store** | | X | (X)* | X | X | |
| **Data flow** | | X | | X | X | |

\*Bảng MSDN 2006 không đánh dấu R cho data store; trong sách của Shostack (2014) và tài liệu Microsoft về sau, R được tính cho data store **khi data store đó là log** (kẻ tấn công sửa/xóa log để chối bỏ). Data store không có E vì nó không "chạy" với một mức đặc quyền nào.

Cách làm: với mỗi phần tử trên DFD, duyệt các ô X; với mỗi data flow vượt trust boundary, ưu tiên phân tích kỹ T, I, D. Kết thúc khi đã xét: T/I/D cho mọi data flow và data store; cả 6 STRIDE cho mọi process; S/R cho mọi external entity; cộng các threat đặc thù của trust boundary.

> Lưu ý học thuật: chính David LeBlanc (đồng tác giả *Writing Secure Code*) thừa nhận STRIDE không phải là phân loại chặt chẽ – các loại chồng chéo nhau (theo LeBlanc, E thường kéo theo S và mất non-repudiation, và có thể kéo theo T, I, D) – nhưng vẫn hữu ích để định hướng thảo luận ([DREADful, 2007](https://learn.microsoft.com/en-us/archive/blogs/david_leblanc/dreadful)).

### 4.4. PASTA (Process for Attack Simulation and Threat Analysis)

PASTA là phương pháp **risk-centric** (lấy rủi ro kinh doanh làm trung tâm), được trình bày đầy đủ trong sách *Risk Centric Threat Modeling: Process for Attack Simulation and Threat Analysis* của **Tony UcedaVélez và Marco M. Morana** (Wiley, 2015). 7 stage (tên theo VerSprite – công ty của UcedaVélez ([nguồn](https://versprite.com/resources/blog/understanding-7-stages-pasta-threat-modeling/))):

| Stage | Tên | Nội dung chính |
|---|---|---|
| 1 | **Definition of Objectives** (DO) | Mục tiêu kinh doanh, yêu cầu tuân thủ, mức chấp nhận rủi ro, phân tích tác động kinh doanh |
| 2 | **Definition of Technical Scope** (DTS) | Liệt kê thành phần kỹ thuật, hạ tầng, phụ thuộc, ranh giới |
| 3 | **Application Decomposition** (ADA) | DFD, trust boundary, use case, asset, actor |
| 4 | **Threat Analysis** (TA) | Threat intelligence, kịch bản tấn công khả dĩ, tác nhân đe dọa |
| 5 | **Weakness and Vulnerability Analysis** (WVA) | Ánh xạ lỗ hổng/điểm yếu (CVE, CWE, kết quả scan) vào threat |
| 6 | **Attack Modeling** (AMS) | Attack tree, mô phỏng đường tấn công (có thể kiểm chứng bằng pentest) |
| 7 | **Risk and Impact Analysis** (RIA) | Định lượng rủi ro, tác động kinh doanh, rủi ro tồn dư, đề xuất biện pháp |

PASTA nặng về quy trình; GitLab Handbook ghi nhận trong nhiều trường hợp chỉ cần các bước 4, 5, 6 ([GitLab Handbook](https://handbook.gitlab.com/handbook/security/product-security/application-security/threat-modeling/)).

### 4.5. LINDDUN (privacy threat modeling)

LINDDUN do nhóm **DistriNet, KU Leuven** (Bỉ) phát triển, tập trung vào **privacy**. 7 loại threat ([linddun.org/threat-types](https://linddun.org/threat-types/)):

| Chữ | Threat type | Định nghĩa (dịch từ linddun.org) |
|---|---|---|
| **L** | **Linking** | Liên kết các mục dữ liệu hoặc hành động của người dùng để biết thêm về một cá nhân/nhóm |
| **I** | **Identifying** | Xác định danh tính một cá nhân qua rò rỉ, suy diễn hoặc suy luận |
| **N** | **Non-repudiation** | Có thể quy một tuyên bố/hành động cho một cá nhân (trái ngược với STRIDE: ở đây khả năng *không chối bỏ được* là mối đe dọa với privacy, ví dụ người tố giác) |
| **D** | **Detecting** | Suy ra sự tham gia của một cá nhân qua quan sát (ví dụ biết một người có tài khoản ở dịch vụ nhạy cảm) |
| **D** | **Data Disclosure** | Thu thập, lưu trữ, xử lý hoặc chia sẻ dữ liệu cá nhân quá mức |
| **U** | **Unawareness & Unintervenability** | Không thông báo đầy đủ, không cho cá nhân tham gia hoặc kiểm soát việc xử lý dữ liệu của họ |
| **N** | **Non-compliance** | Lệch khỏi best practice, tiêu chuẩn quản lý dữ liệu và pháp luật |

Các biến thể:
- **LINDDUN GO**: phiên bản "nhẹ" nhất, dạng **bộ bài** với **33 threat card**, chơi theo workshop với một bản phác thảo hệ thống; không cần bảng ánh xạ hay catalog threat tree ([linddun.org/go](https://linddun.org/go/)).
- **LINDDUN PRO**: phiên bản hệ thống, dựa trên DFD, bảng ánh xạ và threat tree catalog.
- **LINDDUN MAESTRO**: phiên bản chuyên sâu nhất **(chưa xác minh chi tiết)**.

LINDDUN rất phù hợp với yêu cầu của GDPR và Nghị định 13/2023/NĐ-CP (Việt Nam), và có thể chạy song song với STRIDE trên cùng DFD.

### 4.6. Attack Trees (Bruce Schneier)

Bruce Schneier phổ biến attack tree trong bài *"Attack Trees"*, **Dr. Dobb's Journal, 12/1999** ([schneier.com](https://www.schneier.com/academic/archives/1999/12/attack_trees.html)):

- **Gốc** là mục tiêu của kẻ tấn công; **các nhánh** là cách đạt mục tiêu.
- **OR node**: các phương án thay thế; **AND node**: tất cả nhánh con phải thành công.
- Gán giá trị cho lá: possible/impossible, easy/difficult, cần thiết bị đặc biệt hay không, **chi phí**. Quy tắc lan truyền chi phí: *OR node = giá trị nhánh con rẻ nhất; AND node = tổng các nhánh con*.
- Ví dụ trong bài: mở két sắt (bẻ khóa, biết mật mã, cắt két, lắp đặt sai) – trong các cách tấn công không cần thiết bị đặc biệt, rẻ nhất là hối lộ người biết mật mã két (20.000 USD).
- Ứng dụng: lọc đường tấn công dưới ngưỡng chi phí, ghép cây con (ví dụ cây tấn công PGP), đánh giá tác dụng của countermeasure.

**Ví dụ attack tree: "Thanh toán đơn hàng mà không trả đủ tiền"**

```
[OR] Mua hàng không trả đủ tiền
 ├─ [OR] Sửa giá/số lượng phía client
 │   ├─ Sửa field price trong request /checkout        (khả thi nếu server tin client)
 │   └─ Gửi quantity âm để giảm tổng tiền
 ├─ [AND] Giả mạo xác nhận thanh toán
 │   ├─ Biết URL webhook /payment/callback
 │   └─ [OR] Vượt kiểm tra chữ ký webhook
 │        ├─ Server không kiểm tra chữ ký HMAC
 │        └─ Replay một callback hợp lệ cũ (không có nonce/timestamp)
 ├─ [AND] Lạm dụng mã giảm giá
 │   ├─ Có một mã giảm giá hợp lệ
 │   └─ Race condition: gửi song song nhiều request dùng cùng mã
 └─ [AND] Chiếm tài khoản có thẻ đã lưu
     ├─ Credential stuffing thành công
     └─ Thanh toán không yêu cầu xác thực lại / MFA
```

### 4.7. DREAD và lý do Microsoft bỏ

**DREAD** = **D**amage, **R**eproducibility (LeBlanc gọi là *reliability*), **E**xploitability, **A**ffected users, **D**iscoverability. Theo *Writing Secure Code* (Howard & LeBlanc), mỗi yếu tố chấm 1–10, cộng lại và chia 5.

David LeBlanc – đồng tác giả – viết năm 2007 trong bài *"DREADful"* ([nguồn](https://learn.microsoft.com/en-us/archive/blogs/david_leblanc/dreadful)):
- Cách lấy trung bình là sai: một lỗi Damage = 1 nhưng các yếu tố khác = 10 (một phiền toái được biết rộng rãi) có điểm bằng lỗi Discoverability = 1 nhưng tác hại cực lớn – *"an obvious malfunction"*.
- Thang 1–10 quá mịn và chủ quan (*"what's the difference between discoverability of 6 and 7? Who the heck knows?"*), nên dùng 3 mức high/medium/low.
- **Discoverability** đặc biệt rủi ro: lỗi tưởng khó tìm có thể bị công bố ngay ngày mai; không nên yên tâm khi discoverability thấp.
- Ông xác nhận Microsoft *"NOT using this internally very much. This is NOT how MSRC does things."*

Lưu ý: chính LeBlanc cho rằng 5 yếu tố của DREAD *"fairly reasonable"*, vấn đề nằm ở cách tổng hợp điểm; ông đề xuất cách tính mới (Severity = f(Damage, Reliability, Affected users), ưu tiên tăng theo Exploitability, Discoverability). Kết luận (tổng hợp của người viết): DREAD bị bỏ vì **điểm số không nhất quán giữa người chấm, chủ quan, và phép trung bình che giấu tác hại thực**. Microsoft chuyển sang dùng **bug bar** (mục 2.5) để phân mức nghiêm trọng; ngành nói chung dùng **CVSS** cho lỗ hổng cụ thể và đánh giá rủi ro likelihood × impact (ví dụ OWASP Risk Rating Methodology) cho threat. (Mốc thời gian chính xác Microsoft ngừng dùng DREAD chỉ có ở nguồn thứ cấp – Wikipedia ghi "by 2008" – **chưa xác minh từ nguồn Microsoft**.)

### 4.8. OCTAVE

**OCTAVE** (Operationally Critical Threat, Asset, and Vulnerability Evaluation) do **SEI/CERT – Carnegie Mellon University** phát triển; là phương pháp **đánh giá rủi ro an toàn thông tin ở mức tổ chức**, không phải phương pháp threat modeling cho từng phần mềm. Có ba biến thể: OCTAVE (gốc), **OCTAVE-S** (cho tổ chức nhỏ, hướng dẫn 2005) và **OCTAVE Allegro** (báo cáo kỹ thuật CMU/SEI-2007-TR-012, Caralli, Stevens, Young, Wilson, 05/2007; tập trung vào **information asset**, gồm 8 bước trong 4 pha) ([SEI library](https://www.sei.cmu.edu/library/introducing-octave-allegro-improving-the-information-security-risk-assessment-process/)). Trong SSDLC, OCTAVE hữu ích ở giai đoạn yêu cầu để xác định asset quan trọng và mức chấp nhận rủi ro, làm đầu vào cho threat modeling ứng dụng.

### 4.9. VAST

**VAST** (Visual, Agile, and Simple Threat modeling) gắn với nền tảng thương mại **ThreatModeler**. Đặc điểm: tạo **hai loại mô hình** – *application threat model* dùng **process flow diagram** (góc nhìn kiến trúc, cho developer) và *operational threat model* dùng **DFD** (góc nhìn kẻ tấn công, cho đội hạ tầng/vận hành); nhấn mạnh tự động hóa và khả năng mở rộng cho tổ chức lớn, tích hợp Agile ([ThreatModeler glossary](https://threatmodeler.com/glossary/vast-threat-methodology/)). Lưu ý: tài liệu chủ yếu từ nhà cung cấp, tên khai triển và chi tiết sơ đồ không thống nhất giữa các nguồn.

### 4.10. CAPEC và MITRE ATT&CK trong threat modeling

| | **CAPEC** | **MITRE ATT&CK** |
|---|---|---|
| Là gì | *Common Attack Pattern Enumeration and Classification* – danh mục **mẫu tấn công** vào ứng dụng/phần mềm | Cơ sở tri thức về **tactics, techniques, procedures (TTP)** của kẻ tấn công thực tế, từ quan sát sự cố |
| Phiên bản hiện hành | **CAPEC 3.9** (24/01/2023), **559 attack pattern** ([capec.mitre.org](https://capec.mitre.org/)) | **ATT&CK v20.1** (13/10/2026) ([attack.mitre.org/resources/versions](https://attack.mitre.org/resources/versions/)) |
| Mức trừu tượng | Gần với thiết kế/code: SQL injection (CAPEC-66), session hijacking (CAPEC-593)... ánh xạ sang **CWE** | Gần với vận hành/hạ tầng: Initial Access, Persistence, Lateral Movement, Exfiltration... (ma trận Enterprise, Mobile, ICS) |
| Dùng trong threat modeling | Câu hỏi 2 ("điều gì có thể sai?"): với mỗi phần tử DFD, tra CAPEC theo công nghệ để không bỏ sót; từ CAPEC → CWE → requirement ASVS và test case | Câu hỏi 2 ở mức hệ thống/hạ tầng; PASTA stage 4 (threat analysis) dùng ATT&CK để chọn kỹ thuật mà nhóm tấn công liên quan ngành thực sự dùng; câu hỏi 3–4: kiểm tra có detection/mitigation cho từng technique |

Chuỗi truy vết khuyến nghị trong tài liệu threat model: **Threat (STRIDE) → CAPEC (cách tấn công) → CWE (điểm yếu) → ASVS requirement (control) → test case**.

---

## 5. Ví dụ threat model hoàn chỉnh: Web app có đăng nhập và thanh toán

Ví dụ minh họa (giả định) cho hệ thống "ShopX" – áp dụng 4 câu hỏi của Threat Modeling Manifesto.

### 5.1. Câu hỏi 1 – Chúng ta đang xây dựng gì?

**Phạm vi:** SPA (React) + API Gateway + Auth Service + Order/Payment Service + PostgreSQL + Redis (session/rate limit) + cổng thanh toán bên thứ ba (Payment Service Provider – PSP) + log tập trung (SIEM).

**Giả định và quyết định thiết kế ban đầu:**
- Mục tiêu **ASVS 5.0 Level 2** (ứng dụng xử lý dữ liệu cá nhân và thanh toán).
- Không lưu số thẻ: thẻ được nhập trên **trang/iframe của PSP** (hosted fields), server chỉ nhận **payment token** → giảm phạm vi PCI DSS.
- Access token là JWT ngắn hạn (5–15 phút), refresh token lưu trong cookie `HttpOnly; Secure; SameSite`, có rotation.

**Asset:** (A1) thông tin đăng nhập và phiên; (A2) dữ liệu cá nhân khách hàng; (A3) đơn hàng và tổng tiền; (A4) payment token, trạng thái thanh toán; (A5) secret (khóa ký JWT, API key PSP, secret webhook); (A6) audit log.

**DFD mức 1 (mermaid):**

```mermaid
flowchart LR
    subgraph TB0["Trust boundary 0: Internet (không tin cậy)"]
        U["Khách hàng<br/>(Browser SPA)"]
        ATK["Kẻ tấn công"]
    end
    subgraph TB3["Trust boundary 3: Bên thứ ba"]
        PSP["Payment Service Provider"]
    end
    subgraph TB1["Trust boundary 1: DMZ"]
        GW(("P1: API Gateway<br/>+ WAF"))
    end
    subgraph TB2["Trust boundary 2: Mạng nội bộ ứng dụng"]
        AUTH(("P2: Auth Service"))
        ORD(("P3: Order & Payment Service"))
        DB[("DS1: PostgreSQL<br/>users, orders")]
        RD[("DS2: Redis<br/>session, rate limit")]
        LOG[("DS3: Audit log / SIEM")]
        KV[("DS4: Secrets vault / KMS")]
    end
    U -- "DF1: HTTPS login (email, mật khẩu)" --> GW
    U -- "DF2: HTTPS checkout (cart, payment token)" --> GW
    U -- "DF3: nhập thẻ trực tiếp (iframe PSP)" --> PSP
    GW -- "DF4: mTLS" --> AUTH
    GW -- "DF5: mTLS + JWT" --> ORD
    AUTH -- "DF6" --> DB
    AUTH -- "DF7" --> RD
    ORD -- "DF8" --> DB
    ORD -- "DF9: HTTPS charge(token, amount)" --> PSP
    PSP -- "DF10: webhook payment_succeeded" --> GW
    AUTH -- "DF11" --> LOG
    ORD -- "DF11" --> LOG
    AUTH -. "DF12: lấy khóa ký" .-> KV
    ORD -. "DF12: lấy API key/webhook secret" .-> KV
```

Phiên bản ASCII (cho môi trường không render mermaid):

```
 ┊ TB0: Internet ┊      ┊ TB1: DMZ ┊          ┊ TB2: Mạng nội bộ ứng dụng                    ┊
 ┊               ┊      ┊          ┊          ┊                                              ┊
 ┊ [Khách hàng]──DF1/DF2──►(P1 API )──DF4 mTLS──►(P2 Auth)──DF6──► ═DS1 PostgreSQL═          ┊
 ┊   │           ┊ HTTPS┊ Gateway  ┊          ┊     │  └──DF7──► ═DS2 Redis═                 ┊
 ┊   │           ┊      ┊ + WAF)   ┊──DF5────►(P3 Order/Payment)──DF8──► ═DS1═               ┊
 ┊   │ DF3       ┊      ┊    ▲     ┊          ┊     │   │                                    ┊
 ┊   ▼           ┊      ┊    │DF10 ┊          ┊     │   └──DF11──► ═DS3 Audit log═ ◄──DF11──(P2)
 ┊ [PSP]◄────────────────────┼─────────DF9 HTTPS────┘                                        ┊
 ┊ TB3: bên thứ ba ──────────┘ (webhook)    ┊      (P2),(P3) ··DF12··► ═DS4 Vault/KMS═      ┊
 Ký hiệu: [ ] external entity, ( ) process, ═ ═ data store, ──► data flow, ┊ trust boundary
```

Data flow **vượt trust boundary** cần phân tích kỹ nhất: DF1, DF2, DF3 (Internet → DMZ/PSP), DF4, DF5 (DMZ → nội bộ), DF9, DF10 (nội bộ ↔ bên thứ ba).

### 5.2. Câu hỏi 2 và 3 – Điều gì có thể sai, và chúng ta làm gì?

Bảng threat theo STRIDE-per-element. Cột "Phản hồi": Mitigate (giảm thiểu), Accept, Transfer, Eliminate. ASVS ID theo định dạng `v5.0.0-x.y.z` (rút gọn thành `x.y.z`).

| ID | Phần tử | STRIDE | Threat | Mitigation (quyết định thiết kế) | ASVS 5.0 | CWE / CAPEC |
|---|---|---|---|---|---|---|
| T01 | Khách hàng (ext. entity), DF1 | **S** | Credential stuffing/brute force chiếm tài khoản | Rate limit theo tài khoản + IP + fingerprint, CAPTCHA thích ứng, kiểm tra mật khẩu bị lộ, hỗ trợ MFA/passkey | 6.1.1, 6.3.1, 6.2.12, 6.3.3 | CWE-307; CAPEC-600, CAPEC-112 |
| T02 | P2 Auth | **I** | User enumeration qua thông báo lỗi/mã HTTP/thời gian phản hồi (login, đăng ký, quên mật khẩu) | Thông báo và thời gian phản hồi đồng nhất | 6.3.8 | CWE-204 |
| T03 | DF5, P3 | **S** | Giả mạo/sửa JWT (`alg: none`, đổi thuật toán, khóa từ `jku` do kẻ tấn công chỉ định) | Allowlist thuật toán (ví dụ chỉ EdDSA hoặc ES256), khóa xác thực cấu hình sẵn, kiểm tra `exp`/`nbf`, `aud`, loại token | 9.1.1, 9.1.2, 9.1.3, 9.2.1, 9.2.3 | CWE-347; CAPEC-21 |
| T04 | DF2 / Browser | **S** | Đánh cắp/chiếm phiên (XSS lấy token, session fixation) | Refresh token trong cookie `__Host-`, `Secure`, `HttpOnly`, `SameSite`; tạo token mới sau đăng nhập; CSP | 3.3.1, 3.3.2, 3.3.4, 7.2.4 | CWE-384, CWE-79; CAPEC-593 |
| T05 | DF2 → P3 | **T** | Sửa `price`, `quantity` âm, `discount` trong request checkout | Server tự tính tổng tiền từ DB; validate business rule ở service layer; không tin field từ client | 2.2.1, 2.2.2, 2.2.3, 2.3.2 | CWE-602, CWE-840; CAPEC-162 |
| T06 | P3 | **T** | Race condition dùng một mã giảm giá nhiều lần / mua vượt tồn kho | Transaction + khóa mức nghiệp vụ, ràng buộc unique trong DB, idempotency key | 2.3.3, 2.3.4, 15.4.1 | CWE-362; CAPEC-26 |
| T07 | DF10 (webhook PSP) | **S / T** | Giả mạo hoặc replay webhook "payment_succeeded" | Xác thực chữ ký HMAC của PSP, kiểm tra timestamp + event ID chống replay, đối chiếu trạng thái qua API PSP trước khi giao hàng | 4.1.5 (chữ ký theo message, L3), 2.3.1; chống replay: không có requirement riêng cho webhook – yêu cầu dẫn xuất từ threat model | CWE-345, CWE-294; CAPEC-60 |
| T08 | P3, DS1 | **I / E** | IDOR/BOLA: đổi `orderId` xem/hủy đơn của người khác | Kiểm tra quyền sở hữu theo object ở tầng service; ID không đoán được chỉ là lớp phụ | 8.2.2, 8.3.1 | CWE-639; CAPEC-122 |
| T09 | P1/P3 | **E** | User thường gọi API admin (hoàn tiền, đổi giá) | Function-level authorization deny-by-default; tách admin API sang host/mạng riêng; xác thực nhiều lớp cho admin | 8.1.1, 8.2.1, 8.4.2 | CWE-862, CWE-863 |
| T10 | P2, P3 | **I** | Lộ stack trace, câu SQL, secret trong thông báo lỗi | Error handler cuối cùng trả lỗi chung; tắt debug ở production | 16.5.1, 16.5.4, 13.4.2 | CWE-209 |
| T11 | DS1 | **I** | Rò rỉ DB (backup, SQL injection) lộ hash mật khẩu và dữ liệu cá nhân | Parameterized query; Argon2id cho mật khẩu; mã hóa trường nhạy cảm bằng khóa từ KMS; không lưu PAN | 1.2.4, 11.4.2, 14.1.1, 13.3.1 | CWE-89, CWE-916; CAPEC-66 |
| T12 | DF1–DF10 | **I / T** | Nghe lén/sửa dữ liệu trên đường truyền, kể cả trong mạng nội bộ | TLS 1.2/1.3 ra ngoài, HSTS; mTLS giữa service nội bộ | 12.1.1, 12.2.1, 12.3.1, 12.3.5 | CWE-319; CAPEC-94 |
| T13 | Khách hàng, P3 | **R** | Khách chối đã đặt/thanh toán đơn; kẻ tấn công xóa dấu vết | Audit log đủ when/where/who/what, đồng bộ thời gian UTC, gửi log sang hệ thống tách biệt, không cho sửa | 16.2.1, 16.2.2, 16.3.1, 16.4.2, 16.4.3 | CWE-778; CAPEC-268 |
| T14 | DS3 Audit log | **T / I** | Log injection; log chứa mật khẩu, token, dữ liệu thẻ | Encode dữ liệu khi ghi log; quy tắc không log dữ liệu theo mức phân loại | 16.4.1, 16.2.5 | CWE-117, CWE-532 |
| T15 | P1, P2 | **D** | Flood endpoint login/checkout; tác vụ tốn tài nguyên (Argon2id) bị lạm dụng làm DoS | Rate limit + quota ở gateway, giới hạn tài nguyên cho hàm tốn kém, circuit breaker với PSP | 2.4.1, 15.2.2, 16.5.2 | CWE-770; CAPEC-125 |
| T16 | Khách hàng | **D** | Khóa tài khoản người khác bằng cách cố ý đăng nhập sai (account lockout DoS) | Dùng soft lockout/khóa tạm thời tăng dần + CAPTCHA thay vì khóa cứng | 6.3.1 | CWE-645 |
| T17 | DS4, cấu hình | **I / E** | Secret (khóa ký JWT, API key PSP) nằm trong mã nguồn/biến môi trường bị lộ | Secrets vault/KMS, phân quyền theo service, lịch xoay vòng secret được tài liệu hóa | 13.3.1, 13.1.4 | CWE-798 |
| T18 | P3 → PSP (DF9) | **E / T** | Kẻ tấn công đã chiếm tài khoản dùng thẻ đã lưu để mua và đổi địa chỉ giao | Yêu cầu xác thực lại/MFA (step-up) trước khi đổi địa chỉ hoặc thanh toán giá trị lớn; thông báo cho chủ tài khoản | 6.3.3, 6.8.4 *(ánh xạ gần đúng)* | CWE-306 |

**Đánh giá ưu tiên** (thay cho DREAD): dùng likelihood × impact theo 3 mức hoặc ánh xạ sang bug bar. Ví dụ T05, T07, T08 → **Critical/High** (ảnh hưởng tài chính trực tiếp, dễ khai thác); T16 → **Medium**.

**Rủi ro chấp nhận/chuyển giao:** rủi ro lộ dữ liệu thẻ được **chuyển giao (transfer)** cho PSP nhờ hosted fields (vẫn phải đảm bảo tính toàn vẹn của trang chứa iframe – PCI DSS 4.0 có yêu cầu về script trên trang thanh toán, **(chưa xác minh số requirement)**).

### 5.3. Câu hỏi 4 – Chúng ta đã làm đủ tốt chưa?

- Mỗi threat có **ticket** trong backlog, gắn ASVS ID và **test case** (unit/integration test cho T05, T06, T08; DAST/pentest cho T01–T04, T07).
- Review threat model với dev, QA, kiến trúc sư, chủ sản phẩm (*"Varied Viewpoints"*); cập nhật mỗi khi thay đổi thiết kế (thêm phương thức thanh toán, thêm mobile app → thêm MASVS).
- Tiêu chí "đủ tốt": mọi data flow vượt trust boundary đã xét T/I/D; mọi process đã xét đủ STRIDE; không còn threat Critical/High chưa có mitigation hoặc chưa được người có thẩm quyền chấp nhận rủi ro.

---

## 6. Secure design principles và security design patterns

### 6.1. 8 nguyên lý gốc của Saltzer & Schroeder (1975)

Nguồn: J. H. Saltzer & M. D. Schroeder, *"The Protection of Information in Computer Systems"*, Proceedings of the IEEE, 63(9), 1975, mục I.A.3 "Design Principles" ([bản HTML tại UVA](https://www.cs.virginia.edu/~evans/cs551/saltzer/)).

| # | Tên chính xác | Định nghĩa gốc (trích) | Diễn giải trong phần mềm hiện đại |
|---|---|---|---|
| a | **Economy of mechanism** | *"Keep the design as simple and small as possible."* | Cơ chế bảo mật nhỏ, đơn giản để có thể review; tránh tự viết crypto/auth |
| b | **Fail-safe defaults** | *"Base access decisions on permission rather than exclusion."* | Deny-by-default, allowlist thay vì blocklist; lỗi thì từ chối |
| c | **Complete mediation** | *"Every access to every object must be checked for authority."* | Kiểm tra quyền ở mọi request, không cache quyết định quá lâu (chống IDOR) |
| d | **Open design** | *"The design should not be secret."* | Bảo mật dựa vào khóa/secret, không dựa vào việc giấu thiết kế |
| e | **Separation of privilege** | Cơ chế cần "hai chìa khóa" để mở thì vững chắc hơn | MFA, phê duyệt hai người (ASVS v5.0.0-2.3.5) |
| f | **Least privilege** | *"Every program and every user of the system should operate using the least set of privileges necessary to complete the job."* | Tài khoản DB riêng theo service, IAM role tối thiểu, token có scope hẹp |
| g | **Least common mechanism** | Giảm tối thiểu cơ chế dùng chung giữa nhiều người dùng | Cô lập tenant, không chia sẻ cache/thư mục tạm giữa người dùng |
| h | **Psychological acceptability** | Giao diện người dùng phải dễ dùng để người dùng áp dụng cơ chế bảo vệ đúng cách | Passkey, cho phép dán mật khẩu/password manager (ASVS 6.2.7) |

Bài báo còn nêu **hai nguyên lý bổ sung** mà tác giả cho là áp dụng "không hoàn hảo" cho hệ thống máy tính: **Work factor** (so sánh chi phí vượt qua cơ chế với nguồn lực kẻ tấn công) và **Compromise recording** (ghi nhận đáng tin cậy khi đã xảy ra xâm phạm – tiền thân của audit log/detection).

Lưu ý: Saltzer & Schroeder **không** liệt kê "Defense in Depth", "Separation of Duties", "Zero Trust", "Shift-left" hay "Security by Default". "Separation of privilege" (S&S) khác "Separation of duties" (tách vai trò con người, quản trị). Nguyên lý "Open design" có cùng tinh thần với nguyên lý Kerckhoffs (1883), nhưng phần bài báo được đọc không nêu tên Kerckhoffs.

### 6.2. So sánh với nguyên lý của OWASP

OWASP Developer Guide, mục *Foundations → Principles of Security* ([devguide.owasp.org](https://devguide.owasp.org/en/02-foundations/03-security-principles/), [mã nguồn](https://github.com/OWASP/DevGuide/blob/main/docs/en/02-foundations/03-security-principles.md)) liệt kê: Security by Design, Security by Default, No security guarantee, Defense in Depth, Fail Safe, Least Privilege, Compartmentalize, Separation of Duties, Economy of Mechanism, Complete Mediation, Open Design, Least Common Mechanism, Psychological acceptability, Usability and Manageability, Secure the Weakest Link, Leveraging Existing Components.

| Saltzer & Schroeder (1975) | OWASP Developer Guide | Ghi chú |
|---|---|---|
| Economy of mechanism | Economy of Mechanism; Leveraging Existing Components | OWASP thêm: dùng lại thành phần đã được kiểm chứng |
| Fail-safe defaults | Fail Safe; Security by Default | OWASP mở rộng sang cấu hình mặc định an toàn |
| Complete mediation | Complete Mediation | Giữ nguyên |
| Open design | Open Design | Giữ nguyên |
| Separation of privilege | Separation of Duties | Gần nghĩa, nhưng S&S nói về cơ chế, OWASP nói về vai trò |
| Least privilege | Least Privilege; Compartmentalize | OWASP thêm phân vùng (compartment) |
| Least common mechanism | Least Common Mechanism | Giữ nguyên |
| Psychological acceptability | Psychological acceptability; Usability and Manageability | Giữ nguyên + khả năng quản trị |
| (Work factor, Compromise recording – bổ sung) | Defense in Depth; Secure the Weakest Link; No security guarantee | Nguyên lý hiện đại, không có trong danh sách 8 gốc |
| – | Security by Design | Tương ứng CISA Secure by Design và OWASP A06:2025 |

### 6.3. Security design patterns

Pattern là "giải pháp lặp lại cho vấn đề lặp lại"; OWASP A06:2025 khuyến nghị *"Establish and use a library of secure design patterns or paved-road components"*. Một số pattern dùng trực tiếp trong ví dụ ShopX:

| Pattern | Vấn đề | Giải pháp | Nguyên lý / Threat |
|---|---|---|---|
| **Policy Enforcement Point / API Gateway** | Kiểm tra xác thực, rate limit rải rác, dễ sót | Một điểm vào duy nhất làm authn, rate limit, schema validation; service phía sau vẫn kiểm tra authz | Complete mediation, Defense in depth / S, D |
| **Centralized Authorization (PDP/PEP)** | Logic phân quyền viết lặp trong từng handler | Tách Policy Decision Point (ví dụ OPA, Cedar) và gọi từ middleware; deny-by-default | Fail-safe defaults / E, I |
| **Backend-for-Frontend (BFF) cho SPA** | Lưu access token trong `localStorage` dễ bị XSS đánh cắp | BFF giữ token phía server, browser chỉ có cookie `HttpOnly` | Least privilege / S |
| **Server-side calculation / "never trust the client"** | Client gửi giá, quyền, trạng thái | Server tính lại từ dữ liệu tin cậy | Trust boundary / T |
| **Idempotency key + transaction** | Gửi trùng, race condition, replay | Mỗi thao tác thanh toán có khóa idempotency; khóa nghiệp vụ | T, R |
| **Tokenization / hosted payment fields** | Phạm vi PCI DSS lớn, rủi ro lộ thẻ | Thẻ chỉ đi tới PSP, server giữ token | Minimize attack surface / I |
| **Envelope encryption (DEK/KEK)** | Quản lý khóa mã hóa dữ liệu | DEK mã hóa dữ liệu, KEK trong KMS/HSM mã hóa DEK ([OWASP Cryptographic Storage CS](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html)) | I |
| **Secrets vault** | Secret trong code/biến môi trường | Vault/KMS, cấp phát động, xoay vòng | I, E |
| **Audit interceptor + append-only log sink** | Thiếu log, log bị sửa | Middleware ghi sự kiện bảo mật, gửi sang hệ thống tách biệt | Compromise recording / R |
| **Circuit breaker / bulkhead** | Phụ thuộc ngoài (PSP) chậm làm sập hệ thống | Ngắt mạch, cô lập tài nguyên, fail securely (không "fail open" ghi nhận đơn đã thanh toán) | Fail-safe / D (ASVS 16.5.2, 16.5.3) |
| **Step-up authentication** | Hành động nhạy cảm sau khi phiên đã cũ | Yêu cầu MFA/xác thực lại trước khi đổi email, địa chỉ, thanh toán lớn | Separation of privilege / S, E |
| **Tenant isolation** | Lộ dữ liệu giữa khách hàng (SaaS) | Cô lập theo tầng (DB schema/row-level security, khóa riêng) – OWASP A06:2025: *"Segregate tenants robustly by design throughout all tiers"* | Least common mechanism / I |

### 6.4. OWASP Top 10 – Insecure Design (A04:2021 → A06:2025)

- **Insecure Design** xuất hiện lần đầu là **A04:2021**. Trong **OWASP Top 10:2025** nó chuyển xuống **A06:2025** ([top10.owasp.org/2025](https://top10.owasp.org/2025)). Danh sách 2025: A01 Broken Access Control, A02 Security Misconfiguration, A03 Software Supply Chain Failures, A04 Cryptographic Failures, A05 Injection, A06 Insecure Design, A07 Authentication Failures, A08 Software or Data Integrity Failures, A09 Security Logging and Alerting Failures, A10 Mishandling of Exceptional Conditions.
- Thời điểm: bản release candidate được công bố **06/11/2025** tại OWASP Global AppSec, nhận góp ý đến 20/11/2025 ([Fastly](https://www.fastly.com/blog/new-2025-owasp-top-10-list-what-changed-what-you-need-to-know), [The Register 11/11/2025](https://www.theregister.com/2025/11/11/new_owasp_top_ten_broken/)); ngày phát hành bản cuối cùng **(chưa xác minh từ nguồn OWASP)**.
- A06:2025 ánh xạ **39 CWE**, tiêu biểu: CWE-256 (OWASP ghi "Unprotected Storage of Credentials"; tên hiện hành trên cwe.mitre.org là "Plaintext Storage of a Password"), CWE-269 (Improper Privilege Management), CWE-434 (Unrestricted Upload of File with Dangerous Type), CWE-501 (Trust Boundary Violation), CWE-522 (Insufficiently Protected Credentials) ([A06:2025](https://top10.owasp.org/2025/A06_2025-Insecure_Design/)).
- Biện pháp phòng ngừa OWASP nêu: dùng secure development lifecycle với chuyên gia AppSec; thư viện secure design pattern / paved-road component; **threat modeling cho phần quan trọng** (authentication, access control, business logic, luồng chính); dùng threat modeling như công cụ giáo dục; đưa ngôn ngữ và control bảo mật vào user story; kiểm tra tính hợp lý (plausibility check) ở mỗi tầng; viết unit/integration test chứng minh luồng quan trọng chống được threat model; tách tầng hệ thống/mạng theo mức phơi nhiễm; cô lập tenant.
- Kịch bản ví dụ của OWASP: khôi phục tài khoản bằng câu hỏi bí mật (ASVS 5.0 cấm – v5.0.0-6.4.2); đặt vé nhóm rạp chiếu phim bị lạm dụng đặt hàng trăm ghế; bot gom hàng (scalper).

---

## 7. Công cụ threat modeling: trạng thái hiện tại

Trạng thái kiểm tra ngày 23/12/2026 (GitHub API và trang chính thức).

| Công cụ | Loại | Trạng thái hiện tại | Ghi chú |
|---|---|---|---|
| **Microsoft Threat Modeling Tool** | Miễn phí, Windows, dựa trên DFD + STRIDE-per-element, có template Azure | Bản GA mới nhất **7.3.51110.1 – 10/11/2025**; bản trước đó 7.3.31026.3 (26/10/2023). Yêu cầu Windows 10 Anniversary Update+, .NET 4.7.1+ ([release notes](https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-releases)) | Tự sinh danh sách threat theo element; không chạy trên macOS/Linux |
| **OWASP Threat Dragon** | Mã nguồn mở, web + desktop (Electron), hỗ trợ STRIDE, LINDDUN, CIA, PLOT4ai... | Bản ổn định mới nhất **v2.6.2 (10/05/2026)**; đang có bản thử nghiệm v2.6.3-RC2; repo hoạt động (commit 12/2026) ([GitHub](https://github.com/OWASP/threat-dragon/releases)) | OWASP Lab project; lưu model dạng JSON, tích hợp GitHub/Bitbucket/GitLab |
| **OWASP pytm** | Threat-model-as-code bằng Python | Bản mới nhất **v1.4.1 (01/11/2026)**; v1.4.0 (06/07/2026); hoạt động ([GitHub](https://github.com/OWASP/pytm/releases)) | Mô tả hệ thống bằng code → sinh DFD, sequence diagram, báo cáo threat; dễ đưa vào CI |
| **Threagile** | Threat-model-as-code bằng YAML (Go), phân tích rủi ro tự động theo rule | Release mới nhất **v0.9.1 (30/07/2024)** (tag `stable` 20/11/2024); commit gần nhất **08/04/2026**; repo chưa archive nhưng **phát triển chậm** ([GitHub](https://github.com/Threagile/threagile)) | Sinh DFD, báo cáo PDF/Excel, rủi ro theo STRIDE |
| IriusRisk, ThreatModeler (thương mại), Threat Composer (AWS, mã nguồn mở) | Nền tảng | Không kiểm tra chi tiết trong tài liệu này | – |

Gợi ý cho đồ án môn học: dùng **Threat Dragon** (vẽ DFD, gắn threat thủ công) hoặc **pytm** (model-as-code, lưu cùng repo, review được qua PR).

---

## 8. Lựa chọn mật mã ở giai đoạn thiết kế

Nguyên tắc thiết kế: **không tự thiết kế thuật toán/giao thức**, dùng thư viện đã kiểm chứng (ASVS v5.0.0-11.2.1), thiết kế **crypto agility** – có thể thay thuật toán, độ dài khóa mà không viết lại hệ thống (11.2.2), lập **cryptographic inventory** (11.1.2), mọi primitive tối thiểu **128-bit security** (11.2.3).

### 8.1. Khuyến nghị thuật toán hiện hành

| Mục đích | Khuyến nghị | Nguồn |
|---|---|---|
| Mã hóa đối xứng | **AES**, khóa ≥ 128 bit (tốt nhất 256); mode xác thực **GCM** hoặc **CCM**; nếu không có, CTR/CBC + Encrypt-then-MAC; tránh ECB | [OWASP Cryptographic Storage CS](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html) |
| Bất đối xứng (cổ điển) | HPKE với **X25519** hoặc **P-256**; RSA chỉ khi cần tương thích: ≥ 2048 bit, padding OAEP, "plan to migrate" | OWASP Cryptographic Storage CS |
| Hậu lượng tử (trao đổi khóa) | **ML-KEM-768**, tốt nhất ở dạng **hybrid** chuẩn hóa (ví dụ X25519 + ML-KEM-768 trong TLS 1.3) | OWASP Cryptographic Storage CS; NIST IR 8547 (ML-KEM-768 là tham số mặc định khuyến nghị) |
| Số ngẫu nhiên | **CSPRNG** (`SecureRandom`, Python `secrets`, Node `crypto.randomBytes`, Go `crypto/rand`); token không đoán được ≥ 128 bit entropy | OWASP; ASVS 11.5.1, 7.2.3 |
| Quản lý khóa | Envelope encryption (DEK/KEK); khóa trong HSM / cloud KMS / Vault; không để trong mã nguồn, VCS hay biến môi trường; xoay vòng khi hết cryptoperiod hoặc nghi lộ | OWASP Cryptographic Storage CS; ASVS 13.3.1 |
| Kênh truyền | TLS 1.2 và 1.3 (ưu tiên 1.3), không fallback sang không mã hóa; mTLS nội bộ | ASVS 12.1.1, 12.2.1, 12.3.x |
| Hash | Không dùng MD5; SHA-1 bị NIST deprecated cho mọi ứng dụng còn lại và sẽ disallowed trong module FIPS sau 2030 | ASVS 11.4.1; NIST IR 8547 (chú thích 4) |

### 8.2. Lưu trữ mật khẩu (OWASP Password Storage Cheat Sheet)

Thứ tự ưu tiên và tham số tối thiểu ([OWASP Password Storage CS](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)):

| Thuật toán | Tham số tối thiểu (các cấu hình tương đương nhau) | Ghi chú |
|---|---|---|
| **Argon2id** (ưu tiên 1) | m=47104 (46 MiB), t=1, p=1 · **m=19456 (19 MiB), t=2, p=1** · m=12288 (12 MiB), t=3, p=1 · m=9216 (9 MiB), t=4, p=1 · m=7168 (7 MiB), t=5, p=1 | Hai cấu hình đầu không dùng với Argon2i |
| **scrypt** (khi không có Argon2id) | N=2^17 (128 MiB), r=8, p=1 · N=2^16 (64 MiB), r=8, p=2 · N=2^15 (32 MiB), r=8, p=3 · N=2^14 (16 MiB), r=8, p=5 · N=2^13 (8 MiB), r=8, p=10 | |
| **bcrypt** (hệ thống cũ) | work factor **≥ 10**, càng cao càng tốt trong giới hạn hiệu năng | Giới hạn **72 byte** đầu vào ở đa số implementation → giới hạn độ dài mật khẩu tương ứng |
| **PBKDF2** (khi cần FIPS-140) | **HMAC-SHA-256: 600.000** vòng · HMAC-SHA-512: 220.000 · HMAC-SHA-1: 1.400.000 (chỉ legacy) | Dùng khi bắt buộc FIPS-140 |

Bổ sung: **pepper** (secret dùng chung, lưu trong vault/HSM, không lưu cùng hash) là lớp defense-in-depth; mỗi mật khẩu có salt riêng (các thuật toán trên tự xử lý salt).

Chính sách mật khẩu theo **NIST SP 800-63B-4** (bản final công bố **07/2025**, document history ghi 31/07/2025 ([CSRC](https://csrc.nist.gov/pubs/sp/800/63/b/4/final))) – nội dung chi tiết sau **(chưa xác minh trực tiếp từ PDF, đối chiếu qua ASVS 5.0)**: tối thiểu 15 ký tự khi mật khẩu là yếu tố xác thực duy nhất (8 ký tự khi dùng kèm MFA); cho phép tối thiểu 64 ký tự; không áp quy tắc thành phần (hoa/thường/số/ký tự đặc biệt); không bắt đổi định kỳ; kiểm tra với danh sách mật khẩu bị lộ. ASVS 5.0 phản ánh các điểm này trong 6.2.1, 6.2.5, 6.2.9, 6.2.10, 6.2.12.

### 8.3. Mật mã hậu lượng tử: FIPS 203/204/205

NIST công bố phê duyệt ba chuẩn PQC đầu tiên ngày **13/08/2024** ([CSRC news](https://csrc.nist.gov/news/2024/postquantum-cryptography-fips-approved)):

| Chuẩn | Thuật toán | Loại | Gốc từ | Tham số (theo NIST IR 8547) |
|---|---|---|---|---|
| **FIPS 203** | **ML-KEM** – Module-Lattice-Based Key-Encapsulation Mechanism | Key encapsulation (trao đổi khóa) | CRYSTALS-KYBER | ML-KEM-512 / 768 / 1024 (category 1/3/5); **768 là mặc định khuyến nghị** |
| **FIPS 204** | **ML-DSA** – Module-Lattice-Based Digital Signature Algorithm | Chữ ký số | CRYSTALS-Dilithium | ML-DSA-44 / 65 / 87 |
| **FIPS 205** | **SLH-DSA** – Stateless Hash-Based Digital Signature Algorithm | Chữ ký số (dựa trên hash) | SPHINCS+ | SLH-DSA-SHA2/SHAKE-128/192/256 [s/f] |

Các chuẩn đang phát triển (theo NIST IR 8547, 10/2026): một FIPS chữ ký số dựa trên **FALCON** (thường gọi FN-DSA, dự kiến FIPS 206 – bản draft được NIST trình phê duyệt 28/08/2025; đến 12/2026 chưa tìm thấy bản final, **(chưa xác minh từ trang CSRC)**); FIPS cho **HQC-KEM** – HQC được chọn làm KEM dự phòng cho ML-KEM (NIST IR 8545). Ngoài ra LMS/HSS và XMSS/XMSS^MT (SP 800-208, chữ ký hash có trạng thái) cũng kháng lượng tử, phù hợp ký firmware/phần mềm.

### 8.4. Lộ trình NIST IR 8547 – loại bỏ RSA/ECC

- **NIST IR 8547 ipd** (bản nháp) công bố **12/11/2024**, góp ý đến 10/01/2025. **Bản Final công bố 27/10/2026** ([CSRC – ipd](https://csrc.nist.gov/pubs/ir/8547/ipd), [CSRC news 2026](https://csrc.nist.gov/news/2026/transition-to-pqc-standards-nist-ir-8547), [PDF final](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)).
- Lộ trình trong bản final (Bảng 2 và 4):

| Thuật toán dễ bị lượng tử tấn công | Tham số | Lộ trình |
|---|---|---|
| ECDSA, RSA (chữ ký – FIPS 186) | ≥ 112 bit security | **Deprecated sau 2030**, **Disallowed sau 2035** |
| EdDSA (FIPS 186) | ≥ 128 bit security | Deprecated sau 2030, Disallowed sau 2035 |
| Finite-field DH/MQV, ECDH/ECMQV (SP 800-56A), RSA key establishment (SP 800-56B) | ≥ 112 bit security | Deprecated sau 2030, Disallowed sau 2035 |

- Theo IR 8547 final: SP 800-57 Part 1 trước đây dự kiến disallow mọi scheme khóa công khai 112-bit từ 01/01/2031; nay thay bằng **deprecate toàn bộ thuật toán dễ bị lượng tử tấn công sau 2030 và disallow sau 2035** (mục tiêu 2035 của NSM-10). Chuẩn đối xứng mức 112-bit sẽ bị **disallowed năm 2030**.
- Với hệ thống liên bang Mỹ: Executive Order 14412 và OMB M-26-15 yêu cầu high value asset / high impact system chuyển sang PQC cho **key establishment trước 31/12/2030** và **chữ ký số trước 31/12/2031**; hỗ trợ **TLS 1.3 chậm nhất 02/01/2030**.
- Thuật ngữ (SP 800-131A): *Deprecated* = vẫn dùng được nhưng chủ dữ liệu phải chấp nhận rủi ro; *Disallowed* = không được dùng cho mục đích đó; *Legacy use* = chỉ dùng để xử lý dữ liệu đã được bảo vệ (giải mã, xác minh chữ ký cũ).

**Hệ quả cho thiết kế hôm nay (2026):** (1) lập cryptographic inventory; (2) dùng hybrid key exchange (X25519 + ML-KEM-768) cho kênh truyền dữ liệu cần bí mật lâu dài – chống tấn công *"harvest now, decrypt later"*; (3) thiết kế crypto agility để thay chữ ký RSA/ECDSA bằng ML-DSA/SLH-DSA; (4) mật mã đối xứng và hash (AES-256, SHA-256+) chịu ảnh hưởng ít hơn nhiều.

---

## 9. Checklist đầu ra của giai đoạn Yêu cầu & Thiết kế

- [ ] Danh sách asset và bảng phân loại dữ liệu (ASVS 14.1.1)
- [ ] Chọn level ASVS 5.0 (và MAS profile nếu có mobile), lọc chương áp dụng, chuyển thành backlog có ID `v5.0.0-x.y.z`
- [ ] Abuse/misuse case cho các luồng quan trọng (đăng nhập, khôi phục tài khoản, thanh toán, admin)
- [ ] Security user story / acceptance criteria / Definition of Done
- [ ] Security bug bar và SLA khắc phục được phê duyệt
- [ ] DFD có trust boundary; threat model theo STRIDE-per-element (+ LINDDUN nếu xử lý dữ liệu cá nhân); mỗi threat có mitigation, ASVS ID, CWE, test case
- [ ] Review kiến trúc theo nguyên lý Saltzer & Schroeder / OWASP, dùng secure design pattern đã chuẩn hóa
- [ ] Quyết định mật mã: thuật toán, tham số password hashing, quản lý khóa, cryptographic inventory, kế hoạch chuyển đổi PQC
- [ ] Threat model được lưu cùng repo (Threat Dragon JSON / pytm) và cập nhật khi thiết kế thay đổi

---

## 10. Nguồn tham khảo

**Chuẩn và hướng dẫn OWASP**
- OWASP ASVS (trang dự án, 5.0.0 – 30/05/2025): https://asvs.owasp.org/
- OWASP ASVS – mã nguồn 5.0 (chương, level, requirement): https://github.com/OWASP/ASVS/tree/master/5.0/en
- OWASP ASVS – releases: https://github.com/OWASP/ASVS/releases
- OWASP MASVS: https://mas.owasp.org/MASVS/ ; releases: https://github.com/OWASP/masvs/releases
- OWASP Top 10:2025: https://top10.owasp.org/2025 ; A06:2025 Insecure Design: https://top10.owasp.org/2025/A06_2025-Insecure_Design/
- OWASP Threat Modeling Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html
- OWASP Abuse Case Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Abuse_Case_Cheat_Sheet.html
- OWASP Password Storage Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html
- OWASP Cryptographic Storage Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html
- OWASP Developer Guide – Principles of Security: https://devguide.owasp.org/en/02-foundations/03-security-principles/
- OWASP Threat Dragon: https://github.com/OWASP/threat-dragon ; OWASP pytm: https://github.com/OWASP/pytm

**Threat modeling**
- Threat Modeling Manifesto: https://www.threatmodelingmanifesto.org/
- Hernan, Lambert, Ostwald, Shostack, "Uncover Security Design Flaws Using The STRIDE Approach", MSDN Magazine, 11/2006: https://learn.microsoft.com/en-us/archive/msdn-magazine/2006/november/uncover-security-design-flaws-using-the-stride-approach
- L. Osterman, "Threat Modeling Again, STRIDE per Element" (2007): https://learn.microsoft.com/en-us/archive/blogs/larryosterman/threat-modeling-again-stride-per-element
- D. LeBlanc, "DREADful" (08/2007): https://learn.microsoft.com/en-us/archive/blogs/david_leblanc/dreadful
- Microsoft SDL Security Bug Bar (Sample): https://learn.microsoft.com/en-us/security/engineering/security-bug-bar-sample
- Microsoft SDL: https://www.microsoft.com/en-us/securityengineering/sdl
- Microsoft Threat Modeling Tool release notes: https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-releases
- LINDDUN threat types: https://linddun.org/threat-types/ ; LINDDUN GO: https://linddun.org/go/
- VerSprite, "Understanding the 7 Stages of PASTA Threat Modeling": https://versprite.com/resources/blog/understanding-7-stages-pasta-threat-modeling/
- T. UcedaVélez, M. M. Morana, *Risk Centric Threat Modeling: Process for Attack Simulation and Threat Analysis*, Wiley, 2015.
- B. Schneier, "Attack Trees", Dr. Dobb's Journal, 12/1999: https://www.schneier.com/academic/archives/1999/12/attack_trees.html
- SEI, "Introducing OCTAVE Allegro" (CMU/SEI-2007-TR-012): https://www.sei.cmu.edu/library/introducing-octave-allegro-improving-the-information-security-risk-assessment-process/
- ThreatModeler, VAST: https://threatmodeler.com/glossary/vast-threat-methodology/
- MITRE CAPEC: https://capec.mitre.org/ ; MITRE ATT&CK versions: https://attack.mitre.org/resources/versions/ ; MITRE CWE: https://cwe.mitre.org/
- GitLab Handbook – Threat Modeling: https://handbook.gitlab.com/handbook/security/product-security/application-security/threat-modeling/
- Threagile: https://github.com/Threagile/threagile
- A. Shostack, *Threat Modeling: Designing for Security*, Wiley, 2014.

**Yêu cầu bảo mật**
- J. McDermott, C. Fox, "Using Abuse Case Models for Security Requirements Analysis", ACSAC 1999: https://www.acsac.org/1999/abstracts/wed-b-1030-john.html
- G. Sindre, A. L. Opdahl, "Eliciting security requirements with misuse cases", Requirements Engineering 10(1):34–44, 2005, doi:10.1007/s00766-004-0194-4.

**Nguyên lý thiết kế**
- J. H. Saltzer, M. D. Schroeder, "The Protection of Information in Computer Systems", Proc. IEEE 63(9), 1975: https://www.cs.virginia.edu/~evans/cs551/saltzer/

**Mật mã (NIST)**
- NIST, FIPS 203/204/205 approved (13/08/2024): https://csrc.nist.gov/news/2024/postquantum-cryptography-fips-approved
- NIST IR 8547 ipd (11/2024): https://csrc.nist.gov/pubs/ir/8547/ipd
- NIST IR 8547 Final (10/2026): https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf ; tin CSRC: https://csrc.nist.gov/news/2026/transition-to-pqc-standards-nist-ir-8547
- NIST SP 800-63B-4 (07/2025): https://csrc.nist.gov/pubs/sp/800/63/b/4/final

---

## Ghi chú kiểm định

- Ngày kiểm định: 23/12/2026 (kiểm định độc lập).
- Số khẳng định đã kiểm: khoảng 150. Gồm: 345 requirement và số requirement từng chương ASVS 5.0 (đếm lại trên mã nguồn), khoảng 65 ASVS ID được trích (nội dung và level), định nghĩa level và định dạng `v5.0.0-x.y.z`, các release ASVS/MASVS, MASVS-PRIVACY, Threat Modeling Manifesto, bảng STRIDE-per-element và ký hiệu DFD (MSDN 2006), tên 7 stage PASTA, LINDDUN GO (33 card), Schneier 1999, DREADful, SDL Bug Bar, nguyên lý OWASP DevGuide, OWASP Top 10:2025/A06 (39 CWE), 29 tên CWE và 12 tên CAPEC, CAPEC 3.9/559, ATT&CK v20.1, tham số Password Storage Cheat Sheet, NIST IR 8547 final (10/2026, bảng 2 và 4, mốc 2030/2035, EO 14412, OMB M-26-15, TLS 1.3 trước 02/01/2030), phiên bản Microsoft TMT, Threat Dragon, pytm, Threagile.
- Số lỗi đã sửa: 4 lỗi nội dung (trích dẫn tenant isolation trong A06; tên CWE-256; cách LeBlanc mô tả chồng chéo của STRIDE; ví dụ hối lộ trong attack tree của Schneier). Có thêm 4 chỗ bổ sung hoặc làm rõ: thông tin xuất bản Sindre & Opdahl (đã xác minh, bỏ nhãn "chưa xác minh"); LeBlanc đánh giá các yếu tố DREAD là hợp lý; thêm ASVS 3.3.4 (HttpOnly) vào T04; trạng thái FIPS 206.
- Còn chưa xác minh: ngày phát hành bản cuối OWASP Top 10:2025, số requirement PCI DSS 4.0 về script trên trang thanh toán, chi tiết LINDDUN MAESTRO, chi tiết NIST SP 800-63B-4 (mới chỉ đối chiếu qua ASVS).
- Cập nhật 24/12/2026: nguồn gốc STRIDE (Kohnfelder & Garg, 01/04/1999) đã được xác minh qua file 08 và 11.
