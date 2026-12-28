from playwright.sync_api import sync_playwright
from pathlib import Path as P
import sys
root=P(sys.argv[2] if len(sys.argv)>2 else 'hoc-lieu')
out=P('docs/WEB-002')
def check():
 assert not errors,errors
 bad=p.evaluate("""()=>[...document.querySelectorAll('html,button,main,article,td,select,aside,section:not(.hero),table')].filter(e=>e.clientWidth&&((e.scrollWidth>e.clientWidth+2)||(e.matches('button')&&e.getBoundingClientRect().height<48))).map(e=>e.outerHTML.slice(0,100))""")
 assert not bad,bad
def click(t):
 p.get_by_role('button',name=t,exact=True).first.click()
 check()
def body():return p.inner_text('body')
def shot(n):
 if single:return
 p.evaluate('document.fonts.ready')
 p.screenshot(path=out/f'{n}-{w}.png',full_page=True)
def enter(j):
 click('Xem lộ trình');p.locator('.stop').nth(j-1).click()
 p.locator('.challengeLink').click()
 assert p.locator('.predict').is_visible()
def copy(name,op='Sao chép',folder='Quay-Sao'):
 click(name);click(op);click('Đặt vào '+folder)
def exercise(j,g):
 enter(j)
 initial=p.evaluate("localStorage.getItem('saokids2')")
 if j==8:assert '45.000' not in body()
 click('Xem mẫu');assert 'Ẩn đáp án' in body();click('Ẩn đáp án')
 click('Gợi ý');assert 'Ẩn gợi ý' in body();click('Ẩn gợi ý')
 click('Đổi dữ kiện');assert 'Lượt mới' in body();click('Đổi dữ kiện')
 p.locator('.predict + h2 + .actions button').first.click()
 click('Thử trên web')
 if j==3:
  if g:click('Tạo Anh');click('Tạo Thu')
  a='Anh' if g else 'Quay-Sao';f='Thu' if g else a
  click('Đặt vào '+a);assert 'Chọn tệp' in body()
  copy('Bien-hieu.png','Di chuyển',a);assert 'đã rời' in body();click('Hoàn tác')
  if g:copy('Bien-hieu.png',folder=f);assert 'Sai thư mục' in body()
  copy('Bien-hieu.png',folder=a);copy('Thu.txt',folder=f)
  click('Gửi ảnh');assert 'lộ nơi ở' in body()
  click('Dừng và báo người lớn');assert 'tin cậy' in body()
 if j==8:
  p.locator('#cell5').click();assert 'Thứ Sáu ở hàng nào' in body()
  p.locator('#cell7').click();assert 'tham chiếu vòng' in body() and '◆ Cuối' in body()
  p.locator('#cell3').click();assert 'quá sớm' in body()
  p.locator('#cell6').focus();p.keyboard.press('Space')
  assert 'Tổng đã có 45.000' in body() and 'Còn thiếu 55.000' in body()
  click('Đổi B2');assert 'Tổng đã có 65.000' in body() and 'Còn thiếu 35.000' in body()
  click('Hoàn tác');assert 'Tổng đã có 45.000' in body()
 if j==11:
  click('Giá D3');assert 'cả đơn' in body()
  click('Giá C3');click('Tương phản cao');click('Chữ lớn')
  assert '10.000' in p.locator('.bill.large.dark').inner_text()
  click('Xem bản nhỏ');assert '5 giây' in body();click('Phóng lại')
 if g:shot('mission'+str(j))
 click('Làm trên máy')
 for _ in range(3 if j==8 else 2):click('Việc tiếp')
 if j==8:assert ('D2:D6' if g else 'D2:D4') in body()
 click('Giải thích');assert 'sản phẩm thật' in body()
 click('Chơi lại');assert p.locator('.predict').is_visible()
 assert p.evaluate("localStorage.getItem('saokids2')")==initial
 click('Thử trên web')
 p.locator('#age').select_option(index=1-g)
 assert p.locator('.predict').is_visible()
 p.locator('#age').select_option(index=g)
 click('Hướng dẫn V1.2');click('Bài tiếp');assert not p.locator('.challenge').count()
def steps():
 count=0;below=[]
 for g in [0,1]:
  for j in range(12):
   for s in range(3):
    p.evaluate("([g,j,s])=>{state.age=g;move(j,s)}",[g,j,s])
    check()
    rect=p.locator('.step .directions h2').bounding_box()
    if rect['y']+rect['height']>h:below.append([g,j+1,s+1])
    count+=1
 print(w,count,'steps, below fold',below)
with sync_playwright() as pl:
 b=pl.chromium.launch(executable_path=sys.argv[1])
 for w,h,single in [(390,844,False),(1366,768,False),(390,844,True)]:
  p=b.new_page(offline=True,viewport=dict(width=w,height=h))
  errors=[];p.on('pageerror',lambda e:errors.append(e))
  p.on('console',lambda m:errors.append(m.text[:150]) if m.type=='error' else None)
  p.set_default_timeout(2400)
  p.goto((P('../Sao-Kids-Web-1.3-pilot.html') if single else root/'index.html').resolve().as_uri())
  p.evaluate('document.fonts.ready')
  for g in range(2):
   p.locator('#age').select_option(index=g)
   for j in (3,8,11):exercise(j,g)
  click('Giáo viên');p.locator('#pick').select_option(index=7);click('Trình chiếu')
  p.locator('.challengeLink').click();click('Thầy làm mẫu');click('Ẩn đáp án')
  p.keyboard.press('ArrowRight');shot('projector')
  p.keyboard.press('Escape');assert 'Góc giáo viên' in body()
  click('Học sinh');click('Học trên máy chung · Không lưu')
  old=p.evaluate("localStorage.getItem('saokids2')")
  enter(8);click('Thử trên web');p.locator('#cell6').click();click('Đổi B2')
  assert p.evaluate("localStorage.getItem('saokids2')")==old
  click('Xem lộ trình');click('Bản đồ');assert p.locator('.isle img').evaluate('e=>e.decode().then(()=>e.naturalWidth===1672)')
  print('PASS C',w,'single',single)
  if not single:steps()
  p.close()
