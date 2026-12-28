from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pl:
 b=pl.chromium.launch(executable_path=__import__('sys').argv[1],args=['--no-sandbox'])
 for width,h in [(390,844),(1366,768)]:
  p=b.new_page(viewport={'width':width,'height':h});p.goto(Path('hoc-lieu/index.html').resolve().as_uri());p.screenshot(path='ui%d.png'%width)
  print(width,p.evaluate("document.querySelector('#lesson').offsetTop"))
  p.select_option('#age',index=1);p.evaluate('go(7);finish()');p.reload();print(p.evaluate('[i,done,age.selectedIndex]'))
  p.evaluate('go(11)');p.get_by_text('Bài tiếp →').click();print('next',p.evaluate('i'))
  p.evaluate('keys()');print(p.locator('#lab button').first.bounding_box())
  p.evaluate("localStorage.setItem('saokids1','{}')");err=[];p.on('pageerror',lambda e:err.append(str(e)));p.reload();print(err)
