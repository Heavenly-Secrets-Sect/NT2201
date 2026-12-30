# Ghi chú buổi 2

> Môn: An toàn ứng dụng và hệ thống – NT2201.26.2.CH.01
> Ngày học: _(điền)_
> Tài liệu: [Danh mục đồ án (127 đề tài)](danh-sach-de-tai.md) · [CSV gốc của giảng viên](official-NT2201_DanhMuc_DoAn_HK2_2026-2027_v2.csv) · [Bài báo buổi 1](../buoi-1/papers/README.md)

## 1. Nội dung bài giảng

_(ghi trong lúc học)_

-

## 2. Đồ án môn học

### Mục tiêu đồ án

1. **Xác định vấn đề an toàn:** nêu rõ lỗ hổng, mối đe dọa hoặc khoảng trống cần giải quyết.
2. **Thiết kế thực nghiệm:** đặt câu hỏi nghiên cứu, chọn dữ liệu, cách đo và đối chứng.
3. **Đề xuất và bảo vệ:** đưa ra giải pháp hoặc kết luận, rồi bảo vệ trước giảng viên.

### Hướng đề tài

Danh mục có **19 nhóm** chủ đề (đã xác nhận), tổng 127 đề tài. Chi tiết từng nhóm xem [danh-sach-de-tai.md](danh-sach-de-tai.md#tổng-quan).

### Hai track

| Track | Tên | Trọng tâm | Trạng thái |
|---|---|---|---|
| 1 | Nghiên cứu cơ bản | Chủ yếu **tái lập** kết quả bài báo ở **môi trường, phạm vi nhỏ**: chạy thử, đánh giá **khả năng tái lập** so với bài gốc và **so sánh đối chứng** | Đã ghi nhận |
| 2 | Nghiên cứu nâng cao | Tìm **ngách nghiên cứu**, đưa ra **giả thuyết mới**, **so sánh** các phương pháp và **bóc tách** từng phương pháp (ablation); cần có đóng góp và sức thuyết phục cao. Cần **nộp ở hội nghị hạng A** | Đã ghi nhận |

**Track 1: cách triển khai** _(nhóm tự đề xuất, không phải yêu cầu của giảng viên)_

1. **Thu nhỏ phạm vi:** chọn một hoặc hai kết quả chính, lấy tập con dữ liệu hoặc mô hình nhỏ hơn. Ghi rõ đã thu nhỏ những gì và cách chọn tập con.
2. **Dựng môi trường và chạy thử:** chạy vài mẫu trước để kiểm tra mã nguồn, dữ liệu, thời gian và chi phí. Nếu không chạy được thì đổi phạm vi hoặc đổi đề tài sớm.
3. **Tái lập:** chạy trên toàn bộ phạm vi đã chọn, ghi phiên bản, cấu hình, số lần chạy.
4. **So với bài gốc:** điền bảng bên dưới và giải thích chênh lệch.
5. **So sánh đối chứng:** so với một phương pháp nền trên cùng dữ liệu và cùng thước đo, mỗi lần chỉ đổi một yếu tố.
6. **Kết luận về khả năng tái lập:** tái lập được, tái lập một phần hay không tái lập được, kèm lý do.

| Kết quả cần tái lập | Thiết lập bài gốc | Thiết lập của nhóm | Số trong bài | Số nhóm đo | Chênh lệch và lý do | Mức tái lập |
|---|---|---|---|---|---|---|
| | | | | | | |

Vì phạm vi đã thu nhỏ, số đo không so trực tiếp được với số của bài gốc. Nên so thêm xu hướng (phương pháp nào tốt hơn, hơn khoảng bao nhiêu); nếu bài có công bố kết quả từng mẫu thì tính lại số của bài trên đúng tập con đó.

Khi chọn đề tài cho track 1, ưu tiên bài có mã nguồn và dữ liệu công khai, chạy được với tài nguyên của nhóm. Cột *Gợi ý mở rộng và đánh giá* trong [danh mục](danh-sach-de-tai.md) thường đã nêu sẵn phép so sánh có thể dùng làm đối chứng.

**Track 2: cách triển khai** _(nhóm tự đề xuất, không phải yêu cầu của giảng viên)_

1. **Tìm ngách:** đọc các bài cùng nhóm chủ đề, chỉ ra điều chưa ai làm hoặc làm chưa đủ, kèm trích dẫn.
2. **Đặt giả thuyết:** viết thành câu kiểm chứng được, nêu trước kết quả nào sẽ bác bỏ nó.
3. **So sánh phương pháp:** chạy phương pháp đề xuất và các phương pháp hiện có trên cùng dữ liệu, cùng thước đo, cùng ngân sách.
4. **Bóc tách phương pháp:** bỏ hoặc thay lần lượt từng thành phần để biết phần nào thực sự tạo ra kết quả.
5. **Củng cố bằng chứng:** chạy nhiều lần, báo độ dao động, phân tích ca thất bại và nêu giới hạn.
6. **Nêu đóng góp:** một đến ba ý, mỗi ý gắn với một [cách kiểm chứng](#đóng-góp-và-cách-kiểm-chứng) cụ thể.

Track 2 vẫn nên bắt đầu bằng việc tái lập một phương pháp nền, để có mốc so sánh đáng tin.

**Cần xác nhận về hai track**

- [ ] Track 2 cần đóng góp mới đến mức nào; giả thuyết bị bác bỏ có được chấp nhận không:
- [ ] Track 1 được thu nhỏ phạm vi đến mức nào (tập con dữ liệu, mô hình nhỏ hơn):
- [ ] Track 1 có bắt buộc phần mở rộng không, hay tái lập và so sánh là đủ:
- [ ] Danh mục 127 đề tài thuộc track nào, hay mỗi track có tiêu chí riêng:
- [ ] Khác nhau giữa hai track về sản phẩm nộp, khối lượng và cách chấm:
- [ ] Có được chọn track tùy ý không, hay theo nhóm/điều kiện:

### Tìm bài báo theo 3 vòng

| Vòng | Việc chính | Cách làm _(nhóm tự đề xuất)_ | Kết quả |
|---|---|---|---|
| 1 | **Tìm theo bài toán** | Viết bài toán thành một câu (đầu vào, đầu ra, mục tiêu an toàn), tìm bằng từ khóa của chính câu đó, chưa tìm theo tên công cụ | Danh sách bài ban đầu |
| 2 | **Mở rộng thuật ngữ** | Lấy từ đồng nghĩa, tên gọi khác, từ viết tắt trong các bài ở vòng 1 rồi tìm lại; xem thêm bài được trích dẫn và bài trích dẫn lại | Danh sách mở rộng, bảng thuật ngữ |
| 3 | **Chọn bài toán gần nhất** | So từng bài với bài toán của nhóm theo đầu vào, đầu ra, dữ liệu, thước đo; giữ lại các bài giống nhất | Vài bài gần nhất, trong đó có bài gốc hoặc phương pháp nền |

Ví dụ với bài toán "LLM đề xuất thư viện không tồn tại" (nhóm 13):

- **Vòng 1:** `LLM recommends non-existent packages`
- **Vòng 2:** `package hallucination`, `slopsquatting`, `dependency confusion`, `software supply chain`
- **Vòng 3:** giữ bài đo tỷ lệ thư viện bịa ra khi sinh mã; loại bài chỉ nói về gói độc hại nói chung

Ghi mỗi lần tìm vào [nhật ký tìm kiếm](#nhật-ký-tìm-kiếm) để đưa vào phần *Nghiên cứu liên quan* của đề cương. Track 1 dùng vòng 3 để chọn bài gốc cần tái lập; track 2 dùng vòng 3 để chỉ ra ngách còn trống so với các bài gần nhất.

### Nhật ký tìm kiếm

**Yêu cầu:** có nhật ký tìm kiếm để tránh trùng lặp, gồm tìm lại truy vấn đã tìm và đọc lại bài đã xét.

Mẫu và quy tắc _(nhóm tự đề xuất)_:

**Bảng 1. Các lần tìm**

| Ngày | Người tìm | Vòng | Truy vấn (nguyên văn) | Nơi tìm | Bộ lọc (năm, loại bài) | Số bài đã xem | Số bài mới |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

**Bảng 2. Các bài đã xét** (mỗi bài một dòng)

| Mã định danh (DOI / arXiv) | Tên bài | Năm | Tìm thấy từ truy vấn | Quyết định (giữ / loại / đọc sau) | Lý do | Người đọc |
|---|---|---|---|---|---|---|
| | | | | | | |

- **Trước khi tìm:** xem bảng 1. Truy vấn đã có thì chỉ tìm bài mới từ ngày tìm gần nhất.
- **Trước khi thêm bài:** tra bảng 2 theo DOI hoặc mã arXiv (bỏ phần phiên bản `v1`, `v2`), sau đó tra theo tên bài.
- **Bản arXiv và bản hội nghị của cùng một bài:** gộp một dòng, ghi cả hai mã, trích dẫn bản chính thức.
- **Bài bị loại vẫn giữ trong bảng** kèm lý do, để không ai phải đọc lại.

### Đọc bài báo

| Bước | Việc chính | Câu hỏi cần trả lời _(nhóm tự đề xuất)_ |
|---|---|---|
| 1 | **Xác định tuyên bố chính** | Bài khẳng định điều gì, trong phạm vi nào? Tuyên bố nằm ở tóm tắt, cuối phần giới thiệu và kết luận có khớp nhau không? |
| 2 | **Kiểm tra cách làm** | Phương pháp có trả lời đúng câu hỏi nghiên cứu không? Dữ liệu có đại diện, có rò rỉ hoặc nhãn sai không? Phương pháp nền có đủ mạnh và được so công bằng không? |
| 3 | **Kiểm tra sức nặng của kết quả** | Mức cải thiện lớn hay nhỏ so với độ dao động? Chạy mấy lần, có kiểm định thống kê không? Có ablation, có phân tích ca thất bại không? Kết quả có đủ để đỡ tuyên bố ở bước 1 không? |
| 4 | **Đánh giá tính đóng góp** | Điểm mới là gì so với bài gần nhất (bài toán, phương pháp, dữ liệu hay phát hiện)? Có mã nguồn, dữ liệu để người khác dùng lại không? Xếp mức cao, trung bình hay thấp, vì sao? |

**Phiếu đọc** (mỗi bài một dòng, chỉ lập cho bài có quyết định "giữ" trong [nhật ký](#nhật-ký-tìm-kiếm))

| Bài báo | Tuyên bố chính | Bằng chứng (bảng, hình, mục) | Điểm yếu trong cách làm | Sức nặng kết quả | Đóng góp (cao / trung bình / thấp) | Dùng cho đề tài thế nào |
|---|---|---|---|---|---|---|
| | | | | | | |

Track 1 lấy tuyên bố chính ở bước 1 làm kết quả cần tái lập. Track 2 lấy điểm yếu ở bước 2 và 3 làm gợi ý tìm ngách và đặt giả thuyết.

### Cập nhật tài liệu tham khảo liên tục

**Yêu cầu:** cập nhật liên tục tài liệu tham khảo về bài toán đang làm, không chỉ tìm một lần lúc viết đề cương.

Cách làm _(nhóm tự đề xuất)_:

- **Định kỳ:** mỗi tuần tìm lại bằng bộ từ khóa của vòng 2, lọc bài mới từ lần tìm trước; đặt thông báo từ khóa và trích dẫn trên Google Scholar cho các bài gần nhất.
- **Khi có bài mới sát bài toán:** so lại như vòng 3. Track 1 xem có phương pháp nền hoặc kết quả tái lập mới không; track 2 xem ngách và giả thuyết còn mới không, nếu không thì điều chỉnh sớm.
- **Kiểm tra phiên bản:** bài arXiv đã được công bố chính thức hoặc có bản mới thì cập nhật trích dẫn.
- **Trước mỗi mốc nộp:** tìm lại một lần và rà danh sách tham khảo.

| Ngày cập nhật | Bài báo (link) | Liên quan đến bài toán thế nào | Ảnh hưởng đến đề tài |
|---|---|---|---|
| | | | |

### Xác định dữ liệu

**Yêu cầu:** xác định rõ dữ liệu, nguồn, đơn vị và nhãn.

| Yếu tố | Câu hỏi cần trả lời _(nhóm tự đề xuất)_ | Ví dụ: phát hiện lỗ hổng trong mã |
|---|---|---|
| **Dữ liệu** | Dùng dữ liệu gì, bao nhiêu mẫu, phạm vi nào (ngôn ngữ, thời gian, loại lỗi)? | Hàm C/C++ có và không có lỗ hổng |
| **Nguồn** | Lấy từ đâu, phiên bản nào, giấy phép có cho dùng không? Công khai hay tự thu thập? | Bộ dữ liệu công khai, hoặc commit vá lỗi gắn với mã CVE |
| **Đơn vị** | Một mẫu là gì: dòng, hàm, tệp, commit, kho mã hay gói? Thước đo có tính trên cùng đơn vị đó không? | Một hàm |
| **Nhãn** | Có những nhãn nào, ai hoặc công cụ nào gán, theo tiêu chí gì, sai khoảng bao nhiêu? | Có lỗ hổng / không có lỗ hổng, suy ra từ commit vá lỗi |

**Bảng dữ liệu của nhóm**

| Dữ liệu | Nguồn (link, phiên bản, giấy phép) | Đơn vị | Số mẫu | Nhãn và cách gán | Hạn chế đã biết |
|---|---|---|---|---|---|
| | | | | | |

Cần kiểm tra trước khi chạy thực nghiệm:

- **Trùng lặp và rò rỉ:** không để cùng một mẫu, hoặc các mẫu gần giống nhau, nằm ở cả tập huấn luyện và tập kiểm tra. Với LLM, xem dữ liệu có công khai trước thời điểm mô hình được huấn luyện không.
- **Chất lượng nhãn:** lấy ngẫu nhiên một số mẫu để kiểm tra tay. Commit vá lỗi thường sửa cả phần không liên quan nên dễ gán nhãn sai.
- **Mất cân bằng nhãn:** ghi tỷ lệ từng nhãn; nếu lệch nhiều thì không chỉ báo độ chính xác (accuracy).

### Phân tích khám phá dữ liệu (EDA)

> Kiến thức nhóm tự bổ sung.

**EDA (Exploratory Data Analysis)** là bước xem xét dữ liệu bằng thống kê mô tả và biểu đồ trước khi chạy mô hình, để hiểu dữ liệu, phát hiện lỗi và chọn chỉ số phù hợp.

| Bước | Xem gì | Công cụ / biểu đồ | Dùng để quyết định |
|---|---|---|---|
| 1. Tổng quan | Số mẫu, số cột, kiểu dữ liệu, giá trị thiếu | `df.info()`, `df.describe()`, `df.isna().sum()` | Loại hoặc bổ sung mẫu thiếu |
| 2. Trùng lặp | Mẫu trùng hoàn toàn, mẫu gần giống | Băm nội dung đã chuẩn hóa, độ tương đồng Jaccard | Khử trùng **trước khi** chia tập |
| 3. Nhãn | Tỷ lệ từng nhãn, theo loại lỗi (CWE), theo dự án | Biểu đồ cột | Cách chia tập, chọn chỉ số |
| 4. Phân bố | Độ dài mã, số token, độ phức tạp | Histogram, boxplot; dùng trung vị khi phân bố lệch | Ngưỡng cắt, cửa sổ ngữ cảnh của mô hình |
| 5. Ngoại lai | Mẫu quá dài, rỗng, mã sinh tự động | Boxplot, xem tay | Giữ hay loại, ghi rõ lý do |
| 6. Quan hệ | Đặc trưng nào đi cùng nhãn | Boxplot theo nhãn, hệ số tương quan | Phát hiện lối tắt: ví dụ hàm có lỗ hổng luôn dài hơn thì mô hình có thể chỉ học độ dài |
| 7. Thời gian và nguồn | Phân bố theo năm, theo dự án | Biểu đồ đường, biểu đồ cột | Chia theo thời gian hoặc theo dự án để tránh rò rỉ |

- Mọi bước lọc cần ghi số mẫu trước và sau.
- Chia tập xong thì chỉ phân tích sâu trên tập huấn luyện; không dùng tập kiểm tra để chọn đặc trưng hay ngưỡng.
- Điều thấy được từ EDA mới là gợi ý cho giả thuyết, cần thực nghiệm riêng để kiểm chứng.

### Lựa chọn chỉ số

> Kiến thức nhóm tự bổ sung.

Với bài toán phân loại, coi "có lỗ hổng" là lớp dương: **TP** báo đúng, **FP** báo nhầm, **FN** bỏ sót, **TN** đúng là an toàn.

| Chỉ số | Công thức / ý nghĩa | Khi nào dùng |
|---|---|---|
| Accuracy | (TP + TN) / tổng số mẫu | Chỉ khi nhãn tương đối cân bằng |
| Precision | TP / (TP + FP): trong các cảnh báo, bao nhiêu là đúng | Khi cảnh báo nhầm tốn công xử lý |
| Recall | TP / (TP + FN): trong các lỗi thật, tìm được bao nhiêu | Khi bỏ sót gây hậu quả lớn |
| FPR | FP / (FP + TN): tỷ lệ mẫu an toàn bị báo nhầm | Công cụ quét số lượng lớn mẫu an toàn |
| F1 | 2 × Precision × Recall / (Precision + Recall) | Cần cân bằng precision và recall |
| MCC | Tương quan giữa dự đoán và nhãn, dùng cả bốn ô TP, FP, FN, TN | Nhãn lệch, cần một số tổng hợp |
| PR-AUC | Diện tích dưới đường precision–recall | So mô hình trên nhiều ngưỡng khi lớp dương hiếm |
| ROC-AUC | Khả năng xếp mẫu dương trên mẫu âm | So khả năng xếp hạng; dễ trông quá tốt khi lớp dương hiếm |

**Ví dụ vì sao accuracy dễ gây hiểu nhầm:** 1.000 hàm, 50 hàm có lỗ hổng. Mô hình luôn trả lời "an toàn" đạt accuracy 95% nhưng recall bằng 0.

**Theo từng dạng bài toán trong danh mục:**

| Bài toán | Chỉ số chính | Chỉ số đi kèm |
|---|---|---|
| Phát hiện lỗ hổng | Precision, recall, F1 hoặc MCC | FPR, kết quả theo CWE |
| Định vị lỗi | Top-k (lỗi thật nằm trong k vị trí đầu), MRR | Số dòng phải đọc |
| Sinh mã an toàn | Tỷ lệ mã **vừa đúng chức năng vừa an toàn** | Tỷ lệ đạt riêng từng tiêu chí |
| Sửa lỗi, thẩm định bản vá | Tỷ lệ bản vá đúng (qua kiểm thử và được xác nhận) | Bản vá qua kiểm thử nhưng sai, lỗi hồi quy |
| Thư viện do LLM đề xuất | Tỷ lệ thư viện không tồn tại | Tỷ lệ lặp lại cùng một tên giữa các lần chạy |
| Tấn công và phòng thủ tác tử | Tỷ lệ tấn công thành công (ASR) | Tỷ lệ hoàn thành nhiệm vụ bình thường |

**Cách chọn:**

1. Xuất phát từ câu hỏi nghiên cứu và hậu quả của từng loại sai (báo nhầm hay bỏ sót).
2. Xem tỷ lệ nhãn từ EDA, rồi chọn **một chỉ số chính** trước khi chạy và vài chỉ số phụ. Không đổi chỉ số chính sau khi thấy kết quả.
3. Track 1 giữ đúng chỉ số của bài gốc để so được, thêm chỉ số khác nếu chỉ số gốc có hạn chế.
4. Báo kèm chi phí (thời gian, token, tiền), số lần chạy và độ dao động hoặc khoảng tin cậy.

### Thiết kế thực nghiệm

**Yêu cầu:** xác định xong thiết kế thực nghiệm **trước khi** đánh giá, để không chỉnh cách đo theo kết quả đã thấy.

Các mục cần chốt _(nhóm tự đề xuất; cột ví dụ lấy từ [đề tài P006](de-tai-P006.md), chưa phải thiết kế chính thức)_:

| Mục | Cần xác định | Ví dụ với P006, câu hỏi 2 |
|---|---|---|
| Câu hỏi và giả thuyết | Kiểm chứng điều gì, kết quả nào sẽ bác bỏ | LPO an toàn hơn SFT ngay cả khi dùng cùng prompt; bác bỏ nếu không còn khoảng cách |
| Yếu tố thay đổi | Biến được chủ động thay đổi | Mô hình (gốc / SFT / LPO) và kiểu prompt |
| Yếu tố giữ nguyên | Những gì phải giống nhau giữa các nhóm so sánh | Tập prompt, temperature, số mẫu mỗi prompt, phiên bản Bandit và CodeQL |
| Đối chứng | Phương pháp nền, cấu hình bóc tách | Mô hình gốc và SFT |
| Dữ liệu | Tập dùng, cách chia, tiêu chí loại mẫu | SecurityEval, LLMSecEval; quy định trước cách tính mẫu lỗi cú pháp |
| Chỉ số | Một chỉ số chính, vài chỉ số phụ | Chính: % mã không an toàn; phụ: số lỗi trên 100 mẫu, tỷ lệ mã lỗi cú pháp và mã rỗng |
| Số lần chạy | Số mẫu, số seed, cách tính độ dao động | 5 mẫu mỗi prompt; khoảng tin cậy bootstrap theo prompt |
| Cách so sánh | Kiểm định thống kê, mức chênh lệch coi là có ý nghĩa | So theo cặp trên cùng prompt |
| Môi trường | Phần cứng, phiên bản, ngân sách | Kaggle T4×2, fp16 |

**Trình tự:**

1. Viết thiết kế theo bảng trên, cả nhóm thống nhất.
2. Chạy thử trên vài mẫu để kiểm tra quy trình và chi phí. Mẫu chạy thử không dùng để kết luận.
3. Sửa thiết kế nếu cần, rồi **chốt và commit** trước khi chạy đánh giá chính.
4. Chạy đánh giá đúng theo thiết kế, lưu cấu hình và kết quả thô.
5. Nếu buộc phải đổi sau khi đã chạy, ghi ngày, nội dung và lý do vào bảng dưới. Phân tích thêm ngoài thiết kế thì ghi rõ là **phân tích khám phá**.

| Ngày | Thay đổi so với thiết kế đã chốt | Lý do | Đã thấy kết quả chưa |
|---|---|---|---|
| | | | |

### Tổ chức thực nghiệm có versioning

**Yêu cầu:** tổ chức thực nghiệm có quản lý phiên bản, để mỗi con số trong báo cáo truy ngược được về đúng mã nguồn, dữ liệu và cấu hình đã tạo ra nó.

**Cần quản lý phiên bản những gì** _(nhóm tự đề xuất)_:

| Thành phần | Cách ghi phiên bản |
|---|---|
| Mã nguồn | Commit Git; gắn tag cho bản dùng để đánh giá chính, ví dụ `eval-v1` |
| Dữ liệu | Tên, phiên bản hoặc revision, mã băm SHA-256; dữ liệu đã xử lý thì kèm script tạo ra nó |
| Mô hình, adapter | Tên và commit revision trên Hugging Face, không để mặc định `main`; mô hình qua API thì ghi mã phiên bản và ngày gọi |
| Prompt | Lưu thành tệp trong Git, sửa thì tạo tệp mới (`v1`, `v2`) |
| Cấu hình | Mỗi thực nghiệm một tệp YAML: seed, temperature, số mẫu, đường dẫn |
| Môi trường | `requirements.txt` ghi cứng phiên bản hoặc Docker image; phiên bản CUDA, Bandit, CodeQL và bộ luật |
| Kết quả | Giữ kết quả thô, không ghi đè; mỗi lần chạy một thư mục riêng |

**Cấu trúc thư mục gợi ý:**

```text
experiments/
├── configs/      # cấu hình từng thực nghiệm (YAML)
├── prompts/      # prompt theo phiên bản
├── data/         # script tải, xử lý và mã băm; không commit dữ liệu lớn
├── src/          # mã chạy và chấm điểm
├── runs/         # mỗi lần chạy một thư mục theo mã lần chạy
└── analysis/     # script tạo bảng, hình từ runs/
```

**Mã lần chạy:** `<ngày>_<thực nghiệm>_<mô hình>_s<seed>`, ví dụ `20270105_q2-prompt_lpo_s1`. Mỗi thư mục chứa bản sao cấu hình, commit, log, kết quả thô và điểm số.

**Nhật ký thực nghiệm**

| Mã lần chạy | Người chạy | Commit | Cấu hình | Dữ liệu (phiên bản) | Kết quả chính | Trạng thái (thử / chính thức / lỗi) | Ghi chú |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

**Quy tắc:**

- Commit trước khi chạy; không chạy đánh giá chính khi mã còn thay đổi chưa commit.
- Mỗi lần chỉ đổi một yếu tố, đổi thì tạo cấu hình và mã lần chạy mới.
- Lần chạy lỗi hoặc kết quả xấu vẫn giữ trong nhật ký.
- Bảng và hình trong bài tạo bằng script từ `runs/`, không chép tay.
- Tệp lớn (trọng số, dữ liệu, kết quả thô) để ngoài Git, ví dụ Hugging Face, Kaggle Dataset hoặc DVC, và ghi link kèm mã băm. Không commit khóa API.

### Đóng góp và cách kiểm chứng

**Yêu cầu:** mỗi đóng góp phải gắn với một cách kiểm chứng. Đóng góp chia theo ba loại: phương pháp, đánh giá, khả năng áp dụng.

| Loại đóng góp | Ví dụ đóng góp | Cách kiểm chứng _(nhóm tự đề xuất)_ |
|---|---|---|
| **Phương pháp** | Kỹ thuật mới hoặc cải tiến một thành phần | So với phương pháp nền trên cùng dữ liệu, cùng thước đo; bóc tách để chứng minh phần mới tạo ra cải thiện |
| **Đánh giá** | Bộ dữ liệu, thước đo, kết quả tái lập hoặc so sánh mới | Kiểm tra chất lượng nhãn (hai người gán, đo độ đồng thuận); chạy nhiều lần, báo độ dao động; công khai mã và dữ liệu để người khác chạy lại |
| **Khả năng áp dụng** | Công cụ hoặc quy trình dùng được trong thực tế | Chạy trên dự án thực; đo thời gian, chi phí, cảnh báo nhầm; thử trên dự án hoặc ngôn ngữ khác |

**Bảng đóng góp của nhóm** (đóng góp nào chưa điền được cách kiểm chứng thì bỏ hoặc viết lại)

| Đóng góp | Loại | Cách kiểm chứng | Thước đo và mức coi là đạt | Kết quả |
|---|---|---|---|---|
| | | | | |

Track 1 thường đóng góp ở loại đánh giá. Track 2 nên có đóng góp về phương pháp, kèm đánh giá hoặc khả năng áp dụng.

### Bản đề xuất nghiên cứu (nộp trong 2 tuần)

- **Yêu cầu:** trong 2 tuần kể từ buổi 2, đưa ra bản đề xuất nghiên cứu ở dạng **đề cương mục lục**.
- **Hạn cụ thể:** _(điền ngày)_

**Khung mục lục** _(nhóm tự đề xuất, chỉnh lại nếu giảng viên có mẫu)_

1. **Giới thiệu:** bối cảnh, vấn đề an toàn, lý do chọn đề tài, track đã chọn
2. **Mục tiêu và câu hỏi nghiên cứu:** mục tiêu, câu hỏi, phạm vi và giới hạn
   - Track 1: kết quả nào của bài gốc sẽ được tái lập
   - Track 2: ngách nghiên cứu và giả thuyết mới
3. **Nghiên cứu liên quan:** bài báo gốc, các phương pháp hiện có, khoảng trống
4. **Phương pháp:** quy trình thực hiện, phương pháp nền để đối chứng
   - Track 1: cách thu nhỏ phạm vi, cách so với bài gốc
   - Track 2: phương pháp đề xuất, các thành phần sẽ bóc tách
5. **[Thiết kế thực nghiệm](#thiết-kế-thực-nghiệm):** [dữ liệu (nguồn, đơn vị, nhãn)](#xác-định-dữ-liệu), môi trường, [chỉ số](#lựa-chọn-chỉ-số), số lần chạy
6. **Kết quả dự kiến và đóng góp:** mỗi đóng góp kèm [cách kiểm chứng](#đóng-góp-và-cách-kiểm-chứng)
7. **Rủi ro và phương án dự phòng:** thiếu mã nguồn hoặc dữ liệu, chi phí, đạo đức
8. **Kế hoạch:** các mốc thời gian, phân công
9. **Tài liệu tham khảo**

### Đã biết từ danh mục v2.7

- Có 127 đề tài (P001–P127), chia 19 nhóm. Mỗi đề tài gắn với một bài báo, kèm gợi ý mở rộng và cách đánh giá.
- Nhóm nhiều đề tài nhất: đánh giá và định vị lỗi bảo mật (21), nhị phân và dịch ngược (18), tái hiện sự cố và đánh giá năng lực (13).

### Nhóm đề tài gần với bài báo đã thu thập ở buổi 1

| Nhóm đề tài | Mã | Bài báo buổi 1 |
|---|---|---|
| Sinh mã an toàn | P001–P008 | [03](../buoi-1/papers/03-ai-generated-code/README.md) |
| Đánh giá và định vị lỗi; sửa lỗi bảo mật | P009–P037 | [07](../buoi-1/papers/07-vulnerability-detection-repair/README.md) |
| An toàn tác tử; kiểm soát quyền thực thi | P074–P084, P104–P107 | [01](../buoi-1/papers/01-llm-agent-security/README.md) |
| Chuỗi cung ứng mô hình AI | P098–P100 | [06](../buoi-1/papers/06-ml-model-supply-chain/README.md) |
| Chuỗi cung ứng phần mềm và SBOM | P111–P113 | [02](../buoi-1/papers/02-software-supply-chain/README.md) |
| Hạ tầng dưới dạng mã (IaC) | P117–P119 | [05](../buoi-1/papers/05-cicd-iac/README.md) |
| Quyền riêng tư ứng dụng di động | P122–P124 | [09](../buoi-1/papers/09-mobile-privacy/README.md) |

### Cần hỏi hoặc xác nhận với giảng viên

- [ ] Hạn và cách đăng ký đề tài:
- [ ] Bản đề xuất: ngày nộp, nơi nộp, có mẫu hoặc giới hạn số trang không:
- [ ] Số người mỗi nhóm:
- [x] Hai nhóm có được trùng đề tài không: **không**
- [x] Track 2 cần nộp hay phải được nhận: **phải được nhận**, hội nghị hạng A trở lên theo CORE
- [ ] Sản phẩm phải nộp (báo cáo, mã nguồn, slide, demo) và các mốc:
- [ ] Cách chấm điểm:
- [ ] Có được đề xuất đề tài ngoài danh mục không:

### Đề tài đang cân nhắc

| Mã | Lý do chọn | Mã nguồn / dữ liệu có sẵn? | Rủi ro |
|---|---|---|---|
| **P006** LPO | Đủ mô hình gốc / SFT / LPO để so sánh bên trong | Có: mã, dữ liệu, tập đánh giá, adapter | Mảng sinh mã an toàn đông người làm |
| P102 MnemBound | Đã chạy lại, khớp số trong bài (2378/2400 = 99.1%) | Có | Xa hướng LLM; chủ yếu phân tích lại output có sẵn |
| P002 DeepGuard | Can thiệp vào biểu diễn nhiều tầng | Có mã, không có weights | Repo phải vá mới chạy; huấn luyện bản 1.3B hết bộ nhớ trên một T4 |
| P001 GoodVibe | Can thiệp ở cấp nơ-ron | Có mã trên [Zenodo](https://zenodo.org/records/20412229) | Thiếu mô hình chấm điểm chính |

**Đề tài chốt:** P006 – LPO, Track 2 (30/12/2026). Chi tiết, giả thuyết và kế hoạch: [de-tai-P006.md](de-tai-P006.md).

## 3. Việc cần làm

| Việc | Người phụ trách | Hạn |
|---|---|---|
| Chọn track, lập danh sách 2–3 đề tài | | Tuần 1 |
| Tìm bài theo 3 vòng cho từng đề tài | | Tuần 1 |
| Đọc bài gốc, kiểm tra mã nguồn và dữ liệu, chạy thử vài mẫu | | Tuần 1 |
| Cập nhật tài liệu tham khảo về bài toán | | Hằng tuần, đến khi nộp đồ án |
| Chốt đề tài | | Cuối tuần 1 |
| Viết đề cương mục lục, mỗi mục vài ý chính | | Tuần 2 |
| Rà soát và nộp bản đề xuất | | Cuối tuần 2 |

## 4. Chưa hiểu, cần xem lại

-
