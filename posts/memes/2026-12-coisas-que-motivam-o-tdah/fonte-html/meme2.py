S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
src=open(S+'tdah.py').read(); exec(src[:src.index('def frase(')])
items=[('Hiperfoco',VINHO,'#FCC8BF',-2),('Remédio',ROSE,'#fff',1.5),('Duvido',SALVIA,VINHO,-1.5),('Você não pode',PESSEGO,VINHO,2),('Você não consegue','#fff',VINHO,-1.5),('Prazo de meia hora depois de<br>uma semana enrolando',VINHO,'#FCC8BF',1)]
pills=''.join(f'<div class="P" style="display:inline-block;background:{bg};color:{fg};font-weight:700;font-size:{28 if "<br>" in t else 32}px;line-height:1.2;padding:12px 34px 14px;border-radius:40px;margin:7px 0;transform:rotate({r}deg);box-shadow:0 8px 18px rgba(66,30,40,.12);text-align:center">{t}</div><br>' for t,bg,fg,r in items)
html=page('creme',f'''
<div class="a" style="left:60px;right:60px;top:70px;text-align:center">
 <div class="C" style="font-size:52px;color:{AMEIXA};-webkit-text-stroke:.8px {AMEIXA}">coisas que</div>
 <div class="R" style="font-size:72px;line-height:1.02;color:{VINHO};-webkit-text-stroke:1.4px {VINHO}">motivam o TDAH</div></div>
<div class="a" style="left:200px;top:255px;width:680px;height:402px;border-radius:34px;background:{PESSEGO};transform:translate(16px,16px) rotate(1.5deg)"></div>
<div class="ph" style="left:200px;top:255px;width:680px;height:402px;border-radius:34px;border:8px solid #fff"><img src="file://{S}meme/menina.jpg" style="object-position:50% 40%;filter:saturate(.9) sepia(.1) brightness(1.06)"></div>
<div class="a" style="left:200px;top:255px;width:680px;height:402px;border-radius:34px;background:{PESSEGO};mix-blend-mode:soft-light;opacity:.45"></div>
<div class="a" style="left:60px;right:60px;top:695px;text-align:center">{pills}</div>
{sp('right:130px;top:210px',PESSEGO,60)}{sp('right:100px;top:290px',SALVIA,32)}{sp('left:120px;top:590px',ROSE,44)}
''')
open(S+'meme/t1.html','w').write(html)
