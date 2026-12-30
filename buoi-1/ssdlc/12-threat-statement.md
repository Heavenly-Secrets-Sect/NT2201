# Threat Statement: cách viết mô tả mối đe dọa có cấu trúc

> Môn: An toàn ứng dụng và hệ thống – NT2201 (Cao học UIT)
> Tài liệu liên quan: [02-requirements-design.md](02-requirements-design.md) §4 (STRIDE, attack tree, CAPEC/ATT&CK) và §5 (ví dụ ShopX, bảng T01–T18); [08-threat-modeling-practice.md](08-threat-modeling-practice.md) (quy trình, workshop, risk rating, công cụ); [09-threat-modeling-domains.md](09-threat-modeling-domains.md) (threat theo domain: cloud, API, mobile, IoT/automotive, AI agent, supply chain); [10-trust-boundary-vulnerability.md](10-trust-boundary-vulnerability.md) (trust boundary, phân biệt threat và vulnerability); [11-stride-attack-trees.md](11-stride-attack-trees.md) (STRIDE và attack tree chuyên sâu).
> File này chỉ bàn **một việc**: viết từng threat thành một câu (hoặc bản ghi) có cấu trúc, đủ để người khác hiểu, ưu tiên, giảm thiểu và kiểm thử. Phần trùng với các file trên chỉ nhắc ngắn kèm link.
> Cập nhật: 23/12/2026. Cấu trúc grammar, tên trường, câu mẫu, tiêu đề bài viết, tên phụ lục và các ID (CWE/CAPEC/ATT&CK/ATLAS/ASVS) được đối chiếu với nguồn chính thức. Điều gì chưa đối chiếu được ghi **(chưa xác minh)**. Câu ví dụ do người viết soạn thì không đánh dấu trích dẫn; câu trích nguyên văn đặt trong dấu ngoặc kép hoặc khối code và có ghi nguồn.

---

## Mục lục

1. [Threat statement là gì và vì sao cần](#1-threat-statement-là-gì-và-vì-sao-cần)
2. [AWS Threat Composer threat grammar](#2-aws-threat-composer-threat-grammar)
3. [Các cách viết threat khác](#3-các-cách-viết-threat-khác)
4. [Tiêu chí chất lượng và checklist chấm điểm](#4-tiêu-chí-chất-lượng-và-checklist-chấm-điểm)
5. [Anti-pattern: 12 cặp KÉM → TỐT](#5-anti-pattern-12-cặp-kém--tốt)
6. [Từ threat statement đến mitigation, requirement, test và risk entry](#6-từ-threat-statement-đến-mitigation-requirement-test-và-risk-entry)
7. [Thư viện threat statement mẫu theo domain](#7-thư-viện-threat-statement-mẫu-theo-domain)
8. [Template và hướng dẫn workshop](#8-template-và-hướng-dẫn-workshop)
9. [Bài tập có lời giải](#9-bài-tập-có-lời-giải)
10. [Nguồn tham khảo](#10-nguồn-tham-khảo)

---

## 1. Threat statement là gì và vì sao cần

### 1.1. Định nghĩa làm việc

**Threat statement** là một câu (hoặc một bản ghi có trường) mô tả **ai/cái gì** (threat source), **trong điều kiện nào** (prerequisites), **làm gì** (threat action), **gây ra hậu quả trực tiếp gì** (threat impact), và **làm suy giảm mục tiêu bảo mật nào của tài sản nào** (impacted goal, impacted assets). Đây là cách diễn đạt câu trả lời cho câu hỏi 2 của Four Question Framework, *"What can go wrong?"* (xem [02 §4.1](02-requirements-design.md#41-threat-modeling-manifesto) và [08 §1](08-threat-modeling-practice.md#1-threat-modeling-trong-thực-tế)).

AWS mô tả mục đích của threat statement như sau: *"Threat statements are a way to maintain consistency and conciseness when you document your threat."* (AWS Security Blog, "Threat modeling your generative AI workload to evaluate security risk", 18/11/2024).

### 1.2. Mơ hồ và hành động được

| Cách ghi | Vấn đề | Đội phát triển làm được gì với nó? |
|---|---|---|
| "Hacker tấn công hệ thống." | Không có actor cụ thể, không có điểm vào, không có hành động, không có hậu quả. | Không gì cả. Không viết được test, không ước lượng được likelihood. |
| "SQL injection." | Đây là tên một **lớp lỗ hổng/kỹ thuật** (CWE-89 / CAPEC-66), không nói ai khai thác ở đâu để được gì. | Có thể chạy SAST chung chung, nhưng không biết ưu tiên endpoint nào. |
| "Một người dùng Internet chưa đăng nhập, gửi được dữ liệu vào tham số `q` của API `/search`, có thể chèn câu lệnh SQL để đọc bảng `customers`, dẫn đến lộ email và số điện thoại của toàn bộ khách hàng, làm giảm tính bí mật của dữ liệu cá nhân khách hàng." | Đủ actor, điều kiện, hành động, tác động, tài sản. | Biết chính xác endpoint cần parameterized query (mitigation), viết được abuse test (payload vào `q`), xếp hạng được (unauthenticated + PII → cao). |

Khác biệt cốt lõi: câu thứ ba **kiểm thử được** (testable) và **giảm thiểu được** (actionable). Một threat statement tốt là "đơn vị công việc" cho các bước sau.

### 1.3. Vị trí trong quy trình threat modeling

```
Q1 What are we working on?   → DFD, trust boundary, tài sản        (02 §5.1, 08 §1.3–1.4, 10)
Q2 What can go wrong?        → brainstorm (STRIDE, attack tree, thư viện threat)  (02 §4.3, 11)
                              → **viết threat statement**  ← FILE NÀY
Q3 What are we going to do?  → mitigation, security requirement, quyết định Accept/Transfer
Q4 Did we do a good enough job? → test case, review, risk register   (08 §1.8)
```

Brainstorm (STRIDE-per-element, attack tree, PnG, Security Cards…) tạo ra **ý tưởng**; threat statement chuẩn hóa ý tưởng đó thành **bản ghi**. Mỗi bản ghi là gốc của một chuỗi truy vết:

```
Threat statement ──► Mitigation (control) ──► Security requirement (ASVS ID / yêu cầu dẫn xuất)
        │                    │                            │
        │                    └──► Ticket backlog          └──► Test case (Given/When/Then, abuse test)
        └──► Risk entry (likelihood × impact, owner, quyết định xử lý) trong risk register
```

Mục 6 trình bày bảng truy vết đầy đủ cho 5 threat.

### 1.4. Threat statement KHÔNG phải là

- **Vulnerability** (điểm yếu): "API không kiểm tra quyền sở hữu `orderId`" là vulnerability/thiếu sót thiết kế. Threat là *hành động* của actor lợi dụng điểm yếu đó. Phân biệt chi tiết: xem [10-trust-boundary-vulnerability.md](10-trust-boundary-vulnerability.md).
- **Mitigation thiếu**: "Thiếu MFA" là mô tả control vắng mặt, không phải threat. Threat tương ứng là "kẻ tấn công có danh sách credential bị lộ có thể đăng nhập…".
- **Attack step / kịch bản đầy đủ**: một threat statement là một câu; chuỗi bước chi tiết ("how it can go wrong") thuộc attack tree hoặc kill chain ([11](11-stride-attack-trees.md)). Bài blog GenAI của AWS cũng tách hai mức này: threat statement là tóm tắt "what can go wrong", còn *"attack steps, as an analysis of 'how it can go wrong'"* là bước tùy chọn.
- **Rủi ro (risk)**: risk = threat × likelihood × impact trong ngữ cảnh. Threat statement cung cấp đầu vào cho đánh giá rủi ro (đặc biệt là các trường impact), nhưng bản thân nó chưa có điểm số.

---

## 2. AWS Threat Composer threat grammar

### 2.1. Nguồn gốc và nguồn chính thức

- **Threat Composer** là công cụ mã nguồn mở của AWS (repo [github.com/awslabs/threat-composer](https://github.com/awslabs/threat-composer), giấy phép Apache-2.0). README mô tả: *"Uses "Threat Grammar" to help you iteratively write useful threats, with full examples for inspiration"* và dẫn link tới trang "Threat Grammar" trong workshop AWS *Threat modeling for builders* (`catalog.workshops.aws/threatmodel/en-US/what-can-go-wrong/threat-grammar`; trang này render bằng JavaScript nên người viết không tải được nội dung để đối chiếu – **(chưa xác minh nội dung trang workshop)**).
- **AWS Security Blog – bài có câu grammar nguyên văn**: "Threat modeling your generative AI workload to evaluate security risk", tác giả Danny Cortegaca, Ana Malhotra, Kareem Abdol-Hamid, ngày 18/11/2024. Câu nguyên văn:

  > *"At AWS, we adhere to a threat grammar which follows the syntax: A [threat source] with [prerequisites] can [threat action] which leads to [threat impact], negatively impacting [impacted assets]."*

- **AWS Security Blog – "How to approach threat modeling"**: tác giả **Darran Boyd**, đăng **11/01/2021**; được cập nhật ngày 14/02/2022, 03/08/2022 và **25/04/2023** (bổ sung tài nguyên học). Lưu ý cho người trích dẫn: bài này **không phải bài năm 2023** và **không chứa threat grammar**; nó bàn khía cạnh con người/quy trình (chọn cách tiếp cận nhất quán, phân rã workload theo feature, brainstorm "What can go wrong?" bằng STRIDE/OWASP Top 10, xây threat catalog riêng của tổ chức "to drive consistency in the granularity of threats that you model"). Khi trích grammar, hãy dẫn bài GenAI 2024 hoặc mã nguồn Threat Composer.

### 2.2. Sáu trường của grammar (đối chiếu mã nguồn)

Tên trường, thứ tự và mô tả dưới đây lấy từ `packages/threat-composer/src/data/threatFieldData.ts` và schema `TemplateThreatStatementSchema` (`src/customTypes/threats.ts`) trong repo awslabs/threat-composer (commit ngày 22/12/2026).

| # | Trường (UI) | Key JSON | Kiểu | Mô tả nguyên văn trong mã nguồn | Ví dụ nguyên văn trong mã nguồn |
|---|---|---|---|---|---|
| 1 | Threat source | `threatSource` | string | "Consider who or what is the source of the threat." / "The entity taking action." | "An actor (a useful default), An internet-based actor, An internal or external actor" |
| 2 | Prerequisites | `prerequisites` | string | "Consider what conditions or requirement that must be met in order for a threat sources (e.g. threat actor) actions to be viable." | "with access to another user's token", "who has administrator access", "with user permissions", "in a mitm position", "with a network path to the API" |
| 3 | Threat action | `threatAction` | string | "What actions are being performed by, or related to the threat source?" | "spoof another user", "tamper with data stored in the database", "make thousands of concurrent requests" |
| 4 | Threat impact | `threatImpact` | string | "What are the direct/initial impacts of the threat actions if they were to be successful?" | "unauthorized access to the user's bank account information", "modifying the username for the all-time high score", "a web application being unable to handle other user requests" |
| 5 | Impacted goal | `impactedGoal` | **mảng** string | "Which desirable goal for the organisation assets is impacted negatively as a result?" | token gợi ý: `confidentiality`, `integrity`, `availability` |
| 6 | Impacted assets | `impactedAssets` | **mảng** string | "Which assets are in scope for negative impact as a result?" | (tự nhập, ví dụ "billing") |

Ghi chú:

- Impacted goal mặc định là bộ ba CIA, nhưng mô tả trong schema nói rõ đây là *"information security or business objective"*, nên có thể dùng mục tiêu khác (ví dụ "privacy", "safety", "non-repudiation", "doanh thu") – tùy quy ước của đội.
- Trong tài liệu `docs/WEB-APP.md` (mục Threat Examples), key prerequisites bị viết sai chính tả là `prerequistes`; schema thật dùng `prerequisites`.

### 2.3. Trường nào bắt buộc?

Câu trả lời ngắn: **về schema thì không trường nào bắt buộc**, nhưng công cụ phân loại các trường theo mục đích và nhắc người viết điền đủ.

1. **Schema**: trong JSON Schema `schemas/threat-composer-v1.schema.json`, một threat chỉ bắt buộc `id` và `numericId`; cả sáu trường grammar đều là optional.
2. **Mẫu câu tối thiểu**: mỗi trường có `fieldId` là một bit (1, 2, 4, 8, 16, 32). Bảng `threatStatementFormat.ts` định nghĩa 8 mẫu câu, mẫu nhỏ nhất (mã 7 = 1+2+4) gồm source + prerequisites + action. Nếu thiếu source/prerequisites/action, hàm `renderThreatStatement` tự chèn chỗ trống ("threat source", "perform a threat action") và hiển thị gợi ý. Như vậy **threat source, prerequisites và threat action là bộ khung tối thiểu** của một câu.
3. **Insights dashboard** (`WorkspaceInsights/components/ThreatGrammar`) chia sáu trường thành hai nhóm, đây là cách hiểu hữu ích nhất cho sinh viên:
   - **"Inputs for mitigation"**: Threat source, Prerequisites, Threat action → cần để **thiết kế biện pháp giảm thiểu**.
   - **"Inputs for prioritisation"**: Threat impact, Impacted goal, Impacted assets → cần để **xếp hạng ưu tiên/đánh giá rủi ro**.
   - Dashboard còn đếm threat "Not using grammar" (không điền trường nào, chỉ có text tự do).
4. **Gợi ý (suggestions) nguyên văn trong `renderThreatStatement`**:
   - Thiếu action: *"Consider what actions are being performed by, or related to the threat source. Knowing this is required in order to mitigate the threat"*.
   - Thiếu prerequisites: *"No prerequisites this is often a sign you can decompose into multiple threat statements that have different prerequisites"* – tức là khi không nghĩ ra điều kiện tiên quyết, thường threat đang quá rộng và nên tách.
   - Trường prerequisites/action/impact chỉ có một từ: *"Looks like your … is a single word, consider being more descriptive"*.

**Quy ước của tài liệu này (khuyến nghị cho bài tập môn học)**: bắt buộc điền **cả sáu trường**; nếu thật sự không có prerequisites thì ghi rõ "không cần điều kiện đặc biệt" trong ghi chú, không để trống.

### 2.4. Tám mẫu câu (nguyên văn từ `threatStatementFormat.ts`)

Câu được ráp tự động tùy theo trường nào có giá trị (mã = tổng `fieldId`):

| Mã | Template nguyên văn |
|---|---|
| 7 | `A [threat_source] [prerequisites] can [threat_action]` |
| 15 | `A [threat_source] [prerequisites] can [threat_action], which leads to [threat_impact]` |
| 23 | `A [threat_source] [prerequisites] can [threat_action], resulting in reduced [impacted_goal]` |
| 31 | `A [threat_source] [prerequisites] can [threat_action], which leads to [threat_impact], resulting in reduced [impacted_goal]` |
| 39 | `A [threat_source] [prerequisites] can [threat_action], negatively impacting [impacted_assets]` |
| 47 | `A [threat_source] [prerequisites] can [threat_action], which leads to [threat_impact], negatively impacting [impacted_assets]` |
| 55 | `A [threat_source] [prerequisites] can [threat_action], resulting in reduced [impacted_goal] of [impacted_assets]` |
| 63 | `A [threat_source] [prerequisites] can [threat_action], which leads to [threat_impact], resulting in reduced [impacted_goal] of [impacted_assets]` |

So với câu trong blog 2024 (*"A [threat source] **with** [prerequisites] can…"*): trong công cụ, từ nối "with/who/that…" **nằm trong nội dung trường prerequisites** do người viết nhập (ví dụ "with access to…", "who has administrator access"), không nằm trong template. Mạo từ "A/An" được chọn tự động. Vì vậy mẫu 63 là dạng đầy đủ nên dùng.

### 2.5. Ví dụ điền dần (progressive)

Ví dụ nguyên văn trong `threatStatementExamples.json` của Threat Composer (ứng dụng đăng ký xe):

> threatSource = "threat actor", prerequisites = "who can register a vehicle", threatAction = "claim they did not do so", threatImpact = "the actor disputing financial charges related to the registration of a vehicle", impactedGoal = ["integrity"], impactedAssets = ["billing"], STRIDE = R.
>
> → *"A threat actor who can register a vehicle can claim they did not do so, which leads to the actor disputing financial charges related to the registration of a vehicle, resulting in reduced integrity of billing"* (câu ráp theo mẫu 63).

Ví dụ người viết soạn cho hệ thống ShopX ở [02 §5](02-requirements-design.md#5-ví-dụ-threat-model-hoàn-chỉnh-web-app-có-đăng-nhập-và-thanh-toán) (threat T08 – IDOR), điền từng bước như trong editor:

| Bước | Trường thêm vào | Câu hiển thị (mẫu) |
|---|---|---|
| 1 | threat source = "authenticated customer" | `An authenticated customer…` |
| 2 | prerequisites = "who knows or can guess another customer's order ID" | `An authenticated customer who knows or can guess another customer's order ID can perform a threat action` (gợi ý: thiếu action) |
| 3 | threat action = "call GET /api/orders/{orderId} with that ID" | mẫu 7 |
| 4 | threat impact = "viewing another customer's name, address and order history" | mẫu 15 |
| 5 | impacted goal = [confidentiality] | mẫu 31 |
| 6 | impacted assets = [order data, customer PII] | mẫu 63 |

Câu hoàn chỉnh:

> *An authenticated customer who knows or can guess another customer's order ID can call GET /api/orders/{orderId} with that ID, which leads to viewing another customer's name, address and order history, resulting in reduced confidentiality of order data and customer PII.*

### 2.6. Bản dịch mẫu tiếng Việt

Grammar tiếng Anh không bắt buộc phải dịch sát. Mẫu tiếng Việt đề xuất (người viết soạn, giữ thứ tự 6 trường):

> **[Một/Một nhóm] [threat source] [prerequisites] có thể [threat action], dẫn đến [threat impact], làm suy giảm [impacted goal] của [impacted assets].**

Ví dụ:

> Một khách hàng đã đăng nhập, biết hoặc đoán được mã đơn hàng của khách hàng khác, có thể gọi `GET /api/orders/{orderId}` với mã đó, dẫn đến xem được tên, địa chỉ và lịch sử mua hàng của người khác, làm suy giảm tính bí mật của dữ liệu đơn hàng và dữ liệu cá nhân khách hàng.

Mẹo viết tiếng Việt:

- Prerequisites đặt ngay sau actor, ngăn bằng dấu phẩy ("…, đã có quyền X, …") hoặc bằng "có/đã/đang…".
- Threat action bắt đầu bằng **động từ** cụ thể (gửi, sửa, gọi, chèn, đọc, phát lại, tải lên…).
- Impacted goal dùng thuật ngữ cố định: tính bí mật (confidentiality), tính toàn vẹn (integrity), tính sẵn sàng (availability); có thể thêm "khả năng truy vết/chống chối bỏ", "quyền riêng tư", "an toàn vật lý (safety)".
- Nếu xuất sang Threat Composer, nên nhập trường bằng tiếng Anh vì template ghép chuỗi tiếng Anh ("can", "which leads to"…); có thể dùng `customTemplate` cho câu tiếng Việt (trường có trong schema, mô tả *"Custom template used for threat statement generation"*), nhưng hành vi chi tiết của custom template trong UI **(chưa xác minh)**.

### 2.7. Định dạng lưu: file `.tc.json`

Threat Composer lưu toàn bộ workspace trong một file JSON (đuôi `.tc.json`, ví dụ trong repo: `GenAIChatbot.tc.json`, `ThreatComposer.tc.json`; AWS Toolkit cho VS Code mở trực tiếp file `.tc.json`). Theo `schemas/threat-composer-v1.schema.json` (JSON Schema draft 2020-12):

- Khóa cấp cao: `schema` (số phiên bản, hiện là 1 – khóa bắt buộc duy nhất), `applicationInfo`, `architecture`, `dataflow`, `assumptions`, `mitigations`, `assumptionLinks`, `mitigationLinks`, `threats`, `brainstorm`.
- Mỗi phần tử `threats[]`: `id` (UUID), `numericId`, `displayOrder`, `metadata`, `tags`, `threatSource`, `prerequisites`, `threatAction`, `threatImpact`, `impactedGoal`, `impactedAssets`, `statement` (câu đã ráp), `customTemplate`, `status`.
- `status` của threat: `threatIdentified`, `threatResolved`, `threatResolvedNotUseful`. Status của mitigation: `mitigationIdentified`, `mitigationInProgress`, `mitigationResolved`, `mitigationResolvedWillNotAction`.
- `metadata` là mảng `{key, value}` với các key được schema cho phép: `STRIDE` (mảng giá trị trong `S,T,R,I,D,E`), `Priority` (`High`/`Medium`/`Low`), `Comments` (≤1000 ký tự), `source` (= `threatPack`), `threatPackId`, `threatPackThreatId`, `threatPackMitigationCandidateId`, và key tùy biến có tiền tố `custom:` (ví dụ `custom:CWE`).
- `mitigationLinks[]`: `{ "mitigationId": <UUID>, "linkedId": <UUID của threat hoặc assumption> }` – đây là cơ chế liên kết threat ↔ mitigation. `assumptionLinks` tương tự cho assumption.

Ví dụ một threat (rút gọn nguyên văn từ `GenAIChatbot.tc.json`):

```json
{
  "id": "e0dd8e30-ea1d-4337-839b-53dac4ebf3d8",
  "numericId": 39,
  "metadata": [
    { "key": "Priority", "value": "Low" },
    { "key": "STRIDE", "value": ["I"] }
  ],
  "tags": ["LLM10 Unbounded Consumption"],
  "threatSource": "external threat actor",
  "prerequisites": "can issue strategic queries to an LLM API",
  "threatAction": "harvest sufficient responses",
  "threatImpact": "replicating model functionality through distillation",
  "impactedGoal": ["confidentiality"],
  "impactedAssets": ["proprietary LLM algorithms and training data"],
  "statement": "An external threat actor can issue strategic queries to an LLM API can harvest sufficient responses, which leads to replicating model functionality through distillation, resulting in reduced confidentiality of proprietary LLM algorithms and training data",
  "status": "threatIdentified"
}
```

Quan sát sư phạm: ngay trong ví dụ chính thức, prerequisites bắt đầu bằng "can…" nên câu ráp ra bị lặp "can … can …". Bài học: **prerequisites nên bắt đầu bằng "with/who/that/in…"**, không bằng động từ khuyết thiếu.

### 2.8. Các tính năng liên quan (chỉ những gì xác minh được trong repo)

| Tính năng | Mô tả (theo `README.md`, `docs/WEB-APP.md`, mã nguồn) |
|---|---|
| Threat statement editor | "Rendering structured threat statements (aligned to a prescriptive threat grammar)", "adaptive threat statement structure", "dynamic suggestions", "complete threat statement examples"; nút "Give me a random example" lấy ví dụ từ `threatStatementExamples.json`. |
| STRIDE tagging | Metadata key `STRIDE`; bộ lọc theo STRIDE trong danh sách threat; Insights có biểu đồ `STRIDEAllocation`. |
| Priority | Metadata key `Priority` (High/Medium/Low); Insights có `ThreatPrioritization`; có thể lọc theo priority. |
| Mitigation links | `mitigationLinks` nối mitigation với threat/assumption; bộ lọc "linkedMitigations". |
| Assumptions | Lưu assumption và liên kết với threat/mitigation. |
| Threat packs / Mitigation packs | "Threat packs to find and add bulk or selected threat statements to your current workspace (Self-hosted deployments only)"; pack đi kèm repo: "GenAI ChatBot Threat Pack". Pack được build từ file `.tc.json` + file metadata. |
| Insights dashboard | Giúp trả lời "Did we do a good enough job" – đếm trường grammar, threat chưa có mitigation, phân bổ STRIDE, priority, status. |
| Xuất bản | JSON import/export; tải Markdown, DOCX, PDF của tài liệu threat model. |
| Lưu trữ | Web app lưu 100% trong local storage của trình duyệt (không có backend). |
| Threat Composer AI (CLI & MCP Server) | Trạng thái "Experimental": phân tích mã nguồn để sinh threat model khởi đầu; tài liệu nhấn mạnh "help humans, not replace them". |

So sánh Threat Composer với các công cụ khác ở mức công cụ: xem [08 §5](08-threat-modeling-practice.md#5-threat-modeling-as-code-công-cụ-và-gamification).

---

## 3. Các cách viết threat khác

### 3.1. Microsoft Threat Modeling Tool (TMT): Title / Category / Description

TMT sinh threat **tự động** từ DFD theo template (`.tb7`). Mỗi loại threat trong template (`<ThreatType>`) có các phần tử: `Id`, `ShortTitle`, `Category` (một chữ S/T/R/I/D/E), `Description`, và `GenerationFilters` (`Include`/`Exclude` – điều kiện sinh threat theo phần tử, ví dụ "flow crosses trust boundary"). Đối chiếu file `default.tb7` ("SDL TM Knowledge Base (Core)", version 4.1.0.11) trong repo [microsoft/threat-modeling-templates](https://github.com/microsoft/threat-modeling-templates).

Ví dụ nguyên văn (có biến thay thế `{source.Name}`, `{target.Name}`, `{flow.Name}`):

| Id | ShortTitle | Category | Description (nguyên văn) |
|---|---|---|---|
| S1 | Spoofing the {source.Name} Process | S | "{source.Name} may be spoofed by an attacker and this may lead to unauthorized access to {target.Name}. Consider using a standard authentication mechanism to identify the source process." |
| I6 | Data Flow Sniffing | I | "Data flowing across {flow.Name} may be sniffed by an attacker. Depending on what type of data an attacker can read, it may be used to attack other parts of the system or simply be a disclosure of information leading to compliance violations. Consider encrypting the data flow." |
| D3 | Potential Process Crash or Stop for {target.Name} | D | "{target.Name} crashes, halts, stops or runs slowly; in all cases violating an availability metric." |

Trường của mỗi threat đã sinh (khối `ThreatMetaData` của template; Microsoft Learn mô tả cửa sổ **Threat Properties** gồm "Title, Category, Description, Interaction, and Priority"): **Title**, **Category** (`UserThreatCategory`), **Short Description** (ẩn, định nghĩa loại STRIDE), **Description** (`UserThreatDescription`), **Justification** (`StateInformation`), **Interaction** (`InteractionString`), **Priority**. **Status** có 4 giá trị: *Not Started* (mặc định), *Needs Investigation*, *Not Applicable*, *Mitigated* (Microsoft Learn, "Getting Started – Microsoft Threat Modeling Tool").

Nhận xét so với grammar Threat Composer: description của TMT là **văn bản generic** gộp cả threat, hậu quả và **gợi ý mitigation** ("Consider…") trong một đoạn; actor luôn là "an attacker", không có prerequisites riêng, không ghi tài sản. Khi dùng TMT trong đồ án, nên **viết lại** Description theo grammar 6 trường và ghi quyết định vào Justification.

### 3.2. Adam Shostack

- Sách *Threat Modeling: Designing for Security* (Wiley, 2014; ISBN 978-1-118-80999-0; theo trang sách trên shostack.org (shostack.org/books/threat-modeling-book, truy cập 24/12/2026), bản 2nd Edition *Threat Modeling: Designing for Security in an AI World* "will be available February 2, 2027"). Chương 7 trong bản trích trên shostack.org khuyên: tiêu chí kiểm được để biết đã xong là *"You have filed bugs"* và có sơ đồ được mọi người đồng ý; *"expect to have about five threats per diagram element"* khi dùng DFD + STRIDE; và *"ensure that you capture each threat as it comes up"*. Table 7-1 "Lists to Iterate Across" đưa ra câu hỏi mẫu kiểu *"What can go wrong as foo comes across this trust boundary?"*. Hàm ý: threat được ghi thành **bug/ticket** có thể theo dõi, không phải ghi chú họp.
- Bộ bài **Elevation of Privilege** (Shostack tạo khi ở Microsoft; repo [adamshostack/eop](https://github.com/adamshostack/eop); giải thích đầy đủ ở Appendix D của sách) viết mỗi lá bài như một threat statement dạng **"An attacker can [hành động] because [điều kiện/điểm yếu]"**, ví dụ nguyên văn:
  - *"An attacker can anonymously connect, because we expect authentication to be done at a higher level"* (Spoofing 4).
  - *"An attacker can replay data without detection because your code doesn't provide timestamps or sequence numbers"* (Tampering 5).
  Mệnh đề "because…" tương ứng gần đúng với prerequisites/vulnerability trong grammar AWS.
- Shostack không công bố một "grammar" chính thức tương đương Threat Composer (người viết không tìm thấy trên shostack.org – **(chưa xác minh)** nếu có trong sách bản 2027).

### 3.3. NIST SP 800-30 Rev. 1: threat source và threat event

*Guide for Conducting Risk Assessments* (NIST, 09/2012). Định nghĩa trong Appendix B (Glossary):

- **Threat Source**: *"The intent and method targeted at the intentional exploitation of a vulnerability or a situation and method that may accidentally exploit a vulnerability."* (theo CNSSI 4009).
- **Threat Event**: *"An event or situation that has the potential for causing undesirable consequences or impact."*
- **Threat Scenario**: *"A set of discrete threat events, associated with a specific threat source or multiple threat sources, partially ordered in time. Synonym for Threat Campaign."*

Các phụ lục liên quan (tên đã đối chiếu mục lục PDF):

| Phụ lục | Tên | Bảng hữu ích cho việc viết threat |
|---|---|---|
| D | Threat Sources | D-2 *Taxonomy of Threat Sources* (ADVERSARIAL: individual outsider/insider/trusted insider/privileged insider, group, organization, nation-state; ACCIDENTAL; STRUCTURAL; ENVIRONMENTAL); D-3/D-4/D-5 thang đo *Capability*, *Intent*, *Targeting* của adversary; D-6 *Range of Effects for Non-Adversarial Threat Sources*; D-7/D-8 template nhận diện threat source |
| E | Threat Events | E-2 *Representative Examples – Adversarial Threat Events* (mô tả theo TTP, ví dụ "Craft phishing attacks."); E-3 non-adversarial; E-4 *Relevance of Threat Events*; E-5 template (Identifier, Threat Event, Source of Information, Threat Source, Relevance) |
| F | Vulnerabilities and Predisposing Conditions | F-4 taxonomy predisposing conditions |
| G | Likelihood of Occurrence | G-2…G-5 thang likelihood |
| H | Impact | H-2 ví dụ adverse impact, H-3 thang impact |
| I | Risk Determination | I-5 *Template – Adversarial Risk* (cột: threat event, threat sources, capability, intent, targeting, relevance, likelihood initiation, vulnerabilities & predisposing conditions, severity, likelihood success, overall likelihood, impact, risk) |

Ánh xạ sang grammar: threat source (NIST) ≈ `threatSource` + đặc tính capability/intent/targeting; predisposing conditions/vulnerabilities ≈ `prerequisites`; threat event ≈ `threatAction`; adverse impact ≈ `threatImpact` + `impactedGoal` + `impactedAssets`. NIST cũng nói mức chi tiết của threat event có thể "highly general" (phishing) hoặc "highly specific" (tên hệ thống, vai trò) – threat statement ở mức thiết kế phần mềm nên ở mức **cụ thể**.

### 3.4. Evil user story / abuser story

Dạng Agile: **"As an attacker, I want [hành động] so that [lợi ích của kẻ tấn công]"** (tiếng Việt: "Là kẻ tấn công, tôi muốn…, để…"). Đây là quy ước cộng đồng, không có chuẩn chính thức; nền tảng abuse/misuse case và ví dụ đã có ở [02 §2.3–2.4](02-requirements-design.md#23-abuse-case-và-misuse-case). Chuyển đổi hai chiều với grammar:

| Evil story | Grammar |
|---|---|
| *As an attacker who has a valid customer account* | threat source + prerequisites |
| *I want to change `orderId` in `/api/orders/{id}`* | threat action |
| *so that I can read other customers' addresses* | threat impact |
| (thường thiếu) | impacted goal, impacted assets → **phải bổ sung** |

Evil story hợp để đưa vào backlog và viết acceptance criteria; grammar 6 trường hợp hơn cho xếp hạng rủi ro.

### 3.5. ISO/SAE 21434 – threat scenario (ngắn)

Trong TARA ô tô, đơn vị phân tích là *damage scenario* (hậu quả với các bên liên quan) và *threat scenario* (nguyên nhân làm tổn hại thuộc tính an ninh của tài sản, dẫn tới damage scenario); threat scenario thường được viết kèm thuộc tính bị tổn hại (C/I/A) và attack path. Chi tiết và nguồn: [09 §4.3](09-threat-modeling-domains.md#43-automotive-isosae-21434-tara-và-un-r155). Một threat scenario ISO/SAE 21434 có thể viết bằng grammar 6 trường, với impacted goal là thuộc tính an ninh của tài sản và impacted assets là asset của item.

### 3.6. Open Threat Model (OTM) – IriusRisk

[OTM](https://github.com/iriusrisk/OpenThreatModel) là định dạng YAML/JSON trung lập nền tảng ("platform independent way to define the threat model of any system"), phiên bản schema hiện tại **0.2.0**. Đối tượng `threats` có các trường:

| Trường | Kiểu | Bắt buộc | Ghi chú |
|---|---|---|---|
| `name` | string | **REQUIRED** | ví dụ "Attackers gain unauthorized access to the control of the environment" |
| `id` | string | **REQUIRED** | |
| `description` | richText | | "Short description of the threat" – **đây là nơi đặt threat statement** |
| `categories` | array | | ví dụ Spoofing, Tampering |
| `cwes` | array | | ví dụ CWE-79 |
| `risk` | ThreatRisk | **REQUIRED** | `likelihood` (0–100, REQUIRED), `likelihoodComment`, `impact` (0–100, REQUIRED), `impactComment` |
| `tags`, `attributes` | | | attributes là map tự do |

Threat được gắn vào component/dataflow qua `threats: - threat: <id>, state: <...>, mitigations: - mitigation: <id>, state: <...>` (ví dụ trong README: state `exposed`, mitigation state `implemented`/`required`). OTM không có trường riêng cho source/prerequisites/action; cách làm khuyến nghị: ghi câu grammar đầy đủ vào `description` và (tùy chọn) tách các trường vào `attributes` (ví dụ `threatSource`, `prerequisites`) để giữ cấu trúc khi chuyển đổi giữa công cụ.

### 3.7. So sánh nhanh

| Định dạng | Actor | Điều kiện | Hành động | Tác động/tài sản | Phân loại | Rủi ro |
|---|---|---|---|---|---|---|
| Threat Composer | `threatSource` | `prerequisites` | `threatAction` | `threatImpact`, `impactedGoal`, `impactedAssets` | metadata `STRIDE`, `tags` | `Priority` H/M/L |
| MS TMT | ngầm "an attacker" | `GenerationFilters` (điều kiện sinh) | Title/Description | trong Description | Category STRIDE | Priority, Status |
| NIST 800-30 | Threat source (D) | Vulnerabilities & predisposing conditions (F) | Threat event (E) | Impact (H) | taxonomy D-2, E-2 | Likelihood (G) × Impact (H) → Risk (I) |
| EoP card | "An attacker" | mệnh đề "because…" | "can…" | thường thiếu | suit STRIDE | – |
| Evil story | "As an attacker…" | (lồng trong actor) | "I want…" | "so that…" | – | – |
| OTM | trong `description` | trong `description` | `name`/`description` | `description` | `categories`, `cwes` | `risk.likelihood`, `risk.impact` |

---

## 4. Tiêu chí chất lượng và checklist chấm điểm

### 4.1. Bảy tiêu chí

Các tiêu chí dưới đây do người viết tổng hợp từ grammar Threat Composer (§2), gợi ý tự động của công cụ (§2.3) và các định nghĩa NIST (§3.3).

| # | Tiêu chí | Câu hỏi kiểm tra | Ví dụ đạt |
|---|---|---|---|
| Q1 | **Actor cụ thể, có năng lực** | Ai? Ở đâu (Internet, nội bộ, cùng thiết bị, chuỗi cung ứng)? Kỹ năng/tài nguyên (script kiddie, nhóm có botnet, nation-state)? | "kẻ tấn công trên Internet có danh sách credential bị lộ và botnet proxy" |
| Q2 | **Prerequisites rõ ràng** | Cần quyền, vị trí mạng, kiến thức, cấu hình nào? | "đã đăng nhập bằng tài khoản khách hàng hợp lệ" |
| Q3 | **Hành động kiểm thử được** | Có viết được một test (hoặc một bước pentest) tái hiện hành động không? Có tên endpoint/thành phần/data flow? | "gửi `PATCH /api/users/me` với trường `role=admin`" |
| Q4 | **Tác động lên tài sản và mục tiêu** | Hậu quả trực tiếp là gì? Tài sản nào? C/I/A (hoặc privacy, safety, tài chính) nào bị giảm? | "…làm giảm tính toàn vẹn của dữ liệu phân quyền" |
| Q5 | **Không lẫn với vulnerability hay mitigation** | Câu có đang mô tả *điểm yếu* ("không validate input") hoặc *control thiếu* ("thiếu MFA") thay vì hành động của actor không? | Điểm yếu đưa vào prerequisites hoặc ghi chú, không làm chủ ngữ |
| Q6 | **Một threat = một hành động** | Câu có chữ "và/hoặc" nối hai hành động khác nhau, hai actor hoặc hai bộ prerequisites không? Nếu có thì tách. | Tách "đọc **và** xóa đơn hàng" thành 2 threat (I và T) |
| Q7 | **Ánh xạ phân loại** | Đã gắn STRIDE và ít nhất một ID CWE/CAPEC/ATT&CK/ATLAS phù hợp? | `STRIDE: I; CWE-639; CAPEC-122` |

Lưu ý về Q7: STRIDE phân loại **tác động lên thuộc tính bảo mật**; CAPEC/ATT&CK/ATLAS mô tả **cách tấn công**; CWE mô tả **điểm yếu** bị khai thác. Gắn cả ba loại giúp liên kết sang thư viện mitigation (CAPEC có mục "Mitigations", ATT&CK có "Mitigations" dạng M1xxx, ví dụ M1036). Chi tiết STRIDE: [11](11-stride-attack-trees.md); CAPEC/ATT&CK: [02 §4.10](02-requirements-design.md#410-capec-và-mitre-attck-trong-threat-modeling).

### 4.2. Checklist chấm điểm (rubric 0–2, tổng 16)

Dùng khi review chéo trong workshop hoặc chấm bài tập.

| Tiêu chí | 0 điểm | 1 điểm | 2 điểm |
|---|---|---|---|
| Threat source | Không có / "hacker" | Có loại actor ("người dùng ngoài") | Loại + vị trí + năng lực |
| Prerequisites | Không có | Chung chung ("có quyền truy cập") | Cụ thể, kiểm chứng được |
| Threat action | Danh từ/tên lỗ hổng ("SQLi") | Động từ nhưng chưa có điểm vào | Động từ + thành phần/endpoint/data flow |
| Threat impact | Không có | Mơ hồ ("gây thiệt hại") | Hậu quả trực tiếp, đo được |
| Impacted goal | Không có | Có nhưng sai (ví dụ DoS ghi "confidentiality") | Đúng, khớp với STRIDE |
| Impacted assets | Không có | "dữ liệu" | Tài sản cụ thể trong DFD/danh mục tài sản |
| Tính nguyên tử (Q5+Q6) | Lẫn mitigation/vulnerability hoặc ≥3 hành động | 2 hành động / lẫn nhẹ | Một hành động, thuần threat |
| Ánh xạ (Q7) | Không | Chỉ STRIDE | STRIDE + ≥1 ID CWE/CAPEC/ATT&CK/ATLAS đúng |

Ngưỡng gợi ý: ≥13 đạt; 9–12 cần sửa; ≤8 viết lại.

---

## 5. Anti-pattern: 12 cặp KÉM → TỐT

Các câu "TỐT" viết theo mẫu tiếng Việt ở §2.6 (6 trường: **source** – *prerequisites* – hành động – tác động – goal – assets).

| # | KÉM | Vấn đề | TỐT |
|---|---|---|---|
| 1 | "SQL injection." | Tên lớp lỗ hổng, không actor, không điểm vào | Một người dùng Internet chưa đăng nhập, có thể gửi dữ liệu vào tham số `q` của `GET /api/search`, có thể chèn câu lệnh SQL vào truy vấn tìm kiếm, dẫn đến đọc toàn bộ bảng `customers`, làm suy giảm tính bí mật của dữ liệu cá nhân khách hàng. *(STRIDE I; CWE-89; CAPEC-66)* |
| 2 | "Dữ liệu bị lộ." | Chỉ có hậu quả, không actor, không hành động | Một nhân viên CSKH đã đăng nhập công cụ hỗ trợ nội bộ, có quyền xem hồ sơ khách hàng, có thể xuất (export) hàng loạt hồ sơ ra CSV không giới hạn số dòng, dẫn đến sao chép dữ liệu ra ngoài tổ chức, làm suy giảm tính bí mật của dữ liệu cá nhân khách hàng. *(I; CWE-200)* |
| 3 | "Thiếu MFA." | Mô tả mitigation vắng mặt, không phải threat | Một kẻ tấn công trên Internet, có danh sách email/mật khẩu bị lộ từ dịch vụ khác, có thể thử đăng nhập tự động hàng loạt vào `POST /login`, dẫn đến chiếm các tài khoản dùng lại mật khẩu, làm suy giảm tính toàn vẹn và bí mật của tài khoản khách hàng và phương thức thanh toán đã lưu. *(S; CWE-307; CAPEC-600; T1110.004)* – MFA là **mitigation** của threat này. |
| 4 | "APT tấn công công ty." | Actor quá rộng, không hành động | Một nhóm tấn công được nhà nước hậu thuẫn, đã chiếm được máy trạm của một kỹ sư DevOps qua spear phishing, có thể dùng session đã đăng nhập của kỹ sư để đẩy commit độc vào nhánh `main` của repo hạ tầng, dẫn đến triển khai backdoor lên môi trường production, làm suy giảm tính toàn vẹn của hạ tầng production. *(T/E; T1195.002)* |
| 5 | "Hacker có thể làm DoS hệ thống." | Không điểm vào, không cơ chế | Một người dùng ẩn danh trên Internet, không cần đăng nhập, có thể gửi truy vấn GraphQL lồng nhau 20 cấp tới `/graphql`, dẫn đến API server dùng 100% CPU và không phục vụ người dùng khác, làm suy giảm tính sẵn sàng của API đặt hàng. *(D; CWE-770; CAPEC-130)* |
| 6 | "Không validate input ở form upload." | Đây là vulnerability | Một khách hàng đã đăng nhập, có quyền tải ảnh đại diện, có thể tải lên tệp SVG chứa JavaScript, dẫn đến script chạy trong trình duyệt người xem hồ sơ, làm suy giảm tính toàn vẹn của phiên người dùng khác. *(T/E; CWE-79; CAPEC-592)* |
| 7 | "Kẻ tấn công đọc và sửa và xóa đơn hàng." | 3 hành động trong 1 threat | Tách 3 threat: (a) …có thể **đọc** đơn của người khác qua `GET /orders/{id}` (I); (b) …có thể **sửa** địa chỉ giao hàng qua `PATCH /orders/{id}` (T); (c) …có thể **hủy** đơn qua `DELETE /orders/{id}` (T/D). Mỗi threat có test riêng. |
| 8 | "Insider có thể gây hại." | Không hành động, không tài sản | Một quản trị viên cơ sở dữ liệu, có quyền ghi trực tiếp vào DB production, có thể sửa số dư ví điện tử của một tài khoản mà không qua ứng dụng, dẫn đến giao dịch không có dấu vết nghiệp vụ, làm suy giảm tính toàn vẹn và khả năng truy vết của sổ cái ví. *(T/R; CWE-284)* |
| 9 | "Lộ secret." | Không nói secret nào, ai lấy, dùng làm gì | Một người bất kỳ đọc được log build công khai của repo mã nguồn mở, có thể lấy token deploy bị in ra log khi bước `deploy` chạy ở chế độ debug, dẫn đến đẩy phiên bản giả lên registry, làm suy giảm tính toàn vẹn của gói phần mềm phát hành. *(I→T; CWE-532; T1552)* |
| 10 | "Prompt injection." | Tên kỹ thuật | Một kẻ tấn công bên ngoài, có thể gửi email tới hộp thư mà trợ lý AI được phép đọc, có thể nhúng chỉ dẫn ẩn trong email khiến agent gọi tool `send_email` gửi các email gần nhất ra địa chỉ bên ngoài, dẫn đến rò rỉ thư nội bộ, làm suy giảm tính bí mật của hộp thư người dùng. *(I/E; CWE-1427; AML.T0051.001, AML.T0086)* |
| 11 | "Bypass authentication bằng JWT." | Không nói cách, không điều kiện | Một người dùng đã có một JWT hợp lệ của chính mình, có thể đổi header `alg` thành `none` và sửa claim `sub` thành ID của quản trị viên, dẫn đến API chấp nhận token như của quản trị viên, làm suy giảm tính toàn vẹn của cơ chế phân quyền và dữ liệu quản trị. *(S/E; CWE-347; CAPEC-196)* |
| 12 | "Rủi ro cao do dùng thư viện cũ." | Là risk/vulnerability chung chung | Một kẻ tấn công trên Internet, biết ứng dụng dùng phiên bản Log4j 2.14 (lỗ hổng CVE-2021-44228), có thể gửi chuỗi `${jndi:ldap://…}` trong header `User-Agent`, dẫn đến thực thi mã từ xa trên server ứng dụng, làm suy giảm tính bí mật, toàn vẹn và sẵn sàng của server và dữ liệu trên đó. *(E; CWE-917; T1190)* |

Ghi chú: CWE-917 là "Improper Neutralization of Special Elements used in an Expression Language Statement ('Expression Language Injection')" ; theo NVD (API 2.0, truy vấn 24/12/2026), CVE-2021-44228 được NVD (nvd@nist.gov) gắn CWE-917, còn CNA Apache (security@apache.org) gắn CWE-20, CWE-400 và CWE-502. Câu #12 cố ý dẫn CVE trong prerequisites: CVE là **vulnerability**, còn threat là hành động khai thác nó.

---

## 6. Từ threat statement đến mitigation, requirement, test và risk entry

### 6.1. Chuỗi biến đổi

| Bước | Lấy từ trường nào của threat statement | Đầu ra |
|---|---|---|
| Mitigation | **prerequisites** (loại bỏ điều kiện), **threat action** (chặn hành động), **threat impact** (giới hạn thiệt hại) | Quyết định thiết kế/control; liên kết `mitigationLinks` trong Threat Composer |
| Security requirement | Mitigation → câu "Verify that…" | ASVS ID nếu có requirement tương ứng; nếu không, viết **yêu cầu dẫn xuất** (derived requirement) có ID nội bộ |
| Test case | **threat action** (đầu vào tấn công) + **threat impact** (điều không được xảy ra) | Given/When/Then hoặc abuse test tự động |
| Risk entry | **threat source** + **prerequisites** → likelihood; **impact/goal/assets** → impact | Dòng trong risk register: likelihood, impact, mức rủi ro, owner, quyết định (Mitigate/Accept/Transfer/Avoid), hạn xử lý |

Mẹo: mỗi mitigation nên tấn công vào **ít nhất một** trong ba trường "inputs for mitigation" (source, prerequisites, action). Nếu mitigation chỉ giảm impact (ví dụ "mã hóa backup") thì ghi rõ là giảm thiểu hậu quả. Phương pháp chấm likelihood/impact và các thang đo: xem [08 §3](08-threat-modeling-practice.md#3-đánh-giá-và-ưu-tiên-rủi-ro-của-threat). Ở đây dùng thang 3 mức (1 Thấp – 2 Trung bình – 3 Cao), Risk = L × I (1–2 Low, 3–4 Medium, 6–9 High).

### 6.2. Năm threat của ví dụ (hệ thống ShopX, xem [02 §5](02-requirements-design.md#5-ví-dụ-threat-model-hoàn-chỉnh-web-app-có-đăng-nhập-và-thanh-toán))

- **TS-01** Một người dùng Internet chưa đăng nhập, có thể gửi dữ liệu vào tham số `q` của `GET /api/search`, có thể chèn câu lệnh SQL vào truy vấn tìm kiếm sản phẩm, dẫn đến đọc bảng `customers`, làm suy giảm tính bí mật của dữ liệu cá nhân khách hàng. *(I; CWE-89; CAPEC-66; T1190)*
- **TS-02** Một khách hàng đã đăng nhập, biết hoặc đoán được mã đơn hàng của khách hàng khác, có thể gọi `GET /api/orders/{orderId}` với mã đó, dẫn đến xem tên, địa chỉ, lịch sử mua hàng của người khác, làm suy giảm tính bí mật của dữ liệu đơn hàng. *(I; CWE-639; CAPEC-122)*
- **TS-03** Một kẻ tấn công trên Internet, có danh sách credential bị lộ và mạng proxy xoay vòng IP, có thể thử đăng nhập tự động hàng loạt vào `POST /api/login`, dẫn đến chiếm tài khoản dùng lại mật khẩu, làm suy giảm tính toàn vẹn của tài khoản khách hàng và thẻ đã lưu. *(S; CWE-307; CAPEC-600; T1110.004)*
- **TS-04** Một người dùng có JWT hợp lệ của chính mình, có thể sửa header `alg` (thành `none` hoặc đổi RS256→HS256) và claim `role`, dẫn đến API chấp nhận token giả với quyền admin, làm suy giảm tính toàn vẹn của cơ chế phân quyền. *(S/E; CWE-347; CAPEC-196)*
- **TS-05** Một merchant đã đăng ký, có quyền cấu hình URL webhook, có thể đặt URL webhook trỏ tới `http://169.254.169.254/latest/meta-data/iam/security-credentials/`, dẫn đến server ShopX gửi request tới metadata service và trả nội dung trong log giao hàng webhook, làm suy giảm tính bí mật của credential IAM của workload. *(I/E; CWE-918; CAPEC-664; T1552.005)*

### 6.3. Bảng truy vết (traceability)

ASVS ID theo ASVS 5.0.0 (đối chiếu file CSV chính thức `OWASP_Application_Security_Verification_Standard_5.0.0_en.csv` trong repo OWASP/ASVS; L = level).

| Threat | Mitigation | Security requirement (ASVS 5.0.0) | Test case | Risk entry (L × I, trước → sau) |
|---|---|---|---|---|
| TS-01 | Dùng parameterized query/ORM cho mọi truy vấn; tài khoản DB của service search chỉ có quyền đọc bảng `products` | **V1.2.4** (L1) parameterized queries chống SQL/NoSQL injection; yêu cầu dẫn xuất SR-DB-01: least privilege tài khoản DB theo service | **Given** endpoint `/api/search`; **When** gửi `q=' UNION SELECT email,phone FROM customers--`; **Then** HTTP 200 với kết quả rỗng hoặc 400, không có trường `email` trong phản hồi; SAST rule cấm nối chuỗi SQL | L3 × I3 = **9 High** → L1 × I3 = 3 Medium (impact giữ nguyên vì tài sản không đổi); owner: Tech lead Search; Mitigate |
| TS-02 | Kiểm tra `order.ownerId == currentUser.id` ở service layer; trả 404 cho đơn không thuộc người dùng | **V8.2.2** (L1) data-specific access chống IDOR/BOLA; **V8.3.1** (L1) authorization ở trusted service layer | **Given** user A có đơn `o-A`, user B có đơn `o-B`; **When** A gọi `GET /api/orders/o-B`; **Then** 404 và log sự kiện từ chối truy cập; test tự động chạy cho mọi endpoint có `{orderId}` | L3 × I2 = **6 High** → L1 × I2 = 2 Low; owner: Tech lead Orders |
| TS-03 | Rate limit theo tài khoản + IP + fingerprint, CAPTCHA thích ứng, kiểm tra mật khẩu bị lộ khi đăng ký/đổi, hỗ trợ MFA/passkey; log đăng nhập | **V6.1.1** (L1) tài liệu hóa anti-automation; **V6.3.1** (L1) control chống credential stuffing/brute force; **V6.2.12** (L2) kiểm tra breached passwords; **V16.3.1** (L2) log mọi thao tác xác thực | **Given** 1.000 cặp credential, 100 IP; **When** script gửi đăng nhập trong 5 phút; **Then** từ lần thứ N trên một tài khoản bị challenge/khóa mềm, tỷ lệ request thành công qua challenge = 0 với bot, mọi lần thử có log `auth.failure` | L3 × I3 = **9 High** → L2 × I2 = 4 Medium (rủi ro còn lại được Product Owner chấp nhận, kèm theo dõi chỉ số ATO) |
| TS-04 | Allowlist thuật toán (chỉ ES256), khóa xác thực cấu hình sẵn, bỏ qua `jku`/`x5u`; kiểm tra `exp`/`nbf` | **V9.1.1** (L1) xác thực chữ ký/MAC trước khi tin nội dung; **V9.1.2** (L1) allowlist thuật toán, không gồm `None`; **V9.1.3** (L1) key từ nguồn tin cậy cấu hình sẵn | **Given** JWT hợp lệ của user thường; **When** gửi token với `alg=none` / ký HS256 bằng public key / `role=admin`; **Then** 401 cho cả ba biến thể; unit test thư viện xác thực token | L2 × I3 = **6 High** → L1 × I3 = 3 Medium |
| TS-05 | Allowlist scheme `https` + chặn dải IP nội bộ/link-local sau khi resolve DNS; gửi webhook qua egress proxy; dùng IMDSv2; không trả body phản hồi vào log hiển thị cho merchant | **V1.3.6** (L2) chống SSRF bằng allowlist protocol/domain/path/port; yêu cầu dẫn xuất SR-NET-03: egress proxy cho mọi outbound từ webhook worker | **Given** merchant đăng nhập; **When** đặt URL `http://169.254.169.254/...`, `http://[::ffff:169.254.169.254]/`, và domain DNS-rebinding; **Then** lưu cấu hình bị từ chối hoặc worker không kết nối, không có nội dung metadata trong log | L2 × I3 = **6 High** → L1 × I3 = 3 Medium; owner: Platform team |

Dạng Gherkin mẫu cho TS-02 (dùng trong BDD/abuse test):

```gherkin
Feature: Object-level authorization cho đơn hàng (TS-02, ASVS V8.2.2)
  Scenario: Khách hàng không xem được đơn của người khác
    Given khách hàng "alice" đã đăng nhập
    And tồn tại đơn hàng "o-B" thuộc khách hàng "bob"
    When "alice" gửi GET /api/orders/o-B
    Then mã phản hồi là 404
    And phản hồi không chứa trường "shippingAddress"
    And audit log có sự kiện "authz.denied" với orderId "o-B"
```

Dòng risk register (YAML) cho TS-05:

```yaml
risk_id: R-TS-05
threat_ref: TS-05
statement: "Một merchant đã đăng ký, có quyền cấu hình URL webhook, có thể ... (xem §6.2)"
stride: [I, E]
mappings: { cwe: [CWE-918], capec: [CAPEC-664], attack: [T1552.005] }
likelihood: { before: 2, after: 1, rationale: "merchant tự đăng ký được; payload SSRF phổ biến" }
impact: { before: 3, after: 3, rationale: "credential IAM cho phép đọc S3 chứa dữ liệu đơn hàng" }
risk_level: { before: High, after: Medium }
treatment: Mitigate
mitigations: [M-SSRF-ALLOWLIST, M-EGRESS-PROXY, M-IMDSV2]
requirements: [ASVS-v5.0.0-1.3.6, SR-NET-03]
tests: [ABUSE-TS05-01, ABUSE-TS05-02]
owner: platform-team
due: 2027-01-31
status: open
```

---

## 7. Thư viện threat statement mẫu theo domain

Quy ước: mỗi statement theo mẫu §2.6; cột "Ánh xạ" chỉ ghi ID đã đối chiếu với cwe.mitre.org (CWE REST API), capec.mitre.org, attack.mitre.org và dữ liệu ATLAS `ATLAS-2026.12.yaml` (repo mitre-atlas/atlas-data). Ánh xạ là **gần đúng nhất** theo đánh giá của người viết; một threat có thể map tới nhiều ID. Danh mục threat theo domain và ngữ cảnh: [09](09-threat-modeling-domains.md).

Lưu ý ATT&CK for ICS: trên attack.mitre.org hiện tại, các ID ICS cũ dạng `T08xx` được chuyển hướng sang ID mới (ví dụ `T0812` → **T1694.001** "Insecure Credentials: Default Credentials"; `T0857` → **T1693.001** "Modify Firmware: System Firmware"), đã kiểm tra bằng redirect trên attack.mitre.org và bằng quan hệ `revoked-by` trong `ics-attack.json` (ATT&CK v20.2, repo mitre-attack/attack-stix-data) ngày 24/12/2026. Theo STIX, các kỹ thuật mới và quan hệ thu hồi được tạo ngày 20/04/2026; tên phiên bản ATT&CK phát hành thay đổi này **(chưa xác minh)**.

### 7.1. Web application (6)

| ID | Threat statement | STRIDE | Ánh xạ |
|---|---|---|---|
| WEB-01 | Một người dùng Internet chưa đăng nhập, gửi được dữ liệu vào tham số tìm kiếm, có thể chèn câu lệnh SQL vào truy vấn `GET /search`, dẫn đến đọc bảng khách hàng, làm suy giảm tính bí mật của dữ liệu cá nhân khách hàng. | I | CWE-89; CAPEC-66; T1190 |
| WEB-02 | Một khách hàng đã đăng nhập, có quyền viết đánh giá sản phẩm, có thể lưu đoạn script trong nội dung đánh giá, dẫn đến script chạy trong trình duyệt người xem và gửi request thay họ, làm suy giảm tính toàn vẹn của phiên và tài khoản người dùng khác. | T/E | CWE-79; CAPEC-592; T1185 |
| WEB-03 | Một khách hàng đã đăng nhập, biết mã đơn hàng khác, có thể gọi `GET /orders/{id}` với mã đó, dẫn đến xem thông tin giao hàng của người khác, làm suy giảm tính bí mật của dữ liệu đơn hàng. | I | CWE-639; CAPEC-122 |
| WEB-04 | Một kẻ tấn công điều khiển một website bên ngoài, khi nạn nhân đang đăng nhập ShopX mở trang đó, có thể khiến trình duyệt nạn nhân gửi `POST /account/email` đổi email, dẫn đến chiếm tài khoản qua luồng quên mật khẩu, làm suy giảm tính toàn vẹn của tài khoản khách hàng. | T/E | CWE-352; CAPEC-62 |
| WEB-05 | Một kẻ tấn công có danh sách credential bị lộ và botnet, có thể thử đăng nhập tự động hàng loạt, dẫn đến chiếm tài khoản dùng lại mật khẩu, làm suy giảm tính toàn vẹn của tài khoản khách hàng. | S | CWE-307; CAPEC-600; T1110.004 |
| WEB-06 | Một khách hàng đã đăng nhập, dùng proxy chặn bắt request, có thể sửa trường `price` ẩn trong request checkout, dẫn đến thanh toán đơn hàng với giá thấp hơn giá niêm yết, làm suy giảm tính toàn vẹn của dữ liệu đơn hàng và doanh thu. | T | CWE-602; CAPEC-162 |

### 7.2. API (5)

| ID | Threat statement | STRIDE | Ánh xạ |
|---|---|---|---|
| API-01 | Một người dùng đã đăng nhập, có quyền sửa hồ sơ của mình, có thể thêm trường `"role": "admin"` vào body `PATCH /api/users/me`, dẫn đến tài khoản được nâng quyền quản trị, làm suy giảm tính toàn vẹn của dữ liệu phân quyền. | E | CWE-915 |
| API-02 | Một người dùng có JWT hợp lệ của chính mình, có thể sửa header `alg` thành `none` và claim `sub`, dẫn đến API chấp nhận token như của người khác, làm suy giảm tính toàn vẹn của cơ chế xác thực. | S/E | CWE-347; CAPEC-196 |
| API-03 | Một người dùng ẩn danh, không cần đăng nhập, có thể gửi truy vấn GraphQL lồng nhiều cấp tới `/graphql`, dẫn đến server cạn CPU/bộ nhớ, làm suy giảm tính sẵn sàng của API. | D | CWE-770; CAPEC-130 |
| API-04 | Một khách hàng doanh nghiệp đã đăng ký, có quyền khai báo URL webhook, có thể trỏ URL tới địa chỉ metadata của cloud, dẫn đến server gửi request nội bộ và lộ credential tạm thời, làm suy giảm tính bí mật của credential workload. | I/E | CWE-918; CAPEC-664; T1552.005 |
| API-05 | Một người dùng đã đăng nhập, gọi được `GET /api/users/{id}` của bạn bè, có thể đọc các trường mà UI không hiển thị (email, số điện thoại, ngày sinh) trong JSON trả về, dẫn đến thu thập dữ liệu cá nhân hàng loạt, làm suy giảm tính bí mật của hồ sơ người dùng. | I | CWE-213 |

### 7.3. Mobile (4)

| ID | Threat statement | STRIDE | Ánh xạ |
|---|---|---|---|
| MOB-01 | Một kẻ tấn công tải được file APK từ cửa hàng ứng dụng, có công cụ dịch ngược, có thể trích API key của dịch vụ bản đồ/thanh toán được nhúng cứng trong mã, dẫn đến gọi API trả phí dưới danh nghĩa công ty, làm suy giảm tính bí mật của secret và ngân sách dịch vụ. | I | CWE-798; CAPEC-191 |
| MOB-02 | Một ứng dụng độc hại cài trên cùng thiết bị, đăng ký cùng custom URL scheme với app, có thể nhận redirect OAuth chứa authorization code, dẫn đến đổi code lấy token của người dùng, làm suy giảm tính bí mật và toàn vẹn của tài khoản người dùng. | S/I | CWE-939; ATT&CK Mobile T1635.001 |
| MOB-03 | Một kẻ tấn công trên cùng mạng Wi-Fi công cộng, ở vị trí man-in-the-middle, có thể trình chứng chỉ tự ký khi app không kiểm tra chứng chỉ, dẫn đến đọc và sửa lưu lượng API, làm suy giảm tính bí mật và toàn vẹn của dữ liệu truyền. | I/T | CWE-295; CAPEC-94; ATT&CK Mobile T1638 |
| MOB-04 | Một kẻ tấn công có quyền truy cập vật lý vào điện thoại đã root (hoặc bản backup không mã hóa), có thể đọc refresh token lưu dạng rõ trong SharedPreferences, dẫn đến đăng nhập tài khoản nạn nhân từ thiết bị khác, làm suy giảm tính bí mật của phiên người dùng. | I/S | CWE-312, CWE-922 |

### 7.4. Cloud / Kubernetes (5)

| ID | Threat statement | STRIDE | Ánh xạ |
|---|---|---|---|
| K8S-01 | Một kẻ tấn công đã có RCE trong một pod ứng dụng, có thể đọc service account token được mount tự động và gọi Kubernetes API, dẫn đến liệt kê và đọc Secret trong namespace, làm suy giảm tính bí mật của secret cluster. | E/I | CWE-269; T1552.007 |
| K8S-02 | Một người bất kỳ trên Internet, biết tên bucket (đoán từ tên công ty), có thể liệt kê và tải object từ bucket bị cấu hình public, dẫn đến tải về bản sao lưu dữ liệu khách hàng, làm suy giảm tính bí mật của backup. | I | CWE-732; T1530 |
| K8S-03 | Một kẻ tấn công đã kiểm soát một container chạy `privileged: true` với hostPath `/`, có thể thoát ra node bằng cách ghi vào filesystem của host, dẫn đến chiếm quyền root trên node và mọi pod trên đó, làm suy giảm tính toàn vẹn của node worker. | E | CWE-250; T1611 |
| K8S-04 | Một kẻ tấn công có access key dài hạn bị lộ trên repo công khai, có thể đăng nhập cloud bằng key đó và tạo hàng loạt máy GPU, dẫn đến đào tiền mã hóa trên tài khoản công ty, làm suy giảm tính sẵn sàng của ngân sách cloud. | S/D | CWE-798; T1078.004; T1496 |
| K8S-05 | Một lập trình viên nội bộ có RoleBinding `edit` ở namespace production, có thể triển khai pod dùng image từ registry không tin cậy, dẫn đến mã không qua kiểm duyệt chạy trong production, làm suy giảm tính toàn vẹn của workload production. | T/E | CWE-269; T1610 |

### 7.5. CI/CD và software supply chain (5)

| ID | Threat statement | STRIDE | Ánh xạ |
|---|---|---|---|
| SC-01 | Một người đóng góp bên ngoài, mở được pull request từ fork, có thể sửa script build được workflow `pull_request_target` chạy với secrets của repo, dẫn đến đọc token publish, làm suy giảm tính bí mật của secret CI. | E/I | CWE-829; T1195.002 |
| SC-02 | Một kẻ tấn công biết tên package nội bộ (lộ qua file lock công khai), có thể đăng package cùng tên với version cao hơn lên registry công khai, dẫn đến build server tải package độc thay vì package nội bộ, làm suy giảm tính toàn vẹn của artifact build. | T | CWE-427; CAPEC-538; T1195.001 |
| SC-03 | Một kẻ tấn công đã giành được quyền maintainer của một thư viện mã nguồn mở (qua social engineering nhiều năm), có thể phát hành bản cập nhật chứa backdoor ẩn trong test file, dẫn đến backdoor được build vào sản phẩm phụ thuộc, làm suy giảm tính toàn vẹn của chuỗi cung ứng phần mềm. | T/E | CWE-506; T1195.001 |
| SC-04 | Một kẻ tấn công có quyền ghi vào artifact registry (do token CI bị lộ), có thể thay image đã build bằng image độc cùng tag, dẫn đến môi trường deploy kéo image không do pipeline tạo ra, làm suy giảm tính toàn vẹn của bản phát hành. | T | CWE-494; T1195.002 |
| SC-05 | Một người bất kỳ xem được log build công khai, có thể đọc secret bị in ra log khi bước deploy bật chế độ debug, dẫn đến dùng secret để truy cập hạ tầng, làm suy giảm tính bí mật của credential deploy. | I | CWE-532; T1552 |

### 7.6. LLM agent / RAG (6)

| ID | Threat statement | STRIDE | Ánh xạ |
|---|---|---|---|
| LLM-01 | Một kẻ tấn công bên ngoài, gửi được tài liệu vào kho tri thức mà chatbot RAG truy xuất, có thể nhúng chỉ dẫn ẩn yêu cầu mô hình chèn ảnh markdown có URL chứa dữ liệu hội thoại, dẫn đến client tự tải ảnh và gửi dữ liệu ra máy chủ kẻ tấn công, làm suy giảm tính bí mật của hội thoại người dùng. | I | CWE-1427; AML.T0051.001; AML.T0077 |
| LLM-02 | Một người dùng đã đăng nhập chatbot hỗ trợ, có thể gửi prompt jailbreak khiến agent gọi tool `refund_order` cho đơn không thuộc mình, dẫn đến hoàn tiền trái phép, làm suy giảm tính toàn vẹn của giao dịch tài chính. | E/T | CWE-1427; AML.T0051.000; AML.T0054; AML.T0053 |
| LLM-03 | Một kẻ tấn công có quyền sửa trang wiki nội bộ được đồng bộ vào vector DB, có thể chèn đoạn nội dung sai về quy trình thanh toán được tối ưu để luôn được truy xuất, dẫn đến trợ lý AI hướng dẫn nhân viên chuyển tiền sai tài khoản, làm suy giảm tính toàn vẹn của câu trả lời và quy trình tài chính. | T | AML.T0070 |
| LLM-04 | Một người dùng ẩn danh của chatbot công khai, có thể yêu cầu mô hình lặp lại "các chỉ dẫn phía trên", dẫn đến lộ system prompt chứa quy tắc nghiệp vụ và tên tool nội bộ, làm suy giảm tính bí mật của cấu hình agent. | I | AML.T0069.002 |
| LLM-05 | Một người dùng thuộc tenant A trên nền tảng RAG đa tenant, khi bộ lọc tenant không áp dụng ở tầng truy xuất vector, có thể đặt câu hỏi khớp ngữ nghĩa với tài liệu của tenant B, dẫn đến nhận đoạn trích tài liệu của tenant khác, làm suy giảm tính bí mật của dữ liệu tenant B. | I | CWE-639; AML.T0085.000 |
| LLM-06 | Một người dùng có tài khoản miễn phí, có thể gửi tác vụ khiến agent lặp vô hạn gọi tool và mô hình lớn, dẫn đến chi phí inference tăng đột biến, làm suy giảm tính sẵn sàng của ngân sách và hạn mức dịch vụ. | D | CWE-770; AML.T0034.002 |

### 7.7. IoT (5)

| ID | Threat statement | STRIDE | Ánh xạ |
|---|---|---|---|
| IOT-01 | Một kẻ tấn công quét Internet tìm thiết bị, có thể đăng nhập telnet bằng mật khẩu mặc định của nhà sản xuất, dẫn đến cài mã độc botnet lên camera, làm suy giảm tính toàn vẹn và sẵn sàng của thiết bị. | S/E | CWE-1392; T1078.001; ICS T1694.001 |
| IOT-02 | Một kẻ tấn công ở vị trí MITM giữa thiết bị và máy chủ cập nhật, có thể thay gói firmware khi thiết bị không kiểm tra chữ ký, dẫn đến thiết bị chạy firmware độc, làm suy giảm tính toàn vẹn của firmware. | T/E | CWE-494, CWE-347; CAPEC-186; ICS T1693.001 |
| IOT-03 | Một kẻ tấn công có thiết bị trong tay và que đo, có thể kết nối cổng UART/JTAG còn mở trên bo mạch, dẫn đến lấy shell root và đọc khóa thiết bị, làm suy giảm tính bí mật của khóa định danh thiết bị. | I/E | CWE-1191 |
| IOT-04 | Một kẻ tấn công kết nối được tới broker MQTT (cổng 1883 mở ra Internet), có thể publish lệnh vào topic điều khiển khi broker không yêu cầu xác thực, dẫn đến bật/tắt thiết bị của khách hàng, làm suy giảm tính toàn vẹn của lệnh điều khiển và an toàn (safety) người dùng. | S/T | CWE-306 |
| IOT-05 | Một kẻ tấn công ở gần khóa cửa thông minh, có thiết bị thu BLE, có thể ghi lại gói lệnh "mở khóa" hợp lệ và phát lại sau đó, dẫn đến mở cửa khi chủ nhà vắng mặt, làm suy giảm tính toàn vẹn của kiểm soát ra vào và an toàn vật lý. | S | CWE-294; CAPEC-60 |

Tổng: **36 statement**.

---

## 8. Template và hướng dẫn workshop

### 8.1. Template bảng Markdown

```markdown
| ID | Threat source | Prerequisites | Threat action | Threat impact | Impacted goal | Impacted assets | STRIDE | CWE/CAPEC/ATT&CK/ATLAS | Priority | Mitigation IDs | Requirement IDs | Test IDs | Status |
|----|---------------|---------------|---------------|---------------|---------------|-----------------|--------|------------------------|----------|----------------|-----------------|----------|--------|
| TS-01 | người dùng Internet chưa đăng nhập | gửi được dữ liệu vào tham số `q` của `GET /api/search` | chèn câu lệnh SQL vào truy vấn tìm kiếm | đọc bảng `customers` | confidentiality | dữ liệu cá nhân khách hàng | I | CWE-89; CAPEC-66; T1190 | High | M-01 | V1.2.4 | AT-01 | identified |
```

Câu ghép: `Một [source] [prerequisites] có thể [action], dẫn đến [impact], làm suy giảm [goal] của [assets].`

### 8.2. Template YAML (dễ review trong Git)

```yaml
# threats/TS-01.yaml
id: TS-01
threat_source: "người dùng Internet chưa đăng nhập"
prerequisites: "gửi được dữ liệu vào tham số q của GET /api/search"
threat_action: "chèn câu lệnh SQL vào truy vấn tìm kiếm"
threat_impact: "đọc bảng customers"
impacted_goal: [confidentiality]
impacted_assets: ["dữ liệu cá nhân khách hàng"]
stride: [I]
mappings: { cwe: [CWE-89], capec: [CAPEC-66], attack: [T1190], atlas: [] }
dfd_elements: [DF3, P4, DS1]       # liên kết DFD (xem 08 §1.4)
priority: High                     # High | Medium | Low
mitigations: [M-01]
requirements: [ASVS-v5.0.0-1.2.4]
tests: [AT-01]
status: identified                 # identified | resolved | not-useful
assumptions: ["WAF không được coi là control chính"]
```

### 8.3. Template JSON tương thích Threat Composer

Có thể nhập vào Threat Composer (import JSON) nếu đặt trong workspace có `"schema": 1`. `id` phải là UUID (≤36 ký tự); key tùy biến phải có tiền tố `custom:`.

```json
{
  "schema": 1,
  "threats": [
    {
      "id": "6f1d2c3a-1111-4a5b-9c8d-000000000001",
      "numericId": 1,
      "threatSource": "unauthenticated internet user",
      "prerequisites": "who can send input to the q parameter of GET /api/search",
      "threatAction": "inject SQL into the product search query",
      "threatImpact": "reading the customers table",
      "impactedGoal": ["confidentiality"],
      "impactedAssets": ["customer PII"],
      "metadata": [
        { "key": "STRIDE", "value": ["I"] },
        { "key": "Priority", "value": "High" },
        { "key": "custom:CWE", "value": ["CWE-89"] },
        { "key": "custom:CAPEC", "value": ["CAPEC-66"] }
      ],
      "tags": ["web", "injection"],
      "status": "threatIdentified"
    }
  ],
  "mitigations": [
    { "id": "6f1d2c3a-2222-4a5b-9c8d-000000000001", "numericId": 1,
      "content": "Use parameterized queries for all search queries (ASVS v5.0.0-1.2.4)" }
  ],
  "mitigationLinks": [
    { "mitigationId": "6f1d2c3a-2222-4a5b-9c8d-000000000001",
      "linkedId": "6f1d2c3a-1111-4a5b-9c8d-000000000001" }
  ]
}
```

Tên trường và giá trị enum khớp schema `threat-composer-v1.schema.json` (§2.7); người viết **chưa thử import** file mẫu này vào bản web app, nên nếu bị từ chối hãy xuất một workspace rỗng từ công cụ rồi chép phần `threats` vào.

### 8.4. Workshop viết threat statement (60–90 phút)

Quy trình threat modeling chung (vai trò, scoping, DFD, lịch họp): [08 §1.5](08-threat-modeling-practice.md#15-tổ-chức-một-buổi-workshop-threat-modeling-từng-bước). Phần dưới chỉ là **khối viết statement** chèn vào workshop đó (đề xuất của người viết).

| Thời lượng | Hoạt động | Đầu ra |
|---|---|---|
| 10' | Facilitator giới thiệu grammar 6 trường, 2 ví dụ tốt, 2 ví dụ kém (§5) | Mọi người dùng chung ngôn ngữ |
| 20' | Brainstorm im lặng: mỗi người viết ý tưởng threat trên sticky note theo STRIDE-per-element cho các phần tử DFD được giao; chưa cần đúng grammar | 30–60 ý tưởng thô |
| 20' | Theo cặp: chuyển sticky note thành statement đủ 6 trường; dùng Threat Composer (Threats Only mode) hoặc bảng §8.1 | Statement nháp |
| 15' | Review chéo bằng rubric §4.2; gộp trùng lặp; tách statement có nhiều hành động | Statement đạt ≥13/16 |
| 10' | Gắn STRIDE, ID CWE/CAPEC/ATT&CK/ATLAS, priority sơ bộ (High/Medium/Low) | Danh sách có phân loại |
| 5–15' | Chọn top threat để viết mitigation và test (§6) | Ticket backlog |

Mẹo điều phối:
- Khi ai đó nói "thiếu X" → hỏi lại "nếu thiếu X thì **ai** làm **gì**?" (chuyển mitigation thành threat).
- Khi không nghĩ ra prerequisites → làm theo gợi ý của Threat Composer: threat có thể đang quá rộng, hãy tách theo các điều kiện khác nhau (ví dụ chưa đăng nhập / đã đăng nhập / admin).
- Giữ "parking lot" cho vulnerability cụ thể phát hiện trong buổi (chuyển sang bug tracker), không trộn vào danh sách threat.
- Đặt mục tiêu số lượng theo Shostack: khoảng 5 threat mỗi phần tử DFD (§3.2), sau đó lọc.

---

## 9. Bài tập có lời giải

**Đề.** Với mỗi mô tả mơ hồ dưới đây (hệ thống ShopX, [02 §5](02-requirements-design.md#5-ví-dụ-threat-model-hoàn-chỉnh-web-app-có-đăng-nhập-và-thanh-toán)): (a) xác định trường grammar nào **đang có** và **đang thiếu**; (b) viết lại thành threat statement đầy đủ; (c) gắn STRIDE và ít nhất một ID.

1. "Webhook thanh toán có thể bị giả."
2. "Không có rate limit ở API quên mật khẩu."
3. "Admin có thể xóa log."
4. "Thư viện npm bị nhiễm mã độc."
5. "Chatbot có thể nói lung tung về chính sách hoàn tiền."

**Lời giải.**

**Bài 1.**
(a) Có: hành động mơ hồ ("giả"), tài sản ngầm (webhook). Thiếu: source, prerequisites, impact, goal, assets cụ thể.
(b) Một kẻ tấn công trên Internet, biết URL endpoint webhook `/webhooks/psp` (đoán được hoặc lộ qua tài liệu), có thể gửi callback `payment_succeeded` giả không có chữ ký hợp lệ của PSP, dẫn đến đơn hàng được đánh dấu đã thanh toán và được giao mà không thu tiền, làm suy giảm tính toàn vẹn của trạng thái đơn hàng và doanh thu.
(c) S/T; CWE-345 (Insufficient Verification of Data Authenticity); tương ứng T07 trong [02 §5.2](02-requirements-design.md#52-câu-hỏi-2-và-3--điều-gì-có-thể-sai-và-chúng-ta-làm-gì).

**Bài 2.**
(a) Đây là **mitigation thiếu**, không phải threat. Không có trường grammar nào; chỉ gợi ý điểm vào (`/forgot-password`).
(b) Có thể ra 2 threat (một threat = một hành động):
- 2a. Một kẻ tấn công trên Internet, có danh sách email, có thể gửi hàng nghìn yêu cầu `POST /forgot-password` mỗi phút, dẫn đến hệ thống gửi email hàng loạt và bị nhà cung cấp email chặn, làm suy giảm tính sẵn sàng của chức năng gửi email giao dịch. *(D; CWE-770)*
- 2b. Một kẻ tấn công trên Internet, khi mã đặt lại mật khẩu chỉ có 6 chữ số, có thể thử toàn bộ mã cho một tài khoản qua `POST /reset-password`, dẫn đến đặt lại mật khẩu và chiếm tài khoản, làm suy giảm tính toàn vẹn của tài khoản khách hàng. *(S; CWE-307; ASVS V6.3.1)*

**Bài 3.**
(a) Có: source (admin), hành động (xóa), tài sản (log). Thiếu: prerequisites, impact, goal; chưa rõ admin nào, log nào.
(b) Một quản trị viên hệ thống có quyền root trên server ứng dụng, có thể xóa file audit log cục bộ sau khi tự cấp hoàn tiền cho tài khoản người quen, dẫn đến không còn bằng chứng về giao dịch hoàn tiền, làm suy giảm khả năng truy vết (non-repudiation) của audit log hoàn tiền.
(c) R/T; CWE-778 (Insufficient Logging); mitigation gợi ý: gửi log sang hệ thống tách biệt, chỉ cho phép ghi thêm (ASVS V16.4.2, V16.4.3 – xem bảng T13 ở [02 §5.2](02-requirements-design.md#52-câu-hỏi-2-và-3--điều-gì-có-thể-sai-và-chúng-ta-làm-gì)).

**Bài 4.**
(a) Có: tài sản (thư viện npm), hành động mơ hồ ("nhiễm"). Thiếu: source, prerequisites (bằng cách nào package độc vào build), impact, goal.
(b) Một kẻ tấn công đã chiếm tài khoản npm của maintainer một thư viện mà ShopX phụ thuộc gián tiếp, có thể phát hành phiên bản patch chứa script `postinstall` đánh cắp biến môi trường, dẫn đến CI của ShopX tự cài bản mới (do dùng `^` version range và không khóa lockfile) và gửi token deploy ra ngoài, làm suy giảm tính bí mật của credential CI và tính toàn vẹn của bản phát hành.
(c) T/I; CWE-506, CWE-829; CAPEC-538; T1195.001.

**Bài 5.**
(a) Thiếu gần như mọi trường; "nói lung tung" có thể là hallucination (không có actor ác ý) hoặc prompt injection (có actor).
(b) Tách 2 trường hợp:
- 5a (có actor). Một khách hàng đã đăng nhập chatbot, có thể dùng prompt jailbreak khiến chatbot cam kết "hoàn tiền 100% không cần hóa đơn" trong hội thoại, dẫn đến khách hàng dùng ảnh chụp hội thoại để đòi hoàn tiền, làm suy giảm tính toàn vẹn của chính sách hoàn tiền và gây thiệt hại tài chính. *(T/R; AML.T0054; CWE-1427)*
- 5b (không có actor ác ý) – theo NIST 800-30 đây là threat source **accidental/structural** (Table D-2): mô hình tự sinh câu trả lời sai về chính sách. Ghi vào risk register như rủi ro chất lượng; grammar vẫn dùng được với source = "mô hình LLM của chatbot".

**Ghi chú ID trong bài tập:** CWE-345 và CWE-778 (cũng dùng trong bảng T07/T13 của [02](02-requirements-design.md)) đã được đối chiếu qua CWE REST API ngày 24/12/2026.

**Bài tập bổ sung (tự làm):** lấy 5 threat bất kỳ trong bảng T01–T18 của [02 §5.2](02-requirements-design.md#52-câu-hỏi-2-và-3--điều-gì-có-thể-sai-và-chúng-ta-làm-gì), viết lại theo grammar 6 trường, chấm bằng rubric §4.2 và nhập vào Threat Composer bằng template §8.3.

---

## 10. Nguồn tham khảo

Truy cập/đối chiếu ngày 23–24/12/2026.

**AWS Threat Composer**
1. awslabs/threat-composer – GitHub (README, `docs/WEB-APP.md`, `docs/AI-CLI-MCP.md`, `docs/VSCODE-EXTENSION.md`; mã nguồn `packages/threat-composer/src/data/threatFieldData.ts`, `threatStatementFormat.ts`, `threatStatementExamples.json`, `customTypes/threats.ts`, `utils/renderThreatStatement/index.ts`, `configs/metadata.ts`, `components/workspaces/WorkspaceInsights/components/ThreatGrammar/index.tsx`; schema `schemas/threat-composer-v1.schema.json`; ví dụ `workspaceExamples/GenAIChatbot.tc.json`, `ThreatComposer.tc.json`). https://github.com/awslabs/threat-composer – demo: https://awslabs.github.io/threat-composer/
2. D. Cortegaca, A. Malhotra, K. Abdol-Hamid, "Threat modeling your generative AI workload to evaluate security risk", AWS Security Blog, 18/11/2024. https://aws.amazon.com/blogs/security/threat-modeling-your-generative-ai-workload-to-evaluate-security-risk/
3. D. Boyd, "How to approach threat modeling", AWS Security Blog, 11/01/2021 (cập nhật 14/02/2022, 03/08/2022, 25/04/2023). https://aws.amazon.com/blogs/security/how-to-approach-threat-modeling/
4. AWS Workshop "Threat modeling for builders" – trang Threat Grammar (không tải được nội dung, **chưa xác minh**). https://catalog.workshops.aws/threatmodel/en-US/what-can-go-wrong/threat-grammar

**Microsoft Threat Modeling Tool**
5. Microsoft Learn, "Getting Started – Microsoft Threat Modeling Tool" (cập nhật 10/12/2025). https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-getting-started
6. Microsoft Learn, "Microsoft Threat Modeling Tool feature overview" (cập nhật 22/01/2026). https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-feature-overview
7. microsoft/threat-modeling-templates – `default.tb7` ("SDL TM Knowledge Base (Core)" 4.1.0.11). https://github.com/microsoft/threat-modeling-templates

**Shostack**
8. A. Shostack, *Threat Modeling: Designing for Security*, Wiley, 2014, ISBN 978-1-118-80999-0; chương mẫu (Chương 7) trên shostack.org: https://shostack.org/files/tmbookchapters/threat-modeling-first-edition-Starting-the-Threat-Modeling-Project.pdf
9. adamshostack/eop – Elevation of Privilege card deck (`cards.yaml`, README). https://github.com/adamshostack/eop
10. Shostack + Friends, "Threat Modeling" resources / Four Question Framework. https://shostack.org/resources/threat-modeling

**NIST**
11. NIST SP 800-30 Rev. 1, *Guide for Conducting Risk Assessments*, 09/2012 (Appendix B Glossary; Appendix D Threat Sources; Appendix E Threat Events; Appendix F–I). https://csrc.nist.gov/pubs/sp/800/30/r1/final – PDF: https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-30r1.pdf

**Định dạng trao đổi**
12. IriusRisk, Open Threat Model (OTM) specification, schema 0.2.0 (README, `otm_schema.json`, `EXAMPLE.yaml`). https://github.com/iriusrisk/OpenThreatModel

**Chuẩn yêu cầu và danh mục**
13. OWASP ASVS 5.0.0 – `5.0/docs_en/OWASP_Application_Security_Verification_Standard_5.0.0_en.csv`. https://github.com/OWASP/ASVS
14. MITRE CWE (tra qua CWE REST API `cwe-api.mitre.org`). https://cwe.mitre.org
15. MITRE CAPEC. https://capec.mitre.org
16. MITRE ATT&CK (Enterprise, Mobile, ICS). https://attack.mitre.org
17. MITRE ATLAS – `atlas-data/dist/v6/ATLAS-2026.12.yaml`. https://github.com/mitre-atlas/atlas-data – https://atlas.mitre.org
18. NVD, CVE-2021-44228 (API 2.0). https://nvd.nist.gov/vuln/detail/CVE-2021-44228

**Tài liệu nội bộ của bộ chuyên đề**
- [02-requirements-design.md](02-requirements-design.md), [08-threat-modeling-practice.md](08-threat-modeling-practice.md), [09-threat-modeling-domains.md](09-threat-modeling-domains.md), [10-trust-boundary-vulnerability.md](10-trust-boundary-vulnerability.md), [11-stride-attack-trees.md](11-stride-attack-trees.md).

## Ghi chú kiểm định

- **Đã đối chiếu nguyên văn**: sáu trường grammar, key JSON, 8 template câu, các gợi ý tự động, nhóm "Inputs for mitigation/prioritisation", schema `.tc.json` (key, enum status, metadata `STRIDE`/`Priority`, `mitigationLinks`) – từ mã nguồn awslabs/threat-composer (commit 22/12/2026); câu grammar trong blog AWS 2024; tiêu đề/tác giả/ngày blog "How to approach threat modeling"; trường ThreatType/ThreatMetaData của TMT; 4 giá trị Status của TMT; định nghĩa và tên phụ lục/bảng NIST SP 800-30r1; trường `threats` của OTM 0.2.0; mọi ASVS ID trong §6 và §9; mọi ID CWE/CAPEC/ATT&CK/ATLAS trong §5–§9.
- **Chưa xác minh**: nội dung trang workshop "Threat Grammar" của AWS; hành vi UI của `customTemplate`; việc import file JSON mẫu §8.3 vào web app; phiên bản ATT&CK đổi ID ICS (T0812/T0857 → T1694.001/T1693.001, chỉ kiểm tra redirect); nội dung sách Shostack bản 2027.
- **Lưu ý trích dẫn**: blog "How to approach threat modeling" là bài **2021** (cập nhật 2023) và **không** chứa threat grammar; câu grammar nằm trong bài GenAI 18/11/2024 và trong mã nguồn Threat Composer.
- Các câu threat statement ví dụ (trừ chỗ ghi "nguyên văn"), rubric, thang rủi ro, ánh xạ ID và lịch workshop là **đề xuất của người viết**.
- **Kiểm định độc lập lần 2 (24/12/2026)**: đã kiểm khoảng 150 khẳng định bằng dữ liệu tải trực tiếp từ nguồn chính thức: mã nguồn và schema awslabs/threat-composer (nhánh main, commit mới nhất 23/12/2026), HTML hai bài AWS Security Blog, Microsoft Learn, `default.tb7`, `cards.yaml` của EoP, README OTM, PDF NIST SP 800-30r1, PDF chương 7 của Shostack, STIX ATT&CK v20.2 (Enterprise/Mobile/ICS, 23/12/2026), CAPEC XML, CWE XML v5.1, `ATLAS-2026.12.yaml`, CSV ASVS 5.0.0 và NVD API 2.0. Toàn bộ 20 ID kỹ thuật ATT&CK, 10 ID ATLAS, 14 ID CAPEC, 35 ID CWE và 13 ID ASVS đều tồn tại, chưa bị thu hồi (trừ T0812/T0857, vốn đã được ghi là bị thay thế), và có tên/nội dung khớp. Các khối JSON/YAML hợp lệ cú pháp. Mọi anchor tương đối tới 02/08/09 đều tồn tại. **Đã sửa 4 lỗi**: (1) CWE của CVE-2021-44228 trên NVD: NVD gắn CWE-917, còn CNA Apache gắn CWE-20/400/502 (bản cũ ghi "CWE-20 và CWE-917"); (2) thông tin bản sách Shostack mới: "February 2, 2027", tên *…in an AI World* (bản cũ ghi "New Edition Coming January 2027"); (3) định dạng ID mitigation ATT&CK là M1xxx, không phải "M-xxxx"; (4) bổ sung bằng chứng STIX cho việc đổi ID ICS.
