from playwright.sync_api import sync_playwright
from pathlib import Path
import sys
root=Path(sys.argv[2] if len(sys.argv)>2 else 'hoc-lieu')
def click(t):p.get_by_role('button',name=t,exact=True).first.click()
def snap(n):
 p.evaluate("document.fonts.ready")
 p.screenshot(path=f'docs/WEB-002/{n}-{w}.png',full_page=True)
with sync_playwright() as pl:
 b=pl.chromium.launch(executable_path=sys.argv[1])
 for w,h in [(390,844),(1366,768)]:
  p=b.new_page(offline=True,viewport=dict(width=w,height=h),reduced_motion='reduce')
  p.set_default_timeout(2500)
  p.goto((root/'index.html').resolve().as_uri())
  snap('start');click('Xem lộ trình');snap('list')
  assert p.locator('.stop').count()==12
  click('Bản đồ')
  key='.zone' if w<800 else '.pin'
  for k,start in enumerate([0,3,6,9,11]):
   zone=p.locator(key).nth(k)
   zone.focus();p.keyboard.press('Enter')
   assert p.locator('#region').evaluate('e=>document.activeElement===e')
   assert p.locator('.stops').evaluate("e=>getComputedStyle(e).animationName==='none'")
   assert p.evaluate("document.documentElement.scrollWidth<=innerWidth")
   assert p.locator('.isle img').evaluate('e=>e.naturalWidth===1672')
   assert p.locator(key).evaluate_all("""els=>els.every(e=>{const r=e.getBoundingClientRect();return r.width>=48&&r.height>=48&&e.contains(document.elementFromPoint(r.x+r.width/2,r.y+r.height/2))})""")
   snap('island'+str(k))
   count=p.locator('.destination').count()
   assert count==[3,3,3,2,1][k]
   for j in range(count):
    p.locator('.destination').nth(j).click()
    assert 'Buổi %02d'%(start+j+1) in p.locator('.title').inner_text()
    click('Xem lộ trình')
  p.reload();click('Xem lộ trình');assert p.locator(key).first.is_visible()
  click('Danh sách');p.reload();click('Xem lộ trình');assert p.locator('.stop').count()==12
  print(w,'PASS 5 areas,12 lessons, modes, keyboard, reduced motion')
  p.close()
