import xlsxwriter as X
def book(file):
 global wb,head,num,inp,txt
 wb=X.Workbook(str(root/file))
 def fmt(bg,fg,n=False):return wb.add_format(dict(bg_color=bg,font_color=fg,font_size=12,valign='vcenter',num_format='#,##0' if n else 'General',border=1,border_color='#C7DCEA'))
 head=fmt('#123460','white');num=fmt('#E7F6F2','#006D67',True);inp=fmt('#FFF2CA','#105BC4',True);txt=fmt('#EAF5FF','#123460')
def sheet(name,cols):
 s=wb.add_worksheet(name);s.set_column(0,len(cols)-1,23);s.set_default_row(26);s.hide_gridlines(2);s.freeze_panes(1,1);s.write_row(0,0,cols,head);s.fit_to_pages(1,1);s.set_landscape();return s
for sol in [False,True]:
 for m in (3,5):
  book(('Mau/' if sol else 'Tap/')+f'Bang-gia-{m}.xlsx')
  s=sheet('Quay',['Món','Số lượng','Đơn giá (đ)','Thành tiền (đ)'])
  data=[('Bánh',3,5000,8),('Sữa',2,10000,12),('Táo',1,4000,5),('Nước',2,6000,7),('Kẹo',4,3000,10)][:m]
  for j,(x,y,z,v) in enumerate(data,1):
   s.write(j,0,x,txt);s.write(j,1,y if sol else None,inp);s.write(j,2,z if sol else None,inp)
   if sol:s.write_formula(j,3,f'=B{j+1}*C{j+1}',num,y*z)
   else:s.write_blank(j,3,None,inp)
  s.write(m+1,0,'Tổng tiền',head)
  if sol:s.write_formula(m+1,3,f'=SUM(D2:D{m+1})',num,sum(y*z for x,y,z,v in data))
  else:s.write_blank(m+1,3,None,inp)
  s=sheet('Heo',['Ngày','Số tiền (đ)'])
  for j,x in enumerate(['Hai','Ba','Tư','Năm','Sáu','Tổng','Mục tiêu','Còn thiếu'],1):
   s.write(j,0,x,txt)
   if sol and j in [6,8]:s.write_formula(j,1,'=SUM(B2:B6)' if j==6 else '=B8-B7',num,45000 if j==6 else 55000)
   else:s.write(j,1,[5000,10000,5000,15000,10000,None,100000,None][j-1] if sol else None,inp)
  s=sheet('Phieu',['Món','Số phiếu'])
  for j,(x,y,z,v) in enumerate(data,1):s.write(j,0,x,txt);s.write(j,1,v if sol else None,inp)
  if sol:
   chart=wb.add_chart({'type':'column'});chart.add_series({'categories':['Phieu',1,0,m,0],'values':['Phieu',1,1,m,1],'data_labels':{'value':True}});chart.set_legend({'none':True});chart.set_title({'name':'Món được yêu thích'});s.insert_chart('D2',chart)
  s=sheet('The bai',['Món','Số lượng','Giá (đ)','Phiếu'])
  for j,row in enumerate(data,1):s.write_row(j,0,row,txt)
  wb.close()
book('Danh-gia.xlsx')
s=sheet('Tien do',['Kỹ năng','Mức 1–4','Trọng số','Điểm','Minh chứng','Luyện lại'])
s.set_column(0,0,36);s.set_column(4,5,34)
names=re.findall(r'^\| (SK\d+ · [^|]+)',P('KIDS-002.md').read_text(),re.M)
for j,x in enumerate(names,1):
 k=j+1;s.write(j,0,x,txt);s.write_blank(j,1,None,inp);s.write(j,2,([3.75]*4+[10,10,10]+[20/3]*3+[15,10]+[10/3]*3)[j-1],wb.add_format({'num_format':'0.00'}));s.write_formula(j,3,f'=IF(ISNUMBER(B{k}),MIN(1,(B{k}-1)/2)*C{k},"")',wb.add_format({'num_format':'0.00'}),'');s.write_blank(j,4,None,txt);s.write_blank(j,5,None,txt)
s.data_validation('B2:B16',{'validate':'integer','criteria':'between','minimum':1,'maximum':4})
s.write('A17','Điểm / 100',head);s.write_formula('D17','=IF(COUNT(B2:B16)=15,ROUND(SUM(D2:D16),1),"Chưa đủ")',txt,'Chưa đủ')
s.write('A18','Số sản phẩm (0–4)',head);s.write_blank('B18',None,inp);s.data_validation('B18',{'validate':'integer','criteria':'between','minimum':0,'maximum':4})
s.write('A19','Kết quả',head);s.write_formula('B19','=IF(COUNT(B2:B16,B18)<16,"Chưa đủ",IF(AND(B18=4,MIN(B2:B16)>=2,B5>=3,B6>=3),"Hoàn thành","Luyện thêm"))',txt,'Chưa đủ')
s.write('A21','Mỗi em một bản. Để trống khi chưa quan sát. Nhập số mức vào ô vàng. Mức 4 ghi nhận thêm, điểm tối đa như mức 3.',None)
wb.close()
