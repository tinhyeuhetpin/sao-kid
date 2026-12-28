from playwright.sync_api import sync_playwright
from zipfile import ZipFile
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
with TemporaryDirectory() as tmp,sync_playwright() as pl:
 with ZipFile('ban-giao/Sao-Kids-Web-1.2.zip') as z:z.extractall(tmp)
 b=pl.chromium.launch(executable_path=sys.argv[1])
 for w,h in [(390,844),(1366,768)]:
  p=b.new_page(offline=True,viewport=dict(width=w,height=h))
  p.goto((Path(tmp)/'index.html').as_uri())
  p.evaluate('document.fonts.ready')
  p.locator('#age').select_option(index=1)
  for j in [3,8,11]:
   p.get_by_role('button',name='Xem lộ trình').first.click()
   p.locator('.stop').nth(j-1).click()
   p.screenshot(path=f'docs/WEB-002/v12-B{j:02}-{w}.png',full_page=True)
  p.close()
