from playwright.sync_api import sync_playwright
from pathlib import Path
import sys
with sync_playwright() as pl:
 b=pl.chromium.launch(executable_path=sys.argv[1])
 p=b.new_page(offline=True,reduced_motion='reduce',viewport=dict(width=683,height=384),device_scale_factor=2)
 p.set_default_timeout(3200)
 p.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw Error('blocked')}})")
 p.goto((Path('hoc-lieu')/'index.html').resolve().as_uri())
 def click(t):
  p.get_by_role('button',name=t,exact=True).first.click()
  assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
 click('Khám phá đảo')
 assert 'Không lưu được' in p.inner_text('body')
 click('Chợ vườn')
 p.locator('.destination').nth(1).click()
 p.locator('.challengeLink').click()
 click('Đổi dữ kiện');click('Thử trên web')
 p.locator('#cell6').click()
 assert '42.000' in p.inner_text('body') and '58.000' in p.inner_text('body')
 click('Đổi B2');click('Hoàn tác');click('Hướng dẫn V1.2');click('Em đã làm xong')
 click('Xem lộ trình')
 assert '✿ 1' in p.inner_text('body')
 p.screenshot(path='docs/WEB-002/zoom.png')
 print('PASS 683x384 CSS at DPR 2, blocked storage, map, mark, alternate SUM')
