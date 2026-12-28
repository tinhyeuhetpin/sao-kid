# Sao Kids V1.3-pilot · Báo cáo bàn giao WEB-002C

Ngày 28/12/2026 · Nhánh feature/sao-kids-web-002 · Dừng trước WEB-002D

## Mở để dạy thử

Giải nén toàn bộ Sao-Kids-Web-1.3-pilot.zip vào một thư mục riêng rồi mở index.html. Không cần mạng. Giữ nguyên các tệp cạnh trang. Bản HTML rời chứa đảo, Robot Sao, hai phông và hoạt động, không kèm tệp tải. Chuẩn bị File Explorer, Excel, PowerPoint và bản sao thư mục Tap khi làm trên máy.

Chọn mức trước khi bắt đầu. Trong Xem lộ trình, danh sách là mặc định khi chưa có lựa chọn. Khám phá đảo đưa thẳng vào bản đồ. Chọn khu rồi chọn bài. Nút tiếp tục bỏ qua bản đồ. B03, B08 và B11 có nút Thử nhiệm vụ. Trong đó, Hướng dẫn V1.2 trở về luồng từng bước đã sửa lỗi. Dùng bản [V1.2 lưu trữ](../../ban-giao/Sao-Kids-Web-1.2.zip) khi cần đối chứng đúng nguyên bản.

Trong Giáo viên, chọn mức và buổi, bấm Trình chiếu rồi Thử nhiệm vụ. Cho trẻ dự đoán trước khi bấm Thầy làm mẫu. Ẩn đáp án, cho thử và chuyển sang ứng dụng thật. Dùng trái/phải để chuyển phần hoặc Esc để thoát. Chỉ ghi kết quả tổng hợp ngoài repo theo [phiếu thử trống](PILOT.md).

## Nội dung đã làm

- B03 có Tam và Quay-Sao, bản gốc, bản sao, di chuyển, hoàn tác và câu hỏi khi bị xin ảnh. Creator tạo Anh, Thu và sửa đích sai. Mỗi tệp chỉ có một vị trí nhận trong mô phỏng. Kiểm tra thật bằng cách mở lại cả hai nơi.
- B08 có năm khoản thứ Hai đến thứ Sáu. Dừng B5 làm tổng sai thành 35.000 đ. B7 gây tham chiếu vòng. Dừng B6 cho tổng 45.000 đ, còn thiếu 55.000 đ. Đổi B2 thành 25.000 đ cho tổng 65.000 đ và còn thiếu 35.000 đ. Có hoàn tác, bộ số khác, thao tác với tệp B07 và vùng D2:D4 hoặc D2:D6.
- B11 cho thử tương phản, cỡ chữ, giá từ C3 hoặc D3 và xem thu nhỏ. Bạn đọc thử sau 5 giây. Thực hành lưu PPTX và mở PNG. Phần chữ nhạt trong biển mẫu là tình huống cần sửa. Không chấm thẩm mỹ.
- Mỗi bài có dự đoán, phản hồi, thực hành ngoài web và câu hỏi chuyển sang tình huống mới. Lưu bước từng buổi của hướng dẫn và tùy chọn lộ trình, không ghi câu trả lời hoặc thao tác mô phỏng. Đổi mức trong nhiệm vụ đưa về dự đoán. Phiên máy chung không ghi thay đổi.

## Kiểm thử đã chạy

Playwright Python với Chrome headless 159.0.8154.113, file://, chặn mạng, hồ sơ thử riêng. Các con số sau là số lượt kiểm tra giao diện, không phải số học sinh.

| Bộ thử | Đã quan sát |
|---|---|
| test_web.py, nguồn | 168 danh sách + 168 bản đồ đạt. Xem [source.log](source.log). |
| test_web.py, đường dẫn “Kiểm thử bản 1.3-pilot” | 168 danh sách + 168 bản đồ đạt. Xem [zip.log](zip.log). |
| test_c.py, các bước | 72 ở 390×844 và 72 ở 1366×768. Cả 144 tiêu đề thao tác nằm trong vùng nhìn sau điều hướng, không tràn ngang trang. [steps.log](steps.log) |
| test_c.py, mô phỏng | 3 bài × 2 mức trên ZIP ở 2 khổ và HTML rời ở 390 px, tổng 18 lượt. Đã đi qua nhánh sai, đúng, gợi ý, mẫu, đổi bộ số, chơi lại, đổi tuổi, chuyển bài, hướng dẫn làm trên máy, trình chiếu và máy chung. |
| test_a.py | Tái hiện hai lỗi V1.2 và kiểm tra lại sau sửa. Bước riêng, chuyển trước/sau, tải lại, làm lại giữ dấu, nhập v2, tổng kết máy chiếu độc lập, mũi tên và Esc. |
| test_b.py | Mỗi khổ 390 và 1366 thử cả 5 khu và 12 điểm, kiểm tra tâm nút bấm, focus, Enter, giảm chuyển động, lưu hai chế độ. Đối chiếu vị trí với hình bằng mắt. |
| test_access.py | Vùng nhìn 683×384 CSS với hệ số điểm ảnh 2, lưu bị chặn, đảo, dấu hoa và dữ kiện thay thế. test_web.py còn kiểm tra CSS zoom 200% ở trang đầu và B08. |

Mỗi ma trận dùng 12 bài × 2 mức × 7 khổ 360×800, 390×844, 768×1024, 1366×768, 1920×1080, 375×800 và 1280×800. Tổng 672 lượt ma trận trên hai bản. Các bước riêng chạy bằng hàm chuyển bước. Ma trận dùng nút thật và chế độ toàn bài. Sáu hoạt động V1.2, sổ tiến độ, tải bài theo mức, hai góc người lớn và HTML rời đều qua bộ thử gốc. Không ghi nhận lỗi console trong lượt ma trận cuối. Sau ma trận chỉ thay hướng dẫn BAT-DAU.txt trong gói, kiểm byte 64 tệp khác không đổi, đóng gói lại và chạy lại A trên bản giải nén.

check.py, app.py, font_check.py và release.py đã chạy. 12 buổi, 15 kỹ năng, 96 slide. SHA-256 của 47 học liệu và 15 tệp bổ sung gồm bai.txt, 12 WOFF2 và 2 giấy phép đều khớp trước và sau giải nén. 169 chữ cái mẫu có đủ ở ba cấu hình phông. [Mã băm bản phát hành](../../ban-giao/SHA256-1.3.txt).

## Rà soát ảnh và khắc phục

- [Máy chiếu trước](before-projector.png) và [sau](after-projector.png). Tổng kết B12 bỏ số dấu và danh sách cá nhân. [Máy chiếu B08](projector-1366.png).
- [Danh sách](list-390.png) và [đảo](island2-390.png) trên điện thoại. [Đảo 1366](island2-1366.png). Điều chỉnh hàng nút và vùng ảnh di động, giữ 5 công trình tách biệt.
- [B03 trước](v12-B03-1366.png) và [sau](mission3-1366.png). Sửa hoàn tác xóa nhầm thư mục con. [B08 trước](v12-B08-390.png) và [sau](mission8-390.png). [B11 trước](v12-B11-390.png) và [sau](mission11-390.png).
- Sửa nút mở gợi ý và đáp án có dấu nháy trong thuộc tính HTML. Chuyển khu tải tệp xuống dưới bước để khắc phục 4 trạng thái tiêu đề bị đẩy dưới màn 390. Khôi phục chiều cao logo khi phóng 200%.

## Dung lượng và thời gian mở

| Chỉ số | V1.2 | V1.3-pilot |
|---|---:|---:|
| ZIP | 37.189.796 byte | 40.389.013 byte |
| index.html | 53.024 byte | 80.184 byte |
| HTML rời | 1.774.546 byte | 6.090.185 byte |
| Trung vị mở index.html | 147,9 ms | 146,4 ms |
| Trung vị mở HTML rời | 173,8 ms | 200,2 ms |

[benchmark.log](benchmark.log) lưu các lượt đo. benchmark.py mở luân phiên bốn tệp trên cùng máy, 7 lượt mỗi tệp trong ngữ cảnh mới 1366×768, đo performance.now sau tải trang, phông, giải mã Robot Sao và hai khung vẽ. Không xóa bộ nhớ đệm hệ điều hành, không tính thời gian khởi động Chrome, giải nén hay lần mở đảo. Không suy ra khác biệt tốc độ chắc chắn từ mẫu nhỏ. Ảnh đảo gốc được nhúng vào HTML rời, làm tệp lớn hơn.

## Giới hạn và mốc Git

Chưa thử lớp, máy chiếu phần cứng, Office thực tế, Safari, điện thoại thật hoặc công nghệ hỗ trợ chuyên dụng. Web không đọc hoặc chấm tệp riêng. Giữ danh sách mặc định cho đến khi có số liệu từ lớp. Chưa thực hiện D hoặc KIDS-014–016. Không merge, deploy hay sửa cài đặt GitHub.

[00](https://github.com/tinhyeuhetpin/sao-kid/commit/4781baae213088f4fd556154c77459bf2f0d7341) · [A](https://github.com/tinhyeuhetpin/sao-kid/commit/8a869db8c6cff25fba62cf450ef186ff7f7ba7ee) · [B](https://github.com/tinhyeuhetpin/sao-kid/commit/892b61d5c3703a394afcab497fdaad7a471c418e). Mốc C xem lịch sử Git và COMMITS.txt trong gói QA, được tạo sau khi đối chiếu SHA từ xa.
