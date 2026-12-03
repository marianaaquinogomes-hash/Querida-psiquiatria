import json,re
S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
src=open(S+'tdah.py').read(); exec(src[:src.index('def frase(')])
NOV=json.load(open(S+'nov.json'))
def pg(cls,body): return page(cls,body)
def meme(img,pos,cls='rosa'):
    return pg(cls,f'''
<div class="a" style="left:70px;right:70px;top:110px;text-align:center">
 <div class="R" style="font-size:80px;line-height:1.02;color:{VINHO};-webkit-text-stroke:1.5px {VINHO}">A saúde mental é duvidosa,</div>
 <div class="C" style="font-size:92px;line-height:1.1;color:{AMEIXA};-webkit-text-stroke:1.2px {AMEIXA};margin-top:10px">mas o coração é bom</div>
 <svg viewBox="0 0 300 14" style="width:280px;height:14px;margin-top:6px"><path d="M4 9 C 70 3, 150 12, 296 5" fill="none" stroke="{SALVIA}" stroke-width="8" stroke-linecap="round"/></svg>
</div>
<div class="a" style="left:190px;top:470px;width:700px;height:720px;border-radius:350px 350px 34px 34px;background:{VINHO};transform:translate(18px,18px)"></div>
<div class="ph" style="left:190px;top:470px;width:700px;height:720px;border-radius:350px 350px 34px 34px;border:9px solid #fff"><img src="file://{img}" style="object-position:{pos};filter:saturate(.85) sepia(.12) brightness(1.04)"></div>
<div class="a" style="left:190px;top:470px;width:700px;height:720px;border-radius:350px 350px 34px 34px;background:{PESSEGO};mix-blend-mode:soft-light;opacity:.5"></div>
<svg class="a" viewBox="0 0 24 24" style="left:120px;top:560px;width:86px;height:86px;transform:rotate(-14deg)"><path d="M12 21s-7-4.5-9.5-9A5.2 5.2 0 0 1 12 6a5.2 5.2 0 0 1 9.5 6c-2.5 4.5-9.5 9-9.5 9z" fill="{ROSE}"/></svg>
{sp('right:110px;top:520px',CREME,64)}{sp('right:150px;top:610px',SALVIA,34)}{sp('left:110px;top:1080px',CREME,44)}
''')
open(S+'meme/m1.html','w').write(meme(S+'meme/carneiro.jpg','50% 30%'))
open(S+'meme/m2.html','w').write(meme(NOV['n033'],'50% 40%'))
