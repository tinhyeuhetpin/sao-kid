const paths={
 mouse:'M5 9a7 7 0 0 1 14 0v6a7 7 0 0 1-14 0zM12 6v4',
 keys:'M2 5h20v14H2zM6 9h.1M10 9h.1M14 9h.1M18 9h.1M6 12h.1M10 12h.1M14 12h.1M18 12h.1M8 15h8',
 folder:'M2 5h8l2 3h10v12H2zM2 11h20',
 doc:'M5 2h9l5 5v15H5zM14 2v6h5M9 12h6M9 16h5',
 table:'M3 4h18v16H3zM3 9h18M3 14h18M10 9v11',
 chart:'M3 3v18h18M8 16v-5M13 16V5M18 16V9',
 slide:'M2 4h20M4 4v12h16V4M12 16v5M9 21h6M10 7l5 3-5 3z',
 mic:'M9 5a3 3 0 0 1 6 0v6a3 3 0 0 1-6 0zM5 10v1a7 7 0 0 0 14 0v-1M12 18v4M9 22h6',
 map:'M2 6l7-3 6 3 7-3v15l-7 3-6-3-7 3zM9 3v15M15 6v15',
 game:'M8 6h8q4 0 5 6l1 6q-1 4-6-2H8q-5 6-6 2l1-6q1-6 5-6zM6 11h4M8 9v4M15 12h.1M18 10h.1',
 user:'M3 9l9-5 9 5-9 5zM6 11v6q6 4 12 0v-6M21 9v7',
 heart:'M12 21 4 13C-3 5 7 0 12 7 17 0 27 5 20 13Z',
 next:'M4 12h16M13 5l7 7-7 7',back:'M20 12H4m7-7-7 7 7 7',
 check:'M4 12l5 5L20 6',download:'M12 3v12m-5-5 5 5 5-5M4 16v5h16v-5',
 star:'M12 2l3 7 7 1-5 5 1 7-6-4-6 4 1-7-5-5 7-1z'}
const icon=k=>k?`<svg class="icon" aria-hidden="true" viewBox="0 0 24 24"><path d="${paths[k]}" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/></svg>`:''
const symbols='mouse keys folder doc doc table table table chart slide slide mic'.split(' ')
const products=['Biển hiệu cho quầy bánh','Lá thư tiếng Việt','Thư mục của em','Lời giới thiệu quầy','Thiệp mời hội chợ','Lịch trực Word và PDF','Bảng giá tự tính','Bảng tiết kiệm','Biểu đồ phiếu bầu','Bài trình chiếu','Áp phích PNG','Bộ bốn sản phẩm']
const checks=[
 ['Em thấy công cụ hình bầu dục được chọn.','Màu nằm gọn trong đường viền.','Mở lại tranh, em thấy ít nhất hai vùng màu.'],
 ['Bộ gõ hiện chữ V.','Có dấu sắc ở é, á và dấu ngã ở ẽ.','Mở lại thư vẫn còn đủ dấu.'],
 ['Có thư mục mới tên Quay-Sao.','Bản gốc vẫn ở chỗ cũ.','Em mở lại được cả tranh và thư.'],
 ['Tên quầy ở một dòng riêng.','Chỉ tiêu đề đậm và ở giữa.','Em mở lại và sửa được lời giới thiệu.'],
 ['Giờ và nơi hẹn ở dòng thứ hai.','Em nhìn thấy đúng tranh đã vẽ.','Bạn đọc được giờ và tên quầy trong 5 giây.'],
 ['Hàng đầu dành cho tên cột.','Ca nào cũng có việc.','Mở PDF và tìm ca dọn, chữ không bị cắt.'],
 ['Dòng đầu có đủ bốn tên cột.','D2 hiện 15.000.','Bấm ô cuối cột tiền của món, số dòng trong công thức khớp với dòng em chọn.'],
 ['Có đủ năm khoản, ô cuối là B6.','B7 hiện 45.000 và B9 hiện 55.000.','Sau hoàn tác, B2 lại là 5.000.'],
 ['Mỗi món đi với một số phiếu.','Mỗi món có một cột và tên ở dưới.','Cột cao nhất khớp số lớn nhất trong bảng.'],
 ['Có hình thu nhỏ của trang mới.','Giá trên trang ba trùng đơn giá ở cột C.','Em chuyển trang và thoát được.'],
 ['Nhìn từ xa vẫn rõ giá.','Hình không che chữ hoặc bị méo.','Ảnh mở được và không có thông tin riêng.'],
 ['Em mở được cả bốn tệp.','Tổng tăng 10.000 đồng rồi trở về như cũ.','Em giải thích được vì sao đơn giá không đổi.']]
const goods=['Bánh','Sữa','Táo','Nước','Kẹo'], votes=[8,12,5,7,10]
const files4=['Gioi-thieu.docx','Bang-gia.xlsx','Ke-chuyen.pptx','Ap-phich.png']
function table(rows){
 return '<table>'+rows.map((r,i)=>'<tr>'+r.map(x=>i?`<td>${x}</td>`:`<th>${x}</th>`).join('')+'</tr>').join('')+'</table>'
}
function picture(){
 return `<svg class="paint" viewBox="0 0 250 180" role="img" aria-label="Bánh tròn tô vàng trong viền kín trên đĩa xanh">
 <ellipse cx="121" cy="158" rx="100" ry="10" fill="#c2ddfa"/>
 <g transform="rotate(-8 115 90)" stroke-linejoin="round">
 <rect x="24" y="22" width="181" height="134" rx="14" fill="white" stroke="#598de7" stroke-width="5"/>
 <path d="M26 47h177" stroke="#598de7" stroke-width="4"/>
 <circle cx="40" cy="35" r="5" fill="#ff8076"/><circle cx="55" cy="35" r="5" fill="#ffca32"/><circle cx="70" cy="35" r="5" fill="#28c59d"/>
 <circle cx="112" cy="101" r="47" fill="#95e4f4" stroke="#268ad6" stroke-width="3"/>
 <circle cx="112" cy="101" r="36" fill="#ffcb63" stroke="#ae6027" stroke-width="4"/>
 ${[[92,87],[118,80],[101,115],[130,110],[116,125],[109,98],[135,94]].map(([x,y])=>`<circle cx="${x}" cy="${y}" r="5" fill="#834128"/>`).join('')}</g>
 <g transform="rotate(32 193 90)" stroke="#194786" stroke-width="3"><rect x="181" y="18" width="24" height="97" rx="10" fill="#ffbe26"/><path fill="#d4ebff" d="M181 99h24v19h-24z"/><path fill="#1671ec" d="M181 118h24q11 29-20 41 6-10-4-20-5-9 0-21Z"/></g>
 <path fill="#ffb614" d="M20 74l5 12 12 5-12 5-5 12-5-12-12-5 12-5zM224 113l4 10 10 4-10 4-4 10-4-10-10-4 10-4z"/></svg>`
}
const stepHints={
 6:['Dòng 1 là tên trường. Bánh ở dòng 2.','Bấm D2, gõ dấu bằng rồi chọn B2, gõ * và chọn C2.','Nhìn số dòng sau chữ B và C khi kéo xuống.'],
 7:['Bắt đầu ở B2. Đếm một ô cho mỗi ngày từ Hai tới Sáu.','Kiểm tra ngày cuối trong vùng SUM. Tiền còn thiếu bằng mục tiêu trừ tổng đã có.','Hoàn tác bằng Ctrl+Z trước khi trở về trang Quay để cộng tiền bán hàng.']
}
function sheetExample(s,n){
 const rows=[['Món','Số lượng','Đơn giá','Thành tiền'],...goods.slice(0,n).map((x,j)=>[x,[3,2,1,2,4][j],[5000,10000,4000,6000,3000][j],[15000,20000,4000,12000,12000][j]])]
 return '<table class="excel"><tr><th></th><th>A</th><th>B</th><th>C</th><th>D</th></tr>'+rows.map((r,y)=>'<tr><th>'+(y+1)+'</th>'+r.map((v,x)=>`<td class="${[y===0,y===1&&x>0,x===3&&y>0][s]?'selected':''}">${v}</td>`).join('')+'</tr>').join('')+'</table><code>'+['A1:D1 · Tên cột','D2 =B2*C2',`D2 → D${n+1}`][s]+'</code>'
}
function example(i,s){
 const g=state.age,n=g?5:3
 switch(i){
 case 0:return picture()+['Hình dạng → Bầu dục','Giữ Shift khi kéo để được hình tròn.','Tam → Bien-hieu.png'][s]
 case 1:return ['V · Telex','Bes vex cas → <b>Bé vẽ cá</b>','Tam → Thu.txt · UTF-8'][s]
 case 2:return `${icon('folder')} Quay-Sao<br>├ ${g?'Anh → ':''}Bien-hieu.png<br>└ ${g?'Thu → ':''}Thu.txt`
 case 3:return '<div class="paper"><center><b>Quầy Bánh Sao</b></center>Quầy em có bánh giòn. Em thích mùi bơ thơm.</div>'
 case 4:return '<div class="invite">Mời bạn ghé Quầy Bánh Sao<br>'+picture()+'<b>9 giờ • Sân Mây</b></div>'
 case 5:return table([['Ca','Việc','Bạn'],['1','Mở quầy','Mây'],['2','Bán hàng','Sóc'],...(g?[['3','Kiểm hàng','Na']]:[]),[g?4:3,'Dọn','Bắp']].map(r=>r.slice(0,g?3:2)))
 case 6:return sheetExample(s,n)
 case 7:return table([['Ô','Khoản','Số tiền (đ)'],...['Hai','Ba','Tư','Năm','Sáu','Tổng đã có','Mục tiêu','Còn thiếu'].slice(0,s?8:5).map((x,j)=>['B'+(j+2),x,[s===2?'25.000':'5.000','10.000','5.000','15.000','10.000',s===2?'65.000':'45.000','100.000',s===2?'35.000':'55.000'][j]])])+ (s===2?`Trước khi đổi, tổng 45.000 đ, thiếu 55.000 đ. Hoàn tác rồi về Quay.<br><code>Quay · =SUM(D2:D${n+1})</code>`:'')
 case 8:return table([['Món','Số phiếu'],...goods.slice(0,n).map((x,j)=>[x,votes[j]])])+'Món được yêu thích<div class="chart">'+goods.slice(0,n).map((x,j)=>`<div><b style="height:${votes[j]*7}px">${votes[j]}</b>${x}</div>`).join('')+'</div>'
 case 9:return ['Quầy Bánh Sao','🥛 Sữa','10.000 đ / hộp','Biểu đồ phiếu bầu','Mời bạn ghé quầy!'].slice(0,n).map((x,j)=>`<div class="slide">${j+1} · ${x}</div>`).join('')
 case 10:return '<div class="invite"><b>QUẦY BÁNH SAO</b><br>🥛 Sữa<h2>10.000 đ / hộp</h2></div>'
 case 11:return files4.map(x=>'<div>'+icon('doc')+' '+x+'</div>').join('')+(s===1?'3 × 10.000 = 30.000 đ':'')
 }
}
