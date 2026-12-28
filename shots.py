from playwright.sync_api import sync_playwright
from pathlib import Path as P
from PIL import Image
import sys
out=P('../Anh');out.mkdir(exist_ok=True)
with sync_playwright() as pl:
 b=pl.chromium.launch(executable_path=sys.argv[1])
 for w,h in [(390,844),(1366,768)]:
  p=b.new_page(viewport=dict(width=w,height=h),offline=True)
  p.on('pageerror',lambda e:print(e))
  p.on('console',lambda e:print(e.text[:130]) if e.type=='error' else None)
  p.set_default_timeout(2200)
  p.goto(P('hoc-lieu/index.html').resolve().as_uri())
  def click(t):p.get_by_role('button',name=t,exact=True).first.click()
  def snap(n):
   p.evaluate('document.fonts.ready')
   p.screenshot(path=out/f'{w}-{n}.png',full_page=True)
  snap('home')
  click('Bắt đầu buổi 1');snap('B01')
  click('Xem lộ trình');snap('map')
  for j in ('08','12'):
   p.locator('.stop').filter(has_text=j+' ·').click();snap('B'+j)
   if j=='08':click('Xem lộ trình')
  click('Phòng luyện tập');snap('lab')
  click('Giáo viên');snap('teacher')
  click('Phụ huynh');snap('parents')
  p.close()
