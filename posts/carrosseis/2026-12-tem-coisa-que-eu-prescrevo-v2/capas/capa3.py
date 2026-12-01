import math
S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
src=open(S+'gen2.py').read(); exec(src[:src.index('P={}')])
LOGO='file://'+S+'logo.png'
AMEIXA,SALVIA,PESSEGO,ROSE,VINHO='#9B506E','#D1DCCC','#F4C3BE','#B36978','#421E28'
def ct(c,r):
    return ','.join(f'{math.cos(a/24*6.283)*r*k:.1f}px {math.sin(a/24*6.283)*r*k:.1f}px 0 {c}' for k in (1,.7,.4) for a in range(24))
def sp(css,c,s): return f'<svg class="a" viewBox="0 0 100 100" style="{css};width:{s}px;height:{s}px;z-index:9"><path d="M50 0 C54 38 62 46 100 50 C62 54 54 62 50 100 C46 62 38 54 0 50 C38 46 46 38 50 0Z" fill="{c}"/></svg>'
base=f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div id="post">
<img src="file://{S}capas/9fd7796b.jpg" style="position:absolute;width:1300px;left:-120px;top:VAR_TOP">
<div class="a" style="inset:0;background:{PESSEGO};mix-blend-mode:soft-light;opacity:.45"></div>
<div class="a" style="inset:0;background:linear-gradient(180deg,rgba(248,240,234,.85) 0%,rgba(248,240,234,.4) 30%,rgba(248,240,234,0) 42%,rgba(248,240,234,0) 85%,rgba(248,240,234,.7) 100%)"></div>
<div class="a P" style="left:0;right:0;top:46px;text-align:center;font-size:22px;letter-spacing:.14em;color:{VINHO};z-index:8"><b>DRA. MARIANA AQUINO</b> · PSIQUIATRIA INFANTIL</div>
BODY
<div class="a" style="left:0;right:0;bottom:44px;display:flex;justify-content:center;z-index:8"><img src="{LOGO}" style="width:200px"></div>
<div class="tex" style="opacity:.25"></div><div class="grao"></div></div></body></html>'''
sticker=f'color:{VINHO};-webkit-text-stroke:2px {VINHO};text-shadow:{ct(PESSEGO,22)};line-height:1.05'
A=f'''<div class="a c R" style="left:30px;right:30px;top:110px;font-size:112px;{sticker};z-index:7">Tem coisa que<br>eu prescrevo</div>
<div class="a c R" style="left:30px;right:30px;top:925px;font-size:100px;{sticker};z-index:7">e não tem<br>na farmácia.</div>
{sp('right:70px;top:520px',PESSEGO,80)}{sp('right:160px;top:610px',SALVIA,40)}{sp('left:70px;top:900px',SALVIA,46)}'''
B=f'''<div class="a" style="left:90px;right:90px;top:110px;z-index:7;color:{VINHO};text-shadow:0 0 22px rgba(255,250,246,.9)">
<div class="R" style="font-size:104px;line-height:1;-webkit-text-stroke:1.6px {VINHO}">Tem coisa que<br>eu prescrevo</div>
<div class="R" style="font-size:72px;line-height:1.05;margin-top:8px;white-space:nowrap;-webkit-text-stroke:1.2px {VINHO}">e não tem na<span class="C" style="margin-left:16px;font-size:98px;color:{AMEIXA};-webkit-text-stroke:1.2px {AMEIXA}">farmácia.</span></div>
<svg viewBox="0 0 300 14" style="width:300px;height:14px;margin-top:14px"><path d="M4 9 C 70 3, 150 12, 296 5" fill="none" stroke="{ROSE}" stroke-width="7" stroke-linecap="round"/></svg></div>
<div class="a" style="right:70px;top:930px;width:250px;background:#FBF6EE;transform:rotate(5deg);box-shadow:0 10px 24px rgba(74,28,46,.25);border-top:12px solid {PESSEGO};padding:20px 24px 24px;z-index:8">
<div class="P" style="font-size:16px;letter-spacing:.12em;color:{AMEIXA};font-weight:700">RECEITUÁRIO</div>
<div class="R" style="font-size:54px;color:{VINHO};-webkit-text-stroke:1px {VINHO};margin:6px 0 2px">Rx</div>
<div class="C" style="font-size:38px;color:{VINHO};-webkit-text-stroke:.6px {VINHO};line-height:1.15">rotina, colo,<br>história, presença…</div></div>
{sp('right:70px;top:560px',PESSEGO,80)}{sp('right:160px;top:650px',SALVIA,40)}'''
open(S+'capas/c3a.html','w').write(base.replace('VAR_TOP','10px').replace('BODY',A))
open(S+'capas/c3b.html','w').write(base.replace('VAR_TOP','40px').replace('BODY',B))
