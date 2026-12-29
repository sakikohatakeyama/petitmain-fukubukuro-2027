# item.css を作る。「12u」は375px幅での12px
import os,re
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
c='''*{margin:0;padding:0;box-sizing:border-box}
:root{--red:#D93A12;--gold:#AD8353;--ink:#333}
.boys{--bg:#E9F2F4}.girls{--bg:#F9EDF1}
body{background:#fff;color:var(--ink);font-family:"Noto Sans JP",sans-serif;font-weight:700;-webkit-text-size-adjust:100%}
.page{max-width:430px;margin:0 auto;container-type:inline-size;overflow:hidden;background:#fff}
i{font-style:normal}img,svg{display:block}svg{width:100%;height:auto}
.sc{font-family:Pacifico,cursive;font-weight:400;color:#fff;-webkit-text-stroke:2.4u #444;paint-order:stroke fill;line-height:1.5}
.price{text-align:center;padding:34u 0 40u;color:var(--gold)}
.price h2{font-size:23u;line-height:1.5}
.yen{display:flex;justify-content:center;align-items:flex-end;gap:6u;color:var(--red);margin:8u 0 12u}
.yen span{font-size:22u;line-height:1.25;padding-bottom:10u}
.yen b{font:700 118u/.92 "Barlow Condensed",sans-serif;letter-spacing:-.02em}
.price p{font-size:16u;line-height:1.6}
.band{background:var(--red);color:#fff;text-align:center;font-size:23u;line-height:1.3;padding:16u 0}
.band i{font-size:16u;margin:0 9u;vertical-align:.1em}
.band.g{background:var(--gold)}
.all{background:var(--bg);padding:26u 0 22u}.all img{width:100%}
.ls{list-style:none;padding:20u 21u 6u}
.ls li{display:flex;align-items:baseline;gap:12u;font-size:18u;line-height:1.4;padding:8u 0;border-bottom:1px solid #ccc}
.ls i{font:700 24u/1 "Barlow Condensed",sans-serif;color:var(--red);width:16u;text-align:center}
.it{padding-top:44u}
.ih{display:flex;align-items:center;gap:12u;padding:0 18u 6u;border-bottom:1px solid #999;margin-bottom:12u}
.ih .sc{font-size:35u}
.ih h3{font-size:18u;line-height:1.4}
.it.r .ih{flex-direction:row-reverse}
.fig{background:var(--bg)}
svg text{font:700 14px "Noto Sans JP",sans-serif;fill:var(--ink)}
.fig path{fill:none;stroke:#555;stroke-width:1.1}
.fig circle{fill:var(--red);stroke:#fff;stroke-width:1.4}
.fc,figcaption{display:flex;text-align:center;font-size:14.5u;line-height:1.5}
.fc{background:var(--bg);padding-bottom:10u}
.fc span,figcaption span{width:50%}
.fig+.fc{margin-top:-1px;padding-top:8u}
.off{display:grid;grid-template-columns:1fr 1fr;gap:8u;padding:8u 0 0}.off img{width:100%}
.off img:first-child:nth-last-child(odd){grid-column:1/3}
.tx{padding:18u 21u 0;font-weight:400;font-size:16u;line-height:1.8;color:#2b2b2b;line-break:strict;text-wrap:pretty}
.tx h4{font-size:23u;line-height:1.4;color:var(--red);margin-bottom:6u;font-weight:700}
.mt{font-size:13.5u;line-height:1.65;margin-top:8u;display:flex;gap:11u}
.mt b,.care b{font-weight:700;flex:none;color:var(--gold)}
.nb{white-space:nowrap}
.look{padding:56u 0 40u;text-align:center}
.look .sc{font-size:44u}
.look h2{font-size:23u;line-height:1.4;margin-bottom:16u}
.look figure{margin-bottom:22u}
.pr{background:var(--bg);padding:20u 0 12u;display:flex;justify-content:center}
figcaption{padding-top:9u}
.un{font-weight:400;font-size:13.5u;line-height:1.7;color:#2b2b2b}
.sz{padding:24u 18u 44u}
.sz .big{font-size:18u;line-height:1.3}.sz .big i{font:700 44u/1 "Barlow Condensed",sans-serif;color:var(--gold);margin-right:4u}
.tb{margin-top:24u}
.tb h3{font-size:17u;line-height:1.3;margin-bottom:7u;display:flex;align-items:baseline;gap:8u}
.tb h3 i{font:700 24u/1 "Barlow Condensed",sans-serif;color:var(--red)}
.tb p{font-size:16u;font-weight:400}
table{width:100%;border-collapse:collapse;table-layout:fixed;font:500 14u/1.2 Jost,"Noto Sans JP",sans-serif;text-align:center;color:#2b2b2b}
table th:first-child{width:66u;text-align:left;padding-left:7u;font:700 13u/1.2 "Noto Sans JP",sans-serif}
tr:first-child th{background:#F3ECE3;font-weight:500}
td,th{padding:8.5u 0;border-bottom:1px solid #D9CBB9;white-space:nowrap}
.note{background:var(--red);padding:26u 15u 18u}
.note h2{color:#fff;text-align:center;font-size:21u;line-height:1.4;letter-spacing:.04em}
.note div{background:#fff;border-radius:5u;margin-top:18u;padding:22u 20u 26u}
.note h3{color:var(--red);text-align:center;font-size:19u;line-height:1.4;padding-bottom:12u;border-bottom:1.5px solid var(--red)}
.note p{font-weight:400;font-size:15u;line-height:1.7;margin-top:14u;padding-left:1em;text-indent:-1em;color:#2b2b2b;line-break:strict}
'''
open(f'{R}/item.css','w').write(re.sub(r'(?<![\w#])(\d*\.?\d+)u\b',lambda m:f'{float(m[1])/3.75:.3f}cqw',c))
