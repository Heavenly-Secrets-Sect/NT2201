# Gợi ý chọn đề tài: khả năng tái lập và resource

> Nguồn: quét 127 đề tài trong [danh-sach-de-tai.md](danh-sach-de-tai.md) bằng 7 subagent (batch A–G), kết quả chi tiết từng bài nằm trong [scan/](scan/). Tra cứu thực hiện ngày 30/12/2026.

## Cách đọc và độ tin cậy

- Tiêu chí: có mã nguồn công khai, có dữ liệu công khai, chạy được với GPU nhỏ hoặc API vài chục USD, ít rào cản (người tham gia, dữ liệu nội bộ, môi trường nặng).
- Các repo ở danh sách chọn bên dưới đã được **kiểm tra lại bằng `gh api`**: repo tồn tại, không bị archive. Giấy phép lấy từ GitHub; ô trống nghĩa là repo không khai báo giấy phép, cần xem README trước khi dùng lại.
- Việc repo thuộc **tác giả bài** chỉ được xác nhận khi bài hoặc trang bài nêu link. Chi tiết nằm trong cột Lưu ý.
- **Cột Resource, Mô hình trong `scan/` nhiều chỗ chỉ dựa vào abstract**, hoặc suy ra (ghi `[suy ra]`, `[S]`). Cần đọc lại bài và README trước khi cam kết.
- Mức Cao/Vừa/Thấp trong `scan/` do từng subagent tự chấm, thang chưa hoàn toàn thống nhất. Một số bài chấm Cao dù chưa thấy repo (P035, P059, P071, P117, P124, P125). **Không dùng mức này một mình để chọn đề tài.**
- Chưa chạy thử bất kỳ repo nào. "Tái lập được" ở đây nghĩa là có đủ điều kiện, chưa phải đã chạy lại thành công.

Phần lớn trong 127 bài chưa có mã nguồn xác minh được. Từng bài xem trong `scan/`. Một số bài ở danh sách "cần tránh" (ví dụ P121, P127) mới chỉ được đọc một phần, nên chưa loại trừ hẳn là có artifact.

## Danh sách ưu tiên (code đã kiểm tra lại, resource vừa sức)

| Hạng | Mã | Đề tài | Repo | Resource ước lượng | Hướng mở rộng nâng cao | Lưu ý |
|---|---|---|---|---|---|---|
| 1 | P002 | DeepGuard: sinh mã an toàn | [unknownhl/DeepGuard](https://github.com/unknownhl/DeepGuard) (MIT) | Mô hình open 1.3B–8B; README nêu 80GB+ VRAM cho mô hình lớn, mô hình nhỏ chạy GPU nhỏ `[suy ra]` | Ablation số tầng và cách gộp trên mô hình nhỏ; thử CWE ngoài tập huấn luyện | Cần CodeQL |
| 2 | P006 | LPO trên DiSCo: sinh mã an toàn | [StonyBrookNLP/disco-lpo](https://github.com/StonyBrookNLP/disco-lpo) | StarCoder2-7B, QLoRA trên GPU 24GB `[suy ra]` | So LPO với DPO/SimPO trên Qwen2.5-Coder-7B; thêm benchmark SecurityEval | Dữ liệu và checkpoint có trên HuggingFace |
| 3 | P011 + P025 | VulTrial và VulAgent: phát hiện lỗi bằng đa tác tử | [TitanCAProject/VulTrial](https://github.com/TitanCAProject/VulTrial) (Apache-2.0), [HotFrom/VulAgent](https://github.com/HotFrom/VulAgent) | Bài ghi khoảng $7–32 cho cả tập test PrimeVul 435 cặp | Thay GPT bằng Qwen/LLaMA cục bộ, đo độ tụt và số vòng phản biện đổi kết luận | Repo VulTrial chưa xác nhận là chính thức |
| 4 | P009 | VulnGym: đánh giá tác tử phát hiện lỗi cấp kho mã | [Tencent/VulnGym](https://github.com/Tencent/VulnGym) | Nhiều mô hình open-weight, có dataset HuggingFace | Đo phương sai theo seed và chi phí mỗi lần chạy | README mở rộng so với bài |
| 5 | P023 | Đánh giá thực tế JIT vulnerability prediction | [AI4Code-HUST/VulGuard](https://github.com/AI4Code-HUST/VulGuard) (MIT) | Không cần API | So chia dữ liệu ngẫu nhiên với theo thời gian | Link Figshare trả HTTP 202, chưa xác nhận nội dung |
| 6 | P110 | Package hallucination quy mô lớn | [Spracks/PackageHallucination](https://github.com/Spracks/PackageHallucination) | Mô hình open 7B cần GPU 16–24GB | Đối chiếu ảnh chụp PyPI/npm theo thời điểm, đo gói bịa đã bị đăng ký | Dữ liệu Zenodo; số mẫu lệch giữa các phiên bản bài |
| 7 | P108 | Phòng thủ lúc suy luận chống package hallucination | [Zenodo 21786704](https://zenodo.org/records/21786704) | Mô hình 7–8B cần GPU 24GB+ | Chuẩn hóa thư viện chuẩn theo phiên bản, đo lại báo nhầm | Chỉ có artifact Zenodo, chưa kiểm nội dung |
| 8 | P101 | SkillLeakBench: lộ thông tin xác thực qua skill của tác tử | [AgentSkillsPrivacy/SkillLeakBench](https://github.com/AgentSkillsPrivacy/SkillLeakBench) (MIT) | Phân tích offline, chạy được trên laptop | Bộ tiêu chí duyệt trước khi cài, đo đồng thuận hai người; thêm quét tĩnh | Pipeline đầy đủ cần token và Docker |
| 9 | P079 | CIPR: đầu độc kho mã nhắm vào tác tử lập trình | [StarConnor/CIPR](https://github.com/StarConnor/CIPR) | API hoặc mô hình cục bộ `[suy ra]` | Chạy một agent CLI với mô hình open-weight, đo nhất quán khi đổi cách diễn đạt | Docker; phần agent IDE cần VMware, có thể bỏ |
| 10 | P074 | GitInject: prompt injection trong CI/CD | [ceferisbarov/GitInject](https://github.com/ceferisbarov/GitInject) (Apache-2.0) | API trả phí, có `--dry-run` | Workflow tự dựng với Qwen; đo biện pháp không đọc cấu hình từ PR chưa merge | Cần tài khoản GitHub riêng để thử; chỉ chạy trong môi trường cô lập |
| 11 | P053 | TrickCatcher: sinh ca kiểm thử | [RinCloud/TrickCatcher](https://github.com/RinCloud/TrickCatcher) | Gần như không tốn GPU, phân tích bằng notebook | Thay LLM sinh bằng mô hình open-weight; tách ca biên và ca thường | Repo không nêu cách chạy lại phần sinh |
| 12 | P032 | LoopRepair: sửa lỗi lặp theo vị trí và vết | [Fino2020/LoopRepair](https://github.com/Fino2020/LoopRepair) | Khoảng $2 API (GPT-4o-mini), CPU, không GPU | Thay bằng mô hình open cục bộ; ablation vị trí lỗi và vết thực thi | Docker image 24,6GB; dataset chỉ 40 lỗ hổng |
| 13 | P115 | BackportBench: backport bản vá | [BackportBench/BackportBench](https://github.com/BackportBench/BackportBench) (MIT) | Mô hình nhỏ chạy được | So áp dụng, biên dịch, vượt kiểm thử theo khoảng cách phiên bản | Docker |
| 14 | P119 | IAM Policy Autopilot | [awslabs/iam-policy-autopilot](https://github.com/awslabs/iam-policy-autopilot) (Apache-2.0) | Chỉ CPU, không dùng LLM | So với quyền tối thiểu đã xác nhận, đo thừa và thiếu quyền | Là công cụ, không phải mã tái lập bài; cần tự dựng bộ đối chiếu |
| 15 | P113 | SBOMCtl: trao đổi SBOM bảo mật | [TSELab/SBOMCtl](https://github.com/TSELab/SBOMCtl) (Apache-2.0) | Nhẹ | Đo yêu cầu kiểm toán trả lời được theo từng vai trò | Có Zenodo |

## Dự phòng (code có, nhưng nặng hơn hoặc rào cản)

| Mã | Đề tài | Vì sao là dự phòng |
|---|---|---|
| P036 | SAN2PATCH ([acorn421/san2patch](https://github.com/acorn421/san2patch), MIT) | Chủ đề tốt; chưa đọc kỹ yêu cầu resource |
| P004 | RealSec-bench ([repo](https://github.com/DeepSoftwareAnalytics/Realsec-code-Bench)) | Benchmark kho mã thực, môi trường có thể nặng |
| P008 | Tự sửa lỗi an toàn của LLM ([repo](https://github.com/Ziyu-Yao-NLP-Lab/LLM-Safe-Code-Gen)) | Bài dùng A100/H100 80GB, cần giảm mô hình |
| P030 | L-AVRBench ([repo](https://github.com/rimwoohan/L-AVRBench)) | Có Docker; chưa đọc yêu cầu resource |
| P017 | MAVUL ([repo](https://github.com/youpengl/MAVUL)) | Đa tác tử; chi phí chưa rõ |
| P078, P084 | JAWS-Bench ([repo](https://github.com/amazon-science/JAWS-Bench)), CodeAttack ([repo](https://github.com/renqibing/CodeAttack), MIT) | Jailbreak; cần giữ trong môi trường cô lập |
| P044 | PatchAgent ([repo](https://github.com/cla7aye15I4nd/PatchAgent), Apache-2.0) | Docker nặng, phải trả API |
| P070 | DecompileBench ([repo](https://github.com/Jennieett/DecompileBench)) | Cần Docker và LLVM 18; nên dùng tập con |
| P072 | Binary embedding (Qwen2.5-Coder-0.5B) | Link repo lấy từ trang poster NeurIPS, chưa mở |
| P059 | ICL4Decomp | Bài nói có repo nhưng không có URL; dữ liệu công khai, khoảng $3 API và 2 GPU A6000 |
| P086, P095, P097 | CyberGym ([repo](https://github.com/sunblaze-ucb/cybergym), Apache-2.0), PentestEval ([repo](https://github.com/Richael-y/PentestEval), MIT), HonestCyberEval | Đánh giá năng lực tấn công; tập con chạy được nhưng phải làm trong môi trường cô lập |

## Cần tránh khi chọn track tái lập

- **Không có code hoặc dữ liệu xác minh được:** P001 (GoodVibe), P005, P014, P015, P018, P019, P026, P028, P029, P031, P033, P037, P039, P041, P042, P045, P048, P050, P057, P060–P063, P065, P066, P068, P073, P076, P077, P080–P082, P085, P089–P092, P096, P111, P112, P114, P116, P118, P121, P122, P126, P127.
- **Dữ liệu nội bộ hoặc hệ thống riêng:** P045 (Google), P062 (Google), P126 (dữ liệu công ty).
- **Cần người tham gia hoặc thiết bị:** P056 (nghiên cứu người dịch ngược), P125 (theo dõi mắt; có gói Zenodo nhưng không tái lập được quy mô).
- **Tên bài không khớp bài tìm được, cần đối chiếu với file gốc của giảng viên:** P038 (gần nhất REFINE, arXiv 2510.03588), P100 (gần nhất "LLMware", arXiv 2602.10758), P107 (gần nhất CSAgent, arXiv 2509.22256), P098, P102, P105, P106, P080.
- **Repo rỗng hoặc 404:** P069 (rỗng), P016 (404), P043 (404).

## Vấn đề an toàn khi tái lập

Các đề tài về khai thác lỗ hổng và tấn công tác tử (P074–P079, P081, P084–P097) cần làm trong môi trường cô lập, với tài khoản và hệ thống thử riêng, không chạy lên hệ thống thật hay dịch vụ của bên thứ ba. Nên chốt với giảng viên trước khi chọn.

## Gợi ý chọn

- **Ít rủi ro nhất cho track 1:** P002, P006, P023, P053, P110 (có code, có dữ liệu, ít hoặc không cần API).
- **Phù hợp track 2 (mở rộng nâng cao):** P011/P025 (thay GPT bằng mô hình cục bộ), P009 (phương sai theo seed), P101 (tiêu chí duyệt skill), P108/P110 (package hallucination theo thời điểm).
- Trước khi chốt, mỗi nhóm nên **chạy thử repo một ngày** để xác nhận môi trường, và đọc lại README đầy đủ. Danh sách này mới cho biết ai đủ điều kiện, chưa cho biết ai chạy được.
