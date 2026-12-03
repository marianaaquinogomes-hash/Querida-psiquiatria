S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
src=open(S+'tdah.py').read(); exec(src[:src.index('def frase(')])
def m(cls,tit,sub,img,w,h,top,pos='50% 40%',pill=''):
    l=(1080-w)//2
    return page(cls,f'''
<div class="a" style="left:60px;right:60px;top:90px;text-align:center">
 <div class="R" style="font-size:70px;line-height:1.04;color:{VINHO};-webkit-text-stroke:1.4px {VINHO}">{tit}</div>
 {f'<div class="C" style="font-size:58px;line-height:1.15;color:{AMEIXA};-webkit-text-stroke:.9px {AMEIXA};margin-top:12px">{sub}</div>' if sub else ''}
 <svg viewBox="0 0 300 14" style="width:240px;height:14px;margin-top:10px"><path d="M4 9 C 70 3, 150 12, 296 5" fill="none" stroke="{SALVIA}" stroke-width="8" stroke-linecap="round"/></svg></div>
<div class="a" style="left:{l}px;top:{top}px;width:{w}px;height:{h}px;border-radius:34px;background:{VINHO if cls=='rosa' else PESSEGO};transform:translate(18px,18px)"></div>
<div class="ph" style="left:{l}px;top:{top}px;width:{w}px;height:{h}px;border-radius:34px;border:9px solid #fff"><img src="file://{S}meme/{img}.jpg" style="object-position:{pos};filter:saturate(.85) sepia(.1) brightness(1.04)"></div>
<div class="a" style="left:{l}px;top:{top}px;width:{w}px;height:{h}px;border-radius:34px;background:{PESSEGO};mix-blend-mode:soft-light;opacity:.45"></div>
{pill}
{sp(f'right:{l-50}px;top:{top-60}px',CREME if cls=='rosa' else PESSEGO,60)}{sp(f'right:{l-80}px;top:{top+20}px',SALVIA,30)}{sp(f'left:{l-40}px;top:{top+h-60}px',CREME if cls=='rosa' else ROSE,44)}''')
V={}
V['r1']=m('rosa','“Você tá diferente”','meu filho agora<br>dorme antes das dez','gata-cafe',900,730,440,'50% 45%')
V['r2']=m('creme','POV: o bilhete da escola era um elogio','eu sempre soube<br>que ele era incrível','gata-coroa',900,720,450,'50% 30%')
V['r3']=m('rosa','Nossa, você tá tão tranquila ultimamente',None,'cachorro-flores',780,700,320,'50% 45%',
 f'<div class="a" style="left:0;right:0;top:1085px;display:flex;justify-content:center"><div class="R" style="background:{VINHO};color:#FCC8BF;font-size:48px;padding:14px 46px 20px;border-radius:60px;transform:rotate(-2deg);box-shadow:0 12px 26px rgba(66,30,40,.2);white-space:nowrap">“A escola parou de me ligar”</div></div>')
for k,v in V.items(): open(S+f'meme/{k}.html','w').write(v)
