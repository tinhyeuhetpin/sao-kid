from pathlib import Path as P
import json,base64
s=P('web.html').read_text().replace('LESSONDATA',json.dumps([l.split('|') for l in P('bai.txt').read_text().splitlines()],ensure_ascii=False))
s=s.replace('<details open><summary>Phòng','''<details open><summary>Bàn thực hành • thử ngay trên máy</summary>
<button onclick="keys()">Bàn phím</button><button onclick="shop()">Tính tiền</button><button onclick="poll()">Phiếu bầu</button>
<div id=lab></div></details><details open><summary>Phòng''').replace('</script>',"""
function keys(){
let t='';$('#lab').innerHTML='<p>Gõ lại từ SAO bằng cách chọn các phím.</p><aside id=screen>…</aside>'+['QWERTYUIOP','ASDFGHJKL','ZXCVBNM'].map(r=>'<div>'+[...r].map(c=>'<button style="margin:1px;padding:6px 4px;min-width:8%">'+c+'</button>').join('')+'</div>').join('')+'<button>Xóa</button>'
document.querySelectorAll('#lab button').forEach(b=>b.onclick=()=>{t=b.textContent==='Xóa'?t.slice(0,-1):(t+b.textContent).slice(0,9);$('#screen').textContent=t==='SAO'?'SAO ★ Chính xác!':t||'…'})
}
function shop(){
$('#lab').innerHTML='<p>Giá mỗi hộp sữa là 10.000 đồng. Em thử đổi số lượng.</p><label>Số hộp <input id=qty type=number min=0 max=99 value=2></label><aside id=money></aside>'
let q=$('#qty');q.oninput=()=>$('#money').textContent=q.value!==''&&q.checkValidity()?q.value+' × 10.000 = '+(q.value*10000).toLocaleString('vi-VN')+' đồng':'Nhập số nguyên từ 0 đến 99.';q.oninput()
}
function poll(){
let names=['Bánh','Sữa','Táo','Nước','Kẹo'],v=[8,12,5,7,10].slice(0,$('#age').selectedIndex?5:3)
function draw(){$('#lab').innerHTML='<p>Thêm phiếu cho một món rồi quan sát thanh màu.</p>'+v.map((x,j)=>'<button>+ '+names[j]+'</button> '+x+' phiếu<div style="background:#105bc4;height:13px;width:'+100*x/Math.max(...v)+'%"></div>').join('')+'<p>Dẫn đầu • '+names.filter((_,j)=>v[j]===Math.max(...v)).join(', ')+'</p>'
document.querySelectorAll('#lab button').forEach((b,j)=>b.onclick=()=>{v[j]++;draw()})}draw()}
</script>""").replace("$('#age').onchange=()=>go(i)","$('#age').onchange=()=>{go(i);$('#lab').innerHTML=''}")
P('hoc-lieu/index.html').write_text(s)
# Bản đơn tệp để thử không cần giải nén
s=s.replace('src="Robot-Sao.png"','src="data:image/png;base64,'+base64.b64encode(P('hoc-lieu/Robot-Sao.png').read_bytes()).decode()+'"').replace('return \'<a href=',"return '';return '<a href=").replace('Chép riêng thư mục Tap','Bản xem nhanh không chứa Office. Trong bản ZIP, chép riêng thư mục Tap')
P('../Sao-Kids.html').write_text(s)
