# Gaps 6: Sửa lỗ hổng và thẩm định bản vá (Track 2, mục tiêu hội nghị A/A*)

Ngày lập: 30/12/2026. Quy ước: **[TG]** = tác giả bài nêu; **[Ý]** = ý kiến của người lập; **[Đã mở]** = đã mở trang/bản đầy đủ; **[Chỉ thấy trong kết quả tìm kiếm]** = chưa mở bài, chỉ thấy tóm tắt, cần kiểm lại trước khi trích.
Giới hạn đọc: nhiều trang HTML arXiv bị cắt ở khoảng 100.000 ký tự đầu, nên phần cuối (Discussion/Future work) của P046, P030, P032, P050, P049 có thể chưa đọc hết. Ghi chú từng bài bên dưới.

## 1. Hạn chế do tác giả tự nêu

| Bài | Nguồn đã mở | Hạn chế chính [TG] |
|---|---|---|
| P046 Patch Validation (arXiv 2603.06858) | HTML, bị cắt | Chỉ C/C++, 20 dự án. Việc sinh PoC+ vẫn dựa vào bản vá đúng do lập trình viên viết (không sinh từ đầu). Đánh giá tương đương ngữ nghĩa là thủ công, do chính tác giả. Gợi ý hướng sau: kiểm chứng nhiều tầng, đưa tài liệu/đặc tả vào AVR. Số liệu: 209 ca; 42,3% bản vá qua kiểm thử cơ bản vẫn trượt PoC+ (1.250/2.952); tỷ lệ thành công 47,1% xuống 27,1%. Nêu đã phát hành PVBench (github.com/cla7aye15I4nd/PVBench). Bản bài có số liệu bảng và văn bản lệch nhau (54,38% vs 55,57%). |
| P030 L-AVRBench (2512.22633) | HTML, bị cắt | Chỉ 70 ca vì phải chỉnh tay; ít mô hình; kiểm thử chức năng có thể thiếu; số crash input hạn chế; PoC chỉ chứng minh một lỗi cụ thể được sửa, chưa chắc sửa hết mọi biến thể. Tương lai: mở rộng benchmark. Số liệu: 85,76% và 88,18% bản vá đúng của VulRepair/VulMaster đến từ commit trùng dữ liệu huấn luyện; EM giảm 18,30% xuống 4,96% khi chia theo thời gian. Trong 24 ca qua cả kiểm thử chức năng và bảo mật, rà soát tay thấy chỉ 6 hợp lý (12 sai chức năng, 2 không an toàn, 5 không hợp lý). Bài có số bản vá không nhất quán (7.560 vs 2.520). |
| P032 LoopRepair (2512.20203) | HTML, bị cắt | VulnLoc+ chỉ 1-2 PoV mỗi lỗi nên không dùng được định vị phổ; bỏ 13/53 lỗi vì công cụ định vị không cho kết quả, còn 40 (31 đa hunk). "Đúng" = tương đương bản vá gốc do 2-3 tình nguyện viên chấm. Chỉ 6 loại lỗ hổng; phát hiện lỗ hổng mới phụ thuộc phân loại CWE. Tương lai: tăng đa dạng nhánh lặp. |
| P036 SAN2PATCH (USENIX Sec 25) | PDF USENIX, đọc bằng pdftotext (cục bộ) | Chỉ sửa lỗi mà sanitizer bắt được (ASan, UBSan); lỗi crypto yếu, bypass xác thực, race (TSan) ngoài phạm vi. Kiểm thử chỉ dùng 1 PoC mỗi lỗi nên lỗi mới do bản vá có thể lọt; kiểm thử chức năng dựa vào unit test sẵn có, nếu độ phủ thấp thì kém tin cậy; tác giả phải kiểm tay. Không tìm thấy bản arXiv. |
| P044 PatchAgent (USENIX Sec 25) | PDF, pdftotext | Chỉ C/C++. "Limited Validation": kiểm thử bảo mật + chức năng; ~5% bản vá Linux kernel do người viết cũng không giảm hết lỗ hổng (trích ref [100]); dự án thường thêm test cùng lúc với bản vá nên test cũ chưa đủ; còn hiệu năng, tương thích, bảo trì. Tương lai: dùng LLM phân tích bản vá để sinh seed fuzz chuyên biệt. Tập 178 lỗ hổng. Thời gian: ~74-82% là bước validate. Không thấy bản arXiv. |
| P033 CVE-Bench (NAACL 2025) | PDF ACL, pdftotext | Ít ngôn ngữ; chỉ thử SWE-agent (OpenDevin thiếu API); chỉ GPT-4, GPT-3.5, Llama-3. Không tìm thấy repo (khớp với quét trước). SWE-agent sửa tối đa 21%. |
| P115 BackportBench (arXiv 2512.01396, FSE 2026) | HTML, bị cắt | Môi trường dựng tay có thể lệch môi trường gốc; **ô nhiễm dữ liệu** vì nhiều backport có trước mốc kiến thức của LLM, bài không đưa biện pháp kiểm soát nào khác ngoài mở mã thu thập để cập nhật; ca khó (logic/cấu trúc) ít, danh mục Namespace (4,2%) thiếu sức mạnh thống kê; chỉ 3 hệ sinh thái, 12 repo; Mystique/PPatHF phải điều chỉnh. 202 ca (Python 112, Java 67, JS 23). Tương lai: thêm ca khó, tự động dựng ca để cập nhật liên tục. |
| P053 TrickCatcher (arXiv 2404.10304, ACL 2025) | HTML | Chỉ thử gpt-3.5-turbo và deepseek-v3 do ngân sách; đầu ra LLM không ổn định; rủi ro rò rỉ dữ liệu (TrickyBugs ra sau gpt-3.5-turbo-0125; tác giả lập luận baseline yếu nên rò rỉ không đáng kể); chỉ lỗi chức năng. Không có mục tương lai. 23,2% (TrickyBugs) và 15,0% (EvalPlus) biến thể "hữu ích" bản thân có lỗi. |
| P050 Red teaming (arXiv 2509.25894) | HTML, bị cắt | Tỷ lệ khai thác (PER) chỉ là cận dưới (input kiểm thử viết tay, payload chỉ tạo thư mục); phát hiện lỗ hổng phụ thuộc Bandit; chủ yếu SWE-bench Lite; mục tiêu tinh chỉnh issue là heuristic tĩnh, tối đa 10 vòng; mô hình đe dọa hộp đen. Khuyến nghị tương lai: diff ngữ nghĩa, thực thi ký hiệu nhánh mới, taint ở mức bản vá, ràng buộc phủ nhánh. |
| P049 How safe are AI-generated patches (2507.02976) | HTML, bị cắt | Công cụ tĩnh (Bandit, Semgrep, CodeQL) có thể bỏ sót; bỏ phiếu đa số loại nhầm (6/60 cảnh báo bị loại là đúng); chỉ 2 LLM và 4 khung tác tử; chạy tác tử trên toàn tập huấn luyện ước tính hơn 13.000 USD (riêng AutoCodeRover); chưa tách ảnh hưởng prompt. Tương lai: ablation prompt, thử prompt an toàn, quan hệ phạm vi sửa, mức tự chủ và rủi ro. |
| P048 Adversarial Testing (2609.15963) | HTML | Chỉ 150 task SWE-bench Verified, chủ yếu Python, 5 loại tấn công; cấu hình hữu hạn; bộ kiểm tra dựa diff có thể sót biến thể. Dùng Gemini 2.5 Pro làm tác tử proxy và LLM tấn công. Tự dựng lại baseline vì artifact SWExploit thiếu issue đối kháng cho 4/5 loại. Tương lai: phòng thủ tốt hơn, bảng xếp hạng. Số liệu: ASR 48,5-54,0%; phát hiện kết hợp issue+bản vá chỉ ~65,9% chính xác. |

## 2. Bài sau đó làm tiếp / lấp gap (đã mở trang abs, trừ khi ghi khác)

| arXiv ID | Tên | Lấp gap nào | Còn trống gì |
|---|---|---|---|
| 2609.04075 (3/9/2026) | PatchBench: Evaluating AI Agents for Vulnerability Patching | Rò rỉ/ghi nhớ (~25% bản vá tác tử giống bản vá lịch sử); PoC-only làm phồng tỷ lệ 1,83 lần; 213 tác vụ, 32 dự án, 16 CWE, từ ARVO; 11 tác tử; chi phí ~6.500 USD; nêu công khai code/benchmark tại github.com/ai-sec-lab/PatchBench. Trang tóm tắt không nhắc PVBench. | [TG] Chưa có tham chiếu patched repo thì kiểm tra ngữ nghĩa yếu hơn; 6,8-7,1% bản vá qua kiểm tra vẫn chưa sửa gốc; tương lai: symbolic/concolic để sinh input. Chỉ C/C++. |
| 2605.04251 (5/5/2026) | Root-Cause-Driven Automated Vulnerability Repair (Kumushi) | Tác tử mới + thước đo hai tầng (oracle tự động + chuyên gia); dùng 178 lỗ hổng C/C++ | Rà soát chuyên gia tốn công; chưa xem chi tiết hạn chế (chỉ abs). |
| 2609.10548 | When Passing Tests Hides Vulnerabilities: Silent Failures in Agentic Systems | Phân loại 170 "silent failure" từ 1.030 vết (SecurityEval, CVEfixes, GPT-4o-mini, 7 khung): Omission 48,2%, Introduction 30,6%, Inadequacy 21,2%; kiểm thử và LLM rà soát không bắt được. Lưu ý: trang ghi ngày nộp 25/6/2026, không khớp với số ID; cần kiểm lại. | Python/dataset nhỏ, không phải C/C++ memory-safety. |
| 2610.06163 (5/10/2026) | Where Did the Repair First Go Wrong? (SAGE) | Định vị bước đầu tiên đi sai trong vết tác tử (95 ca, 3.684 vết, 6 khung, 6 mô hình) | Tập Python; thống nhất loại nguồn gốc tốt hơn thống nhất số lượt. |
| 2606.25973 (24/6/2026) | Helpful or Harmful? LLM-assisted vulnerability patching, human study | "Ghost Tests" (kiểm thử ẩn) trong nghiên cứu người dùng; mới ở mức pilot | Chưa có kết quả đầy đủ. |
| 2605.28893 | Towards Demystifying and Repairing LLM-in-the-Loop Vulnerabilities | Hướng khác (lỗ hổng do LLM tích hợp), ít liên quan | Không dùng. |
| 2608.17671 (18/8/2026, nêu chấp nhận ASE 2026) | Benchmarking Automated Security Patch Backporting: How Far Are We? | Backport: 1.234 ca, 5 công cụ; chỉ 45 ca có thực thi (kiểm thử + PoC dựng); điểm dựa tham chiếu bỏ sót lỗi tích hợp thật | **Lấp một phần gap của P115**. Nhỏ phần thực thi (45/1.234). |
| 2511.11019 | PATCHEVAL (1.000 CVE, Go/JS/Python; 230 ca có sandbox) | Benchmark đa ngôn ngữ cho vá lỗi | Chưa kiểm tra có đo "qua test nhưng sai". |
| 2510.22396 | (PortGPT, tên chưa mở; chỉ thấy qua tìm kiếm) | Backport trên Linux kernel | Chưa mở, chỉ nhắc để tra thêm. |
| 2611.31993 | Not Just Any Example: Security Requirements and Fix Patterns (3.816 bản vá) | Hướng dẫn LLM bằng mẫu sửa | **[Chỉ thấy trong kết quả tìm kiếm]**, chưa mở; ngày nộp ghi Nov 2026 nhìn không khớp ID. |

Không tìm thấy bài 2026 nào nối tiếp TrickCatcher/TrickyBugs (một lượt tìm; chưa chứng minh là không có). Không tìm thấy bản arXiv của SAN2PATCH và PatchAgent. Không tìm thấy bài trích dẫn trực tiếp LoopRepair hay L-AVRBench (không tra được danh sách trích dẫn đầy đủ; chưa xác minh).

## 3. Các hướng đề xuất

### Hướng A (ưu tiên 1): Bộ thẩm định bản vá không cần bản vá tham chiếu, sinh kiểm thử nhắm vào diff
- **Câu hỏi:** Có thể phát hiện bản vá "qua PoC + test cũ nhưng sai ngữ nghĩa" mà không cần bản vá của lập trình viên hay PoC+ viết tay không? Bao nhiêu phần lỗi PoC+ bắt được thì bộ thẩm định bắt được, với tỷ lệ báo nhầm bao nhiêu?
- **Gap (nguồn):** [TG] P046: PoC+ phụ thuộc bản vá đúng của lập trình viên, không sinh từ đầu. [TG] PatchBench 2609.04075: ở môi trường triển khai không có repo đã vá nên kiểm tra ngữ nghĩa yếu hơn; tương lai là symbolic/concolic. [TG] P044: đề xuất dùng LLM phân tích bản vá để sinh seed fuzz. [TG] P036: chỉ 1 PoC, độ phủ unit test thấp. [TG] P050: đề nghị diff ngữ nghĩa, phủ nhánh mới, taint mức bản vá.
- **Phương pháp [Ý]:** Với mỗi bản vá ứng viên, (1) trích vùng khác biệt và điều kiện nhánh mới; (2) LLM sinh bộ sinh input nhắm vào nhánh/biên mới (tương tự bộ sinh input + biến thể chương trình của TrickCatcher); (3) kiểm thử vi sai giữa chương trình gốc, bản vá ứng viên và biến thể do LLM sinh, thêm sanitizer; (4) tiêu chí chấp nhận: không hồi quy hành vi ngoài đường lỗi. Đo precision/recall so với nhãn PoC+ của PVBench (nhãn được xem như ground truth, cần thừa nhận nhãn này cũng có 25,6% bản vá qua PoC+ không tương đương ngữ nghĩa theo P046, nên có nhiễu). Ablation: bỏ diff, bỏ vi sai, bỏ sanitizer. Đối chứng: LLM-as-judge, thêm fuzzing đơn thuần.
- **Tái dùng:** PVBench (209 ca, 20 dự án, nêu có tải trên GitHub; chưa kiểm tra kích thước Docker, chưa mở repo) và các bản vá đã sinh nếu artifact có; TrickCatcher (RinCloud/TrickCatcher) làm cơ sở ý tưởng vi sai; PatchAgent repo (Apache-2.0) nếu cần bản vá mới. PatchBench nếu mã/dữ liệu tải được (chưa kiểm).
- **Resource:** GPU 24GB đủ chạy mô hình code cỡ 7-32B lượng tử hoá cho sinh test; API vài chục đến vài trăm USD nếu dùng mô hình đóng cho phần judge; CPU nhiều lõi và đĩa lớn cho build C/C++.
- **Rủi ro:** (1) Bị scoop: cao, vì PVBench, PatchBench, Kumushi đều trong năm 2026 và PatchBench đã nêu hướng symbolic. (2) Kết quả âm: sinh test có thể không phân biệt được các bản vá "tối ưu kém" với "sai"; PoC+ chỉ ~74% tương đương nên ground truth nhiễu. (3) Môi trường build C/C++ nặng, tái dựng được PVBench trọn bộ chưa chắc.
- **Hội nghị:** USENIX Security / NDSS / CCS nếu có kết quả mạnh trên cả PVBench lẫn PatchBench; ASE/ISSTA nếu thiên kỹ thuật kiểm thử. Lý do: chủ đề bảo mật và đánh giá, có người nhận đã có sẵn dữ liệu.

### Hướng B (ưu tiên 2): Phòng thủ "nhánh ngủ" trong bản vá tác tử (tiếp P050 + P048 + P049)
- **Câu hỏi:** Phòng thủ nào trên bản vá (không chỉ trên issue) phát hiện được logic độc nằm im trên input lành tính? Phân tích tĩnh đơn thuần và LLM-judge kém thế nào so với kiểm tra phủ nhánh mới có điều kiện kích hoạt?
- **Gap:** [TG] P050 khuyến nghị: audit nhánh mới, bác điều kiện không với tới, ép ràng buộc phủ nhánh, taint mức bản vá; LLM-as-Judge F1 tốt nhất 0,68, detector nội dung có hại F1 0,00. [TG] P048: phát hiện kết hợp ~65,9% chính xác; trong 600 false negative, 359 bị coi là việc sửa lỗi/tính năng hợp lệ. [TG] P049: SAST bỏ sót, bỏ phiếu loại nhầm.
- **Phương pháp [Ý]:** Dựng lại tập đối kháng nhỏ (30-150 task SWE-bench Verified; P048 tự dựng lại baseline vì artifact SWExploit thiếu dữ liệu, nên tự sinh là cách chắc chắn), sinh issue đối kháng bằng mô hình mở; xây bộ phát hiện: slicing bản vá, tìm nhánh có điều kiện hiếm, sinh input kích hoạt (symbolic cho Python, hoặc LLM + fuzz), taint từ tham số mới tới sink nguy hiểm. Đo phát hiện, báo nhầm, chi phí.
- **Tái dùng:** SWE-bench Verified (công khai), mini-swe-agent; Bandit/Semgrep. SWEADV/SWExploit: **chưa thấy link tải**, không dựa vào.
- **Resource:** Chủ yếu API (agent + judge), 24GB GPU dùng cho mô hình mở cục bộ; chi phí chạy tác tử có thể tăng nhanh (P049 ước tính hơn 13.000 USD chỉ cho một tác tử trên toàn tập, nên phải giới hạn quy mô).
- **Rủi ro:** Bị scoop cao nhất (2609.10548, 2610.06163, P048 mới ra, vùng đang rất nóng); đạo đức khi tạo issue độc hại (phải có mục đạo đức); artifact thiếu; kết quả phụ thuộc mô hình tấn công.
- **Hội nghị:** USENIX Security/CCS/NDSS nếu phòng thủ có bảo đảm rõ và vượt LLM-judge một khoảng lớn; nếu chỉ là baseline mới thì tầm ASE/ICSE-NIER hoặc workshop.

### Hướng C (ưu tiên 3): Backport bản vá bảo mật có kiểm soát ô nhiễm và kiểm thử ẩn kiểu PoC+
- **Câu hỏi:** Bao nhiêu phần thành công của tác tử backport là do ghi nhớ? Và backport "qua F2P/P2P" nhưng không còn sửa lỗ hổng thì chiếm bao nhiêu?
- **Gap:** [TG] P115: ô nhiễm vì backport trước mốc kiến thức LLM; ca khó ít; mở mã để cập nhật động; tương lai: dựng ca tự động. [TG] 2608.17671: chỉ 45/1.234 ca có thực thi; điểm dựa tham chiếu bỏ sót lỗi tích hợp thật. [Ý] Chưa thấy bài nào đo ghi nhớ trong backport (chỉ PatchBench làm cho vá C/C++); chưa chứng minh là chưa có.
- **Phương pháp [Ý]:** Dùng mã thu thập của BackportBench dựng thêm ca mới sau mốc kiến thức của mô hình; so điểm ca cũ/mới; thêm kiểm thử khai thác (PoC) cho tập con để kiểm tra lỗ hổng thật sự bị chặn; thêm số đo bản vá giống bản vá lịch sử.
- **Tái dùng:** BackportBench (MIT, Docker, 202 ca); đã chạy được mô hình nhỏ qua API.
- **Resource:** Thấp-vừa; Docker nhiều image (nặng đĩa); 24GB GPU đủ cho mô hình 7-32B.
- **Rủi ro:** 2608.17671 (ASE 2026) đã chiếm một phần; số ca khó ít nên thiếu sức mạnh thống kê [TG]; viết PoC cho từng ca tốn công người.
- **Hội nghị:** ASE/ISSTA/ICSE-tầm; không đủ mới cho USENIX/CCS trừ khi thêm phát hiện bảo mật bất ngờ.

### Hướng D (dự phòng, track 1.5): Đánh giá lại LoopRepair/L-AVRBench/SAN2PATCH bằng oracle mạnh hơn và mô hình mở cỡ 24GB
- **Câu hỏi:** Lợi thế của định vị + vết (LoopRepair) hay ToT (SAN2PATCH) còn khi dùng mô hình mở nhỏ và khi chấm bằng PoC+/PatchBench-kiểu?
- **Gap:** [TG] P032: 40 lỗ hổng, 1-2 PoV, người chấm tay, tổng quát hóa hạn chế. [TG] P030: 70 ca, ít mô hình. [TG] P036: 1 PoC mỗi lỗi. PVBench cho thấy kết quả pass PoC sụt tới 40% nên các kết quả này có thể bị phồng (suy luận [Ý], chưa kiểm).
- **Tái dùng:** Fino2020/LoopRepair (Docker 24,6GB, ~2 USD với GPT-4o-mini theo quét trước), acorn421/san2patch (MIT, cần Docker-in-Docker, --privileged), L-AVRBench (rimwoohan).
- **Rủi ro:** Mô hình API cũ đã ngừng; Docker nặng; đóng góp chủ yếu là tái đánh giá.
- **Hội nghị:** Workshop hoặc ASE/ISSTA tools/NIER; không đủ mới cho hội nghị A chính.

## 4. Hạn nộp (tra ngày 30/12/2026)

Đã mở trang chính thức:
- **USENIX Security 2027** (usenix.org/conference/usenixsecurity27/call-for-papers): Cycle 2: đăng ký 19/1/2027, nộp bài **26/1/2027** (AoE), artifact 29/1/2027; thông báo 6/5/2027; hội nghị 11-13/8/2027, Denver; giới hạn 13 trang. Cycle 1 đã qua (25/8/2026). **Còn 27 ngày: không khả thi cho đề tài mới.**
- **ISSTA 2027** (conf.researchr.org/home/issta-2027): abstract bắt buộc **8/1/2027**, bài **11/1/2027**; thông báo đầu 20/4/2027. Còn 9-12 ngày: không khả thi. (Trang web tìm kiếm cho thấy hội nghị ở Singapore 7-10/9/2027, chưa mở trang xác nhận.)
- **ASE 2027** (conf.researchr.org/dates/ase-2027): abstract **4/3/2027**, bài **10/3/2027**; thông báo đầu 10/6/2027. Khoảng 9-10 tuần: **khả thi nhất cho Hướng A/C** nếu chỉ cần bản empirical. Hội nghị 24-28/10/2027, El Paso (thấy qua kết quả tìm kiếm, chưa mở trang chủ).
- **NDSS 2027** (ndss-symposium.org/ndss2027/submissions/call-for-papers): Summer cycle 6/5/2026, Fall cycle 19/8/2026, đều đã qua; hội nghị 22-26/3/2027 (từ kết quả tìm kiếm).
- **IEEE S&P 2027** (sp2027.ieee-security.org/cfpapers.html): cycle 1 nộp 11/6/2026, cycle 2 nộp **17/11/2026**; đã qua. Ghi chú: bài bị từ chối phải chờ 1 năm kể từ ngày nộp [kết quả tìm kiếm, chưa kiểm trang].
- **ICSE 2027:** nộp 30/6/2026 (abstract 23/6/2026), đã qua; từ ICSE 2027 bỏ hạn mùa xuân [kết quả tìm kiếm trang researchr, chưa mở].
- **FSE 2027:** hội nghị 12-16/7/2027 Shenzhen (đã mở). Hạn research paper **2/10/2026** chỉ thấy ở trang tổng hợp bên thứ ba; trang chính thức không hiện ngày. Đã qua.
- **CCS 2027:** hội nghị 11-15/10/2027, Atlanta; hạn nộp ~29/4/2027 chỉ là dự kiến của trang tổng hợp, **chưa có CFP chính thức: chưa xác minh**.
- **USENIX Security 2028, NDSS 2028, ICSE 2028, S&P 2028:** chưa tra được CFP. [Ý] Theo mẫu năm nay, USENIX cycle 1 có thể rơi vào ~tháng 8/2027 và NDSS summer cycle ~tháng 5/2027, nhưng đây là suy đoán, **chưa xác minh**.

Hệ quả [Ý]: nếu mục tiêu là "nộp được một hội nghị A trong khoảng 10 tuần", chỉ có ASE 2027 (10/3/2027). Nếu muốn nhắm USENIX/NDSS/CCS thì nên coi môn học là giai đoạn 1 (đã có số liệu sơ bộ) và nộp vòng 2027 (CCS ~tháng 4/2027 nếu dự kiến đúng, hoặc USENIX 2028).

## 5. Đánh giá thẳng

- **Hướng A:** Đủ mới nhất, nhưng chỉ đạt hội nghị A nếu bộ thẩm định thật sự vượt các cách đơn giản (LLM-judge, fuzz thêm) trên PVBench **và** một tập thứ hai (PatchBench). PVBench và PatchBench ra năm 2026 và đã nêu rõ khoảng trống này nên scoop là rủi ro thật. Nếu kết quả chỉ ngang LLM-judge thì rơi xuống mức workshop/ASE tầm thường. Khả thi với tài nguyên: C/C++ build nặng là vấn đề lớn nhất.
- **Hướng B:** Chủ đề nóng, đóng góp phòng thủ có tiềm năng cho hội nghị bảo mật, nhưng vùng này đang bị lấp nhanh (nhiều bài từ tháng 6-10/2026) và tập đối kháng của P048/P050 chưa thấy tải được. Rủi ro scoop và đạo đức cao nhất.
- **Hướng C:** Đóng góp vừa phải, hợp ASE/ISSTA; bị chiếm một phần bởi 2608.17671. Không đủ mới cho USENIX/CCS.
- **Hướng D:** Chỉ hợp workshop/hội nghị tầm trung; hữu ích làm bước khởi động hoặc phụ lục cho A.
- Các bài P053 (TrickCatcher) và P033 (CVE-Bench): không có gap đủ để làm đề tài riêng; P053 chỉ đóng vai trò công cụ/ý tưởng vi sai cho Hướng A; P033 không có repo, nên bỏ.
- Cảnh báo chung: số liệu của PVBench, PatchBench ghi theo bản đã mở (có chỗ bảng/văn bản lệch). Tên mô hình trong PatchBench (ví dụ "GPT-5.6 Sol", "Claude Opus 4.8") được ghi lại đúng như trang; chưa kiểm chứng ngoài trang đó.

## 6. Phần chưa tra/chưa mở

- Phần cuối các trang HTML bị cắt (P046, P030, P032, P050, P049, PatchBench): có thể còn hạn chế/tương lai chưa đọc.
- Repo PVBench, PatchBench: chưa mở; chưa biết kích thước Docker, giấy phép, mức đầy đủ dữ liệu.
- SWEADV/SWExploit artifact: chưa thấy link tải.
- Danh sách trích dẫn đầy đủ của từng bài (Semantic Scholar/Google Scholar): chưa tra; các bài ở mục 2 là từ tìm kiếm theo chủ đề.
- CFP chính thức: CCS 2027, USENIX Security 2028, NDSS 2028, ICSE 2028, FSE 2028 (và ISSTA 2027 trang chính thức dạng CFP): chưa xác minh.
- Ghi chú: một số ID arXiv (2609.10548, 2611.31993) có ngày nộp hiển thị không khớp số ID; cần mở lại trước khi trích trong báo cáo.
