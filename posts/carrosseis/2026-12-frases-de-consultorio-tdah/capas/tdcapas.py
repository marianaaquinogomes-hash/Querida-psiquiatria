S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
src=open(S+'tdah.py').read(); exec(src[:src.index('def frase(')])
PH={'f1':S+'capas/18248f14.jpg','f3':S+'capas/9fd7796b.jpg','f4':S+'capas/5f26b1b8.jpg','f5':S+'capas/9793ee0b.jpg','f6':S+'capas/54de3f55.jpg'}
def top():
    return f'''{HDR}
<div class="a" style="left:80px;top:130px">
 <div class="C" style="font-size:78px;color:{AMEIXA};-webkit-text-stroke:1.3px {AMEIXA};line-height:1">frases de consultório</div>
 <svg viewBox="0 0 300 14" style="width:280px;height:14px;margin-top:6px"><path d="M4 9 C 70 3, 150 12, 296 5" fill="none" stroke="{ROSE}" stroke-width="7" stroke-linecap="round"/></svg></div>
{card('Não é TDAH, ele joga videogame por 3 horas seguidas!',265,-2,50)}'''
sub=lambda w,top_:f'<div class="a P" style="left:80px;top:{top_}px;width:{w}px;font-size:36px;line-height:1.3;color:{VINHO};text-shadow:0 0 16px rgba(255,255,255,.9);z-index:6"><b>As frases que eu mais escuto sobre TDAH,</b> e o que a ciência responde.</div>'
arr=lambda css:f'<div class="a P" style="{css};font-size:26px;background:{VINHO};color:{PESSEGO};border-radius:30px;padding:6px 26px 10px;transform:rotate(-3deg);z-index:11">arrasta pro lado →</div>'
logo=lambda css='left:0;right:0;bottom:30px;justify-content:center':f'<div class="a" style="{css};display:flex;z-index:11"><img src="{LOGO}" style="width:170px"></div>'
arch=lambda k,css,pos='50% 18%',r=235,z=1:f'<div class="a" style="{css};border-radius:{r}px {r}px 26px 26px;background:{PESSEGO};transform:translate(16px,16px)"></div><div class="ph" style="{css};border-radius:{r}px {r}px 26px 26px"><img src="file://{PH[k]}" style="object-position:{pos};transform:scale({z});transform-origin:{pos}"></div>'
C={}
C[1]=page2(top()+sub(440,600)+arch('f5','right:70px;top:640px;width:470px;height:620px')+sp('right:90px;top:560px',PESSEGO,64)+sp('right:170px;top:610px',SALVIA,32)+arr('left:80px;bottom:200px')+logo())
C[2]=page2(top()+sub(440,600)+arch('f6','right:70px;top:640px;width:470px;height:620px','50% 15%')+sp('right:90px;top:560px',PESSEGO,64)+sp('right:170px;top:610px',SALVIA,32)+arr('left:80px;bottom:200px')+logo())
C[3]=page2(f'''<div class="ph" style="left:0;right:0;top:640px;bottom:0"><img src="file://{PH['f3']}" style="object-position:50% 22%"></div>
<div class="a" style="left:0;right:0;top:640px;bottom:0;background:linear-gradient(180deg,#F0EBE7 0%,rgba(240,235,231,0) 22%,rgba(240,235,231,0) 80%,rgba(240,235,231,.8) 100%)"></div>'''+top()+sub(920,605)+sp('right:90px;top:690px',PESSEGO,64)+sp('right:170px;top:740px',SALVIA,32)+arr('right:70px;bottom:150px')+logo())
C[4]=page2(top()+f'<div class="a P" style="right:80px;top:600px;width:440px;font-size:36px;line-height:1.3;color:{VINHO};z-index:6"><b>As frases que eu mais escuto sobre TDAH,</b> e o que a ciência responde.</div>'+arch('f4','left:70px;top:640px;width:470px;height:620px','50% 24%',z=1.9)+sp('right:90px;top:900px',PESSEGO,64)+sp('right:170px;top:950px',SALVIA,32)+arr('right:90px;bottom:200px')+logo())
C[5]=page2(top()+sub(500,600)+f'<div class="a" style="right:60px;top:610px;width:460px;height:460px;border-radius:50%;background:{PESSEGO};transform:translate(14px,14px)"></div><div class="ph" style="right:60px;top:610px;width:460px;height:460px;border-radius:50%"><img src="file://{PH["f1"]}" style="object-position:52% 30%;transform:scale(2.1);transform-origin:56% 30%"></div>'+sp('left:90px;top:930px',PESSEGO,64)+sp('left:170px;top:980px',SALVIA,32)+arr('left:80px;bottom:200px')+logo())
for k,v in C.items(): open(S+'tdc/c%d.html'%k,'w').write(v)
