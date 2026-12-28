from pathlib import Path as P
import base64,sys
from playwright.sync_api import sync_playwright
root=P('hoc-lieu')
img='<img alt="Robot Sao" src="data:image/png;base64,'+base64.b64encode((root/'Robot-Sao.png').read_bytes()).decode()+'">'
css="""*{box-sizing:border-box}body{background:#edf3f9;color:#143354;margin:0;font:12pt/1.5 "Noto Sans",Arial}article{width:210mm;height:296mm;margin:6mm auto;background:white;break-after:page;padding:15mm 16mm;position:relative;--c:#006c60;--bg:#e1f6ef}.fee{--c:#144db6;--bg:#e8f1ff}article:last-child{break-after:auto}header,footer{display:flex;justify-content:space-between;color:var(--c);font:bold 10pt Arial;letter-spacing:.6px}header{padding-bottom:4mm;border-bottom:2px solid}footer{position:absolute;bottom:10mm;left:16mm;right:16mm;padding-top:3mm;border-top:1px solid #abbdce;color:#506981;font-size:9pt}h1{font-size:25pt;line-height:1.2;margin:8mm 0 5mm;letter-spacing:-.7px}h2,b{color:var(--c)}h2{font-size:14pt;margin:5mm 0 1mm}p{margin:2mm 0}aside{background:var(--bg);padding:4mm 5mm;margin:5mm 0;border-radius:3mm}.g{background:#fff2cd}img{width:42mm;float:right;margin:3mm 0 1mm 5mm}table{border-collapse:collapse;width:100%;font-size:11pt;margin:4mm 0}td,th{vertical-align:top;text-align:left;padding:3mm 2mm;border-bottom:1px solid #cbdeed}th{background:var(--c);color:white}td:first-child{font-weight:bold;min-width:28mm}tr:nth-child(odd) td{background:#f3f8fb}.line{min-height:9mm;border-bottom:1px dotted #698ba5}small{font-size:10pt}section{display:flex;gap:5mm;margin:6mm 0}section div{flex:1;border-top:3px solid #ffbc26;padding:2mm 0}section b{display:block;font-size:17pt}nav{text-align:center;padding:12px}button{background:#163664;color:white;border:none;padding:12px;border-radius:8px;font-size:16px}@page{size:A4;margin:0}@media print{article{margin:0}body{background:white}nav{display:none}*{print-color-adjust:exact}}@media screen and (max-width:800px){article{width:100%;height:auto;padding:18px}footer{position:static;margin-top:24px}img{width:26%}h1{font-size:21pt}td,th{font-size:13px;padding:5px}td:first-child{min-width:0}section{flex-wrap:wrap}section b{font-size:14pt}}"""
pl=sync_playwright().start();browser=pl.chromium.launch(executable_path=sys.argv[1],args=['--no-sandbox']);w=browser.new_page()
pages=[]
def page(title,s):
 h=(img if not pages else '')+'<h1>'+title+'</h1>'
 for l in s.strip().splitlines():
  if l.startswith('|'):
   if not h.endswith('</tr>'):h+='<table>';t='th'
   else:t='td'
   h+='<tr>'+''.join(f'<{t}>'+v+f'</{t}>' if v!='_' else '<td contenteditable=true>…</td>' for v in l[1:].split('|'))+'</tr>';continue
  if h.endswith('</tr>'):h+='</table>'
  a=l[1:]
  h+=dict({'#':f'<h2>{a}</h2>','+':f'<aside>{a}</aside>','!':f'<aside class=g>{a}</aside>','?':f'<p><b>{a}</b></p><div contenteditable=true class=line></div>','~':f'<small>{a}</small>'}).get(l[0],f'<p>{l}</p>')
 pages.append(h)
def save(name,title,c=''):
 html=f'<html lang=vi><meta charset=utf-8><meta name=viewport content="width=device-width, initial-scale=1"><title>{title}</title><style>{css}</style><nav><button onclick="print()">In hoặc lưu PDF</button>　'+('Điền dòng chấm rồi in ngay. Trang không tự lưu.' if not c else '')+'</nav>'
 for j,h in enumerate(pages,1):
  html+=f'<article class="{c}"><header><span>SAO KIDS　 /　 {title}</span><span>0{j}　/　0{len(pages)}</span></header><main>{h}</main><footer><span>Em làm chủ máy tính　 •　 Thầy Lương Mai Sao</span><span>8–12 tuổi　 /　 12 buổi</span></footer></article>'
 f=root/(name+'.html');f.write_text(html+'</html>');w.goto(f.resolve().as_uri());w.emulate_media(media='print');w.evaluate('document.fonts.ready')
 print(name,w.evaluate("Array.from(document.querySelectorAll('article')).map(a=>Math.round(a.lastChild.getBoundingClientRect().top-a.querySelector('main').getBoundingClientRect().bottom))"))
 w.pdf(path=str(root/(name+'.pdf')),prefer_css_page_size=True,print_background=True);pages.clear()
page('Hôm nay con tự làm<br>được việc gì?',"""Chào ba mẹ,
Có thể hôm đầu con chỉ vẽ được một chiếc bánh hơi méo. Điều tôi muốn biết là ngày mai con có tìm lại được bức tranh ấy để vẽ tiếp không.
Trong 12 buổi, con sẽ mở một gian hàng tưởng tượng. Tranh con vẽ có thể xuất hiện trên thiệp mời. Bảng giá con lập sẽ giúp con trả lời khi khách muốn mua thêm một món.
+<b>Thử cùng con trong 5 phút</b><p>“Con mở cho ba mẹ xem bài hôm trước được không?”</p>Đợi con thử. Nếu con dừng lại, hỏi “Lần trước con cất bài ở đâu nhỉ?”. Để con tự cầm chuột và chọn cách tìm.
#Khi nào dùng bộ này?
<b>Trước buổi đầu</b>　Ghi ở trang 2 một điều con đã biết và một điều con muốn học.
<b>Sau mỗi buổi</b>　Chọn một câu ở trang 3 hoặc 4. Nếu con mệt, để dành đến hôm khác.
<b>Sau buổi 6 và 12</b>　Cùng thầy đọc hai phiếu ở trang 5 và 6. Xem con đã bớt cần nhắc ở việc nào.
#Nếu nhà mình chưa có máy tính
Con vẫn có thể vẽ thiệp trên giấy, tính thử giá hàng hoặc tập nói. Đến lớp, thầy sẽ quan sát con thao tác trên máy.
<b>Thầy Lương Mai Sao</b>""")
page('Trước buổi học đầu tiên',"""Ba mẹ điền phần đầu. Thầy ghi phần quan sát khi con thử trên máy. Chỉ cần biệt danh hoặc mã học viên.
?Mã học viên và ngày bắt đầu
?Con thích làm gì trên máy tính?
?Khi con gặp khó, cách hỗ trợ nào thường có ích?
#Thầy quan sát ở buổi 1 và thử lại ở buổi 3
Ghi <b>T</b> nếu con tự làm, <b>G</b> nếu cần gợi ý, <b>C</b> nếu chưa làm được. Để trống khi chưa quan sát.
|Cùng một việc, đổi ví dụ|Buổi 1|Buổi 3
|Chọn hình rồi kéo đến đúng chỗ|_|_
|Mở ứng dụng và đóng cửa sổ|_|_
|Gõ một câu tiếng Việt có dấu|_|_
|Tạo thư mục để cất bài|_|_
|Lưu, đóng rồi tìm lại tệp|_|_
!<b>Quy ước an toàn</b><p>Chỉ dùng dữ liệu giả định. Không cần tài khoản cá nhân của trẻ. Nếu có người xin ảnh, địa chỉ hay mật khẩu, con dừng lại và báo người lớn tin cậy.</p>
~Giữ phiếu trong gia đình và trao đổi riêng với thầy. Tránh đăng phiếu có thông tin của con vào nhóm chung.""")
page('Từ bức vẽ đến tấm thiệp',"""Mỗi lần chỉ chọn một câu hỏi. Cột cuối dành cho ba mẹ đọc sau khi con thử.
|Buổi|Ba mẹ hỏi|Điều có thể quan sát
|01 • Tranh|Con thử tô chiếc bánh bằng màu khác nhé?|Con chọn đúng vùng. Nếu màu tràn, con biết quay lại.
|02 • Gõ chữ|“Be ve ca” có thể thêm dấu thế nào?|Con gõ “Bé vẽ cá” và tự sửa một chữ.
|03 • Tìm tệp|Con tìm lại tranh khi đã đóng cửa sổ được không?|Con mở đúng thư mục và tìm được tranh.
|04 • Viết|Nếu chỉ nghe câu đầu, ba mẹ có biết quầy bán gì không?|Con đọc lại và sửa một câu cho rõ hơn.
|05 • Thiệp|Cho ba mẹ nhìn 5 giây rồi cất thiệp đi nhé.|Ba mẹ nhắc lại được tên quầy và giờ mở cửa.
|06 • Lịch|Nếu đổi giờ dọn quầy, con sửa ở đâu?|Con tìm đúng ô, sửa bản Word rồi xuất lại PDF cùng thầy nếu cần.
+<b>Thử trên giấy</b>　Vẽ bảng hai cột “Giờ” và “Việc”. Nhờ con tìm ca dọn quầy, sau đó đổi giờ.
?Một câu con nói khiến ba mẹ bất ngờ
?Một việc con muốn thử lại""")
page('Từ bảng giá đến hội chợ',"""Nếu quầy của con bán món khác, hãy đổi ví dụ bên dưới cho đúng với bảng giá của con.
|Buổi|Ba mẹ hỏi|Điều có thể quan sát
|07 • Bảng giá|Ba chiếc bánh giá 5.000 đồng mỗi chiếc. Đưa 20.000 đồng thì còn bao nhiêu?|Con phân biệt 15.000 đồng tiền hàng và 5.000 đồng tiền thừa.
|08 • Heo đất|Đã có 45.000 đồng, thêm 20.000 đồng thì còn thiếu bao nhiêu để đủ 100.000?|Con dự đoán thiếu 35.000 đồng rồi kiểm tra bằng bảng tính.
|09 • Bỏ phiếu|Sữa có 12 phiếu, táo có 5. Nếu táo thêm 8 phiếu thì món nào dẫn đầu?|Con chỉ đúng cột táo mới với 13 phiếu.
|10 • Kể chuyện|Nếu ba mẹ hỏi giá, con quay về trang nào?|Con chọn đúng trang và nói bằng lời của mình.
|11 • Áp phích|Đứng xa một chút, ba mẹ còn đọc được giá không?|Con thử tăng cỡ chữ hoặc làm nền nhạt đi.
|12 • Hội chợ|Ba mẹ đổi từ hai hộp sữa sang ba hộp nhé?|Con đổi số lượng, giữ giá 10.000 đồng mỗi hộp và giải thích tổng tăng 10.000 đồng.
+<b>Thử trên giấy</b>　Dùng ba chiếc bút làm hàng hóa. Đổi số lượng rồi để con tính lại số tiền và giải thích.
?Điều con muốn tự làm trong lần tới""")
page('Giữa khóa  /  Sau buổi 6',"""?Mã học viên • Ngày trao đổi • Số buổi đã học
#Thầy cùng con mở lại một bài
Chọn thiệp mời hoặc lịch trực. Đóng tệp trước khi bắt đầu. Ghi đúng lời nhắc con cần, nếu có.
|Việc con thử|Lúc mới học|Sau buổi 6
|Tìm và mở đúng tài liệu|_|_
|Gõ hoặc sửa một câu có dấu|_|_
|Sửa một chi tiết rồi lưu lại|_|_
~T = tự làm　 •　 G = cần gợi ý　 •　 C = chưa làm được　 •　 Trống = chưa quan sát
?Tên bài và một việc con đã tự làm
?Thầy đã gợi ý gì? Con làm tiếp ra sao?
?Từ buổi 7, thầy sẽ giúp con luyện thêm điều gì?
?Con muốn khoe với gia đình điều gì?
!<b>Ví dụ minh họa</b><p>“Con tự mở được lịch trực. Khi thêm ca mới, con cần nhắc một lần để xuống hàng. Tuần tới thầy sẽ để con thử lại trên bảng giá.”</p>""")
page('Cuối khóa  /  Sau buổi 12',"""?Mã học viên • Ngày trao đổi • Số buổi đã học
Thầy ghi mức theo việc quan sát được. <b>1</b> nhận biết, <b>2</b> làm khi có hướng dẫn, <b>3</b> tự làm, <b>4</b> vận dụng vào tình huống mới. Để trống nếu chưa quan sát.
|Sản phẩm|Thử tại chỗ|Mức và hỗ trợ
|Word|Sửa lời mời và lưu đúng thư mục.|_
|Excel|Đổi số lượng, kiểm tra tổng tiền.|_
|PowerPoint|Tìm trang giá và trả lời khách.|_
|Áp phích|Sửa chi tiết khó đọc, mở ảnh đã xuất.|_
?So với buổi đầu, con đã tự làm thêm được việc gì?
?Con phản ứng thế nào khi có người lạ xin ảnh?
?Kết quả từ sổ 15 kỹ năng • Phần còn thiếu hoặc cần luyện
?Một việc con sẽ thử trong hai tuần tới và ngày xem lại
+<b>Cách đọc kết quả</b><p>Thầy đối chiếu đủ bốn sản phẩm và 15 kỹ năng. Quản lý tệp và an toàn số cần đạt mức 3 trở lên, các kỹ năng khác từ mức 2. Thiếu quan sát thì hẹn thử lại.</p>
~Phiếu này tóm tắt quá trình học. Thầy ghi chi tiết từng kỹ năng trong sổ riêng.""")
save('Phu-huynh','Cùng con thực hành')
page('1.200.000 đồng<br>cho 12 buổi học',"""<b>Ba mẹ có thể nhìn thấy gì sau khóa học?</b>
Hãy thử đóng bài làm của con rồi nhờ con mở lại. Tiếp theo, đổi số lượng một món hàng. Nếu con tìm được tệp, sửa đúng ô và giải thích vì sao tổng tiền thay đổi, ba mẹ đã thấy ba kỹ năng trong một việc rất nhỏ.
<section><div><b>100.000 đ</b>mỗi buổi 90 phút</div><div><b>18 giờ</b>theo lịch, gồm nghỉ</div><div><b>4 sản phẩm</b>mục tiêu cuối khóa</div></section>
#Trong giờ học, con làm gì?
|Chặng|Việc con luyện|Ba mẹ có thể xem
|Buổi 1–3|Dùng chuột, gõ tiếng Việt, lưu và mở lại bài.|Tranh, thư và thư mục riêng của con.
|Buổi 4–6|Soạn lời giới thiệu, thiệp và lịch trực trong Word.|Một văn bản con còn sửa được.
|Buổi 7–9|Tính tiền và so sánh lượt bình chọn.|Bảng giá có công thức và biểu đồ.
|Buổi 10–12|Làm slide, áp phích và giới thiệu gian hàng.|Bài trình chiếu, ảnh xuất và phần con tự nói.
+<b>Học phí trọn khóa theo thông tin tuyển sinh</b><p>1.200.000 đồng ÷ 12 buổi = 100.000 đồng/buổi. Bình quân khoảng 66.700 đồng mỗi giờ theo lịch, gồm thời gian nghỉ.</p>
~Các sản phẩm là mục tiêu thực hành. Mức tự làm phụ thuộc vào điểm xuất phát, thời gian tham gia và hỗ trợ từng em cần.""")
page('Con làm được tới đâu?',"""Bốn sản phẩm dưới đây cùng thuộc một gian hàng. Ba mẹ có thể chọn một yêu cầu nhỏ và để con thao tác ngay trên bài của mình.
|Sản phẩm|Đề nghị con thử|Dấu hiệu con hiểu
|Lời giới thiệu Word|“Quầy đổi tên rồi. Con sửa giúp ba mẹ nhé?”|Con tìm đúng tệp, sửa chữ rồi lưu lại.
|Bảng giá Excel|“Bán thêm một hộp sữa thì tính thế nào?”|Con đổi số lượng và kiểm tra công thức.
|Bài PowerPoint|“Ba mẹ muốn xem lại giá món này.”|Con quay về trang giá, trả lời bằng lời của mình.
|Áp phích|“Giá hơi nhỏ, con làm cho dễ đọc hơn được không?”|Con mở bản thiết kế, sửa và xuất ảnh mới.
#Cùng thử một đơn hàng
|Ví dụ giả định|Số hộp|Đơn giá|Tiền sữa
|Lúc đầu|2|10.000 đ|20.000 đ
|Khách mua thêm|3|10.000 đ|30.000 đ
+<b>Điều đáng quan sát</b>　Con chỉ cần đổi số 2 thành 3. Nếu bảng có công thức đúng, tiền sữa tự tăng 10.000 đồng. Đơn giá trên áp phích vẫn giữ nguyên.
#Nếu con chưa làm được ngay
Hỏi “Số nào thay đổi khi khách mua thêm?”. Ghi nhận con làm được sau gợi ý. Lần sau, thử lại với một món khác để xem con có tự làm được chưa.
~Đây là bài mẫu của giáo trình. Chưa có dữ liệu kết quả của học sinh thực tế.""")
page('Học phí đi kèm những gì?',"""#Thời gian học và mức hỗ trợ
12 buổi có hướng dẫn. Trẻ 8–9 tuổi thường bắt đầu từ khung có sẵn, bảng 3 món và 3 trang trình chiếu. Trẻ 10–12 tuổi thử bảng 5 món và 5 trang. Thầy có thể điều chỉnh theo khả năng thực tế.
#Học liệu dùng trong khóa
Phiếu thực hành từng buổi, tệp bài tập, hộ chiếu học tập, thẻ phím tắt và sáu hoạt động trên máy. Website chạy ngoại tuyến. Gia đình không cần đăng ký tài khoản cho con để dùng bộ bài.
#Những mốc ba mẹ nên xem cùng thầy
|Thời điểm|Minh chứng nên xem
|Buổi 1 và 3|So sánh năm thao tác cơ bản trên hai bài khác nhau.
|Buổi 6|Một bài Word và ghi nhận cụ thể con còn cần trợ giúp ở bước nào.
|Buổi 12|Bốn sản phẩm dự kiến, nhận xét từ sổ 15 kỹ năng và một việc cần luyện tiếp.
!<b>Chứng nhận hoàn thành</b>　Thầy xem xét theo tiêu chí của lớp khi đủ minh chứng. Đây là chứng nhận nội bộ, không thay thế chứng chỉ tin học chuyên môn.
#Phạm vi công cụ
Khóa cơ bản dùng Windows, Word, Excel và PowerPoint. Con có thể làm áp phích bằng PowerPoint. Canva chỉ dùng cho trẻ khi đủ điều kiện Canva cho Giáo dục. ChatGPT không thuộc nội dung thực hành của khóa này.""")
page('Khóa này có hợp với con?',"""<b>Phù hợp</b> nếu con mới chuyển từ điện thoại sang máy tính, còn lúng túng khi lưu bài hoặc muốn tự làm tài liệu đơn giản cho việc học.
<b>Nên cân nhắc lớp khác</b> nếu con đã tự quản lý tệp, lập bảng có công thức và trình bày trôi chảy, hoặc gia đình đang tìm khóa luyện thi chứng chỉ, lập trình hay AI chuyên sâu.
#Ba mẹ có thể thử trước khi đăng ký
Cho con mở một tài liệu cũ, sửa một câu và lưu thành bản khác. Nếu con cần trợ giúp, hãy kể lại chính bước đó với thầy. Không có máy ở nhà thì có thể trao đổi để thử trên máy lớp.
#Những điều cần chốt với thầy
|Câu hỏi|Vì sao cần hỏi?
|Mỗi em có máy riêng không? Sĩ số thực tế là bao nhiêu?|Để biết con có bao nhiêu cơ hội tự cầm chuột và được hỗ trợ.
|Lịch học, báo nghỉ và học bù thế nào?|Buổi sau thường dùng lại tệp của buổi trước.
|Có khoản in ấn, thiết bị hoặc phần mềm nào thu riêng không?|Để dự tính đầy đủ chi phí của gia đình.
|Con mang bài về bằng cách nào? Khi nào thầy gửi nhận xét?|Để ba mẹ có thể xem đúng bài con làm và biết phần thầy hỗ trợ.
+<b>Hãy hỏi con sau buổi học</b><p>“Hôm nay có việc nào lần đầu con cần thầy chỉ, lần sau con tự làm được không?”</p>
~Học phí niêm yết là 1.200.000 đồng cho 12 buổi. Các điều kiện tổ chức và chi phí khác cần được xác nhận trước khi đăng ký.""")
save('Hoc-phi','Giá trị khóa học','fee')
browser.close();pl.stop()
