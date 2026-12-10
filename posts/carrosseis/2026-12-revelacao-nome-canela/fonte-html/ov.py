S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
r=open(S+'ra2.py').read(); exec(r[:r.index('\nP={}')])
I='file://'+S+'ov/img/'
N=4
def arch(f,l,t,w,h,pos='50% 50%',rad=None):
    rad=rad or w//2
    return f'<div class="a" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px;border-radius:{rad}px {rad}px 28px 28px;overflow:hidden;z-index:3;border:10px solid #fff;box-shadow:0 18px 36px rgba(40,15,22,.2)"><img src="{I}{f}" style="width:100%;height:100%;object-fit:cover;object-position:{pos}"></div>'
def polar(f,l,t,w,h,cap,rot=-2,pos='50% 50%'):
    return f'''{tape(l+w//2-60,t-16,150,rot-3)}<div class="a" style="left:{l}px;top:{t}px;width:{w}px;background:#fff;padding:22px 22px 0;transform:rotate({rot}deg);box-sizing:content-box;box-shadow:0 18px 36px rgba(40,15,22,.22);z-index:5">
<div style="width:{w}px;height:{h}px;overflow:hidden"><img src="{I}{f}" style="width:100%;height:100%;object-fit:cover;object-position:{pos}"></div>
<div class="C" style="text-align:center;font-size:46px;color:{AMEIXA};padding:14px 0 22px;-webkit-text-stroke:.6px {AMEIXA}">{cap}</div></div>'''
P={}
P[1]=page(1,'rosa2',f'''{lab('DEPOIS DE UMA SEMANA DE VOTAÇÃO',170,AMEIXA)}
{tit('O nome dela é...',220,104)}
<div class="a C" style="left:96px;top:345px;font-size:76px;color:{ROSE};-webkit-text-stroke:.9px {ROSE}">rufem os tambores</div>
{arch('bebe.png',230,470,620,730,'50% 55%')}
<div class="a P" style="left:90px;top:1250px;font-size:30px;font-weight:600">arraste para o lado →</div>''')
P[2]=page(2,'creme',f'''<div class="a P" style="left:0;width:1080px;text-align:center;top:150px;font-size:38px">O nome dela é</div>
<div class="a Rb" style="left:0;width:1080px;text-align:center;top:200px;font-size:230px;color:{AMEIXA};-webkit-text-stroke:4px {AMEIXA}">Canela</div>
<div class="a C" style="left:0;width:1080px;text-align:center;top:425px;font-size:72px;color:{ROSE};-webkit-text-stroke:.9px {ROSE}">escolhido por vocês</div>
{polar('abraco.png',250,580,540,560,'no quartinho dela',-2,'50% 40%')}''')
P[3]=page(3,'rosa',f'''{lab('POR QUE COMBINA COM ELA',170,AMEIXA)}
{tit('Nem branca como o rebanho esperava. Nem negra como o rótulo dizia.',220,70,900)}
<div class="a P" style="left:90px;top:470px;width:470px;font-size:40px;line-height:1.3">Marrom, <b>cor de canela</b>.</div>
<div class="a C" style="left:96px;top:540px;font-size:74px;color:{AMEIXA};-webkit-text-stroke:.9px {AMEIXA}">do jeitinho dela</div>
{txt('Pequena, quentinha e cheia de personalidade. Igual às crianças que não cabem no padrão, e não precisam caber.',690,34,440)}
{polar('banho-bebe.png',560,640,400,460,'primeiro banho',3,'50% 60%')}''')
P[4]=page(4,'vinho',f'''{tit('Obrigada por<br>cada voto!',180,92,900)}
<div class="a C" style="left:96px;top:385px;font-size:70px;color:{PESSEGO};-webkit-text-stroke:.8px {PESSEGO}">a Canela chegou de vez</div>
{txt('A partir de agora, toda sexta-feira ela aparece por aqui no nosso <b>Sextou</b>, para rir (e às vezes se emocionar) com vocês.',540,34,470)}
<div class="a P" style="left:90px;top:880px;padding:16px 30px;border-radius:40px;background:{PESSEGO};color:{VINHO};font-size:28px;font-weight:600">ative as notificações</div>
{arch('sofa.png',610,520,380,600,'55% 50%')}
<div class="a" style="left:90px;top:1150px;display:flex;align-items:center;gap:16px;z-index:6"><img src="file://{S}simbolo.png" style="height:70px;filter:brightness(0) invert(.93) sepia(.15)"><span class="R" style="font-size:40px;color:{CREME};-webkit-text-stroke:1px {CREME}">Querida Psiquiatria</span></div>''')
for k,v in P.items(): open(S+'ov/out/s%02d.html'%k,'w').write(v)
