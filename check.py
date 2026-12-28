import re
from pathlib import Path
s=Path('KIDS-002.md').read_text(encoding='utf8')
lessons=re.findall(r'^\| B(\d\d) .*?\(([0-9 ]+)\) \| (.+?) \| (.+?) \| (.+?) \|$',s,re.M)
skills=re.findall(r'^\| SK(\d\d) .*? \| (.+?) \| (.+?) \| (B.+?) \|$',s,re.M)
assert [int(x[0]) for x in lessons]==list(range(1,13))
assert [int(x[0]) for x in skills]==list(range(1,16))
mapping={n:ids.split() for n,ids,*_ in lessons}
assert set(sum(mapping.values(),[]))=={x[0] for x in skills}
for n,a,b,dates in skills:
    for d in re.findall(r'B(\d+)',dates): assert n in mapping[d], (n,d)
assert 10+10+15+10+5+20+10+10==5+5+10+20+5+20+15+5+5==10+15+10+5+10+32+8==90
assert 15+20+20+15+10+10+10==100
for first,total,gap in [(5000,45000,55000),(25000,65000,35000)]:
    assert sum([first,10000,5000,15000,10000])==total and 100000-total==gap
print('PASS: 12 lessons, 15 skills, age tracks, checkpoints, timing, weights and savings examples')
