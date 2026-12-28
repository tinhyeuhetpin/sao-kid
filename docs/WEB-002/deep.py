from pathlib import Path
from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as pl:
 b=pl.chromium.launch(executable_path=sys.argv[1]);p=b.new_page(offline=True);p.goto(Path('hoc-lieu/index.html').resolve().as_uri());p.evaluate('document.fonts.ready')
 for width,height in [(390,844),(1366,768)]:
  p.set_viewport_size({'width':width,'height':height})
  p.evaluate('render("map")');p.screenshot(path=f'../map-{width}.png',full_page=True)
  print(width,p.evaluate("Array.from(document.querySelectorAll('.stop')).filter(x=>x.getBoundingClientRect().bottom<=innerHeight).length"))
  print(p.evaluate("""()=>{let n=0,h=0,o=0;for(let a=0;a<2;a++)for(let j=0;j<12;j++)for(let s=0;s<3;s++){state.age=a;move(j,s);n++;if(document.querySelector('.step h2').getBoundingClientRect().bottom>innerHeight)h++;if(document.documentElement.scrollWidth>innerWidth)o++}return [n,h,o]}"""))
 p.evaluate('move(7,1);render("map")');p.locator('.stop').nth(2).click();p.get_by_text('Xem lộ trình',exact=True).first.click();p.locator('.stop').nth(7).click();print('B08->B03->B08',p.evaluate('state.step+1'))
 p.evaluate('state.done=[0,1];save()')
 p.evaluate('render("teacher");pick.selectedIndex=11;startShow();move(11,2)');p.get_by_role('button',name='Tổng kết').click();print('B12 teacher',p.evaluate('[page,state.i+1]'))
 print(p.inner_text('body')[:240])
