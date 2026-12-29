# LPを作る。先に tools/cutout.py。公式写真が「ダウンロード」か src/official にあれば、商品ごとに写真の列を足す
import json,os,re,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from data import D,H,LOOK
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M=json.load(open(f'{R}/tools/meta.json')); Z=(80,90,100,110,120,130); N={'boys':'9564601','girls':'9664601'}
F='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Jost:wght@500&family=Noto+Sans+JP:wght@400;700&display=swap">'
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
    bg=f'<rect width="375" height="{Ht}" fill="var(--c{c})"/>'+(f'<rect x="187.5" width="187.5" height="{Ht}" fill="var(--c4)"/>' if two else '')
    ln=''
    for (px,py),side,ly,tx in calls:
        b,x0,y0,s=next((q for q in boxes if q[0][0]-3<=px<=q[0][2]+3 and q[0][1]-3<=py<=q[0][3]+3),boxes[0]); X,Y=x0+(px-b[0])*s,y0+(py-b[1])*s
        ls=tx.split('|'); W=max(sum(.62 if ord(ch)<128 else 1 for ch in l) for l in ls)*14
        a,an=(16,'start') if side=='L' else (359,'end'); e=a+W if side=='L' else a-W; by=ly+6
        ln+=f'<path d="M{e if two else a:.0f} {by}H{a if two else e:.0f}L{X:.0f} {Y:.0f}"/><circle cx="{X:.0f}" cy="{Y:.0f}" r="3.4"/>'
        ln+=''.join(f'<text x="{a}" y="{ly-(len(ls)-1-j)*18}" text-anchor="{an}">{l}</text>' for j,l in enumerate(ls))
    return f'<svg viewBox="0 0 375 {Ht}" role="img" aria-label="{name}">{bg}{ims}{ln}</svg>'
def nb(t):
    for w in ('1枚','タオル','パンツ','ポケット','ノーカラー','「ありがとう」','伸縮性','ポイント','着替え'): t=t.replace(w,f'<span class="nb">{w}</span>')
    return t
for g,d in D.items():
    who=d['who']; n=lambda t:t.replace('<br>','')
    kids=f'<img src="images/{g}_kids.png" alt="{who}の福袋5点を着まわしたモデル写真">'
    lst=''.join(f'<li><i>{i}</i>{n(x[1])}</li>' for i,x in enumerate(d['items'],1))
    its=''
    for i,x in enumerate(d['items'],1):
        ttl,calls,ids=H[g][x[0]]; name=n(x[1]); c=(3,1,2,3,4)[i-1]
        fc='<p class="fc"><span>チェックの面</span><span>'+('ネイビーの面' if g=='boys' else 'キルトの面')+'</span></p>' if i==1 else ''
        its+=f'<section class="it blk" id="item{i}"><div class="ih"><i>{i}</i><div><p>{name}</p><h2>{ttl}</h2></div></div>{fig(g,x[0],c,calls,name)}{fc}{photos(g,ids,name)}<div class="tx"><p>{nb(x[2])}</p><p class="mt"><b>素材</b><span>{x[3].replace("／","<br>")}</span></p></div></section>\n'
    L=LOOK[g]
    look=''.join(f'<figure><div class="pr"><b class="c{r*2-1}"></b><b class="c{r*2}"></b><img src="images/{g}_pair{r}.png" style="width:{size(f"{g}_pair{r}")[0]/7.5:.2f}cqw" alt=""></div><figcaption><span>{L[r*2-2]}</span><span>{L[r*2-1]}</span></figcaption></figure>' for r in (1,2))
    tb=''.join(f'<div class="tb"><h3><i>{i}</i>{n(x[1])}</h3>'+('<table><tr><th></th>'+''.join(f'<th>{z}</th>' for z in Z)+'</tr>'+''.join(f'<tr><th>{h}</th>'+''.join(f'<td>{c}</td>' for c in v.split())+'</tr>' for h,v in zip(x[4],x[5]))+'</table>' if x[4] else f'<p>{x[5]}</p>')+'</div>' for i,x in enumerate(d['items'],1))
    open(f'{R}/{g}.html','w').write(f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>プティマイン 2027 福袋 {who} 5点セット</title>{F}<link rel="stylesheet" href="item.css"></head>
<body class="{g}"><main class="page"><section class="fv blk" id="fv"><div class="hd"><p>petit main</p><p>{g.upper()}</p></div>
<div class="stage"><h1 aria-label="2027"><span class="c1">2</span><span class="c2">0</span><span class="c3">2</span><span class="c4">7</span></h1>{kids}</div>
<div class="ttl"><p class="fuku">福袋</p><p class="set"><i>5</i>点セット</p></div></section>
<section class="lead blk" id="lead"><h2>アウターから<br>バッグまで、<br>まるごと届く。</h2><ol>{lst}</ol></section>
{its}<section class="look blk" id="look"><h2>5点で、<br>4通りの着まわし。</h2>{look}<p class="un">※靴{"・ヘアアクセサリー" if g=="girls" else ""}などは福袋に含まれません。</p></section>
<section class="size blk" id="size"><h2>サイズ</h2><p class="sz"><i>80〜130</i>cm（10cmごと・6サイズ）</p><p class="un">{d["model"]}<br>表の単位はcmです。</p>{tb}<div class="care"><p><b>お洗濯</b><span>1〜4の服は、裏返してネットに入れ、<br>30℃以下で洗ってください。<br>乾燥機は使えません。</span></p><p><b>原産国</b>中国</p></div></section></main></body></html>''')
print('公式写真:',len(OFF),'枚')
