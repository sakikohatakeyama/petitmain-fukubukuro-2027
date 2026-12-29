# FV＋セット内容（切り抜き・白ふち）。先に tools/sticker.py を実行
import os
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Jost:wght@500&family=Noto+Sans+JP:wght@700&display=swap">'
def img(k,alt): w,h=Image.open(f'{R}/images/{k}.png').size; return f'<img src="images/{k}.png" width="{w//2}" height="{h//2}" alt="{alt}">'
for g,who,top in (('boys','男の子','長袖Tシャツ'),('girls','女の子','チュニック')):
    li=''.join(f'<li><div>{img(f"{g}_{k}",t.replace("<br>",""))}</div><p><i>{i}</i><span>{t}</span></p></li>' for i,(k,t) in enumerate((('outer','リバーシブル<br>アウター'),('trainer','トレーナー'),('top',top),('pants','パンツ'),('bag','ナップサック')),1))
    open(f'{R}/{g}.html','w').write(f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>プティマイン 2027 福袋 {who} 5点セット</title>{F}<link rel="stylesheet" href="item.css"></head>
<body class="{g}"><main class="page"><section class="fv blk" id="fv"><p class="brand">petit main</p>
<h1>2027</h1><div class="row"><p class="fuku">福袋</p><p class="set"><i>{g.upper()}</i>5点セット</p></div>
<div class="kids">{img(g+"_fv",who+"の福袋5点を着まわしたモデル写真")}</div></section>
<section class="items blk" id="set"><h2>セット<br>内容</h2><ol>{li}</ol></section></main></body></html>''')
