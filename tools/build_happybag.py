# LPを作る。先に tools/cutout.py。公式写真が「ダウンロード」か src/official にあれば、商品ごとに写真の列を足す
import json,os,re,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from data import D,H,LOOK
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M=json.load(open(f'{R}/tools/meta.json')); Z=(80,90,100,110,120,130); N={'boys':'9564601','girls':'9664601'}
F='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@700&family=Jost:wght@500&family=Pacifico&family=Zilla+Slab:wght@700&family=Noto+Sans+JP:wght@400;700&display=swap">'
OFF={}
for base in (f'{R}/src/official',os.path.expanduser('~/Downloads')):
    for d,ds,fs in os.walk(base):
        if d.count('/')-base.count('/')>2: ds[:]=[]
        for f in fs:
            m=re.match(r'(9[56]64601_\d+)(?: ?\(\d+\))?\.(jpe?g|png|webp)$',f)
            if m: OFF.setdefault(m[1],os.path.join(d,f))
def photos(g,ids,name):
    ks=[f'{N[g]}_{i}' for i in ids]
    if not all(k in OFF for k in ks): return ''
    for k in ks: im=Image.open(OFF[k]).convert('RGB'); im.thumbnail((900,900)); im.save(f'{R}/images/{k}.jpg',quality=90)
    return '<div class="off">'+''.join(f'<img src="images/{k}.jpg" alt="{name}">' for k in ks)+'</div>'
def size(k): return Image.open(f'{R}/images/{k}.png').size
def fig(g,k,c,calls,name):
    """色の面に切り抜き写真と引き出し線。幅375の座標"""
    two=k=='outer'; up=k in('pants','bag'); boxes=[]; ims=''
    ks=['outer','outer2'] if two and g=='boys' else [k]
    hs=[size(f'{g}_c_{x}')[1]/2 for x in ks]; Ht=round(max(hs)+(92 if two else 26)); Ht=max(Ht,206) if up else Ht
    for i,x in enumerate(ks):
        w,h=(v/2 for v in size(f'{g}_c_{x}')); cx=(97,280)[i] if len(ks)>1 else 187.5
        if g=='girls' and k=='bag': cx=150
        x0,y0=cx-w/2,(0 if up else Ht-h); b=M[f'{g}_{x}']; boxes.append((b,x0,y0,w/(b[2]-b[0])))
        ims+=f'<image href="images/{g}_c_{x}.png" x="{x0:.1f}" y="{y0:.1f}" width="{w}" height="{h}"/>'
    bg=f'<rect width="375" height="{Ht}" fill="var(--bg)"/>'
    ln=''
    for (px,py),side,ly,tx in calls:
        b,x0,y0,s=next((q for q in boxes if q[0][0]-3<=px<=q[0][2]+3 and q[0][1]-3<=py<=q[0][3]+3),boxes[0]); X,Y=x0+(px-b[0])*s,y0+(py-b[1])*s
        ls=tx.split('|'); W=max(sum(.62 if ord(ch)<128 else 1 for ch in l) for l in ls)*14
        a,an=(16,'start') if side=='L' else (359,'end'); e=a+W if side=='L' else a-W; by=ly+6
        ln+=f'<path d="M{e if two else a:.0f} {by}H{a if two else e:.0f}L{X:.0f} {Y:.0f}"/><circle cx="{X:.0f}" cy="{Y:.0f}" r="3.4"/>'
        ln+=''.join(f'<text x="{a}" y="{ly-(len(ls)-1-j)*18}" text-anchor="{an}">{l}</text>' for j,l in enumerate(ls))
    return f'<svg class="fig" viewBox="0 0 375 {Ht}" role="img" aria-label="{name}">{bg}{ims}{ln}</svg>'
def nb(t):
    for w in ('1枚','タオル','パンツ','ポケット','ノーカラー','「ありがとう」','伸縮性','ポイント','着替え'): t=t.replace(w,f'<span class="nb">{w}</span>')
    return t
def fv(g,who):
    kh=size(f'{g}_kids')[1]/2
    return f'''<svg viewBox="0 0 375 536" role="img" aria-label="HAPPY BAG プティマイン 2027 {who}の福袋 5,980円 送料無料"><rect width="375" height="536" fill="var(--bg)"/>
<path id="arc" d="M34 158A205 205 0 0 1 341 158" fill="none"/>
<text style="font:700 56px 'Zilla Slab',serif;letter-spacing:.02em"><textPath href="#arc" startOffset="50%" text-anchor="middle">HAPPY BAG</textPath></text>
<text x="14" y="50" style="font:400 31px Pacifico,cursive;fill:#fff;stroke:#444;stroke-width:2.6;paint-order:stroke">special!</text>
<text x="187.5" y="134" text-anchor="middle" style="font:500 16px Jost,sans-serif;letter-spacing:.06em">petit main 2027</text>
<text x="187.5" y="156" text-anchor="middle" style="font:500 14px Jost,sans-serif;letter-spacing:.06em">80-130cm</text>
<text x="187.5" y="200" text-anchor="middle" style="font-size:35px;letter-spacing:.03em">{who}福袋</text>
<path d="M22 352H353V376H22Z" fill="#8F2106"/>
<clipPath id="in"><path d="M0 0H375V372H0Z"/></clipPath>
<image clip-path="url(#in)" href="images/{g}_kids.png" x="26" y="246" width="323" height="{kh*323/375:.1f}"/>
<path d="M14 362H361L352 524H23Z" fill="#D93A12"/><path d="M316 362H361L352 524H312Z" fill="#C4310D"/><path d="M14 362H361L360.300 374H14.700Z" fill="#B82C09"/>
<circle cx="187.500" cy="436" r="49" fill="#fff"/><circle cx="187.500" cy="436" r="44" fill="none" stroke="#C9A25E" stroke-width="1.500"/>
<text x="187.500" y="458" text-anchor="middle" style="font-size:60px;fill:#D93A12">福</text>
<path d="M98 388C98 548 277 548 277 388" fill="none" stroke="#A67C35" stroke-width="7" stroke-linecap="round"/><path d="M98 388C98 548 277 548 277 388" fill="none" stroke="#EACB8C" stroke-width="5" stroke-linecap="round" stroke-dasharray="4 7"/>
<circle cx="98" cy="386" r="6.500" fill="#F3DDAE"/><circle cx="277" cy="386" r="6.500" fill="#F3DDAE"/>
<circle cx="328" cy="197" r="39" fill="#AD8353"/><text x="328" y="186" text-anchor="middle" style="font-size:13px;fill:#fff">送料無料</text>
<text x="328" y="214" text-anchor="middle" style="font:700 29px 'Barlow Condensed',sans-serif;fill:#fff">5,980<tspan style="font:700 13px 'Noto Sans JP',sans-serif">円</tspan></text></svg>'''
for g,d in D.items():
    who=d['who']; n=lambda t:t.replace('<br>','')
    lst=''.join(f'<li><i>{i}</i>{n(x[1])}</li>' for i,x in enumerate(d['items'],1))
    its=''
    for i,x in enumerate(d['items'],1):
        ttl,calls,ids=H[g][x[0]]; name=n(x[1])
        fc='<p class="fc"><span>チェックの面</span><span>'+('ネイビーの面' if g=='boys' else 'キルトの面')+'</span></p>' if i==1 else ''
        its+=f'<section class="it{"" if i%2 else " r"} blk" id="item{i}"><div class="ih"><p class="sc">item{i}</p><h3>{name}</h3></div>{fig(g,x[0],1,calls,name)}{fc}{photos(g,ids,name)}<div class="tx"><h4>{ttl}</h4><p>{nb(x[2])}</p><p class="mt"><b>素材</b><span>{x[3].replace("／","<br>")}</span></p></div></section>\n'
    L=LOOK[g]
    look=''.join(f'<figure><div class="pr"><img src="images/{g}_pair{r}.png" style="width:{size(f"{g}_pair{r}")[0]/7.5:.2f}cqw" alt=""></div><figcaption><span>{L[r*2-2]}</span><span>{L[r*2-1]}</span></figcaption></figure>' for r in (1,2))
    tb=''.join(f'<div class="tb"><h3><i>{i}</i>{n(x[1])}</h3>'+('<table><tr><th></th>'+''.join(f'<th>{z}</th>' for z in Z)+'</tr>'+''.join(f'<tr><th>{h}</th>'+''.join(f'<td>{c}</td>' for c in v.split())+'</tr>' for h,v in zip(x[4],x[5]))+'</table>' if x[4] else f'<p>{x[5]}</p>')+'</div>' for i,x in enumerate(d['items'],1))
    open(f'{R}/{g}.html','w').write(f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>プティマイン 2027 福袋 {who} 5点セット</title>{F}<link rel="stylesheet" href="item.css"></head>
<body class="{g}"><main class="page"><section class="blk" id="fv">{fv(g,who)}</section>
<section class="price blk" id="price"><h2>中身が見える、5点セット福袋！</h2><div class="yen"><span>送料<br>無料</span><b>5,980</b><span>円</span></div><p>アウターからバッグまで、まるごと届きます！</p></section>
<section class="blk" id="all"><h2 class="band"><i>▼</i>中身をぜんぶご紹介<i>▼</i></h2><div class="all"><img src="images/{g}_kids.png" alt="{who}の福袋5点を着まわしたモデル写真"></div><ol class="ls">{lst}</ol></section>
{its}<section class="look blk" id="look"><p class="sc">style</p><h2>5点で、4通りの着まわし！</h2>{look}<p class="un">※靴{"・ヘアアクセサリー" if g=="girls" else ""}などは福袋に含まれません。</p></section>
<section class="blk" id="size"><h2 class="band g">サイズ</h2><div class="sz"><p class="big"><i>80〜130</i>cm（10cmごと）</p><p class="un">{d["model"]}<br>表の単位はcmです。</p>{tb}</div></section>
<section class="note blk" id="note"><h2>ご購入前に必ずご確認ください</h2><div><h3>福袋のご注文について</h3><p>●数量限定です。なくなり次第、販売を終了します。</p><p>●サイズ間違いなど、お客様のご都合による交換・返品は、原則としてお受けしていません。</p><p>●靴{"・ヘアアクセサリー" if g=="girls" else ""}など、写真の小物は含まれません。</p><p>●服は裏返してネットに入れ、30℃以下で洗ってください。乾燥機は使えません。</p><p>●原産国：中国</p></div></section></main></body></html>''')
print('公式写真:',len(OFF),'枚')
