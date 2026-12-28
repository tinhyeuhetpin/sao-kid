from fontTools.ttLib import TTFont
from pathlib import Path as P
s='Lương Mai Sao Đổi số lượng Bé vẽ cá Thư mục của em ă â ê ô ơ ư đ '+P('bai.txt').read_text(encoding='utf8')
chars={ord(c) for c in s+s.upper() if c.isalpha()}
for mask in ['baloo-2-*.woff2','be-vietnam-pro-*-400-*.woff2','be-vietnam-pro-*-700-*.woff2']:
    available=set()
    for file in P('hoc-lieu/fonts').glob(mask):
        available.update(TTFont(file).getBestCmap())
    assert chars<=available,chars-available
    print(mask,len(chars),'letters OK')
