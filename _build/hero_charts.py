"""Source for the self-hosted dashboard images in /images/hero/ (tj-*-v1-{800,1400,2200}.jpg).

Writes three SVGs (margin-sales, roas-labels, feed-health) into the current directory. Rendered on macOS with
  qlmanage -t -s 2400 -o . X.svg && sips --cropToHeightWidth 1350 2400 X.svg.png --out X-full.png
then resized with sips to 800/1400/2200 JPGs. Bump -v1 in the filename when an image changes (/images is
cached immutably). Decorative only: the figures are illustrative, not client data.
"""
import math, random
W,H=2400,1350
TEAL='#2fb5b0'; PINK='#e58aa8'; GREY='#8b93a1'; DIM='#5d6572'
def esc(s): return s.replace('&','&amp;')
def gear(x,y,c='#6b7280'):
    return f'<g transform="translate({x},{y})" fill="none" stroke="{c}" stroke-width="5"><circle r="13"/><circle r="5" fill="{c}"/></g>'
def panel(x0,y0,w,h,title,bars,line,ylabels,rlabels,xlabels,legend,blur,ann=None):
    o=[f'<g filter="url(#b{blur})">']
    o.append(f'<text x="{x0}" y="{y0}" font-size="38" font-weight="800" fill="{DIM}" letter-spacing="2">{esc(title)}</text>')
    o.append(gear(x0+w-210,y0-12)+f'<text x="{x0+w-180}" y="{y0}" font-size="34" font-weight="800" fill="{DIM}" letter-spacing="2">OPTIONS</text>')
    top=y0+80; bot=y0+h-150; ch=bot-top; left=x0+90; right=x0+w-120; cw=right-left
    for i,l in enumerate(ylabels):
        yy=bot-ch*i/(len(ylabels)-1)
        o.append(f'<text x="{x0}" y="{yy+12}" font-size="30" font-weight="700" fill="{DIM}">{l}</text>')
        o.append(f'<line x1="{left}" x2="{right}" y1="{yy}" y2="{yy}" stroke="#1d222a" stroke-width="2"/>')
    for i,l in enumerate(rlabels):
        yy=bot-ch*i/(len(rlabels)-1)
        o.append(f'<text x="{right+30}" y="{yy+12}" font-size="32" font-weight="800" fill="{PINK}" fill-opacity=".85">{l}</text>')
    n=len(bars); bw=cw/n
    for i,v in enumerate(bars):
        bh=ch*v; o.append(f'<rect x="{left+i*bw+3}" y="{bot-bh}" width="{bw-6}" height="{bh}" fill="url(#gt)"/>')
    pts=' '.join(f'{left+(i+.5)*cw/len(line):.1f},{bot-ch*v:.1f}' for i,v in enumerate(line))
    o.append(f'<polyline points="{pts}" fill="none" stroke="{PINK}" stroke-width="5" stroke-linejoin="round" stroke-opacity=".9"/>')
    for i,l in enumerate(xlabels):
        xx=left+cw*i/(len(xlabels)-1)
        o.append(f'<text x="{xx}" y="{bot+50}" font-size="30" font-weight="700" fill="{DIM}" text-anchor="middle">{esc(l)}</text>')
    lx=left+cw*0.18
    o.append(f'<circle cx="{lx}" cy="{bot+112}" r="12" fill="{TEAL}"/><text x="{lx+26}" y="{bot+123}" font-size="31" font-weight="600" fill="{GREY}">{esc(legend[0])}</text>')
    o.append(f'<line x1="{lx+420}" x2="{lx+470}" y1="{bot+112}" y2="{bot+112}" stroke="{PINK}" stroke-width="6"/><text x="{lx+488}" y="{bot+123}" font-size="31" font-weight="600" fill="{GREY}">{esc(legend[1])}</text>')
    if ann:
        ax=left+cw*ann[0]
        o.append(f'<line x1="{ax}" x2="{ax}" y1="{top}" y2="{bot}" stroke="{GREY}" stroke-width="3" stroke-dasharray="10 9"/>')
        o.append(f'<text x="{ax+22}" y="{top+44}" font-size="32" font-weight="700" fill="#7fb7d8">{esc(ann[1])}</text>')
    o.append('</g>'); return ''.join(o)
def svg(head, p1, p2):
    defs=f'''<defs><linearGradient id="gt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{TEAL}" stop-opacity=".95"/><stop offset="1" stop-color="{TEAL}" stop-opacity=".55"/></linearGradient>
<filter id="b0"><feGaussianBlur stdDeviation="0.6"/></filter><filter id="b1"><feGaussianBlur stdDeviation="2.2"/></filter><filter id="b2"><feGaussianBlur stdDeviation="4.5"/></filter>
<radialGradient id="vg" cx="62%" cy="45%" r="75%"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".78"/></radialGradient>
<radialGradient id="glow" cx="70%" cy="40%" r="60%"><stop offset="0" stop-color="#16303a" stop-opacity=".55"/><stop offset="1" stop-color="#0a0c10" stop-opacity="0"/></radialGradient></defs>'''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{W}" viewBox="0 {-(W-H)//2} {W} {W}" font-family="Helvetica Neue,Helvetica,Arial,sans-serif">{defs}'
            f'<rect width="{W}" height="{H}" fill="#0b0d11"/><rect width="{W}" height="{H}" fill="url(#glow)"/>'
            f'<g filter="url(#b2)"><text x="70" y="110" font-size="64" font-weight="900" fill="#2a2f37" letter-spacing="1">{esc(head)}</text>'
            f'<path d="M{70+len(head)*40} 70 l26 26 l26 -26" fill="none" stroke="#2a2f37" stroke-width="9"/></g>'
            f'<g filter="url(#b1)"><rect x="2150" y="62" width="52" height="40" rx="5" fill="none" stroke="#39414c" stroke-width="5"/><circle cx="2290" cy="82" r="22" fill="none" stroke="#39414c" stroke-width="5"/></g>'
            + p1 + p2 + f'<rect width="{W}" height="{H}" fill="url(#vg)"/></svg>')
rnd=random.Random(7)
def pareto(n,k=0.17,floor=.03): return [max(floor, .92*math.exp(-k*i)*(0.9+0.2*rnd.random())) for i in range(n)]
def smooth(vals):
    return [ (vals[max(0,i-1)]+2*vals[i]+vals[min(len(vals)-1,i+1)])/4 for i in range(len(vals))]
# 1 margin vs sales
b=pareto(26,.14); m=smooth([min(.92,.18+.022*i+.05*math.sin(i/2.3)+rnd.uniform(-.03,.03)) for i in range(26)])
b2=[.3,.55,.78,.9,.82,.7,.6,.5,.43,.36,.3,.25,.21,.18,.15,.12,.1,.08,.07,.06,.05,.05,.04,.04]
m2=smooth([.12,.2,.28,.33,.36,.38,.4,.41,.42,.42,.41,.42,.43,.42,.4,.42,.43,.41,.4,.42,.41,.36,.3,.2])
open('margin-sales.svg','w').write(svg('SALES VS MARGIN: LAST 30 DAYS',
  panel(80,240,1060,1040,'REVENUE BY PRODUCT TYPE',b,m,['0','£10K','£20K','£30K','£40K'],['0%','20%','40%','60%'],['Tents','Jackets','Boots','Packs','Stoves','Lights'],['Revenue','Gross margin %'],2),
  panel(1250,240,1080,1040,'UNITS SOLD BY MARGIN BAND',b2,m2,['0','2K','4K','6K','8K'],['0%','2%','4%','6%','8%'],['0%','10%','20%','30%','40%','50%'],['Units sold','Conversion rate'],0,ann=(.22,'Median margin: 11.2%'))))
# 2 ROAS by custom label
b=[.82,.74,.66,.6,.52,.47,.4,.36,.3,.27,.22,.19,.16,.14,.12,.1]
m=smooth([.62,.6,.58,.55,.5,.52,.47,.44,.41,.38,.36,.31,.28,.26,.22,.2])
b2=pareto(22,.12); m2=smooth([.25+.025*i+rnd.uniform(-.03,.03) for i in range(22)])
open('roas-labels.svg','w').write(svg('ROAS BY CUSTOM LABEL: LAST 14 DAYS',
  panel(80,240,1060,1040,'SPEND BY CUSTOM LABEL',b,m,['0','£2K','£4K','£6K','£8K'],['0x','2x','4x','6x'],['best_seller','high_margin','core','clearance','new_in'],['Spend','ROAS'],2),
  panel(1250,240,1080,1040,'ROAS VS PRICE POSITION',b2,m2,['0','5K','10K','15K','20K'],['0x','2x','4x','6x','8x'],['-20%','-10%','0','+10%','+20%'],['Clicks','ROAS'],0,ann=(.5,'Benchmark price'))))
# 3 feed health vs clicks
b=[.2,.24,.28,.33,.36,.42,.47,.52,.58,.62,.67,.7,.74,.78,.8,.83,.85,.86,.88,.9]
m=smooth([.35,.38,.44,.5,.55,.6,.66,.7,.74,.78,.8,.82,.85,.87,.88,.9,.91,.92,.93,.94])
b2=[.12,.13,.12,.14,.18,.27,.38,.47,.55,.6,.64,.67,.7,.72,.73,.75,.76,.78,.79,.8,.8,.82,.83,.84]; m2=smooth([.45,.46,.45,.47,.6,.78,.86,.9,.91,.92,.92,.93,.93,.94,.94,.94,.95,.95,.95,.95,.96,.96,.96,.96])
open('feed-health.svg','w').write(svg('FEED HEALTH VS CLICKS: LAST 90 DAYS',
  panel(80,240,1060,1040,'CLICKS BY WEEK',b,m,['0','3K','6K','9K','12K'],['0','25','50','75','100'],['Wk 1','Wk 4','Wk 8','Wk 12'],['Clicks','Feed health score'],2),
  panel(1250,240,1080,1040,'APPROVALS VS IMPRESSIONS',b2,m2,['0','10K','20K','30K','40K'],['0%','20%','40%','60%','80%'],['Day 0','5','10','15','20','25'],['Impressions','Products approved'],0,ann=(.17,'Feed fixed'))))
