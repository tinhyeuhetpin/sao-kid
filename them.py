(root/'Tap/Thu.txt').write_text('Be ve ca. Ca mau do.','utf-8-sig')
(root/'Mau/Thu.txt').write_text('Bé vẽ cá. Cá màu đỏ.','utf-8-sig')
for sol in [False,True]:
 path='Mau/' if sol else 'Tap/'
 word(path+'Gioi-thieu.docx',[('Quầy Bánh Sao' if sol else 'Tên quầy của em','Quầy Bánh Sao bán bánh, sữa và táo. Em chọn sữa vì nhiều bạn thích uống sữa. Mời bạn ghé quầy lúc 9 giờ!' if sol else 'Quầy của em bán …\nEm chọn … vì …\nEm mời bạn …')])
 d=Document();d.add_heading('Mời bạn ghé Quầy Bánh Sao' if sol else 'Mời bạn ghé …',0)
 if sol:d.add_picture(pic,width=Inches(3))
 else:d.add_paragraph('Chèn tranh của em ở đây.')
 d.add_paragraph('9 giờ • Sân Mây' if sol else 'Giờ …   Địa điểm tưởng tượng …');d.save(root/(path+'Thiep.docx'))
 d=Document();d.add_heading('Lịch trực quầy',0);t=d.add_table(rows=4,cols=2);t.style='Table Grid'
 for j,(x,y) in enumerate([('Ca','Việc'),('9 giờ','Mở quầy'),('10 giờ','Bán hàng'),('11 giờ','Dọn quầy')]):
  t.cell(j,0).text=x;t.cell(j,1).text=y if not j or sol else ''
 d.save(root/(path+'Lich.docx'))
 for m in [3,5]:
  slides=[('Quầy Bánh Sao','Bánh, sữa và táo','Mời bạn ghé quầy lúc 9 giờ tại Sân Mây.'),('Món nổi bật','Sữa tươi','12 bạn đã chọn sữa. Bạn thích món nào?'),('Bảng giá','10.000 đồng mỗi hộp','Hai hộp sữa có giá 20.000 đồng.'),('Khảo sát','Sữa được chọn nhiều nhất','Sữa có 12 phiếu. Táo có 5 phiếu. Hai món chênh nhau 7 phiếu.'),('Lời mời','Gặp nhau ở hội chợ','Hãy ghé Quầy Bánh Sao và chọn món bạn yêu thích!')][:m]
  ppt(slides if sol else [(x,'Thêm tiêu đề','Viết ý của em tại đây.') for x,y,z in slides],path+f'Ke-chuyen-{m}.pptx')
 ppt([('Quầy Bánh Sao','Sữa tươi','10.000 đồng mỗi hộp') if sol else ('Tên quầy','Tên món','Đơn giá')],path+'Ap-phich.pptx')
exec(P('bang.py').read_text())
exec(P('phieu.py').read_text())
