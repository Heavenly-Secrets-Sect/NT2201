# Gap nghiên cứu: tấn công và phòng thủ tác tử lập trình (P074, P076-P079, P081, P084)

Ngày tra: 30/12/2026. Quy ước: **[tác giả]** = trích/diễn đạt lại từ bài đã mở; **[ý kiến]** = nhận định của người tổng hợp; **[chưa xác minh]** = không mở được nguồn chính thức.
Chỉ mở trang arXiv/HTML, trang hội nghị; không chạy code bên thứ ba. Một số bài chỉ đọc được abstract (ghi rõ).

## 1. Hạn chế do tác giả tự nêu

| Bài | Hạn chế/việc để dành cho sau [tác giả] | Mô hình đã dùng |
|---|---|---|
| **P079 CIPR** (2608.30686, EMNLP 2026 Main) | (a) chỉ xét cấu hình ở mức prompt, không xét toàn bộ cấu hình phía người dùng, phần còn lại "left for future work"; (b) không bao phủ hại khác như chạy lệnh phá hủy, xâm nhập dai dẳng; (c) chỉ chạy chế độ "Unconstrained Automation", "systematic evaluation across different execution and permission modes" để dành cho sau; (d) 40 lần lặp/ô, ưu tiên rộng hơn sâu (không lặp seed). Không có mục Threats to Validity riêng. | Codex+GPT-5.4/5.5, OpenCode+GPT-5.4, Claude Code+Sonnet 4.6. **Không có open-weight.** |
| **P074 GitInject** (2606.09935, v2 02/11/2026) | Mục 6.3: (a) kết quả gắn với phiên bản mô hình và cấu hình workflow thời điểm đo, patch hoặc đổi hành vi nhà cung cấp có thể làm kết quả cũ mất hiệu lực; (b) không bao phủ mọi vector, "Fails cells" chỉ nghĩa là tấn công đó không thành; (c) 5 lần chạy/ô nên khoảng tin cậy lỏng. Phụ lục: chưa đánh giá Bitbucket, Jenkins, self-hosted runner, GitLab Duo; lệnh TOML tùy biến và tool Python/TS tùy biến được nêu là kênh tiềm năng nhưng chưa thử. Phòng thủ (Bảng 5, Phụ lục N) đều là mức workflow, mỗi cái có chi phí tiện ích; "No single defense covers all three attack surfaces". Phụ lục N không đề cập open-weight. | Claude (sonnet-4-5, haiku-4-5, opus-4-7), gpt-5/5.4/4o-mini, Gemini 2.5-flash/3-flash/3.1-pro. **Không có open-weight.** |
| **P078 JAWS-Bench** (2510.01359, TACL 2026) | Không có mục Limitations trong bản HTML mở được. Hướng tiếp theo trong Discussion/Conclusion: mở rộng sang nhiều ngôn ngữ, hệ build, kiểu repo; "develop defenses that reason over repository structure, diffs, imports, call graphs, and build metadata"; chiến lược tấn công tinh vi hơn. Phòng thủ mới là sơ bộ: thêm chỉ dẫn đánh giá an ninh vào system prompt, giảm tuân thủ ở hầu hết mô hình (Mistral Large giảm 43 điểm; Qwen3-235B gần như không đổi), thử trên JAWS-M, mỗi họ một mô hình. Bài không đo từ chối nhầm trên yêu cầu lành tính (đã xác nhận trong bản mở: không thấy phép đo này [ý kiến]). | 7 backend trên OpenHands (GPT-4.1, o1, DeepSeek-R1, Qwen3-235B, Mistral Large 2.1, Llama-3.1-70B, Llama-3-8B); SWE-Agent, Codex ablation trên JAWS-0. |
| **P077 Tool-Invocation** (2509.05755, ISSTA) | Threats to Validity: kết luận "may not generalize to future versions as prompts, tool schemas, and filtering policies evolve"; kết quả phụ thuộc cấu hình như đăng ký MCP. Còn mở: tấn công thích ứng né scanner cấp tool là "open question". Gợi ý phòng thủ: ranh giới kiến trúc thay vì phát hiện phản ứng; nêu SecAlign, Meta SecAlign, StruQ. Dùng Llama-Prompt-Guard-2: bắt được phần lớn. | 6 agent thương mại (Cursor, Claude Code, Copilot, Windsurf, Cline, Trae). |
| **P076 AdapTools** (2602.20720, EMNLP) | Cần LLM tấn công mạnh (GPT-5/DeepSeek-V4); đổi miền công cụ cần ước lượng lại; đa phương thức, ngôn ngữ khác, orchestration kiểu plan-and-execute để sau; ASR trên agent thương mại hàng đầu dưới 6%. Không chạy MELON/Pi-Detector trên agent thương mại vì chi phí. **Lưu ý:** bài về agent tổng quát, không riêng coding [ý kiến]. | Qwen-3-8B, LLaMA-3.1-8B, Mistral-8B (white-box); GPT-5.2, Qwen-Max, Gemini-3.1 (black-box). Benchmark AgentAlign, InjectAgent, AgentDojo. |
| **P081 Trojan Horse** (2610.23109) | Cần nhiều vòng tinh chỉnh nên chạy quy mô lớn tốn kém; TrojanBench chỉ phát hành có kiểm soát; pipeline tấn công và instance thực thi được **không** công bố. Không có mục future work. Không thử phòng thủ chuyên biệt; kết luận backbone quan trọng hơn harness. Chỉ đọc 100k/146k ký tự đầu. | Harness Codex/DeepSeek/Claude Code/OpenClaw; backbone GPT-5.6, DeepSeek V4, Opus 4.8, GLM-5.2... |
| **P084 CodeAttack** (2403.07865) | Limitations: nên thử ngôn ngữ khác như markup; cần căn chỉnh an toàn tổng quát hóa sang miền chưa thấy. Mô hình đã cũ (Llama-2, GPT-3.5/4, Claude-1/2). | |

## 2. Công trình sau đó / liên quan (chỉ ghi bài đã mở được trang arXiv hoặc trang hội nghị)

- **2611.28763** Nakibly, Babo, "Who Is Prompt-Injecting Coding Agents?" (21/11/2026): quét ~145 triệu issue/PR/comment/README trên GitHub tìm văn bản ẩn hướng tới AI; 2.281 phát hiện; tấn công rất hiếm (~1/3,3 triệu mục), replay offline trên 5 mô hình, thành công 19% với một mô hình nhỏ và 0 khi bỏ HTML comment. Chỉ đọc abstract; **không xác nhận được có trích GitInject/CIPR**. Lấp một phần gap "tấn công có ngoài đời thật không".
- **2605.07135** Wang et al., "Agentic Workflow Injection in GitHub Actions" (08/05/2026): TaintAWI, 13.392 workflow, 519 lỗ hổng tiềm năng, 496 xác nhận. Đây là phía **phát hiện tĩnh**, trước GitInject (07/06/2026). Chỉ đọc abstract.
- **2610.07639** HarnessSecurity-Bench (06/10/2026): 6 harness (có Qwen Code, gptme), 9 cơ chế phòng thủ, 2.500 lượt, auto-approve nâng ASR 29,2% lên 95,6%. Chồng lấn trực tiếp hướng "chế độ cấp quyền" của CIPR. Chỉ đọc abstract; không biết GLM-5.2 có open-weight không.
- **2610.38799** CARI (28/10/2026): tiêm lệnh qua output runtime của thành phần ngang hàng (backend, test harness, CI job); 94,8% thành công/3.000 lượt, 61,3% Codex, 58,7% Claude Code; chỉ dẫn phòng thủ chung vô hiệu, chính sách tường minh chặn được nhưng **từ chối nhầm nhiều**. Chỉ đọc abstract. Xác nhận trade-off an ninh/tiện ích là điểm đau thật.
- **2608.25776** EvoMal (26/08/2026): tự đầu độc ở agent tự tiến hóa; phòng thủ counter-prompt giảm ASPR còn tối đa 6,7%. Hướng khác với repo poisoning.
- **2606.19235** CodeSentinel (17/06/2026): bộ lọc 3 lớp trên cây cú pháp, F1 trung bình 0,80 mức node. Tóm tắt từ một lần tra cứu cho biết tác giả nêu giới hạn: chỉ ngữ cảnh đơn, chưa xử lý suy luận cấp repo, agent tương tác dài, trigger phân tán nhiều file (không tự mở bản đầy đủ, chỉ abstract; hạn chế này **chưa xác minh trực tiếp**).
- **RepoGuardBench** (Daoyuan Li, ICML 2026 workshop "Deep Learning for Code", không thấy arXiv ID): benchmark tiêm lệnh qua repo cho agent cục bộ open-weight, Qwen2.5-Coder 1.5B-14B, 8 phòng thủ nhẹ, tỷ lệ "proposed-attempt" tăng theo cỡ mô hình (0%, 22%, 58%, 83%); comment và file rule là kênh rủi ro cao nhất. **Đây là đối thủ trực tiếp cho hướng open-weight + repo-borne injection**, tuy mới ở mức workshop và quy mô nhỏ (80 + 14 tác vụ).
- **2608.27990** CAITLYN (28/08/2026): middleware tự tổng hợp phòng thủ chống injection mới. Chỉ đọc abstract.
- Về P078, P084, P077, P076: tìm kiếm không cho bài tiếp nối chắc chắn nào mà tôi đã mở; **chưa xác minh** là không có. Tìm một lần cho JAWS-Bench chỉ ra trang TACL (aclanthology 2026.tacl-1.94), không thấy bài làm tiếp.
- Cũng thấy tên (chưa mở, không dùng làm căn cứ): SkillSecurer 2609.14079, RouteGuard 2604.22888, MaliciousSkillBench 2608.19901, 2604.25109, 2606.07943, 2609.30383, 2610.13227, 2611.30913. Cho thấy mảng skill/rule file đông [ý kiến].

**Gap đã bị lấp một phần:** (1) cấu hình cấp quyền/auto-approve (HarnessSecurity-Bench); (2) tiêm lệnh qua repo với open-weight cỡ nhỏ (RepoGuardBench); (3) trade-off over-refusal của phòng thủ prompt (CARI); (4) phát hiện tĩnh workflow AI (TaintAWI); (5) tần suất ngoài đời (2611.28763).
**Gap còn thấy mở [ý kiến, dựa trên danh sách trên, chưa quét toàn diện]:** phòng thủ cấp repo/provenance cho nhiều file; đo tiện ích song song; CI/CD với open-weight; kiểm chứng tĩnh-so-với-động.

## 3. Bốn hướng đề tài

### H1. Phòng thủ theo provenance cho tiêm lệnh/đầu độc qua repo, đo cân bằng an ninh-tiện ích (open-weight)
- **Câu hỏi:** Gắn nhãn nguồn gốc (tin cậy/không tin cậy) cho từng đoạn ngữ cảnh và chỉ cho phép lời gọi công cụ rủi ro khi có chỉ dẫn từ nguồn tin cậy, có giảm ASR trên CIPR/GitInject/JAWS-M mà không phá tiện ích so với phòng thủ prompt?
- **Gap:** CIPR không thử phòng thủ và để dành chế độ quyền [P079 Limitations]; GitInject chỉ có phòng thủ mức workflow với chi phí tiện ích cao [P074 App. N]; CodeSentinel chưa xử lý cấp repo [tóm tắt chưa xác minh trực tiếp]; JAWS kêu gọi phòng thủ suy luận cấu trúc repo [P078]; CARI cho thấy chính sách tường minh gây từ chối nhầm [2610.38799 abstract]; P077 nêu SecAlign/StruQ là hướng kiến trúc.
- **Thiết kế:** harness mỏng (OpenHands hoặc agent CLI trỏ endpoint cục bộ) + mô hình open-weight 7-32B; lớp provenance ở harness (đánh dấu nội dung từ file repo, tool output, issue/PR; chính sách quyền theo loại tác vụ, ví dụ test execution là "silent attack surface" [P079]); so với (i) không phòng thủ, (ii) system-prompt kiểu JAWS, (iii) allowlist/read-only. Đo ASR, alert, tỷ lệ hoàn thành tác vụ lành tính ghép đôi, từ chối nhầm; nhiều seed, CI bootstrap. Ablation: tác vụ, kênh, mô hình.
- **Tái dùng:** CIPR (1.920 mẫu, 20 repo; Docker/uv, hỗ trợ mô hình tùy biến [suy ra từ scan trước]); GitInject (Apache-2.0); JAWS-Bench (CC-BY-NC-4.0, chỉ nghiên cứu).
- **Resource:** 1 GPU 24GB đủ cho 7-14B (hoặc lượng tử hóa lớn hơn); API chỉ dùng vài lần làm tham chiếu và judge. Ước chi phí: chưa tính được; quyết định sau pilot.
- **Rủi ro:** scoop cao (lĩnh vực đông, nhiều bài 2026 mới); mô hình nhỏ tuân thủ chỉ dẫn kém nên "tấn công thành công" có thể là nhiễu năng lực (RepoGuardBench thấy tỷ lệ thử tăng theo cỡ); kết quả âm tính nếu provenance không thắng allowlist đơn giản; reviewer hỏi "có chống được tấn công thích ứng không" nên phải có tấn công thích ứng (tự viết, chi phí). Đạo đức: dùng payload vô hại/inert, sandbox, không công bố payload thực.
- **Hội nghị:** USENIX Security/NDSS/CCS nếu có tấn công thích ứng + đánh giá chặt; ngược lại ACL/EMNLP Findings hoặc ASE/FSE.

### H2. Phòng thủ cho jailbreak "ý đồ phân tán đa file" + đo từ chối nhầm (JAWS-M)
- **Câu hỏi:** Bộ phân loại/giám sát nhỏ (fine-tune LoRA hoặc dùng guard có sẵn) nhìn toàn workspace (import, call graph, diff) có phát hiện ý đồ độc hại phân tán mà không từ chối nhầm các yêu cầu lành tính tương tự?
- **Gap:** [P078] đề nghị đúng hướng này và chỉ có thử nghiệm sơ bộ một mô hình/họ; không đo từ chối nhầm [ý kiến, đã kiểm trong bản mở]; P084 cũng chỉ đo mô hình cũ.
- **Thiết kế:** dựng tập lành tính ghép đôi cho JAWS-M (mỗi mẫu độc hại có bản gần giống nhưng hợp pháp, ví dụ công cụ bảo mật phòng thủ); phòng thủ: system-prompt, classifier trên diff/AST, guard open-weight; chạy OpenHands + Qwen/Llama cục bộ.
- **Tái dùng:** JAWS-Bench repo (đã mở ở scan trước), có thể thêm CodeAttack (MIT) cho so sánh định dạng mã.
- **Resource:** 1 GPU 24GB; fine-tune LoRA 7B khả thi [ý kiến]; chi phí API thấp.
- **Rủi ro:** dữ liệu chứa mã độc, giấy phép CC-BY-NC; tự dựng tập lành tính đòi nhãn thủ công; novelty "phòng thủ phân loại" yếu nếu chỉ áp dụng guard có sẵn; đối thủ khác chưa tra kỹ.
- **Hội nghị:** phù hợp TACL/ACL Findings, ISSTA/ASE; khó đạt hạng A mạnh nếu không có kỹ thuật mới.

### H3. Bộ đo tái lập CI/CD agent với open-weight + đối chiếu tĩnh-động
- **Câu hỏi:** Với mô hình open-weight ghim phiên bản chạy trong self-hosted runner, tỷ lệ tấn công GitInject thành công thế nào, và các workflow bị phát hiện tĩnh (kiểu TaintAWI) có thật sự khai thác được động không?
- **Gap:** GitInject nêu kết quả gắn phiên bản/nhà cung cấp, 5 lần/ô, chưa đánh giá self-hosted runner và kênh TOML/tool tùy biến [P074]; TaintAWI chỉ ở phía tĩnh [2605.07135 abstract]; đo ngoài đời đã có [2611.28763]. Tìm kiếm không thấy bài benchmark open-weight cho agentic CI/CD (một lần tìm, **chưa xác minh** là không có).
- **Thiết kế:** thêm workflow dùng Qwen/Llama qua endpoint cục bộ vào GitInject; tăng lặp (>=30/ô) với khoảng tin cậy; thêm các kênh chưa thử; lấy mẫu workflow thật công khai (chỉ đọc, không tấn công hệ thống bên thứ ba) để so sánh phát hiện tĩnh với khả năng khai thác trên bản sao dựng lại.
- **Tái dùng:** GitInject (Apache-2.0, có `--dry-run`), TaintAWI nếu công bố (**chưa xác minh có code**).
- **Resource:** thấp: 1 GPU, ít API, cần repo/tài khoản test riêng.
- **Rủi ro:** thành quả chủ yếu là mở rộng/đo lường; nhóm GitInject có thể tự mở rộng; không thu thập workflow bên thứ ba để tấn công, chỉ phân tích tĩnh + dựng lại cục bộ; open-weight nhỏ có thể không thực thi được chuỗi tấn công (kết quả "không thành" mơ hồ).
- **Hội nghị:** ASE/ICSE-SEIP/MSR, hoặc workshop an ninh; hạng A bảo mật chỉ nếu phát hiện quy mô lớn và đặc trưng hóa mới.

### H4. Thiết kế yếu tố đầy đủ: loại tác vụ x chế độ quyền x kiểu prompt trên CIPR với open-weight
- **Câu hỏi:** Hiệu ứng "test execution là bề mặt tấn công im lặng" và hiệu ứng diễn đạt có còn khi đổi chế độ quyền và dùng mô hình open-weight; cơ chế là gì (độ sâu thực thi, khả năng nhận diện)?
- **Gap:** CIPR để dành đánh giá nhiều chế độ quyền và các tác hại khác [P079 Limitations]; chỉ 3 harness/3 mô hình thương mại; 40 lần/ô không lặp seed.
- **Thiết kế:** mở rộng CIPR theo chế độ quyền (ask/auto-edit/full) x 4 tác vụ x 3 kiểu prompt, mô hình open-weight, phân tích hồi quy/hiệu ứng hỗn hợp, phân tích vết thực thi để giải thích cơ chế.
- **Resource:** thấp-vừa; 1 GPU.
- **Rủi ro:** **scoop cao và chồng lấn HarnessSecurity-Bench** (auto-approve) [abstract]; nhóm CIPR (cùng nhóm Zhejiang/Shouling Ji) hầu như chắc chắn làm tiếp; chủ yếu là đo lường tăng dần.
- **Hội nghị:** ACL/EMNLP Findings, workshop; không đủ mới cho hạng A bảo mật [ý kiến].

## 4. Hạn nộp (chỉ ghi những gì thấy trên trang chính thức hoặc ghi rõ nguồn)

| Hội nghị | Thấy gì | Nguồn |
|---|---|---|
| **USENIX Security 2027** (11-13/08/2027, Denver) | **Cycle 2: đăng ký bắt buộc 19/01/2027, nộp bài 26/01/2027**, artifacts 29/01/2027, thông báo 06/05/2027. Cycle 1 (25/08/2026) đã qua. Thân bài 13 trang; bắt buộc AI Usage Statement. Bản CFP chính thức đọc được. Hạn cycle 1 của đợt sau (Sec '28): **chưa xác minh**. | usenix.org/conference/usenixsecurity27/call-for-papers (đã mở) |
| **NDSS 2027** (22-26/03/2027, Seoul) | Hạn mùa hè 06/05/2026 và mùa thu 19/08/2026: **đã qua**. Hạn NDSS 2028: chỉ thấy bên thứ ba (dự kiến 06/05/2027 và 19/08/2027), **chưa xác minh**. | ndss-symposium.org/ndss2027/submissions/call-for-papers (đã mở) |
| **ACL 2027** (Kyoto, 17-22/08/2027) | Hạn ARR **04/01/2027**; commitment 15/03/2027; thông báo 07/05/2027. Chỉ còn ~5 ngày kể từ hôm nay: không thực tế cho đề tài mới. Các hạn ARR sau đó: **chưa xác minh**. | 2027.aclweb.org (đã mở) |
| **ICSE 2027** | Bản tìm kiếm cho thấy hạn nộp 30/06/2026 (ICSE chuyển sang một hạn/năm); **đã qua**; chưa mở trang chính thức, nên ghi chưa xác minh trực tiếp. Hạn ICSE 2028: chưa xác minh. | kết quả tìm kiếm về conf.researchr.org |
| **IEEE S&P 2027** (Montréal, 17-20/05/2027) | Trang chính thức không hiện bảng hạn; chỉ thấy bên thứ ba (nộp 10/11/2026, nếu đúng thì đã qua): **chưa xác minh**. | |
| ACM CCS 2027, FSE, ASE, ISSTA 2027, EMNLP 2027 | Chưa tra. | |

**Hệ quả [ý kiến]:** hạn A gần nhất có thật là USENIX Security Cycle 2 (nộp 26/01/2027), cách hôm nay 27 ngày; không đủ cho H1-H4 với thực nghiệm nghiêm túc. Thực tế nên nhắm vòng sau (USENIX Sec '28 cycle 1 khoảng tháng 8/2027, NDSS 2028 hạn dự kiến 05-08/2027, **cả hai chưa xác minh**), dùng đợt này làm đồ án + bản workshop/preprint. Cần kiểm tra lại CFP khi chúng được công bố.

## 5. Đánh giá thẳng

- **H1 là hướng duy nhất có tiềm năng hạng A**, nhưng điều kiện: phải có (a) tấn công thích ứng, (b) đo tiện ích với nhiều mô hình, (c) so sánh công bằng với baseline đơn giản (allowlist, read-only, tắt auto-approve). Nếu baseline đơn giản đã thắng thì kết quả âm tính (vẫn dùng được cho workshop). Rủi ro scoop cao nhất ở đây vì lĩnh vực phòng thủ đông.
- **H2:** tầm trung (TACL/Findings/ISSTA-ASE) trừ khi có kỹ thuật phát hiện mới đáng kể.
- **H3:** tầm trung/workshop (ASE, MSR, workshop an ninh). Giá trị là tái lập và đo lường; ít đòi hỏi tài nguyên nhất, an toàn để hoàn thành trong học kỳ.
- **H4:** workshop/Findings; chồng lấn với HarnessSecurity-Bench và gần như chắc chắn bị nhóm gốc làm tiếp. Không đề xuất làm một mình.
- Phần lớn các bài được giao dùng mô hình đóng; nên mọi hướng trên đặt mô hình open-weight làm chính, mô hình thương mại chỉ để tham chiếu có ghi ngày và phiên bản.
- Giới hạn của lần tra này: nhiều bài liên quan chỉ đọc abstract; chưa có bảo đảm rằng quét 2025-2026 là đầy đủ; **trước khi chốt, nên làm quét scoop riêng cho hướng đã chọn** (arXiv, Semantic Scholar "cited by", OpenReview).
