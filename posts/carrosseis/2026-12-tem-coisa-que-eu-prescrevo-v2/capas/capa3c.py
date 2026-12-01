S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
src=open(S+'gen2.py').read(); exec(src[:src.index('P={}')])
LOGO='file://'+S+'logo.png'
AMEIXA,SALVIA,PESSEGO,ROSE,VINHO='#9B506E','#D1DCCC','#F4C3BE','#B36978','#421E28'
def sp(css,c,s): return f'<svg class="a" viewBox="0 0 100 100" style="{css};width:{s}px;height:{s}px;z-index:9"><path d="M50 0 C54 38 62 46 100 50 C62 54 54 62 50 100 C46 62 38 54 0 50 C38 46 46 38 50 0Z" fill="{c}"/></svg>'
h=page('creme',f'''
<div class="a P" style="left:80px;top:70px;font-size:22px;letter-spacing:.14em;color:{VINHO}"><b>DRA. MARIANA AQUINO</b> · PSIQUIATRIA INFANTIL</div>
<div class="a" style="left:75px;right:60px;top:130px;color:{VINHO}">
 <div class="R" style="font-size:128px;line-height:.98;-webkit-text-stroke:2px {VINHO}">Tem coisa<br>que eu<br>prescrevo</div>
</div>
<div class="a" style="left:80px;top:560px;width:430px;color:{VINHO}">
 <div class="R" style="font-size:72px;line-height:1.02;-webkit-text-stroke:1.2px {VINHO}">e não tem na</div>
 <div class="C" style="font-size:112px;line-height:1.05;color:{AMEIXA};-webkit-text-stroke:1.5px {AMEIXA}">farmácia.</div>
 <svg viewBox="0 0 300 14" style="width:280px;height:14px;margin-top:10px"><path d="M4 9 C 70 3, 150 12, 296 5" fill="none" stroke="{ROSE}" stroke-width="7" stroke-linecap="round"/></svg>
</div>
<div class="a" style="right:60px;top:520px;width:500px;height:720px;border-radius:250px 250px 28px 28px;background:{PESSEGO};transform:translate(18px,18px)"></div>
<div class="ph" style="right:60px;top:520px;width:500px;height:720px;border-radius:250px 250px 28px 28px"><img src="file://{S}capas/f3crop.jpg" style="object-position:50% 20%"></div>
{sp('left:90px;top:960px',PESSEGO,84)}{sp('left:190px;top:1050px',SALVIA,44)}{sp('right:40px;top:470px',SALVIA,46)}
<div class="a" style="left:80px;bottom:110px"><img src="{LOGO}" style="width:240px"></div>''')
h=h.replace('<div class="rod" style="color:#4a1c2e">Dra Mariana Aquino | <b>Psiquiatria Infantil</b></div>','')
open(S+'capas/c3c.html','w').write(h)
