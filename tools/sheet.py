# 確認用：長いページを4列に並べる
import sys
from PIL import Image
for n in('9564601','9664601'):
    a=Image.open(f'納品画像/{n}_lp1.jpg');h=-(-a.height//4);W=Image.new('RGB',(3060,h),'gray')
    for j in range(4):W.paste(a.crop((0,j*h,750,min(a.height,(j+1)*h))),(j*770,0))
    W.resize((W.width*2//3,h*2//3)).save(f'{sys.argv[1]}/s_{n}.png');print(a.size)
