# FV＋セット内容（色の面＋大きな数字）。先に tools/cutout.py を実行
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from data import D
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Jost:wght@500&family=Noto+Sans+JP:wght@400;700&display=swap">'
def img(k,alt): w,h=Image.open(f'{R}/images/{k}.png').size; return f'<img src="images/{k}.png" style="width:{w/7.5:.2f}cqw" alt="{alt}">'
Z=(80,90,100,110,120,130)
for g,d in D.items():
    who=d['who']; it=d['items']; n=lambda t:t.replace('<br>','')
    def nb(t):
        for w in ('1枚','タオル','パンツ','ポケット','ノーカラー','「ありがとう」','伸縮性'): t=t.replace(w,f'<span class="nb">{w}</span>')
        return t
    tx=lambda x:f'<div class="tx"><p>{nb(x[2])}</p><p class="mt"><b>素材</b><span>{x[3].replace("／","<br>")}</span></p></div>'
    o=[img(f'{g}_c_outer','リバーシブルアウター')]+([img('boys_c_outer2','リバーシブルアウター（ネイビーの面）')] if g=='boys' else [])
    faces=('チェックの面','ネイビーの面') if g=='boys' else ('チェックの面','キルトの面')
    rows=''.join(f'<li><div class="tile {"r " if i%2 else ""}{"up" if x[0]=="pants" else "up bag" if x[0]=="bag" else ""}"><div class="ph c{i-1}">{img(f"{g}_c_{x[0]}",n(x[1]))}</div><p class="nm"><i>{i}</i>{x[1]}</p></div>{tx(x)}</li>' for i,x in enumerate(it[1:],2))
    tb=''.join(f'<div class="tb"><h3><i>{i}</i>{n(x[1])}</h3>'+('<table><tr><th></th>'+''.join(f'<th>{z}</th>' for z in Z)+'</tr>'+''.join(f'<tr><th>{h}</th>'+''.join(f'<td>{c}</td>' for c in v.split())+'</tr>' for h,v in zip(x[4],x[5]))+'</table>' if x[4] else f'<p>{x[5]}</p>')+'</div>' for i,x in enumerate(it,1))
    size=f'<section class="size blk" id="size"><h2>サイズ</h2><p class="sz"><i>80〜130</i>cm（10cmごと・6サイズ）</p><p class="un">{d["model"]}<br>表の単位はcmです。</p>{tb}<div class="care"><p><b>お洗濯</b><span>1〜4の服は、裏返してネットに入れ、<br>30℃以下で洗ってください。<br>乾燥機は使えません。</span></p><p><b>原産国</b>中国</p></div></section>'
    open(f'{R}/{g}.html','w').write(f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>プティマイン 2027 福袋 {who} 5点セット</title>{F}<link rel="stylesheet" href="item.css"></head>
<body class="{g}"><main class="page"><section class="fv blk" id="fv"><div class="hd"><p>petit main</p><p>{g.upper()}</p></div>
<div class="stage"><h1 aria-label="2027"><span class="c1">2</span><span class="c2">0</span><span class="c3">2</span><span class="c4">7</span></h1><img src="images/{g}_kids.png" alt="{who}の福袋5点を着まわしたモデル写真"></div>
<div class="ttl"><p class="fuku">福袋</p><p class="set"><i>5</i>点セット</p></div></section>
<section class="items blk" id="set"><h2>セット内容</h2><ol><li class="wide"><div class="ph"><b class="c3"></b><b class="c4"></b>{"".join(o)}</div><p class="fc"><span>{faces[0]}</span><span>{faces[1]}</span></p><p class="nm"><i>1</i>リバーシブルアウター</p>{tx(it[0])}</li>{rows}</ol></section>
{size}</main></body></html>''')
