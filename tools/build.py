# FVだけの商品ページを作る（写真はサムネから等倍で切り出し）
import os
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Jost:wght@500&family=Noto+Sans+JP:wght@700&display=swap">'
# セット内容：名前と、元画像での切り出し位置（150px四方＝75px×2で等倍）
SET={'boys':[('リバーシブルアウター',655,500),('トレーナー',160,532),('長袖Tシャツ',313,520),('パンツ',485,672),('ナップサック',692,662)],
'girls':[('リバーシブルアウター',500,505),('トレーナー',162,500),('チュニック',334,530),('パンツ',154,660),('ナップサック',545,645)]}
for g,n,who in (('boys','9564601','男の子'),('girls','9664601','女の子')):
    Image.open(f'{R}/src/{n}_s1.jpg').convert('RGB').crop((140,388,870,880)).save(f'{R}/images/{g}.png')
    im=Image.open(f'{R}/src/{n}_s1.jpg').convert('RGB'); li=''
    for i,(t,x,y) in enumerate(SET[g],1):
        im.crop((x,y,x+150,y+150)).save(f'{R}/images/{g}_{i}.png')
        li+=f'<li><img src="images/{g}_{i}.png" alt=""><i>{i}</i><span>{t}</span></li>'
    open(f'{R}/{g}.html','w').write(f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>プティマイン 2027 福袋 {who} 5点セット</title>{F}<link rel="stylesheet" href="item.css"></head>
<body class="{g}"><main class="fv blk" id="fv"><div class="tx"><p class="brand">petit main</p>
<h1><span>2027</span></h1><div class="row"><p class="fuku">福袋</p><p class="set"><i>{g.upper()}</i>5点セット</p></div></div>
<img src="images/{g}.png" alt="{who}の福袋5点を着まわしたモデル写真"></main>
<section class="set-list blk" id="set"><h2>セット内容</h2><ol>{li}</ol></section></body></html>''')
