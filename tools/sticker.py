# サムネから切り抜き＋白ふちの画像を作る（マスクは mask.swift で作成。座標は750x500の切り出しを2倍した1500x1000）
import os,cv2,numpy as np
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def box(a,b,c,d): return [(a,b),(c,b),(c,d),(a,d)]
P={'boys':('9564601',{
 'outer':[(675,20),(1030,20),(1040,490),(1052,590),(1000,612),(672,612)],
 'trainer':box(30,20,354,602),'top':box(356,20,672,584),'pants':[(400,581),(666,581),(676,700),(715,850),(715,970),(400,970)],
 'bag':[(1050,395),(1390,395),(1470,960),(1080,960),(1050,600)]}),
'girls':('9664601',{
 'outer':[(745,20),(985,20),(1000,250),(1048,385),(1090,505),(1078,540),(1030,524),(1000,502),(988,550),(745,560),(702,536),(694,480),(700,330)],
 'trainer':box(25,20,395,612),
 'top':[(394,20),(688,20),(694,480),(706,520),(740,566),(700,600),(660,625),(394,625)],
 'pants':[(104,541),(298,551),(306,640),(345,970),(55,970),(85,700)],
 'bag':[(772,549),(985,549),(1000,498),(1030,516),(1060,560),(1115,700),(1115,970),(730,970),(760,700)]})}
def clean(im,m,g):
    a=im.astype(int); r,gg,b=a[...,0],a[...,1],a[...,2]
    sh=(r<.56*b)&(gg>.8*b) if g=='boys' else (gg<.9*np.minimum(r,b))&(abs(r-b)<26)
    m=(m>127); k=np.ones((3,3),np.uint8); out=~m
    for _ in range(70 if g=='boys' else 48):   # 外側から影だけを削る
        n=(cv2.dilate(out.astype(np.uint8),k)>0)&(out|sh)
        if (n==out).all(): break
        out=n
    if g=='boys': out|=(r<.5*b)&(gg>.8*b)&(b-r>70)   # 囲まれた影も消す
    m=cv2.morphologyEx((~out).astype(np.uint8)*255,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))
    c,l,st,_=cv2.connectedComponentsWithStats(m)
    for i in range(1,c):
        if st[i,4]<4000: m[l==i]=0
    return m
def sticker(im,m,w,scale,path):
    """im,m は元画像の4倍。w=白ふち（元画像px）、scale=元画像に対する仕上がり倍率"""
    pad=w*4+12
    im=cv2.copyMakeBorder(im,pad,pad,pad,pad,cv2.BORDER_REPLICATE); m=cv2.copyMakeBorder(m,pad,pad,pad,pad,cv2.BORDER_CONSTANT)
    m=cv2.erode(m,np.ones((5,5),np.uint8))
    e=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
    o=cv2.erode(cv2.dilate(m,e(w*4+20)),e(20))
    o=(cv2.GaussianBlur(o,(0,0),6)>127).astype(np.uint8)*255
    for c in cv2.findContours(o,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)[0]:
        if cv2.contourArea(c)<14000: cv2.drawContours(o,[c],-1,255,-1)   # 小さなすき間は白で埋める
    f=cv2.GaussianBlur(m,(0,0),2)[...,None]/255.
    rgb=(im*f+255*(1-f)).astype(np.uint8); o=cv2.GaussianBlur(o,(0,0),1.5)
    ys,xs=np.where(o>8); q=np.dstack([rgb,o])[ys.min():ys.max()+1,xs.min():xs.max()+1]
    i=Image.fromarray(q); i=i.resize((round(i.width/4*scale),round(i.height/4*scale)),Image.LANCZOS); i.save(path); print(os.path.basename(path),i.size)
for g,(n,ps) in P.items():
    im=np.asarray(Image.open(f'{R}/src/{n}_s1.jpg').convert('RGB').crop((130,380,880,880)).resize((3000,2000),Image.LANCZOS))
    m=clean(im,np.asarray(Image.open(f'{R}/src/{n}_mask.png').convert('L')),g)
    sticker(im,m,8,1,f'{R}/images/{g}_fv.png')
    for k,p in ps.items():
        q=np.zeros_like(m); cv2.fillPoly(q,[np.array(p)*2],255)
        sticker(im,cv2.bitwise_and(m,q),7,1.3,f'{R}/images/{g}_{k}.png')
