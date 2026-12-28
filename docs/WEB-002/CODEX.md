# SAO-KIDS-WEB-002 • Bộ lệnh cho Codex

Dùng trên repo https://github.com/tinhyeuhetpin/sao-kid. Nếu nhận ZIP đánh giá, giải nén tại thư mục tạm và đọc docs/WEB-002/REVIEW.md trước. Giao nguyên tệp này cho Codex. Thực hiện 00 đến C, dừng trước D để thu bằng chứng lớp thật. Không yêu cầu người dùng duyệt lại từng bước. Không bịa kết quả.

## 00 • Đồng bộ nhật ký trước khi sửa

Kiểm tra remote đúng tinhyeuhetpin/sao-kid, git status, các chỉ dẫn AGENTS.md và HEAD main hiện thời. Mốc nghiên cứu 7b1e1fe78a9acc7436f80953a40ea740457fe5d8. Nếu main đã đổi, đọc diff, chạy lại các ca liên quan và cập nhật nhận định. Không đè tệp người khác. Dùng worktree sạch và nhánh docs/sao-kids-web-002-review hoặc nhánh nối tiếp nếu đã tồn tại, không force push. Chép đúng docs/WEB-002 từ ZIP vào repo, kiểm tra trước khi ghi đè. Nếu đã có cùng nội dung thì bỏ qua. Không chép ZIP vào repo.

Đọc NHAT-KY.md và nối một mục WEB-002 theo nội dung JOURNAL.md, dùng ngày chạy thật, ghi rõ phần kế thừa và phần vừa thực hiện. Đồng bộ tài liệu bằng commit và push vào nhánh này ngay. So sánh git rev-parse HEAD và git ls-remote origin refs/heads/<tên-nhánh>. Chỉ ghi đã đồng bộ khi hai SHA trùng. Gửi lại link commit. Nếu chỉ được giao lưu nhật ký, dừng tại đây.

## Quy tắc cho từng mốc còn lại

Tạo nhánh feature/sao-kids-web-002 từ mốc tài liệu. Mỗi lần hoàn tất một phần A, B hoặc C đều cập nhật NHAT-KY.md, thêm kết quả và giới hạn trong docs/WEB-002, commit rõ phạm vi, push đúng nhánh rồi kiểm SHA từ xa. Dùng log Git làm nguồn SHA của chính commit, không tạo vòng lặp sửa SHA. Nếu thiếu quyền, giữ thay đổi dưới dạng patch có thể áp dụng, không báo thành công. Không merge, deploy, sửa cài đặt GitHub, tạo tài khoản hoặc đưa dữ liệu trẻ vào Git. Không chạm AI Công Vụ, KIDS-014–016. Không chạy build.py hay family.py. Giữ nguyên byte 47 học liệu, bai.txt và bộ font kèm giấy phép. Kiểm các mã băm trước/sau. Dựng từ nguồn bằng app.py, không sửa thẳng index.html. Chuyển đầu ra mới sang V1.3-pilot, giữ bản V1.2 có thể phục hồi. Cập nhật đồng bộ đường dẫn test và release, không làm hỏng bản rời. Chỉ dùng tài nguyên offline. Đảm bảo file:// sau giải nén không cần máy chủ, font ngoài, API, mạng hoặc đăng nhập.

## A • Sửa hai lỗi dạy học và ví dụ bảng tính

1. Viết regression test qua nút trên giao diện trước sửa. B08 bước 2 → lộ trình → B03 → lộ trình → B08 phải tiếp tục bước 2. Lưu stepsByLesson cho 12 buổi với bước 0–2 trong progress.js, biết nhập dữ liệu v2 vào bài cũ, xử lý saokids1 và dữ liệu hỏng. Bảo toàn done, age, phiên tạm và chế độ từ chối lưu. Bài nào cũng có nút làm lại riêng, không tự xóa dấu hoàn thành. Kiểm tra tải lại sau khi chuyển và khi đóng giữa chừng. Kiểm tra Bài trước và Bài tiếp theo cùng quy tắc.
2. Tách state trình chiếu với state học sinh, sao chép sâu các mảng. Tái hiện học sinh có hai dấu, thầy mở B12, nhấn Tổng kết. Chỉ hiện bốn sản phẩm, câu hỏi, thao tác thoát về giáo viên. Không hiển thị 2/12, bài chưa đánh dấu của trẻ hoặc ghi thay đổi vào localStorage. Thử cả Esc và phím mũi tên. So sánh bản lưu trước/sau và xác nhận khi quay lại học sinh vẫn đúng bước cũ.
3. B07 mô phỏng đúng Excel với nhãn A–D, hàng 1 tên trường, B2=3, C2=5000, D2=15000. Làm nổi ô liên quan từng bước, không dùng màu đơn độc. B08 phân biệt hai tổng, tiền còn thiếu, Hai–Sáu. Chỉ dẫn và gợi ý thay đổi theo bước. Giữ Tính tiền trong phòng luyện tập, B08 dùng bài vùng SUM ở phần C.
4. Chạy test độc lập cho phần A, báo cáo trước/sau và đồng bộ mốc.

## B • Bản đồ Đảo Hội Chợ có thể bật tắt

Dùng Dao-Hoi-Cho.png làm tham chiếu mỹ thuật gốc. Hình là ý tưởng năm khu, không chứa 12 nút chính xác. Phối cảnh 2.5D, màu xanh nước, nắng ấm, bóng nhẹ. Giảm chi tiết ngay dưới nhãn. Không lấy hình trò chơi đã có. Cắt giảm dung lượng tài nguyên phái sinh nếu cần, giữ ảnh gốc trong docs. Không tải tài nguyên ngoài.

Trên desktop hiển thị cảnh đảo và nhiệm vụ gần nhất, có nút Tiếp tục ngay. Tại 5 công trình đặt nút HTML theo tỷ lệ ảnh, không đóng chữ vào ảnh. Cổng chuột B01–03 dưới trái, nhà in B04–06 trên trái, chợ vườn B07–09 trên phải, xưởng màu B10–11 dưới phải, sân khấu B12 ở giữa. Chọn một công trình mở 1–3 điểm bài có tên và icon riêng theo REVIEW.md, vào bài trong tối đa hai lựa chọn từ bản đồ. Không tạo 12 chấm trùng nhau. Luôn có danh sách tương đương, giữ chọn trực tiếp từng buổi trên máy chiếu. Từ trang đầu vào lại bài dở bằng một thao tác. Không khóa tuần tự, không yêu cầu hoàn thành hoạt cảnh.

Trên di động hiển thị 5 khu dễ chọn và phóng riêng khu hiện tại với 1–3 nút bài. Không thu nhỏ cả desktop. Bàn phím và nút bấm đều dùng được, tên thuần Việt trước mã, aria-current, focus rõ, chạm 48px, không bắt kéo hay dựa vào âm thanh. Tạo 12 SVG có hình bóng khác nhau, không dùng chung table cho ba điểm liên tiếp. Giữ Baloo 2 cho tiêu đề và Be Vietnam Pro cho nội dung. Dấu tự chọn hiện một thay đổi nhỏ như treo thiệp, bật biển giá hay thêm hoa. Chuyển động 200–400 ms tối đa một lần, không rung/chớp/lặp, tuân thủ reduced-motion. Khi vào bài, ẩn cảnh nền. Không bảng xếp hạng, không phạt nghỉ học. Lưu lựa chọn bản đồ hoặc danh sách, có công tắc quay về giao diện V1.2. Chụp cả hai chế độ rồi commit và đồng bộ.

## C • Ba nhiệm vụ mẫu, không nhân rộng khi chưa có thử lớp

Tạo mô-đun dữ liệu nhiệm vụ tách khỏi render, đủ 12 điểm truy cập nhưng chỉ thay sâu B03, B08, B11. Bản cũ vẫn chọn được để đối chứng. Mỗi nhiệm vụ gồm tình huống ngắn, dự đoán, thử trên web, phản hồi theo lỗi, làm trong ứng dụng, đóng mở và giải thích. Một thao tác chính mỗi màn hình. Có nút thầy làm mẫu, ẩn đáp án, hiện một gợi ý, đổi dữ kiện và mở bài đúng mức. Học sinh chủ động xem mẫu, không khóa bài. Mọi phản hồi gắn với việc vừa làm. Không chấm Office tự động, không đọc tệp riêng, không lưu nội dung nhập.

- B03 Kho hạt giống. Mô phỏng Tam và Quay-Sao, tranh và thư. Explorer chọn nguồn, hành động sao chép và nơi nhận bằng nút. Creator thêm Anh và Thu, sửa tệp đặt sai. Nếu chọn di chuyển, hiện khác biệt về bản gốc và cho hoàn tác. Kiểm tra tình huống người lạ xin ảnh. Thoát mô phỏng rồi yêu cầu thao tác trên hai tệp luyện thật.
- B08 Nhà heo đất. Dùng đúng 5 khoản và địa chỉ ô trong REVIEW.md. Chọn ô cuối bằng nút hoặc bàn phím, không chỉ kéo. Nhầm B5 thì gợi ý ngày bị bỏ qua, B7 thì báo đang cộng cả ô tổng. Thử đổi B2 và hoàn tác. Kiểm đúng nhãn và số 35.000, 45.000, 55.000, 65.000. Thực hành Excel trên tệp B07, giữ cảnh báo bản trống. Explorer quay lại D2:D4, Creator D2:D6. Không lộ đáp án trước khi dự đoán trừ yêu cầu xem mẫu.
- B11 Xưởng áp phích. Cho đổi độ tương phản, cỡ chữ, giá, xem bản nhỏ và thử với bạn. Sửa sai giá bằng cách đối chiếu đơn giá Sữa ở C3, không lấy thành tiền. Không chấm thẩm mỹ tự động. Thực hành PowerPoint thật, xuất PNG, mở kiểm tra.
- Bổ sung kiểm thử mỗi nhánh sai, đúng, gợi ý, chơi lại, chuyển bài và đổi tuổi giữa chừng. Kết thúc bằng câu hỏi mới cùng kỹ năng để học sinh giải thích.

## QA và bàn giao sau C

Chạy check.py, app.py, font_check.py, test_web.py, release.py và test lại bản giải nén theo README. Giữ ma trận gốc 168 tổ hợp và chạy lại với cả 2 chế độ. Kiểm đủ 36 bước × 2 tuổi × 2 khổ 390×844, 1366×768. Ghi số test thực chạy, không nhân danh nghĩa. Kiểm 5 trạm, từng nút bài, điểm neo khớp hình, focus, 200% zoom, giảm chuyển động, 6 hoạt động cũ, 3 nhiệm vụ mới, không lưu, file://, HTML rời và đường dẫn có dấu. Lưu ảnh thật trước/sau desktop, mobile, máy chiếu, mở và tự xem rồi sửa. So sánh thời gian tải và dung lượng với V1.2 trên cùng máy, nêu phương pháp. Không công bố đã chạy Windows, iPhone hay thử lớp nếu chưa thực hiện. Bàn giao ZIP đầy đủ, HTML rời, nguồn, SHA-256, QA, link các commit đã xác minh và phiếu thử lớp. Ghi riêng phần chưa kiểm chứng.

## D • Chỉ sau khi thầy cung cấp kết quả lớp

Dùng PILOT.md. Đối chiếu số em tìm đúng, tự làm được sau một buổi, số lời nhắc và thời lượng thực hành. Chỉ đưa bản đồ lên mặc định nếu lợi ích rõ và không làm giảm khả năng tự làm. Nếu không đạt, giữ danh sách mặc định, sửa đúng nguyên nhân rồi thử lại. Sau đó mới xây các nhiệm vụ còn lại theo REVIEW.md. Không bịa quan sát hoặc coi tự đánh dấu là kết quả.
