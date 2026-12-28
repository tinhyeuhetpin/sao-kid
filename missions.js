// Bộ dữ kiện phục vụ đối chứng. Chỉ ba bài có mô phỏng.
const pilots={
 2:{
  story:'Sao cần cất tranh và thư vào Quay-Sao. Ngày mai, em vẫn phải tìm được bản gốc trong Tam.',
  ask:'Cách nào giữ được tệp ở cả hai nơi?',
  options:['Di chuyển','Sao chép'],correct:1,
  hint:'Hãy nhìn lại Tam sau mỗi lần đặt tệp. Nếu bản gốc biến mất, thử Hoàn tác.',
  demo:'Chọn tranh trong Tam → Sao chép → Quay-Sao. Với Creator, đặt tranh trong Anh và thư trong Thu. Kiểm tra cả hai nơi.',
  office:['Thoát mô phỏng. Nhấn Windows + E, tìm hai tệp luyện trong Tam và tạo Quay-Sao bằng Ctrl + Shift + N.','Chọn từng tệp, nhấn Ctrl + C, mở thư mục đích rồi nhấn Ctrl + V.','Đóng cửa sổ, mở lại Tam và Quay-Sao. Chỉ cho bạn cả bản gốc và bản sao.'],
  reflect:'Nếu ngày mai cần chép một bài nhạc tự thu sang thư mục khác, em kiểm tra thế nào để chắc bản gốc còn đó?'
 },
 7:{
  story:'Sao cộng tiền từ thứ Hai đến thứ Sáu. Ô B7 đang báo tổng 35.000 đ với công thức =SUM(B2:B5).',
  ask:'Theo em, tổng này đã đủ cả năm ngày chưa?',
  options:['Đã đủ','Còn thiếu một ngày'],correct:1,
  hint:'Tìm thứ Sáu trong cột A rồi dò sang cột B cùng hàng.',
  demo:'Dò từ B2 đến B6. B7 =SUM(B2:B6) được 45.000 đ. B8 là 100.000 đ. B9 =B8-B7 còn thiếu 55.000 đ.',
  office:['Mở lại Bang-gia.xlsx của B07 trong Excel. Chọn trang Heo và kiểm tra B2 đến B6 với năm khoản đã cho.','Tại B7, nhập SUM đủ năm ngày. Nhập 100000 vào B8. Tính phần còn thiếu ở B9 bằng mục tiêu trừ tổng đã có.','Đổi B2 thành 25000. Đọc tổng và số còn thiếu rồi nhấn Ctrl + Z.','Về Quay, tính tổng tiền bán hàng. Lưu, đóng và mở lại để kiểm tra cả hai trang.'],
  reflect:'Tuần sau có thêm khoản thứ Bảy ở B7 và ô tổng chuyển xuống B8. Em sửa vùng SUM thế nào để không cộng cả ô tổng?'
 },
 10:{
  story:'Bạn đứng ở cuối lớp chỉ có 5 giây để xem áp phích. Quầy bán Sữa theo từng hộp nhưng biển lại ghi tiền của cả đơn.',
  ask:'Em sẽ lấy giá một hộp từ đâu?',
  options:['C3 · Đơn giá','D3 · Thành tiền'],correct:0,
  hint:'Đọc tên cột trong trang Quay. Đơn giá cho biết một hộp giá bao nhiêu. Dùng chữ đậm trên nền sáng và thử nhìn từ xa.',
  demo:'Ở Quay, C3 là 10.000 đ cho mỗi hộp. D3 là tiền của hai hộp. Tăng cỡ chữ, chọn màu dễ phân biệt rồi hỏi bạn đọc được gì.',
  office:['Mở Ap-phich.pptx trong PowerPoint. Dùng một trang, ghi Sữa và đơn giá từ C3 của trang Quay.','Chèn tranh em vẽ, để thoáng quanh giá. Cho bạn xem 5 giây rồi sửa một chi tiết.','Lưu PPTX, xuất PNG chỉ trang hiện tại. Đóng rồi mở Ap-phich.png để kiểm tra giá, hình và thông tin riêng.'],
  reflect:'Nếu khách mua bốn hộp thay vì hai, em có sửa giá trên áp phích không? Hãy giải thích cho bạn.'
 }
}
const phases=['Dự đoán','Thử trên web','Làm trên máy','Giải thích']
const weekday=['Hai','Ba','Tư','Năm','Sáu']
const initialMoney=[5000,10000,5000,15000,10000]
const taskIndex=sites.map((name,i)=>({name,pilot:pilots[i]}))
