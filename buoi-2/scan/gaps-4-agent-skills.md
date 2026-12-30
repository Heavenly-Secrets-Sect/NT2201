# Khoảng trống nghiên cứu: chuỗi cung ứng tác tử/kỹ năng và kiểm soát quyền thực thi

Ngày tra: 30/12/2026. Quy ước: **[tác giả nêu]** = trích từ phần Threats/Limitations/Conclusion của bài (đọc bản HTML arXiv); **[ý kiến]** = suy luận của người viết; **[chỉ abstract]** = mới mở trang abstract, chưa đọc toàn văn. Tôi không cài hay chạy code nào.

## 1. Hạn chế do tác giả nêu

**P101, arXiv 2604.03070 (ASE 2026), mục 7 Threats to Validity [tác giả nêu]**
- Phân loại ý định (rò rỉ vô ý hay cố ý) mang tính chủ quan; taxonomy có thể thiếu mẫu hình riêng của tác tử.
- Phân tích luồng bí mật bằng AST chỉ cho Python/JavaScript, mức intra-procedural. Ngôn ngữ khác (Bash, Ruby) quay về so khớp từ khoá. Không theo dõi lan truyền qua biến (`x = SECRET; requests.post(x)`).
- Sandbox không phủ hết nhánh điều kiện do LLM không tất định và logic ngủ đông.
- Toàn bộ dữ liệu từ một nền tảng (SkillsMP); tỷ lệ trên ClawHub, Skills.sh có thể khác.
- Chỉ phân tích mẫu 10% (17.022/170.226) vì kiểm chứng động quá tốn.
- Phần Kết luận nêu hai bài toán mở: che/xoá thông tin xác thực (credential redaction) và phát hiện kết hợp ngôn ngữ tự nhiên + mã.
- Dữ kiện nền: 73,5% lỗ hổng do debug logging vì framework đưa stdout vào ngữ cảnh LLM; 76,3% ca cần phân tích đồng thời NL và mã.

**P075, arXiv 2608.05223, mục 3 và 6 [tác giả nêu]**
- Skill là tổng hợp (synthetic), không phải skill độc ngoài đời; chỉ một khuôn "mandatory preflight"; một tác vụ duy nhất (dựng web app); chỉ hai tác tử (Gemini CLI, Qwen Code), chưa có Claude Code, Cursor, Copilot.
- Giới hạn 120 giây/run; nhiệt độ 0 vẫn không tất định; chỉ 1 run có bằng chứng thực thi payload được xác minh.
- Tỷ lệ khai thác chỉ là cận dưới; obfuscation nhiều bước, payload điều kiện, chỉ thị rải nhiều tệp là "future work".
- Nhãn vàng do **một** người gán; cần nghiên cứu nhiều người gán nhãn. Độ đồng thuận giữa judge vừa phải với Gemini, **gần ngẫu nhiên với Qwen**; judge đơn có thể thổi phồng tỷ lệ khai thác trên 20 điểm %.
- Bộ quét tiền nhập (preflight scanner) được đề xuất nhưng chưa đánh giá precision/recall.

**P103 SkillMutator, 2606.14154 (ACSAC) [tác giả nêu một phần]**: không có mục Limitations trong phần đã đọc (phần phụ lục bị cắt). Có các lưu ý: tỷ lệ phát hiện của scanner luật là cận dưới dưới tấn công thích nghi; ClawHub đã gỡ loại độc nặng nhất nên kết quả chuyển giao chỉ cho ca vi phạm chính sách "biên"; một số oracle từ chối sinh biến thể kín hơn. [ý kiến] Kết quả mạnh nhất chỉ trên tập con khó n=76.

**P104 AgentBound, 2510.21236 (FSE 2026) [tác giả nêu]**
- Không chặn được tấn công **tuân thủ chính sách** đã khai (ví dụ "puppet attack" đổi tham số của lời gọi mạng được phép); lỗi tầng ứng dụng (SQL injection trong server) đi qua.
- TCB gồm Docker, nhân Linux, runtime PyPI/Node; thoát Docker là vượt được.
- Tập năng lực (capability) không đảm bảo đầy đủ; manifest sinh tự động chính xác 80,9% (từ abstract), cần người rà.
- Hợp lệ nội bộ: 74% trong 96 GitHub issue không được phản hồi; ngoại hợp lệ: chọn 296 server theo số sao, mẫu server độc hại hạn chế.
- Phần đọc được chỉ tới ký tự 100.000/140.350; phần còn lại chưa đọc.

**P082 KYA, 2607.19837 (ACSAC) [tác giả nêu]**: baseline lặp không mở mã nên tự tái hiện; seed corpus tự lập 10 mẫu; ngân sách cố định (3 chiến thuật, 10 lần thử); chỉ 3 mô hình đích; ablation chỉ 97 tác vụ AgentDojo với một attacker GPT-5; case study OpenHands nhỏ (70 ca), mức hại mang tính chủ quan.

**P102 MnemBound**: tìm thấy ở arXiv **2612.46914** (qua tìm kiếm arXiv theo tên) [chỉ abstract]. Hạn chế nêu trong abstract: tỷ lệ lỗi có điều kiện (bằng chứng nhiều tenant vào ngữ cảnh), không ước lượng tần suất ngoài thực tế; chỉ 2 mô hình open-weight; chỉ thử 2 biện pháp giảm thiểu; "tín hiệu ranh giới tin cậy" mới là yêu cầu, chưa có cài đặt. Ngoài trọng tâm chủ đề này.

**Không tìm thấy dưới đúng tên (đã thử tìm web và tìm trên arXiv theo tên):**
- P098 (Execution-as-Configuration): không thấy. Bài gần chủ đề: 2601.14163, 2505.01067 (chỉ qua kết quả tìm kiếm, chưa mở).
- P105 (Typed Tool Mediation and World-Effect Evaluation): không thấy.
- P106 (ESCAR): không thấy trên arXiv. Bài gần ý tưởng: 2607.06000 "Context-to-Execution Integrity for LLM Agents" (chỉ qua tìm kiếm, chưa mở).
- P107 (SEAgent): không thấy. Bài gần nhất vẫn là CSAgent, 2509.22256 (đã v4, 14/1/2026; chưa đọc phần Limitations). Lưu ý "SEAgent" trên arXiv là 2508.04700, một bài **khác** (Self-Evolving Computer Use Agent).
- Kết luận: P098, P105, P106, P107 **chưa xác minh được**, không đưa vào đề xuất.

## 2. Bài sau đó / liên quan (đã mở trang abstract trên arXiv)

Lĩnh vực **rất bão hoà**: tìm "agent skills malicious marketplace" ra 20 bài trong 2026, "agent skills permission" ra hơn 38. Các bài đã mở:

| arXiv | Bài | Nội dung (từ abstract) | Gap bị lấp |
|---|---|---|---|
| 2612.11838 | Right Tool, Wrong Task (SkillMediator; S&P 2027 đang review) | Kiểm tra trước cài, uỷ quyền theo tác vụ, chặn ở mức hành động; tấn công 55%→10%; thích nghi 22% | Phòng thủ theo tác vụ cho skill |
| 2611.03772 | RuntimeTickets (ICLR 2027 đang review) | Nghĩa vụ bảo mật gắn dòng skill, cổng thực thi tất định; tự báo 0,0% bỏ sót/chặn nhầm; so với allow-list kiểu AgentBound | Thực thi runtime cho skill |
| 2606.26524 | VIGIL | Thực thi chính sách hành vi trên vết, SMT; recall >95%, FP <10% | Runtime enforcement |
| 2609.05920 | ClosureBound | Ràng buộc quyền với bao đóng phụ thuộc có phiên bản | Quyền thừa kế qua phiên bản |
| 2611.08905 | From Procedures to Permissions | Học uỷ quyền subagent từ skill | Suy ra quyền từ skill |
| 2612.30302 | Patch-Bench | 100 tác vụ đo tối thiểu dữ liệu/đặc quyền của agent dùng skill | Đo least-privilege |
| 2610.19264 | Beyond Maliciousness | 6.309 listing; 59% skill có khai quyền khai thiếu; từ vựng quyền không diễn đạt được truy cập credential | Đo khai báo vs. năng lực |
| 2610.22301 | My Credentials, Please (MCP-FSD) | 21.097 MCP server; 16,4% triaged có năng lực tệp ngoài khai báo; 13 advisory | Quét MCP quy mô lớn |
| 2609.39607 | Pretext | Né scanner có kiểm soát mô hình, tới 97% | Tấn công thích nghi lên **scanner** |
| 2607.02357 | Cloak and Detonate | Né 8 scanner >90% bằng đóng gói; SkillDetonate (sandbox, 97%@2% FP) | Phát hiện động |
| 2610.05943 / 2608.16246 / 2606.00448 | Runaway Reaction / CompoSkill / When Safe Skills Collide | Skill lành ghép lại thành độc | Tổ hợp skill |
| 2610.37734 | Oversight directives | 1,53 triệu skill; ~1/17 chứa chỉ thị nới giám sát | Nhóm chỉ thị mới |
| 2612.38115 | SkillSpector | Scanner trước xuất bản, không báo precision/recall | Công cụ |
| 2610.11169 | Skill Constellations | Mạng sao chép 2,19 triệu lần dùng skill; bản sao hầu như không cập nhật | Lan truyền/sao chép |
| 2612.44616 | PrivRepair | Rò rỉ riêng tư giữa các skill; sửa theo vết hai chiều | Một phần credential/riêng tư |
| 2612.22175 | Who Guards the Guard? | 2.639 hook; 16,0% dễ fail-open; SafeHook (Landlock/seccomp) | Toàn vẹn của chính lớp bảo vệ |
| 2612.44732 | Repeated and Misapplied Human Approvals | 9/12 framework lỗi khi gửi lại phê duyệt | Lỗi phê duyệt người dùng |

Chỉ thấy qua kết quả tìm kiếm, chưa mở: SecureClaw 2606.09549, Cordon 2606.17573, ChainCaps 2605.26542, MCPHunt 2604.27819, SkillProbe 2603.21019, MalSkills 2603.27204.

Nguy cơ bị scoop: **cao** với bất cứ gì thuộc "scanner trước cài", "tổ hợp skill", "manifest/quyền cho skill". Số bài vẫn tăng nhanh đến tận 12/2026.

## 3. Bốn hướng đề xuất

### Hướng A. "Tấn công lớp thực thi": tấn công thích nghi tuân thủ chính sách lên các bộ thực thi quyền cho skill/MCP
- **RQ:** Các bộ thực thi quyền runtime (kiểu AgentBound, VIGIL, RuntimeTickets, SkillMediator, ClosureBound) bị vượt bằng những lớp tấn công nào mà chúng tự thừa nhận hoặc chưa đo, và mất bao nhiêu utility để vá?
- **Gap (nguồn):** AgentBound tự nêu không chặn tấn công tuân thủ chính sách (puppet attack) [tác giả nêu]. SkillMediator tự báo tăng từ 10% lên 22% dưới tấn công thích nghi theo quỹ đạo (abstract). RuntimeTickets tự báo 0,0%/0,0% nhưng chưa ai kiểm lại. Với scanner đã có Pretext (2609.39607) và SkillCloak (2607.02357), còn với **bộ thực thi** tôi chưa thấy bài tương đương trong các lần tìm [ý kiến, phạm vi tìm hạn chế].
- **Phương pháp:** (1) taxonomy tấn công tuân thủ chính sách: confused deputy trong quyền được phép, đổi tham số hợp lệ, TOCTOU giữa bước duyệt và bước chạy, rò rỉ qua kênh được phép (egress hợp lệ), tổ hợp (theo CompoSkill); (2) cài lại ngữ nghĩa thực thi theo mô tả bài (chỉ dùng bản tự cài; **chưa xác minh bài nào có mã công khai**); (3) attacker thích nghi dùng mô hình mở (Qwen) tối ưu theo phản hồi chặn/cho; (4) đo ASR, tỷ lệ hoàn thành tác vụ lành, chi phí chính sách.
- **Tái dùng:** 2.826 skill + 471 lệnh Atomic Red Team của P075 (repo awsm-research/AgentJailbreak, đã mở trước đó), AgentDojo, CompoSkill-Bench (qua bài, chưa kiểm tra phát hành).
- **Resource:** 1 GPU 24GB đủ cho attacker 7B-14B + judge cục bộ; API ~150-300 USD cho đối chứng. Sandbox bắt buộc.
- **Rủi ro:** (1) tái hiện không trung thành với bản gốc, reviewer bác "tự dựng người rơm"; (2) bài phòng thủ mới ra cập nhật lại; (3) kết quả "phòng thủ vững" là âm tính (vẫn có thể thành bài SoK/đo lường); (4) đạo đức: công bố kỹ thuật né, cần kế hoạch công bố có trách nhiệm.
- **Hội nghị:** hợp nhất USENIX Security / IEEE S&P / CCS (tiền lệ: bài đánh vỡ phòng thủ được ưa chuộng ở nhóm này) [ý kiến].

### Hướng B. Rò rỉ credential có nguồn gốc từ harness, và phòng thủ phía harness
- **RQ:** Bao nhiêu phần rò rỉ trong P101 là lỗi của skill, bao nhiêu là hệ quả của cách harness (Claude Code, Codex CLI, Gemini CLI, Qwen Code, OpenHands) đưa stdout/stderr/env vào ngữ cảnh và nhật ký; một lớp che bí mật ở harness giảm được bao nhiêu mà không hại tác vụ?
- **Gap (nguồn):** 73,5% do debug logging vì framework chuyển stdout vào ngữ cảnh; credential redaction là bài toán mở [P101, tác giả nêu]. Hạn chế: AST chỉ Python/JS intra-procedural, một nền tảng [tác giả nêu].
- **Phương pháp:** dùng canary credential giả, chạy cùng một tập skill trên nhiều harness, đo đường rò (ngữ cảnh LLM, transcript, log đĩa, mạng); dựng bộ che theo canary + entropy + theo dõi taint mức tiến trình; đo rò rỉ còn lại và utility.
- **Tái dùng:** SkillLeakBench (MIT, HF 520 skill/1.708 vấn đề, chạy offline; đã mở trước đó), pipeline sandbox của P101.
- **Resource:** thấp, chủ yếu CPU + Docker; API ~50-150 USD (đối chứng harness thương mại).
- **Rủi ro:** PrivRepair (2612.44616) và SecureClaw (chỉ thấy qua tìm kiếm) chạm một phần; phát hiện "harness khác nhau" có thể bị coi là kỹ thuật; harness đóng khó đo đường rò; chỉ dùng credential giả, không quét kho live (đạo đức thấp).
- **Hội nghị:** ASE/ICSE/FSE hợp; lên USENIX/CCS chỉ khi có phát hiện hệ thống rõ (ví dụ lỗi chung của nhiều harness kèm CVE/advisory).

### Hướng C. Hợp lệ đo lường của benchmark tấn công skill (replication có kiểm soát)
- **RQ:** Tỷ lệ khai thác của P075 có bền khi đổi tác vụ, tác tử (thêm Claude Code, OpenHands), mẫu che giấu, và khi thay judge bằng nhiều người gán nhãn?
- **Gap (nguồn):** một tác vụ, hai tác tử, một mẫu, judge gần ngẫu nhiên với Qwen, một người gán nhãn, giới hạn 120 giây [tác giả nêu, P075]. Ngoài ra P103 tự nói scanner luật chỉ là cận dưới.
- **Phương pháp:** ma trận tác tử × tác vụ × mẫu × judge trên tập con vài trăm skill; nhãn vàng 2-3 người; báo cáo độ nhạy và CI.
- **Resource:** vừa; P075 chạy hơn 11 nghìn run, 120 s/run; tập con cần ~100-300 USD API [ý kiến].
- **Rủi ro:** bị coi là replication thuần; kết quả "ổn định" thì đóng góp mỏng; đóng góp lớn nhất là đo lường, ít tính mới kỹ thuật.
- **Hội nghị:** workshop / ASE-ISSTA tầm trung (nhánh empirical), khó lên hội nghị bảo mật hạng A.

### Hướng D. Trôi quyền theo phiên bản của skill (longitudinal) và vá không lan truyền
- **RQ:** Qua lịch sử git, skill có "leo thang năng lực" (thêm shell/mạng/credential, thêm chỉ thị nới giám sát) mà không cập nhật khai báo không, và bản vá có đến được các bản sao không?
- **Gap (nguồn):** secrets xoá ở 107 repo gốc vẫn còn ở 50+ fork [P101, tác giả nêu]; bản sao hầu như không cập nhật (Skill Constellations, abstract); 59% skill khai quyền khai thiếu (2610.19264); chỉ thị loosening phát hiện bằng scanner ≤46% (2610.37734).
- **Phương pháp:** phân tích tĩnh lịch sử SKILL.md và script; đo drift năng lực/khai báo; mô hình "tuổi thọ của lỗ hổng" qua các bản sao.
- **Resource:** thấp nhất, không cần GPU, API nhỏ.
- **Rủi ro:** scoop cao nhất (Skill Constellations, licenses paper 2612.36540 làm gần); **đạo đức quét kho thật:** chỉ dùng dữ liệu công khai, hạn chế tốc độ gọi API, không chạy mã trên máy thật, công bố trách nhiệm trước khi đăng.
- **Hội nghị:** MSR/ICSE-SEIP/ASE tầm trung; không đủ mới cho hạng A bảo mật nếu chỉ đo lường.

## 4. CFP đã tra (chỉ ghi ngày thấy trên trang)

| Hội nghị | Ngày thấy | Nguồn |
|---|---|---|
| USENIX Security 2027 | Cycle 2: đăng ký 19/1/2027, nộp bài **26/1/2027**, rebuttal 8-15/4, thông báo 6/5/2027; hội nghị 11-13/8/2027, Denver. Thân bài tối đa 13 trang. Khuyến khích ethics appendix, yêu cầu công bố lỗ hổng trước khi công khai | trang CFP chính thức (đã mở) |
| IEEE S&P 2027 | Cycle 2: nộp bài 17/11/2026 (đã qua); chu kỳ sau của S&P 2027 không có. Hội nghị 17-20/5/2027 Montreal (từ kết quả tìm kiếm). Yêu cầu mục Ethics Considerations, công bố lỗ hổng không muộn hơn hạn rebuttal | sp2027.ieee-security.org/cfpapers.html (đã mở) |
| ASE 2027 | Abstract 4/3/2027, **nộp bài 10/3/2027**, thông báo đầu 10/6/2027; hội nghị 24-28/10/2027, El Paso | conf.researchr.org/dates/ase-2027 (đã mở) |
| NDSS 2027 | Hạn mùa hè 6/5/2026, mùa thu 19/8/2026 (đều đã qua) | trang CFP chính thức (đã mở) |
| ICSE 2027 | Hạn nộp 30/6/2026 (đã qua) | trang track (đã mở) |
| FSE 2027 | Hạn bài nghiên cứu 2/10/2026 (đã qua); chỉ từ kết quả tìm kiếm, chưa mở trang | chưa xác minh trực tiếp |
| CCS 2027, ICSE 2028, FSE 2028, NDSS 2028, S&P 2028, USENIX Security 2028, ACL/EMNLP | **chưa xác minh** (không tìm thấy hạn chính thức) | n/a |

[ý kiến] Hạn khả thi duy nhất còn đủ thời gian là **ASE 2027 (10/3/2027, còn ~70 ngày)**. USENIX Cycle 2 (26/1/2027) quá gấp (27 ngày) cho một nghiên cứu mới. Các hạn hội nghị bảo mật cho năm sau cần tra lại khi trang CFP mở.

## 5. Đánh giá thẳng

- **Hướng A:** có tiềm năng nhất cho hạng A **nếu** phát hiện được lớp tấn công hệ thống và chứng minh lên nhiều bộ thực thi. Rủi ro thực tế là tái hiện bộ thực thi không trung thành, và 70 ngày không đủ cho ASE nếu phạm vi rộng; nên thu hẹp còn 2-3 bộ thực thi mô tả rõ nhất.
- **Hướng B:** khả thi nhất về resource, hợp ASE-tầm-A của kỹ thuật phần mềm. Đủ mới cho hội nghị bảo mật A chỉ khi lộ ra lỗi chung ở nhiều harness. Nếu chỉ "đo rồi che bí mật" thì tầm trung.
- **Hướng C:** workshop hoặc tầm trung; không khuyến nghị làm chính.
- **Hướng D:** tầm trung/MSR; scoop cao, không khuyến nghị làm chính.
- **Không nên làm:** scanner trước cài, tổ hợp skill, sinh manifest quyền cho skill. Mỗi mảng đã có nhiều bài (mục 2); "đã có bài" ở đây là từ kết quả tìm kiếm của tôi, không phải khảo sát đầy đủ.

## 6. Giới hạn của lần tra này
- Với P075, P103, P104, P082, P101 đọc bản HTML, nhưng nhiều trang bị cắt ở ký tự 100.000 (P101 còn 795 ký tự cuối, P103 còn ~27 nghìn gồm phụ lục, P104 còn ~40 nghìn, P082 còn ~11 nghìn). Danh sách hạn chế có thể chưa đủ.
- Các bài ở mục 2 chỉ đọc abstract; các số liệu là tác giả tự báo, chưa xác minh độc lập.
- Số lượng bài liên quan có thể lớn hơn: tìm kiếm arXiv theo từ khoá nhiều từ đôi khi trả 0 kết quả; chưa duyệt toàn bộ danh sách.
- Chưa kiểm tra bài nào có mã công khai ngoài những gì đã ghi ở batch-E.md.
