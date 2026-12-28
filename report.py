exec(open('build.py').read().split("gv=hs=")[0])
report=page('BÁO CÁO TRIỂN KHAI   /   28.12.2026','Sao Kids • Bản 1.0','''<b>Em làm chủ máy tính</b><p>12 buổi × 90 phút　•　8–12 tuổi</p><aside>Bộ tài liệu đã đóng gói để dạy thử trên máy tính. Hiệu quả tiếp thu và thời lượng thực tế cần kiểm chứng tại lớp.</aside>
<h2>KIDS-001 và 002　Khung chương trình</h2><p>Giữ 15 kỹ năng, hai mức Explorer và Creator. Từ buổi 4, mỗi em chuẩn bị dần lời giới thiệu, bảng giá, bài trình chiếu và áp phích cho Hội chợ tuổi thơ.</p>
<h2>KIDS-003 và 004　Nhận diện và bài mẫu</h2><p>Thiết kế Robot Sao, quy định màu chữ và mẫu in. B01 gồm bài vẽ trong Paint, hướng dẫn khắc phục lỗi tràn màu, phiếu học và 8 slide.</p>
<h2>KIDS-005　Thử lớp còn mở</h2><p>Đã kiểm tra bản in và slide mẫu. Phiếu Day-thu.md ghi cách quan sát, thời gian và số lần cần trợ giúp. Chưa có học sinh tham gia nên chưa có số liệu tiến bộ.</p>
<h2>KIDS-006 đến 009　Bốn học phần</h2><p>Ba buổi máy tính, ba buổi Word, ba buổi Excel, hai buổi trình chiếu và thiết kế. Dùng PowerPoint để mọi em có thể làm poster ngoại tuyến. Canva cho Giáo dục chỉ dùng khi đủ điều kiện. ChatGPT nằm ngoài khóa cơ bản.</p>
<h2>KIDS-010　Đánh giá</h2><p>Buổi 12 dùng bốn sản phẩm để kiểm tra khả năng tự làm. Kèm sổ 15 kỹ năng, hộ chiếu, thẻ phím tắt, tài liệu gia đình và mẫu chứng nhận.</p>''',False)
report+=page('BÁO CÁO   /   KIỂM TRA VÀ BÀN GIAO','Cách mở bộ học liệu','''<aside>Giải nén Sao-Kids-1.0.zip. Đọc BAT-DAU.txt và mở index.html. Dùng thư mục Tap cho trẻ, giữ Mau để đối chiếu. Bản HTML rời chỉ dùng để xem và chơi thử.</aside>
<h2>KIDS-011　Website ngoại tuyến</h2>12 bài có hai mức, chế độ chiếu, lưu tiến độ trên trình duyệt và sáu hoạt động gồm bắt sao, gõ có dấu, đố vui, bàn phím, tính tiền, phiếu bầu. Chưa xuất bản lên Internet.
<h2>KIDS-012　Kết quả kiểm tra</h2>
<ul><li>Khớp 12 buổi, 15 kỹ năng và mốc đánh giá. Bản in giáo viên và học sinh mỗi bản 12 trang. Đã kết xuất 12 bộ PowerPoint, mỗi bộ 8 slide.</li>
<li>Chromium ở chiều rộng 375 và 1.280 px, hai nhóm tuổi, 12 bài. Kiểm tra 48 lượt, đường dẫn tệp, tiến độ sau tải lại và sáu hoạt động.</li>
<li>LibreOffice tính lại tổng 3 món và 5 món lần lượt 39.000 và 63.000 đồng. Tiết kiệm còn thiếu 55.000 đồng trước khi thay số.</li>
<li>Năm tình huống đánh giá đúng dự kiến gồm đủ chuẩn, thiếu SK04, thiếu SK05, bỏ trống một kỹ năng và chỉ có ba sản phẩm.</li></ul>
<h2>Giới hạn và lưu trữ</h2>Chưa thử trên máy Windows của lớp hoặc Microsoft Office bản cài thực tế. Hình Robot Sao làm minh họa, thao tác phần mềm do giáo viên làm mẫu trực tiếp. GitHub chưa hoàn tất xác minh thiết bị. Kho Git cục bộ có nhật ký và bản sao phục hồi trong gói nguồn.
<h2>Ưu tiên buổi thử đầu tiên</h2>Ghi riêng thời gian để mỗi em tìm lại tranh và số lần cần nhắc. Nếu nhiều em gặp khó, chuyển thao tác lưu lên sớm hơn và thử lại ở B03.''',False)
pdf('Bao-cao-Sao-Kids',report)
