# 男の子(J)・女の子(I)の商品ページHTMLを作る
import os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D={
'boys':dict(who='男の子',code='apparel-set-j',sib='girls',items=[
 ('outer','リバーシブル<br>ブルゾン','裏返すと、<br>もう一着ぶん楽しめる。','すっきりしたネイビーと、さわやかなチェック。その日の服に合わせて、着る面を選べます。',['首元までカバーするスタンドネック','ネイビーの胸元に、車のモチーフ'],('チェックの面','ネイビーの面')),
 ('top1','裾チェックの<br>トレーナー','1枚で、<br>重ね着したみたいに。','裾からのぞくチェック柄がポイント。さっと着るだけで、レイヤード風の着こなしになります。',['胸元にフランス語のロゴ','やわらかな綿100％']),
 ('top2','ボーダー<br>長袖Tシャツ','飛行機、車、船。<br>胸に乗り物が3つ。','やさしい色のボーダーに、小さな乗り物の刺しゅう。乗り物が好きな子に着せたい1枚です。',['胸元に乗り物の刺しゅう','やわらかな綿100％']),
 ('pants','ベージュの<br>パンツ','ウエストは総ゴム。<br>よく動く日も、はきやすい。','トップスを選ばないベージュ。福袋の服はもちろん、手持ちの服にも合わせやすい色です。',['アクセントになる配色ステッチ','バックポケットにモチーフワッペン']),
 ('bag','チェックの<br>ナップサック','ブルゾンと、<br>おそろいの柄。','ブルゾンのチェックと同じ柄のナップサック。着替えやタオルを入れて、おでかけのおともに。',['口をきゅっとしぼる巾着タイプ'])],
 looks=['トレーナー<br>＋パンツ','長袖Tシャツ<br>＋パンツ','ブルゾン（チェック）<br>＋トレーナー＋パンツ','ブルゾン（ネイビー）<br>＋トレーナー＋パンツ']),
'girls':dict(who='女の子',code='apparel-set-i',sib='boys',items=[
 ('outer','リバーシブル<br>アウター','裏返すと、<br>もう一着ぶん楽しめる。','ダイヤ柄のキルトと、ふんわりやさしいチェック。その日の服に合わせて、着る面を選べます。',['重ね着しやすいノーカラー','前はスナップボタン'],('チェックの面','白いキルトの面')),
 ('top1','肩フリルの<br>トレーナー','ふわっと広がる<br>肩のフリル。','胸元の「MERCI」は、フランス語で「ありがとう」。どんなボトムスにも合わせやすい形です。',['胸元に「MERCI」の刺しゅう','落ち着いた淡いカラー']),
 ('top2','花柄キャミ<br>チュニック','重ね着に見えて、<br>これ1枚。','お花といちごの柄のキャミソールと、長袖トップスがひとつに。着替えもラクです。',['肩ひものリボンとティアードの裾','後ろの衿ぐりはゴム入りで着替えがスムーズ']),
 ('pants','デニム見え<br>カットパンツ','見た目はデニム、<br>生地はカットソー。','シンプルで着まわしやすい1本。裾にほんのり広がりをつけた、きれいなシルエットです。',['トップスを選ばないブルー','裾が少し広がるシルエット']),
 ('bag','チェックの<br>ナップサック','アウターと、<br>おそろいの柄。','アウターのチェックと同じ柄のナップサック。着替えやタオルを入れて、おでかけのおともに。',['口をきゅっとしぼる巾着タイプ'])],
 looks=['トレーナー<br>＋パンツ','チュニック<br>＋パンツ','アウター（チェック）<br>＋トレーナー＋パンツ','アウター（白キルト）<br>＋チュニック＋パンツ'])}
PRICE='<p class="t">5点そろって</p><p class="n">5,980<i>円</i></p><p class="t">税込・送料込み</p><small>商品代金5,500円（税込）に送料を加えた価格です</small>'
Y={'top1':'62%','top2':'70%','pants':'20%','bag':'60%'}
for g,d in D.items():
    n=lambda s:s.replace('<br>','')
    grid=''.join(f'<figure><div class="ph"><img src="images/{g}_{k}.jpg" style="--y:{Y.get(k,"50%")}" alt=""></div><figcaption><b>{i}</b>{n(t)}</figcaption></figure>' for i,(k,t,*_) in enumerate(d['items'],1))
    items=''
    for i,it in enumerate(d['items'],1):
        k,t,lead,txt,li=it[:5]; wide=k=='outer'
        cls='wide' if wide else ('rev' if i in ((3,5) if g=='boys' else (3,4)) else '')
        ttl=f'<div class="ttl"><span class="no">{i}</span><h3>{t}</h3></div>'
        pic=f'<div class="pic"><img src="images/{g}_{k}.jpg" alt="{n(t)}"></div>'
        faces=f'<div class="faces"><span>{it[5][0]}</span><span>{it[5][1]}</span></div>' if wide else ''
        items+=f'<section class="blk item {cls}" id="item{i}"><div class="top">{ttl+pic if wide else pic+ttl}</div>{faces}<div class="txt"><p class="lead">{lead}</p><p>{txt}</p><ul>{"".join(f"<li>{x}</li>" for x in li)}</ul></div></section>\n'
    L=d['looks']; looks=''.join(f'<figure><img src="images/{g}_pair{r}.jpg" alt=""><figcaption><span>{L[r*2-2]}</span><span>{L[r*2-1]}</span></figcaption></figure>' for r in (1,2))
    s=D[d['sib']]
    html=f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>プティマイン 2027 福袋 {d['who']} 5点セット</title><link rel="stylesheet" href="item.css"></head>
<body class="{g}"><main class="page">
<section class="blk fv" id="fv"><div class="in"><p class="brand">petit main</p><h1><span>2027</span>福袋</h1><p class="who">{d['who']}の5点セット</p><img class="kids" src="images/{g}_all.jpg" alt="{d['who']}の福袋5点を着まわしたモデル写真"></div><div class="price">{PRICE}</div></section>
<section class="blk all" id="all"><h2><b>5</b>点ぜんぶ、<br>この福袋に入っています。</h2><div class="grid">{grid}</div></section>
{items}<section class="blk look" id="look"><h2>届いたその日から、<br>4通りの着まわし。</h2><div class="lg">{looks}</div><p><small>※靴{"・ヘアアクセサリー" if g=="girls" else ""}などは福袋に含まれません。</small></p></section>
<section class="blk size" id="size"><h2>サイズは6つ</h2><table><tr><td>80<i>cm</i></td><td>90<i>cm</i></td><td>100<i>cm</i></td></tr><tr><td>110<i>cm</i></td><td>120<i>cm</i></td><td>130<i>cm</i></td></tr></table><p>お子さまの身長を目安に、お選びください。</p></section>
<section class="blk buy" id="buy"><h2>プティマイン 2027 福袋<br>{d['who']} 5点セット</h2><p class="list">{'／'.join(n(t) for _,t,*_ in d['items'])}</p><div class="price">{PRICE}</div></section>
<section class="blk note" id="note"><h2>ご購入前にご確認ください</h2><ul><li>お使いのパソコンやブラウザの環境により、実際の商品と色味が異なる場合がございます。</li><li>モデル着用商品はイメージのため、実際の商品とはカラーや仕様が異なる場合がございます。</li><li>サイズやカラーの間違いなど、お客様都合による交換・返品は原則として承っておりません。返品の受付条件は、商品ページの「商品詳細」をご確認ください。</li></ul></section>
<a class="blk sib {d['sib']}" id="sib" href="https://item.rakuten.co.jp/babuuu/{s['code']}/"><div class="w"><img src="images/{d['sib']}_top1.jpg" style="height:150px;object-fit:cover;object-position:top" alt=""><b>{s['who']}の福袋も<br>あります<span>{s['who']}の5点セットを見る</span></b></div></a>
</main></body></html>'''
    open(f'{R}/{g}.html','w').write(html)
