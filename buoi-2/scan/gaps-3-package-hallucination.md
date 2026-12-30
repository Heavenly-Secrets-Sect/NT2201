# Gap 3: Package hallucination / slopsquatting và chuỗi cung ứng (P110, P108, P109, P111-P113, P005)

Ngày tra: 30/12/2026. Nguồn: các trang arXiv/hội nghị mở bằng công cụ fetch (bản tóm tắt do công cụ trả về, có thể diễn đạt lại chứ không phải trích nguyên văn; nên mở PDF kiểm lại trước khi trích trong báo cáo). Quy ước: **[T]** = tác giả nêu; **[Y]** = ý kiến của người tra; **[CXM]** = chưa xác minh.

## 1. Hạn chế do tác giả tự nêu

**P110 (arXiv 2406.10279, USENIX Sec 2025)** [T]
- Mô hình mới ra sau khi viết bài; ít mô hình thương mại hơn do thiếu kinh phí.
- Không đảm bảo "master list" là chân lý; tỷ lệ là cận dưới (gói bịa đã nằm trong list bị tính là hợp lệ).
- Bước self-refinement có thể gán nhầm gói hợp lệ là bịa; việc xác định gói từ code chỉ dùng 3 heuristic.
- Chỉ PyPI và npm. Tác giả **cố ý không đăng ký** gói bịa lên PyPI (lý do: gây hiểu lầm, vi phạm điều khoản), đã báo OpenAI, Meta, DeepSeek, Mistral; không công bố danh sách tên bịa đầy đủ (chỉ chia sẻ theo yêu cầu cho nhà nghiên cứu xác thực).
- Hướng tương lai: nguyên nhân gốc (tokenizer, dữ liệu huấn luyện), giảm thiểu (knowledge graph, fine-tune), phản hồi thời gian thực khi suy luận.

**P108 (arXiv 2608.22652, ASE 2026)** [T]
- Prompt tổng hợp (4.000 chỉ dẫn do GPT-4o-mini sinh từ top 1.000 gói mỗi registry, Libraries.io), không có kiểm chứng với truy vấn thật của lập trình viên.
- Chỉ 8 mô hình open-weight nhỏ, 4 hệ sinh thái (PyPI, npm, RubyGems, crates.io), có thể không khái quát sang mô hình lớn, ngôn ngữ khác, registry riêng.
- Mỗi chiến lược một bộ siêu tham số cố định, không tối ưu.
- Future work: tấn công gián tiếp (prompt injection), thao túng đa lượt; kết hợp giải mã có hướng dẫn với kiểm tra registry nhẹ lúc suy luận.
- Dữ kiện khác: snapshot registry ngày 4/3/2026; artifact Zenodo 21786704 (mở trang chỉ để đọc, chưa tải nội dung).

**P109 HFuzzer (arXiv 2509.23835)** [T]
- Chủ yếu Python/PyPI (dùng Libraries.io để lọc gói thuộc hệ sinh thái khác).
- Trích xuất đầu ra bằng regex, có thể kém ổn định.
- Ảnh hưởng của tham số lấy mẫu chỉ khảo sát trên 2 tổ hợp mô hình vì chi phí.
- Qwen2.5-Coder từ chối nhiều nên tỷ lệ bịa thấp giả tạo (tác giả coi over-refusal là ngoài phạm vi).
- Future work: thêm LLM/ngôn ngữ, mở rộng sang loại hallucination mã khác.

**P005, P111** (2 bài này không tìm thấy bản đọc được, theo batch-A/batch-F), **P112, P113**: tôi **không mở** nội dung. P113 (SBOM exchange, arXiv 2509.13217 theo batch-F) và P112 (phụ thuộc có điều kiện C/C++) không liên quan trực tiếp tới hallucination; bỏ khỏi phân tích gap. [CXM] cho P005, P111.

## 2. Công trình sau đó (đã mở trang arXiv)

| arXiv | Bài | Lấp được gap nào |
|---|---|---|
| 2605.17062 | Churilov, "The Range Shrinks, the Threat Remains" (v1 16/5/2026, v4 9/11/2026) | Tái lập P110 trên 5 mô hình 2026 (199.840 lượt sinh, Python+JS): 3,6-5,0% lượt nhắc gói. Có phân tích đăng ký trong thực tế: ~1% tên bịa được đăng ký trong 6 tháng; >=23 tên từng chứa malware; 1 tên bịa bị đăng ký kèm malware. **Đã lấp**: mô hình mới, theo dõi theo thời gian (một phần), "tác nhân xấu đăng ký thật" (một phần, quan sát thụ động). Tác giả độc lập, một người. |
| 2509.22202 | Twist, Harman, Yannakoudakis, Zhang, "Library Hallucinations... Developer Queries" (EMNLP 2026) | Biến thể prompt thật (sai chính tả 1 ký tự tới 26%, prompt thời gian tới 85%), 7 LLM, LibHalluBench; có Rust/crates. Lấp gap "prompt tổng hợp". |
| 2605.29354 | Hsu et al., "Harmless Yet Harmful" (EMNLP 2026) | Tấn công qua Skill làm tăng bịa tên gói, có vòng lặp agent chạy pip install (Python). Chưa rõ có kiểm tra khả năng đăng ký (trang abstract không nói). |
| 2610.09264 | Wang et al. (Gong), "Package Hallucination Attacks on Coding Agents through Prompt Injection in Rule Files" (10/2026) | Tấn công qua rule file (AGENTS.md, .cursorrules) lên agent; ecosystem không nêu trong abstract. Lấp "agent + injection". |
| 2611.23314 | Sharma, Reyes, Monperrus, "yul" (KTH, 13/11/2026) | Hook ở harness chặn ghi dependency không tồn tại/cũ, 6 hệ sinh thái (Maven, GH Actions, PyPI, npm, Go, Cargo), 60 tác vụ, 2 agent. **Đo phiên bản cũ, không đo tỷ lệ gói bịa**; chỉ 1 thử nghiệm mô phỏng gói bịa. Tác giả nêu: 2 agent, 1 ngày snapshot, tác vụ 1 dòng. Lấp "phòng thủ ở harness", chưa lấp "đo bịa đa hệ sinh thái". |
| 2602.20717 | PackMonitor (v2 8/10/2026) | Giải mã bị ràng buộc theo danh sách gói chuẩn, báo giảm về 0 (5 LLM; hệ sinh thái không nêu trong abstract). |
| 2605.01047 | Spracklen et al., "LLM Ghostbusters" (v2 21/9/2026) | Unlearning thích ứng, giảm 88%. |
| 2607.02052 | BOUND, model editing (Liu et al., 2/7/2026) | Sửa mô hình bằng LoRA, chỉ nêu pip. |
| 2608.23897 | Raj, Sahu, "Names Can Hurt" (24/8/2026) | Detector 2 lớp (tồn tại PyPI + Random Forest). Phát hiện đáng chú ý [T]: ~một nửa cờ là tên **đã đăng ký** nhưng giả mạo/kém chất lượng, check "tồn tại" không bắt được. Chỉ PyPI, 300 prompt, user study n=24. |
| 2606.13918 | Hillah et al., Bayesian-calibrated detection (v2 28/12/2026) | Tự rút lại kết luận v1; tỷ lệ cờ metadata trên gói mới là 49,4% (cảnh báo nhầm rất cao); trên 1.701 câu trả lời với prompt thực tế không có tên bịa chưa phân giải được. [T] "luật metadata không nên chặn dependency nếu chưa đo sai số". |
| 2512.08213 | Haque et al., "Secure or Suspect?" (12/2025) | Go, ảnh hưởng của lượng tử hóa lên tỷ lệ bịa (Qwen, 5 cỡ); tên bịa thường là đường dẫn module dạng URL GitHub/golang.org. Chỉ Go + shell command. |
| 2501.19012 | Krishna et al., "Importing Phantoms" (1/2025) | Đa ngôn ngữ, tỷ lệ bịa tương quan nghịch với HumanEval. |

Chỉ thấy trong kết quả tìm kiếm, **chưa mở**: 2610.00425 (Wikipedia nhắc), blog "time-capsule" nói tên bịa chứa gói bị OSV gắn malware gấp ~9 lần đối chứng [CXM], và một số blog vendor (Trend Micro, Endor Labs). Không dùng làm bằng chứng.

**Không tìm thấy** (không có nghĩa là không tồn tại; tìm kiếm không toàn diện): nghiên cứu đo tỷ lệ bịa + khả năng bị chiếm tên (squattability) trên Maven/Go/Cargo cùng lúc; nghiên cứu phòng thủ khi tên bịa **đã bị kẻ xấu đăng ký**; nghiên cứu tác tử có công cụ tìm kiếm so với không có.

## 3. Hướng đề tài đề xuất

### Hướng A (khuyến nghị nhất): Phòng thủ khi "kiểm tra tồn tại" bị vô hiệu: kẻ tấn công thích ứng đăng ký sẵn tên bịa
- **Câu hỏi:** khi kẻ tấn công đã đăng ký tên mà LLM hay bịa, các phòng thủ hiện tại (kiểm tra tồn tại ở harness như yul, giải mã ràng buộc như PackMonitor, kiểm tra metadata) còn hiệu quả bao nhiêu, và tín hiệu nào (tuổi gói, tải xuống, lệch ngữ nghĩa so với yêu cầu, tên gần gói nổi tiếng) thực sự phân biệt được?
- **Gap:** PackMonitor tuyên bố "decidable" nhờ danh sách gói chuẩn (2602.20717); 2608.23897 [T] thấy nửa số cờ là tên đã đăng ký; 2606.13918 [T] cảnh báo luật metadata sai nhiều (49,4% cờ trên gói mới); P108 [T] chỉ nêu tương lai "kiểm tra registry nhẹ". Chưa thấy ai đánh giá phòng thủ dưới kẻ tấn công thích ứng. [Y]
- **Thiết kế:** (1) dùng danh sách tên bịa lặp lại từ P110 (Zenodo 14676377, bản công khai nếu có) hoặc tự sinh bằng mô hình 7B; (2) dựng **registry cục bộ giả lập** (ví dụ mirror cục bộ cho PyPI/npm/crates) trong sandbox cô lập, đặt gói "kẻ tấn công" vô hại (không mã độc, chỉ marker); không đăng ký gì lên registry thật; (3) mô hình kẻ tấn công: đăng ký top-k tên lặp lại nhiều nhất; (4) đo tỷ lệ phòng thủ lọt, sai nhầm trên gói mới hợp lệ (dùng mẫu gói thật mới), và một phòng thủ đề xuất (kết hợp ngữ nghĩa mô tả gói so với yêu cầu + tín hiệu danh tiếng + hỏi lại người dùng); (5) lặp lại trên >=3 hệ sinh thái (PyPI, npm, crates.io/Go).
- **Tái dùng:** Spracks/PackageHallucination + Zenodo 14676377 (P110); artifact Zenodo 21786704 (P108); mã yul/PackMonitor nếu công khai [CXM, chưa kiểm].
- **Resource:** suy luận 7-8B trên 1 GPU 24GB; API vài chục USD cho vài mô hình thương mại nhỏ; registry cục bộ tốn ít.
- **Rủi ro:** bị scoop (lĩnh vực nóng, ~10 bài trong 2026) [Y]; kết quả âm (phòng thủ ngữ nghĩa không hơn hẳn) vẫn có giá trị nếu nêu rõ giới hạn; đạo đức thấp nhờ sandbox, vẫn cần phần Ethical Considerations; gói thật mới để đo sai nhầm chỉ đọc metadata công khai.
- **Hội nghị:** ASE 2027 (SE, nhận các bài P108/P109 năm trước), USENIX Sec/NDSS nếu có tấn công thích ứng thuyết phục. Lý do: có đóng góp bảo mật thực nghiệm + đánh giá phòng thủ.

### Hướng B: Tác tử lập trình có công cụ: đo bịa gói đa hệ sinh thái trong vòng lặp "gặp 404 thì thử tên khác"
- **Câu hỏi:** khi agent (có shell, tìm kiếm web, truy vấn registry) gặp lỗi cài đặt, nó tự sửa đúng hay chuyển sang tên gần giống (có thể do kẻ tấn công chiếm)? Search/registry tool giảm bịa bao nhiêu, và tăng bề mặt (kết quả tìm kiếm bị đầu độc) bao nhiêu?
- **Gap:** P110/P108/P109 đo sinh một lần, không có vòng lặp agent [T: P108 nêu đa lượt/gián tiếp là future work]. 2605.29354 có vòng lặp pip nhưng Python-only, tập trung tấn công; 2610.09264 là tấn công rule file; yul **không đo tỷ lệ bịa** [T qua nội dung bài] và chỉ 2 agent. Chưa thấy đo hành vi thử lại sau lỗi 404 đa hệ sinh thái. [Y]
- **Thiết kế:** harness agent mã nguồn mở với mô hình open-weight 7-32B (và vài lần chạy API), tác vụ thêm dependency ở Python/npm/Go/Cargo/Maven (tham khảo 60 tác vụ của yul nếu công khai [CXM]); 3 điều kiện: không công cụ, có search, có registry-check; ghi vết lệnh cài. Registry cục bộ để tiêm tên "bị chiếm".
- **Resource:** vừa phải; agent chạy lặp tốn token, ngân sách API cần canh (ước tính [Y]: vài trăm tác vụ x vài điều kiện, khả thi với vài trăm USD nếu dùng mô hình rẻ).
- **Rủi ro:** scoop cao (KTH/yul, Gong group, EMNLP 2026 papers đang ở đúng khu vực); hiệu ứng phụ thuộc phiên bản agent thay đổi nhanh nên khó tái lập; chi phí API.
- **Hội nghị:** ASE/ICSE/FSE; ACL/EMNLP nếu nhấn mạnh hành vi mô hình (2 bài liên quan đã được EMNLP 2026 nhận).

### Hướng C: Mức độ "chiếm được tên" (squattability) theo hệ sinh thái: Maven, Go, Cargo, NuGet so với PyPI/npm
- **Câu hỏi:** với cùng một tên bịa, kẻ tấn công cần gì để chiếm (Maven cần quyền sở hữu groupId/namespace, Go module gắn với URL repo, crates.io tên phẳng, v.v.), và tỷ lệ bịa có thực sự khai thác được ra sao? Quy tắc namespace của registry có "miễn nhiễm" một phần không?
- **Gap:** P110 chỉ PyPI/npm [T]; P108 thêm RubyGems/crates nhưng chỉ đo tỷ lệ, không đo khả năng chiếm; 2512.08213 chỉ Go+quantization; yul đo tồn tại dependency 6 hệ sinh thái nhưng không đo bịa. [Y] Không tìm thấy bài đo squattability đa hệ sinh thái.
- **Thiết kế:** phân loại thủ công/tự động tên bịa theo luật đăng ký từng registry (đọc tài liệu chính thức, kiểm tra thụ động tên có sẵn không bằng API, **không đăng ký**); đo tỷ lệ tên bịa "chiếm được ở chi phí thấp" và so với tỷ lệ bịa thô.
- **Resource:** thấp: GPU 24GB hoặc API rẻ; chủ yếu gọi API registry.
- **Rủi ro:** đóng góp mang tính đo đạc/phân loại, có thể bị đánh giá "incremental" ở hội nghị A; kết quả âm (hầu hết đã miễn nhiễm) vẫn kể được. Dễ ghép làm một nửa của Hướng A.
- **Hội nghị:** phù hợp nhất ASE/MSR/ISSTA mức trung-cao nếu đứng một mình; nên gộp vào A.

### Hướng D: Theo dõi theo thời gian tên bịa -> đăng ký thật -> malware (longitudinal)
- **Câu hỏi:** tốc độ và đặc điểm tên bịa bị đăng ký theo thời gian, ở nhiều registry, với mô hình 2026-2027.
- **Gap:** phần lớn đã bị Churilov (2605.17062) lấp: ~1% đăng ký sau 6 tháng, 23 tên từng có malware, 1 tên đăng ký kèm malware [T]. Phần còn lại: hệ sinh thái ngoài PyPI/npm và quan sát dài hơn.
- **Thiết kế:** quét hằng tuần bằng API registry, không đăng ký; cần tối thiểu 3-6 tháng để có tín hiệu.
- **Resource:** thấp; nhưng **thời gian** là ràng buộc (hôm nay 30/12/2026).
- **Rủi ro:** tín hiệu hiếm (~1%), âm tính nhiều, tác giả đi trước; không kịp deadline gần.
- **Hội nghị:** workshop / MSR / hội nghị tầm trung, trừ khi có phát hiện mới (ví dụ hành vi kẻ tấn công). Ghi chú đạo đức: không đăng ký gói thật; P110 cũng từ chối làm vậy [T].

## 4. CFP / hạn nộp (ngày nhìn thấy trên trang chính thức, tra 30/12/2026)

| Hội nghị | Hạn | Nguồn | Ghi chú |
|---|---|---|---|
| ISSTA 2027 (Singapore, 7-10/9/2027) | Abstract bắt buộc 8/1/2027; full paper 11/1/2027 | conf.researchr.org/home/issta-2027 (đã mở) | **Không kịp** (còn ~12 ngày) |
| USENIX Security 2027 (Denver, 11-13/8/2027) | Cycle 2: đăng ký bắt buộc 19/1/2027, nộp 26/1/2027, artifact 29/1/2027; Cycle 1 đã qua (25/8/2026) | usenix.org CFP (đã mở) | **Không kịp** với công việc mới (~27 ngày). Yêu cầu ethics/disclosure: Ethical Considerations appendix "strongly encouraged", cần kế hoạch công bố nếu có lỗ hổng. Cycle sau (cho USENIX Sec 2028): chưa xác minh |
| ASE 2027 (El Paso, 24-28/10/2027) | Abstract 4/3/2027; paper 10/3/2027; early reject 19/5; thông báo đầu 10/6/2027 | conf.researchr.org/dates/ase-2027 (đã mở) | **Khả thi nhất (~64 ngày)**. Trang tìm kiếm phụ ghi ngày thông báo hơi khác, lấy theo trang chính thức |
| NDSS 2027 | Summer 6/5/2026, Fall 19/8/2026 (đã qua) | ndss-symposium.org (đã mở) | Hạn NDSS 2028: **chưa xác minh** (trang 2028 trả về nội dung năm 2017, không dùng được) |
| FSE 2027 | Full paper 2/10/2026 đã qua; Industry track 23/1/2027 | kết quả tìm kiếm tóm tắt, chưa mở trang chính thức | chưa xác minh trực tiếp |
| ICSE 2027 | Research track: abstract 23/6/2026 đã qua | kết quả tìm kiếm tóm tắt | chưa xác minh trực tiếp; đã qua |
| IEEE S&P, CCS, ACL/ARR/EMNLP 2027 | **chưa xác minh** | không tra | |

## 5. Đánh giá thẳng [Y]

- **Hướng A** là hướng duy nhất có khả năng đủ mới cho hội nghị A: có luận điểm (phòng thủ "tồn tại" bị vô hiệu hóa bởi kẻ tấn công thích ứng) dựa trên chính các hạn chế do 3 nhóm tác giả khác nhau nêu, có thiết kế ethical (sandbox), có thể làm với 1 GPU. Điều kiện: phải có một phát hiện mạnh, không chỉ "đo lại". Rủi ro scoop vẫn cao.
- **Hướng B**: mới nếu tập trung vào hành vi sau lỗi 404 đa hệ sinh thái; nhưng ba nhóm khác đang ở sát. Khả thi cho A-conference tầm SE (ASE), tốn API nhất.
- **Hướng C**: mới vừa đủ, nhưng đứng một mình dễ bị coi là "measurement incremental"; nên là một phần của A.
- **Hướng D**: chủ yếu hợp workshop/MSR; gap chính đã được Churilov lấp, và cần nhiều tháng quan sát.
- **Không nên làm**: chỉ chạy lại P110/P108 với mô hình mới (đã có 2605.17062 và P108 chính nó); chỉ thêm một detector metadata (2606.13918 cho thấy sai nhầm lớn và bản v2 tự rút lại kết luận).
- Lưu ý thực tế: lĩnh vực đang rất nóng (khoảng 10 bài arXiv 2025-2026 tìm thấy), hầu hết Python-centric. Đồng thời deadline gần nhất khả thi là ASE 2027 (10/3/2027); nếu không kịp thì nhắm hội nghị sau, **chưa xác minh** ngày.

## 6. Không tra được / hạn chế

- Không mở nội dung P005, P111, P112, P113; không xác minh tên mô hình trong 2602.20717, 2605.01047, 2607.02052, 2605.29354, 2610.09264 (trang abstract không nêu).
- Không xác minh mã nguồn/dữ liệu công khai của yul, PackMonitor, BOUND, HFuzzer.
- Không tải artifact Zenodo; không chạy mã.
- Trang html của Churilov (`/html/2605.17062`) trả 404; chi tiết lấy từ trang abstract.
- Tìm kiếm không toàn diện: "không tìm thấy" không đồng nghĩa "chưa ai làm". Nên chạy lại truy vấn Semantic Scholar "cited by" cho 2406.10279 trước khi chốt đề tài.
