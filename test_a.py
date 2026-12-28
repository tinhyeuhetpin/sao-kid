from playwright.sync_api import sync_playwright
from pathlib import Path
import sys,json
root=Path(sys.argv[2] if len(sys.argv)>2 else 'hoc-lieu')
before='--before' in sys.argv
def click(t): p.get_by_role('button',name=t,exact=True).first.click()
def go(j):
 click('Xem lộ trình')
 p.locator('.stop').nth(j-1).click()
def body():return p.inner_text('body')
def saved():return p.evaluate("localStorage.getItem('saokids2')")
def shot(n):
 p.screenshot(path='docs/WEB-002/'+('before-' if before else 'after-')+n+'.png')
with sync_playwright() as pl:
 b=pl.chromium.launch(executable_path=sys.argv[1])
 p=b.new_page(offline=True,viewport={'width':1366,'height':768})
 p.set_default_timeout(3000)
 p.goto((root/'index.html').resolve().as_uri())
 go(8);click('Bước tiếp');click('Em đã làm xong');go(3);click('Em đã làm xong');go(8)
 print('resume',p.locator('.step .tag').inner_text())
 shot('resume')
 assert ('Bước 2 / 3' in body())!=before
 old=saved()
 click('Giáo viên');p.get_by_label('Buổi trình chiếu').select_option(index=11);click('Trình chiếu')
 p.keyboard.press('ArrowRight');p.keyboard.press('ArrowRight');click('Tổng kết')
 print('summary',body()[:180]);shot('projector')
 assert ('2/12' in body())==before
 if before:sys.exit()
 assert 'chưa đánh dấu' not in body() and 'Ap-phich.png' in body()
 p.keyboard.press('ArrowLeft');assert 'Bước 3 / 3' in body()
 p.keyboard.press('ArrowRight');assert 'Ap-phich.png' in body()
 p.keyboard.press('Escape');assert 'Góc giáo viên' in body()
 click('Học sinh');assert saved()==old
 click('Tiếp tục buổi 8');assert 'Bước 2 / 3' in body()
 click('Bài trước');click('Bước tiếp');click('Bài tiếp');assert 'Bước 2 / 3' in body()
 p.reload();click('Tiếp tục buổi 8');click('Bài trước');assert 'Bước 2 / 3' in body()
 assert 'Thành tiền' in body();shot('excel')
 click('Bài tiếp');click('Làm lại buổi này');assert '2/12' in body() and 'Bước 1 / 3' in body()
 v2=dict(version=2,age=1,i=7,step=2,done=[0,2],started=True)
 p.evaluate("v=>localStorage.setItem('saokids2',JSON.stringify(v))",v2);p.reload()
 assert '2/12' in body() and 'Creator' in p.locator('select').input_value()
 click('Tiếp tục buổi 8');assert 'Bước 3 / 3' in body()
 go(3);p.reload();click('Tiếp tục buổi 3');go(8);assert 'Bước 3 / 3' in body()
 assert len(json.loads(saved())['stepsByLesson'])==12
 print('PASS A')
