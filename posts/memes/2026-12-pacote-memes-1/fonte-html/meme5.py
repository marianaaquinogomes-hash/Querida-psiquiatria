import json
from PIL import Image
S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
src=open(S+'tdah.py').read(); exec(src[:src.index('def frase(')])
def m(tit,sub,img,pill='',top=None,pos='50% 50%'):
    p=S+f'meme/{img}.jpg'; w,h=Image.open(p).size; H=int(1080*h/w)
    t=top if top is not None else max(1350-H, 400)
    return page('creme',f'''
<div class="ph" style="left:0;right:0;top:0;bottom:0"><img src="file://{p}" style="filter:blur(26px) saturate(.8);transform:scale(1.15)"></div>
<div class="a" style="left:0;right:0;top:0;bottom:0;background:rgba(240,235,231,.55)"></div>
<div class="ph" style="left:0;right:0;top:{t}px;height:{1350-t}px"><img src="file://{p}" style="object-position:{pos};filter:saturate(.9) sepia(.08) brightness(1.04)"></div>
<div class="a" style="left:0;right:0;top:0;bottom:0;background:{PESSEGO};mix-blend-mode:soft-light;opacity:.45"></div>
<div class="a" style="left:0;right:0;top:0;height:{t+140}px;background:linear-gradient(180deg,#F3E9E4 0%,#F3E9E4 {int(100*(t-40)/(t+140))}%,rgba(243,233,228,0) 100%)"></div>
<div class="a" style="left:0;right:0;bottom:0;height:150px;background:linear-gradient(0deg,rgba(243,233,228,.95),rgba(243,233,228,0))"></div>
<div class="a" style="left:70px;right:70px;top:{max(70,(t-280)//2)}px;text-align:center">
 <div class="R" style="font-size:74px;line-height:1.04;color:{VINHO};-webkit-text-stroke:1.5px {VINHO}">{tit}</div>
 {f'<div class="C" style="font-size:62px;line-height:1.15;color:{AMEIXA};-webkit-text-stroke:1px {AMEIXA};margin-top:10px">{sub}</div>' if sub else ''}
 <svg viewBox="0 0 300 14" style="width:240px;height:14px;margin-top:10px"><path d="M4 9 C 70 3, 150 12, 296 5" fill="none" stroke="{SALVIA}" stroke-width="8" stroke-linecap="round"/></svg></div>
{pill}{sp('right:24px;top:24px',PESSEGO,54)}{sp('left:30px;top:40px',SALVIA,30)}''')
PILL=lambda s:f'<div class="a" style="left:0;right:0;top:350px;z-index:5;display:flex;justify-content:center"><div class="R" style="background:{VINHO};color:#FCC8BF;font-size:54px;padding:14px 50px 20px;border-radius:60px;transform:rotate(-2deg);box-shadow:0 12px 26px rgba(66,30,40,.25);white-space:nowrap">{s}</div></div>'
L=[('m01','Quando a escola manda mensagem às 7h da manhã','boa coisa não é','n018','',430),
('m02','Eu explicando pela quinta vez que o tempo de tela acabou',None,'n019',PILL('“só mais um vídeo”'),430),
('m03','Deixei ele brincar sozinho por cinco minutos','autonomia, né?','n070','',430),
('m04','A sala depois de um fim de semana sem telas','valeu cada almofada','n052','',430),
('m05','Ele quando eu digo “vamos conversar sobre o que aconteceu”','lá vem…','n001','',480),
('m06','A gente quando a rotina da casa finalmente encaixa',None,'n076','',None)]
POS={'n018':'50% 72%','n001':'50% 82%','n052':'50% 70%','n070':'50% 45%'}
for k,tit,sub,img,pill,top in L: open(S+f'meme/{k}.html','w').write(m(tit,sub,img,pill,top,POS.get(img,'50% 50%')))
