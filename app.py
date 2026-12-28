from pathlib import Path as P
import base64, json, re, os
os.chdir(P(__file__).resolve().parent)
root=P('hoc-lieu')
def read(file):
    return P(file).read_text(encoding='utf8')
def asset(path,single):
    raw=(root/path).read_bytes()
    if not raw: raise ValueError(path)
    if not single: return path
    kind='image/png' if path.endswith('.png') else 'font/woff2'
    return 'data:'+kind+';base64,'+base64.b64encode(raw).decode()
rows=[line.split('|') for line in read('bai.txt').splitlines()]
if len(rows)!=12 or any(len(r)!=12 or not all(x.strip() for x in r) for r in rows):
    raise ValueError('Cần đủ 12 buổi và 12 trường mỗi buổi')
for line in read('truoc.sha256').splitlines():
    path=P(line.split('  ',1)[1].replace(chr(92),'/'))
    if not path.is_file(): raise FileNotFoundError(path)
template=read('web.html')
from shutil import copyfile
copyfile('docs/WEB-002/Dao-Hoi-Cho.png',root/'Dao-Hoi-Cho.png')
for single in [False,True]:
    fonts=re.sub(r'url\(\./files/([\w.-]+)\)',lambda m:'url('+asset('fonts/'+m[1],single)+')',read('fonts.css'))
    values={'DOWNLOADS':'' if single else '<script src=downloads.js></script>','LAND':asset('Dao-Hoi-Cho.png',single),'CSS':fonts+read('web.css')+read('island.css')+read('pilot.css'),'ROBOT':asset('Robot-Sao.png',single),
            'DATA':json.dumps(rows,ensure_ascii=False).replace('<',r'\u003c'),
            'SINGLE':json.dumps(single),'JS':'\n'.join(read(f+'.js') for f in ('progress','examples','games','island','missions','pilot','web'))}
    if sorted(re.findall(r'@@(\w+)@@',template))!=sorted(values): raise ValueError('Sai vị trí chèn')
    html=re.sub(r'@@(\w+)@@',lambda m:values[m[1]],template)
    if single:
        html=html.replace('</head>','<style>/*\n'+'\n'.join(read(p) for p in sorted((root/'fonts').glob('*LICENSE.txt')))+'\n*/</style></head>')
    out=P('../Sao-Kids-Web-1.3-pilot.html') if single else root/'index.html'
    out.write_text(html,encoding='utf8',newline='\n')
    print(out,out.stat().st_size)
# Trên file://, Chromium có thể mở PDF, TXT, ảnh trong tab dù có download.
paths=['Hoc-phi.pdf','Phu-huynh.pdf','Giao-vien.pdf','Ho-chieu.pdf','Hoc-sinh.pdf',
       'Chung-nhan.pdf','Tap/Thu.txt','Mau/Thu.txt','Robot-Sao.png']
payload={f:base64.b64encode((root/f).read_bytes()).decode() for f in paths}
(root/'downloads.js').write_text('const downloads='+json.dumps(payload),encoding='utf8')
