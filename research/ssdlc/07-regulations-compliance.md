# 07 – Pháp lý và tuân thủ liên quan đến SSDLC

> Cập nhật: 23/12/2026. Khung pháp lý về an ninh mạng và AI thay đổi rất nhanh trong giai đoạn 2025–2026 (cả ở Mỹ, EU và Việt Nam). Mọi số hiệu và ngày đã được đối chiếu với nguồn chính thức hoặc nguồn pháp lý uy tín; điểm nào chưa xác minh được thì ghi "(chưa xác minh)". **Không dùng tài liệu này thay cho tư vấn pháp lý.**

---

## 1. Hoa Kỳ

### 1.1. Executive Order 14028 (12/05/2021)

*Improving the Nation's Cybersecurity*. Section 4 ("Enhancing Software Supply Chain Security") giao NIST ban hành hướng dẫn phát triển phần mềm an toàn (dẫn tới **NIST SP 800-218 SSDF**), định nghĩa "critical software", và yêu cầu nhà cung cấp phần mềm cho Chính phủ liên bang **tự chứng thực (attestation)** tuân thủ thực hành phát triển an toàn. EO 14028 là gốc pháp lý của SBOM và attestation trong mua sắm công liên bang.

Nguồn: https://www.federalregister.gov/documents/2021/05/17/2021-10460/improving-the-nations-cybersecurity

### 1.2. OMB M-22-18 và M-23-16 (đã bị thu hồi)

- **M-22-18** (14/09/2022): buộc cơ quan liên bang thu thập *self-attestation* của nhà sản xuất phần mềm, dựa trên SSDF.
- **M-23-16** (09/06/2023): cập nhật M-22-18, làm rõ phạm vi và thời hạn. Với critical software, hạn là 3 tháng sau khi *common form* được OMB phê duyệt; với phần mềm khác là 6 tháng. Nếu nhà cung cấp chưa đáp ứng, có thể nộp kế hoạch khắc phục (POA&M).
- **CISA Secure Software Development Attestation Form**: bản chính thức phát hành **11/03/2024** (CISA và OMB). Nội dung form ánh xạ tới các practice của SSDF; cơ quan có thể yêu cầu thêm artifact như SBOM.
- **Thay đổi quan trọng: OMB M-26-05 (23/01/2026)**, *Adopting a Risk-based Approach to Software and Hardware Security*, **thu hồi (rescind) M-22-18 và M-23-16**. Theo văn bản gốc:
  - Cơ quan vẫn phải duy trì inventory phần mềm và phần cứng, và tự xây chính sách assurance theo đánh giá rủi ro.
  - Attestation Form **không còn bắt buộc**: cơ quan "may choose to use" các nguồn lực xây dựng theo M-22-18, trong đó có form này.
  - Cơ quan **có thể** đưa điều khoản hợp đồng yêu cầu nhà cung cấp cung cấp **SBOM** khi được yêu cầu. Với nền tảng cloud, đó là SBOM của môi trường runtime production.
  - Văn bản tiếp tục dẫn chiếu NIST SP 800-218 (SSDF), CISA *2025 Minimum Elements for SBOM* (bản nháp 22/08/2025) và khung HBOM của CISA.

Nguồn: https://www.whitehouse.gov/wp-content/uploads/2026/01/M-26-05-Adopting-a-Risk-based-Approach-to-Software-and-Hardware-Security.pdf ; https://www.whitehouse.gov/wp-content/uploads/2023/06/M-23-16-Update-to-M-22-18-Enhancing-Software-Security.pdf ; https://www.cisa.gov/secure-software-attestation-form

### 1.3. EO 14144 (16/01/2025) và EO 14306 (06/06/2025)

- **EO 14144**, *Strengthening and Promoting Innovation in the Nation's Cybersecurity* (ký 16/01/2025, đăng Federal Register 17/01/2025). Lệnh này đề xuất bổ sung điều khoản FAR, theo đó nhà cung cấp phần mềm phải nộp **attestation dạng machine-readable kèm artifact** qua *Repository for Software Attestation and Artifacts (RSAA)* của CISA. CISA được giao **validate** attestation và có quyền thông báo khi artifact không đủ. Lệnh cũng giao NIST cập nhật SSDF.
- **EO 14306** (06/06/2025, đăng FR 11/06/2025), *Sustaining Select Efforts to Strengthen the Nation's Cybersecurity and Amending Executive Order 13694 and Executive Order 14144*. Lệnh này **xoá bỏ các yêu cầu tăng cường về secure software attestation** của EO 14144 (RSAA, validation của CISA, điều khoản FAR mới) cùng một số yêu cầu khác. Theo phân tích của Davis Wright Tremaine và IAPP, cơ chế attestation gốc của EO 14028 khi đó vẫn còn. Tiếp theo, M-26-05 (01/2026) biến việc thu thập attestation thành **tuỳ chọn** (xem 1.2).
- EO 14306 vẫn giữ một số chỉ đạo về SSDF: NIST lập consortium với ngành tại NCCoE (hạn 01/08/2025), công bố bản cập nhật sơ bộ SSDF trước 01/12/2025, và bản cuối trong vòng 120 ngày sau bản sơ bộ. NIST phát hành bản nháp SP 800-218r1 (SSDF v1.2) ngày 17/12/2025. Tình trạng bản cuối: **chưa xác minh**.

Nguồn: https://www.federalregister.gov/documents/2025/01/17/2025-01470/strengthening-and-promoting-innovation-in-the-nations-cybersecurity ; https://www.federalregister.gov/documents/2025/06/11/2025-10804/sustaining-select-efforts-to-strengthen-the-nations-cybersecurity-and-amending-executive-order-13694 ; https://www.dwt.com/blogs/privacy--security-law-blog/2025/06/trump-cyber-order-changes-biden-eo-14144

**Ý nghĩa với SSDLC:** ở Mỹ, xu hướng 2025–2026 là chuyển từ "nộp form chuẩn" sang **assurance dựa trên rủi ro do từng cơ quan quyết định**. SSDF vẫn là chuẩn tham chiếu chính, và SBOM vẫn có thể bị yêu cầu qua hợp đồng.

---

## 2. Liên minh châu Âu

### 2.1. Cyber Resilience Act (CRA): Regulation (EU) 2024/2847

- Ban hành ngày 23/10/2024, đăng OJ ngày 20/11/2024, **có hiệu lực (entry into force) ngày 10/12/2024**.
- Các mốc áp dụng (Điều 71):
  - **11/06/2026**: Chương IV (thông báo các tổ chức đánh giá sự phù hợp, *notified bodies*);
  - **11/09/2026**: **nghĩa vụ báo cáo theo Điều 14**. Nghĩa vụ này áp dụng cho mọi sản phẩm thuộc phạm vi CRA, kể cả sản phẩm đã lưu hành trước ngày đó;
  - **11/12/2027**: áp dụng đầy đủ.
- **Báo cáo** lỗ hổng *bị khai thác tích cực* và sự cố nghiêm trọng qua **Single Reporting Platform** của ENISA: cảnh báo sớm trong **24 giờ**, thông báo trong **72 giờ**, báo cáo cuối trong **14 ngày** sau khi có biện pháp khắc phục (với lỗ hổng) hoặc **1 tháng** (với sự cố).
- **Nghĩa vụ nhà sản xuất liên quan trực tiếp SSDLC:**
  - đánh giá rủi ro an ninh mạng và đáp ứng *essential requirements* (Annex I) **trong suốt thiết kế, phát triển, sản xuất và bảo trì**, tức secure-by-design và secure-by-default;
  - xử lý lỗ hổng trong suốt *support period*, có chính sách công bố lỗ hổng phối hợp (CVD), lập **SBOM** (Annex I phần II);
  - lập hồ sơ kỹ thuật, đánh giá sự phù hợp, tuyên bố EU và gắn **dấu CE**;
  - công bố rõ thời điểm kết thúc support period (tháng/năm) khi bán. Theo Điều 13(8), support period tối thiểu 5 năm trừ khi thời gian sử dụng dự kiến ngắn hơn (khi đó support period bằng thời gian sử dụng dự kiến).
- Phân loại sản phẩm: *important* class I và II (Annex III), *critical* (Annex IV). Mô tả kỹ thuật các nhóm nằm trong Implementing Regulation (EU) 2025/2392. Sản phẩm class I chỉ được tự đánh giá nếu áp dụng harmonised standard; class II và critical cần bên thứ ba.
- Mức phạt vi phạm nghĩa vụ báo cáo: tới 15 triệu EUR hoặc 2,5% doanh thu toàn cầu.

Nguồn: https://eur-lex.europa.eu/eli/reg/2024/2847/oj ; https://digital-strategy.ec.europa.eu/en/policies/cra-summary ; https://digital-strategy.ec.europa.eu/en/policies/cra-reporting

### 2.2. NIS2: Directive (EU) 2022/2555

- Hạn chuyển hoá vào luật quốc gia **17/10/2024**, áp dụng từ **18/10/2024**. Nhiều nước thành viên chuyển hoá chậm.
- **Điều 21(2)** yêu cầu các biện pháp quản lý rủi ro, trong đó:
  - (d) an ninh chuỗi cung ứng;
  - **(e) "security in network and information systems acquisition, development and maintenance, including vulnerability handling and disclosure"**.
- **Điều 21(3)**: khi đánh giá nhà cung cấp, doanh nghiệp phải xét chất lượng sản phẩm, thực hành an ninh mạng và **quy trình phát triển an toàn** của từng nhà cung cấp trực tiếp.
- Ngày 20/01/2026 Ủy ban châu Âu đề xuất gói an ninh mạng gồm Cybersecurity Act sửa đổi ("CSA2", thay Regulation (EU) 2019/881) và một Directive sửa đổi có mục tiêu NIS2 theo hướng đơn giản hoá và đồng bộ với CSA2 (thủ tục 2026/0012(COD)). Nghĩa vụ quản lý rủi ro cốt lõi của Điều 21 về cơ bản giữ nguyên. Tính đến giữa năm 2026 đề xuất vẫn đang trong quy trình lập pháp; **trạng thái cuối năm 2026: chưa xác minh**.

Nguồn: https://eur-lex.europa.eu/eli/dir/2022/2555/oj ; https://digital-strategy.ec.europa.eu/en/policies/nis-directive

### 2.3. EU AI Act: Regulation (EU) 2024/1689 và Digital Omnibus on AI

**Mốc gốc** (Điều 113): có hiệu lực 01/08/2024; cấm một số thực hành AI và nghĩa vụ AI literacy từ **02/02/2025**; nghĩa vụ GPAI và quản trị từ **02/08/2025**; áp dụng chung từ **02/08/2026**; Điều 6(1) (AI rủi ro cao gắn với sản phẩm theo Annex I) từ 02/08/2027.

**Sửa đổi bằng Digital Omnibus on AI**: Regulation (EU) **2026/1744** (OJ L 2026/1744), đăng OJ **24/07/2026**, có hiệu lực **27/07/2026**:
- Hệ thống AI rủi ro cao **Annex III** (stand-alone): lùi từ 02/08/2026 sang **02/12/2027**;
- Hệ thống AI rủi ro cao **Annex I** (gắn trong sản phẩm): **02/08/2028**;
- Minh bạch (Điều 50) **phần lớn giữ mốc 02/08/2026**. Riêng nghĩa vụ đánh dấu machine-readable cho hệ thống đã lưu hành trước 02/08/2026 có hạn 02/12/2026;
- Hạn thành lập sandbox quốc gia lùi tới 02/08/2027.

**Liên quan SSDLC**: Điều 15 (accuracy, robustness and cybersecurity) yêu cầu hệ thống AI rủi ro cao chống được các tấn công như data poisoning, model poisoning, adversarial examples và model evasion. Đây là cầu nối với các hoạt động ở `06-ai-llm-secure-development.md`.

Nguồn: https://eur-lex.europa.eu/eli/reg/2024/1689/oj ; https://www.lewissilkin.com/insights/2026/07/27/the-digital-omnibus-on-ai-enters-into-force-today-102nedo ; https://www.europarl.europa.eu/legislative-train/package-digital-package/file-digital-omnibus-on-ai

---

## 3. PCI DSS v4.0 / v4.0.1: Requirement 6

- PCI DSS **v4.0.1** công bố 06/2024, là bản sửa lỗi và làm rõ, không thêm yêu cầu mới. **v4.0 ngừng hiệu lực ngày 31/12/2024**, nên từ đó v4.0.1 là phiên bản duy nhất. Có 51 yêu cầu *future-dated* trở thành bắt buộc từ **31/03/2025**.
- **Requirement 6 – Develop and Maintain Secure Systems and Software**, các mục chính:
  - 6.1: quy trình và trách nhiệm;
  - **6.2: phần mềm bespoke và custom được phát triển an toàn**. Gồm 6.2.1 quy trình phát triển dựa trên chuẩn ngành; 6.2.2 đào tạo dev tối thiểu 12 tháng một lần; 6.2.3 review code trước khi phát hành; 6.2.4 kỹ thuật phòng chống các lớp tấn công phổ biến (injection, XSS, access control…);
  - 6.3: nhận diện và xử lý lỗ hổng (xếp hạng rủi ro; **6.3.2 inventory phần mềm bespoke/custom và thành phần bên thứ ba**, là yêu cầu future-dated; vá kịp thời);
  - 6.4: bảo vệ ứng dụng web public (6.4.2 giải pháp kỹ thuật tự động như WAF; **6.4.3 quản lý script trên trang thanh toán**, cả hai là yêu cầu future-dated);
  - 6.5: quản lý thay đổi.
- Nội dung các mục 6.2.1–6.2.4, 6.3.2, 6.4.2, 6.4.3 (kể cả ghi chú "best practice until 31 March 2025") đã đối chiếu với văn bản *PCI DSS Requirements and Testing Procedures v4.0.1* (06/2024).

Nguồn: https://blog.pcisecuritystandards.org/just-published-pci-dss-v4-0-1 ; https://www.pcisecuritystandards.org/document_library/

---

## 4. Việt Nam

> **Thay đổi lớn 2025–2026**: Luật An toàn thông tin mạng 2015 và Luật An ninh mạng 2018 **đã hết hiệu lực từ 01/07/2026**, được thay bằng **Luật An ninh mạng 2025**. Nghị định 13/2023 đã được thay bằng Nghị định 356/2025. Các tài liệu viết trước 2026 cần được cập nhật.

### 4.1. Luật An toàn thông tin mạng 2015 (86/2015/QH13): **hết hiệu lực**

Luật số 86/2015/QH13 (sửa đổi theo Luật 35/2018/QH14) **hết hiệu lực từ 01/07/2026** theo khoản 2 Điều 44 Luật An ninh mạng 2025. Chỉ nên dùng luật này khi trình bày bối cảnh lịch sử, ví dụ chế độ "bảo đảm an toàn hệ thống thông tin theo cấp độ" (Điều 21) và các nghị định hướng dẫn như NĐ 85/2016.

### 4.2. Luật An ninh mạng 2018 (24/2018/QH14): **hết hiệu lực**

Cũng hết hiệu lực từ **01/07/2026** (khoản 2 Điều 44 Luật An ninh mạng 2025).

### 4.3. Luật An ninh mạng 2025: **Luật số 116/2025/QH15**

- Quốc hội khoá XV thông qua tại Kỳ họp thứ 10 ngày **10/12/2025**; **có hiệu lực từ 01/07/2026** (khoản 1 Điều 44). Gồm 8 chương, 45 điều.
- **Hợp nhất** Luật An toàn thông tin mạng 2015 và Luật An ninh mạng 2018 thành một khung thống nhất; bổ sung khái niệm "an ninh dữ liệu".
- Có Điều 10 về phân loại cấp độ an ninh mạng của hệ thống thông tin (theo tài liệu giải trình NĐ 331/2026).
- **Các nghị định hướng dẫn chính** (cùng ký 19/08/2026; NĐ 327, 329, 330, 331, 332, 333 có hiệu lực ngay 19/08/2026, riêng NĐ 328 có hiệu lực từ 05/10/2026):
  - **NĐ 331/2026/NĐ-CP** về bảo vệ an ninh mạng đối với hệ thống thông tin. Nghị định quy định chi tiết khoản 2 Điều 8, khoản 5 Điều 9, khoản 6 Điều 10 và khoản 5 Điều 12 của Luật; xây dựng **khung phân loại hệ thống thông tin 5 cấp độ** cùng hệ thống thông tin quan trọng về an ninh quốc gia; quy định hồ sơ đề xuất cấp độ, thẩm định, kiểm tra và đánh giá, phương án bảo đảm theo cấp độ (6 chương; thông cáo báo chí của Chính phủ ghi "40 Điều" nhưng phần mô tả từng chương chỉ đến Điều 37). Tài liệu giải trình nêu rõ nghị định được xây dựng sau khi tổng kết việc thi hành NĐ 85/2016 và NĐ 53/2022. **Đây là cơ chế kế thừa chế độ "cấp độ" của NĐ 85/2016; điều khoản bãi bỏ chính thức NĐ 85/2016 chưa xác minh (xem 4.4).**
  - **NĐ 333/2026/NĐ-CP** quy định chi tiết một số điều và biện pháp thi hành Luật An ninh mạng (thẩm định, đánh giá điều kiện, kiểm tra, giám sát an ninh mạng…). Điều 31 chuyển tiếp các hồ sơ đang xử lý theo NĐ 53/2022.
  - NĐ 332/2026 (kinh doanh sản phẩm, dịch vụ an ninh mạng), NĐ 329/2026 (lực lượng bảo vệ an ninh mạng), NĐ 330/2026 (xử phạt vi phạm hành chính trong lĩnh vực an ninh mạng và bảo vệ dữ liệu cá nhân), NĐ 327/2026, NĐ 328/2026.
- **Điều khoản liên quan trực tiếp đến phát triển phần mềm an toàn** (NĐ 333/2026, Điều 6 khoản 3, điều kiện an ninh mạng của hệ thống thông tin quan trọng về an ninh quốc gia):
  - điểm đ: *"Thiết bị, phần cứng, phần mềm, cơ sở dữ liệu, **mã nguồn, chương trình ứng dụng, công cụ phát triển** và thành phần kỹ thuật khác của hệ thống được kiểm tra, quản lý, rà soát, cập nhật, khắc phục điểm yếu, lỗ hổng bảo mật, mã độc… **trước khi đưa vào sử dụng và trong quá trình vận hành**"*;
  - điểm h: *"…**tách biệt môi trường vận hành chính thức với môi trường phát triển, kiểm tra, thử nghiệm**; kiểm soát việc cài đặt, sử dụng phần mềm…"*;
  - điểm l: ghi và lưu trữ nhật ký; điểm m: quản lý tài khoản, phân quyền, khoá bí mật, phương thức xác thực.
  - Điều 24 khoản 4 điểm c: kiến thức chuyên sâu gồm *"Kiểm tra, đánh giá điểm yếu, lỗ hổng an ninh mạng và **an toàn phần mềm**"*.

Nguồn: https://thuvienphapluat.vn/van-ban/cong-nghe-thong-tin/Luat-An-ninh-mang-2025-so-116-2025-QH15-666020.aspx ; https://hethongphapluat.com/luat-an-ninh-mang-2025/dieu-44 ; Công báo số 499 ngày 04/09/2026 (NĐ 333/2026): https://congbaocdn.chinhphu.vn/180507251028987904/2026/9/4/470335-1787890927_v1_1788486330_signed.pdf ; Thông cáo báo chí văn bản QPPL tháng 8/2026 (NĐ 326–333/2026): https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/9/tcbcvbqpplthang8.2026.bantrinh.signed.pdf

### 4.4. Nghị định 85/2016/NĐ-CP và TCVN 11930:2017

- **NĐ 85/2016/NĐ-CP** (01/07/2016) về bảo đảm an toàn hệ thống thông tin theo cấp độ được ban hành theo Luật An toàn thông tin mạng 2015. Luật này đã hết hiệu lực từ 01/07/2026, và NĐ 331/2026 đã thiết lập cơ chế 5 cấp độ mới theo Luật An ninh mạng 2025. **Điều khoản cụ thể bãi bỏ NĐ 85/2016 (nếu có) trong NĐ 331/2026: chưa xác minh** vì không truy cập được toàn văn. Một số văn bản địa phương giữa năm 2026 vẫn dẫn NĐ 85/2016. Khi trích dẫn, nên coi NĐ 331/2026 là văn bản hiện hành về cấp độ và kiểm tra tình trạng NĐ 85/2016 trên cơ sở dữ liệu quốc gia về văn bản pháp luật.
- **TCVN 11930:2017** (Yêu cầu cơ bản về an toàn hệ thống thông tin theo cấp độ): theo nguồn thứ cấp, đã **được thay thế bởi TCVN 14423:2026** *An ninh mạng – Hệ thống thông tin – Yêu cầu cơ bản*, công bố và hiệu lực 24/07/2026, đồng thời thay thế TCVN 14423:2025. Các văn bản của Sở/UBND tỉnh năm 2026 (Đồng Nai, Cần Thơ) đã áp dụng TCVN 14423:2026 làm chuẩn cơ bản theo cấp độ. Dự thảo TCVN của Bộ Công an (08/2026) cũng dẫn chiếu TCVN 14423:2026 với tên này. **Số quyết định công bố của Bộ KH&CN: chưa xác minh** (một nguồn thương mại ghi QĐ 3243/QĐ-BKHCN, chưa đối chiếu được với nguồn chính thức).

Nguồn: https://thuvienphapluat.vn/van-ban/cong-nghe-thong-tin/decree-85-2016-nd-cp-on-the-security-of-information-systems-by-classification-318857.aspx ; https://sct.dongnai.gov.vn/uploads/sct/news/2026_08/2554.pdf ; https://pbgdpl.cantho.gov.vn/quy-dinh-ban-hanh-chi-so-bao-dam-an-ninh-mang

### 4.5. Bảo vệ dữ liệu cá nhân

- **Luật Bảo vệ dữ liệu cá nhân, số 91/2025/QH15**: thông qua ngày **26/06/2025** (Kỳ họp thứ 9, khoá XV), **có hiệu lực từ 01/01/2026**. Gồm 5 chương, 39 điều.
- **Nghị định 356/2025/NĐ-CP** (31/12/2025) quy định chi tiết Luật BVDLCN, hiệu lực 01/01/2026, và **thay thế Nghị định 13/2023/NĐ-CP**. Như vậy **NĐ 13/2023 không còn hiệu lực từ 01/01/2026**. NĐ 356/2025 có điều chỉnh cách phân loại dữ liệu cá nhân cơ bản và nhạy cảm; Điều 41 (hướng dẫn khoản 2, 3 Điều 38 Luật) cho doanh nghiệp nhỏ và khởi nghiệp quyền lựa chọn thực hiện hoặc không thực hiện Điều 21, Điều 22 và khoản 2 Điều 33 của Luật trong 5 năm kể từ ngày Luật có hiệu lực; hộ kinh doanh và doanh nghiệp siêu nhỏ thì không phải thực hiện các quy định này. Ngoại lệ (vẫn phải thực hiện): doanh nghiệp kinh doanh dịch vụ xử lý dữ liệu cá nhân, trực tiếp xử lý dữ liệu cá nhân nhạy cảm, hoặc xử lý dữ liệu của từ 100.000 chủ thể trở lên.
- **Liên quan SSDLC:** yêu cầu bảo vệ dữ liệu cá nhân phải được đưa vào giai đoạn yêu cầu và thiết kế (privacy threat modeling như LINDDUN, tối thiểu hoá dữ liệu, mã hoá, kiểm soát truy cập, nhật ký), cùng đánh giá tác động xử lý dữ liệu cá nhân. Điều khoản cụ thể của Luật 91/2025 về các biện pháp kỹ thuật: **chưa xác minh toàn văn**.

Nguồn: https://thuvienphapluat.vn/van-ban/Quyen-dan-su/Nghi-dinh-356-2025-ND-CP-huong-dan-Luat-Bao-ve-du-lieu-ca-nhan-687428.aspx ; https://luatvietnam.vn/tin-van-ban-moi/da-co-luat-bao-ve-du-lieu-ca-nhan-2025-so-91-2025-qh15-186-102925-article.html ; https://www.pwc.com/vn/vn/publications/legal-news-brief/20260128-new-rules-personal-data-protection.html

### 4.6. Luật Trí tuệ nhân tạo: **Luật số 134/2025/QH15**

- Quốc hội khoá XV thông qua ngày **10/12/2025** (Kỳ họp thứ 10); **có hiệu lực từ 01/03/2026**.
- Chuyển tiếp cho hệ thống AI đã hoạt động trước ngày hiệu lực: 18 tháng với lĩnh vực y tế, giáo dục, tài chính; 12 tháng với các lĩnh vực còn lại (Điều 35 khoản 1).
- Luật bãi bỏ các quy định về AI trong Luật Công nghiệp công nghệ số số 71/2025/QH15, gồm Chương IV và một số khoản, điểm liên quan (Điều 33).
- Có yêu cầu bắt buộc với nội dung do AI tạo ra từ 01/03/2026 (Điều 11): đánh dấu machine-readable với âm thanh, hình ảnh, video do AI tạo; thông báo hoặc gắn nhãn với nội dung mô phỏng người thật, sự kiện thật. Chi tiết điều khoản về quản lý rủi ro và an ninh của hệ thống AI **chưa xác minh toàn văn**.

Nguồn: https://thuvienphapluat.vn/van-ban/Cong-nghe-thong-tin/Luat-Tri-tue-nhan-tao-2025-so-134-2025-QH15-679013.aspx ; https://english.luatvietnam.vn/law-no-134-2025-qh15-dated-december-10-2025-of-the-national-assembly-on-artificial-intelligence-422299-doc1.html ; https://nhandan.vn/duong-ray-cho-tri-tue-nhan-tao-post948240.html

---

## 5. Ánh xạ nghĩa vụ pháp lý vào giai đoạn SSDLC

| Giai đoạn SSDLC | Mỹ (SSDF, M-26-05) | EU CRA / NIS2 / AI Act | PCI DSS v4.0.1 | Việt Nam |
|---|---|---|---|---|
| Yêu cầu | SSDF PO.1 | CRA: đánh giá rủi ro, Annex I; AI Act: phân loại rủi ro | 6.2.1 | Xác định cấp độ HTTT (NĐ 331/2026); yêu cầu BVDLCN (Luật 91/2025) |
| Thiết kế | PW.1 | CRA: secure-by-design và secure-by-default; AI Act Điều 15 | 6.2.4 | Phương án bảo đảm an ninh mạng theo cấp độ |
| Lập trình | PW.4–PW.7 | NIS2 Điều 21(2)(e) | 6.2.2–6.2.4 | NĐ 333/2026 Điều 6.3(đ): rà soát mã nguồn, công cụ phát triển |
| Kiểm thử | PW.7–PW.8 | CRA: kiểm thử, đánh giá sự phù hợp | 6.2.3, 11.x | Kiểm tra, đánh giá an ninh mạng (NĐ 331/333) |
| Phát hành | PS.1–PS.3, SBOM (tuỳ chọn qua hợp đồng) | CRA: SBOM, CE, hồ sơ kỹ thuật | 6.3.2 inventory | Thẩm định / đánh giá điều kiện trước khi vận hành; tách môi trường (6.3(h)) |
| Vận hành | RV.1–RV.3 | CRA Điều 14: báo cáo 24h/72h/14 ngày từ 11/09/2026; support period | 6.3.3, 6.4 | Giám sát, ứng cứu sự cố, nhật ký |

---

## Nguồn tham khảo

**Hoa Kỳ**
- EO 14028: https://www.federalregister.gov/documents/2021/05/17/2021-10460/improving-the-nations-cybersecurity
- EO 14144: https://www.federalregister.gov/documents/2025/01/17/2025-01470/strengthening-and-promoting-innovation-in-the-nations-cybersecurity
- EO 14306: https://www.federalregister.gov/documents/2025/06/11/2025-10804/sustaining-select-efforts-to-strengthen-the-nations-cybersecurity-and-amending-executive-order-13694
- OMB M-23-16: https://www.whitehouse.gov/wp-content/uploads/2023/06/M-23-16-Update-to-M-22-18-Enhancing-Software-Security.pdf
- OMB M-26-05: https://www.whitehouse.gov/wp-content/uploads/2026/01/M-26-05-Adopting-a-Risk-based-Approach-to-Software-and-Hardware-Security.pdf
- CISA Secure Software Development Attestation Form: https://www.cisa.gov/secure-software-attestation-form
- Phân tích EO 14306: https://www.dwt.com/blogs/privacy--security-law-blog/2025/06/trump-cyber-order-changes-biden-eo-14144 ; https://iapp.org/news/a/trump-administration-issues-first-cybersecurity-executive-order-what-you-need-to-know

**EU**
- CRA (EU) 2024/2847: https://eur-lex.europa.eu/eli/reg/2024/2847/oj ; https://digital-strategy.ec.europa.eu/en/policies/cra-summary ; https://digital-strategy.ec.europa.eu/en/policies/cra-reporting
- NIS2 (EU) 2022/2555: https://eur-lex.europa.eu/eli/dir/2022/2555/oj
- AI Act (EU) 2024/1689: https://eur-lex.europa.eu/eli/reg/2024/1689/oj
- Digital Omnibus on AI (EU) 2026/1744: https://www.lewissilkin.com/insights/2026/07/27/the-digital-omnibus-on-ai-enters-into-force-today-102nedo

**PCI**
- PCI DSS v4.0.1: https://blog.pcisecuritystandards.org/just-published-pci-dss-v4-0-1 ; https://www.pcisecuritystandards.org/document_library/

**Việt Nam**
- Luật An ninh mạng 116/2025/QH15: https://thuvienphapluat.vn/van-ban/cong-nghe-thong-tin/Luat-An-ninh-mang-2025-so-116-2025-QH15-666020.aspx ; Điều 44: https://hethongphapluat.com/luat-an-ninh-mang-2025/dieu-44
- NĐ 333/2026/NĐ-CP (Công báo số 499): https://congbaocdn.chinhphu.vn/180507251028987904/2026/9/4/470335-1787890927_v1_1788486330_signed.pdf
- Thông cáo văn bản QPPL tháng 8/2026 (NĐ 331, 332, 333/2026): https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/9/tcbcvbqpplthang8.2026.bantrinh.signed.pdf
- Luật BVDLCN 91/2025/QH15: https://luatvietnam.vn/tin-van-ban-moi/da-co-luat-bao-ve-du-lieu-ca-nhan-2025-so-91-2025-qh15-186-102925-article.html
- NĐ 356/2025/NĐ-CP: https://thuvienphapluat.vn/van-ban/Quyen-dan-su/Nghi-dinh-356-2025-ND-CP-huong-dan-Luat-Bao-ve-du-lieu-ca-nhan-687428.aspx
- Luật Trí tuệ nhân tạo 134/2025/QH15: https://thuvienphapluat.vn/van-ban/Cong-nghe-thong-tin/Luat-Tri-tue-nhan-tao-2025-so-134-2025-QH15-679013.aspx
- NĐ 85/2016/NĐ-CP: https://thuvienphapluat.vn/van-ban/cong-nghe-thong-tin/decree-85-2016-nd-cp-on-the-security-of-information-systems-by-classification-318857.aspx

---

## Ghi chú kiểm định

- **Ngày kiểm định:** 23/12/2026 (kiểm định độc lập).
- **Số khẳng định đã kiểm:** khoảng 60 khẳng định về số hiệu, ngày ban hành, ngày hiệu lực, văn bản bị thay thế và nội dung điều khoản. Nguồn đối chiếu: văn bản gốc (Công báo số 499 ngày 04/09/2026 cho NĐ 333/2026; thông cáo báo chí văn bản QPPL tháng 8/2026 của Chính phủ; OMB M-26-05; PCI DSS v4.0.1 Requirements and Testing Procedures), Điều 44 Luật 116/2025/QH15, Điều 33–35 Luật 134/2025/QH15, Điều 41–42 NĐ 356/2025, cùng các nguồn pháp lý uy tín cho EU (CRA, NIS2, AI Act, Digital Omnibus on AI 2026/1744).
- **Số lỗi đã sửa:** 2 lỗi nội dung (ngày hiệu lực NĐ 328/2026; diễn giải sai Điều 41 NĐ 356/2025 về hộ kinh doanh, doanh nghiệp siêu nhỏ). Ngoài ra có 6 chỗ được bổ sung chi tiết hoặc gỡ nhãn "chưa xác minh" sau khi đã đối chiếu (EO 14306/SSDF, đề xuất sửa NIS2, Điều 13(8) CRA, PCI DSS Req. 6, chuyển tiếp và gắn nhãn trong Luật AI, số điều của NĐ 331/2026).
- **Còn chưa xác minh:** điều khoản bãi bỏ NĐ 85/2016; số quyết định công bố TCVN 14423:2026; trạng thái cuối năm 2026 của đề xuất sửa NIS2; bản SSDF cuối cùng (SP 800-218r1).
- Tài liệu chỉ phục vụ mục đích học thuật, **không phải tư vấn pháp lý**. Trước khi áp dụng, cần đối chiếu với văn bản gốc trên Công báo, vbpl.moj.gov.vn, EUR-Lex hoặc Federal Register.
