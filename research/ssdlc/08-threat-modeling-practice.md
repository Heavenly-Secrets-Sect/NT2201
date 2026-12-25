# Threat Modeling chuyên sâu: quy trình thực hành, phương pháp nâng cao, đánh giá rủi ro, công cụ

> Môn: An toàn ứng dụng và hệ thống – NT2201 (Cao học UIT)
> Tài liệu liên quan: [02-requirements-design.md](02-requirements-design.md), mục 4 (lý thuyết threat modeling), mục 5 (ví dụ ShopX) và mục 7 (công cụ). File này **không lặp lại** phần đã có ở 02 (Manifesto, ký hiệu DFD, STRIDE/STRIDE-per-element, PASTA, LINDDUN, attack tree, DREAD, OCTAVE, VAST, CAPEC/ATT&CK); chỉ dẫn link khi cần.
> Cập nhật: 23/12/2026. Tên, tác giả, năm, phiên bản và URL được đối chiếu với nguồn chính thức (link tại chỗ và ở mục [Nguồn tham khảo](#9-nguồn-tham-khảo)). Điều gì chưa đối chiếu được ghi **(chưa xác minh)**. Phần nào là tổng hợp hoặc khuyến nghị của người viết (không phải trích nguồn) thì ghi rõ.

---

## Mục lục

1. [Threat modeling trong thực tế](#1-threat-modeling-trong-thực-tế)
2. [Các phương pháp và kỹ thuật bổ sung](#2-các-phương-pháp-và-kỹ-thuật-bổ-sung)
3. [Đánh giá và ưu tiên rủi ro của threat](#3-đánh-giá-và-ưu-tiên-rủi-ro-của-threat)
4. [Thư viện threat và nguồn tri thức](#4-thư-viện-threat-và-nguồn-tri-thức)
5. [Threat modeling as code, công cụ và gamification](#5-threat-modeling-as-code-công-cụ-và-gamification)
6. [Đo lường, mô hình trưởng thành và anti-pattern](#6-đo-lường-mô-hình-trưởng-thành-và-anti-pattern)
7. [Nghiên cứu học thuật về threat modeling trong thực tế (2019–2026)](#7-nghiên-cứu-học-thuật-về-threat-modeling-trong-thực-tế-20192026)
8. [Tóm tắt cho người làm đồ án](#8-tóm-tắt-cho-người-làm-đồ-án)
9. [Nguồn tham khảo](#9-nguồn-tham-khảo)

---

## 1. Threat modeling trong thực tế

Khung lý thuyết là 4 câu hỏi của Threat Modeling Manifesto ([02 §4.1](02-requirements-design.md#41-threat-modeling-manifesto)). Adam Shostack gọi đây là **Four Question Framework** và ghi rằng "phần lớn các cách tiếp cận threat modeling hiện đại đều theo Four Question Framework" ([shostack.org](https://shostack.org/resources/threat-modeling); bản PDF: [The Four Question Framework](https://shostack.org/files/papers/The_Four_Question_Framework.pdf)). Ở trang của Shostack, câu 4 được viết là *"Did we do a good job?"*, còn Manifesto viết *"Did we do a good enough job?"*. Mục này bàn **cách vận hành** 4 câu hỏi đó trong một đội phát triển thật.

### 1.1. Khi nào làm threat modeling

| Thời điểm | Ví dụ kích hoạt | Mức độ đề xuất (người viết tổng hợp) |
|---|---|---|
| **Thiết kế hệ thống mới** | Sản phẩm mới, dịch vụ mới, kiến trúc mới | Threat model đầy đủ: DFD L0 + L1, STRIDE-per-element, có thể thêm LINDDUN nếu xử lý dữ liệu cá nhân |
| **Thay đổi lớn** | Đổi cơ chế xác thực, thêm tích hợp bên thứ ba, chuyển lên cloud, đổi mô hình multi-tenant, thêm tính năng LLM/agent | Cập nhật threat model hiện có, tập trung vào phần thay đổi và các trust boundary mới |
| **Theo sprint / feature** ("continuous threat modeling") | User story chạm vào xác thực, phân quyền, dữ liệu nhạy cảm, input từ bên ngoài, crypto, thanh toán | Một bộ câu hỏi nhanh ngay trong buổi refinement hoặc planning (5–15 phút), chỉ mở workshop riêng khi phát hiện rủi ro cao |
| **Sau sự cố / pentest / bug bounty** | Lỗ hổng cho thấy giả định thiết kế sai | Rà lại threat model: giả định nào sai, vì sao threat bị bỏ sót (đây chính là câu hỏi 4) |
| **Định kỳ** | Kiểm tra hàng năm cho hệ thống quan trọng | Đối chiếu threat model với kiến trúc thực tế (model drift) |

**Continuous threat modeling.** Ý tưởng là threat modeling **từng story/feature**, nhỏ và thường xuyên, thay cho một tài liệu lớn làm một lần. Cách làm này được Izar Tarandach (khi ở Autodesk) hệ thống hóa trong *Continuous Threat Modeling Handbook* ([GitHub Autodesk/continuous-threat-modeling](https://github.com/Autodesk/continuous-threat-modeling)) và trong sách *Threat Modeling: A Practical Guide for Development Teams* (Tarandach & Coles, O'Reilly, 11/2020). Nội dung chi tiết của handbook **(chưa xác minh)**. Cách này cũng khớp với Value 5 và Principle 2 của Manifesto ("continuous refinement over a single delivery", phù hợp với quy trình phát triển).

Ví dụ một bộ câu hỏi theo story (người viết soạn, dựa trên STRIDE và Four Question Framework):
1. Story này có thêm **entry point** mới không (API, form, file upload, webhook, message queue)?
2. Có **trust boundary** mới hoặc data flow mới đi qua trust boundary không?
3. Có chạm vào **xác thực, phân quyền, session, secret, crypto** không?
4. Có thu thập, lưu hoặc chia sẻ **dữ liệu cá nhân / dữ liệu nhạy cảm** mới không?
5. Có thêm **phụ thuộc bên thứ ba** (thư viện, SaaS, model AI) không?
6. Nếu kẻ tấn công kiểm soát hoàn toàn input của story này thì điều tệ nhất là gì?

Nếu có câu trả lời "có" cho câu 2, 3 hoặc 4, gắn nhãn `security-review` và cập nhật threat model.

### 1.2. Ai tham gia (vai trò)

Manifesto có pattern **Varied Viewpoints** và anti-pattern **Hero Threat Modeler**: threat modeling không phải việc một chuyên gia làm một mình ([02 §4.1](02-requirements-design.md#41-threat-modeling-manifesto)). Các vai trò thường có (người viết tổng hợp):

| Vai trò | Trách nhiệm trong threat modeling | Câu hỏi chính đóng góp |
|---|---|---|
| **Facilitator** (thường là security champion hoặc AppSec engineer) | Chuẩn bị, dẫn dắt, giữ timebox, đặt câu hỏi gợi mở, không "phán" | Cả 4 |
| **Kiến trúc sư / tech lead** | Trình bày kiến trúc, vẽ và sửa DFD, giải thích quyết định thiết kế | Q1 |
| **Developer** của thành phần | Biết chi tiết thực thi: framework, cách validate input, cách lưu secret | Q1, Q2, Q3 |
| **Product owner / business analyst** | Asset nào quan trọng với kinh doanh, mức chấp nhận rủi ro, ưu tiên backlog | Q1, Q3 (quyết định accept) |
| **Ops / SRE / platform** | Hạ tầng, mạng, IAM, logging, backup, triển khai | Q1, Q2 (D, R), Q3 |
| **QA / tester** | Biến threat thành test case, kiểm chứng mitigation | Q4 |
| **Privacy / DPO / pháp chế** (khi có dữ liệu cá nhân) | Nghĩa vụ pháp lý (GDPR, Nghị định 13/2023/NĐ-CP), LINDDUN | Q2, Q3 |
| **Scribe** (người ghi chép) | Ghi threat, giả định, quyết định, câu hỏi mở vào template hoặc công cụ | – |

Quy mô hợp lý cho một buổi là khoảng 4–8 người **(khuyến nghị của người viết, không phải chuẩn)**. Đông hơn thì nên chia nhóm theo từng phần của DFD.

### 1.3. Xác định phạm vi (scoping)

Phạm vi phải được ghi rõ trước buổi họp. Nếu không, buổi workshop dễ rơi vào anti-pattern **Tendency to Overfocus** (sa vào một chi tiết) hoặc **Perfect Representation** (cố vẽ DFD hoàn hảo). Các mục cần chốt:

- **In-scope / out-of-scope**: thành phần nào được phân tích. Thành phần out-of-scope (ví dụ IdP của bên thứ ba) được coi là external entity, kèm **giả định** về nó (ví dụ "PSP ký webhook bằng HMAC-SHA256").
- **Asset**: dữ liệu và chức năng cần bảo vệ, phân loại theo mức nhạy cảm (xem phân loại dữ liệu trong 02 §2.2).
- **Tác nhân đe dọa**: ai có động cơ (người dùng ẩn danh trên Internet, khách hàng gian lận, insider, đối tác bị xâm nhập...).
- **Giả định bảo mật** (security assumptions): những điều đang được coi là đúng, và **phải kiểm chứng được** về sau.
- **Ràng buộc**: tuân thủ (PCI DSS, Nghị định 13), ngân sách, thời hạn.
- **Mức chi tiết**: dừng ở DFD L1 hay đi xuống L2 cho các thành phần rủi ro cao.

### 1.4. Cấp độ DFD: context, L0, L1, L2

Ký hiệu DFD xem [02 §4.2](02-requirements-design.md#42-dfd-và-trust-boundary). Về **cách đánh số cấp độ**, các tài liệu không thống nhất. Một số nguồn gọi context diagram là "level 0". Bài MSDN 2006 (Hernan và cộng sự) dùng context diagram rồi level 1, level 2. Vì vậy, khi viết tài liệu nên ghi rõ quy ước đang dùng. Quy ước dùng trong file này:

| Cấp | Nội dung | Ví dụ ShopX ([02 §5](02-requirements-design.md#5-ví-dụ-threat-model-hoàn-chỉnh-web-app-có-đăng-nhập-và-thanh-toán)) | Dùng khi |
|---|---|---|---|
| **Context diagram (L0)** | Toàn bộ hệ thống là **một process**, cùng các external entity và các data flow vào/ra | `[Khách hàng] → (ShopX) ↔ [PSP]`, `(ShopX) → [SIEM]` | Họp với business, xác định phạm vi và trust boundary ngoài cùng |
| **L1** | Phân rã thành các process chính, data store, trust boundary bên trong | API Gateway, Auth, Order/Payment, PostgreSQL, Redis, Vault (DFD trong 02 §5.1) | Mức chuẩn cho STRIDE-per-element |
| **L2** | Phân rã một process L1 rủi ro cao thành các bước bên trong | Order/Payment: tính giá → tạo payment intent → nhận webhook → cập nhật trạng thái | Chỉ cho thành phần rủi ro cao, ví dụ luồng thanh toán |

Quy tắc thực hành (người viết tổng hợp từ MSDN 2006 và OWASP Threat Modeling Cheat Sheet): (1) mỗi data flow đi qua trust boundary phải có nhãn giao thức và dữ liệu; (2) không đi xuống L2 cho mọi thứ, chỉ cho chỗ có nhiều threat ở L1; (3) DFD phải được người làm ra hệ thống công nhận là "đúng" (đây là một tiêu chí của câu hỏi 4).

### 1.5. Tổ chức một buổi workshop threat modeling, từng bước

Quy trình dưới đây là **tổng hợp của người viết** từ OWASP Threat Modeling Process ([community.owasp.org](https://community.owasp.org/Threat_Modeling_Process): Scope your work → Determine threats → Determine countermeasures and mitigation → Assess your work), OWASP Threat Modeling Playbook và Four Question Framework. Các con số thời gian chỉ là gợi ý.

**A. Chuẩn bị (1–3 ngày trước)**

1. Facilitator gửi **mô tả phạm vi** (mục 1.3) và **bản nháp DFD L0/L1** (do tech lead vẽ) cho người tham dự.
2. Chọn kỹ thuật tìm threat phù hợp: STRIDE-per-element (mặc định), thêm LINDDUN GO nếu có dữ liệu cá nhân, bộ bài EoP hoặc Cornucopia nếu đội mới làm (mục 5.4).
3. Chuẩn bị **danh sách threat tham khảo**: CAPEC theo công nghệ, OWASP Top 10 liên quan, threat đã có từ threat model trước, lỗ hổng từ pentest gần nhất.
4. Đặt lịch **90–120 phút**. Nếu hệ thống lớn, tách thành nhiều buổi theo trust boundary.
5. Mở sẵn công cụ ghi chép (Threat Dragon, Threat Composer, hoặc template Markdown ở mục 1.6).

**B. Trong buổi workshop (ví dụ 120 phút)**

| Thời gian | Hoạt động | Câu hỏi | Ghi chú facilitation |
|---|---|---|---|
| 0–10' | Mở đầu: mục tiêu, phạm vi, quy tắc ("không đổ lỗi", "mọi ý tưởng đều được ghi") | – | Nhắc rằng mục tiêu là hiểu hệ thống, không phải chấm điểm đội |
| 10–35' | Tech lead trình bày DFD; cả nhóm sửa DFD **trực tiếp** | Q1 | Hỏi "dữ liệu này đi đâu tiếp?", "ai gọi được API này?". Đánh dấu trust boundary |
| 35–85' | Tìm threat: đi lần lượt qua từng phần tử (STRIDE-per-element), **ưu tiên data flow qua trust boundary** | Q2 | Timebox khoảng 5' mỗi phần tử. Ghi nhanh, chưa tranh luận mitigation. Ý tưởng lạc đề đưa vào "parking lot" |
| 85–110' | Với mỗi threat: đề xuất response (mitigate / eliminate / transfer / accept), ước lượng nhanh mức rủi ro (mục 3) | Q3 | Quyết định **accept** phải có người có thẩm quyền (product owner) |
| 110–120' | Tổng kết: threat ưu tiên cao, người chịu trách nhiệm, câu hỏi mở, lịch rà lại | Q4 | Hỏi nhanh: "Chúng ta có bỏ sót trust boundary nào không?" |

Kỹ thuật facilitation hữu ích (người viết tổng hợp):
- **Bắt đầu từ trust boundary**, vì threat tập trung ở đó ([02 §4.2](02-requirements-design.md#42-dfd-và-trust-boundary)).
- **"What would you do if you were the attacker?"**: để developer đóng vai kẻ tấn công (có thể dùng persona, xem Persona non Grata ở mục 2.3).
- **Tách tìm threat khỏi tìm giải pháp**: khi đang ở Q2 mà tranh luận cách sửa thì dễ mất thời gian và bỏ sót threat khác.
- **Parking lot**: ghi các câu hỏi cần hỏi thêm người ngoài buổi họp, tránh kẹt.
- **Đảm bảo mọi người lên tiếng**: hỏi trực tiếp QA và ops, vì họ thường thấy những threat mà developer bỏ qua (D, R).

**C. Đầu ra (trong 1–2 ngày sau)**

1. DFD đã sửa (lưu cùng repo hoặc trong công cụ).
2. Danh sách threat theo template (mục 1.6), có ID, mức rủi ro và response.
3. **Ticket trong backlog** cho mỗi mitigation (mục 1.7). Ticket gắn ID threat.
4. Danh sách **giả định** và **câu hỏi mở**, mỗi mục có người chịu trách nhiệm.
5. Các rủi ro được **accept** đưa vào risk register (mục 3.6), có người ký và ngày rà lại.
6. Security test case (dẫn tới ASVS requirement), theo chuỗi truy vết trong [02 §4.10](02-requirements-design.md#410-capec-và-mitre-attck-trong-threat-modeling).

### 1.6. Mẫu tài liệu threat model (template)

Template dưới đây là tổng hợp của người viết. Các trường dựa trên nội dung tối thiểu mà trang OWASP Threat Modeling liệt kê (mô tả đối tượng, **giả định có thể kiểm chứng hoặc chất vấn sau này**, threat, hành động giảm thiểu, cách kiểm chứng ([community.owasp.org/Threat_Modeling](https://community.owasp.org/Threat_Modeling))) và cấu trúc "Threat Model Information" của OWASP Threat Modeling Process.

**Phần A: Thông tin chung**

| Trường | Ví dụ |
|---|---|
| Tên hệ thống / phiên bản threat model | ShopX Checkout, TM v1.3 |
| Chủ sở hữu (owner) | Tech lead đội Payment |
| Người tham gia, ngày workshop | ... |
| Phạm vi (in / out of scope) | In: API GW, Order/Payment, DB. Out: PSP (external entity) |
| Liên kết | Repo, ADR, ticket epic, DFD (file `.json`/`.py`/`.yaml`) |
| Commit / release áp dụng | `a1b2c3d` / release 2026.12 |
| Ngày rà lại tiếp theo | 2027-03-31 hoặc khi có thay đổi lớn |

**Phần B: Mô hình hệ thống**: DFD (context, L1, L2 nếu có), danh sách asset, entry point, trust level, external dependency.

**Phần C: Giả định và phụ thuộc**

| ID | Giả định | Cách kiểm chứng | Owner | Trạng thái |
|---|---|---|---|---|
| AS-01 | PSP ký mọi webhook bằng HMAC-SHA256, có timestamp | Đọc tài liệu PSP, viết integration test | Dev Payment | Đã kiểm chứng |
| AS-02 | Chỉ API Gateway được truy cập Internet | Kiểm tra security group bằng IaC scan | SRE | Mở |

**Phần D: Danh sách threat**

| Trường | Mô tả |
|---|---|
| Threat ID | `TM-PAY-007` (ổn định qua các phiên bản, không đánh lại số) |
| Phần tử DFD | DF10 webhook `payment_succeeded` (PSP → GW) |
| Loại | STRIDE: S, T. Có thể thêm LINDDUN, ATT&CK technique |
| Mô tả (threat statement) | "Kẻ tấn công trên Internet biết URL webhook có thể gửi callback giả `payment_succeeded`, dẫn đến đơn hàng được đánh dấu đã thanh toán mà không có tiền, ảnh hưởng tới tính toàn vẹn của đơn hàng và doanh thu." (theo grammar của Threat Composer, mục 5.3) |
| Tham chiếu | CAPEC, CWE (ví dụ CWE-345 Insufficient Verification of Data Authenticity), ASVS requirement |
| Likelihood / Impact / Risk | Theo OWASP Risk Rating hoặc ma trận (mục 3) |
| Response | Mitigate / Eliminate / Transfer / Accept |
| Mitigation | Kiểm tra chữ ký HMAC, timestamp và nonce; đối soát với API PSP trước khi giao hàng |
| Ticket | `PAY-1234` |
| Trạng thái | Open / In progress / Mitigated / Accepted / False positive (tương tự các trạng thái của Threagile, mục 5.2) |
| Kiểm chứng (Q4) | Test case `test_webhook_rejects_bad_signature`, kết quả pentest |

**Phần E: Câu hỏi mở và parking lot.** **Phần F: Lịch sử thay đổi (changelog).**

### 1.7. Giữ threat model "sống"

Anti-pattern phổ biến nhất trong thực tế là threat model "chết" ngay sau buổi workshop. Nghiên cứu tại các tổ chức Hà Lan (Verreydt và cộng sự, SOUPS 2024, mục 7) cũng nêu **follow-up** là một trong các khó khăn chính. Các biện pháp:

1. **Version hóa**: lưu threat model trong cùng repo với code (`docs/threat-model/` hoặc file `tm.py`/`threagile.yaml`/`*.tc.json`), review qua pull request. Đánh số phiên bản threat model và ghi commit áp dụng.
2. **Gắn với backlog**: mỗi mitigation là một ticket có nhãn (`threat-model`, `TM-PAY-007`). Ticket dẫn ngược về threat ID, và threat dẫn tới ticket.
3. **Definition of Done**: story có nhãn `security-review` chỉ được "done" khi threat model đã cập nhật. Đây cũng là capability *Definition of Done* trong Threat Modeling Capabilities (mục 2.12).
4. **Trigger cập nhật**: thay đổi file IaC, thêm route API, thêm dependency mới. Có thể tự động nhắc qua CI. pytm có tùy chọn `--stale_days` để đo threat model đã cũ bao nhiêu ngày so với mã nguồn (README pytm, mục 5.1).
5. **Rà lại định kỳ** các rủi ro đã accept (ngày hết hạn trong risk register).
6. **Phản hồi ngược từ sự cố, pentest, bug bounty**: mỗi lỗ hổng thiết kế tìm thấy sau release là dữ liệu cho câu hỏi 4 ("vì sao threat model không thấy nó?").

### 1.8. Tiêu chí "đủ tốt" (câu hỏi 4)

Shostack mô tả câu hỏi 4 là **kiểm chứng**: mô hình có khớp với cái đã xây dựng không, mỗi threat đã được xử lý chưa, và có test để phát hiện từng vấn đề không ([shostack.org](https://shostack.org/resources/threat-modeling)). Danh sách kiểm tra (người viết cụ thể hóa):

- [ ] DFD được đội phát triển xác nhận là phản ánh đúng hệ thống hiện tại (không có data store "mồ côi", không có data flow không rõ nhãn).
- [ ] Mọi data flow qua trust boundary đã được xét ít nhất T, I, D. Mọi process đã được xét đủ STRIDE (theo tiêu chí kết thúc trong [02 §4.3](02-requirements-design.md#43-stride-và-stride-per-element)).
- [ ] Mỗi threat có **một** response rõ ràng và người chịu trách nhiệm. Không còn threat "đang thảo luận" quá hạn.
- [ ] Mỗi mitigation có ticket. Mỗi accept có người có thẩm quyền ký và có ngày hết hạn.
- [ ] Mỗi giả định có cách kiểm chứng.
- [ ] Có security test (tự động hoặc thủ công) cho các threat rủi ro cao.
- [ ] Có ít nhất một góc nhìn không phải developer (ops, QA, privacy) đã tham gia.
- [ ] Threat model có ngày rà lại hoặc trigger cập nhật.

Shostack cũng lập luận rằng các phương pháp **nhanh và rẻ** có giá trị bị đánh giá thấp: làm một threat model nhẹ tốt hơn nhiều so với không làm gì. Xem whitepaper *Fast, Cheap and Good: An Unusual Tradeoff Available in Threat Modeling* (Shostack + Associates, 12/2021) ([PDF](https://adam.shostack.org/files/papers/Fast-Cheap-and-Good.pdf)) và bài *"Nothing Is Good Enough: Fast and Cheap Are Undervalued as Influencers of Security Tool Adoption"* trên IEEE Security & Privacy 21(1), tr. 78–83, 01/2023 (DOI 10.1109/MSEC.2022.3223551, theo Crossref; preprint arXiv:2301.03593).

---

## 2. Các phương pháp và kỹ thuật bổ sung

Báo cáo của SEI *Threat Modeling: A Summary of Available Methods* (Shevchenko, Chick, O'Riordan, Scanlon, Woody, SEI/CMU, 2018; [SEI library](https://www.sei.cmu.edu/library/threat-modeling-a-summary-of-available-methods)) điểm qua 12 phương pháp và kết luận rằng **không có phương pháp nào tốt hơn hẳn**: nên chọn theo nhu cầu và mối quan tâm của dự án. Các mục dưới đây bổ sung những phương pháp chưa có trong [02 §4](02-requirements-design.md#4-threat-modeling).

### 2.1. Trike

- **Tác giả, năm:** *Trike v1 Methodology Document [Draft]*, Michael Eddington, Brenda Larcom, Eleanor Saitta, 20/07/2005 (thứ tự tác giả và ngày chính xác **chưa xác minh** từ bản gốc; nhiều nguồn trích theo thứ tự Saitta, Larcom, Eddington; [trike.sourceforge.net/papers](http://trike.sourceforge.net/papers/); website dự án ghi octotrike.org). Ghi chú: thông báo năm 2005 trên mailing list WebAppSec ghi tên tác giả thứ ba là "Paul Saitta", còn trang dự án hiện nay ghi "Eleanor Saitta".
- **Định hướng:** lấy **quản lý rủi ro** và góc nhìn **phòng thủ** làm trung tâm, mức hình thức hóa và tự động hóa cao.
- **Requirements model:** liệt kê **actor**, **asset**, và **actor-asset-action matrix**. Mỗi ô của ma trận chia theo 4 hành động **CRUD** (create, read, update, delete), và mỗi hành động được đánh dấu là cho phép, không cho phép, hoặc cho phép có điều kiện (rule).
- **Implementation model:** DFD kèm use flow.
- **Sinh threat tự động:** trong Trike v1, threat chỉ có **hai loại**: **denial of service** (actor hợp lệ không thực hiện được hành động được phép) và **elevation of privilege** (thực hiện được hành động bị cấm, hoặc vượt quá điều kiện). Mỗi threat sau đó được mở rộng thành **attack tree/attack graph** và phân tích rủi ro (theo tài liệu v1).
- **Trạng thái:** trang dự án mô tả v1 (white paper), v1.5 (một phần trong spreadsheet, thêm HAZOP và security objective), v2 chưa có tài liệu. Dự án gần như không còn phát triển **(nhận định của người viết dựa trên website)**.
- **Khi nào dùng:** khi cần một mô hình yêu cầu phân quyền rõ ràng (ma trận actor × asset × CRUD). Ý tưởng ma trận CRUD rất hữu ích để kiểm tra lỗi **broken access control** ngay ở giai đoạn thiết kế.

**Ví dụ ma trận actor-asset-action (rút gọn, ShopX):**

| Asset \ Actor | Khách vãng lai | Khách hàng (owner) | Nhân viên CSKH | Admin |
|---|---|---|---|---|
| Đơn hàng | C: ✗ R: ✗ U: ✗ D: ✗ | C: ✓ R: ✓ (của mình) U: ✓ (khi chưa thanh toán) D: ✗ | C: ✗ R: ✓ U: ✓ (trạng thái giao hàng) D: ✗ | C: ✗ R: ✓ U: ✓ D: ✓ (có audit log) |
| Hồ sơ cá nhân | C: ✓ (đăng ký) | R/U: ✓ (của mình) | R: ✓ (che một phần) | R/U/D: ✓ |

Mỗi ô "✗" sinh ra một threat EoP tiềm năng (ví dụ IDOR: khách hàng A đọc đơn hàng của B). Mỗi ô "✓" sinh ra một threat DoS tiềm năng (khách hàng hợp lệ không đặt được hàng).

### 2.2. hTMM: Hybrid Threat Modeling Method (SEI)

- **Nguồn:** Nancy R. Mead, Forrest Shull, Krishnamurthy Vemuru, Ole Villadsen, *A Hybrid Threat Modeling Method*, technical note CMU/SEI-2018-TN-002, 03/2018 ([SEI library](https://www.sei.cmu.edu/library/a-hybrid-threat-modeling-method/); blog Mead & Shull, 23/04/2018 ([SEI blog](https://sei.cmu.edu/blog/the-hybrid-threat-modeling-method/))).
- **Bối cảnh:** SEI so sánh STRIDE, Security Cards và Persona non Grata trên cùng các tình huống (bảo trì máy bay, đàn drone). Kết quả: **PnG** cho ít false positive và nhất quán hơn giữa các nhóm, nhưng chỉ tìm được một phần các loại threat. **Security Cards** tìm được gần như mọi loại threat nhưng nhiều false positive.
- **Các bước** (theo blog SEI):
  1. Xác định hệ thống: chạy bước 1–3 của **SQUARE** (thống nhất định nghĩa; mục tiêu kinh doanh, asset, mục tiêu bảo mật; thu thập tài liệu).
  2. Dùng **Security Cards** để tạo tập threat ban đầu lớn, với người dùng, kỹ sư và chuyên gia bảo mật.
  3. **Tỉa**: loại các tấn công không có PnG hợp lý hoặc không có attack vector thực tế. Viết **misuse case** cho các tấn công còn lại.
  4. Tổng hợp bằng công cụ: actor, mục đích, mục tiêu, hành động, kết quả, impact (high/medium/low), loại threat.
  5. Chuyển sang đánh giá rủi ro chính thức và phương pháp yêu cầu bảo mật (ví dụ SQUARE).
- **Nhận xét:** Shostack phê bình hTMM thiếu bước "how did we do" (câu hỏi 4) và bước kiểm tra chéo ([shostack.org](https://shostack.org/resources/threat-modeling)).

### 2.3. Persona non Grata (PnG)

- **Nguồn:** Jane Cleland-Huang, *"How Well Do You Know Your Personae Non Gratae?"*, **IEEE Software** 31(4), 07–08/2014, tr. 28–31, DOI 10.1109/MS.2014.85. Có phần mở rộng crowdsourcing PnG (Mead, Shull, Spears, Hiebl, Weber, Cleland-Huang, hội nghị RE 2017).
- **Ý tưởng:** tương tự **persona** trong UX nhưng là **người dùng không mong muốn**: mô tả mục tiêu, động cơ, kỹ năng và cách tấn công của họ. Từ đó suy ra misuse case và security requirement.
- **Ví dụ PnG (ShopX):**

> **"Minh – kẻ gian lận khuyến mãi"**: 22 tuổi, rành web cơ bản, dùng Burp Suite bản miễn phí, tham gia nhóm "săn sale" trên mạng xã hội. **Mục tiêu:** mua hàng giá thấp hơn niêm yết hoặc dùng một mã giảm giá nhiều lần. **Kỹ thuật:** sửa request, gửi song song nhiều request (race condition), tạo nhiều tài khoản bằng email tạm. **Điều Minh không làm:** không khai thác lỗ hổng bộ nhớ, không tấn công hạ tầng. → Sinh ra misuse case "dùng lại mã giảm giá bằng race condition" và các requirement: khóa idempotency, ràng buộc unique ở DB, giới hạn theo thiết bị.

- **Khi nào dùng:** khi đội có nền tảng UX/product, hoặc cần giải thích rủi ro cho business. Kết hợp tốt với abuse case ([02 §2.3](02-requirements-design.md#23-abuse-case-và-misuse-case)).

### 2.4. Security Cards (University of Washington)

- **Tác giả, năm:** Tamara Denning, Batya Friedman, Tadayoshi Kohno, University of Washington (Security and Privacy Research Lab và Value Sensitive Design Research Lab), 2013 ([securitycards.cs.washington.edu](https://securitycards.cs.washington.edu)). Có poster tại IEEE S&P 2014.
- **Cấu trúc:** **42 lá** chia theo **4 chiều**: **Human Impact**, **Adversary's Motivations**, **Adversary's Resources**, **Adversary's Methods**. Mặt trước có tiêu đề và hình, mặt sau có giải thích và câu hỏi gợi ý. Giấy phép CC BY-NC-ND 3.0.
- **Đặc điểm:** mục tiêu là **brainstorm rộng**, gồm cả tác động tới con người (ví dụ an toàn thân thể, quan hệ xã hội) chứ không chỉ CIA. Phù hợp cho hệ thống IoT, y tế, hệ thống mới chưa có catalog threat.

### 2.5. STRIDE-LM

- **Nội dung:** STRIDE cộng thêm **Lateral Movement (LM)**: mở rộng ảnh hưởng sau khi đã xâm nhập một thành phần (thường dựa vào EoP). Biến thể này nhấn mạnh **phân vùng mạng, least privilege giữa các service, và kiểm soát danh tính máy**.
- **Nguồn gốc:** được gán cho **Lockheed Martin**, qua whitepaper *"A Threat-Driven Approach to Cyber Security"* (Muckin & Fitch, Lockheed Martin) **(chưa xác minh từ tài liệu gốc; thông tin chỉ có từ nguồn thứ cấp và slide hội nghị của các tác giả)**.
- **Ví dụ:** Order Service bị RCE → dùng service account có quyền đọc toàn bộ bucket S3 và gọi Auth Service nội bộ không có mTLS. Biện pháp: mTLS giữa service, IAM role theo từng service, network policy (Kubernetes), không chia sẻ secret giữa service.

### 2.6. Quantitative Threat Modeling Method

- **Nguồn:** Bradley Potteiger, Gonçalo Martins, Xenofon Koutsoukos, *"Software and Attack Centric Integrated Threat Modeling for Quantitative Risk Assessment"*, **HotSoS '16** (Symposium and Bootcamp on the Science of Security), ACM, 04/2016, tr. 99–108, DOI 10.1145/2898375.2898390. Báo cáo SEI 2018 gọi cách tiếp cận này là "Quantitative TMM".
- **Ý tưởng:** kết hợp góc nhìn **software-centric** (STRIDE theo thành phần) và **attack-centric**: *component attack tree* cho threat trong từng thành phần và *system attack graph* cho tấn công nhiều bước qua nhiều thành phần. Lá của cây được chấm điểm bằng **CVSS** để định lượng, và dùng **ADTool** để lan truyền rủi ro. Case study: mạng truyền thông đường sắt.
- **Khi nào dùng:** hệ thống cyber-physical, cần định lượng có cấu trúc. Nặng và cần chuyên gia.

### 2.7. Cyber Kill Chain và Unified Kill Chain trong threat modeling

- **Cyber Kill Chain (Lockheed Martin):** Eric M. Hutchins, Michael J. Cloppert, Rohan M. Amin, *"Intelligence-Driven Computer Network Defense Informed by Analysis of Adversary Campaigns and Intrusion Kill Chains"*, 2011 (trình bày tại 6th International Conference on Information Warfare and Security (ICIW) 2011; in trong *Leading Issues in Information Warfare & Security Research* Vol. 1). 7 giai đoạn: **Reconnaissance → Weaponization → Delivery → Exploitation → Installation → Command and Control (C2) → Actions on Objectives**. Tư tưởng chính: chỉ cần **cắt đứt một mắt xích** là chặn được cả chuỗi. Đối với mỗi giai đoạn, bài báo đề xuất ma trận hành động của bên phòng thủ (*detect, deny, disrupt, degrade, deceive, destroy*).
- **Unified Kill Chain (UKC):** Paul Pols (luận văn executive master Cyber Security, Leiden University; cùng Fox-IT), white paper 12/2017, cập nhật trên [unifiedkillchain.com](https://www.unifiedkillchain.com/) (ghi "released under GNU GPL v2 in 2021"). Gồm **18 giai đoạn** (bắt đầu bằng Reconnaissance, kết thúc bằng Objectives), kết hợp Cyber Kill Chain và MITRE ATT&CK, nhóm thành 3 pha lớn: **Getting In – Hacking Through – Taking It Out**. Danh sách đầy đủ 18 giai đoạn ở bản mới nhất **(chưa đối chiếu trực tiếp)**.
- **Dùng trong threat modeling:** kill chain không thay STRIDE ở mức phần tử, mà bổ sung **góc nhìn chuỗi tấn công nhiều bước**: với mỗi threat STRIDE quan trọng, hỏi "kẻ tấn công cần làm gì *trước* và *sau* bước này?", rồi đặt control ở nhiều mắt xích (defense in depth). Rất hữu ích ở Q3 để kiểm tra **detection** cho các giai đoạn sau Exploitation, điều mà threat model thiết kế hay bỏ qua.

### 2.8. Attack-Defense Trees và ADTool

- **Hình thức hóa:** Barbara Kordy, Sjouke Mauw, Saša Radomirović, Patrick Schweitzer, *"Attack–defense trees"*, **Journal of Logic and Computation**, bản online 2012, in 2014. Attack-defense tree mở rộng attack tree của Schneier ([02 §4.6](02-requirements-design.md#46-attack-trees-bruce-schneier)) bằng **nút phòng thủ** (countermeasure). Mỗi nút có thể có con thuộc loại ngược lại: tấn công → phòng thủ → tấn công vượt phòng thủ...
- **Công cụ:** **ADTool** (Kordy, Kordy, Mauw, Schweitzer, *"ADTool: Security Analysis with Attack–Defense Trees"*, **QEST 2013**, LNCS 8054, tr. 173–176), mã nguồn mở, University of Luxembourg ([satoss.uni.lu/software/adtool](https://satoss.uni.lu/software/adtool/)). Hỗ trợ vẽ cây và **tính toán định lượng** theo nhiều "domain" (chi phí, xác suất, thời gian, kỹ năng...).
- **Nghiên cứu liên quan:** Schiele và cộng sự, *"A limited technical background is sufficient for attack-defense tree acceptability"*, USENIX Security 2025 (thí nghiệm người dùng; nội dung chi tiết **chưa xác minh**).

**Ví dụ (nối tiếp attack tree "Giả mạo xác nhận thanh toán" ở 02 §4.6):**

```
[AND] Giả mạo xác nhận thanh toán                      (tấn công)
 ├─ Biết URL webhook /payment/callback                   (tấn công)
 │    └─ ⊘ URL webhook chứa secret path ngẫu nhiên        (phòng thủ, yếu: lộ qua log)
 └─ [OR] Vượt kiểm tra chữ ký
      ├─ Server không kiểm tra HMAC                        (tấn công)
      │    └─ ⊘ Bắt buộc kiểm tra HMAC-SHA256              (phòng thủ)
      │         └─ Lộ webhook secret qua repo/CI log       (tấn công vượt phòng thủ)
      │              └─ ⊘ Secret trong vault + secret scanning (phòng thủ)
      └─ Replay callback cũ                               (tấn công)
           └─ ⊘ Kiểm tra timestamp ±5 phút + nonce đã dùng (phòng thủ)
 ⊘ (gốc) Đối soát trạng thái với API PSP trước khi giao hàng (phòng thủ, chặn cả cây)
```

Bài học: phòng thủ ở **gốc** (đối soát server-to-server) vô hiệu hóa cả nhánh, nên đáng giá hơn nhiều phòng thủ ở lá.

### 2.9. NIST SP 800-154 (data-centric system threat modeling)

- **Tên:** *Guide to Data-Centric System Threat Modeling*, Murugiah Souppaya (NIST), Karen Scarfone (Scarfone Cybersecurity).
- **Trạng thái hiện tại (kiểm tra 23/12/2026):** vẫn là **Initial Public Draft** (03/2016, hạn góp ý 15/04/2016). CSRC có **Planning Note ngày 23/01/2025: "NIST plans to finalize this publication"**, nhưng đến nay **chưa có bản final** ([CSRC](https://csrc.nist.gov/pubs/sp/800/154/ipd)).
- **Định nghĩa:** threat modeling hướng dữ liệu là một dạng **đánh giá rủi ro**, mô hình hóa cả phía tấn công và phía phòng thủ **cho một tập dữ liệu được chọn** trong hệ thống.
- **4 bước:** (1) Identify and characterize the system and data of interest; (2) Identify and select the attack vectors to be included in the model; (3) Characterize the security controls for mitigating the attack vectors; (4) Analyze the threat model.
- **Ví dụ:** dữ liệu quan tâm là "số điện thoại và địa chỉ khách hàng" → liệt kê mọi nơi dữ liệu nằm (DB, backup, log, máy CSKH, file export Excel), mọi trạng thái (lưu trữ, truyền, xử lý), attack vector cho từng vị trí (ví dụ đánh cắp laptop CSKH), control hiện có, và chi phí/hiệu quả của control bổ sung.
- **Khi nào dùng:** khi tài sản chính là **dữ liệu** (ví dụ phục vụ Nghị định 13/2023), bổ sung cho cách nhìn theo phần mềm (STRIDE) và theo privacy (LINDDUN).

### 2.10. OWASP Threat Modeling Process và OWASP Threat Modeling Playbook

- **OWASP Threat Modeling Process** ([community.owasp.org/Threat_Modeling_Process](https://community.owasp.org/Threat_Modeling_Process)): hiện được gắn nhãn **"(Historical)"**. Quy trình 4 bước: **Scope your work → Determine threats → Determine countermeasures and mitigation → Assess your work**, có mẫu "Threat Model Information", external dependency, entry/exit point, asset, trust level, DFD, danh sách STRIDE và một mô hình rủi ro định tính. Thực chất đây là 4 câu hỏi diễn đạt theo dạng quy trình.
- **OWASP Threat Modeling Playbook (OTMP)** ([owasp.org/projects/threat-modeling-playbook-otmp](https://owasp.org/projects/threat-modeling-playbook-otmp); [GitHub Toreon/threat-model-playbook](https://github.com/Toreon/threat-model-playbook)): do Toreon soạn rồi đóng góp cho OWASP, project leader là Sebastien Deleersnyder. Là **incubator project**, giấy phép CC BY-SA 4.0. Playbook tập trung vào **cấp tổ chức** (cách xây dựng văn hóa và chương trình threat modeling), chịu ảnh hưởng của OWASP SAMM và đánh giá trưởng thành theo 3 mức.
- Ngoài ra còn có **OWASP Threat Modeling Cheat Sheet** và **OWASP Developer Guide**, chương Threat modeling ([devguide.owasp.org](https://devguide.owasp.org/en/04-design/01-threat-modeling/01-threat-modeling)).

### 2.11. Shostack Four Question Framework

Đã trình bày ở mục 1. Điểm cần nhấn mạnh (theo [shostack.org](https://shostack.org/resources/threat-modeling)):
- Đây là **khung** (framework), không phải phương pháp. Mọi phương pháp khác (STRIDE, PASTA, attack tree, LINDDUN...) là **kỹ thuật** để trả lời một hoặc nhiều câu hỏi. Ví dụ: DFD cho Q1; STRIDE, PnG, kill chain cho Q2; DREAD, CVSS, OWASP Risk Rating cho phần ưu tiên của Q3.
- Shostack liệt kê bốn kiểu response cho Q3: **mitigate, eliminate, transfer, accept**, và lưu ý chúng giống chiến lược quản lý rủi ro nhưng **không đồng nhất** với quản lý rủi ro (mục 3.6).
- Các lỗi hay gặp mà Shostack nêu: nhầm **sơ đồ** với toàn bộ threat model; nhầm hình thức với chức năng; áp một kỹ thuật cho mọi tình huống ("one-size-fits-all"); đồng nhất threat modeling với quản lý rủi ro.

### 2.12. Threat Modeling Capabilities

- **Là gì:** tài liệu đi kèm Threat Modeling Manifesto, do cùng nhóm tác giả soạn (15 tác giả, gồm Kim Wuyts, Matthew Coles, Sarah-Jane Madden, Avi Douglen, Zoe Braiterman, Izar Tarandach, Adam Shostack, Robert Hurlbut, Irene Michlin, Stephen de Vries, Fraser Scott, Sebastien Deleersnyder, Jonathan Marcil, Brook S.E. Schoenfield, Chris Romeo), đăng tại [threatmodelingmanifesto.org/capabilities](https://threatmodelingmanifesto.org/capabilities). Trang này ghi dự án "diễn ra trong phần lớn năm 2023" và không ghi số phiên bản. Shostack công bố trên blog ([shostack.org/blog/threat-modeling-capabilities](https://shostack.org/blog/threat-modeling-capabilities)). Năm phát hành là **2024** theo nguồn thứ cấp (trang chính không ghi ngày cụ thể). Như vậy câu trả lời cho câu hỏi trong đề bài là: **Capabilities thuộc nhóm Threat Modeling Manifesto** (Shostack là một trong các đồng tác giả), không phải sản phẩm riêng của Shostack + Associates.
- **Nội dung:** **38 capability** trong **7 process area**: Strategy (3), Education (6), Creating Threat Models (12), Acting on Threat Models (4), Communications (5), Measurement (3), Program Management (5). Ví dụ capability: *Life Cycle Integration*, *Continuous Changes*, *Change Control*, *Tool Assisted Process*, *Definition of Done*, *Risk Management*, *Value Assessment*, *Quantified Risk Management*, *Metrics-Driven Management*.
- **Cách dùng:** capability mô tả **làm gì** (không mô tả làm thế nào). Dùng như các khối module để lập roadmap chương trình threat modeling, không theo thứ tự tuyến tính. Tài liệu lưu ý rằng có nhiều capability **không đồng nghĩa** với trưởng thành.

### 2.13. Ghi chú: W3C Threat Modeling Guide

Tìm kiếm cho thấy W3C có tài liệu *Threat Modeling Guide* dạng **Draft Note** (các bản ngày 21/05/2026 và 23/06/2026 tại w3.org/TR/threat-modeling-guide). Không truy cập được nội dung để kiểm chứng (trang chặn truy cập tự động), nên nhóm soạn, trạng thái và nội dung **(chưa xác minh)**.

### 2.14. Bảng so sánh tổng hợp các phương pháp

Cột "Độ nặng": ● nhẹ (vài giờ, không cần chuyên gia), ●● trung bình, ●●● nặng (nhiều ngày, cần chuyên gia và dữ liệu). Đánh giá độ nặng và "khi nào dùng" là **nhận định của người viết**.

| Phương pháp | Mục tiêu chính | Đầu vào | Đầu ra | Độ nặng | Khi nào dùng | Tham khảo |
|---|---|---|---|:-:|---|---|
| **Four Question Framework** | Khung tổ chức mọi hoạt động threat modeling | Bất kỳ mô tả hệ thống | Threat, response, kiểm chứng | ● | Luôn luôn, làm "xương sống" | §1, §2.11 |
| **STRIDE / STRIDE-per-element** | Tìm threat theo loại vi phạm thuộc tính bảo mật | DFD | Danh sách threat theo phần tử | ●–●● | Mặc định cho ứng dụng | [02 §4.3](02-requirements-design.md#43-stride-và-stride-per-element) |
| **STRIDE-LM** | STRIDE + lateral movement | DFD, kiến trúc mạng | Threat cả bên trong mạng | ●● | Microservice, hạ tầng, zero trust | §2.5 |
| **PASTA** | Phân tích rủi ro hướng kinh doanh, mô phỏng tấn công | Mục tiêu kinh doanh, kiến trúc, threat intel, kết quả scan | Rủi ro định lượng, rủi ro tồn dư | ●●● | Hệ thống quan trọng, cần báo cáo cho lãnh đạo | [02 §4.4](02-requirements-design.md#44-pasta-process-for-attack-simulation-and-threat-analysis) |
| **LINDDUN (GO/PRO/MAESTRO)** | Threat với privacy | DFD (PRO), phác thảo hệ thống (GO) | Privacy threat, yêu cầu privacy | ● (GO)–●●● | Xử lý dữ liệu cá nhân | [02 §4.5](02-requirements-design.md#45-linddun-privacy-threat-modeling) |
| **Attack tree** | Phân rã mục tiêu tấn công, so sánh đường tấn công | Mục tiêu của kẻ tấn công | Cây AND/OR, chi phí, xác suất | ●● | Phân tích sâu threat rủi ro cao | [02 §4.6](02-requirements-design.md#46-attack-trees-bruce-schneier) |
| **Attack-defense tree (ADTool)** | Attack tree + countermeasure, định lượng | Attack tree, danh sách control | Đánh giá hiệu quả phòng thủ | ●●–●●● | So sánh phương án mitigation | §2.8 |
| **DREAD** | Chấm điểm threat | Danh sách threat | Điểm 1–10 | ● | **Không khuyến nghị** (chủ quan, Microsoft đã bỏ) | [02 §4.7](02-requirements-design.md#47-dread-và-lý-do-microsoft-bỏ) |
| **OCTAVE / Allegro** | Đánh giá rủi ro an toàn thông tin cấp tổ chức | Asset thông tin, nhân sự | Hồ sơ rủi ro tổ chức | ●●● | Cấp tổ chức, làm đầu vào cho threat modeling ứng dụng | [02 §4.8](02-requirements-design.md#48-octave) |
| **VAST** | Threat modeling quy mô lớn, tự động hóa | Process flow diagram, DFD | Threat model ứng dụng và vận hành | ●● (cần công cụ) | Doanh nghiệp lớn dùng ThreatModeler | [02 §4.9](02-requirements-design.md#49-vast) |
| **Trike** | Mô hình quyền hạn và rủi ro, hình thức hóa | Actor-asset-action matrix, DFD | Threat DoS/EoP, attack graph | ●●● | Kiểm tra mô hình phân quyền; nghiên cứu | §2.1 |
| **hTMM** | Kết hợp Security Cards + PnG + STRIDE | Kết quả SQUARE, hệ thống | Threat đã tỉa, misuse case | ●● | Hệ thống mới, cyber-physical | §2.2 |
| **Persona non Grata** | Tìm threat qua chân dung kẻ tấn công | Mô tả hệ thống, các persona | Misuse case | ● | Đội có nền UX/product, giải thích cho business | §2.3 |
| **Security Cards** | Brainstorm rộng, gồm cả tác động tới con người | Mô tả hệ thống | Danh sách threat rộng (nhiều false positive) | ● | Hệ thống mới lạ, IoT, y tế | §2.4 |
| **Quantitative TMM** | Định lượng rủi ro qua attack tree/graph + CVSS | Kiến trúc, lỗ hổng thành phần | Rủi ro định lượng | ●●● | Cyber-physical, nghiên cứu | §2.6 |
| **Cyber Kill Chain / UKC** | Chuỗi tấn công nhiều bước, phòng thủ chiều sâu | Threat intel, kiến trúc | Control theo từng giai đoạn | ●● | Bổ sung góc nhìn vận hành và detection | §2.7 |
| **NIST SP 800-154** | Threat modeling hướng dữ liệu | Dữ liệu quan tâm, vị trí, trạng thái | Attack vector và control cho dữ liệu | ●● | Bảo vệ dữ liệu nhạy cảm (draft) | §2.9 |
| **CAPEC / ATT&CK / EMB3D** | Thư viện tri thức tấn công (không phải phương pháp) | Công nghệ, ngành | Danh sách attack pattern/technique | ● (tra cứu) | Hỗ trợ Q2 cho mọi phương pháp | [02 §4.10](02-requirements-design.md#410-capec-và-mitre-attck-trong-threat-modeling), §4 |
| **EoP / Cornucopia / LINDDUN GO** (gamification) | Học và tìm threat qua trò chơi | Sơ đồ hệ thống | Danh sách threat | ● | Đội mới làm, đào tạo | §5.4 |

Gợi ý kết hợp (người viết): **Four Questions + DFD + STRIDE-per-element** làm nền; thêm **LINDDUN GO** nếu có dữ liệu cá nhân; **attack tree / attack-defense tree** cho 2–3 threat rủi ro cao nhất; **OWASP Risk Rating** để ưu tiên; **CAPEC/ATT&CK** để kiểm tra bỏ sót; PASTA hoặc FAIR chỉ khi cần báo cáo rủi ro theo tiền cho lãnh đạo.

---

## 3. Đánh giá và ưu tiên rủi ro của threat

Threat modeling cho ra **danh sách threat**. Vì nguồn lực có hạn, cần **ưu tiên**. Phần này trình bày các cách định tính và định lượng. Nhắc lại: DREAD **không nên dùng** ([02 §4.7](02-requirements-design.md#47-dread-và-lý-do-microsoft-bỏ)). Với lỗi đã xác định trong sản phẩm, Microsoft dùng **bug bar** ([02 §2.5](02-requirements-design.md#25-security-bug-bar)).

### 3.1. OWASP Risk Rating Methodology

Nguồn: [OWASP Risk Rating Methodology](https://community.owasp.org/OWASP_Risk_Rating_Methodology) (URL cũ `owasp.org/www-community/...` hiện chuyển hướng sang community.owasp.org). **Lưu ý:** chính trang OWASP có **DISCLAIMER** rằng phương pháp này gây nhiều tranh cãi (đặc biệt về trọng số kỹ năng của threat actor) và giới thiệu các phương pháp "trưởng thành hơn": NIST SP 800-30, Harmonized TRA Methodology của Chính phủ Canada, Mozilla Rapid Risk Assessment (RRA).

Công thức cơ bản: **Risk = Likelihood × Impact**. Phương pháp có 6 bước: (1) Identifying a Risk, (2) Factors for Estimating Likelihood, (3) Factors for Estimating Impact, (4) Determining Severity of the Risk, (5) Deciding What to Fix, (6) Customizing Your Risk Rating Model.

**Likelihood: 8 factor, thang 0–9** (lấy threat agent **xấu nhất**):

| Nhóm | Factor | Các lựa chọn (điểm) |
|---|---|---|
| Threat agent | **Skill level** | No technical skills (1), some technical skills (3), advanced computer user (5), network and programming skills (6), security penetration skills (9) |
| | **Motive** | Low or no reward (1), possible reward (4), high reward (9) |
| | **Opportunity** | Full access or expensive resources required (0), special access or resources required (4), some access or resources required (7), no access or resources required (9) |
| | **Size** | Developers (2), system administrators (2), intranet users (4), partners (5), authenticated users (6), anonymous Internet users (9) |
| Vulnerability | **Ease of discovery** | Practically impossible (1), difficult (3), easy (7), automated tools available (9) |
| | **Ease of exploit** | Theoretical (1), difficult (3), easy (5), automated tools available (9) |
| | **Awareness** | Unknown (1), hidden (4), obvious (6), public knowledge (9) |
| | **Intrusion detection** | Active detection in application (1), logged and reviewed (3), logged without review (8), not logged (9) |

**Impact: technical (4 factor) và business (4 factor):**

| Nhóm | Factor | Các lựa chọn (điểm) |
|---|---|---|
| Technical | **Loss of confidentiality** | Minimal non-sensitive data disclosed (2), minimal critical data disclosed (6), extensive non-sensitive data disclosed (6), extensive critical data disclosed (7), all data disclosed (9) |
| | **Loss of integrity** | Minimal slightly corrupt data (1), minimal seriously corrupt data (3), extensive slightly corrupt data (5), extensive seriously corrupt data (7), all data totally corrupt (9) |
| | **Loss of availability** | Minimal secondary services interrupted (1), minimal primary services interrupted (5), extensive secondary services interrupted (5), extensive primary services interrupted (7), all services completely lost (9) |
| | **Loss of accountability** | Fully traceable (1), possibly traceable (7), completely anonymous (9) |
| Business | **Financial damage** | Less than the cost to fix the vulnerability (1), minor effect on annual profit (3), significant effect on annual profit (7), bankruptcy (9) |
| | **Reputation damage** | Minimal damage (1), loss of major accounts (4), loss of goodwill (5), brand damage (9) |
| | **Non-compliance** | Minor violation (2), clear violation (5), high profile violation (7) |
| | **Privacy violation** | One individual (3), hundreds of people (5), thousands of people (7), millions of people (9) |

**Mức:** 0 đến <3 = **LOW**; 3 đến <6 = **MEDIUM**; 6 đến 9 = **HIGH**. Ở "repeatable method", lấy **trung bình** các factor. Nếu có thông tin business impact tốt thì **dùng business impact thay cho technical impact**.

**Overall Risk Severity** (nguyên bản OWASP):

| Impact \ Likelihood | LOW | MEDIUM | HIGH |
|---|---|---|---|
| **HIGH** | Medium | High | **Critical** |
| **MEDIUM** | Low | Medium | High |
| **LOW** | Note | Low | Medium |

**Ví dụ gốc của OWASP:** likelihood = (5+2+7+1+3+6+9+2)/8 = **4.375 (MEDIUM)**; technical impact = (9+7+5+8)/4 = **7.25 (HIGH)**; business impact = (1+2+1+5)/4 = **2.25 (LOW)**. Xét thuần kỹ thuật thì severity là High, nhưng vì business impact thấp, OWASP kết luận severity nên là **Low**. Đây là minh họa cho việc phải hiểu bối cảnh kinh doanh.

**Ví dụ áp dụng: threat `TM-PAY-007` (giả mạo webhook thanh toán, ShopX).** Điểm do người viết chọn để minh họa.

| Factor | Lựa chọn | Điểm |
|---|---|:-:|
| Skill level | Network and programming skills | 6 |
| Motive | High reward (hàng miễn phí) | 9 |
| Opportunity | Some access or resources required (cần tài khoản và đơn hàng thật) | 7 |
| Size | Anonymous Internet users | 9 |
| Ease of discovery | Difficult (URL webhook không công khai) | 3 |
| Ease of exploit | Easy (chỉ cần `curl` nếu không kiểm tra chữ ký) | 5 |
| Awareness | Obvious | 6 |
| Intrusion detection | Logged without review | 8 |
| **Likelihood** | (6+9+7+9+3+5+6+8)/8 = 53/8 | **6.625 → HIGH** |
| Loss of confidentiality | Minimal non-sensitive data disclosed | 2 |
| Loss of integrity | Extensive seriously corrupt data (trạng thái đơn sai hàng loạt) | 7 |
| Loss of availability | Minimal secondary services interrupted | 1 |
| Loss of accountability | Possibly traceable | 7 |
| **Technical impact** | 17/4 | **4.25 → MEDIUM** |
| Financial damage | Significant effect on annual profit | 7 |
| Reputation damage | Loss of major accounts | 4 |
| Non-compliance | Clear violation (đối soát thanh toán) | 5 |
| Privacy violation | One individual | 3 |
| **Business impact** | 19/4 | **4.75 → MEDIUM** |
| **Severity** | Likelihood HIGH × Impact MEDIUM | **High** |

Sau mitigation (kiểm tra HMAC + timestamp/nonce + đối soát qua API PSP): Ease of exploit → Theoretical (1), Intrusion detection → Active detection in application (1), Opportunity → Full access or expensive resources required (0). Likelihood = (6+9+0+9+3+1+6+1)/8 = 35/8 = **4.375 (MEDIUM)**. Impact giữ MEDIUM, nên severity còn **Medium**. Muốn giảm tiếp thì phải giảm impact (ví dụ tự động khóa giao hàng khi trạng thái thanh toán không khớp).

**Nhận xét phê bình** (người viết): lấy trung bình vẫn mắc lỗi giống DREAD (một factor cực đoan bị "pha loãng"). Các factor không độc lập (ví dụ Size và Opportunity). Nên dùng bảng như **công cụ thảo luận** và ghi rõ factor "dẫn dắt" kết quả, đúng như OWASP gợi ý ở "Informal Method".

### 3.2. Ma trận likelihood × impact

Đây là cách phổ biến nhất trong risk register doanh nghiệp. Ví dụ ma trận 5×5 (thang do tổ chức tự định nghĩa; định nghĩa dưới đây là **ví dụ của người viết**):

| Likelihood \ Impact | 1 Không đáng kể | 2 Nhỏ | 3 Trung bình | 4 Lớn | 5 Nghiêm trọng |
|---|:-:|:-:|:-:|:-:|:-:|
| **5 Gần như chắc chắn** (≥ 1 lần/tháng) | 5 | 10 | 15 | 20 | 25 |
| **4 Có khả năng** (1 lần/quý) | 4 | 8 | 12 | 16 | 20 |
| **3 Có thể** (1 lần/năm) | 3 | 6 | 9 | 12 | 15 |
| **2 Ít khả năng** (1 lần/3–5 năm) | 2 | 4 | 6 | 8 | 10 |
| **1 Hiếm** (< 1 lần/10 năm) | 1 | 2 | 3 | 4 | 5 |

Ngưỡng ví dụ: 1–4 Low, 5–9 Medium, 10–16 High, 20–25 Critical. Mỗi mức impact nên định nghĩa bằng tiêu chí **cụ thể** (ví dụ "Lớn" = lộ dữ liệu cá nhân >1.000 người, hoặc thiệt hại >500 triệu VND, hoặc dừng dịch vụ thanh toán >4 giờ) để giảm chủ quan.

Hạn chế đã biết của ma trận (người viết tổng hợp): **range compression** (các rủi ro rất khác nhau rơi vào cùng ô), thứ hạng có thể đảo ngược so với rủi ro định lượng, và phép nhân hai thang thứ tự (ordinal) không có ý nghĩa toán học chặt chẽ. Đây là lý do có các phương pháp định lượng như FAIR.

### 3.3. FAIR / Open FAIR (định lượng rủi ro theo tiền)

- **Nguồn gốc:** **FAIR (Factor Analysis of Information Risk)** do **Jack Jones** phát triển (khoảng 2005). The Open Group chuẩn hóa thành **Open FAIR Body of Knowledge**, gồm hai chuẩn: **Risk Taxonomy (O-RT), Version 3.0.1** và **Risk Analysis (O-RA), Version 2.0.1** (theo trang [Open FAIR](https://www.opengroup.org/open-fair) của The Open Group), cùng các guide như *Risk Analysis Process Guide* (G180, 09/2022) và *Mathematics for the Open FAIR Methodology* (G224, 09/2022). Ghi chú: một trang review của The Open Group nhắc tới bản dịch "O-RA v3.0.1". Số phiên bản O-RA hiện hành vì vậy **cần kiểm tra lại** trên thư viện Open Group (trang chuẩn yêu cầu đăng nhập).
- **Bản chất:** FAIR là **taxonomy** (định nghĩa các yếu tố cấu thành rủi ro và quan hệ giữa chúng), kèm quy trình phân tích. Rủi ro được hiểu là **tần suất và độ lớn có thể xảy ra của tổn thất trong tương lai**, biểu diễn bằng **phân phối tiền tệ** thay cho "High/Medium/Low".

**Cây yếu tố FAIR** (tên theo cách gọi phổ biến; một số tên đã đổi giữa các phiên bản O-RT, chi tiết theo từng phiên bản **chưa đối chiếu với văn bản chuẩn**):

```
Risk
├── Loss Event Frequency (LEF)  – số sự kiện tổn thất / năm
│   ├── Threat Event Frequency (TEF) – số lần threat agent "ra tay" / năm
│   │   ├── Contact Frequency
│   │   └── Probability of Action
│   └── Vulnerability (Susceptibility) – xác suất threat event thành tổn thất
│       ├── Threat Capability
│       └── Resistance Strength (Difficulty)
└── Loss Magnitude (LM)  – tổn thất mỗi sự kiện
    ├── Primary Loss Magnitude
    └── Secondary Risk
        ├── Secondary Loss Event Frequency
        └── Secondary Loss Magnitude
```

Sáu **dạng tổn thất (forms of loss)**: Productivity, Response, Replacement, Fines and Judgments, Competitive Advantage, Reputation.

**Cách tính:** chuyên gia đưa ra ước lượng **khoảng đã hiệu chỉnh** (calibrated estimate: min / most likely / max), mô hình hóa bằng phân phối (thường là **PERT**), rồi chạy **Monte Carlo** để ra phân phối tổn thất năm (annualized loss exposure).

**Ví dụ minh họa (giả định) cho `TM-PAY-007`**, mô phỏng 100.000 năm bằng Python (script của người viết: Beta-PERT, số sự kiện theo Poisson, seed 2026):

| Đầu vào | min | most likely | max |
|---|---|---|---|
| TEF (lần thử giả mạo webhook / năm) | 2 | 6 | 12 |
| Vulnerability (xác suất thành công, khi chưa có HMAC) | 5% | 15% | 40% |
| Primary loss / sự kiện (triệu VND: hàng mất, xử lý sự cố) | 50 | 150 | 600 |
| Secondary loss (xác suất 30%: khiếu nại, phạt hợp đồng PSP, truyền thông) (triệu VND) | 100 | 300 | 2.000 |

Kết quả mô phỏng: tổn thất trung bình **≈ 415 triệu VND/năm**; trung vị ≈ 206 triệu; phân vị 90% ≈ **1,2 tỷ VND**; khoảng 37% số năm không có tổn thất; xác suất tổn thất năm vượt 1 tỷ VND ≈ **14%**. Nếu mitigation (HMAC + đối soát) tốn khoảng 40 triệu VND công sức, quyết định đầu tư là hiển nhiên. Đây chính là thế mạnh của FAIR: **so sánh chi phí control với mức giảm rủi ro bằng cùng một đơn vị tiền**.

**Ưu điểm:** nói ngôn ngữ của lãnh đạo; minh bạch về độ không chắc chắn; cho phép phân tích cost-benefit. **Nhược điểm:** tốn công; dữ liệu đầu vào thường thiếu (dễ "garbage in, garbage out"); cần đào tạo ước lượng hiệu chỉnh. Thường chỉ dùng cho **vài kịch bản rủi ro lớn nhất**, không dùng cho mọi threat trong threat model.

### 3.4. Dùng CVSS cho threat: ưu và nhược

CVSS (hiện hành **v4.0**, FIRST, công bố 01/11/2023; tài liệu đặc tả sửa đổi gần nhất v1.2 ngày 18/06/2024 ([FIRST](https://www.first.org/cvss/v4-0/specification-document))) được thiết kế để chấm **mức nghiêm trọng của lỗ hổng**. CVSS v4.0 User Guide nhấn mạnh: **"CVSS Base (CVSS-B) Measures Severity, not Risk"**. Điểm Base không nên dùng một mình để đánh giá rủi ro. Khi kết hợp Threat và Environmental metric (CVSS-BTE) thì điểm "gần với rủi ro hơn" ([FIRST User Guide](https://www.first.org/cvss/v4-0/user-guide)).

| Ưu điểm | Nhược điểm |
|---|---|
| Chuẩn quốc tế, nhiều người biết, có calculator | Chấm **lỗ hổng cụ thể** (cần biết attack vector, privileges, user interaction...), trong khi threat ở giai đoạn thiết kế thường chưa có các chi tiết đó |
| Nhất quán với cách chấm lỗ hổng từ scanner/pentest, giúp đưa threat và finding vào cùng một hàng đợi | **Không có business impact** (theo đặc tả, các yếu tố như quy định pháp lý và danh tiếng nằm ngoài phạm vi CVSS) |
| pytm cho phép gán CVSS vào finding (trường `cvss` trong `Finding`) | Dễ bị dùng sai thành "risk score". Điểm cao không có nghĩa là rủi ro cao trong bối cảnh cụ thể |

Khuyến nghị (người viết): dùng CVSS cho **lỗ hổng đã xác minh** (finding từ pentest hoặc code review), còn với **threat ở mức thiết kế** thì dùng OWASP Risk Rating, ma trận, hoặc FAIR cho rủi ro lớn.

### 3.5. Các thang ưu tiên nhẹ khác

- **High / Medium / Low** với tiêu chí rõ ràng: LeBlanc khuyến nghị 3 mức thay cho thang 1–10 ([02 §4.7](02-requirements-design.md#47-dread-và-lý-do-microsoft-bỏ)).
- **Bug bar**: ánh xạ loại threat và kịch bản sang mức nghiêm trọng cố định ([02 §2.5](02-requirements-design.md#25-security-bug-bar)). Nhanh và nhất quán, phù hợp threat modeling theo sprint.
- **Ưu tiên theo trust boundary và asset**: threat trên data flow qua trust boundary chạm asset loại "bí mật" thì xử lý trước (heuristic của người viết).

### 3.6. Quyết định xử lý rủi ro và risk register

Bốn kiểu response theo Shostack (câu hỏi 3) ([shostack.org](https://shostack.org/resources/threat-modeling)):

| Response | Ý nghĩa | Ví dụ ShopX |
|---|---|---|
| **Mitigate** | Thêm control để giảm likelihood hoặc impact | Kiểm tra chữ ký HMAC webhook; rate limit đăng nhập |
| **Eliminate** | Bỏ tính năng hoặc thành phần gây ra threat | Không lưu số thẻ (dùng hosted fields của PSP), loại hẳn threat lộ PAN |
| **Transfer** | Chuyển trách nhiệm cho bên khác (bên thứ ba, bảo hiểm, người dùng) | Dùng IdP/PSP có chứng nhận; mua bảo hiểm cyber; hợp đồng quy định trách nhiệm của PSP |
| **Accept** | Chấp nhận rủi ro tồn dư, **có người có thẩm quyền quyết định** | Chấp nhận rủi ro DoS tầng ứng dụng ở mức Medium vì đã có WAF/CDN; rà lại sau 6 tháng |

Shostack lưu ý rằng đây **giống nhưng không đồng nhất** với chiến lược quản lý rủi ro. Threat modeling xác định điều gì có thể sai, còn quản lý rủi ro cân nhắc likelihood và impact. Trong thực tế, sự đồng thuận ngầm trong đội có thể nhanh hơn quy trình rủi ro chính thức. Trong ngôn ngữ quản lý rủi ro chung (ví dụ ISO 31000, ISO/IEC 27005), các lựa chọn tương ứng thường được gọi là *risk modification/reduction*, *avoidance*, *sharing* và *retention* (đối chiếu thuật ngữ theo từng phiên bản chuẩn **chưa xác minh**).

**Risk register cho threat model**: mẫu trường do người viết đề xuất.

| Trường | Ví dụ |
|---|---|
| Risk ID / Threat ID liên kết | R-2026-031 / TM-PAY-007 |
| Mô tả kịch bản rủi ro | Giả mạo webhook thanh toán dẫn đến giao hàng không thu tiền |
| Asset, hệ thống | Đơn hàng, doanh thu / ShopX Payment |
| Rủi ro gốc (inherent) | High (OWASP RR: L 6.625, I 4.75) |
| Control hiện có / kế hoạch | HMAC + timestamp/nonce + đối soát qua API PSP (PAY-1234, PAY-1240) |
| Rủi ro tồn dư (residual) | Medium |
| Response | Mitigate, rồi Accept phần tồn dư |
| Risk owner (người chấp nhận) | Head of Payments |
| Ngày quyết định / ngày rà lại | 2026-12-20 / 2027-06-20 |
| Trạng thái | Open / In treatment / Accepted / Closed |
| Bằng chứng | Link test case, kết quả pentest, PR |

Nguyên tắc: (1) **không có accept "vô thời hạn"**, mỗi accept phải có ngày hết hạn; (2) người chấp nhận phải là **chủ sở hữu rủi ro về mặt kinh doanh**, không phải developer; (3) rủi ro tồn dư sau mitigation cũng phải được ghi lại.

---

## 4. Thư viện threat và nguồn tri thức

Câu hỏi 2 ("điều gì có thể sai?") được trả lời tốt hơn khi dùng **thư viện tri thức** thay cho trí nhớ. Pattern **Informed Creativity** của Manifesto nói đúng điều này: sáng tạo, nhưng dựa trên tri thức có sẵn.

### 4.1. Tổng quan các thư viện MITRE và OWASP

| Thư viện | Phạm vi | Phiên bản hiện hành (kiểm tra 23/12/2026) | Dùng ở câu hỏi nào |
|---|---|---|---|
| **CAPEC** | Mẫu tấn công vào phần mềm, ánh xạ sang CWE | **3.9** (24/01/2023), 559 attack pattern. Không thấy bản mới hơn trên trang [news](https://capec.mitre.org/news/index.html) | Q2: liệt kê attack pattern theo công nghệ |
| **ATT&CK** | TTP thực tế (Enterprise, Mobile, ICS) | **v20.2** (bản STIX phát hành trên GitHub `mitre-attack/attack-stix-data` ngày 23/12/2026; trang versions ghi mốc 13/10/2026 — kiểm tra 24/12/2026) ([versions](https://attack.mitre.org/resources/versions/)) | Q2 (hệ thống, hạ tầng), Q3 (detection) |
| **EMB3D** | Threat và mitigation cho **thiết bị nhúng** (embedded) | **v2.1** (07/12/2026) ([emb3d.mitre.org](https://emb3d.mitre.org/)) | Q2, Q3 cho IoT, ICS, ô tô, thiết bị y tế |
| **D3FEND** | Ontology về **kỹ thuật phòng thủ** | Trang chủ hiển thị **1.6.0** (ngày phát hành không ghi rõ trên trang) ([d3fend.mitre.org](https://d3fend.mitre.org/)) | Q3: chọn countermeasure cho technique ATT&CK |
| **CWE** | Điểm yếu (weakness) trong code và thiết kế | Xem 02 | Q3, Q4: truy vết tới requirement và test |
| **OWASP Top 10 các loại** | Danh sách rủi ro phổ biến theo lĩnh vực | Xem 4.4 | Q2: checklist tối thiểu |

### 4.2. MITRE EMB3D (embedded devices)

- **Là gì:** *"A knowledge base of cyber threats and associated mitigations for embedded devices"*, hướng tới hạ tầng trọng yếu, IoT, ô tô, y tế, sản xuất.
- **Cấu trúc:** (1) **Device properties**: đặc tính phần cứng, dịch vụ mạng và giao thức, phần mềm, firmware (mã `PID-xx`); (2) **Threats** (mã `TID-xxx`) gồm 4 nhóm: Hardware, System Software, Application Software, Networking; (3) **Mitigations** (mã `MID-xxx`) theo 3 mức: **Foundational, Intermediate, Leading**. Theo trang EMB3D (người viết tự đếm các ID được liệt kê, nên có thể lệch): khoảng **81 threat** (Hardware 16, System Software 26, Application Software 30, Networking 9) và **89 mitigation** (48 / 31 / 10).
- **Lịch sử:** v2.0 (22/04/2025) thêm biểu diễn **STIX** dạng JSON cùng property, threat, mitigation mới; v2.0.2 (01/06/2026) thêm URL chia sẻ cho Properties Mapper; **v2.1 (07/12/2026)** thêm **ánh xạ tới Annex I của EU Cyber Resilience Act (CRA)** và ma trận clause–mitigation. Ngày 17/01/2025 MITRE có bài blog hướng dẫn dùng EMB3D cùng STRIDE. Ngày ra mắt bản đầu tiên **(chưa xác minh)**.
- **Cách dùng trong threat modeling:** khai báo **property** của thiết bị (ví dụ "có bootloader", "có giao diện debug JTAG", "dùng RTOS", "nhận firmware OTA") → EMB3D trả về danh sách threat áp dụng → chọn mitigation theo mức trưởng thành. Cách "property → threat" này giống STRIDE-per-element nhưng chuyên cho phần cứng và firmware.

### 4.3. MITRE D3FEND (ánh xạ biện pháp phòng thủ)

- **Là gì:** knowledge graph về **kỹ thuật phòng thủ** an ninh mạng, do **NSA Cybersecurity Directorate** tài trợ, MITRE (National Security Engineering Center) quản lý ([d3fend.mitre.org](https://d3fend.mitre.org/)).
- **7 tactic phòng thủ:** **Model, Harden, Detect, Isolate, Deceive, Evict, Restore**.
- **Liên hệ với ATT&CK:** trang D3FEND hiển thị technique của ATT&CK (các tab Enterprise, ICS, Mobile, ATLAS, cùng SPARTA cho không gian), qua đó tra được kỹ thuật phòng thủ liên quan tới từng technique tấn công. Cơ chế ánh xạ đi qua các "digital artifact" chung **(theo tài liệu D3FEND; chi tiết chưa đối chiếu trong file này)**.
- **Dùng ở Q3:** với threat "đánh cắp credential từ bộ nhớ" (ATT&CK T1003 OS Credential Dumping), tra D3FEND để có các nhóm biện pháp như Harden (bảo vệ tiến trình), Detect (phân tích hành vi truy cập tiến trình), Isolate... thay vì chỉ ghi chung chung "tăng cường bảo mật".

### 4.4. Các danh sách OWASP Top 10 dùng làm checklist

| Danh sách | Phiên bản | Khi nào dùng |
|---|---|---|
| OWASP Top 10 (web) | **2025** ([top10.owasp.org/2025](https://top10.owasp.org/2025)), A06:2025 Insecure Design ([02 §6.4](02-requirements-design.md#64-owasp-top-10--insecure-design-a042021--a062025)) | Ứng dụng web |
| OWASP API Security Top 10 | 2023 | Hệ thống API/microservice |
| OWASP Mobile Top 10 | **2024** (bản cập nhật lớn đầu tiên kể từ 2016) ([owasp.org/www-project-mobile-top-10](https://owasp.org/www-project-mobile-top-10/)) | Ứng dụng di động |
| OWASP Top 10 for LLM Applications | 2025 | Ứng dụng dùng LLM (xem file [06](06-ai-llm-secure-development.md)) |
| OWASP Top 10 for Agentic Applications | **2026** (công bố 09/12/2025, mã `ASI`, thuộc OWASP GenAI Security Project) ([genai.owasp.org](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications/)) | Hệ thống agent AI dùng tool |
| OWASP Top 10 CI/CD Security Risks | (năm phát hành **chưa xác minh** trong file này) | Pipeline build/deploy |

Lưu ý: Top 10 là **danh sách tối thiểu**, không phải catalog đầy đủ. Dùng như checklist "đã xét chưa?" ở cuối câu hỏi 2, không dùng thay STRIDE.

### 4.5. Đưa threat intelligence vào threat model

Threat model "lý thuyết" nên được hiệu chỉnh bằng **dữ liệu về kẻ tấn công thật** (người viết tổng hợp; dựa một phần vào dự án CTID nêu dưới đây):

1. **Ai tấn công ngành của mình?** Tra ATT&CK *Groups* và báo cáo threat intel (CERT quốc gia, ISAC ngành, báo cáo nhà cung cấp) để chọn tác nhân và động cơ thực tế (ví dụ: nhóm lừa đảo nhắm vào ví điện tử, ransomware nhắm vào doanh nghiệp sản xuất).
2. **Họ dùng kỹ thuật gì?** Lấy danh sách technique của nhóm đó → ánh xạ sang phần tử DFD.
3. **Lỗ hổng nào đang bị khai thác?** Ví dụ danh mục **CISA KEV (Known Exploited Vulnerabilities)** cho các thành phần bên thứ ba trong hệ thống; nếu có KEV liên quan thì tăng likelihood.
4. **Dữ liệu nội bộ:** log WAF, SIEM, sự cố cũ, kết quả bug bounty. Đây là nguồn tốt nhất để ước lượng TEF trong FAIR hoặc factor "Motive/Opportunity" trong OWASP Risk Rating.
5. **Cập nhật:** khi xuất hiện kỹ thuật tấn công mới (ví dụ prompt injection gián tiếp), rà lại các threat model liên quan.

**MITRE CTID – Threat Modeling with ATT&CK** (Center for Threat-Informed Defense; blog 08/07/2024 ([ctid.mitre.org](https://ctid.mitre.org/blog/2024/07/08/turn-your-threat-model-to-supermodel-with-attack/))): hướng dẫn tích hợp ATT&CK vào STRIDE, attack tree, PASTA theo 4 câu hỏi. Ở Q2, dùng ATT&CK làm **ngôn ngữ chung** và kết hợp với CTI để ưu tiên. Ở Q3, so các hành vi đã ưu tiên với security stack hiện có qua **Mappings Explorer** để thấy **rủi ro tồn dư**. Ví dụ minh họa của dự án là một thiết bị IoT giả định (AMPS).

---

## 5. Threat modeling as code, công cụ và gamification

Trạng thái phiên bản các công cụ chính đã có ở [02 §7](02-requirements-design.md#7-công-cụ-threat-modeling-trạng-thái-hiện-tại). Ở đây đi sâu vào **cách dùng** và bổ sung các công cụ khác.

**Threat modeling as code (TMaC)**: mô tả hệ thống bằng code hoặc file khai báo, lưu trong repo, review qua PR, sinh DFD và danh sách threat tự động trong CI. Ưu điểm: version hóa và gắn với code (mục 1.7), diff được. Nhược điểm: rule tự động sinh nhiều threat chung chung, và **không thay được thảo luận của con người** (Manifesto Value 2: *people and collaboration over processes, methodologies, and tools*).

### 5.1. OWASP pytm: ví dụ chạy được

- Phiên bản hiện hành **v1.4.1** (01/11/2026), yêu cầu **Python ≥ 3.11, < 3.15** (theo PyPI). Từ v1.4 có thêm các phần tử `LLM` và `Agent` cho hệ thống AI ([GitHub](https://github.com/OWASP/pytm)).
- Các lớp phần tử chính: `TM`, `Actor`, `ExternalEntity`, `Server`, `Process`, `Lambda`, `Datastore`, `Dataflow`, `Boundary`, `Data`, `LLM`, `Agent`; thêm `Finding`, `Assumption`, `Classification`, `DatastoreType`.
- Tùy chọn dòng lệnh: `--dfd` (Graphviz dot), `--seq` (PlantUML), `--report <template>`, `--json <file>`, `--list` (liệt kê threat có sẵn), `--list-elements`, `--describe <Element>`, `--exclude <threat IDs>`, `--colormap`, `--levels`, `--stale_days`.

Ví dụ dưới đây mô hình hóa phần checkout của ShopX. Người viết đã **chạy thử với pytm 1.4.1 trên Python 3.14** ngày 23/12/2026.

```python
#!/usr/bin/env python3
from pytm import TM, Actor, Boundary, Server, Datastore, Dataflow, Data, Classification, DatastoreType

tm = TM("Shop checkout")
tm.description = "Web shop: login + checkout + payment webhook"
tm.isOrdered = True

internet = Boundary("Internet")
dmz = Boundary("DMZ")
data_zone = Boundary("Data zone")

customer = Actor("Customer")
customer.inBoundary = internet

psp = Actor("Payment provider (PSP)")
psp.inBoundary = internet

api = Server("Shop API")
api.inBoundary = dmz
api.controls.sanitizesInput = True
api.controls.hasAccessControl = True

db = Datastore("Orders DB")
db.inBoundary = data_zone
db.type = DatastoreType.SQL
db.controls.isEncryptedAtRest = True

cred = Data("Credentials", classification=Classification.SECRET, isCredentials=True)
order = Data("Order + amount", classification=Classification.RESTRICTED, isPII=True)

login = Dataflow(customer, api, "POST /login")
login.protocol = "HTTPS"
login.dstPort = 443
login.data = cred
login.controls.isEncrypted = True

checkout = Dataflow(customer, api, "POST /checkout")
checkout.protocol = "HTTPS"
checkout.dstPort = 443
checkout.data = order
checkout.controls.isEncrypted = True

webhook = Dataflow(psp, api, "POST /payment/callback")
webhook.protocol = "HTTPS"
webhook.dstPort = 443
webhook.controls.isEncrypted = True
webhook.controls.authenticatesSource = False   # chưa kiểm tra chữ ký HMAC

save = Dataflow(api, db, "INSERT order")
save.protocol = "SQL"
save.dstPort = 5432
save.data = order

tm.process()
```

Cách chạy:

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install pytm==1.4.1
python tm_shop.py --dfd | dot -Tpng -o dfd.png     # cần Graphviz
python tm_shop.py --json findings.json             # danh sách threat dạng JSON
python tm_shop.py --list | head                    # các threat rule có sẵn
```

Kết quả chạy thử: **72 finding** (Shop API 41; `POST /login` 8; `POST /checkout` 7; `INSERT order` 7; `POST /payment/callback` 5; Orders DB 4). Ví dụ, trên `POST /payment/callback` pytm sinh ra `DE01 Interception`, `AC05 Content Spoofing`, `DE03 Sniffing Attacks`, `CR06 Communication Channel Manipulation` (High), `CR08 Client-Server Protocol Manipulation`. `--list` của bản 1.4.1 in ra 113 dòng threat rule.

**Nhận xét:** pytm sinh threat dựa trên **thuộc tính khai báo** (ví dụ `controls.isEncrypted`, `controls.authenticatesSource`). Vì vậy khai báo phải **trung thực**: khai sai "đã có control" thì threat biến mất. Nhiều finding mang tính chung chung (ví dụ LDAP injection cho một API không dùng LDAP). Đội cần **triage** và dùng `overrides` với `Finding(threat_id=..., response=..., cvss=..., severity=...)` hoặc `--exclude` để ghi quyết định, nhờ đó quyết định được version hóa cùng code.

### 5.2. Threagile: ví dụ YAML rút gọn

- Viết bằng Go. Mô hình YAML gồm `data_assets`, `technical_assets` (có `communication_links`), `trust_boundaries`, `shared_runtimes`, `individual_risk_categories` (rủi ro thêm thủ công) và **`risk_tracking`** (trạng thái xử lý rủi ro: `unchecked, in-discussion, accepted, in-progress, mitigated, false-positive`, kèm `justification`, `ticket`, `date`, `checked_by`). Sinh DFD, data asset diagram, báo cáo PDF và Excel, JSON. Release gần nhất **v0.9.1 (30/07/2024)**, commit gần nhất 08/04/2026, nên **phát triển chậm** ([02 §7](02-requirements-design.md#7-công-cụ-threat-modeling-trạng-thái-hiện-tại)).
- Trích đoạn rút gọn theo cú pháp file mẫu `demo/example/threagile.yaml` trong repo (**chưa chạy thử**; file đầy đủ cần nhiều trường bắt buộc hơn, nên tạo bằng `--create-stub-model`):

```yaml
threagile_version: 1.0.0
title: ShopX Checkout
date: 2026-12-23
author:
  name: Nhom do an NT2201
business_criticality: important   # archive, operational, important, critical, mission-critical

data_assets:
  Order Data:
    id: order-data
    usage: business
    quantity: many
    confidentiality: confidential  # public, internal, restricted, confidential, strictly-confidential
    integrity: critical            # archive ... mission-critical
    availability: important
    justification_cia_rating: Đơn hàng và số tiền; sai lệch gây thiệt hại tài chính

technical_assets:
  Shop API:
    id: shop-api
    type: process                  # external-entity, process, datastore
    usage: business
    size: service
    technology: web-service-rest
    internet: false
    machine: container
    encryption: none
    owner: Team Payment
    confidentiality: confidential
    integrity: critical
    availability: important
    justification_cia_rating: Xử lý checkout
    multi_tenant: false
    redundant: true
    custom_developed_parts: true
    data_assets_processed: [order-data]
    communication_links:
      Save Order:
        target: orders-db
        protocol: jdbc-encrypted
        authentication: credentials   # none, credentials, session-id, token, client-certificate, two-factor
        authorization: technical-user
        data_assets_sent: [order-data]
  # ... orders-db (type: datastore), psp (type: external-entity, out_of_scope: true) ...

trust_boundaries:
  App Network:
    id: app-network
    type: network-cloud-security-group
    technical_assets_inside: [shop-api, orders-db]

risk_tracking:
  missing-authentication-second-factor@*@*@*:
    status: accepted
    justification: Chỉ áp dụng cho admin; đã có MFA qua IdP
    ticket: SEC-42
    date: 2026-12-23
    checked_by: Security champion
```

Chạy bằng Docker (theo README): `docker run --rm -it -v "$(pwd)":/app/work threagile/threagile --verbose --model /app/work/threagile.yaml --output /app/work`.

Điểm hay của Threagile là **`risk_tracking` nằm ngay trong model**, tức risk register được version hóa cùng code (mục 3.6).

### 5.3. Các công cụ khác

**OWASP Threat Dragon** (v2.6.2, 10/05/2026): vẽ DFD trên web/desktop, hỗ trợ STRIDE, LINDDUN, CIA, PLOT4ai; lưu model JSON vào GitHub/GitLab/Bitbucket ([02 §7](02-requirements-design.md#7-công-cụ-threat-modeling-trạng-thái-hiện-tại)). **Microsoft Threat Modeling Tool** (7.3.51110.1, 10/11/2025): chỉ chạy Windows, sinh threat theo STRIDE-per-element từ template (có template Azure).

**AWS Threat Composer** ([GitHub awslabs/threat-composer](https://github.com/awslabs/threat-composer), Apache-2.0; release **v1.0.97 ngày 22/12/2026**, cập nhật rất thường xuyên):
- Viết threat theo **"Threat Grammar"**, một cấu trúc câu bắt buộc giúp threat cụ thể và kiểm chứng được. Mẫu thường được trích là: *"A [threat source] with [prerequisites] can [threat action], which leads to [threat impact], negatively impacting [impacted assets]."* (câu chữ chính xác lấy từ nguồn thứ cấp, **chưa đối chiếu với workshop chính thức của AWS**).
- Có: thông tin ứng dụng, sơ đồ kiến trúc và DFD, **assumptions** liên kết với threat và mitigation, **threat packs / mitigation packs** dùng lại được, **Insights dashboard** đánh giá chất lượng threat model, export JSON/Markdown/DOCX/PDF.
- Triển khai: web app tĩnh (GitHub Pages hoặc tự host), **extension VS Code** (file `.tc.json`, tích hợp AWS Toolkit), browser extension (thử nghiệm) để xem `.tc.json` trên GitHub/GitLab, và **CLI + MCP server có AI** (thử nghiệm, dùng Amazon Bedrock) để sinh threat model khởi đầu từ codebase.

**IriusRisk** (thương mại): nền tảng threat modeling tự động dựa trên thư viện threat/countermeasure, vẽ sơ đồ bằng draw.io, đồng bộ countermeasure sang Jira/ALM. Có **Community Edition miễn phí** (ra mắt 10/2021). Giới hạn hiện tại (trang chủ quảng cáo 3 threat model miễn phí; một số tính năng như đồng bộ ALM bị tắt) **chưa xác minh chính xác**. Có trợ lý AI tên "Jeff" ([iriusrisk.com/community](https://iriusrisk.com/community)).

**Threatspec** ([GitHub threatspec/threatspec](https://github.com/threatspec/threatspec)): "continuous threat modeling, through code". Lập trình viên viết **annotation trong comment** ngay trong code, ví dụ:

```go
// @component MyApp:Web:Login
// @mitigates MyApp:Web:Login against Cross-site Request Forgery with CSRF token generated by framework
// @accepts arbitrary file writes to WebApp:FileSystem with filename restrictions
// @review WebApp:Web Is this a security feature?
```

Sau đó công cụ gom các annotation thành báo cáo. Các annotation khác: `@exposes`, `@transfers`, `@connects`, `@tests`. Trạng thái: bản PyPI 0.5.0, release GitHub cuối là v0.2.1-alpha (06/2019), **commit cuối 12/2020, nên coi như không còn phát triển**. Ý tưởng vẫn đáng học.

**Bảng so sánh công cụ** (đánh giá "phù hợp" là của người viết):

| Công cụ | Giấy phép | Dạng | Đầu vào | Sinh threat tự động | Tích hợp CI / Git | Trạng thái 12/2026 | Phù hợp |
|---|---|---|---|---|---|---|---|
| OWASP Threat Dragon | Apache-2.0 (mã nguồn mở) | Web, desktop | Vẽ DFD | Gợi ý theo STRIDE/LINDDUN (thủ công là chính) | JSON trong Git | Hoạt động (v2.6.2) | Đồ án, đội nhỏ, học |
| Microsoft TMT | Miễn phí (đóng) | Desktop Windows | Vẽ DFD theo template | Có (STRIDE-per-element) | Hạn chế (file `.tm7`) | Hoạt động (7.3.51110.1) | Hệ sinh thái Microsoft/Azure |
| OWASP pytm | MIT | Python (TMaC) | Code Python | Có (rule theo thuộc tính) | Tốt | Hoạt động (v1.4.1) | Đội dev, CI |
| Threagile | MIT | Go, YAML (TMaC) | YAML | Có (risk rule) | Tốt, có `risk_tracking` | Chậm (v0.9.1, 2024) | Kiến trúc nhiều thành phần |
| AWS Threat Composer | Apache-2.0 | Web, VS Code, CLI/MCP | Threat grammar, sơ đồ | Packs; AI (thử nghiệm) | `.tc.json` trong Git | Rất hoạt động (v1.0.97) | Đội dùng AWS, muốn threat statement chất lượng |
| IriusRisk | Thương mại (có Community) | SaaS | Sơ đồ draw.io, questionnaire | Có (thư viện lớn) | Jira/ALM, API | Thương mại | Doanh nghiệp, cần scale |
| Threatspec | MIT | Annotation trong code | Comment | Không (gom annotation) | Tốt | Ngừng phát triển (2020) | Tham khảo ý tưởng |

Giấy phép lấy theo trường license trên GitHub (riêng pytm: GitHub ghi `NOASSERTION`, nhưng file `LICENSE` là MIT). Repo Cornucopia ghi CC-BY-SA-4.0; README ghi các edition cũ (Website < 3.0, Mobile < 2.0) dùng CC-BY-SA-3.0.

### 5.4. Gamification: trò chơi threat modeling

**Elevation of Privilege (EoP)**
- Do **Adam Shostack** tạo khi làm ở Microsoft. Trang của Shostack ghi năm tạo là **2010**, sau khi nghe Laurie Williams trình bày *Protection Poker*. Lá hướng dẫn mang dòng bản quyền Microsoft 2009 ([shostack.org/eop](https://shostack.org/eop)). Phát hành theo giấy phép **CC BY 3.0**. Bài mô tả: A. Shostack, *"Elevation of Privilege: Drawing Developers into Threat Modeling"*, **USENIX 3GSE '14** (Summit on Gaming, Games, and Gamification in Security Education), San Diego, 07/2014 ([usenix.org](https://www.usenix.org/node/184967)).
- **Cấu trúc:** bộ bài theo **6 chất STRIDE** (Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, Elevation of Privilege), mỗi lá là một threat cụ thể. Người chơi lần lượt đánh lá và phải chỉ ra threat đó áp dụng ở đâu trên DFD thì mới được điểm. Ván chơi kết thúc với một danh sách threat đã ghi lại.
- Có thể chơi online trên **Copi** ([copi.owasp.org](https://copi.owasp.org)), cùng các edition của Cornucopia. Repo Cornucopia hiện chứa bộ **EoP 5.0** (`eop-cards-5.0`).

**OWASP Cornucopia** ([cornucopia.owasp.org](https://cornucopia.owasp.org/), [GitHub OWASP/cornucopia](https://github.com/OWASP/cornucopia))
- **Website App Edition**: bộ nguồn mới nhất trong repo là **3.0** (`webapp-cards-3.0-*.yaml`, nhiều ngôn ngữ), có file ánh xạ `webapp-asvs-3.0.yaml` và `webapp-capec-3.0.yaml`. README ghi cross-reference tới **ASVS v4 (2019) và v5 (2025)**, MASVS v2.1, **CAPEC v3.9**. Phiên bản trước là 2.2 (và 2.1, phát hành 02/2025). Gồm **6 chất**: Data Validation & Encoding, Authentication, Session Management, Authorization, Cryptography, và **Cornucopia** (chất "trump", gom mọi thứ còn lại). Mỗi chất có 13 lá (Ace, 2–10, J, Q, K) cộng 2 Joker. Chất của Cornucopia dựa trên OWASP Secure Coding Practices Quick Reference Guide, có tham khảo ASVS, WSTG và nguyên tắc của David Rook (theo văn bản trong bộ bài 3.0).
- **Mobile App Edition**: bộ nguồn mới nhất **2.0** (`mobileapp-cards-2.0-*`), có ánh xạ MASTG/MASWE. 6 chất: Platform & Code, Authentication & Authorization, Network & Storage, Resilience, Cryptography, Cornucopia. Bản 1.1 phát hành 02/2025.
- Repo còn có các bộ khác: **Companion** (chủ đề như agentic AI, automated threats), Elevation of MLSec, DbD, Cumulus... Tag phát hành của repo (ví dụ v3.5.15, 22/12/2026) là **phiên bản phần mềm build bộ bài**, không phải số edition.
- Khác EoP: Cornucopia hướng **web/mobile cụ thể hơn**, mỗi lá dẫn tới requirement ASVS/MASVS và CAPEC, nên chuyển thành test case dễ hơn.
- Ví dụ lá (Website App 3.0, chất Authentication): *"Johan can bypass authentication because it is not enforced with equal rigor for all types of authentication functionality (e.g. register, password change, password recovery, log out, administration) or across all versions/channels (e.g. mobile website, mobile app, full website, API, call centre)"*.

**LINDDUN GO**: bộ **33 threat card** về privacy ([02 §4.5](02-requirements-design.md#45-linddun-privacy-threat-modeling); [linddun.org/go](https://linddun.org/go/)). Chơi với một bản phác thảo hệ thống. Trang LINDDUN mô tả GO là phương pháp "lean", nên chạy như một buổi brainstorm có cấu trúc với một đội đa dạng.

**Cách tổ chức một buổi chơi (gợi ý của người viết):** 4–6 người, 60–90 phút, DFD in to hoặc chiếu lên màn hình, có một scribe. Mỗi lá được "ghi điểm" phải đi kèm **vị trí cụ thể trên DFD** và một câu threat statement, ghi luôn vào template ở mục 1.6. Kết thúc bằng 15 phút gom threat, khử trùng lặp và ưu tiên (mục 3).

---

## 6. Đo lường, mô hình trưởng thành và anti-pattern

### 6.1. OWASP SAMM: practice Threat Assessment

Trong SAMM, **Threat Assessment** thuộc business function **Design** ([owaspsamm.org/model/design/threat-assessment](https://owaspsamm.org/model/design/threat-assessment/)). Practice này có 2 stream và 3 mức trưởng thành:

| Mức | Mục tiêu practice | Stream A – **Application Risk Profile** | Stream B – **Threat Modeling** |
|---|---|---|---|
| **1** | Nhận diện threat mức cao cho tổ chức và từng dự án theo kiểu best-effort | Đánh giá rủi ro cơ bản cho từng ứng dụng (likelihood và impact của tấn công) | Threat modeling best-effort, hướng rủi ro, bằng brainstorm, sơ đồ có sẵn và checklist threat đơn giản |
| **2** | Chuẩn hóa và phân tích threat phần mềm ở quy mô toàn tổ chức | Tập trung các risk profile vào **một inventory** để các bên liên quan thấy rủi ro trên toàn bộ ứng dụng | **Chuẩn hóa** đào tạo, quy trình và công cụ threat modeling để mở rộng ra toàn tổ chức |
| **3** | Chủ động cải thiện độ phủ threat trong toàn tổ chức | **Rà lại định kỳ** risk profile để luôn chính xác và cập nhật | **Liên tục tối ưu và tự động hóa** phương pháp threat modeling |

Ánh xạ với nội dung file này (người viết): mức 1 tương ứng §1.1–1.6 làm thủ công; mức 2 tương ứng template chung, đào tạo, công cụ chuẩn (§1.6, §5) và risk inventory (§3.6); mức 3 tương ứng TMaC trong CI, metric (§6.3), cập nhật thư viện threat từ threat intel (§4.5).

### 6.2. BSIMM: các activity liên quan

**BSIMM16** (Black Duck, báo cáo năm 2026, dữ liệu từ **111 tổ chức**) ([blackduck.com](https://www.blackduck.com/resources/analyst-reports/bsimm.html)). Threat modeling nằm chủ yếu ở practice **Architecture Analysis (AA)** (domain SSDL Touchpoints) và **Attack Models (AM)** (domain Intelligence). Số tổ chức quan sát thấy activity lấy từ bảng scorecard của BSIMM16 (tỷ lệ = số tổ chức / 111). Tên và mã activity khớp với các bản BSIMM gần đây; **số 111 tổ chức và các số đếm dưới đây chưa xác minh được** trong lần kiểm định (báo cáo yêu cầu đăng ký để tải):

| Activity | Tên (BSIMM16) | Số tổ chức (tỷ lệ) |
|---|---|---|
| **AA1.1** | Perform security feature review | 89 (80,2%) |
| **AA1.2** | Perform design review for high-risk applications | 51 (45,9%) |
| **AA1.4** | Use a risk methodology to rank applications | 57 (51,4%) |
| **AA2.1** | Perform architecture analysis using a defined process | 35 (31,5%) |
| **AA2.2** | Standardize architectural descriptions | 38 (34,2%) |
| **AA2.4** | Have SSG lead design review efforts | 36 (32,4%) |
| **AA3.1** | Have engineering teams lead AA process | 17 (15,3%) |
| **AA3.2** | Drive analysis results into standard design patterns | 7 (6,3%) |
| **AA3.3** | Make the SSG available as an AA resource or mentor | 14 (12,6%) |
| **AM1.2** | Use a data classification scheme for software inventory | 57 (51,4%) |
| **AM1.3** | Identify potential attackers | 44 (39,6%) |
| **AM1.5** | Gather and use attack intelligence | 78 (70,3%) |
| **AM2.1** | Build attack patterns and abuse cases tied to potential attackers | 20 (18,0%) |
| **AM2.6** | Collect and publish attack stories | 16 (14,4%) |
| **AM2.7** | Build an internal forum to discuss attacks | 18 (16,2%) |
| **AM3.4** | Create technology-specific attack patterns | 9 (8,1%) |
| **AM3.5** | Maintain and use a top N possible attacks list | 12 (10,8%) |

Nhận xét: activity có **quy trình** (AA2.1) chỉ có ở khoảng 1/3 tổ chức, và **do đội engineering tự dẫn dắt** (AA3.1) chỉ khoảng 15%. Nói cách khác, threat modeling bài bản và "tự phục vụ" vẫn còn hiếm ngay cả ở các tổ chức đủ trưởng thành để tham gia BSIMM. BSIMM16 cũng ghi nhận lịch sử đổi mã, ví dụ `AA1.3 Have SSG lead design review efforts` đã thành `AA2.4`.

### 6.3. Metrics cho chương trình threat modeling

Danh sách gợi ý của người viết, xếp theo capability *Measurement* (Value Assessment, Status Tracking, Quantified Risk Management) của Threat Modeling Capabilities (§2.12). Không có bộ metric "chuẩn".

| Nhóm | Metric | Ý nghĩa / cảnh báo |
|---|---|---|
| **Độ phủ** | % ứng dụng tier 1 (hoặc theo risk profile SAMM) có threat model; % story có nhãn `security-review` đã được threat model | Đo việc có làm hay không. Dễ biến thành checkbox nếu chỉ đo cái này |
| **Độ tươi** | Tuổi trung bình của threat model; % threat model rà lại trong 12 tháng; số ngày "stale" (pytm `--stale_days`) | Phát hiện threat model "chết" |
| **Kết quả** | Số threat tìm được mỗi buổi, phân theo mức rủi ro; % threat có response; thời gian từ threat đến ticket | Không nên tối đa hóa "số threat": khuyến khích threat vô nghĩa |
| **Thực thi** | % mitigation ticket hoàn thành đúng hạn; số rủi ro accept đã quá hạn rà lại | Đo vòng đời sau workshop (điểm yếu được nêu trong §7) |
| **Hiệu quả** | % lỗ hổng thiết kế (pentest, bug bounty, sự cố) **đã có** trong threat model so với **bị bỏ sót**; chi phí sửa lỗi thiết kế trước và sau release | Đây là metric gần nhất với giá trị thực, nhưng cần phân loại lỗi cẩn thận |
| **Con người** | Số người đã được đào tạo hoặc đã facilitate; điểm khảo sát của developer ("buổi này có ích không?") | Theo Verreydt và cộng sự (SOUPS 2024), động lực nội tại của developer quan trọng hơn ép buộc |

### 6.4. Anti-pattern phổ biến

**Bốn anti-pattern của Threat Modeling Manifesto** (trích và dịch, [threatmodelingmanifesto.org](https://www.threatmodelingmanifesto.org/)):

| Anti-pattern | Nội dung (Manifesto) | Biểu hiện thực tế và cách khắc phục (người viết) |
|---|---|---|
| **Hero Threat Modeler** | Threat modeling không phụ thuộc vào năng khiếu hay tư duy đặc biệt của một người; mọi người đều có thể và nên làm | Chỉ một AppSec engineer làm threat model cho 50 đội, thành nút cổ chai. Khắc phục: đào tạo security champion, dùng gamification, làm theo story |
| **Admiration for the Problem** | Vượt qua việc chỉ phân tích vấn đề; hướng tới giải pháp thực tế và phù hợp | Danh sách 200 threat không có mitigation hay ticket nào. Khắc phục: mỗi threat phải có response (§3.6) |
| **Tendency to Overfocus** | Đừng đánh mất bức tranh tổng thể, vì các phần của mô hình có thể phụ thuộc lẫn nhau; tránh tập trung thái quá vào kẻ tấn công, asset hoặc kỹ thuật | Cả buổi tranh luận về một kịch bản APT hay crypto, bỏ qua lỗi phân quyền cơ bản. Khắc phục: timebox từng phần tử, parking lot |
| **Perfect Representation** | Nên tạo nhiều biểu diễn, vì không có một góc nhìn lý tưởng duy nhất và mỗi biểu diễn có thể làm lộ ra vấn đề khác | Mất 3 buổi để vẽ DFD "chuẩn". Khắc phục: DFD đủ dùng, cộng thêm sequence diagram hoặc attack tree khi cần |

**Các lỗi khác Shostack nêu** ([shostack.org/resources/threat-modeling](https://shostack.org/resources/threat-modeling)): nhầm **sơ đồ** với toàn bộ threat model; nhầm hình thức với chức năng; dùng kỹ thuật "one-size-fits-all" không khớp với công việc xung quanh; đồng nhất threat modeling với quản lý rủi ro.

**Anti-pattern thực tế khác** (người viết tổng hợp; một phần khớp với các phát hiện ở §7):
- **Threat model một lần** làm cho audit rồi để đó. Trái với Value 3 và 5 của Manifesto.
- **Tool-first**: mua công cụ trước khi có quy trình. Công cụ sinh hàng trăm threat chung chung và đội bỏ qua tất cả.
- **Checkbox compliance**: đo bằng "% dự án có file threat model" mà không đo chất lượng. Trái với Value 1.
- **Không có người ra quyết định**: không ai có quyền accept, nên threat treo mãi ở trạng thái "in discussion".
- **Chỉ nhìn bên ngoài**: bỏ qua insider, lateral movement (§2.5) và chuỗi cung ứng.
- **Đánh điểm giả chính xác**: dùng điểm số với hai chữ số thập phân cho các ước lượng chủ quan (§3.1, nhận xét về DREAD).
- **Mitigation không kiểm chứng**: ghi "đã có WAF" mà không có test. Trái với câu hỏi 4.

---

## 7. Nghiên cứu học thuật về threat modeling trong thực tế (2019–2026)

Chỉ liệt kê các bài **đã xác minh venue** qua trang chính thức (USENIX, DOI/Crossref). Phát hiện chính được tóm tắt từ **abstract**, không phải toàn văn.

| # | Bài báo | Venue | Phương pháp | Phát hiện chính |
|---|---|---|---|---|
| 1 | S. Verreydt, K. Yskout, L. Sion, W. Joosen, *"Threat modeling state of practice in Dutch organizations"* | **SOUPS 2024**, tr. 473–486 ([usenix.org](https://www.usenix.org/conference/soups2024/presentation/verreydt)) | Phỏng vấn bán cấu trúc với người làm thực tế ở các tổ chức lớn tại Hà Lan | Tổ chức đánh giá cao threat modeling không chỉ vì tìm ra threat mà còn vì **nâng cao nhận thức bảo mật** của developer. **Động lực nội tại** của developer quan trọng hơn việc biến nó thành yêu cầu tuân thủ. Khó khăn dai dẳng: **xác định phạm vi, thiếu tài liệu kiến trúc, mở rộng quy mô, follow-up kết quả** |
| 2 | R. E. Thompson, M. McLaughlin, C. Powers, D. Votipka, *"'There are rabbit holes I want to go down that I'm not allowed to go down': An Investigation of Security Expert Threat Modeling Practices for Medical Devices"* | **USENIX Security 2024**, tr. 4909–4926 ([usenix.org](https://www.usenix.org/conference/usenixsecurity24/presentation/thompson)) | 12 phỏng vấn; chuyên gia brainstorm threat và mitigation cho 2 thiết bị y tế | Chuyên gia **không theo thứ tự** các phương pháp quy định, thường đổi chiến lược; bài đề xuất mô hình quy trình 2 phần. Chuyên gia dùng **use case**, một chiến lược mà các công trình trước chưa mô tả. Kết hợp **safety** vào threat modeling là then chốt nhưng chưa rõ cách làm |
| 3 | H. Kaur, C. Powers, R. E. Thompson III, S. Fahl, D. Votipka, *"'Threat modeling is very formal, it's very technical, and also very hard to do correctly': Investigating Threat Modeling Practices in Open-Source Software Projects"* | **USENIX Security 2025**, tr. 2125–2144 ([usenix.org](https://www.usenix.org/conference/usenixsecurity25/presentation/kaur)) | Phỏng vấn 25 developer mã nguồn mở | Dự án do tình nguyện viên vận hành, phi tập trung và ít chuyên gia bảo mật, nên phương pháp có cấu trúc bị coi là tốn kém mà ít lợi ích. Gần như mọi người làm threat modeling **ad hoc** vì dễ, linh hoạt, ít tốn công. Bài đưa ra khuyến nghị hỗ trợ cộng đồng OSS |
| 4 | K. Bernsmed, D. S. Cruzes, M. G. Jaatun, M. Iovan, *"Adopting threat modelling in agile software development projects"* | **Journal of Systems and Software** 183, 01/2022, DOI 10.1016/j.jss.2021.111090 | 4 nghiên cứu về cách các đội agile làm threat modelling | Threat modelling được coi là then chốt nhưng **khó triển khai trong đội agile**. Bài nêu thách thức và good practice với DFD, STRIDE, Microsoft TMT, và khuyến nghị cách làm cho hữu ích hơn |
| 5 | K. Tuma, C. Sandberg, U. Thorsson, M. Widman, T. Herpel, R. Scandariato, *"Finding security threats that matter: Two industrial case studies"* | **Journal of Systems and Software** 179, 2021, DOI 10.1016/j.jss.2021.111003 | So sánh STRIDE với **eSTRIDE** (biến thể ưu tiên rủi ro, tập trung vào phần kiến trúc quan trọng) trong 2 case study công nghiệp (có nhân sự Volvo) | Hai phương pháp tìm số threat tương đương trong cùng thời gian, nhưng nhóm eSTRIDE tìm được **khoảng gấp đôi threat ưu tiên cao**. Kinh nghiệm bảo mật **có ảnh hưởng, nhưng nhỏ**, tới chất lượng kết quả |
| 6 | K. Yskout, T. Heyman, D. Van Landuyt, L. Sion, K. Wuyts, W. Joosen, *"Threat modeling: from infancy to maturity"* | **ICSE-NIER 2020**, tr. 9–12, DOI 10.1145/3377816.3381741 | Position paper (không phải nghiên cứu thực nghiệm), dựa trên tương tác với người làm nghề | Threat modeling trong thực tế **còn non trẻ**. Bài nêu tiêu chí để một phương pháp được công nghiệp áp dụng và các thách thức nghiên cứu |
| 7 | W. Xiong, R. Lagerström, *"Threat modeling – A systematic literature review"* | **Computers & Security** 84, tr. 53–69, 2019, DOI 10.1016/j.cose.2019.03.010 | Systematic literature review | Thông tin xuất bản đã xác minh. Phạm vi (theo các bài trích dẫn nó: khoảng 54 bài, nhóm thành 3 cụm) **chưa xác minh từ toàn văn** |
| 8 | W. B. Mbaka, K. Tuma, *"Less is more: usefulness of data flow diagrams and large language models for security threat validation"* | **Empirical Software Engineering** 31(5), bài số 122, 2026, DOI 10.1007/s10664-026-10837-z (registered report trình bày tại ESEM 2024, arXiv 2408.07537) | Nghiên cứu với 68 người làm nghề, cộng pilot 41 học viên thạc sĩ và think-aloud 3 người | Cung cấp thêm tài liệu (DFD, gợi ý do LLM sinh) **không giúp** người làm nghề **kiểm chứng threat** tốt hơn. Thông điệp: "less is more" |

**Bài liên quan, xác minh một phần:**
- N. E. Díaz Ferreyra và cộng sự, *"Emerging Challenges in Threat Modeling for GenAI-Augmented Systems: A View from the Trenches"*. Venue ESEM 2026 chỉ xác nhận qua ghi chú trên arXiv (2607.28431) **(chưa xác minh trên trang chính thức)**. Áp dụng 3 phương pháp threat modeling có tính tới GenAI trên một case study tại doanh nghiệp vừa và nhỏ: các phương pháp tìm ra threat khác nhau, hỗ trợ hạn chế cho rủi ro chuỗi cung ứng và rủi ro yếu tố con người, và người làm nghề lo ngại về công sức và khả năng tích hợp vào quy trình.
- A.-D. Tran, K. Yskout, W. Joosen, *"Threat Modeling: A Rough Diamond or Fool's Gold?"*, ECSA 2023 workshops, Springer LNCS 14590 (2024), tr. 120–129, DOI 10.1007/978-3-031-66326-0_8. Chỉ xác minh thông tin thư mục, **chưa đọc nội dung**.
- Một multivocal literature review về **hiệu quả** của threat modeling (nhóm KU Leuven), được cho là đăng ở IEEE TSE, **chưa xác minh**, nên không trích.

**Tổng hợp phát hiện** (người viết):
1. **Khoảng cách lý thuyết và thực hành:** chuyên gia và developer hiếm khi theo đúng quy trình của phương pháp (bài 2, 3). Làm ad hoc là phổ biến. Điều này ủng hộ lập luận "fast, cheap and good" của Shostack (§1.8) và cách tiếp cận continuous (§1.1).
2. **Khó khăn tổ chức lớn hơn khó khăn kỹ thuật:** phạm vi, tài liệu kiến trúc, quy mô, follow-up (bài 1, 4). Vì vậy nên đầu tư vào template, gắn với backlog, và metric về thực thi (§1.6, §1.7, §6.3).
3. **Ưu tiên rủi ro sớm giúp tìm threat "quan trọng"** (bài 5). Đây là lý do nên bắt đầu từ trust boundary và asset quan trọng.
4. **Thêm thông tin hay thêm AI chưa chắc đã tốt hơn** (bài 8). Công cụ và LLM cần được đánh giá thực nghiệm trước khi đưa vào quy trình.
5. **Lĩnh vực đặc thù** (y tế, GenAI) cần mở rộng phương pháp: safety, chuỗi cung ứng, yếu tố con người (bài 2, bài GenAI).

---

## 8. Tóm tắt cho người làm đồ án

1. Dùng **Four Question Framework** làm khung. Vẽ **DFD context + L1**, đánh dấu trust boundary, ghi rõ quy ước cấp độ.
2. Tìm threat bằng **STRIDE-per-element**, thêm **LINDDUN GO** nếu có dữ liệu cá nhân. Đối chiếu **CAPEC / OWASP Top 10** để kiểm tra bỏ sót. Với thiết bị nhúng thì dùng **EMB3D**.
3. Phân tích sâu 1–2 threat rủi ro cao bằng **attack tree / attack-defense tree**.
4. Ưu tiên bằng **OWASP Risk Rating** (ghi rõ các factor), hoặc thử **FAIR** cho một kịch bản để thấy sự khác biệt giữa định tính và định lượng.
5. Ghi mọi thứ theo **template §1.6**. Mỗi threat có **response** (mitigate/eliminate/transfer/accept), ticket, test.
6. Viết model bằng **pytm** (ví dụ §5.1) hoặc **Threagile**, lưu trong repo, có commit history để chứng minh threat model "sống".
7. Tự đánh giá theo **SAMM Threat Assessment** (đạt mức 1 hay mức 2?) và checklist "đủ tốt" ở §1.8.

---

## 9. Nguồn tham khảo

**Khung, quy trình, hướng dẫn**
- Threat Modeling Manifesto (2020): https://www.threatmodelingmanifesto.org/
- Threat Modeling Capabilities (nhóm tác giả Manifesto; dự án năm 2023): https://threatmodelingmanifesto.org/capabilities ; blog Shostack: https://shostack.org/blog/threat-modeling-capabilities
- Shostack + Associates, "Threat Modeling" (Four Question Framework): https://shostack.org/resources/threat-modeling ; PDF: https://shostack.org/files/papers/The_Four_Question_Framework.pdf
- A. Shostack, *Fast, Cheap and Good: An Unusual Tradeoff Available in Threat Modeling*, whitepaper, 12/2021: https://adam.shostack.org/files/papers/Fast-Cheap-and-Good.pdf
- A. Shostack, "Nothing Is Good Enough: Fast and Cheap Are Undervalued as Influencers of Security Tool Adoption", IEEE Security & Privacy 21(1):78–83, 2023, DOI 10.1109/MSEC.2022.3223551; preprint https://arxiv.org/abs/2301.03593
- A. Shostack, *Threat Modeling: Designing for Security*, Wiley, 2014.
- I. Tarandach, M. J. Coles, *Threat Modeling: A Practical Guide for Development Teams*, O'Reilly, 11/2020: https://www.oreilly.com/library/view/threat-modeling/9781492056546/
- Autodesk, Continuous Threat Modeling: https://github.com/Autodesk/continuous-threat-modeling
- OWASP Threat Modeling Process (Historical): https://community.owasp.org/Threat_Modeling_Process ; OWASP Threat Modeling: https://community.owasp.org/Threat_Modeling
- OWASP Threat Modeling Playbook (OTMP): https://owasp.org/projects/threat-modeling-playbook-otmp ; https://github.com/Toreon/threat-model-playbook
- OWASP Threat Modeling Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html
- OWASP Developer Guide – Threat modeling: https://devguide.owasp.org/en/04-design/01-threat-modeling/01-threat-modeling
- Hernan, Lambert, Ostwald, Shostack, "Uncover Security Design Flaws Using The STRIDE Approach", MSDN Magazine, 11/2006: https://learn.microsoft.com/en-us/archive/msdn-magazine/2006/november/uncover-security-design-flaws-using-the-stride-approach
- L. Kohnfelder, P. Garg, "The Threats To Our Products", Microsoft (nội bộ), 01/04/1999, bản lưu: https://threatmodelingbook.com/files/microsoft/The-Threats-To-Our-Products.docx

**Phương pháp bổ sung**
- N. Shevchenko, T. A. Chick, P. O'Riordan, T. Scanlon, C. Woody, *Threat Modeling: A Summary of Available Methods*, SEI/CMU, 2018: https://www.sei.cmu.edu/library/threat-modeling-a-summary-of-available-methods
- M. Eddington, B. Larcom, E. Saitta, *Trike v1 Methodology Document [Draft]*, 20/07/2005: http://trike.sourceforge.net/papers/
- N. R. Mead, F. Shull, K. Vemuru, O. Villadsen, *A Hybrid Threat Modeling Method*, CMU/SEI-2018-TN-002: https://www.sei.cmu.edu/library/a-hybrid-threat-modeling-method/ ; blog: https://sei.cmu.edu/blog/the-hybrid-threat-modeling-method/
- J. Cleland-Huang, "How Well Do You Know Your Personae Non Gratae?", IEEE Software 31(4):28–31, 2014, DOI 10.1109/MS.2014.85
- T. Denning, B. Friedman, T. Kohno, Security Cards (UW, 2013): https://securitycards.cs.washington.edu
- B. Potteiger, G. Martins, X. Koutsoukos, "Software and Attack Centric Integrated Threat Modeling for Quantitative Risk Assessment", HotSoS 2016, DOI 10.1145/2898375.2898390
- E. M. Hutchins, M. J. Cloppert, R. M. Amin, "Intelligence-Driven Computer Network Defense Informed by Analysis of Adversary Campaigns and Intrusion Kill Chains", Lockheed Martin / ICIW 2011.
- P. Pols, The Unified Kill Chain: https://www.unifiedkillchain.com/
- B. Kordy, S. Mauw, S. Radomirović, P. Schweitzer, "Attack–defense trees", Journal of Logic and Computation (online 2012, in 2014).
- B. Kordy, P. Kordy, S. Mauw, P. Schweitzer, "ADTool: Security Analysis with Attack–Defense Trees", QEST 2013, LNCS 8054:173–176; https://satoss.uni.lu/software/adtool/
- M. Souppaya, K. Scarfone, NIST SP 800-154 (Initial Public Draft), *Guide to Data-Centric System Threat Modeling*, 03/2016: https://csrc.nist.gov/pubs/sp/800/154/ipd

**Đánh giá rủi ro**
- OWASP Risk Rating Methodology: https://community.owasp.org/OWASP_Risk_Rating_Methodology
- The Open Group, Open FAIR Body of Knowledge (O-RT 3.0.1, O-RA 2.0.1): https://www.opengroup.org/open-fair
- FIRST, CVSS v4.0 Specification: https://www.first.org/cvss/v4-0/specification-document ; User Guide: https://www.first.org/cvss/v4-0/user-guide

**Thư viện tri thức**
- MITRE CAPEC: https://capec.mitre.org/ ; ATT&CK versions: https://attack.mitre.org/resources/versions/
- MITRE EMB3D: https://emb3d.mitre.org/
- MITRE D3FEND: https://d3fend.mitre.org/
- MITRE CTID, "Turn Your Threat Model to Supermodel with ATT&CK" (08/07/2024): https://ctid.mitre.org/blog/2024/07/08/turn-your-threat-model-to-supermodel-with-attack/
- OWASP Top 10:2025: https://top10.owasp.org/2025 ; OWASP Mobile Top 10: https://owasp.org/www-project-mobile-top-10/ ; OWASP Top 10 for Agentic Applications: https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications/

**Công cụ và trò chơi**
- OWASP pytm: https://github.com/OWASP/pytm ; PyPI: https://pypi.org/project/pytm/
- Threagile: https://github.com/Threagile/threagile
- OWASP Threat Dragon: https://github.com/OWASP/threat-dragon
- Microsoft Threat Modeling Tool releases: https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-releases
- AWS Threat Composer: https://github.com/awslabs/threat-composer
- IriusRisk Community: https://iriusrisk.com/community
- Threatspec: https://github.com/threatspec/threatspec
- Elevation of Privilege: https://shostack.org/eop ; A. Shostack, "Elevation of Privilege: Drawing Developers into Threat Modeling", USENIX 3GSE '14: https://www.usenix.org/node/184967
- OWASP Cornucopia: https://cornucopia.owasp.org/ ; https://github.com/OWASP/cornucopia ; Copi: https://copi.owasp.org
- LINDDUN / LINDDUN GO: https://linddun.org/ ; https://linddun.org/go/

**Mô hình trưởng thành**
- OWASP SAMM – Threat Assessment: https://owaspsamm.org/model/design/threat-assessment/
- BSIMM16 (Black Duck, 2026): https://www.blackduck.com/resources/analyst-reports/bsimm.html

**Nghiên cứu học thuật**: xem bảng ở §7 (link USENIX và DOI ngay trong bảng).

---

## Ghi chú kiểm định

- Ngày kiểm định: 23/12/2026.
- **Đã chạy thử:** ví dụ pytm §5.1 với pytm 1.4.1 / Python 3.14 (72 finding); mô phỏng Monte Carlo FAIR §3.3 (Python, seed 2026).
- **Chưa xác minh / cần kiểm tra thêm:** nguồn gốc STRIDE-LM (whitepaper Lockheed Martin chỉ biết qua nguồn thứ cấp); danh sách đầy đủ 18 giai đoạn của Unified Kill Chain bản mới nhất; số phiên bản O-RA hiện hành (2.0.1 hay 3.0.1) và tên yếu tố FAIR theo O-RT 3.x; câu chữ chính xác của Threat Grammar (AWS); giới hạn hiện tại của IriusRisk Community; nội dung W3C Threat Modeling Guide; ngày phát hành D3FEND 1.6.0 và EMB3D bản đầu; nội dung chi tiết Autodesk CTM handbook; năm phát hành OWASP CI/CD Top 10; venue chính thức của bài GenAI (ESEM 2026); thuật ngữ xử lý rủi ro theo từng phiên bản ISO.
- Các con số EMB3D (81 threat, 89 mitigation) là số đếm các ID trên trang chủ, không phải con số MITRE công bố.

**Kiểm định độc lập lần 2 (24/12/2026)**
- Đã kiểm khoảng 120 khẳng định: 8 bài ở §7 (Crossref, trang USENIX), PnG, Quantitative TMM, Security Cards (42 lá, 4 chiều), NIST SP 800-154 (IPD 03/2016, planning note 23/01/2025), Threat Modeling Capabilities (đếm lại được 38 capability, 7 area, phân bố 3/6/12/4/5/3/5; dự án năm 2023), SAMM Threat Assessment, toàn bộ factor, thang điểm, ngưỡng, ma trận và ví dụ của OWASP Risk Rating (so với trang OWASP), CAPEC 3.9, ATT&CK, EMB3D v2.1 (81 TID, 89 MID), D3FEND 1.6.0, release của Threagile, Threat Dragon, Threat Composer, Cornucopia, Threatspec, khóa YAML của Threagile (so với `demo/example/threagile.yaml`).
- Đã chạy lại: ví dụ pytm 1.4.1 trên Python 3.14 (ra 72 finding, phân bố đúng như file ghi, `--list` có 113 dòng, `Finding` có trường `cvss` và `response`); mô phỏng FAIR (trung bình ≈ 416 triệu, trung vị ≈ 204 triệu, P90 ≈ 1,2 tỷ, 37% năm không tổn thất, 14% năm vượt 1 tỷ, khớp với file). Đã tính lại tay mọi phép tính OWASP RR và không thấy sai.
- Đã sửa 6 chỗ: ATT&CK v20.1 → v20.2; bổ sung số in của bài "Nothing Is Good Enough" (IEEE S&P 21(1):78–83, 2023); thêm số trang của Thompson và cộng sự (4909–4926); thêm số tập/bài của Mbaka & Tuma (31(5), bài 122); câu về kinh nghiệm bảo mật trong bài Tuma đổi thành "có ảnh hưởng, nhưng nhỏ" cho đúng với bài; gắn nhãn chưa xác minh cho thứ tự tác giả, ngày của Trike v1 và các số đếm của BSIMM16.
- Vẫn chưa xác minh: danh sách 18 giai đoạn của UKC (không tải được white paper); abstract của Bernsmed và cộng sự (ScienceDirect chặn); số liệu của BSIMM16.

