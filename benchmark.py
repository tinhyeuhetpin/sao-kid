from pathlib import Path
from statistics import median
from playwright.sync_api import sync_playwright
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import sys
with TemporaryDirectory() as tmp,sync_playwright() as pl:
    browser=pl.chromium.launch(executable_path=sys.argv[1])
    paths={}
    for v in ['1.2','1.3-pilot']:
        base=Path('ban-giao' if v=='1.2' else '..')
        zipfile=base/f'Sao-Kids-Web-{v}.zip'
        with ZipFile(zipfile) as z:z.extractall(Path(tmp)/v)
        print(v,'ZIP bytes',zipfile.stat().st_size)
        paths[v+' index']=Path(tmp)/v/'index.html'
        paths[v+' HTML']=zipfile.with_suffix('.html')
    times={name:[] for name in paths}
    for _ in range(7):
        for name,file in paths.items():
            p=browser.new_page(offline=True,viewport=dict(width=1366,height=768))
            p.goto(file.resolve().as_uri())
            ms=p.evaluate("""async()=>{await document.fonts.ready;await document.querySelector('.sky img').decode();
              await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));return performance.now()}""")
            times[name].append(round(ms,1))
            p.close()
    for name,samples in times.items():
        print(name,paths[name].stat().st_size,'bytes',samples,'median',median(samples),'ms')
