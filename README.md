# Sao Kids • Em làm chủ máy tính

Thầy Lương Mai Sao · 28/12/2026 · Tin học văn phòng cho trẻ 8–12 tuổi

Bản 1.0 đã đóng gói để thử lớp. Mở hoc-lieu/BAT-DAU.txt. Xem báo cáo trong hoc-lieu. Chưa có kết quả dạy thử hoặc bản đẩy lên GitHub.

Không đưa thông tin học sinh, ảnh thật, điểm cá nhân hoặc tài khoản vào Git. Chỉ dùng học liệu mẫu và dữ liệu giả lập.

[KIDS-002 · Khung tham chiếu](KIDS-002.md) · [Nhật ký](NHAT-KY.md)

Chạy `python3 check.py` để kiểm tra cấu trúc và phép tính mẫu. Mỗi thay đổi ghi ngày, mã nhiệm vụ, nội dung, kết quả kiểm tra và quyết định vào nhật ký.

## Tái tạo
Cần Python với python-pptx, python-docx, weasyprint, xlsxwriter và playwright, phông Noto Sans, LibreOffice và Poppler. Chạy python build.py, python app.py, python report.py. Dùng LibreOffice xuất Mau/Lich.docx thành PDF, Mau/Ap-phich.pptx thành PDF tạm rồi pdftoppm -scale-to 1600 -png -singlefile để tạo Ap-phich.png. Chạy python test_web.py với đường dẫn Chromium làm đối số. Bản có sẵn dùng trực tiếp, không cần môi trường phát triển.
Sau khi dựng lại bản gốc, chạy python family.py với đường dẫn Chromium làm đối số để tạo hai bộ phụ huynh 1.1.
