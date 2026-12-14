exec(open('/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/story.py').read().split("body=f'''")[0])
def cwm(t,fs,c=None): return cw(t,fs,c).replace('style="','style="margin-left:26px;',1)
def shot(f,l,t,w,rot=0,z=9):
    return f'<div class="a" style="left:{l}px;top:{t}px;width:{w}px;background:#fff;padding:12px;border-radius:28px;transform:rotate({rot}deg);box-shadow:0 20px 40px rgba(40,15,22,.22);z-index:{z}"><img src="{I}{f}" style="width:100%;display:block;border-radius:18px"></div>'
def msg(t,l,top,w,fs=40,rot=0):
    return f'<div class="a P" style="left:{l}px;top:{top}px;width:{w}px;box-sizing:border-box;background:{PESSEGO};color:{VINHO};border-radius:38px 38px 8px 38px;padding:26px 36px 28px;font-size:{fs}px;line-height:1.3;box-shadow:0 14px 30px rgba(40,15,22,.12);transform:rotate({rot}deg);z-index:9">{t}</div>'
def arch(f,l,t,w,h,pos='50% 30%'):
    return f'<div class="a" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px;border-radius:{w//2}px {w//2}px 28px 28px;overflow:hidden;border:10px solid #fff;box-shadow:0 18px 36px rgba(40,15,22,.2);z-index:5"><img src="{I}{f}" style="width:100%;height:100%;object-fit:cover;object-position:{pos}"></div>'
Q={}
Q[1]=pg('rosa2',f'''<div class="a P" style="left:0;top:120px;width:1080px;text-align:center;font-size:36px;z-index:9">fim de ano tem dessas</div>
{ads('mensagens',0,170,1080,118)}
<div class="a C" style="left:0;top:315px;width:1080px;text-align:center;font-size:62px;color:{AMEIXA};-webkit-text-stroke:.8px {AMEIXA};z-index:9">que aquecem o coração</div>
{shot('print-anon.png',240,430,600,-2)}''')
Q[2]=pg('creme',f'''{reptext('cada passo conta · cada passo conta ·',60,90,960,2,24,.13)}
<div class="a P" style="left:0;top:170px;width:1080px;text-align:center;font-size:36px;line-height:1.3;z-index:9">o que eu desejo para ela,<br>e para cada criança que acompanho:</div>
{msg('Espero que ela termine esse ciclo <b>acreditando um pouquinho mais em si mesma.</b> 💗',120,300,840,40,-1.5)}
{sticker('canela-escola-mochila.png',90,620,260,320,'50% 45%',-4)}
<div class="a Rb" style="left:400px;top:640px;width:600px;font-size:76px;line-height:1.05;z-index:8">Um ano difícil<br>não define<br>um<span style="margin-left:18px"></span>{cw('adolescente.',90)}</div>
{T('Para uma criança ou adolescente, terminar o ano depois de tantos desafios já é uma vitória.',140,1060,800,34,None,'center')}''')
Q[3]=pg('salvia',f'''{arch('dra10-arco.png',90,180,420,620,'50% 20%')}
<div class="a Rb" style="left:560px;top:290px;width:450px;font-size:68px;line-height:1.08;z-index:8">Obrigada a cada família que{cwm('confia',86)} no caminho.</div>
{T('Que 2027 venha com mais conquistas, no tempo de cada criança ou adolescente. 💗',560,640,430,32)}
<div class="a" style="left:0;top:950px;width:1080px;display:flex;justify-content:center;z-index:12"><img src="file://{S}simbolo.png" style="height:76px"></div>
<div class="a P" style="left:0;top:1060px;width:1080px;text-align:center;font-size:28px;line-height:1.45;color:{VINHO};z-index:9"><b>Dra. Mariana Aquino</b><br>Médica pediatra · Pós-graduada em Psiquiatria Infantil<br>CRM 52-1253247 · RQE 59.816</div>''',None)
POST={'mensagem-post':Q}
