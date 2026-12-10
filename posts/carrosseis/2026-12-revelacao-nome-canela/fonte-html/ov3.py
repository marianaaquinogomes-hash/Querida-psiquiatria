S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
o=open(S+'ov2.py').read(); exec(o[:o.index('\nP={}')])
import os
def pills(items,top,c=PESSEGO,strike=True,fs=32):
    sp=''.join(f'<span style="border:3px solid {c};border-radius:40px;padding:10px 28px;color:{c};{"text-decoration:line-through" if strike else ""}">“{t}”</span>' for t in items)
    return f'<div class="a P" style="left:90px;top:{top}px;width:900px;display:flex;flex-wrap:wrap;gap:18px 20px;font-size:{fs}px;font-weight:600">{sp}</div>'
def logo(l,t,dark=True):
    c=CREME if dark else VINHO; f='filter:brightness(0) invert(.93) sepia(.15)' if dark else ''
    return f'<div class="a" style="left:{l}px;top:{t}px;display:flex;align-items:center;gap:16px;z-index:6"><img src="file://{S}simbolo.png" style="height:66px;{f}"><span class="R" style="font-size:38px;color:{c};-webkit-text-stroke:1px {c}">Querida Psiquiatria</span></div>'
def reveal(n,lead,cap):
    return page(n,'creme',f'''<div class="a P" style="left:0;width:1080px;text-align:center;top:150px;font-size:38px">{lead}</div>
<div class="a Rb" style="left:0;width:1080px;text-align:center;top:200px;font-size:230px;color:{AMEIXA};-webkit-text-stroke:4px {AMEIXA}">Canela</div>
{cr(cap,425,ROSE,72,0,1080,'center')}
{polar('abraco.png',248,580,540,560,'no quartinho dela',-2,'50% 40%')}''')
def casa(n,t,sub,c):
    return page(n,'creme',f'''{tit(t,170,86,900)}
{txt(sub,300,36,900)}
{polar('mamando.png',60,560,270,330,'colo',-4,'50% 40%')}
{polar('banho-bebe.png',385,600,270,330,'banho',2,'50% 60%')}
{polar('sofa.png',710,560,270,330,'cansaço',-2,'55% 50%')}
{cr(c,1110,ROSE,62,0,1080,'center')}''')
O={}
# ---------- OPÇÃO B: a carta da ovelhinha ----------
B={}
B[1]=page(1,'rosa2',f'''{lab('UMA CARTA DA NOSSA OVELHINHA',170,AMEIXA)}
{tit('Para quem me deu um nome.',220,96,900)}
{cr('com carinho, de óculos',445,ROSE,70)}
{arch('bebe.png',300,580,480,600,'50% 55%')}
<div class="a P" style="left:90px;top:1232px;font-size:30px;font-weight:600">arraste para o lado →</div>''')
B[2]=page(2,'creme',f'''{tit('Oi. Sou eu.',190,96,900)}
{txt('Aquela ovelhinha que não cabia no padrão.<br>A que sentia tudo mais forte e perguntava o que ninguém perguntava.',340,38,900)}
{sheep(110,640,'#fff')}{sheep(330,640,'#fff')}{sheep(550,640,'#fff')}{sheep(800,640,'#fff')}
<div class="a" style="left:90px;top:780px;width:900px;height:4px;border-radius:4px;background:{SALVIA}"></div>
{sheep(620,840,'#A8724F',1,'#5A3324')}
{cr('antes de saber andar, eu já sabia que era diferente.',1040,ROSE,58,90,900)}''')
B[3]=page(3,'vinho',f'''{tit('Me chamavam de muitas coisas.',180,86,900)}
{pills(['o difícil','a dramática','a que não para quieta','a ovelha negra'],420)}
{txt('Mas quase ninguém me perguntava como eu estava.',720,40,900)}
{cr('e quando ninguém pergunta, a gente acaba acreditando no apelido.',880,PESSEGO,58,90,900)}''')
B[4]=page(4,'rosa2',f'''{tit('Aí vocês fizeram diferente.',180,90,900)}
{txt('Em vez de um apelido, me deram uma escolha.<br>Cada voto foi alguém dizendo:',420,38,900)}
<div class="a Rb" style="left:88px;top:600px;width:900px;font-size:74px;color:{AMEIXA};-webkit-text-stroke:2px {AMEIXA}">“A gente quer te conhecer.”</div>
{sheep(160,880,'#fff')}{sheep(400,870,'#A8724F',1.15,'#5A3324')}{sheep(680,880,'#fff')}
<div class="a" style="left:90px;top:1030px;width:900px;height:4px;border-radius:4px;background:{SALVIA}"></div>
{cr('o rebanho que me acolheu',1090,ROSE,62)}''')
B[5]=reveal(5,'Agora eu me chamo','e eu amei')
B[6]=page(6,'rosa',f'''{lab('POR QUE EU GOSTEI',170,AMEIXA)}
{tit('Canela é pequena, mas muda o sabor de tudo.',220,72,900)}
{txt('Eu também sou pequena.<br>Também tenho um jeito só meu.<br><b>E também quero deixar as coisas mais quentinhas por aqui.</b>',490,36,470)}
{cr('nem branca, nem negra: marrom, do meu jeitinho',890,ROSE,54,90,460)}
{polar('cama.png',575,590,370,460,'a primeira noite',3,'40% 50%')}''')
B[7]=casa(7,'Agora estou em casa.','Ainda estou aprendendo a ser eu. E a minha família está aprendendo junto comigo, no meu tempo.','ninguém aqui veio com manual')
B[8]=page(8,'vinho',f'''{tit('Um pedido meu:',180,90,900)}
{txt('Se aí na sua casa tem uma ovelhinha que destoa, chama ela pelo nome hoje.<br>Do jeito mais carinhoso que você souber.',320,40,900)}
{cr('marca aqui quem te chamou pelo nome quando todo mundo só via o rótulo',560,PESSEGO,56,90,900)}
<div class="a" style="left:90px;top:780px;width:900px;height:3px;background:rgba(240,235,231,.3)"></div>
{arch('bebe.png',90,840,260,320,'50% 50%')}
{txt('Toda sexta, me encontra no <b>Sextou</b>.<br>Com amor, <b>Canela</b>. 🤎',870,34,560,420)}
{logo(420,1080)}''')
# ---------- OPÇÃO C: a primeira pergunta do consultório ----------
C={}
C[1]=page(1,'rosa2',f'''{tit('A primeira pergunta que eu faço no consultório não é sobre o problema.',170,76,900)}
{cr('é sobre o nome.',470,ROSE,84)}
{arch('bebe.png',300,620,480,570,'50% 55%')}
<div class="a P" style="left:90px;top:1250px;font-size:30px;font-weight:600">arraste para o lado →</div>''')
C[2]=page(2,'vinho',f'''{txt('As famílias costumam chegar com uma lista:',180,36)}
{pills(['não para quieto','não obedece','explode por tudo','dá trabalho na escola'],260,PESSEGO,False)}
{tit('Tudo isso importa.',560,86,900)}
<div class="a Rb" style="left:88px;top:670px;width:900px;font-size:86px;color:{PESSEGO};-webkit-text-stroke:2.5px {PESSEGO}">Mas não vem primeiro.</div>
{txt('Quando a criança vira a lista, a gente para de enxergar quem ela é.',900,40,880)}''')
C[3]=page(3,'creme',f'''{txt('Antes de tudo, eu pergunto:',180,40)}
<div class="a Rb" style="left:88px;top:270px;width:900px;font-size:84px;line-height:1.12">Qual é o nome dela?<br>Do que ela gosta?<br>O que faz ela rir?</div>
<div class="a" style="left:90px;top:640px;width:900px;height:4px;border-radius:4px;background:{SALVIA}"></div>
{txt('É ali que a conversa muda. Os pais respiram, sorriem, contam uma história bonita.',700,38,900)}
{cr('porque uma criança é muito mais do que o comportamento dela',920,ROSE,62,90,900)}''')
C[4]=page(4,'rosa2',f'''{tit('Com a nossa ovelhinha foi igual.',170,82,900)}
{txt('Ela chegou cheia de apelidos: o difícil, a dramática, a ovelha negra.<br><b>Faltava o principal.</b>',380,38,900)}
{sheep(160,700,'#fff')}{sheep(400,690,'#A8724F',1.15,'#5A3324')}{sheep(680,700,'#fff')}
<div class="a" style="left:90px;top:850px;width:900px;height:4px;border-radius:4px;background:{SALVIA}"></div>
{txt('Então eu fiz com vocês o que faço no consultório: perguntei.<br>E vocês responderam com carinho.',930,38,900)}
{cr('obrigada por cada voto',1120,ROSE,64)}''')
C[5]=reveal(5,'O nome dela é','escolhido por vocês')
C[6]=page(6,'rosa',f'''{lab('O QUE EU JÁ SEI SOBRE ELA',170,AMEIXA)}
{tit('Ela gosta de colo, de paninho de coração e de ir no tempo dela.',220,66,900)}
{txt('Ri com os olhos por trás dos óculos.<br>Sente tudo um pouco mais forte.<br><b>E é marrom, cor de canela: nem branca, nem negra.</b>',500,36,470)}
{cr('isso é conhecer alguém pelo nome',900,ROSE,54,90,460)}
{polar('cama.png',575,590,370,460,'a primeira noite',3,'40% 50%')}''')
C[7]=casa(7,'Agora ela está em casa.','E a família dela está fazendo o mais importante: aprendendo quem ela é, antes de decidir o que ela deveria ser.','nenhuma criança vem com manual')
C[8]=page(8,'vinho',f'''{tit('Agora eu pergunto para você:',180,82,900)}
{txt('O que a sua criança tem de mais bonito, que ninguém enxerga de primeira?',400,42,900)}
{cr('conta nos comentários',590,PESSEGO,72)}
<div class="a" style="left:90px;top:740px;width:900px;height:3px;background:rgba(240,235,231,.3)"></div>
{arch('bebe.png',90,800,280,350,'50% 50%')}
{txt('Toda sexta-feira, a <b>Canela</b> aparece por aqui no nosso Sextou.',830,34,540,430)}
<div class="a P" style="left:430px;top:990px;padding:16px 30px;border-radius:40px;background:{PESSEGO};color:{VINHO};font-size:28px;font-weight:600">ative as notificações</div>
{logo(430,1110)}''')
for nm,D in (('B',B),('C',C)):
    os.makedirs(S+'ov/out'+nm,exist_ok=True)
    for k,v in D.items(): open(S+'ov/out%s/s%02d.html'%(nm,k),'w').write(v)
