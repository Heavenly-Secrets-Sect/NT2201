# Khoảng trống nghiên cứu: phát hiện lỗ hổng bằng LLM/đa tác tử (Track 2)

Ngày tra: 30/12/2026. Chỉ trích dẫn trang đã mở (arXiv abs/HTML, trang hội nghị). Ký hiệu: **[TG]** = tác giả bài nêu; **[Ý]** = ý kiến của tôi. Các mục trích từ trang HTML do công cụ đọc tóm tắt, nên cần đọc lại bản gốc trước khi đưa vào bài báo. Với P009 và P017 (không có mục Limitations riêng) phần "hạn chế" là suy ra từ nội dung bài, không phải tác giả tự liệt kê.

## 1. Hạn chế các bài tự nêu

| Bài | Hạn chế nổi bật |
|---|---|
| P011 VulTrial (2505.10961, v2 3/12/2025) | **[TG]** Rò rỉ: dữ liệu huấn luyện ChatGPT không công bố; giảm nhẹ bằng LLaMA-3.1-8B (cutoff 12/2023 trước PrimeVul 3/2024). Chỉ đánh giá PrimeVul cặp C/C++. Cả 4 agent dùng cùng một LLM. Hiệu năng tụt khi qua hơn 1 vòng tranh luận. Tinh chỉnh code author làm nó phản bác quá nhiều. Chạy 3 lần, độ lệch chuẩn 0,7. GPTLens vẫn recall cao hơn, VulTrial đắt hơn nhiều. Không bàn nhiễu nhãn PrimeVul. |
| P025 VulAgent (2509.11523) | **[TG]** Nhiễu nhãn và ánh xạ fix "có thể làm lệch kết quả". Ngữ cảnh từ Joern có thể thiếu (macro, build). Chỉ 304/435 cặp PrimeVul có ngữ cảnh. SVEN không có ngữ cảnh gốc, công cụ tĩnh tự dựng không được đánh giá. Số GPT-3.5 trích từ VulTrial, không chạy lại. Không bàn rò rỉ. Hướng tương lai: khai thác ngữ cảnh tốt hơn. |
| P017 MAVUL (2510.00317) | Bài không có mục Limitations riêng. Rút ra từ nội dung: cắt 879 cặp còn khoảng 600 rồi lấy mẫu 200 cặp, không báo độ nhạy; không có phương sai/kiểm định; chỉ GPT-4o (DeepSeek-R1 gọi tool kém); **agent chấm điểm là LLM, chỉ kiểm tay 50 cặp, mà Bảng V cho thấy judge làm thay đổi kết quả mạnh**; baseline GPTLens/VulTrial tự chuyển sang C/C++; không bàn rò rỉ. **[TG]** Hướng tương lai: thêm công cụ/CSDL lỗ hổng, RAG, mô hình khác. |
| P009 VulnGym (2608.02001) | Không có mục Limitations/Future Work. Suy ra từ nội dung: 184 advisory (Hard chỉ 31), chỉ lỗi có thể định vị, repo >10k sao; chống rò rỉ chỉ bằng ngày công bố (11/2025–4/2026); khớp vị trí sai số ±5 dòng và độ tương tự Levenshtein, không thử ngưỡng khác; scaffold, LLM, hạn chế lệnh biến thiên đồng thời; **không báo phương sai/lặp chạy**. Kết luận chỉ nói là "nền tảng". |
| P021 JitVul (2503.03586) | **[TG]** Nhãn: commit gây lỗi chỉ xấp xỉ qua lịch sử; tập cân bằng làm lệch F1; chưa có thống kê lỗi liên thủ tục. Tương lai: thêm commit lành, gán nhãn liên thủ tục, prompt riêng cho agent, kết hợp giải ràng buộc. Bài không bàn rò rỉ, timeout, chi phí. Llama-3.1-8B hay sai định dạng ReAct. F1 có thể gây hiểu lầm (mô hình đoán "vul" nhiều). |
| P010 VulEval (tiền bản 2404.15596; bản TSE chưa mở) | **[TG]** Chỉ C/C++; bỏ GPT-4, CodeGeeX, StarCoder, mô hình 34B vì chi phí; Devign không tái tạo được. Phát hiện: học có giám sát suy giảm khi chia theo thời gian, prompt-based thì không; truy hồi từ vựng tốt hơn ngữ nghĩa; truy hồi phụ thuộc là điểm nghẽn. Tương lai: truy hồi phụ thuộc tốt hơn, thêm Java/Python. |
| P023 JIT-VP thực tế (2507.10729) | **[TG]** PR-AUC giảm 91% (FFmpeg) và 98% (Linux) từ idealized sang realistic; mất cân bằng chiếm phần lớn nguyên nhân; kỹ thuật cân bằng lớp cho cải thiện nhỏ/không ổn định; thứ hạng đổi (JITFine tốt nhất idealized, TLEL tốt nhất realistic). Nhiễu nhãn SZZ chỉ được gạt đi ("ít nhãn sai không ảnh hưởng lớn"). Số tỉ lệ lệch trong bài không nhất quán (1:127 và 1:217). **Không đánh giá LLM.** Chỉ C/C++. Tương lai: tăng cường dữ liệu cho commit. |
| P020 LLMxCPG (2507.16585) | **[TG]** CPG tĩnh không bắt được race/lỗi thiết kế; độ chính xác theo dự án 0,33–0,84, còn 0,33 khi lồng sâu >7; CWE-120/125 yếu; trong 25 ca lỗi, 40% truy vấn nhắm sai CWE, 32% đúng CWE nhưng thiếu ngữ cảnh (κ=0,64, chỉ 25 mẫu); ngữ nghĩa truy vấn chỉ kiểm 50 mẫu; nhãn FormAI từ ESBMC, ánh xạ CWE thủ công; bộ hậu-cutoff 2025 chỉ 114 mẫu/57 CVE; không kiểm tra trực tiếp trùng lặp tiền huấn luyện; ngưỡng cần hiệu chỉnh lại (~20 mẫu mỗi miền mới). |

## 2. Bài sau đó (đã mở trang abs)

Chưa tìm thấy bài nào trích dẫn hoặc làm tiếp **P009 VulnGym, P010, P023, P020** theo hướng lấp gap (tìm không thấy, không đồng nghĩa không có). Ghi nhận:

- **2602.17875** *Recall Without Discrimination: Multi-Agent LLM Vulnerability Detectors on Paired Code* (Rajan; v1 19/2/2026, v2 4/12/2026). Chạy lại MultiVer trên PyVul cặp (100 cặp): ngang ngẫu nhiên (acc 48,5%, MCC -0,03), gắn cờ 85% hàm đã vá; voting hợp nhất tăng recall và FP cùng tốc độ; chỉ 2/7 backbone (Claude 5.5) trên ngẫu nhiên và đáp án thường dẫn CVE/bản vá (nghi nhớ). Không phải VulTrial/VulAgent/MAVUL, mà là hệ khác trên PyVul; **lấp một phần gap "đa tác tử có thật sự phân biệt không"** nhưng quy mô nhỏ, một tác giả, Python.
- **2610.40721** *MetaVul: Agentic Harness Discovery* (29/10/2026): một agent đơn với harness tối ưu hơn tới 25,8 điểm pairwise trên 430 cặp giữ lại; khẳng định hơn các đa tác tử (so với VulTrial, GPTLens, ConfColl trên PrimeVul, theo kết quả tìm kiếm, tôi chưa đọc bảng). Gợi ý: tăng đa tác tử có thể do harness chứ không do tranh luận.
- **2608.03134** *CLEAR: Causal Context-Based Agentic Reasoning* (4/8/2026, v2 6/10/2026): đồ thị tri thức nhân quả + 4 agent (Collector, Claim, Critic, Judge); báo Pair-Correct tăng 130,7% (C/C++) và 71,56% (Java). Đã chiếm hướng "đa tác tử + tri thức ngữ cảnh".
- **2605.18153** *Three Heads Are Better Than One* (ReasonVul), **2604.21282** (3+1 heterogeneous, Juliet 262 mẫu, ~$0,002/mẫu, DeepSeek-V3 + Qwen3-8B cục bộ): có xuất hiện qua tìm kiếm; ReasonVul tôi chưa mở trang.
- **2610.06366** *Correct Verdicts, Flawed Reasoning* (VERA, 5/10/2026): kiểm toán thủ công, ~60% kết luận đúng đi kèm khẳng định bịa/không kiểm chứng được; judge có cấu trúc. **Chiếm hướng "kiểm toán lập luận".**
- **2606.20502** *Calibration Without Comprehension* (18/6/2026): CWE-Trace kernel Linux 834 mẫu, chia thời gian; rò rỉ không cho lợi thế đo được; fine-tune chỉ dịch ngưỡng. Phản chứng cho giả thuyết "rò rỉ rõ rệt" ở chỗ này (kernel, fine-tune), không phải trên PrimeVul agent.
- **2607.05772** *VIC-RAGENT* (7/7/2026): phát hiện commit gây lỗi bằng đa tác tử; abstract không nêu cỡ dữ liệu. Bản tìm kiếm nói 20 commit từ 11 CVE (chưa xác minh trong trang tôi mở). Chưa dùng bối cảnh mất cân bằng như P023.
- **2507.16685** VulGuard (công cụ cho JIT-VP; kết quả tìm kiếm ghi thêm LLM là việc tương lai; tôi chưa mở trang).
- Bản ACL 2026 Findings của VulAgent (aclanthology 2026.findings-acl.928) và nghiên cứu ASE 2025 về nhiễm bẩn (teamscale.com, PDF không đọc được): **chưa mở được nội dung**, chưa dùng làm dẫn chứng.

## 3. Hướng đề tài

### A. Đánh giá tương đương ngân sách: đa tác tử so với tác tử đơn, có phương sai và kiểm soát lối tắt
- **Câu hỏi:** Lợi ích của VulTrial/VulAgent/MAVUL còn lại gì khi (i) khớp số token/lần gọi, (ii) lặp N seed có khoảng tin cậy, (iii) trừ lối tắt (chọn bản ngắn hơn, nghi nhớ CVE), (iv) đánh giá trên dữ liệu sau cutoff?
- **Gap:** [TG] VulTrial chỉ 3 lần chạy, MAVUL 200 cặp không phương sai và judge LLM kiểm 50 cặp, VulnGym không phương sai, VulAgent thừa nhận nhiễu nhãn. Bài sau: 2602.17875 (đa tác tử ngang ngẫu nhiên trên PyVul), 2610.40721 (agent đơn + harness thắng đa tác tử). [Ý] Chưa thấy so sánh tương đương ngân sách ba hệ này trên cùng dữ liệu C/C++.
- **Thiết kế:** Dựng khung chung: PrimeVul cặp (435), thêm tập hậu-cutoff (VulnGym 184 advisory và/hoặc CVE mới tự thu), bộ baseline lối tắt, thay judge LLM bằng kiểm tra tay trên mẫu lớn hơn (≥300) và đo độ đồng thuận; cấu hình: GPT-4o-mini/DeepSeek rẻ + Qwen cục bộ 7–14B (vLLM). Phân rã ablation theo vòng tranh luận, vai trò, harness.
- **Tái dùng:** TitanCAProject/VulTrial, HotFrom/VulAgent, youpengl/MAVUL, Tencent/VulnGym, PrimeVul. (Repo chưa xác nhận chính thức: xem scan/batch-B.md.)
- **Resource:** Bài ghi ~$7–32 cho cả test VulTrial; 3 hệ x vài cấu hình x 5 seed ước tính vài trăm USD [Ý, ước lượng], GPU 24GB đủ cho Qwen ≤14B.
- **Rủi ro:** Bị scoop (cao: 2602.17875 và 2610.40721 đã đi gần; v2 vừa cập nhật 12/2026); kết quả "đa tác tử không hơn" là kết quả âm nhưng chấp nhận được ở bài đánh giá; PrimeVul nhiễu nhãn; API giá/phiên bản đổi theo thời gian.
- **Hội nghị:** ASE 2027 (hạn 10/3/2027) hoặc ISSTA/FSE kỳ sau: ưa chuộng nghiên cứu thực nghiệm tái lập.

### B. JIT vulnerability detection thực tế với LLM/tác tử (mất cân bằng 1:100+)
- **Câu hỏi:** Trong bối cảnh thực tế của P023 (mọi commit, tỉ lệ lỗi rất thấp, chia theo thời gian), LLM/agent có vượt TLEL/JITFine không, và với chi phí bao nhiêu?
- **Gap:** [TG] P023 không đánh giá LLM, nêu data augmentation là việc sau; JitVul dùng cặp cân bằng và thừa nhận F1 lệch. 2607.05772 mới dùng đa agent cho VIC nhưng đánh giá nhỏ (cỡ dữ liệu chưa xác minh trong trang tôi mở). [Ý] Chưa thấy bài đánh giá LLM trong cài đặt mất cân bằng đầy đủ.
- **Thiết kế:** Cascade hai tầng: mô hình rẻ (JIT truyền thống hoặc embedding) lọc top-k% commit, LLM nhỏ cục bộ/agent chỉ xét phần còn lại; báo PR-AUC, recall@k, chi phí/commit; so chia ngẫu nhiên vs thời gian; phân tích độ nhạy nhãn SZZ (nhiễu).
- **Tái dùng:** AI4Code-HUST/VulGuard (MIT), dữ liệu Figshare (link trả HTTP 202 trong lần scan, nội dung chưa xác nhận), JitVul.
- **Resource:** Chạy LLM trên cả 1M commit là không khả thi; phải lấy mẫu phân tầng hoặc cascade. GPU 24GB cho 7B cục bộ; API vài trăm USD nếu chỉ gửi top-k.
- **Rủi ro:** Nhãn SZZ nhiễu (bài tự nhận); kết quả có thể chỉ là "LLM không hơn"; cần xác nhận dữ liệu tải được; scoop vừa phải.
- **Hội nghị:** ASE/FSE/ICSE (SE) hoặc ICSME/MSR nếu kết quả mỏng.

### C. Kiểm chứng lời giải thích của agent với sự thật trên đồ thị mã (CPG)
- **Câu hỏi:** Các khẳng định trong tranh luận/giải thích (VulTrial, VulAgent, MAVUL) có khớp với quan hệ data-flow/call thật trên CPG không, và "đổi ý có căn cứ" xảy ra khi nào?
- **Gap:** [TG] LLMxCPG: 40% truy vấn sinh sai CWE, chỉ kiểm 25–50 mẫu; MAVUL judge LLM kiểm 50 cặp; VulAgent ngữ cảnh Joern có thể thiếu. Bài sau: **2610.06366 (VERA) đã làm kiểm toán có cấu trúc** (chủ yếu lỗi bộ nhớ), nên novelty giảm.
- **Thiết kế:** Trích khẳng định nguyên tử từ log agent, kiểm bằng truy vấn Joern; thống kê tỉ lệ khẳng định bịa theo vòng và theo việc đổi kết luận đúng/sai.
- **Tái dùng:** qcri/llmxcpg (GPL-3.0, Zenodo), log từ chạy hướng A; Joern.
- **Resource:** Thấp–vừa (kiểm bằng chương trình, ít gọi LLM). 
- **Rủi ro:** Trùng VERA; Joern lỗi trên macro/build; bản thân việc trích khẳng định bằng LLM lại nhiễu.
- **Hội nghị:** Thích hợp làm **phần phân tích của hướng A**; đứng riêng chỉ hợp workshop/hội nghị tầm trung.

### D. Độ bền của benchmark cấp kho mã (VulnGym/VulEval/JitVul)
- **Câu hỏi:** Xếp hạng scaffold/mô hình có ổn định khi đổi ngưỡng khớp (±5 dòng, Levenshtein), seed, chi phí, và khi tách riêng scaffold khỏi LLM?
- **Gap:** [TG/suy ra] VulnGym: chưa báo phương sai, ngưỡng khớp chưa thử, biến thiên đồng thời; JitVul: không báo chi phí/timeout; VulEval: bỏ GPT-4 và mô hình 34B.
- **Thiết kế:** Thiết kế giai thừa scaffold x LLM x ngưỡng x seed, bootstrap CI, độ ổn định thứ hạng (Kendall tau).
- **Tái dùng:** Tencent/VulnGym (HF CC-BY-4.0 theo README), JitVul, VulEval.
- **Resource:** Agent chạy toàn repo tốn token; Qwen3.5 2–9B cục bộ; API vài trăm USD chỉ đủ tập con Hard (46 entry).
- **Rủi ro:** Benchmark mới (8/2026), tác giả có thể tự bổ sung; tập Hard nhỏ làm kết quả không có ý nghĩa thống kê; scoop thấp–vừa.
- **Hội nghị:** Nên gộp vào hướng A; đứng riêng hợp MSR/ICSME/workshop.

## 4. CFP / hạn nộp (chỉ ghi ngày đã thấy trên trang mở)

| Hội nghị | Thấy gì | Nguồn |
|---|---|---|
| ASE 2027 (24–28/10/2027, El Paso) | Abstract 4/3/2027, **nộp 10/3/2027**; thông báo sơ bộ 10/6/2027 | conf.researchr.org/dates/ase-2027 (đã mở) |
| ISSTA 2027 | Abstract bắt buộc 8/1/2027, **nộp 11/1/2027** (còn ~12 ngày, [Ý] không khả thi) | conf.researchr.org/dates/issta-2027 (đã mở) |
| USENIX Security 2027 (11–13/8/2027) | Cycle 2: đăng ký 19/1/2027, **nộp 26/1/2027**, thông báo 6/5/2027; 13 trang. Chu kỳ 1 (25/8/2026) đã qua. [Ý] 4 tuần là quá gấp cho hướng A–D | usenix.org/conference/usenixsecurity27/call-for-papers (đã mở) |
| NDSS 2027 | Chu kỳ hè (6/5/2026) và thu (19/8/2026) đã qua. **NDSS 2028: chưa xác minh** (trang 2028 trả nội dung 2017) | ndss-symposium.org (đã mở) |
| ICSE 2027 | Nộp 30/6/2026, đã qua. **ICSE 2028: chưa xác minh** (trang dates không có dòng nào; hội nghị 29/4–7/5/2028 Hawaii) | conf.researchr.org (đã mở) |
| FSE 2027 (12–16/7/2027, Shenzhen) | Trang track chính trả "Access denied". Kết quả tìm kiếm ghi hạn research papers 2/10/2026 (đã qua), industry 23/1/2027; **chưa xác minh trên trang chính thức** | tìm kiếm, chưa mở trang dates |
| ACL/EMNLP/ARR | **chưa xác minh** | không tra |

## 5. Đánh giá thẳng

- **Hướng A** là hướng duy nhất [Ý] có khả năng đạt mức hội nghị A (ASE/ISSTA/FSE), **nếu** nghiên cứu đủ rộng (3 hệ, nhiều dữ liệu, nhiều seed, kiểm soát lối tắt, dữ liệu hậu-cutoff) và rút ra kết luận rõ. Đóng góp là thực nghiệm, không phải phương pháp mới; reviewer sẽ hỏi "khác gì 2602.17875 và 2610.40721". Khả thi về ngân sách ở mức vừa phải.
- **Hướng B** mới hơn về bối cảnh (LLM trong cài đặt mất cân bằng thực tế) và có thể đạt mức A-/tầm trung cao nếu có phát hiện (ví dụ cascade vượt cả hai phía về chi phí). Rủi ro: nhãn SZZ, dữ liệu 1M commit, kết quả âm.
- **Hướng C, D** chỉ đáng làm **phần phụ** của A. Đứng riêng, hợp workshop hoặc MSR/ICSME. C bị VERA chiếm một phần; D phụ thuộc benchmark còn rất mới.
- **Không** khuyến nghị đề xuất một hệ đa tác tử mới để đua Pair-Correct: CLEAR, MetaVul, VulAgent, ReasonVul đã dày và tự báo mức tăng lớn trên các thiết lập khác nhau; ngân sách nhỏ khó thắng và khó chứng minh công bằng. Cần lưu ý cả các số báo cáo giữa các bài không so sánh trực tiếp được (khác backbone và định nghĩa metric).
- **Hạn chế khi tra:** các tóm tắt từ trang HTML do công cụ đọc rút gọn; chưa mở bản TSE của P010 và bản ACM/ICSE của VulTrial; chưa xác minh venue "ICSE'26" của VulTrial (trang arXiv chỉ liệt kê DOI 10.1145/3744916.3773256).
