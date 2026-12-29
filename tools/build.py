# 元の写真（サムネ s1.jpg）を加工せず、枠で見せるだけの版。文言は tools/data.py
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from data import D
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); N={'boys':'9564601','girls':'9664601'}
F='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@700&family=Jost:wght@500&family=Noto+Sans+JP:wght@400;700&family=Pacifico&family=Zilla+Slab:wght@700&display=swap">'
X=128   # 元画像1000pxのうち、横128〜878pxを等倍(750px)で見せる
def ph(g,y0,y1,alt):
    return f'<div class="ph" style="height:{(y1-y0)/7.5:.2f}cqw"><img src="images/{N[g]}_s1.jpg" alt="{alt}" style="left:{-X/7.5:.2f}cqw;top:{-y0/7.5:.2f}cqw"></div>'
S={'boys':['裏返して2通りに着られる、中わた入り','裾のチェックで重ね着風。背中にもプリント','胸元に飛行機・車・船の刺しゅう','ウエスト総ゴムで動きやすい','アウターとおそろいのチェック柄'],
 'girls':['裏返して2通りに着られる、中わた入り','「MERCI」の刺しゅうと肩フリル','お花といちご柄の重ね着風','デニム見えで、ウエストはゴム調整つき','アウターとおそろいのチェック柄']}
for g,d in D.items():
    who=d['who']; it=d['items']; n=[x[1].replace('<br>','') for x in it]; b=g=='boys'
    li=lambda i:f'<li><i>{i+1}</i><div><h3>{n[i]}</h3><p>{S[g][i]}</p></div></li>'
    cap=[n[1],n[2],'アウター<br>チェックの面','アウター<br>'+('ネイビーの面' if b else 'キルトの面')]
    row=lambda h,v:f'<tr><th>{h}</th>'+''.join(f'<td>{c}</td>' for c in v.split())+'</tr>'
    P=it[3][5]
    t='<table><tr><th></th>'+''.join(f'<th>{z}</th>' for z in range(80,140,10))+'</tr>'+row('アウター<br>着丈',it[0][5][0])+row('トレーナー<br>'+('着丈' if b else '前着丈'),it[1][5][0])+row(('Tシャツ' if b else 'チュニック')+'<br>着丈',it[2][5][0])+row('パンツ<br>ウエスト',P[0])+row('パンツ<br>股下',P[2])+'</table>'
    mt=''.join(f'<p><b>{n[i]}</b><span>{it[i][3].replace("／","<br>")}</span></p>' for i in range(5))
    tx="font:500 16px Jost,sans-serif;letter-spacing:.06em"
    open(f'{R}/{g}.html','w').write(f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>プティマイン 2027 福袋 {who} 5点セット</title>{F}<link rel="stylesheet" href="item.css"></head>
<body class="{g}"><main class="page"><section class="fv blk" id="fv"><svg viewBox="0 0 375 226" role="img" aria-label="HAPPY BAG petit main 2027 {who}福袋">
<path id="arc" d="M34 158A205 205 0 0 1 341 158" fill="none"/><text style="font:700 56px 'Zilla Slab',serif;letter-spacing:.02em"><textPath href="#arc" startOffset="50%" text-anchor="middle">HAPPY BAG</textPath></text>
<text x="14" y="50" style="font:400 31px Pacifico,cursive;fill:#fff;stroke:#444;stroke-width:2.6;paint-order:stroke">special!</text>
<text x="187.5" y="136" text-anchor="middle" style="{tx}">petit main 2027</text><text x="187.5" y="158" text-anchor="middle" style="{tx};font-size:14px">80-130cm</text>
<text x="187.5" y="205" text-anchor="middle" style="font-size:38px;letter-spacing:.03em">{who}福袋</text></svg>{ph(g,376,882,f"{who}の福袋5点を着まわしたモデル写真")}</section>
<section class="bag blk" id="price"><svg viewBox="0 0 375 128" aria-hidden="true"><path d="M0 0H375V13H0Z" fill="#B82C09"/><circle cx="187.5" cy="66" r="42" fill="#fff"/><circle cx="187.5" cy="66" r="37.5" fill="none" stroke="#C9A25E" stroke-width="1.5"/><text x="187.5" y="85" text-anchor="middle" style="font-size:52px;fill:#D93A12">福</text>
<path id="r" d="M92 28C92 152 283 152 283 28" fill="none" stroke="#A67C35" stroke-width="7" stroke-linecap="round"/><path d="M92 28C92 152 283 152 283 28" fill="none" stroke="#EACB8C" stroke-width="5" stroke-linecap="round" stroke-dasharray="4 7"/><circle cx="92" cy="26" r="6.5" fill="#F3DDAE"/><circle cx="283" cy="26" r="6.5" fill="#F3DDAE"/></svg>
<h2>中身が見える、5点セット！</h2><div class="yen"><span>送料<br>無料</span><b>5,980</b><span>円</span></div></section>
<section class="blk" id="set"><h2 class="hd"><span class="sc">5 items</span>セット内容</h2>{ph(g,384,(690 if b else 700),"トップスとアウター")}<div class="cap">{"".join(f"<span>{c}</span>" for c in cap)}</div><ol>{li(0)}{li(1)}{li(2)}</ol>
{ph(g,(640 if b else 632),876,"パンツとナップサック")}<ol>{li(3)}{li(4)}</ol></section>
<section class="sz blk" id="size"><h2 class="hd"><span class="sc">size</span>サイズ・素材</h2>{t}<p class="un">単位はcm。ナップサックは縦39×横35cmです。<br>{d["model"]}</p><div class="mt">{mt}</div></section>
<section class="note blk" id="note"><h2>ご購入前にご確認ください</h2><div><p>●数量限定です。なくなり次第、販売を終了します。</p><p>●お客様のご都合による交換・返品は、原則としてお受けしていません。</p><p>●靴{"・ヘアアクセサリー" if not b else ""}など、写真の小物は含まれません。</p></div></section></main></body></html>''')
