# Sao Kids • Đánh giá sau WEB-001

28/12/2026 · Đề xuất thử nghiệm, chưa phải kết quả học sinh. [Mốc nguồn](https://github.com/tinhyeuhetpin/sao-kid/commit/7b1e1fe78a9acc7436f80953a40ea740457fe5d8)

## Quyết định đề nghị

Giữ nền V1.2-web. Sửa luồng đứng lớp và việc quay lại bài trước. Dựng thử một hòn đảo có vườn và hội chợ, hoàn thiện sâu ba nhiệm vụ B03, B08, B11. Duy trì lối vào bài thẳng và danh sách 12 bài. Chỉ mở rộng sau khi nhóm học sinh thật làm được việc trên máy.

## Đang ở đâu?

- Tại lần đọc, main và feature/sao-kids-web-001 trỏ cùng 7b1e1fe. Truy vấn PR không trả về mục nào. Không lấy sự trùng HEAD làm bằng chứng cách merge hay trạng thái triển khai online. README dẫn tới gói offline, HTML rời, nguồn, QA và mã băm. Chưa xác minh website công khai.
- KIDS-001–004 và 006–013 đã có đầu ra tương ứng. WEB-001 đáp ứng phần lớn phạm vi chức năng V1.2. KIDS-005 còn thiếu dữ liệu lớp. KIDS-014 brochure, 015 slide và 016 hồ sơ cá nhân chưa triển khai theo nhật ký. Tạm hoãn mở rộng cả ba. Chụp hình cho brochure sau khi chốt giao diện, sửa slide theo điểm học sinh thực sự vướng.
- [QA gốc](../../QA.md) ghi 168 tổ hợp mỗi lượt, hai lượt. Lần kiểm tra độc lập dùng nguồn đọc theo SHA, 12 tệp phông từ repo, 47 tệp cục bộ V1.1 đối chiếu truoc.sha256, app.py sinh index.html trùng tệp đọc từ GitHub. Đã chạy test_web.py bằng Chromium 158 offline, đạt 168 tổ hợp, 6 hoạt động, tiến độ, hai góc người lớn, HTML rời và thu phóng CSS. Không xác nhận byte của toàn bộ ZIP phát hành, giấy phép nhúng trong bản rời hay trình duyệt thực tế khác.
- Kiểm tra bổ sung 12 × 3 bước × 2 mức × 2 khổ có 144 trạng thái, không tràn ngang toàn trang. Khi mở trực tiếp từng bước trong thử nghiệm, ở 390×844 có 6/72 trạng thái tiêu đề thao tác đi quá đáy khung đầu, ở 1366×768 là 0/72. Đây là chỉ báo bố cục, không phải số học sinh gặp khó. Bản đồ hiện thấy trọn 3 nút bài trên điện thoại và 9 trên máy tính trước khi cuộn. Xem deep.py, ảnh và log kèm theo.

## Phát hiện thực tế

| Ưu tiên | Dấu hiệu và nguyên nhân | Thay đổi nhỏ nhất |
|---|---|---|
| P1 | Đang B08 bước 2, mở lộ trình sang B03 rồi quay B08, về bước 1. progress.js chỉ giữ một cặp i, step. route() đặt 0 khi đổi bài. | Lưu bước theo buổi. Có nút quay về nhiệm vụ đang dở và bắt đầu lại từng bài. |
| P1 | Chọn trình chiếu B12, bấm Tổng kết. render('summary') khôi phục state học sinh. Thử với hai dấu thì màn chiếu hiện 2/12 và bài còn thiếu của phiên cũ. | Tổng kết giáo viên riêng, bốn tệp và câu hỏi, không hiển thị tiến độ học sinh. Thoát về góc giáo viên. |
| P1 | B07 ví dụ ghi A B C D rồi liệt kê số liệu, trong khi bước kiểm yêu cầu tên trường và dùng D2. B08 bước 3 nhúng trò tính tiền sữa, không kiểm việc chọn đủ vùng SUM. | Hiện cả tọa độ, nhãn cột, hàng 1 và hàng 2. Dùng thử thách sửa SUM thiếu ngày. |
| P2 | route() gồm thẻ chặng. examples.js dùng chung biểu tượng doc cho B04–05, table cho B06–08, slide cho B10–11. B04, B06, B07, B09 và B11 ít thay đổi minh họa theo bước. | Mỗi điểm có hình riêng và ví dụ thay đổi đúng thao tác vừa dạy. Giữ Baloo 2, Be Vietnam Pro và icon chức năng. |
| P2 | games.js gắn 7 vị trí ở 6 buổi. Cùng gợi ý data[i][5] lặp ở ba bước. Mở đáp án và tự đánh dấu được trước khi thử. | Thêm gợi ý theo lỗi, dự đoán trước khi xem mẫu. Cho phép bỏ qua, phân biệt đã thử và tự đánh dấu. |
| P2 | Web vẫn là tài liệu hỗ trợ. Việc tìm tệp, sửa văn bản và xuất ảnh diễn ra ngoài trình duyệt. | Thầy quan sát đầu ra thật. Không dùng thời gian ở web, số sao hoặc số lần bấm làm bằng chứng thành thạo. |

## Vì sao chọn Đảo Hội Chợ?

Vườn thuần túy dễ thể hiện quá trình lớn lên, nhưng khó phân biệt 12 nơi nếu chỉ đổi màu cây. Năm đảo tách rời dễ tạo nhiều lượt đi lại và làm đứt dự án gian hàng. Một đảo với năm khu nối nhau giữ chung mục tiêu, đủ khác biệt để trẻ nhớ vị trí. Vườn là nơi biến đổi theo việc đã làm. Chưa có nghiên cứu nào được dùng ở đây để khẳng định đảo chắc chắn tốt hơn danh sách.

Màn đầu có hai lối rõ. “Tiếp tục B08 · Bước 2” vào thẳng nhiệm vụ. “Khám phá đảo” mở bản đồ. Desktop có bản đồ và bảng nhiệm vụ nhỏ, điện thoại hiển thị khu đang chọn với 1–3 địa điểm, chuyển khu bằng nút kèm tên. Không bắt kéo bản đồ, phóng to hoặc xem hoạt cảnh. Danh sách và bản đồ dùng cùng dữ liệu, không khóa tuyến. Thầy mở Bxx ngay bằng bộ chọn. Khi vào học, bản đồ thu lại, chỉ còn mục tiêu, ví dụ đang thay đổi và hành động kế tiếp.

Hình minh họa gốc 2.5D làm nền. Đặt nút HTML thật trên lớp riêng, có thứ tự Tab, nhãn và tiêu điểm. Mỗi khu có hình dáng riêng. Nút công cụ dùng SVG nét đồng bộ. Phản hồi một lần 200–400 ms sau hành động có ý nghĩa, tắt khi giảm chuyển động. Không nhạc nền, pháo hoa liên tục, đua tốc độ hoặc chuỗi ngày. Sản phẩm trên đảo là biểu tượng mô phỏng theo thao tác tự báo, không giả đọc tệp cá nhân.

## 12 nơi, 12 việc có thể nhìn thấy

| Buổi · nơi | Thử thách có mục đích | Minh chứng khi rời web |
|---|---|---|
| 01 Bến Họa sĩ | Bánh bị tràn màu. Chọn đường viền cần khép. | Tô trong Paint, lưu PNG rồi mở lại. |
| 02 Bưu điện | Thư “Be ve ca” mất dấu. Sửa một chữ rồi hoàn tác. | Gõ câu mới trong Notepad, mở TXT còn dấu. |
| 03 Kho hạt giống | Tìm tranh trong kho, chép thay vì di chuyển. Người lạ xin ảnh, chọn dừng và báo. | Tự tìm tranh và thư, giữ tệp gốc. |
| 04 Nhà in | Khách đọc câu đầu vẫn chưa biết bán gì. Sửa tiêu đề. | Đổi tên quầy, lưu DOCX đúng chỗ. |
| 05 Xưởng thiệp | Khách không thấy giờ. Đổi vị trí ảnh và giờ. | Bạn đọc lại giờ sau 5 giây. |
| 06 Nhà điều hành | Một ca trực bị bỏ trống. Điền việc và kiểm tra. | Sửa nguồn Word, xuất PDF, mở kiểm tra. |
| 07 Chợ vườn | Khách mua ba bánh giá 5.000 đồng. Chọn ô số lượng, không sửa đơn giá. | D2 = B2*C2 cho 15.000, đổi B2 rồi kiểm tra. |
| 08 Nhà heo đất | Tìm khoản tiền bị bỏ sót và giải thích vì sao tổng thiếu. | Sửa SUM, đổi B2, hoàn tác, lưu lại. |
| 09 Vườn bình chọn | Thêm 8 phiếu cho táo, dự đoán món dẫn đầu trước khi xem biểu đồ. | Chỉ cột 13 so với 12 trên biểu đồ mới. |
| 10 Sân khấu kể chuyện | Khách hỏi giá giữa lúc nói. Tìm trang đúng. | Trở lại slide giá và trả lời bằng lời mình. |
| 11 Xưởng áp phích | Đọc bảng hiệu từ xa. Chỉnh một chi tiết rồi thử lại với bạn. | Mở PNG, đối chiếu giá với Excel, không có thông tin riêng. |
| 12 Hội chợ | Khách đổi từ hai lên ba hộp sữa. Tệp nào cần sửa, tệp nào giữ nguyên? | Mở 4 sản phẩm, tổng tăng 10.000, giải thích đơn giá không đổi. |

## Một buổi mẫu có thể dạy thử ngay • B08

0–5 phút, tìm lại Bang-gia.xlsx. 5–10 phút, thầy đưa số dư 35.000 và năm khoản 5.000, 10.000, 5.000, 15.000, 10.000. “Sao đã cộng đủ chưa?” 10–20 phút, thầy nói cách kiểm vùng đầu và cuối bằng ví dụ khác. 20–40 phút, học sinh thử chọn vùng trên web rồi làm trên trang Heo trong Excel. Nghỉ 5 phút. 45–65 phút, tính B7, B9, đổi B2 rồi hoàn tác. 65–80 phút, về Quay cộng cột D, thử một lỗi mới. 80–85 phút, giải thích với bạn. 85–90 phút, đóng và mở lại tệp. Web có thể tắt sau phần minh họa.

Explorer chọn ô cuối bằng thẻ ngày, sau đó tự nhập công thức. Creator sửa =SUM(B2:B5), nói thiếu khoản nào và tự thử một vùng sai khác. Sai lần đầu chỉ hỏi “Thứ sáu ở hàng nào?”. Lần hai tô hai mốc. Chỉ sau khi xem mẫu mới hiện đáp án. Đúng là B7 45.000, B9 55.000. Khi B2 thành 25.000, B7 65.000, B9 35.000. Chú ý 35.000 ban đầu là tổng sai, 35.000 cuối là tiền còn thiếu đúng. Ghi nhãn đại lượng, không chấm chỉ bằng số.

## Bằng chứng và giới hạn

- [Sailer & Homner, tổng hợp nghiên cứu trò chơi hóa](https://link.springer.com/article/10.1007/s10648-019-09498-w) ghi nhận tác động trung bình nhỏ và khác nhau theo kết quả nghiên cứu. Dùng tình huống và phản hồi, chưa hứa tăng điểm.
- [Sundararajan & Adesope, 2020](https://eric.ed.gov/?id=EJ1263249) cho thấy chi tiết hấp dẫn nhưng không liên quan có thể làm giảm học tập. Bản đồ dành cho tìm đường, minh họa trong bài chỉ làm sáng tỏ thao tác.
- [IES, Organizing Instruction and Study](https://ies.ed.gov/ncee/wwc/Docs/PracticeGuide/20072004.pdf) gợi ý xen ví dụ và tự giải, ôn cách quãng. Kiểm tra lại việc lưu ở B03, B06 và B12.
- [EEF, tự điều chỉnh học tập](https://educationendowmentfoundation.org.uk/education-evidence/teaching-learning-toolkit/metacognition-and-self-regulation) hỗ trợ cách thầy nói rõ cách nghĩ, cho thử và rút dần gợi ý.
- [Teach Computing, Event planning](https://teachcomputing.org/curriculum/key-stage-2/data-and-information-spreadsheets/event-planning) dùng bảng tính để lập chi phí sự kiện. Đây là ví dụ thiết kế, không phải chuẩn bắt buộc cho trẻ 8 tuổi.
- [Interland](https://beinternetawesome.withgoogle.com/vi_vn/cau-hoi-thuong-gap) là tham chiếu hoạt động trên trình duyệt. Không sao chép nhân vật, bản đồ hay hình ảnh. [WCAG 2.2](https://www.w3.org/TR/WCAG22/) dùng đối chiếu bàn phím, focus và chuyển động. 48 px là mục tiêu thiết kế của dự án.

## Thử nghiệm tại lớp

Tách hai câu hỏi. Đầu tiên giữ nguyên nội dung và so sánh tìm bài trên danh sách với bản đồ. Đổi thứ tự theo từng cặp, dùng hai bài tương đương, tránh cho nhóm sau lợi thế nhớ vị trí. Sau đó cố định cách vào bài, so sánh cách hướng dẫn cũ với nhiệm vụ có phản hồi, dùng dữ liệu tương đương khác tên món. Thầy dùng cùng số lời nhắc. Mỗi em thử lại trên máy ở buổi sau với dữ kiện mới, không mở đáp án. Xem cả hai tuổi riêng và ghi số em thực tế, không suy luận thống kê từ một lớp nhỏ.

Tiêu chí thử nội bộ cho lớp 8 em, chưa phải kết quả. Ít nhất 7/8 tìm đúng trong 20 giây không nhắc, ít nhất 6/8 làm lại độc lập ở buổi sau, không hụt quá 5 phút thực hành Office so với buổi tương đương. Nếu bản đồ làm tìm chậm hoặc cần nhắc nhiều hơn, giữ danh sách mặc định. Nếu trẻ thích nhưng không nhớ cách làm thì sửa nhiệm vụ. Nếu kết quả tương đương, ưu tiên giao diện đơn giản hơn. Lớp ít hơn 8 em báo số đếm cụ thể, thử thêm lớp trước khi mở rộng. Chỉ lưu kết quả tổng hợp, không đẩy dữ liệu trẻ lên GitHub.
