# サムネ画像(src)から商品ごとに切り出し、3倍に拡大（モデルの加工はしない）
import os
from PIL import Image, ImageDraw, ImageFilter
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B={'boys':('9564601',{
 'all':(140,385,870,875),
 'outer':(468,392,832,690),
 'top1':(145,392,311,690),
 'top2':(311,392,466,690),
 'pants':(485,655,630,868),
 'bag':(652,560,872,862),
 'pair1':(140,392,484,868),'pair2':(468,392,866,868)}),
 'girls':('9664601',{
 'all':(140,385,870,875),
 'outer':(479,392,842,690),
 'top1':(143,392,328,690),
 'top2':(327,392,482,690),
 'pants':(146,640,326,868),
 'bag':(545,622,700,822),
 'pair1':(140,392,480,868),'pair2':(479,392,845,868)})}
# 隣のモデルの写り込みを背景色で消す（元画像の座標）
def r(a,b,c,d): return [(a,b),(c,b),(c,d),(a,d)]
ERASE={('boys','pair1'):[r(467,392,484,697)],('boys','pair2'):[r(468,692,478,752),r(468,750,492,868)],
 ('girls','pair2'):[r(479,800,490,868)],('girls','bag'):[r(688,615,700,700)]}
# 背景となじませる側（影の切れ目を消す）
FEATHER={('boys','top1'):'r',('boys','top2'):'l',('boys','pants'):'r',('boys','bag'):'l',
 ('girls','top1'):'r',('girls','top2'):'l',('girls','pants'):'l',('girls','bag'):'r'}
for g,(n,cs) in B.items():
    im=Image.open(f'{R}/src/{n}_s1.jpg').convert('RGB'); bg=im.getpixel((50,600))
    for k,b in cs.items():
        w=im.copy()
        for e in ERASE.get((g,k),[]): ImageDraw.Draw(w).polygon(e,fill=bg)
        c=w.crop(b); s=2 if k=='all' else 3
        c=c.resize((c.width*s,c.height*s),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2.2,70,2))
        f=FEATHER.get((g,k)); W=12
        if f:
            m=Image.new('L',c.size,255); d=ImageDraw.Draw(m)
            for i in range(W): x=i if f=='l' else c.width-1-i; d.line((x,0,x,c.height),fill=int(255*i/W))
            c=Image.composite(c,Image.new('RGB',c.size,bg),m)
        c.save(f'{R}/images/{g}_{k}.jpg',quality=92,subsampling=0)
