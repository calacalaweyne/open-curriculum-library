"""Real photographs. src/photos.txt: id|chapter|title|what you see|Commons file|author|licence. Pictures: src/photos/<id>.jpg"""
import pathlib, re, urllib.parse
from PIL import Image
S = pathlib.Path(__file__).parent/'src'; PHOTO = {}
URL = {'CC0': 'https://creativecommons.org/publicdomain/zero/1.0/'}
for v in ('1.0', '2.0', '2.5', '3.0', '4.0'): URL[f'CC BY {v}'] = f'https://creativecommons.org/licenses/by/{v}/'; URL[f'CC BY-SA {v}'] = f'https://creativecommons.org/licenses/by-sa/{v}/'
for l in (S/'photos.txt').read_text().splitlines():
    if not l or l[0] == '#': continue
    x = l.split('|'); assert len(x) == 7 and x[0] not in PHOTO, l
    assert x[6] in URL or x[6] == 'Public domain', l
    w, h = Image.open(S/'photos'/f'{x[0]}.jpg').size
    PHOTO[x[0]] = dict(ch=x[1], title=x[2], see=x[3], file=x[4], by=x[5], lic=x[6], w=w, h=h, src='https://commons.wikimedia.org/wiki/File:' + urllib.parse.quote(x[4].replace(' ', '_'), safe="(),'!-_."))
def credit(k): return f'{"Photograph" if k[:3] == "ph-" else "Picture"}: {PHOTO[k]["by"]}, {PHOTO[k]["lic"]}.'
def credits_page(where):
    L = ['| Picture | Used in | Author | Licence | Source |', '|---|---|---|---|---|']
    for k, p in sorted(PHOTO.items(), key=lambda z: where(z[0]) + z[1]['title']):
        lic = f'[{p["lic"]}]({URL[p["lic"]]})' if p['lic'] in URL else p['lic']; L.append(f'| {p["title"]} | {where(k)} | {p["by"]} | {lic} | [Original]({p["src"].replace("(", "%28").replace(")", "%29")}) |')
    return '\n'.join(L)
