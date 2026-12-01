S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
src=open(S+'gen2.py').read(); exec(src[:src.index('P={}')])
LOGO='file://'+S+'logo.png'
AMEIXA,SALVIA,PESSEGO,ROSE,VINHO='#9B506E','#D1DCCC','#F4C3BE','#B36978','#421E28'
def sparkle(css,c,s):
    return f'<svg class="a" viewBox="0 0 100 100" style="{css};width:{s}px;height:{s}px;z-index:9"><path d="M50 0 C54 38 62 46 100 50 C62 54 54 62 50 100 C46 62 38 54 0 50 C38 46 46 38 50 0Z" fill="{c}"/></svg>'
arrow=f'<svg viewBox="0 0 120 130" style="flex:none;width:90px;height:100px;overflow:visible"><path d="M70 8 C 10 20, 0 90, 70 112" fill="none" stroke="{VINHO}" stroke-width="6" stroke-linecap="round"/><path d="M44 96 L72 113 L50 128" fill="none" stroke="{VINHO}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def capa(f,W,left,top,pos,veil,sp1,sp2,align='left'):
    anchor=f'top:{pos}px' if pos<700 else f'bottom:{1350-pos}px'
    al='center' if align=='center' else 'flex-start'
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div id="post">
<img src="file://{S}capas/{f}.jpg" style="position:absolute;width:{W}px;left:{left}px;top:{top}px;filter:saturate(.92) brightness(1.02)">
<div class="a" style="inset:0;background:{PESSEGO};mix-blend-mode:soft-light;opacity:.45"></div>
<div class="a" style="inset:0;background:{veil}"></div>
<div class="a P" style="left:0;right:0;top:46px;text-align:center;font-size:22px;letter-spacing:.14em;color:{VINHO};z-index:8"><b>DRA. MARIANA AQUINO</b> · PSIQUIATRIA INFANTIL</div>
{sparkle(sp1,PESSEGO,80)}{sparkle(sp2,SALVIA,42)}
<div class="a" style="left:90px;right:90px;{anchor};z-index:7;display:flex;flex-direction:column;align-items:{al};text-align:{align};color:{VINHO};text-shadow:0 0 22px rgba(255,250,246,.9)">
 <div class="R" style="font-size:96px;line-height:1;-webkit-text-stroke:1.6px {VINHO}">Tem coisa que<br>eu prescrevo</div>
 <div class="R" style="font-size:74px;line-height:1.05;margin-top:8px;-webkit-text-stroke:1.2px {VINHO}">e não tem na&nbsp;<span class="C" style="margin-left:18px;font-size:100px;color:{AMEIXA};-webkit-text-stroke:1.2px {AMEIXA}">farmácia.</span></div>
 <svg viewBox="0 0 300 14" style="width:300px;height:14px;margin:14px 0 4px"><path d="M4 9 C 70 3, 150 12, 296 5" fill="none" stroke="{ROSE}" stroke-width="7" stroke-linecap="round"/></svg>
 <div style="display:flex;align-items:center;gap:14px">{arrow}<div class="P" style="font-size:34px;font-weight:700">10 receitas para a rotina da família</div></div>
</div>
<div class="a" style="left:0;right:0;bottom:44px;display:flex;justify-content:center;z-index:8"><img src="{LOGO}" style="width:200px"></div>
<div class="tex" style="opacity:.25"></div><div class="grao"></div></div></body></html>'''
TOP='linear-gradient(180deg,rgba(248,240,234,.88) 0%,rgba(248,240,234,.55) 30%,rgba(248,240,234,0) 45%,rgba(248,240,234,0) 82%,rgba(248,240,234,.7) 100%)'
BOT='linear-gradient(0deg,rgba(248,240,234,.95) 0%,rgba(248,240,234,.8) 30%,rgba(248,240,234,0) 52%)'
C=[
 ('18248f14',1560,-470,-60,110,TOP,'left:60px;top:600px','left:150px;top:690px'),
 ('95845775',1560,-430,-80,110,TOP,'left:60px;top:620px','left:150px;top:710px'),
 ('9fd7796b',1300,-120,40,110,TOP,'right:60px;top:600px','right:150px;top:690px'),
 ('5f26b1b8',1500,-380,-60,110,TOP,'right:60px;top:640px','right:150px;top:730px'),
 ('9793ee0b',1180,-60,-120,1170,BOT,'right:60px;top:120px','right:150px;top:200px'),
 ('54de3f55',1200,-70,-80,1170,BOT,'left:60px;top:150px','left:150px;top:230px'),
]
for i,c in enumerate(C,1): open(S+'capas/c%d.html'%i,'w').write(capa(*c))
