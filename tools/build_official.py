# 公式写真版。ダウンロードフォルダ（ページ保存した「_files」フォルダの中も可）から写真を拾って作る
# 使い方: python3 tools/build_official.py [写真を探すフォルダ] [出力先]
import os,sys,re
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC=sys.argv[1] if len(sys.argv)>1 else os.path.expanduser('~/Downloads'); OUT=sys.argv[2] if len(sys.argv)>2 else R
D={'boys':('9564601','男の子',1,[('リバーシブルアウター',14,12),('トレーナー',17),('長袖Tシャツ',22),('パンツ',27),('ナップサック',32)]),
   'girls':('9664601','女の子',1,[('リバーシブルアウター',11,13),('トレーナー',16),('チュニック',21),('パンツ',26),('ナップサック',31)])}
want={f'{n}_{i}' for n,_,f,s in D.values() for i in [f]+[x for t in s for x in t[1:]]}; got={}
for d,_,fs in os.walk(SRC):
    for f in fs:
        m=re.match(r'(9[56]64601_\d+)(?: ?\(\d+\))?\.(jpe?g|png|webp)$',f)
        if m and m[1] in want:
            try: im=Image.open(os.path.join(d,f)).convert('RGB')
            except Exception: continue
            if im.width>=1000: got.setdefault(m[1],im)
if want-got.keys(): sys.exit('足りない写真: '+' '.join(sorted(want-got.keys())))
head=re.search(r"^F='(.*)'$",open(f'{R}/tools/build.py').read(),re.M)[1]
os.makedirs(f'{OUT}/images',exist_ok=True)
def put(k,w): im=got[k].copy(); im.thumbnail((w,w),Image.LANCZOS); im.save(f'{OUT}/images/{k}.jpg',quality=90,subsampling=0); return f'images/{k}.jpg'
for g,(n,who,fv,items) in D.items():
    li=''
    for i,(t,*ks) in enumerate(items,1):
        li+=f'<li{" class=two" if len(ks)>1 else ""}><div>'+''.join(f'<img src="{put(f"{n}_{k}",800)}" alt="{t}">' for k in ks)+f'</div><p><i>{i}</i>{t}</p></li>'
    open(f'{OUT}/{g}.html','w').write(f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>プティマイン 2027 福袋 {who} 5点セット</title>{head}<link rel="stylesheet" href="item.css"></head>
<body class="{g}"><main class="fv big blk" id="fv"><div class="tx"><p class="brand">petit main</p>
<h1><span>2027</span></h1><div class="row"><p class="fuku">福袋</p><p class="set"><i>{g.upper()}</i>5点セット</p></div></div>
<img src="{put(f'{n}_{fv}',1290)}" alt="{who}の福袋を着たモデル写真"></main>
<section class="set-list photo blk" id="set"><h2>セット内容</h2><ol>{li}</ol></section></body></html>''')
print('ok',OUT)
