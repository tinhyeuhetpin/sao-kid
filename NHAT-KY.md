# Nhật ký Sao Kids

## 28/12/2026 • KIDS-001 • Đã duyệt
Ghi nhận quyết định của thầy Lương Mai Sao. Lưu tóm tắt phạm vi tại README. Kho độc lập với AI Công Vụ.

## 28/12/2026 • KIDS-002 • Chờ duyệt
Chuẩn hóa hai mức nhiệm vụ, 12 buổi và 15 kỹ năng. Sửa ví dụ B08, thời lượng, khối lượng B12 và giới hạn công cụ. Đề xuất quy đổi điểm và tiêu chí hoàn thành. Kiểm tra cấu trúc, liên kết mốc, thời gian, trọng số và số học mẫu đạt. Chưa kiểm chứng bằng lớp thực tế. GitHub cần đăng nhập để tạo kho riêng sao-kids. Chưa chuyển KIDS-003.
## KIDS-003 · 28/12/2026
Thầy cho phép hoàn thiện toàn bộ. Giữ khung KIDS-002, tạo Robot Sao, quy định màu và kiểu chữ.
## KIDS-004 · B01
Tạo giáo án, phiếu thực hành và 8 slide mẫu.
## KIDS-005 · Chưa dạy thử
Đã xem phiếu B01, xác nhận 8 trang trình chiếu. Soạn phiếu quan sát riêng. Tiếp tục biên soạn theo chỉ đạo toàn khóa.

## KIDS-006 · 28/12/2026
Kỹ năng máy tính, gõ tiếng Việt và quản lý tệp

## KIDS-007 · 28/12/2026
Word, thiệp và lịch trực

## KIDS-008 · 28/12/2026
Excel, tiết kiệm và biểu đồ phân hóa 3 hoặc 5 món

## KIDS-009 · 28/12/2026
Trình chiếu và áp phích hội chợ

## KIDS-010 · 28/12/2026
Dự án tổng kết, phiếu đánh giá và hồ sơ gia đình
## KIDS-011 · 28/12/2026
Website cục bộ, hai nhóm tuổi, tiến độ, sáu hoạt động. Kiểm tra Chromium 375 và 1280 px.
## KIDS-012 · 28/12/2026
Đóng gói 1.0 để dạy thử. 48 lượt kiểm tra web, 6 hoạt động, 5 ca đánh giá, 2 bảng giá, 96 slide bài dạy. Xem báo cáo cho giới hạn. Chưa có UAT lớp hoặc đồng bộ GitHub.
## KIDS-013 • 28/12/2026
Bản 1.1 bổ sung hai bộ gia đình, sửa tải lại bảng trống B08–09. Đã kiểm tra web, bố cục và gói. Chưa thử lớp.

## 28/12/2026 • SAO-KIDS-WEB-001 • V1.2-web

- Nhận ZIP, đọc bàn giao, lưu mốc e4bf1ec, chụp giao diện và tạo danh sách băm trước khi sửa. Dựng nhánh feature/sao-kids-web-001.
- 3c0477f · Tái hiện ba lỗi và xây dựng cơ chế lưu phiên bản 2, nhập dữ liệu cũ, học tạm và điều hướng có điểm kết thúc.
- e910552 · Tách nguồn, ghép qua vị trí chèn rõ ràng, giữ bai.txt, thêm hai phông OFL, lộ trình năm chặng, học từng bước, ví dụ, sáu hoạt động, trình chiếu và hai bộ gia đình. Sửa lỗi bố cục góc phụ huynh và hành vi tải PDF cục bộ sau tự kiểm.
- 10f3650 · Tự động hóa kiểm thử, chụp ảnh và đóng gói. Hai lượt cuối đạt 168 tổ hợp mỗi lượt. Bản giải nén trong đường dẫn có dấu và khoảng trắng giữ đủ 96 slide và khớp 47 mã băm. Xem QA.md để biết phạm vi và giới hạn.
- Chỉ thay phần web và hướng dẫn liên quan. Không tái tạo tài liệu gia đình, chưa thử lớp, chưa làm KIDS-014, KIDS-015, KIDS-016. Không merge, push hoặc triển khai công khai.

## 28/12/2026 · WEB-002/00 · Hồ sơ nghiên cứu

Kế thừa JOURNAL.md từ nhóm đánh giá tại 7b1e1fe. Báo cáo ghi 168 tổ hợp và khảo sát 144 trạng thái, mất bước khi đổi bài và lộ tiến độ thử khi chiếu. Lần đẩy trước của nhóm nghiên cứu bị từ chối. Chưa có bằng chứng lớp thật.

Lần này đã kiểm tra origin, main trùng SHA nghiên cứu, cây làm việc sạch, không có AGENTS.md. Nạp nguyên nội dung docs/WEB-002 từ ZIP vào nhánh docs/sao-kids-web-002-review, đối chiếu từng blob. Không thay mã ứng dụng. Mốc xác nhận từ xa ghi trong mục tiếp theo sau khi kiểm SHA.

## 28/12/2026 · WEB-002A · Nhớ bước từng buổi và tách tổng kết máy chiếu

Đã xác minh 00 trên docs/sao-kids-web-002-review tại 4781baae213088f4fd556154c77459bf2f0d7341. Trước sửa, test_a.py tái hiện B08 về bước 1 và tổng kết hiện 2/12. Sau sửa, cùng thao tác về đúng bước 2, tổng kết riêng, phím mũi tên và Esc hoạt động, bản lưu không đổi. Đã thử thêm chuyển trước/sau, tải lại, làm lại giữ dấu và nhập phiên bản 2. Sửa tọa độ B07, ví dụ và gợi ý B08. Đóng gói thử khớp 47 tệp, 96 slide. Ảnh before/after trong docs/WEB-002. Đây là thử nghiệm Chromium offline, chưa có lớp thật.

## 28/12/2026 · WEB-002B · Đảo Hội Chợ và danh sách song song

SHA A từ xa đã khớp 8a869db8c6cff25fba62cf450ef186ff7f7ba7ee. Dùng nguyên ảnh được giao, nút HTML theo tỷ lệ, năm vùng cắt bằng CSS và 12 SVG. Danh sách mặc định, có thể đổi và lưu lựa chọn. test_b.py đạt 5 khu và 12 bài ở từng khổ 390×844 và 1366×768, phím Enter, focus, giảm chuyển động và tải lại hai chế độ. Đã xem ảnh và chia lại hàng nút trên màn hẹp, thu gọn cảnh di động. Chưa đo tốc độ tìm bài của học sinh.

## 28/12/2026 · WEB-002C · Ba nhiệm vụ dạy thử

SHA B từ xa đã khớp 892b61d5c3703a394afcab497fdaad7a471c418e. Tách dữ kiện, thêm Kho hạt giống, Nhà heo đất, Xưởng áp phích và chức năng thầy làm mẫu. Giữ hướng dẫn cũ, mặc định danh sách. Đã tự xem ảnh và sửa thao tác hoàn tác, gợi ý, tiêu đề trên điện thoại và logo khi phóng lớn. Đã chạy 336 lượt ma trận ở mỗi bản nguồn và giải nén, 144 trạng thái bước, các luồng nhiệm vụ và đối chiếu 47 + 15 tệp. Xem docs/WEB-002/C.md. Dừng trước D để thầy dùng phiếu trống trong PILOT.md. Không có kết quả học sinh thật. Xem commit của mục này trong Git và COMMITS.txt đi kèm QA.
