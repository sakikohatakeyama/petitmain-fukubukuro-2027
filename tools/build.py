# FVだけの商品ページを作る（写真はサムネから等倍で切り出し）
import os
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Jost:wght@500&family=Noto+Sans+JP:wght@700&display=swap">'
for g,n,who in (('boys','9564601','男の子'),('girls','9664601','女の子')):
    Image.open(f'{R}/src/{n}_s1.jpg').convert('RGB').crop((140,388,870,880)).save(f'{R}/images/{g}.png')
    open(f'{R}/{g}.html','w').write(f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>プティマイン 2027 福袋 {who} 5点セット</title>{F}<link rel="stylesheet" href="item.css"></head>
<body class="{g}"><main class="fv blk" id="fv"><div class="tx"><p class="brand">petit main</p>
<h1><span>2027</span></h1><div class="row"><p class="fuku">福袋</p><p class="set"><i>{g.upper()}</i>5点セット</p></div></div>
<img src="images/{g}.png" alt="{who}の福袋5点を着まわしたモデル写真"></main></body></html>''')
