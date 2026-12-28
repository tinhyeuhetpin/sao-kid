from playwright.sync_api import sync_playwright
from pathlib import Path as P
import sys
with sync_playwright() as pl:
 b=pl.chromium.launch(executable_path=sys.argv[1],args=['--no-sandbox'])
 p=b.new_page();errs=[];p.on('pageerror',lambda e:errs.append(e));p.goto(P('hoc-lieu/index.html').resolve().as_uri())
 for width in [375,1280]:
  p.set_viewport_size(dict(width=width,height=800))
  for g in [0,1]:
   p.select_option('select',index=g)
   for i in range(12):
    p.evaluate('go('+str(i)+')')
    assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
    for f in p.locator('a').evaluate_all('els=>els.map(e=>e.getAttribute("href"))'):assert (P('hoc-lieu')/f).exists(),f
 p.evaluate('go(0);finish()');p.reload();assert p.evaluate('done.includes(0)')
 p.evaluate('mouse()')
 for _ in range(5):p.click('#hit')
 assert 'đủ' in p.inner_text('#msg')
 p.evaluate('typeGame()');p.fill('input','Bé vẽ cá.');assert 'xác' in p.inner_text('#msg')
 p.evaluate('quiz()');p.locator('#game button').last.click();assert 'Đúng' in p.inner_text('#msg')
 p.evaluate("keys()")
 for ch in "SAO":p.locator("#lab").get_by_text(ch,exact=True).click()
 assert "Chính xác" in p.inner_text("#screen")
 p.evaluate("shop()");p.fill("#qty","3");assert "30.000" in p.inner_text("#money")
 p.evaluate("poll()")
 for _ in range(8):p.locator("#lab button").nth(2).click()
 assert "Dẫn đầu • Táo" in p.inner_text("#lab")
 assert not errs,errs
 print('48 views, links, progress and 6 activities OK')
