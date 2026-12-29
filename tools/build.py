# FV＋セット内容（色の面＋大きな数字）。先に tools/cutout.py を実行
import os
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Jost:wght@500&family=Noto+Sans+JP:wght@700&display=swap">'
def img(k,alt): w,h=Image.open(f'{R}/images/{k}.png').size; return f'<img src="images/{k}.png" style="width:{w/7.5:.2f}cqw" alt="{alt}">'
for g,who,top in (('boys','男の子','長袖<br>Tシャツ'),('girls','女の子','チュニック')):
    o=[img(f'{g}_c_outer','リバーシブルアウター')]+([img('boys_c_outer2','リバーシブルアウター（ネイビーの面）')] if g=='boys' else [])
    rows=''.join(f'<li class="{"r " if i%2 else ""}{"up" if k in ("pants","bag") else ""}"><div class="ph c{c}">{img(f"{g}_c_{k}",t.replace("<br>",""))}</div><p><i>{i}</i>{t}</p></li>' for (i,(k,t)),c in zip(enumerate((('trainer','トレーナー'),('top',top),('pants','パンツ'),('bag','ナップサック')),2),(1,2,3,4)))
    open(f'{R}/{g}.html','w').write(f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>プティマイン 2027 福袋 {who} 5点セット</title>{F}<link rel="stylesheet" href="item.css"></head>
<body class="{g}"><main class="page"><section class="fv blk" id="fv"><div class="hd"><p>petit main</p><p>{g.upper()}</p></div>
<div class="stage"><h1 aria-label="2027"><span class="c1">2</span><span class="c2">0</span><span class="c3">2</span><span class="c4">7</span></h1><img src="images/{g}_kids.png" alt="{who}の福袋5点を着まわしたモデル写真"></div>
<div class="ttl"><p class="fuku">福袋</p><p class="set"><i>5</i>点セット</p></div></section>
<section class="items blk" id="set"><h2>セット内容</h2><ol><li class="wide"><div class="ph"><b class="c3"></b><b class="c4"></b>{"".join(o)}</div><p><i>1</i>リバーシブルアウター</p></li>{rows}</ol></section></main></body></html>''')
