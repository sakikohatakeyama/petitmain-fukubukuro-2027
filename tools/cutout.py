# サムネから切り抜き（白ふちなし）。マスクは mask.swift で作成。座標は750x500の切り出しを2倍した1500x1000
import json,os,cv2,numpy as np
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def box(a,b,c,d): return [(a,b),(c,b),(c,d),(a,d)]
# K=FVの1人ずつ（形, 横にずらすpx※仕上がり750px基準）  S=セット内容
K={'boys':('9564601',[([(0,0),(358,0),(358,700),(398,850),(398,1000),(0,1000)],-4),([(359,0),(676,0),(676,700),(740,860),(740,1000),(400,1000),(400,700),(359,560)],8),([(677,0),(1036,0),(1040,480),(1054,540),(1054,1000),(735,1000),(735,860),(677,700)],24),([(1037,0),(1500,0),(1500,1000),(1070,1000),(1056,560),(1041,480)],18)]),
 'girls':('9664601',[(box(0,0,395,1000),-10),([(396,0),(690,0),(696,480),(708,520),(742,566),(742,1000),(396,1000)],26),([(691,0),(1500,0),(1500,1000),(743,1000),(743,566),(709,520),(697,480)],32)])}
S={'boys':{'outer':[(677,20),(1036,20),(1036,300),(1040,480),(1054,540),(1054,590),(677,590)],
  'outer2':[(1037,20),(1500,20),(1500,590),(1056,590),(1056,560),(1041,480)],
  'trainer':box(30,20,358,590),'top':box(359,20,676,582),
  'pants':[(400,590),(666,590),(676,700),(715,850),(715,970),(400,970)],
  'bag':[(1056,440),(1480,440),(1480,970),(1075,970)]},
 'girls':{'outer':[(745,20),(1450,20),(1450,545),(743,545),(709,520),(697,480),(700,330)],
  'trainer':box(25,20,395,590),
  'top':[(396,20),(690,20),(696,480),(708,520),(735,560),(735,590),(396,590)],
  'pants':[(104,565),(300,565),(306,640),(345,970),(55,970),(85,700)],
  'bag':[(772,560),(1060,560),(1115,700),(1115,970),(730,970),(760,700)]}}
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
def cut(im,m):
    """ふちに残る元の背景色を、内側の色で置きかえてRGBAにする"""
    m=cv2.erode(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))
    core=cv2.erode(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)))
    _,lab=cv2.distanceTransformWithLabels((core==0).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL)
    ys,xs=np.where(core>0); lut=np.zeros((lab.max()+1,3),np.uint8); lut[lab[ys,xs]]=im[ys,xs]
    fill=cv2.GaussianBlur(lut[lab],(0,0),2); rgb=np.where((core>0)[...,None],im,fill)
    return np.dstack([rgb,cv2.GaussianBlur(m,(0,0),2.2)])
def small(q,s): return Image.fromarray(q).convert('RGBa').resize((round(q.shape[1]/4*s),round(q.shape[0]/4*s)),Image.LANCZOS).convert('RGBA')
META={}
for g,(n,ks) in K.items():
    im=np.asarray(Image.open(f'{R}/src/{n}_s1.jpg').convert('RGB').crop((130,380,880,880)).resize((3000,2000),Image.LANCZOS))
    m=clean(im,np.asarray(Image.open(f'{R}/src/{n}_mask.png').convert('L')),g)
    if g=='boys':   # ナップサックのひもの間と靴の間に残る影
        c=im.astype(int); d=(c[...,1]-c[...,0]>28)&(c[...,0]<125); z=np.zeros_like(d); z[1600:1880,2790:2930]=1; z[1690:1880,2330:2480]=1
        m[cv2.dilate((d&z).astype(np.uint8),np.ones((5,5),np.uint8))>0]=0
    full=cut(im,m)
    def part(p):
        q=np.zeros_like(m); cv2.fillPoly(q,[np.array(p)*2],255); o=full.copy(); o[...,3]=np.minimum(o[...,3],q); return o
    W=Image.new('RGBA',(750,500))
    for p,dx in ks: W.alpha_composite(small(part(p),1).crop((max(0,-dx),0,750-max(0,dx),500)),(max(0,dx),0))
    bb=W.getbbox(); W.crop((0,bb[1],750,bb[3])).save(f'{R}/images/{g}_kids.png'); print(g,bb)
    for k,p in S[g].items():
        o=part(p); ys,xs=np.where(o[...,3]>40); i=small(o[ys.min():ys.max()+1,xs.min():xs.max()+1],1.5); i.save(f'{R}/images/{g}_c_{k}.png')
        META[f'{g}_{k}']=[int(v)//2 for v in (xs.min(),ys.min(),xs.max(),ys.max())]   # 1500x1000の座標
    parts=[(part(p),dx) for p,dx in ks]
    for r,ii in ((1,(0,1)),(2,(2,3) if len(parts)>3 else (2,))):   # 着まわし：2人ずつ
        W=np.zeros_like(full)
        for q,_ in (parts[i] for i in ii): W=np.where(q[...,3:]>W[...,3:],q,W)
        ys,xs=np.where(W[...,3]>40); small(W[ys.min():ys.max()+1,xs.min():xs.max()+1],1.4).save(f'{R}/images/{g}_pair{r}.png')
json.dump(META,open(f'{R}/tools/meta.json','w'))
