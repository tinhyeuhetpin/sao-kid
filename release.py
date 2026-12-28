from pathlib import Path as P
from zipfile import ZipFile, ZIP_DEFLATED
from hashlib import sha256
import re, os
os.chdir(P(__file__).resolve().parent)
root=P('hoc-lieu')
manifest=P('truoc.sha256').read_text(encoding='utf8').splitlines()
def verify(folder):
    lines=[]
    for line in manifest:
        digest,name=line.split('  ',1)
        path=folder/P(name.replace(chr(92),'/')).relative_to(root)
        actual=sha256(path.read_bytes()).hexdigest().upper()
        if digest!=actual: raise ValueError(name)
        lines.append(actual+'  '+name)
    for j in range(1,13):
        with ZipFile(folder/f'B{j:02}.pptx') as z:
            assert sum(bool(re.fullmatch(r'ppt/slides/slide\d+.xml',f)) for f in z.namelist())==8
    for entry in P('preserved.sha256').read_text().splitlines():
        digest,key=entry.split('  ',1)
        file=P(key) if key=='bai.txt' else folder/P(key).relative_to(root)
        assert sha256(file.read_bytes()).hexdigest()==digest,key
    print(folder,len(lines),'SHA-256 OK, 96 slides')
    return lines
lines=verify(root)
P('sau.sha256').write_text('\n'.join(lines)+'\n',encoding='utf8')
target=P('../Sao-Kids-Web-1.3-pilot.zip')
with ZipFile(target,'w',ZIP_DEFLATED) as z:
    for f in sorted(root.rglob('*')):
        if f.is_file():z.write(f,f.relative_to(root))
dest=P('../Kiểm thử bản 1.3-pilot')
with ZipFile(target) as z:
    assert z.testzip() is None and 'index.html' in z.namelist()
    print(len(z.namelist()),'files')
    z.extractall(dest)
verify(dest)
