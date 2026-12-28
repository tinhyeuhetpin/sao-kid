from pathlib import Path as P
import re,os,sys,json
from playwright.sync_api import sync_playwright
from pptx import Presentation
from pptx.util import Inches,Pt
from pptx.dml.color import RGBColor
from docx import Document
from docx.shared import Pt as DP,RGBColor as DC
from html import escape
root=P('hoc-lieu')
pic=str(root/'Robot-Sao.png')
lessons=[s.split('|') for s in P('bai.txt').read_text().splitlines()]
limit=int(sys.argv[1]) if len(sys.argv)>1 else 12
skills=re.findall(r'^\| B\d\d .*?\(([0-9 ]+)\)',P('KIDS-002.md').read_text(),re.M)
def ppt(slides,name):
 p=Presentation();p.slide_width=Inches(13.333);p.slide_height=Inches(7.5)
 for k,(label,title,body) in enumerate(slides):
  s=p.slides.add_slide(p.slide_layouts[6])
  def box(x,y,w,h,txt,size,color,b=False):
   t=s.shapes.add_textbox(*map(Inches,(x,y,w,h))).text_frame;t.word_wrap=True;t.auto_size=None
   a=t.paragraphs[0];a.text=txt;a.font.name='Arial';a.font.size=Pt(size);a.font.bold=b;a.font.color.rgb=RGBColor.from_string(color)
  box(.6,.45,12,.6,label,18,'006D67',True)
  box(.6,1.34,12,1,title,37,'123460',True)
  box(.6,2.8,7.8,3.65,body,26 if len(body)>110 else 30,'123460')
  if label=="Khảo sát" and name.startswith("Mau/"):
   from pptx.chart.data import CategoryChartData
   from pptx.enum.chart import XL_CHART_TYPE
   data=CategoryChartData();data.categories=["Bánh","Sữa","Táo","Nước","Kẹo"];data.add_series("Phiếu",[8,12,5,7,10]);s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED,Inches(8.6),Inches(2.5),Inches(4.4),Inches(3.5),data)
  else:s.shapes.add_picture(pic, Inches(8.65), Inches(2.52), Inches(4.1))
  box(.6,6.7,12,.5,f'Sao Kids     /     Thầy Lương Mai Sao                                      {k+1:02}   /   {len(slides):02}',15,'105BC4')
 p.save(root/name)
def word(name,parts):
 d=Document();d.styles['Normal'].font.name='Arial';d.styles['Normal'].font.size=DP(13)
 for j,(h,v) in enumerate(parts):
  if j:d.add_page_break()
  d.add_heading(h,1);d.add_paragraph(v)
 d.save(root/name)
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;font:11pt/1.44 'Noto Sans';color:#123460}section{position:relative;height:296mm;padding:16mm 17mm;break-after:page}section:last-child{break-after:auto}h1{font-size:24pt;line-height:1.2;margin:8mm 0 5mm}h2{font-size:13pt;color:#006d67;margin:5mm 0 1mm}p{margin:1.8mm 0}b,header{color:#105bc4}header,footer{font-size:10pt;font-weight:bold}footer{position:absolute;bottom:12mm;left:17mm;right:17mm;border-top:1px solid #98bfda;padding-top:3mm}aside{background:#eaf5ff;padding:4mm;margin:4mm 0}img{float:right;width:34mm}li{margin-bottom:2mm}.line{border-bottom:1px dotted #698da8;height:10mm}.big{font-size:13pt}.gold{background:#fff2ca}"""
def page(code,title,body,im=True):
 return f'<section><header>SAO KIDS　 /　 {code}</header>'+('<img src="Robot-Sao.png">' if im else '')+f'<h1>{title}</h1>{body}<footer>Em làm chủ máy tính　 •　 Thầy Lương Mai Sao　 /　 {code}</footer></section>'
def pdf(name,body):
 tmp=root/'print.html';tmp.write_text('<meta charset=utf-8><style>'+css+'</style>'+body)
 from weasyprint import HTML
 HTML(filename=str(tmp)).write_pdf(str(root/(name+".pdf")))
 tmp.unlink()
gv=hs='';docs=[]
for i,(title,q,a,b,c,err,e,r,test,home,key,file) in enumerate(lessons[:limit],1):
 n=f'B{i:02}';lab=n+'   /   '+title
 ppt([('Hôm nay',title,q),('Bước 1','Cùng bắt đầu',a),('Bước 2','Em làm thử',b),('Bước 3','Kiểm tra rồi lưu',c),('Explorer','Thử thách 8–9 tuổi',e),('Creator','Thử thách 10–12 tuổi',r),('Gỡ rối','Nếu thao tác chưa đúng',err),('Cuối buổi','Em giải thích được không?',test)],n+'.pptx')
 time='0–5 ôn bài • 5–10 đặt câu hỏi • 10–20 làm mẫu • 20–40 luyện • 40–45 nghỉ • 45–65 tự làm • 65–80 đổi dữ kiện • 80–85 kể lại • 85–90 lưu và mở lại.'
 if i==1:time='0–10 quan sát đầu vào • 10–20 chỉ thiết bị và tập bật máy • 20–35 luyện chuột • 35–45 mở Paint • 45–50 nghỉ • 50–70 vẽ • 70–80 lưu • 80–90 mở lại rồi tắt máy qua Start → Power → Shut down.'
 if i==12:time='0–10 mở hồ sơ • 10–25 kiểm tra chéo • 25–35 sửa lỗi • 35–40 nghỉ • 40–50 tập nói • 50–82 trình bày 8 lượt • 82–90 phản hồi.'
 prep=['Tạo thư mục Tam, mở sẵn tranh dự phòng. Hỏi trẻ cách đặt tay và ngồi thoải mái.','Bật Telex, chuẩn bị bản thư không dấu.','Chép tranh và thư vào Tam. Chỉ di chuyển bản sao.','Cho chọn tên quầy và món chính trước khi mở Word.','Dùng tranh B01 hoặc Robot Sao.','Cho ba thẻ giờ 9, 10 và 11 giờ.','Phát bảng đúng nhóm tuổi. Đọc số lượng và giá ở trang The bai.','Mở lại bảng B07. Để trẻ dự đoán trước khi nhập số.','Che biểu đồ mẫu đến khi các em chọn xong vùng.','Chuẩn bị tranh và bảng B07. Dùng mẫu 3 hoặc 5 trang.','Dùng PowerPoint. Chỉ cho trẻ dùng Canva qua Canva cho Giáo dục khi đã xác minh đủ điều kiện.','Dùng đồng hồ. Mỗi lượt gồm trình bày, một câu hỏi và chuyển lượt.'][i-1]
 steps=f'<ol><li>{a}</li><li>{b}</li><li>{c}</li></ol>'
 groups=f'<p><b>8–9 tuổi</b>　{e}</p><p><b>10–12 tuổi</b>　{r}</p>'
 gv+=page(n+'   /   GIÁO VIÊN',title,f'<b>SK {skills[i-1]}　 •　 {file}</b><p>{prep}</p><aside>{time}</aside><h2>Lời mở đầu</h2>{q}<h2>Thầy làm mẫu, học sinh làm lại</h2>{steps}{groups}<h2>Gợi ý khi trẻ gặp khó</h2>{err}<h2>Câu hỏi cuối giờ</h2>{test}<aside class="gold"><b>Minh chứng cần quan sát</b><br>{key}</aside>',False)
 hs+=page(n+'   /   PHIẾU HỌC TẬP',title,f'<p class="big">{q}</p><h2>Em thử từng bước</h2>{steps}<aside>{groups}</aside><b>Gợi ý của Robot Sao</b><p>{err}</p><h2>{test}</h2><div class=line></div><div class=line></div><h2>Trước khi rời máy</h2><p>□ Em đã lưu và mở lại {file}.</p><p>□ Em chỉ cho bạn một thao tác vừa học.</p><aside class=gold><b>Thử ở nhà</b>　{home}</aside>')
 docs.append((lab,'\n'.join([time,prep,q,a,b,c,'8–9 • '+e,'10–12 • '+r,err,test,key])))
word('Giao-an.docx',docs)
pdf('Giao-vien',gv);pdf('Hoc-sinh',hs)
if limit==12:exec(P('them.py').read_text())
