# Gap nghiên cứu: sinh mã an toàn (P001-P004, P006-P008)

Ngày tra: 30/12/2026. Quy ước: **[TG]** = tác giả bài nêu; **[YK]** = ý kiến của tôi; "chỉ đọc tiêu đề" = chỉ thấy tên trong danh sách trích dẫn Semantic Scholar, chưa mở bài.
Giới hạn quá trình đọc: WebFetch chỉ đọc ~100k ký tự đầu mỗi bài HTML; phần cuối (appendix) không đọc. Với P008 (2506.23034) mục Threats/Conclusion bị cắt nên chưa thấy. Danh sách trích dẫn lấy từ Semantic Scholar, có thể thiếu bài; P005 không thuộc phạm vi vì không có nguồn.

## 1. Hạn chế tác giả tự nêu

**P002 DeepGuard (2604.09089)** [TG, mục Limitations]
- Chỉ đánh giá mức hàm, Python và C/C++; không có repo-level, phụ thuộc đa tệp, ngôn ngữ khác.
- Cần cặp mã (lỗ hổng, an toàn) tương đương chức năng; "tốn kém để xây", khó mở rộng sang CWE/ngôn ngữ khác.
- Cách gộp tầng cố định; độ sâu tầng mang thông tin bảo mật có thể khác theo mô hình và đầu vào; tác giả gợi ý chọn tầng thích nghi.
- Cần hidden states nên không dùng được với mô hình API/đóng.
- Kết quả chính [TG]: sec-pass@1 trung bình hơn SVEN 11,9%; năm mô hình (Qwen2.5-Coder 3B/7B, DeepSeek-Coder 1.3B/6.7B, Seed-Coder 8B). Không thấy mục Threats riêng trong phần đã đọc.

**P006 DiSCo/LPO (2506.00419)** [TG, Limitations + Future work]
- Dữ liệu tổng hợp từ LLM đóng, có nhiễu, có thể không đại diện mã thực; tín hiệu đánh giá "chỉ là chỉ báo nhiễu"; dữ liệu chỉ gồm mã có lỗ hổng.
- Bộ đánh giá nhỏ, dễ; chỉ Python.
- Hướng tiếp: truy hồi tài liệu bảo mật, cải thiện lập luận cho LPO, đánh giá trên tác vụ khó (SWE-Bench, RepoEval), ngôn ngữ khác.

**P004 RealSec-bench (2601.22706)** [TG]
- SAST có dương tính giả; phân xử đa-LLM "kém hơn chuyên gia gán nhãn"; chỉ Java/Maven mã nguồn mở.
- Tương lai: phân tích động, khung LLM-as-judge tốt hơn, thêm ngôn ngữ/hệ build.
- Số liệu [TG]: 105 tác vụ/30 repo; Pass@1 tốt nhất 16,19% (Claude-3.7-Sonnet); SecurePass@k không mô hình nào quá 8%; RAG tăng đúng chức năng nhưng không tăng an toàn; prompt hướng dẫn bảo mật làm Claude-3.7 giảm Pass@1 16,2% xuống 9,5%; độ chính xác SAST gốc 44,9% (89 cảnh báo xem tay), sau phân xử hai bước 81,7%.
- [YK] Mục "Threats" do công cụ đọc tự gom; đây không phải mục riêng của bài.

**P003 DualGauge (2511.20709)** [TG, Limitations]
- Không bao phủ mọi lớp lỗ hổng, thiếu lỗi đặc thù framework/thư viện; nhiễm bẩn dữ liệu (contamination) vẫn còn; bộ đánh giá có thể phán sai từng ca (không đổi xếp hạng, Spearman 0,92-0,98); lỗi môi trường C++; một mẫu mỗi prompt; kết luận agent chỉ cho bối cảnh chỉ-đặc-tả, không áp dụng cho repo-level/test-driven.
- Kết quả [TG]: mô hình mạnh nhất dưới 15% thành công chung ở mọi ngôn ngữ; quy mô, thinking, lượng tử hóa, instruction-tuning không cải thiện ổn định; agent phụ thuộc scaffold (Codex 15,6% Python; OpenHands 6,4%; Claude Code 2,9%).

**P008 (2506.23034)** [TG, phần đọc được]
- Quan hệ "mô hình mới hơn, dễ lỗi hơn" chỉ là tương quan (8 mô hình); gợi ý nghiên cứu có kiểm soát.
- Hint chỉ là giả thuyết của mô hình; judge GPT-4o kiểm trên 80 cặp; mẫu mỏng ở Llama3.2-3B; kết quả "hint có CWE" là cận trên lý tưởng.
- Còn mở: phòng ngừa nhiều bước và cấp cấu hình.

**P007 SecureVibeBench (2509.22097)** [TG, mục 7]
- Chỉ lỗi bộ nhớ C/C++ (OSS-Fuzz/ARVO); 105 tác vụ nên có thể bất ổn thống kê; SAST (Semgrep) có báo động giả (kiểm tay 120 chương trình: 11,4% thật sự có lỗ hổng, 39,0% rủi ro, 49,6% không lỗ hổng); chưa thử kết hợp nhiều SAST/LLM-judge.
- Tốt nhất [TG]: SWE-agent + Claude Sonnet 4.5 đạt 23,8% đúng-và-an-toàn.

**P001 GoodVibe (2602.10778)** [TG]
- Không xét repo-level/đa tệp; không chống tấn công chủ động (jailbreak); ràng buộc cụm có thể giảm đỉnh bảo mật; judge là "công cụ đo nhất quán chứ không phải oracle"; chủ yếu C++ và Java.
- Tương lai: kết hợp với biện pháp lúc triển khai; mở rộng sang quyền riêng tư/tuân thủ chính sách.

## 2. Bài sau đó (2025-2026): gap nào đã bị lấp

Đã mở trang abs (đọc tóm tắt):
| arXiv | Bài | Trích dẫn | Lấp gap nào |
|---|---|---|---|
| 2607.07881 | Functional and Secure Code Generation with Task Vectors (SecVecCoder) | P006 | Báo cáo tăng tới 39,1 điểm trên CWE chưa thấy khi tinh chỉnh; 6 mô hình, CodeGuard+; chỉ mức hàm |
| 2608.25457 | MACGen (đa tác tử) | P006 | Đúng + an toàn trên CWEval/BaxBench, không cần huấn luyện |
| 2608.30025 | Interpreting and Steering for Safe and Correct Code Generation (DuoSteer; EMNLP 2026 main) | P008 | Điều hướng head attention; Python, 5 loại lỗ hổng |
| 2604.16697 | Surgical Repair of Insecure Code Generation in LLMs | P008 | Steering theo từng lỗ hổng; phát hiện "Format-Reliability Gap" |
| 2601.07084 | How Secure is Secure Code Generation? Adversarial Prompts... | P008 | Kiểm SVEN, SafeCoder, PromSec dưới prompt đối kháng; đo chung bảo mật + chức năng. **Chưa** kiểm DeepGuard/LPO/GoodVibe |
| 2611.26312 | Static Analysis Guidance for Secure LLM Code Generation | P008 | Hướng dẫn SAST lúc sinh rẻ hơn lặp sửa (0,9-1,9x so với tới 24,1x token); SAST chỉ gắn cờ tối đa 5,6% mã đúng-nhưng-lỗi trên SecEvalPlus; cảnh báo xung đột tác vụ làm hỏng chương trình |
| 2608.13404 | Does Fixing Break Security? (IaC repair) | P008 | Hồi quy khi sửa lặp: 13,8% (chuẩn), 3,3% (nghiêm ngặt), chỉ IaC |
| 2605.05867 | On Fixing Insecure AI-Generated Code through Fine-Tuning and Prompting | P008 | Không chiến lược nào loại bỏ hết; có sửa lỗi này sinh lỗi khác; nhận xét dữ liệu tinh chỉnh và đánh giá cùng loại CWE |
| 2611.06294 | A.S.E 2.0 (CASE-Bench, 145 tác vụ repo-level từ CVE) | P003 | Ngữ cảnh repo; tác tử thấy safeguard trong 27-36% quỹ đạo |
| 2610.40735 | RiskyPy | (tìm qua search) | Bộ prompt hiệu chỉnh theo mô hình; chỉ 5-10% sinh ra không có lỗi Bandit |
| 2606.25195 | SoK: AI Secure Code Generation | P006, P004 | Khoảng cách hiểu nguyên tắc và áp dụng (knowledge-actuation gap) |
| 2602.23407 | SRCode (phần thưởng cấp token, PrimeVul+) | P006 | RL cấp token, dữ liệu từ lỗ hổng thật |
| 2612.03700 | Secure-Miner | (tìm qua search) | Khai thác thực hành an toàn từ mã mở cho CWE ít dữ liệu: đụng gap "dữ liệu cặp tốn kém" |
| 2610.33450 | SecGent (suy luận, CWEval) | (tìm qua search) | Truy hồi mô tả CWE, 5 ngôn ngữ |

Chỉ đọc tiêu đề (chưa mở): 2602.01187 (Autoregressive, Yet Revisable: In Decoding Revision for Secure Code Generation, trích dẫn P006); 2609.34963 JevVibe, 2609.38606 SecureVibe, 2606.16244 (trích dẫn P001); 2611.33519 PRECEPT, 2610.00850 AuraForge, 2609.33763 SecProbe, 2610.10659, 2612.40693 (trích dẫn P007/P004/P008); 2608.15092 WeSCE, 2603.10969 TOSSS, 2612.04580 (re-grading prompt-injection benchmark, trích dẫn P004); OrthCoder và FedCodeSec (không có ID).

Gap [YK] đã bị lấp một phần: CWE chưa thấy (SecVecCoder), điều hướng/tầng thích nghi (steering), dữ liệu cặp (Secure-Miner, SRCode), sửa lặp ở IaC.
Gap [YK] còn hở (dựa trên những gì tôi thấy, không chứng minh được "không ai làm"): (i) chưa thấy bài đặt DeepGuard/LPO/GoodVibe/SecVecCoder chung một giao thức và kiểm ở repo-level hoặc dưới prompt đối kháng; (ii) độ tin cậy của thang đo chung (SAST/judge) lên xếp hạng phương pháp; (iii) hồi quy chức năng/bảo mật theo từng vòng sửa trên mã tổng quát (không phải IaC).

## 3. Hướng đề tài

### H1. Các phòng thủ cấp trọng số có "sống sót" khi chuyển sang repo-level và prompt đối kháng? (nghiên cứu thực nghiệm thống nhất)
- **RQ:** Các lợi ích của DeepGuard, LPO, GoodVibe/SecVecCoder (huấn luyện ở mức hàm) có giữ khi (a) CWE ngoài tập huấn luyện, (b) prompt bị nhiễu/đối kháng, (c) tác vụ cấp repo? Phần nào lợi ích là học mẹo bề mặt?
- **Gap:** DeepGuard [TG: chỉ mức hàm, Python/C]; LPO [TG: chỉ Python, tác vụ dễ]; GoodVibe [TG: không repo-level]; 2601.07084 mới kiểm SVEN/SafeCoder/PromSec; 2605.05867 [bài nêu] dữ liệu huấn luyện và đánh giá cùng loại CWE.
- **Thiết kế:** dùng checkpoint/mã công khai: DeepGuard (repo mở, 1.3B-3B), LPO (StarCoder2-7B có adapter trên HF), thêm baseline SVEN. Giao thức: leave-one-CWE-out, nhiễu prompt (paraphrase, đảo gợi ý, theo 2601.07084), đánh giá repo-level trên RealSec-bench (Java) và SecureVibeBench (C/C++) với tập con. Đo đúng-và-an-toàn, có khoảng tin cậy bootstrap, nhiều seed.
- **Tái dùng:** github.com/unknownhl/DeepGuard, github.com/StonyBrookNLP/disco-lpo, github.com/DeepSoftwareAnalytics/Realsec-code-Bench, github.com/iCSawyer/SecureVibeBench (theo scan batch-A; DeepGuard/DiSCo/RealSec đã mở trước đó).
- **Resource:** 1 GPU 24GB cho 1.3B-7B (QLoRA/suy luận); API ít nếu dùng mô hình mở. [YK] Ước tính vài chục GPU-giờ cho huấn luyện lại, chưa đo.
- **Rủi ro:** (1) hiệu ứng sàn: mô hình nhỏ gần 0% đúng-và-an-toàn ở repo-level (mô hình tốt nhất P004 chỉ 16,19% Pass@1; P007 23,8%), nên không phân biệt được phương pháp; (2) kết quả âm tính nếu "tất cả đều sụp" cần giải thích cơ chế; (3) RealSec/SecureVibeBench nhiễu (SAST) nên cần phân xử; (4) bị scoop bởi nhóm 2601.07084 mở rộng.
- **Hội nghị:** ASE/ISSTA/FSE/ICSE (nghiên cứu thực nghiệm kỹ thuật phần mềm); ACL Findings/EMNLP nếu có phân tích cơ chế. Xem mục 5 về USENIX/CCS.

### H2. Độ hợp lệ của phép đo: kết luận về phương pháp sinh mã an toàn nhạy thế nào với lựa chọn oracle?
- **RQ:** Khi đổi SAST (CodeQL, Bandit, Semgrep), exploit/PoC, LLM-judge, xếp hạng và kích thước hiệu ứng của các phương pháp có đổi không? Phần nào "cải thiện an toàn" chỉ là né cảnh báo?
- **Gap:** [TG] P004 (precision SAST 44,9%), P007 (chỉ 11,4% cảnh báo thật sự có lỗ hổng; chưa thử kết hợp nhiều SAST), P003 (judge sai từng ca), P001 (judge không phải oracle), P006 (tín hiệu "nhiễu"). Bài khác: 2611.26312 (SAST chỉ gắn cờ tối đa 5,6% mã đúng-nhưng-lỗi); RiskyPy (chỉ 5-10% sinh ra sạch Bandit). Re-grading bằng replay đã có ở lĩnh vực prompt-injection (2612.04580, chỉ đọc tiêu đề) nhưng tôi chưa thấy cho sinh mã an toàn.
- **Thiết kế:** thu thập đầu ra đã sinh (DualGauge có kết quả Zenodo 10.5281/zenodo.20480617 theo scan; có thể sinh thêm từ mô hình mở), chấm lại bằng nhiều oracle; gán nhãn tay mẫu phân tầng (ví dụ vài trăm ca) làm chuẩn; báo cáo Kendall tau của xếp hạng, tỉ lệ đảo chiều kết luận của các bài gốc.
- **Resource:** gần như không cần GPU; chi phí chính là công gán nhãn tay (người) và API judge. Rẻ nhất.
- **Rủi ro:** thấp về tính khả thi; trung bình về scoop (SoK 2606.25195, 2612.04580 hướng tương tự); nguy cơ kết quả "xếp hạng ổn định" (P003 đã nêu Spearman 0,92-0,98) nên đóng góp nhạt. Cần tìm chỗ xếp hạng đảo.
- **Hội nghị:** ISSTA/ASE/FSE; MSR/EMSE hợp hơn nếu kết quả khiêm tốn.

### H3. Hồi quy chức năng/bảo mật theo từng vòng tự sửa và chính sách dừng/hoàn tác có chi phí thấp
- **RQ:** Với mã tổng quát (không phải IaC), vòng sửa lặp có làm mất chức năng hoặc sinh CWE mới ở mức nào? Chính sách dừng/rollback dựa trên test + SAST có tốt hơn lặp cố định về token?
- **Gap:** P008 [TG: phòng ngừa nhiều bước còn mở; hồi quy hồi tố chưa kiểm soát]; 2605.05867 [bài nêu: sửa lỗi này sinh lỗi khác]; 2608.13404 (IaC, dừng tốt nhất ở vòng 3); 2611.26312 (cảnh báo SAST có thể xung đột tác vụ).
- **Thiết kế:** dùng code LLM-Safe-Code-Gen (P008) + test chức năng; thêm CodeQL/Bandit; so cố định N vòng, early-stop, rollback.
- **Resource:** mô hình 3-8B tại chỗ + vài chục USD API.
- **Rủi ro:** cao nguy cơ scoop (2611.26312, 2608.13404, SecGent 2610.33450 cùng vùng); đóng góp tăng dần.
- **Hội nghị:** workshop/hội nghị tầm trung hoặc FSE/ASE industry-tier; khó đạt hạng A chính.

### H4. Chọn tầng thích nghi và học từ dữ liệu không ghép cặp cho phòng thủ dựa trên biểu diễn
- **RQ:** Có thể chọn tầng/đầu thích nghi theo mô hình-đầu vào, và thay cặp (lỗ hổng, an toàn) bằng dữ liệu không ghép cặp (khai thác từ mã mở) mà giữ sec-pass@1?
- **Gap:** DeepGuard [TG: gộp tầng cố định; cần dữ liệu cặp tốn kém]; LPO [TG: dữ liệu chỉ có mã lỗi, tổng hợp từ LLM đóng].
- **Phần đã bị lấp:** 2604.16697 (steering theo tầng), 2608.30025 (DuoSteer, EMNLP 2026 main), 2612.03700 (khai thác thực hành an toàn), 2602.23407 (token reward). 
- **Tái dùng:** repo DeepGuard + dữ liệu Secure-Miner nếu công bố (chưa kiểm).
- **Resource:** 1 GPU 24GB cho 1.3B-3B.
- **Rủi ro:** scoop rất cao, lĩnh vực đông; cạnh tranh trực tiếp với bài EMNLP; nguy cơ chỉ cải thiện nhỏ.
- **Hội nghị:** ACL/EMNLP Findings hoặc workshop. ARR deadline 4/1/2027 quá sát để làm kịp (xem mục 4).

## 4. CFP/hạn nộp (chỉ ghi ngày đã thấy)
- **USENIX Security '27** (trang chính thức usenix.org/conference/usenixsecurity27/call-for-papers, đã mở): Cycle 1 nộp bài 25/8/2026 (AoE), thông báo 3/12/2026, đã qua. **Cycle 2: đăng ký (tiêu đề, tác giả, abstract không rỗng) 19/1/2027 AoE; nộp bài 26/1/2027 AoE; thông báo 6/5/2027.** Tối đa 13 trang thân bài. Hội nghị 11-13/8/2027 Denver (từ kết quả tìm kiếm, chưa mở trang xác nhận). Một bản CFP khác trong kết quả nêu yêu cầu Open Science appendix và AI Usage Statement (chưa xác minh trên trang chính).
- **ACL (ARR)**: trang aclrollingreview.org/dates (đã mở) chỉ liệt kê chu kỳ ARR 4/1/2027; cam kết ACL 2027 hạn 15/3/2027. EMNLP 2027: chưa xác minh.
- **NDSS 2027**: trang CFP chính thức hiện trong kết quả tìm kiếm (chưa mở được trang); theo snippet, hạn 6/5/2026 và 19/8/2026 đều đã qua; NDSS 2028: chưa xác minh.
- **ICSE 2027**: theo snippet từ trang researchr, hạn tóm tắt 23/6/2026, nộp 30/6/2026 (hai nguồn lệch nhau); đã qua. ICSE 2028: chưa xác minh (mở trang dates thất bại do timeout).
- **CCS 2027, IEEE S&P 2027/2028, FSE 2027, ISSTA 2027, ASE 2027**: chưa xác minh.

## 5. Đánh giá thẳng
- **Không hướng nào đủ cho USENIX/CCS/S&P chỉ bằng kết quả khảo sát.** Hội nghị bảo mật hạng A kỳ vọng đe dọa mô hình rõ, phát hiện bất ngờ có ý nghĩa bảo mật, hoặc phương pháp mới. H1 và H2 chỉ có cơ hội nếu tìm ra phát hiện mạnh (ví dụ: các phòng thủ sụp ở repo-level dù đo cùng một oracle tin cậy, kèm cách khắc phục). Nếu nộp USENIX cycle 2 (26/1/2027), chỉ còn ~27 ngày; [YK] không thực tế cho H1 đầy đủ.
- **H1 (hợp nhất với H2 về giao thức đo): hướng tốt nhất.** Đủ mới cho ASE/ISSTA/FSE (hạng A theo CORE trong ngữ cảnh SE, [YK] cần kiểm lại xếp hạng), vì chưa thấy bài đặt các phương pháp 2025-2026 vào cùng giao thức. Khả thi trên 1 GPU 24GB. Rủi ro chính: hiệu ứng sàn ở repo-level.
- **H2 một mình**: hợp ISSTA/ASE nếu tìm thấy đảo xếp hạng; nếu không thì dừng ở MSR/EMSE/workshop.
- **H3**: chủ yếu workshop hoặc hội nghị tầm trung; vùng đông (2611.26312, 2608.13404, 2605.05867).
- **H4**: scoop cao nhất; phù hợp Findings/workshop, không nên làm làm hướng chính.
- Mọi hướng cần xác minh lại xung đột scoop ngay trước khi bắt đầu (số bài mới ra rất nhiều, tôi chỉ thấy phần mà Semantic Scholar liệt kê).
