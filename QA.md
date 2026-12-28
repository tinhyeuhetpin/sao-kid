# Báo cáo QA • Sao Kids V1.2-web

Ngày 28/12/2026 · SAO-KIDS-WEB-001 · Nhánh feature/sao-kids-web-001

## Kết quả

Đã chạy Playwright Python với Chrome headless 159.0.8154.113, ngữ cảnh thử riêng, tắt mạng, mở file://. Hai lượt cuối chạy trên hoc-lieu và trên thư mục “Kiểm thử bản 1.2” sau khi giải nén ZIP. Mỗi lượt đạt 168 tổ hợp bố cục, tổng 336 lượt quan sát tự động. Không cộng thêm các lần chạy khi đang sửa vào tổng này.

| Kích thước CSS | Một lượt | Sau giải nén |
|---|---:|---:|
| 360×800 | 24 | 24 |
| 390×844 | 24 | 24 |
| 768×1024 | 24 | 24 |
| 1366×768 | 24 | 24 |
| 1920×1080 | 24 | 24 |
| 375×800 và 1280×800 giữ từ V1.1 | 48 | 48 |

Mỗi kích thước có 12 buổi × 2 mức. Bộ thử bấm lộ trình qua vai trò và nhãn, kiểm tra tiêu đề nhận focus, nội dung đúng mức, ba bước ở chế độ toàn bài, liên kết, tràn ngang bên trong và khung trang, kích thước vùng bấm tối thiểu 44 px. Kiểm tra nút bắt đầu nằm trong màn hình 390 và 1366. Các luồng chức năng dưới đây chạy riêng, không nhân với ma trận.

## Lỗi đã sửa và kiểm thử chức năng

- V1.1 ở 390 và 1366 px đều trở về Explorer B01 sau khi đánh dấu Creator B08 và tải lại, B12 đi tiếp về B01 và dữ liệu {} gây done.includes is not a function. Xem before.txt. Bản mới tiếp tục đúng bước 2 B08, giữ mức, cho bỏ dấu và kết thúc ở tổng kết bốn tệp, hiện bài thiếu hoặc đề nghị ôn khi đủ 12 dấu.
- Kiểm tra 0/12, 12/12, nhập mảng cũ có trùng và phần tử sai, tải lại sau đặt lại, JSON hỏng, dữ liệu sai kiểu, chặn bộ nhớ, phiên chung giữ nguyên bản lưu, hủy và xác nhận xóa.
- Cả ZIP và HTML rời đều qua sáu hoạt động. Bắt đủ 5 sao, chơi lại, ghép SAO bằng nút và phím vật lý, gõ Bé vẽ cá. bằng Unicode và chuỗi Telex, trả lời sai rồi đúng câu an toàn, đổi 2 thành 3 hộp ra 30.000 đồng, Táo từ 5 hòa Sữa ở 12 rồi dẫn đầu ở 13. Telex tích hợp chỉ hỗ trợ câu mẫu đầu, các câu khác dùng bộ gõ của máy.
- Kiểm tra Tab, Enter, Space, Esc, phím phải khi chiếu, gõ trong ô số không chuyển bước, thoát bằng nút, giữ nguyên hồ sơ. Phóng CSS 200% ở 1366×768 trên trang đầu và toàn bài B08. Không có lỗi console, pageerror hoặc yêu cầu HTTP(S) ghi nhận trong trang thử.
- Đối chiếu byte của 18 lượt tải bài tập B02, B04–11 cho cả hai mức và 6 lượt tải tài liệu người lớn mỗi lần chạy. Mở hai HTML gia đình đúng đường dẫn. Đã sửa trường hợp Chrome file:// mở PDF thay vì tải xuống. HTML rời không có liên kết tải cho các màn hình được thử.
- Đã xem ảnh trang đầu, B01, B08, B12, lộ trình, phòng luyện tập, giáo viên và phụ huynh ở 390 và 1366. Sửa lỗi CSS làm thanh điều hướng phụ huynh rơi sang cột riêng, kiểm tra lại ảnh. Hai ảnh ghép có bản trước bên trái và bản sau bên phải.
- FontTools kiểm tra 169 chữ cái phân biệt hoa thường trong bài và chuỗi mẫu trên Baloo 2, Be Vietnam Pro 400 và 700. check.py đạt 12 buổi, 15 kỹ năng, liên kết mốc, thời lượng, trọng số và ví dụ tiết kiệm. Kiểm đếm trực tiếp 12 × 8 slide. Toàn bộ 47 tệp gốc trong phạm vi đối chiếu có SHA-256 trùng trước, sau và sau giải nén, gồm Office, PDF, hai HTML gia đình, bài tập, mẫu, hình và tài liệu tham chiếu. index.html và BAT-DAU.txt được cập nhật có chủ đích.

## Giới hạn và cách dùng

Chưa ghi nhận lỗi còn mở trong các ca đã chạy. Kiểm tra hình học tự động không phát hiện được mọi trường hợp chữ bị che. Chưa thử lớp thật, Office thực tế, máy in, Safari, iPhone, bộ gõ hệ điều hành hoặc trình đọc màn hình. Các kích thước là mô phỏng Chromium. Chưa kiểm định WCAG toàn diện. Tiến độ phụ thuộc chính sách lưu file:// của trình duyệt. Web không chấm tệp.

Giải nén toàn bộ và mở index.html. HTML rời chỉ có bài và hoạt động, không kèm kho tệp. Không triển khai KIDS-014 đến KIDS-016, không push, deploy hay merge.

## Mốc Git cục bộ

- e4bf1ec · Bản gốc từ ZIP, không có lịch sử Git đi kèm.
- 3c0477f · Ghi nhận lỗi và mô-đun tiến độ.
- e910552 · Mã web và bộ học liệu phát hành.
- 10f3650 · Kiểm thử, kiểm kê và đóng gói.

SHA-256 ZIP là 74B515840C08DCC98FC5256C5D0E7B9D0EBA1E390AEC5D3397A5B13C768E3F84. SHA-256 HTML rời là C8A4EE7B3722004134B66BC41C059D78ECDC8865F6924B1559CC20697631DEEF.
