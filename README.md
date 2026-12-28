# Sao Kids • Em làm chủ máy tính

Thầy Lương Mai Sao · V1.3-pilot · 28/12/2026

## Thử tại lớp · WEB-002C

[Tải ZIP đầy đủ](ban-giao/Sao-Kids-Web-1.3-pilot.zip) · [HTML rời](ban-giao/Sao-Kids-Web-1.3-pilot.html) · [QA và giới hạn](docs/WEB-002/C.md) · [Phiếu thử trống](docs/WEB-002/PILOT.md)

**Xem lộ trình** mở danh sách khi chưa có tùy chọn. Chọn **Khám phá đảo** để thử bản đồ. Trong B03, B08 hoặc B11, chọn **Thử nhiệm vụ**. Dùng **Hướng dẫn V1.2** để đối chứng. Mở cùng bài ở góc Giáo viên để làm mẫu và ẩn đáp án. Chỉ nhập số đếm tổng hợp trên phiếu ngoài Git. Chưa thực hiện WEB-002D.

![Đảo Hội Chợ](docs/WEB-002/island2-1366.png)

## Tệp bàn giao V1.2 lưu trữ

- [Bản offline đầy đủ](ban-giao/Sao-Kids-Web-1.2.zip) · [HTML rời](ban-giao/Sao-Kids-Web-1.2.html)
- [Mã nguồn V1.2](ban-giao/Sao-Kids-Web-1.2-source.zip) · [Hồ sơ QA](ban-giao/Sao-Kids-Web-1.2-QA.zip)
- [Ảnh so sánh điện thoại](Anh/390-truoc-sau.png) · [Ảnh so sánh máy tính](Anh/1366-truoc-sau.png) · [Toàn bộ ảnh](Anh/)
- [Gói tiếp nhận V1.1](ban-giao/Sao-Kids-Codex.zip) · [SHA-256 các bản bàn giao](ban-giao/SHA256SUMS.txt)

Trên GitHub, mở tệp cần lấy rồi chọn **Download raw file** để tải đúng bản gốc.

## Cách sử dụng

Giải nén Sao-Kids-Web-1.3-pilot.zip vào thư mục riêng. Mở index.html bằng Chrome. Không tách index.html khỏi downloads.js, Dao-Hoi-Cho.png, Robot-Sao.png, fonts, Tap, Mau và các học liệu còn lại. Không cần mạng hoặc máy chủ. Xem BAT-DAU.txt để chuẩn bị lớp.

- Học sinh chọn mức Explorer hoặc Creator rồi bắt đầu. Xem lộ trình để chọn buổi bất kỳ. Dùng trình duyệt và đường dẫn cũ khi muốn học tiếp. Trình duyệt có thể tách bộ nhớ giữa các tệp file:// nên khi chuyển thư mục hoặc máy có thể không thấy tiến độ trước.
- Trên máy chung chọn phiên không lưu trước khi thay đổi mức hay bắt đầu. Tải lại để rời phiên. Chỉ lưu chế độ lộ trình, mức, buổi, bước từng bài, trạng thái đã bắt đầu và dấu tự chọn ở saokids2. Nếu chưa có dữ liệu mới, web nhập mảng saokids1 hợp lệ một lần. Không ghi tên hoặc nội dung trẻ gõ.
- Góc giáo viên có tài liệu, mẫu và trình chiếu. Dùng phím trái, phải để chuyển bước, Esc để thoát. Hai bộ gia đình nằm ở góc phụ huynh. Đây là các lối vào giao diện, mọi người có thể xem toàn bộ gói.
- Bản Sao-Kids-Web-1.3-pilot.html rời nhúng robot, phông và giấy phép. Dùng để học, xem ví dụ và luyện tập. Không kèm tài liệu tải về. Bài thực hành bên ngoài web cần các ứng dụng trong hướng dẫn lớp.
- Trẻ tự kiểm tra sản phẩm. Giáo viên quan sát riêng theo [KIDS-002](KIDS-002.md). Không đưa hồ sơ, ảnh hoặc điểm thật của trẻ vào Git.

## Dựng lại trên máy phát triển

Giữ mã nguồn trong thư mục riêng có quyền ghi ở thư mục cha. Chạy trong thư mục chứa app.py với Python 3.13. Hai lệnh đầu chỉ cần thư viện chuẩn. Các lệnh còn lại dùng Playwright, Chrome, Pillow và FontTools.

```powershell
python check.py
python app.py
python -m pip install playwright pillow "fonttools[woff]"
$chrome = 'C:\Program Files\Google\Chrome\Application\chrome.exe'
python font_check.py
python test_web.py $chrome
python release.py
python test_web.py $chrome '../Kiểm thử bản 1.3-pilot'
python test_a.py $chrome
python test_b.py $chrome
python test_c.py $chrome
python test_access.py $chrome
python benchmark.py $chrome
python shots.py $chrome
python sheet.py
```

app.py đọc bai.txt, web.html, web.css, fonts.css và các mô-đun JS, CSS của đảo và nhiệm vụ, sinh hoc-lieu/index.html, downloads.js và HTML rời ở thư mục cha. downloads.js chứa bản đóng gói các tệp có thể bị trình duyệt mở ngay trong tab. release.py đối chiếu truoc.sha256 và đếm slide trước khi tạo ZIP rồi giải nén kiểm tra. Ảnh lộ trình và nhiệm vụ ở docs/WEB-002. shots.py và sheet.py tạo bộ ảnh chung ở ../Anh. Phông Baloo 2 và Be Vietnam Pro lấy từ Fontsource, giấy phép OFL trong hoc-lieu/fonts. Giữ nguyên các tập lệnh tạo tài liệu lịch sử, không chạy build.py hoặc family.py khi dựng web.

Xem [Nhật ký](NHAT-KY.md) và [Báo cáo QA](QA.md).
