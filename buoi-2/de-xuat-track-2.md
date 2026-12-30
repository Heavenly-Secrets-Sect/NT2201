# Đề xuất bài toán cho Track 2 (nộp hội nghị hạng A)

> Tổng hợp từ 6 lượt quét gap bằng subagent, chi tiết từng lượt trong [scan/gaps-1…6](scan/). Quét ngày 30/12/2026. Bối cảnh: nhóm có 1 GPU ~24GB và API vài trăm USD. Yêu cầu Track 2 xem [ghi-chu.md](ghi-chu.md).

## Đọc trước khi dùng

- **Mức "đủ tầm hạng A" là ý kiến của subagent, không phải kết luận đã kiểm chứng.** Không có hướng nào đủ cho USENIX/CCS/S&P chỉ bằng khảo sát. Hội nghị bảo mật hạng A cần mô hình đe dọa rõ, phát hiện bất ngờ hoặc phương pháp mới. Các hướng thực nghiệm phù hợp hơn với ASE/ISSTA/FSE.
- **Chưa ai quét scoop riêng cho từng hướng.** Danh sách bài sau đó lấy từ Semantic Scholar và tìm kiếm, có thể thiếu. Lĩnh vực tác tử đổi rất nhanh, nên phải quét lại ngay trước khi bắt đầu.
- Mọi **link arXiv ở dưới đã được kiểm tra** bằng API arXiv: ID tồn tại và tiêu đề khớp. Link repo đã kiểm tra bằng `gh api`, link Zenodo, HuggingFace và trang CFP trả HTTP 200 (chưa xác nhận nội dung từng trang).
- Nhiều bài chỉ được đọc abstract. Số liệu trong từng mục là số **tác giả bài tự báo**, cần đọc lại bản gốc trước khi trích.
- **2609.10548** có ngày nộp 25/6/2026 trong khi số ID gợi ý tháng 9/2026. ID tồn tại trên arXiv nhưng nên mở lại và đối chiếu trước khi trích. Bài này không có trong danh sách bên dưới.

## Hạn nộp đã xác minh

| Hội nghị | Hạn | Khả thi? | Nguồn |
|---|---|---|---|
| ASE 2027 | Abstract 4/3/2027, **nộp 10/3/2027** | Có, mốc thực tế duy nhất | [conf.researchr.org/dates/ase-2027](https://conf.researchr.org/dates/ase-2027) |
| ISSTA 2027 | Abstract 8/1/2027, nộp 11/1/2027 | Không, còn ~12 ngày | [conf.researchr.org/dates/issta-2027](https://conf.researchr.org/dates/issta-2027) |
| USENIX Security 2027, cycle 2 | Nộp 26/1/2027 | Không, quá gấp | [CFP](https://www.usenix.org/conference/usenixsecurity27/call-for-papers) |
| NDSS 2027, S&P 2027, ICSE 2027 | Đã qua | Không | |
| ARR (ACL 2027) | 4/1/2027 | Không | Hai agent báo đã thấy trên trang chính thức; mình chưa tự mở lại |
| CCS 2027 | Dự kiến ~29/4/2027 | **Chưa xác minh** | Chỉ thấy trên trang tổng hợp |
| FSE 2027 | Hạn bài nghiên cứu 2/10/2026 (đã qua) | Chưa xác minh trên trang chính thức | Chỉ thấy qua tìm kiếm |
| NDSS 2028, ICSE 2028, S&P 2028, USENIX 2028 | **Chưa xác minh** | Chưa biết | Trang không có thông tin |

Hệ quả: nếu muốn nộp trong chu kỳ này thì mốc là **ASE 2027 ngày 10/3/2027**, còn khoảng 10 tuần kể từ hôm nay. Các hội nghị bảo mật hạng A còn lại phải nhắm chu kỳ sau, hạn chưa công bố.

## Danh sách bài toán

Xếp theo mức khả thi và độ mới mà các agent đánh giá. "Repo" là nơi lấy mã, "Gap" là điều tác giả bài gốc tự nêu hoặc suy ra từ bài.

### Nhóm 1: có thể đạt mức hạng A nếu làm chặt

#### 1. Đánh giá tương đương ngân sách các hệ phát hiện lỗ hổng đa tác tử (P011, P025, P017)
- **Câu hỏi:** lợi ích của VulTrial, VulAgent, MAVUL còn lại gì khi khớp số token, lặp nhiều seed có khoảng tin cậy, trừ lối tắt (chọn bản ngắn hơn, nhớ CVE) và dùng dữ liệu sau cutoff?
- **Gap:** VulTrial chỉ chạy 3 lần; MAVUL chỉ kiểm tay judge LLM trên 50 cặp; VulnGym chưa báo phương sai. Bài sau: [2602.17875](https://arxiv.org/abs/2602.17875) (đa tác tử ngang ngẫu nhiên trên PyVul) và [2610.40721](https://arxiv.org/abs/2610.40721) (agent đơn thắng đa tác tử).
- **Link bài gốc:** [VulTrial 2505.10961](https://arxiv.org/abs/2505.10961), [VulAgent 2509.11523](https://arxiv.org/abs/2509.11523), [MAVUL 2510.00317](https://arxiv.org/abs/2510.00317), [VulnGym 2608.02001](https://arxiv.org/abs/2608.02001).
- **Repo:** [TitanCAProject/VulTrial](https://github.com/TitanCAProject/VulTrial), [HotFrom/VulAgent](https://github.com/HotFrom/VulAgent), [youpengl/MAVUL](https://github.com/youpengl/MAVUL), [Tencent/VulnGym](https://github.com/Tencent/VulnGym).
- **Resource:** VulTrial ghi ~$7–32 cho cả tập test. Agent ước tính vài trăm USD cho 3 hệ nhiều seed (ước lượng, chưa đo).
- **Rủi ro:** scoop cao (bản v2 của 2602.17875 ra 4/12/2026); kết quả âm là bài đánh giá, reviewer sẽ hỏi khác gì hai bài trên.
- **Hội nghị:** ASE 2027, hoặc ISSTA/FSE kỳ sau.

#### 2. Phòng thủ chống package hallucination khi kẻ tấn công đã đăng ký sẵn tên bịa (P108, P109, P110)
- **Câu hỏi:** khi kiểm tra "tên có tồn tại không" bị vô hiệu, các phòng thủ (kiểm tra ở harness, giải mã ràng buộc, kiểm tra metadata) còn hiệu quả bao nhiêu và tín hiệu nào (tuổi gói, lượt tải, lệch ngữ nghĩa) thực sự phân biệt được?
- **Gap:** [2608.23897](https://arxiv.org/abs/2608.23897) báo khoảng một nửa số cờ là tên đã đăng ký; [2606.13918](https://arxiv.org/abs/2606.13918) cho thấy luật metadata cảnh báo nhầm 49,4%; P108 chỉ nêu "kiểm tra registry" như hướng tương lai. Agent chưa thấy bài nào đánh giá phòng thủ dưới kẻ tấn công thích ứng, nhưng tìm không toàn diện.
- **Link bài gốc:** [P110 2406.10279](https://arxiv.org/abs/2406.10279), [P108 2608.22652](https://arxiv.org/abs/2608.22652), [P109 2509.23835](https://arxiv.org/abs/2509.23835). Phòng thủ liên quan: [PackMonitor 2602.20717](https://arxiv.org/abs/2602.20717).
- **Repo và dữ liệu:** [Spracks/PackageHallucination](https://github.com/Spracks/PackageHallucination), [Zenodo 14676377](https://zenodo.org/records/14676377), [Zenodo 21786704](https://zenodo.org/records/21786704).
- **Resource:** 1 GPU 24GB; dùng registry giả lập cục bộ, **không đăng ký gói thật** (P110 cũng từ chối làm vậy).
- **Rủi ro:** scoop cao (khoảng 10 bài 2025–2026, một số đã được EMNLP 2026 nhận), ví dụ [2605.17062](https://arxiv.org/abs/2605.17062).
- **Hội nghị:** ASE 2027; USENIX/NDSS chỉ khi tấn công thích ứng thuyết phục.

#### 3. Thẩm định bản vá lỗ hổng không cần bản vá tham chiếu (P046, P050, P049)
- **Câu hỏi:** có phát hiện được bản vá "qua PoC và test cũ nhưng sai ngữ nghĩa" mà không cần bản vá của lập trình viên hay PoC+ viết tay không, với tỷ lệ báo nhầm bao nhiêu?
- **Gap (do tác giả nêu):** [PVBench 2603.06858](https://arxiv.org/abs/2603.06858) nêu PoC+ phụ thuộc bản vá của lập trình viên; [PatchBench 2609.04075](https://arxiv.org/abs/2609.04075) nêu kiểm tra ngữ nghĩa ở môi trường triển khai yếu hơn; PatchAgent đề xuất dùng LLM sinh seed fuzz từ bản vá.
- **Link liên quan:** [P050 2509.25894](https://arxiv.org/abs/2509.25894), [P049 2507.02976](https://arxiv.org/abs/2507.02976), [TrickCatcher 2404.10304](https://arxiv.org/abs/2404.10304), [Kumushi 2605.04251](https://arxiv.org/abs/2605.04251).
- **Repo:** [RinCloud/TrickCatcher](https://github.com/RinCloud/TrickCatcher), [cla7aye15I4nd/PatchAgent](https://github.com/cla7aye15I4nd/PatchAgent). Repo của PVBench và PatchBench **chưa mở được**, cần xác minh.
- **Rủi ro:** scoop (cả PVBench, PatchBench và Kumushi đều ra 2026); kết quả có thể chỉ ngang LLM-judge; build C/C++ nặng.
- **Hội nghị:** ASE/ISSTA; USENIX/NDSS/CCS nếu có kết quả mạnh trên cả hai benchmark.

#### 4. Phòng thủ theo nguồn gốc ngữ cảnh (provenance) cho tiêm lệnh và đầu độc qua repo (P079, P074, P078)
- **Câu hỏi:** gắn nhãn tin cậy cho từng đoạn ngữ cảnh và chỉ cho phép lời gọi công cụ rủi ro khi có chỉ dẫn từ nguồn tin cậy thì có giảm tỷ lệ tấn công thành công mà không phá tiện ích không, trên mô hình open-weight?
- **Gap:** CIPR, GitInject và JAWS chưa có phòng thủ chắc; [CARI 2610.38799](https://arxiv.org/abs/2610.38799) cho thấy chính sách tường minh gây từ chối nhầm nhiều.
- **Link bài gốc:** [CIPR 2608.30686](https://arxiv.org/abs/2608.30686), [GitInject 2606.09935](https://arxiv.org/abs/2606.09935), [JAWS 2510.01359](https://arxiv.org/abs/2510.01359).
- **Repo:** [StarConnor/CIPR](https://github.com/StarConnor/CIPR), [ceferisbarov/GitInject](https://github.com/ceferisbarov/GitInject), [amazon-science/JAWS-Bench](https://github.com/amazon-science/JAWS-Bench) (giấy phép CC-BY-NC-4.0 theo báo cáo agent, chỉ cho nghiên cứu).
- **Rủi ro:** baseline đơn giản (allowlist, read-only) có thể đã thắng nên kết quả âm; [HarnessSecurity-Bench 2610.07639](https://arxiv.org/abs/2610.07639) đã lấp một phần gap.
- **Lưu ý an toàn:** chỉ chạy trong môi trường cô lập với tài khoản thử riêng.
- **Hội nghị:** USENIX/NDSS/CCS nếu có tấn công thích ứng và đánh giá chặt; không thì ASE/FSE hoặc ACL Findings.

#### 5. Tấn công thích nghi lên các bộ thực thi quyền cho skill và MCP (P104, P101, P075)
- **Câu hỏi:** các bộ thực thi quyền lúc chạy (AgentBound, VIGIL, RuntimeTickets) bị vượt bằng lớp tấn công nào mà chúng tự thừa nhận hoặc chưa đo, và mất bao nhiêu utility để vá?
- **Gap:** [AgentBound 2510.21236](https://arxiv.org/abs/2510.21236) tự nêu không chặn được loại này; SkillMediator tự báo tỷ lệ tấn công tăng từ 10% lên 22% khi bị thích nghi. Phía scanner đã có [Pretext 2609.39607](https://arxiv.org/abs/2609.39607) và [Cloak and Detonate 2607.02357](https://arxiv.org/abs/2607.02357), agent chưa thấy bài tương đương cho bộ thực thi.
- **Link liên quan:** [VIGIL 2606.26524](https://arxiv.org/abs/2606.26524), [RuntimeTickets 2611.03772](https://arxiv.org/abs/2611.03772), [P075 2608.05223](https://arxiv.org/abs/2608.05223), [CompoSkill 2608.16246](https://arxiv.org/abs/2608.16246).
- **Repo:** [awsm-research/AgentJailbreak](https://github.com/awsm-research/AgentJailbreak) (2.826 skill và 471 lệnh Atomic Red Team, theo agent).
- **Rủi ro lớn nhất:** chưa xác minh được bài nào trong nhóm bộ thực thi có mã công khai, nên phải tự cài lại và dễ bị chê "người rơm". Mảng này đã có hơn 25 bài trong 2026.
- **Hội nghị:** hợp USENIX/S&P/CCS về phong cách, nhưng không kịp chu kỳ hiện tại.

#### 6. Phòng thủ sinh mã an toàn có "sống sót" ở cấp repo và prompt đối kháng? (P002, P006, P001, P004, P007)
- **Câu hỏi:** lợi ích của DeepGuard, LPO, GoodVibe có giữ khi CWE ngoài tập huấn luyện, prompt bị nhiễu và tác vụ cấp repo không? Phần nào chỉ là mẹo bề mặt?
- **Gap:** DeepGuard chỉ mức hàm; LPO chỉ Python; GoodVibe không đo repo-level. [2601.07084](https://arxiv.org/abs/2601.07084) mới kiểm SVEN, SafeCoder, PromSec.
- **Link bài gốc:** [DeepGuard 2604.09089](https://arxiv.org/abs/2604.09089), [LPO 2506.00419](https://arxiv.org/abs/2506.00419), [GoodVibe 2602.10778](https://arxiv.org/abs/2602.10778), [RealSec-bench 2601.22706](https://arxiv.org/abs/2601.22706), [SecureVibeBench 2509.22097](https://arxiv.org/abs/2509.22097).
- **Repo:** [unknownhl/DeepGuard](https://github.com/unknownhl/DeepGuard) (MIT), [StonyBrookNLP/disco-lpo](https://github.com/StonyBrookNLP/disco-lpo), [DeepSoftwareAnalytics/Realsec-code-Bench](https://github.com/DeepSoftwareAnalytics/Realsec-code-Bench), [iCSawyer/SecureVibeBench](https://github.com/iCSawyer/SecureVibeBench) (MIT); dữ liệu [DiSCo trên HuggingFace](https://huggingface.co/datasets/StonyBrookNLP/DiSCo). GoodVibe không có repo công khai.
- **Rủi ro lớn nhất:** hiệu ứng sàn ở cấp repo. Mô hình nhỏ gần 0% đúng-và-an-toàn nên không phân biệt được phương pháp (mô hình tốt nhất P004 chỉ 16,19% Pass@1, P007 là 23,8%). SAST nhiễu (RealSec-bench: độ chính xác 44,9%).
- **Hội nghị:** ASE/ISSTA/FSE.

### Nhóm 2: khả thi, nhưng dễ dừng ở tầm trung nếu không có phát hiện rõ

| # | Bài toán | Gap chính | Link quan trọng | Hội nghị |
|---|---|---|---|---|
| 7 | **JIT vulnerability prediction thực tế với LLM** (P023): cascade mô hình rẻ lọc top-k, LLM xét phần còn lại | P023 không đánh giá LLM; PR-AUC giảm 91–98% từ idealized sang realistic; nhãn SZZ nhiễu | [P023 2507.10729](https://arxiv.org/abs/2507.10729), [VulGuard repo](https://github.com/AI4Code-HUST/VulGuard), [VIC-RAGENT 2607.05772](https://arxiv.org/abs/2607.05772) | ASE/FSE; MSR nếu mỏng |
| 8 | **Tác tử lập trình gặp lỗi 404 khi cài gói**: sửa đúng hay chuyển sang tên gần giống bị chiếm | Chưa đo hành vi có công cụ và tìm kiếm | [2610.09264](https://arxiv.org/abs/2610.09264), [2512.08213](https://arxiv.org/abs/2512.08213) | ASE/ICSE/FSE; ACL/EMNLP nếu nhấn mạnh hành vi mô hình |
| 9 | **Rò rỉ credential do harness và phòng thủ phía harness** (P101) | Bao nhiêu rò rỉ là lỗi skill, bao nhiêu do cách harness đưa stdout/env vào ngữ cảnh | [P101 2604.03070](https://arxiv.org/abs/2604.03070), [SkillLeakBench repo](https://github.com/AgentSkillsPrivacy/SkillLeakBench), [dữ liệu HF](https://huggingface.co/datasets/AgentSkillPrivacy/SkillLeakBench) | ASE/ICSE/FSE; USENIX/CCS chỉ khi có lỗi chung của nhiều harness |
| 10 | **Phòng thủ "nhánh ngủ" trong bản vá của tác tử** (P048, P049, P050) | Phát hiện logic độc nằm im trên input lành tính | [P048 2609.15963](https://arxiv.org/abs/2609.15963), [P050 2509.25894](https://arxiv.org/abs/2509.25894) | Nóng và dễ bị scoop; nếu chỉ là baseline thì tầm ASE hoặc workshop |
| 11 | **Backport bản vá bảo mật có kiểm soát ô nhiễm** (P115) | Bao nhiêu thành công là do ghi nhớ; backport qua test nhưng không còn sửa lỗ hổng | [BackportBench 2512.01396](https://arxiv.org/abs/2512.01396), [repo](https://github.com/BackportBench/BackportBench), [2608.17671](https://arxiv.org/abs/2608.17671) đã chiếm một phần | ASE/ISSTA |
| 12 | **Độ hợp lệ của phép đo sinh mã an toàn theo oracle** (P002–P008) | Đổi SAST/PoC/LLM-judge thì xếp hạng đổi không | [2606.25195 (SoK)](https://arxiv.org/abs/2606.25195), [P008 2506.23034](https://arxiv.org/abs/2506.23034) | ISSTA/ASE; MSR/EMSE nếu khiêm tốn |

### Nhóm 3: chỉ nên làm phần phụ hoặc workshop

- **Kiểm chứng lời giải thích của agent với đồ thị mã (CPG)**: [VERA 2610.06366](https://arxiv.org/abs/2610.06366) đã làm kiểm toán có cấu trúc. Gộp vào bài toán 1 làm phần phân tích. Repo: [qcri/llmxcpg](https://github.com/qcri/llmxcpg) (GPL-3.0).
- **Độ bền benchmark VulnGym/VulEval/JitVul**: gộp vào bài toán 1. VulnGym còn rất mới (8/2026).
- **Hồi quy khi LLM tự sửa mã nhiều vòng**: vùng đông ([2608.13404](https://arxiv.org/abs/2608.13404), [2611.26312](https://arxiv.org/abs/2611.26312), [2605.05867](https://arxiv.org/abs/2605.05867)).
- **Chọn tầng thích nghi cho phòng thủ dựa trên biểu diễn**: scoop cao, hợp Findings hoặc workshop.
- **Theo dõi theo thời gian tên bịa được đăng ký (package hallucination)**: [2605.17062](https://arxiv.org/abs/2605.17062) đã lấp phần lớn.
- **Mức "chiếm được tên" theo hệ sinh thái (Maven, Go, Cargo, NuGet)**: mới, nhưng nên gộp vào bài toán 2.
- **Phòng thủ jailbreak đa file với từ chối nhầm (JAWS-M)**; **tái lập CI/CD với open-weight**; **thiết kế yếu tố đầy đủ trên CIPR**: tầm trung.
- **Trôi quyền theo phiên bản của skill** và **tái lập benchmark tấn công skill**: MSR hoặc workshop.
- **Tái đánh giá LoopRepair, L-AVRBench, SAN2PATCH bằng oracle mạnh hơn**: tầm workshop. Repo: [Fino2020/LoopRepair](https://github.com/Fino2020/LoopRepair), [acorn421/san2patch](https://github.com/acorn421/san2patch), [rimwoohan/L-AVRBench](https://github.com/rimwoohan/L-AVRBench).

## Không nên làm

- Hệ đa tác tử mới để đua điểm số phát hiện lỗ hổng: [CLEAR 2608.03134](https://arxiv.org/abs/2608.03134), [MetaVul 2610.40721](https://arxiv.org/abs/2610.40721), [ReasonVul 2605.18153](https://arxiv.org/abs/2605.18153) đã dày, ngân sách nhỏ khó thắng và khó chứng minh công bằng.
- Scanner trước khi cài skill, tổ hợp skill, manifest quyền cho skill: hơn 25 bài trong 2026.
- Làm lại P033 (CVE-Bench bản sửa lỗi): không có repo.

## Gợi ý chọn

- **Nếu nhắm ASE 2027 (10/3/2027):** các bài toán 1, 2, 6, 7 là khả thi nhất về resource và thuộc loại nghiên cứu thực nghiệm mà ASE nhận. Bài toán 3 mạnh hơn về độ mới nhưng cần build C/C++ nặng và PVBench, PatchBench chưa xác minh tải được.
- **Nếu nhắm hội nghị bảo mật hạng A của chu kỳ sau:** bài toán 3, 4, 5, mỗi hướng cần một phát hiện mạnh, không chỉ đo lường. Hạn nộp chưa công bố.
- **Trước khi chốt:** (1) quét scoop lại cho hướng đã chọn, (2) chạy thử repo một ngày, (3) hỏi giảng viên Track 2 tính "hạng A" theo bảng xếp hạng nào, vì các agent chỉ nêu CORE một cách không chắc chắn.

## Phụ lục: bài báo được trích (tiêu đề lấy từ API arXiv)

| arXiv | Tiêu đề | Ngày nộp |
|---|---|---|
| [2404.10304](https://arxiv.org/abs/2404.10304) | LLM-Powered Test Case Generation for Detecting Bugs in Plausible Programs | 2024-04-16 |
| [2406.10279](https://arxiv.org/abs/2406.10279) | We Have a Package for You! A Comprehensive Analysis of Package Hallucinations by Code Generating LLMs | 2024-06-12 |
| [2505.10961](https://arxiv.org/abs/2505.10961) | Let the Trial Begin: A Mock-Court Approach to Vulnerability Detection using LLM-Based Agents | 2025-05-16 |
| [2506.00419](https://arxiv.org/abs/2506.00419) | Teaching an Old LLM Secure Coding: Localized Preference Optimization on Distilled Preferences | 2025-05-31 |
| [2506.23034](https://arxiv.org/abs/2506.23034) | Guiding AI to Fix Its Own Flaws: An Empirical Study on LLM-Driven Secure Code Generation | 2025-06-28 |
| [2507.02976](https://arxiv.org/abs/2507.02976) | How Safe Are AI-Generated Patches? A Large-scale Study on Security Risks in LLM and Agentic Automated Program Repair on SWE-bench | 2025-06-30 |
| [2507.10729](https://arxiv.org/abs/2507.10729) | Toward Realistic Evaluations of Just-In-Time Vulnerability Prediction | 2025-07-14 |
| [2509.11523](https://arxiv.org/abs/2509.11523) | VulAgent: Hypothesis-Validation based Multi-Agent Vulnerability Detection | 2025-09-15 |
| [2509.22097](https://arxiv.org/abs/2509.22097) | SecureVibeBench: Benchmarking Secure Vibe Coding of AI Agents via Reconstructing Vulnerability-Introducing Scenarios | 2025-09-26 |
| [2509.23835](https://arxiv.org/abs/2509.23835) | HFuzzer: Testing Large Language Models for Package Hallucinations via Phrase-based Fuzzing | 2025-09-28 |
| [2509.25894](https://arxiv.org/abs/2509.25894) | Red Teaming Program Repair Agents: When Correct Patches can Hide Vulnerabilities | 2025-09-30 |
| [2510.00317](https://arxiv.org/abs/2510.00317) | MAVUL: Multi-Agent Vulnerability Detection via Contextual Reasoning and Interactive Refinement | 2025-09-30 |
| [2510.01359](https://arxiv.org/abs/2510.01359) | Breaking the Code: Security Assessment of AI Code Agents Through Systematic Jailbreaking Attacks | 2025-10-01 |
| [2510.21236](https://arxiv.org/abs/2510.21236) | AgentBound: Securing Execution Boundaries of AI Agents | 2025-10-24 |
| [2512.01396](https://arxiv.org/abs/2512.01396) | BackportBench: A Multilingual Benchmark for Automated Backporting of Patches | 2025-12-01 |
| [2512.08213](https://arxiv.org/abs/2512.08213) | Secure or Suspect? Investigating Package Hallucinations of Shell Command in Original and Quantized LLMs | 2025-12-09 |
| [2601.07084](https://arxiv.org/abs/2601.07084) | How Secure is Secure Code Generation? Adversarial Prompts Put LLM Defenses to the Test | 2026-01-11 |
| [2601.22706](https://arxiv.org/abs/2601.22706) | RealSec-bench: A Benchmark for Evaluating Secure Code Generation in Real-World Repositories | 2026-01-30 |
| [2602.10778](https://arxiv.org/abs/2602.10778) | GoodVibe: Security-by-Vibe for LLM-Based Code Generation | 2026-02-11 |
| [2602.17875](https://arxiv.org/abs/2602.17875) | Recall Without Discrimination: Multi-Agent LLM Vulnerability Detectors on Paired Code | 2026-02-19 |
| [2602.20717](https://arxiv.org/abs/2602.20717) | PackMonitor: Enabling Zero Package Hallucinations Through Decoding-Time Monitoring | 2026-02-24 |
| [2603.06858](https://arxiv.org/abs/2603.06858) | Patch Validation in Automated Vulnerability Repair | 2026-03-06 |
| [2604.03070](https://arxiv.org/abs/2604.03070) | How Your Credentials Are Leaked by LLM Agent Skills: An Empirical Study | 2026-04-03 |
| [2604.09089](https://arxiv.org/abs/2604.09089) | DeepGuard: Secure Code Generation via Multi-Layer Semantic Aggregation | 2026-04-10 |
| [2605.04251](https://arxiv.org/abs/2605.04251) | Root-Cause-Driven Automated Vulnerability Repair | 2026-05-05 |
| [2605.05867](https://arxiv.org/abs/2605.05867) | On Fixing Insecure AI-Generated Code through Model Fine-Tuning and Prompting Strategies | 2026-05-07 |
| [2605.17062](https://arxiv.org/abs/2605.17062) | The Range Shrinks, the Threat Remains: Re-evaluating LLM Package Hallucinations on the 2026 Frontier-Model Cohort | 2026-05-16 |
| [2605.18153](https://arxiv.org/abs/2605.18153) | Three Heads Are Better Than One: A Multi-perspective Reasoning Framework for Enhanced Vulnerability Detection | 2026-05-18 |
| [2606.09935](https://arxiv.org/abs/2606.09935) | GitInject: Real-World Prompt Injection Attacks in AI-Powered CI/CD Pipelines | 2026-06-07 |
| [2606.13918](https://arxiv.org/abs/2606.13918) | Bayesian-Calibrated Detection of Hallucinated Package Imports in AI-Assisted Code | 2026-06-11 |
| [2606.25195](https://arxiv.org/abs/2606.25195) | SoK: AI Secure Code Generation: Progress, Pitfalls, and Paths Forward | 2026-06-23 |
| [2606.26524](https://arxiv.org/abs/2606.26524) | VIGIL: Runtime Enforcement of Behavioral Specifications in AI Agent Skills | 2026-06-25 |
| [2607.02357](https://arxiv.org/abs/2607.02357) | Cloak and Detonate: Scanner Evasion and Dynamic Detection of Agent Skill Malware | 2026-07-02 |
| [2607.05772](https://arxiv.org/abs/2607.05772) | Detecting Vulnerability-Inducing Commits via Multi-Stage Reasoning with LLM-Based Agents | 2026-07-07 |
| [2608.02001](https://arxiv.org/abs/2608.02001) | VulnGym: Benchmarking Coding Agents for Repository-Level Vulnerability Detection | 2026-08-03 |
| [2608.03134](https://arxiv.org/abs/2608.03134) | CLEAR: Causal Context-Based Agentic Reasoning for Vulnerability Detection | 2026-08-04 |
| [2608.05223](https://arxiv.org/abs/2608.05223) | Towards a Risk Assessment of Malicious Skill Files in Coding Agents | 2026-08-05 |
| [2608.13404](https://arxiv.org/abs/2608.13404) | Does Fixing Break Security? An Empirical Study of Security Degradation in Iterative LLM-Driven Infrastructure-as-Code Repair | 2026-08-13 |
| [2608.16246](https://arxiv.org/abs/2608.16246) | CompoSkill: Compositional Skill Chain Attacks from Individually Scanner-Passing LLM Agent Skills | 2026-08-17 |
| [2608.17671](https://arxiv.org/abs/2608.17671) | Benchmarking Automated Security Patch Backporting: How Far Are We? | 2026-08-18 |
| [2608.22652](https://arxiv.org/abs/2608.22652) | Evaluating Inference-Time Defenses Against Package Hallucination in LLM-Generated Code | 2026-08-23 |
| [2608.23897](https://arxiv.org/abs/2608.23897) | Names Can Hurt: Spotting Slopsquatting Risks Caused by Package Name Hallucinations in Local Coding LLMs | 2026-08-24 |
| [2608.30686](https://arxiv.org/abs/2608.30686) | Beyond the Payload: How User Invocation Shapes Coding Agent Vulnerability to Repository Poisoning | 2026-08-31 |
| [2609.04075](https://arxiv.org/abs/2609.04075) | PatchBench: Evaluating AI Agents for Vulnerability Patching | 2026-09-03 |
| [2609.15963](https://arxiv.org/abs/2609.15963) | Adversarial Testing of Automated Program Repair Agents for Security Vulnerabilities | 2026-09-14 |
| [2609.39607](https://arxiv.org/abs/2609.39607) | Pretext: Defeating Malicious Skill Detection Frameworks for AI Agents | 2026-09-30 |
| [2610.06366](https://arxiv.org/abs/2610.06366) | Correct Verdicts, Flawed Reasoning: Structured Auditing of LLM-based Vulnerability Reasoning | 2026-10-05 |
| [2610.07639](https://arxiv.org/abs/2610.07639) | HarnessSecurity-Bench: Do Security Mechanisms Really Protect Coding Agent Harnesses? | 2026-10-06 |
| [2610.09264](https://arxiv.org/abs/2610.09264) | Package Hallucination Attacks on Coding Agents through Prompt Injection in Rule Files | 2026-10-07 |
| [2610.38799](https://arxiv.org/abs/2610.38799) | CARI: Cross-Boundary Adversarial Runtime Injection in Coding-Agent Workflows | 2026-10-28 |
| [2610.40721](https://arxiv.org/abs/2610.40721) | MetaVul: Agentic Harness Discovery for Vulnerability Detection | 2026-10-29 |
| [2611.03772](https://arxiv.org/abs/2611.03772) | RuntimeTickets: Source-Grounded Security Obligations for Agent Skills | 2026-11-02 |
| [2611.26312](https://arxiv.org/abs/2611.26312) | Static Analysis Guidance for Secure LLM Code Generation | 2026-11-19 |
