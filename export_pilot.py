"""Đóng gói từ commit đã xác minh, không thêm tệp tạm hoặc dữ liệu lớp."""
from pathlib import Path as P
from hashlib import sha256
from zipfile import ZipFile,ZIP_DEFLATED
import subprocess as sp
def git(*args):return sp.check_output(['git',*args]).decode().strip()
branch='feature/sao-kids-web-002'
sha=git('rev-parse','HEAD')
assert git('ls-remote','origin','refs/heads/'+branch).split()[0]==sha
assert not git('status','--porcelain')
out=P('..')
stem='Sao-Kids-Web-1.3-pilot'
src=out/(stem+'-source.zip')
qa=out/(stem+'-QA.zip')
git('archive','--format=zip','--prefix=sao-kids/','-o',str(src),sha,'--','.')
history=git('log','--reverse','--format=%H %s','7b1e1fe..HEAD')
with ZipFile(qa,'w',ZIP_DEFLATED) as z:
    for f in sorted(P('docs/WEB-002').glob('*')):
        if f.is_file():z.write(f,f.name)
    for f in ['NHAT-KY.md','README.md','truoc.sha256','sau.sha256','preserved.sha256']:z.write(f)
    z.writestr('COMMITS.txt','\n'.join('https://github.com/tinhyeuhetpin/sao-kid/commit/'+line for line in history.splitlines()))
files=[out/(stem+'.zip'),out/(stem+'.html'),src,qa]
lines=[]
for f in files:
    if f.suffix=='.zip':
        with ZipFile(f) as z:assert z.testzip() is None
    lines.append(sha256(f.read_bytes()).hexdigest()+'  '+f.name)
(out/(stem+'-SHA256.txt')).write_text('\n'.join(lines)+'\n',encoding='utf8')
print(history,*lines,sep='\n')
