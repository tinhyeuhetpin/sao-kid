"""Kiểm thử cục bộ, không truy cập hồ sơ trình duyệt thật."""
import sys, re, json
from pathlib import Path as P
from playwright.sync_api import sync_playwright

root=P(sys.argv[2] if len(sys.argv)>2 else 'hoc-lieu').resolve()
single=P('../Sao-Kids-Web-1.3-pilot.html').resolve()
rows=[r.split('|') for r in P('bai.txt').read_text(encoding='utf8').splitlines()]
sizes=[(360,800),(390,844),(768,1024),(1366,768),(1920,1080),(375,800),(1280,800)]
errors=[]
def new(path,blocked=False):
 global p
 p=b.new_page(offline=True,viewport=dict(width=390,height=844))
 p.set_default_timeout(3500)
 p.on('pageerror',lambda err:errors.append(str(err)))
 p.on('console',lambda msg:errors.append(msg.text[:180]) if msg.type=='error' else None)
 p.on('request',lambda req:errors.append(req.url) if req.url.startswith('http') else None)
 if blocked:p.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw Error('blocked')}})")
 p.goto(path.as_uri())
 p.evaluate("document.fonts.ready")
def button(text):return p.get_by_role('button',name=text,exact=True).first
def click(text):button(text).click()
def body():return p.inner_text('body')
def goto(j):
 click('Xem lộ trình')
 if p.locator('.isle').count():
  p.locator('.zone:visible,.pin:visible').nth(min((j-1)//3,3) if j<12 else 4).click()
  p.locator('.destination').filter(has_text=f'B{j:02} ·').click()
 else:p.get_by_role('button',name=re.compile(f'^{j:02} ·')).click()
 assert p.locator('h1').inner_text()==rows[j-1][0]
 assert p.evaluate('document.activeElement===document.querySelector("h1") && document.activeElement.getBoundingClientRect().bottom<=innerHeight')
def inspect():
 bad=p.evaluate("""()=>Array.from(document.querySelectorAll('html,body,body *:not(svg *)')).filter(e=>{
 const r=e.getBoundingClientRect()
 if(!r.width||!r.height||e.matches('.sr,.hero,.sky,.sky i,svg,script,template,progress,option'))return false
 return e.scrollWidth>e.clientWidth+2 && e.clientWidth>0 || e.matches('button,summary,input,select,a')&&(r.width<44||r.height<44||r.left<0||r.right>innerWidth+1||e.scrollHeight>e.clientHeight+2)
 }).map(e=>[e.tagName,e.className,e.innerText?.slice(0,35),e.scrollWidth,e.clientWidth,e.scrollHeight,e.clientHeight])""")
 assert not bad,(p.viewport_size,p.title(),bad[:6])
 assert not errors,errors
def age(g):p.get_by_label('Mức nhiệm vụ').select_option(index=g)
def load(raw,key='saokids1'):
 p.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}",[key,raw])
 p.reload()
def stored():return p.evaluate("localStorage.getItem('saokids2')")
def download(href):
 a=p.locator(f'a[href="{href}"]:visible').first
 with p.expect_download() as info:a.click()
 assert info.value.suggested_filename==P(href).name
 assert info.value.path().read_bytes()==(root/href).read_bytes()
def matrix():
 views=0
 for w,h in sizes:
  p.set_viewport_size(dict(width=w,height=h))
  click('Học sinh')
  inspect()
  if w in [390,1366]:assert p.locator('.launch').evaluate('e=>e.getBoundingClientRect().bottom<=innerHeight')
  for g in range(2):
   age(g)
   for j in range(1,13):
    goto(j)
    if w==390 and j in (2,4,5,6,11):
     download('Tap/'+{2:'Thu.txt',4:'Gioi-thieu.docx',5:'Thiep.docx',6:'Lich.docx',11:'Ap-phich.pptx'}[j])
    if button('Xem toàn bài').is_visible():click('Xem toàn bài')
    assert p.locator('.step').count()==3 and rows[j-1][6+g] in body()
    inspect()
    links=p.locator('a').evaluate_all("els=>els.map(e=>e.getAttribute('href'))")
    for f in links:assert (root/f).is_file(),f
    if j in [7,8,9,10]:
     file=('Ke-chuyen-%d.pptx' if j==10 else 'Bang-gia-%d.xlsx')%(5 if g else 3)
     assert 'Tap/'+file in links and 'Mau/'+file in links
     if w==390:
      if j in [8,9]:p.get_by_text('Mở lại bảng đã lưu từ buổi trước',exact=True).click()
      download('Tap/'+file)
    views+=1
  print(w,h,views,'OK',flush=True)
 print('PASS matrix',views)
def regression():
 assert '0/12' in body()
 age(1);goto(8);click('Bước tiếp');click('Em đã làm xong')
 p.reload()
 assert '1/12' in body() and p.locator('#age').input_value().startswith('Creator')
 click('Tiếp tục buổi 8')
 assert 'Bước 2 / 3' in body()
 click('Bỏ dấu hoàn thành');assert '0/12' in body()
 click('Em đã làm xong');click('Học sinh')
 old=stored()
 click('Học trên máy chung · Không lưu');age(0);goto(1);click('Em đã làm xong')
 assert old==stored()
 p.reload();click('Tiếp tục buổi 8');goto(12);click('Tổng kết')
 assert 'Buổi chưa đánh dấu' in body() and 'Gioi-thieu.docx' in body()
 click('Về trang đầu')
 p.once('dialog',lambda d:d.dismiss());click('Đặt lại tiến độ');assert '1/12' in body()
 p.once('dialog',lambda d:d.accept());click('Đặt lại tiến độ');p.reload();assert '0/12' in body()
 load('[0,2,2,11,-1,12,1.5,null,"4"]');assert json.loads(stored())['done']==[0,2,11]
 age(1);p.reload();assert '3/12' in body()
 p.once('dialog',lambda d:d.accept());click('Đặt lại tiến độ');p.reload();assert '0/12' in body()
 for key,v in [('saokids1','{}'),('saokids1','{'),('saokids2','{"version":2,"done":{}}'),('saokids2','false')]:
  load(v,key);assert 'Không đọc' in body();click('Bắt đầu buổi 1');inspect()
 load(json.dumps(list(range(12))));assert '12/12' in body()
 click('Tiếp tục buổi 12');click('Tổng kết');assert 'Đủ 12 dấu' in body()
 p.close();new(root/'index.html',True)
 assert 'Không lưu được' in body()
 goto(3);click('Em đã làm xong');assert '1/12' in body()
 inspect();p.close()
 print('PASS storage, summary, migration, shared, reset')
def games():
 click('Phòng luyện tập')
 click('Bắt sao')
 for _ in range(5):click('Sao')
 assert 'đủ 5' in body()
 click('Chơi lại');assert button('Sao').is_visible()
 click('Bàn phím');inspect()
 for c in 'SAO':click(c)
 assert 'Chính xác' in body()
 click('Chơi lại');p.keyboard.type('sao');assert 'Chính xác' in body()
 click('Gõ có dấu');p.get_by_label('Gõ câu').fill('Bé vẽ cá.');assert 'Chính xác' in body()
 click('Chơi lại');p.keyboard.type('Bes vex cas.');assert 'Chính xác' in body()
 click('Đố vui');click('Gửi ngay');assert 'thử lại' in body()
 click('Dừng và báo người lớn');assert 'Đúng rồi' in body()
 click('Tính tiền');p.get_by_label('Số hộp').fill('3');assert '30.000 đồng' in body()
 click('Phiếu bầu')
 for _ in range(7):click('+ Táo')
 assert 'Hòa • Sữa, Táo' in body()
 click('+ Táo');assert 'Dẫn đầu • Táo' in body() and '13 phiếu' in body()
 inspect();click('Học sinh');assert '13 phiếu' not in body()
 print('PASS 6 activities')
def adults():
 old=stored()
 click('Giáo viên');age(1);inspect()
 p.get_by_label('Buổi trình chiếu').select_option(index=6);click('Trình chiếu')
 p.keyboard.press('ArrowRight');assert 'Bước 2 / 3' in body()
 click('Tính tiền');p.get_by_label('Số hộp').focus();p.keyboard.press('ArrowRight');assert 'Bước 2 / 3' in body()
 p.keyboard.press('Escape');assert 'Góc giáo viên' in body()
 click('Trình chiếu');click('Thoát trình chiếu')
 for a in p.locator('a').evaluate_all("els=>els.map(e=>e.getAttribute('href'))"):assert (root/a).is_file()
 download('Danh-gia.xlsx');download('Giao-an.docx')
 p.locator('summary').nth(7).click();download('B08.pptx');download('Mau/Bang-gia-5.xlsx')
 click('Phụ huynh');inspect()
 for f in ['Hoc-phi','Phu-huynh']:
  download(f+'.pdf')
  with p.expect_popup() as window:p.locator(f'a[href="{f}.html"]').click()
  window.value.wait_for_load_state()
  assert window.value.url==(root/(f+'.html')).as_uri()
  window.value.close()
 click('Học sinh');assert stored()==old
 p.keyboard.press('Tab');assert p.evaluate('document.activeElement.matches("button:focus-visible")')
 p.keyboard.press('Enter');assert 'Bước 1 / 3' in body()
 button('Bước tiếp').focus();p.keyboard.press('Space');assert 'Bước 2 / 3' in body()
 p.keyboard.press('Escape');assert button('Tiếp tục buổi 1').is_visible()
 print('PASS adults, Tab, Enter, Space, Escape')
with sync_playwright() as pl:
 b=pl.chromium.launch(executable_path=sys.argv[1])
 print(b.version,root.name)
 new(root/'index.html');regression()
 new(root/'index.html');games();adults()
 p.set_viewport_size(dict(width=1366,height=768))
 p.evaluate("document.documentElement.style.zoom='200%'")
 inspect();goto(8);click('Xem toàn bài');inspect()
 p.evaluate("document.documentElement.style.zoom=''")
 p.close()
 new(single);assert 'Bản HTML rời' in body()
 games();goto(8);assert not p.locator('a').count()
 for role in ['Giáo viên','Phụ huynh']:
  click(role);inspect();assert not p.locator('a').count()
 p.close()
 new(root/'index.html');matrix()
 click('Xem lộ trình');click('Bản đồ');matrix()
 assert not errors,errors
 print('PASS offline, standalone, 200% CSS, no errors')
