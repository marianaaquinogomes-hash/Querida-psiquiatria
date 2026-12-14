exec(open('/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/story.py').read().split("body=f'''")[0])
def cwm(t,fs,c=None): return cw(t,fs,c).replace('style="','style="margin-left:28px;',1)
def arch(f,l,t,w,h,pos='50% 30%'):
    return f'<div class="a" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px;border-radius:{w//2}px {w//2}px 28px 28px;overflow:hidden;border:10px solid #fff;box-shadow:0 18px 36px rgba(40,15,22,.2);z-index:5"><img src="{I}{f}" style="width:100%;height:100%;object-fit:cover;object-position:{pos}"></div>'
def msg(t,l,top,w,sent=False,fs=38,label=None,rot=0):
    bg=PESSEGO if sent else '#FFFFFF'
    rad='38px 38px 8px 38px' if sent else '38px 38px 38px 8px'
    lab=f'<div class="P" style="font-size:24px;font-weight:600;color:{ROSE};margin-bottom:8px;letter-spacing:.03em">{label}</div>' if label else ''
    return f'<div class="a P" style="left:{l}px;top:{top}px;width:{w}px;box-sizing:border-box;background:{bg};color:{VINHO};border-radius:{rad};padding:28px 36px 30px;font-size:{fs}px;line-height:1.3;box-shadow:0 14px 30px rgba(40,15,22,.12);transform:rotate({rot}deg);z-index:9">{lab}{t}</div>'
def shot(f,l,t,w,rot=0,z=9):
    return f'<div class="a" style="left:{l}px;top:{t}px;width:{w}px;background:#fff;padding:14px;border-radius:30px;transform:rotate({rot}deg);box-shadow:0 22px 44px rgba(40,15,22,.22);z-index:{z}"><img src="{I}{f}" style="width:100%;display:block;border-radius:20px"></div>'
HEAD=f'<div class="a P" style="left:0;top:120px;width:1080px;text-align:center;font-size:26px;letter-spacing:.08em;color:{VINHO};z-index:20">DRA. MARIANA AQUINO · <b>PSIQUIATRIA INFANTIL</b></div>'
TOQ=lambda c=VINHO: f'<div class="a P" style="left:0;top:1780px;width:1080px;text-align:center;font-size:30px;color:{c};z-index:20">toque para continuar →</div>'
M1='Boa tarde, Dra. Mariana! Tenho uma notícia boa: <b>ela passou de ano</b>, só fez uma única prova de recuperação e nem precisou ir para a final. Obrigada, querida! 😘'
M2='Que notícia maravilhosa! 😍 Vocês não imaginam a alegria que sinto ao receber uma mensagem assim! Fico muito feliz por ter contribuído um pouquinho nessa caminhada.'
M3='Espero que ela termine esse ciclo <b>acreditando um pouquinho mais em si mesma.</b> 💗'
ST={}
ST['1']=pg('rosa2',f'''{HEAD}
<div class="a P" style="left:0;top:300px;width:1080px;text-align:center;font-size:44px;z-index:9">fim de ano tem dessas</div>
{ads('mensagens',0,370,1080,150)}
<div class="a C" style="left:0;top:560px;width:1080px;text-align:center;font-size:80px;color:{AMEIXA};-webkit-text-stroke:.9px {AMEIXA};z-index:9">que aquecem o coração</div>
{shot('print-anon.png',100,680,680,-2)}
{sticker('canela-escola-mochila.png',800,1250,220,270,'50% 45%',6)}
{T('Compartilhado com autorização da família. Nome retirado.',90,1680,700,24,None,'left',9,'opacity:.75')}
{TOQ()}''',None)
ST['2']=pg('creme',f'''{reptext('cada passo conta · cada passo conta ·',60,150,960,3,26,.13)}
<div class="a P" style="left:0;top:300px;width:1080px;text-align:center;font-size:40px;z-index:9">o que eu desejo para ela,<br>e para cada criança que acompanho:</div>
{msg(M3,110,450,860,True,44,None,-1.5)}
{sticker('canela-escola-mochila.png',400,800,280,330,'50% 45%',4)}
<div class="a Rb" style="left:0;top:1180px;width:1080px;text-align:center;font-size:84px;line-height:1.05;z-index:8">Um ano difícil<br>não define<br>uma{cwm('criança.',104)}</div>
{T('Passar de ano, depois de um ano com tantos desafios, também é uma grande conquista.',140,1540,800,36,None,'center')}
{TOQ()}''',None)
ST['3']=pg('salvia',f'''{arch('dra10-arco.png',290,200,500,720,'50% 20%')}
<div class="a Rb" style="left:0;top:990px;width:1080px;text-align:center;font-size:80px;line-height:1.05;z-index:8">Obrigada a cada família<br>que{cwm('confia',100)}<span style="margin-left:16px">no</span> caminho.</div>
{T('Que 2027 venha com mais conquistas, no tempo de cada criança. 💗',140,1250,800,38,None,'center')}
<div class="a" style="left:0;top:1470px;width:1080px;display:flex;justify-content:center;z-index:12"><img src="file://{S}simbolo.png" style="height:80px"></div>
<div class="a P" style="left:0;top:1600px;width:1080px;text-align:center;font-size:28px;line-height:1.45;color:{VINHO};z-index:9"><b>Dra. Mariana Aquino</b><br>Médica pediatra · Pós-graduada em Psiquiatria Infantil<br>CRM 52-1253247 · RQE 59.816</div>''',None)
import subprocess
from PIL import Image
for k,h in ST.items():
    h=h.replace('id="post" style="','id="post" style="height:1920px;',1)
    open(S+f'ev-st{k}.html','w').write(h)
    subprocess.run(['node',S+'shotstory.js',S+f'ev-st{k}.html',S+f'ev-st{k}.png'],check=True)
W=Image.new('RGB',(3*540+40,960),'white')
for i,k in enumerate(ST): W.paste(Image.open(S+f'ev-st{k}.png').convert('RGB').resize((540,960)),(i*560,0))
W.save(S+'ev-st-chk6.png')
