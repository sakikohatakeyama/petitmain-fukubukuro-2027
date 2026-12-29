# item.css を作る。「12u」は375px幅での12px
import os,re
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
c='''*{margin:0;padding:0;box-sizing:border-box}
:root{--red:#D93A12;--gold:#AD8353;--ink:#333}
.boys{--bg:#58C0CB}.girls{--bg:#D8BAD2}
body{background:#fff;color:var(--ink);font-family:"Noto Sans JP",sans-serif;font-weight:700;-webkit-text-size-adjust:100%}
.page{max-width:430px;margin:0 auto;container-type:inline-size;overflow:hidden;background:#fff}
i{font-style:normal}img,svg{display:block}svg{width:100%;height:auto}
.sc{font-family:Pacifico,cursive;font-weight:400;color:#fff;-webkit-text-stroke:2.4u #444;paint-order:stroke fill;line-height:1.5}
svg text{font:700 14px "Noto Sans JP",sans-serif;fill:var(--ink)}
.fv{background:var(--bg)}
.ph{position:relative;overflow:hidden;width:100%}
.ph img{position:absolute;width:133.333cqw;max-width:none}

.one{width:160u;height:160u;flex:none}
.price{background:var(--red);color:#fff;text-align:center;padding:30u 0 26u}
.price h2{font-size:23u;line-height:1.4}
.yen{display:flex;justify-content:center;align-items:flex-end;gap:6u;margin-top:8u}
.yen span{font-size:22u;line-height:1.25;padding-bottom:10u}
.yen b{font:700 116u/.92 "Barlow Condensed",sans-serif;letter-spacing:-.02em}
.hd{text-align:center;font-size:25u;line-height:1.4;padding:40u 0 20u}
.hd .sc{display:block;font-size:38u}
.cap{display:flex;padding:9u 0 0;text-align:center;font-size:12.5u;line-height:1.45}
.cap span{width:25%}
ol{list-style:none;padding:10u 20u 20u}
li{display:flex;align-items:center;gap:14u;padding:13u 0;border-bottom:1px solid #D9CBB9}
li i{font:700 42u/1 "Barlow Condensed",sans-serif;color:var(--red);width:22u;text-align:center;flex:none}
li h3{font-size:18.5u;line-height:1.4}
li p{font-weight:400;font-size:14.5u;line-height:1.55;color:#2b2b2b}
ul{list-style:none;padding:0 20u 8u}
ul li{gap:18u;padding:0 0 14u;border:0}
ul li:nth-child(2){flex-direction:row-reverse;justify-content:space-between}
ul li i{display:block;width:auto;text-align:left;margin-bottom:4u}
.sz{padding:0 18u 44u}
table{width:100%;border-collapse:collapse;table-layout:fixed;font:500 14.5u/1.2 Jost,"Noto Sans JP",sans-serif;text-align:center;color:#2b2b2b}
table th:first-child{width:78u;text-align:left;padding-left:5u;font:700 12.5u/1.35 "Noto Sans JP",sans-serif}
tr:first-child th{background:#F3ECE3;font-weight:500}
td,th{padding:8u 0;border-bottom:1px solid #D9CBB9;white-space:nowrap}
.un{font-weight:400;font-size:13.5u;line-height:1.7;margin-top:10u;color:#2b2b2b}
.mt{margin-top:22u;font-weight:400;font-size:13.5u;line-height:1.6;color:#2b2b2b}
.mt p{display:flex;gap:10u;margin-top:7u}
.mt b{width:136u;flex:none;color:var(--ink)}
.note{background:var(--red);padding:24u 15u 18u}
.note h2{color:#fff;text-align:center;font-size:21u;line-height:1.4}
.note div{background:#fff;border-radius:5u;margin-top:16u;padding:8u 18u 22u}
.note p{font-weight:400;font-size:15u;line-height:1.7;margin-top:12u;padding-left:1em;text-indent:-1em;color:#2b2b2b;line-break:strict;text-wrap:pretty;word-break:auto-phrase}
'''
open(f'{R}/item.css','w').write(re.sub(r'(?<![\w#])(\d*\.?\d+)u\b',lambda m:f'{float(m[1])/3.75:.3f}cqw',c))
