# Các hướng nghiên cứu ngoài threat modeling và bài báo 2022 – 2026

> Cập nhật: 29/12/2026. Mục tiêu: chọn đề tài gửi tạp chí.
> Gồm 164 bài có trên arXiv, chia 10 hướng, đăng lần đầu từ 01/2022 đến 12/2026.

## Cách tổng hợp và giới hạn

- **Nguồn:** arXiv API (tìm theo từ khoá từng hướng, bổ sung một số bài nền tảng) và Crossref để đối chiếu nơi công bố.
- **Nơi công bố** có 3 mức: có link **DOI** là đã khớp trên Crossref (90 bài); *(theo tác giả)* là dựa vào ghi chú trên arXiv (12 bài); **Preprint** là chưa tìm thấy bản công bố (62 bài, có thể đã được đăng ở nơi khác).
- **Nội dung chính** tóm tắt từ **abstract**, chưa đọc toàn văn. Cần đọc bài gốc trước khi trích dẫn số liệu.
- Đây **không phải** systematic review: bài chỉ có trên IEEE/ACM/Elsevier mà không có trên arXiv hầu hết bị bỏ sót.
- Các "câu hỏi còn mở" là **giả thuyết**, chưa phải khoảng trống đã được chứng minh.

## 10 hướng

Cột "Phù hợp" là đánh giá chủ quan cho nhóm nhỏ, ngân sách hạn chế, muốn gửi tạp chí.

| # | Hướng | Số bài | Phù hợp | Lưu ý |
|---|---|---|---|---|
| 01 | [Bảo mật LLM agent](01-llm-agent-security/README.md) | 21 | Trung bình | Rất đông, nhiều nhóm lớn tham gia. Khó cạnh tranh nếu đề xuất thêm một phòng thủ mới. |
| 02 | [Chuỗi cung ứng phần mềm (gói độc hại, SBOM)](02-software-supply-chain/README.md) | 28 | Cao | Phát hiện gói độc hại bằng ML/LLM đã đông. Phần chất lượng SBOM còn chỗ hơn. |
| 03 | [An toàn của code do AI sinh](03-ai-generated-code/README.md) | 16 | Trung bình | Riêng package hallucination đã gần bão hoà. Nghiên cứu người dùng cần duyệt đạo đức và tuyển người tham gia. |
| 04 | [Kiểm soát truy cập và API (BAC, BOLA/IDOR)](04-access-control-api/README.md) | 13 | Khá | Đang nóng rất nhanh. So sánh độc lập chỉ khả thi nếu tác giả các công cụ công bố mã nguồn; cần kiểm tra trước. |
| 05 | [Bảo mật CI/CD và Infrastructure as Code](05-cicd-iac/README.md) | 18 | **Cao** | Có 5 bài sát chủ đề chỉ trong 11–12/2026, nên cần làm nhanh. |
| 06 | [Chuỗi cung ứng mô hình ML](06-ml-model-supply-chain/README.md) | 9 | Khá | Phải xử lý mẫu mã độc nên cần môi trường cách ly. Tạo kỹ thuật né mới cần quy trình công bố có trách nhiệm. |
| 07 | [LLM phát hiện và sửa lỗ hổng](07-vulnerability-detection-repair/README.md) | 16 | Thấp | Hướng đông nhất trong 10 hướng. Chỉ nên vào khi có dữ liệu riêng hoặc góc nhìn về phương pháp đánh giá. |
| 08 | [Ưu tiên vá lỗ hổng](08-vulnerability-prioritization/README.md) | 14 | **Cao** | KEV rất hiếm trong dependency (5 lỗ hổng trên 924 repo npm ở KEVGraph), nên dễ thiếu mẫu dương. |
| 09 | [Quyền riêng tư ứng dụng di động](09-mobile-privacy/README.md) | 19 | **Khá** | Cần người hiểu luật để chuyển điều luật thành tiêu chí đo. Cẩn trọng khi nêu tên app vi phạm. |
| 10 | [Fuzzing dùng LLM](10-llm-fuzzing/README.md) | 10 | Thấp | Tốn tài nguyên tính toán và cần kỹ năng hệ thống. Người phản biện yêu cầu thống kê chặt. |

## Ba đề xuất nên xem xét

### A. Bản sửa bảo mật cho GitHub Actions do LLM tạo có đáng tin không? (khuyến nghị)

- **Ý tưởng:** TerraProbe cho thấy nhiều bản sửa Terraform chỉ làm scanner im lặng. Với GitHub Actions, các bài hiện có chủ yếu đánh giá bản sửa bằng **phân tích tĩnh**. Đề xuất này kiểm chứng **lúc chạy**: thử khai thác lại sau khi sửa.
- **RQ1:** Bao nhiêu bản sửa qua được scanner nhưng vẫn khai thác được (sửa giả)?
- **RQ2:** Bao nhiêu bản sửa làm hỏng hoặc đổi hành vi khi workflow chạy thật?
- **RQ3:** Kiểm tra tĩnh nào (scanner, actionlint, so quyền, so diff) dự đoán tốt nhất kết quả lúc chạy?
- **Cách làm:** chọn các lớp lỗ hổng khai thác được (chèn lệnh qua dữ liệu sự kiện, `pull_request_target`, quyền quá rộng, agentic injection) → dựng lại trong repo cách ly **do nhóm sở hữu** → LLM sửa → chạy test chức năng và exploit → 2 người chấm các ca không rõ.
- **Khác với bài gần nhất** (đã đọc các đoạn đánh giá và threats to validity trong toàn văn, chưa đọc trọn bài):
  - [GHA-SmellFix](https://arxiv.org/abs/2611.14963) đã đánh giá tĩnh việc sửa smell, gồm cả ảnh hưởng tiềm tàng tới hành vi, nhưng ghi rõ **không chạy workflow**, 19 smell không gồm lỗi chèn lệnh, và nêu "sandboxed CI execution" là việc tương lai. Nhóm tác giả này có thể làm trước.
  - [WorkflowBP](https://arxiv.org/abs/2611.22519) có 4 lớp kiểm tra tĩnh nhưng chỉ chạy thử **17 workflow**, và nhắm vào backport bản vá có sẵn.
- **Rủi ro chính:** nhiều workflow cần secret hoặc dịch vụ ngoài nên không chạy lại được. Tỷ lệ dựng lại được quyết định cỡ mẫu.
- **Vì sao phù hợp:** dữ liệu công khai, không cần GPU, nối tiếp tài liệu [05 – DevSecOps](../ssdlc/05-devsecops-metrics.md) của repo.
- **Tạp chí phù hợp:** Empirical Software Engineering, Journal of Systems and Software.

### B. Sai số của SBOM làm lệch thứ tự vá lỗ hổng bao nhiêu?

- **Ý tưởng:** nối hai mảng đang tách rời: chất lượng SBOM (hướng 02) và ưu tiên lỗ hổng (hướng 08).
- **RQ1:** Cùng một dự án, đổi công cụ tạo SBOM thì danh sách ưu tiên thay đổi bao nhiêu?
- **RQ2:** Lỗ hổng thật sự reachable bị đẩy xuống hoặc biến mất vì lỗi SBOM nào?
- **RQ3:** Coi quan hệ thiếu là "chưa biết" thay vì "không reachable" cải thiện được bao nhiêu?
- **Khác với bài gần nhất:** [CAPE](https://arxiv.org/abs/2610.13071) đề xuất cách chấm điểm mới; [2607.22140](https://arxiv.org/abs/2607.22140) đã chạm tới RQ3 nhưng phần minh hoạ chỉ có 18 SBOM.
- **Rủi ro chính:** KEV quá hiếm trong dependency, nên cần thước đo khác ngoài KEV.
- **Tạp chí phù hợp:** Computers & Security, Journal of Systems and Software.

### C. App Android tại Việt Nam và Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15

- **Ý tưởng:** đối chiếu ba nguồn: chính sách riêng tư tiếng Việt, nhãn Data Safety, hành vi thật của app.
- **RQ1:** Ba nguồn lệch nhau ở loại dữ liệu nào?
- **RQ2:** Tỷ lệ app đáp ứng các yêu cầu **đo được** của luật?
- **RQ3:** LLM trích xuất chính sách tiếng Việt chính xác đến đâu so với người?
- **Khác với bài gần nhất:** [Disclosure Divergence](https://arxiv.org/abs/2607.14442) đã làm trên 6.051 app nhưng chỉ so hai loại khai báo. Điểm mới phải nằm ở **hành vi thật, tiếng Việt và luật Việt Nam**; chỉ đổi quốc gia là chưa đủ.
- **Lợi thế:** dữ liệu và ngôn ngữ mà nhóm nước ngoài khó làm. Đã có tiền đề XLMR4MD trên Computers & Security.
- **Tạp chí phù hợp:** Computers & Security, Journal of Information Security and Applications.

## Việc cần làm trước khi chốt

1. Đọc toàn văn các bài được ghi "đối thủ gần nhất".
2. Tìm lại trên Scopus, IEEE Xplore, ACM DL để bù phần arXiv bỏ sót.
3. Làm pilot nhỏ. Với đề xuất A: khoảng 30 workflow và 1 LLM, đo hai con số: tỷ lệ workflow dựng lại chạy được và tỷ lệ sửa giả. Nếu một trong hai quá thấp thì đổi hướng.

## Cấu trúc thư mục

| File | Nội dung |
|---|---|
| `NN-*/README.md` | Danh sách bài và phân tích từng hướng |
| `papers.json` | Metadata, nơi công bố và nguồn xác minh |
| `references.bib` | BibTeX (tên viết hoa và loại mục nên kiểm lại trước khi nộp bài) |
| `download_pdfs.py` | Tải PDF về `NN-*/pdf/` |

**PDF không được commit** vì repo công khai và bản quyền thuộc tác giả hoặc nhà xuất bản. Tải về máy bằng:

```bash
python3 research/papers/download_pdfs.py                 # tất cả
python3 research/papers/download_pdfs.py 05-cicd-iac     # một hướng
```
