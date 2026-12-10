S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
o=open(S+'ov.py').read(); exec(o[:o.index('\nP={}')])
N=8
def sheep(x,y,c,s=1,head=VINHO):
    w,h=int(130*s),int(86*s)
    leg=lambda dx:f'<div class="a" style="left:{x+int(dx*s)}px;top:{y+h-12}px;width:{int(11*s)}px;height:{int(34*s)}px;border-radius:6px;background:{head}"></div>'
    return (leg(28)+leg(84)+f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:{h}px;background:{c};box-shadow:0 0 0 {int(6*s)}px {c},{int(-18*s)}px {int(-8*s)}px 0 {int(4*s)}px {c},{int(22*s)}px {int(-10*s)}px 0 {int(2*s)}px {c}"></div>'
            f'<div class="a" style="left:{x+w-int(22*s)}px;top:{y+int(4*s)}px;width:{int(54*s)}px;height:{int(58*s)}px;border-radius:50%;background:{head}"><div style="position:absolute;left:{int(30*s)}px;top:{int(18*s)}px;width:{int(12*s)}px;height:{int(12*s)}px;border-radius:50%;background:#fff"></div></div>')
def ctr(t,top,fs=34,extra=''): return f'<div class="a P" style="left:90px;width:900px;text-align:center;top:{top}px;font-size:{fs}px;line-height:1.38;{extra}">{t}</div>'
def cr(t,top,c,fs=72,l=90,w=900,al='left'): return f'<div class="a C" style="left:{l}px;width:{w}px;text-align:{al};top:{top}px;font-size:{fs}px;line-height:1.15;color:{c};-webkit-text-stroke:.9px {c}">{t}</div>'
CAN='#8B5A3C'
P={}
# 1 capa
P[1]=page(1,'rosa2',f'''{tit('Ela ganhou um apelido antes de ganhar um nome.',170,86,900)}
{cr('hoje, isso muda.',470,ROSE,84)}
{arch('bebe.png',300,610,480,580,'50% 55%')}
<div class="a P" style="left:90px;top:1232px;font-size:30px;font-weight:600">arraste para o lado →</div>''')
# 2 lembra dela
P[2]=page(2,'creme',f'''{txt('Lembra dela?',170,40)}
{tit('A ovelhinha que não cabia no padrão.',230,80,900)}
{sheep(110,520,'#fff')}{sheep(330,520,'#fff')}{sheep(550,520,'#fff')}{sheep(800,520,'#fff')}
<div class="a" style="left:90px;top:660px;width:900px;height:4px;border-radius:4px;background:{SALVIA}"></div>
{sheep(620,720,'#A8724F',1,'#5A3324')}
{txt('Sentia tudo mais forte. Perguntava demais. Não ficava parada na fila.',860,36,900)}
{txt('E, sem ninguém combinar, o rebanho escolheu como chamá-la:',970,36,900)}
{cr('a ovelha negra.',1100,ROSE,80)}''')
# 3 apelido x nome
P[3]=page(3,'vinho',f'''{txt('Na escola, em casa, nas festas de família:',170,34)}
<div class="a P" style="left:90px;top:250px;width:900px;display:flex;flex-wrap:wrap;gap:18px 20px;font-size:32px;font-weight:600">
<span style="border:3px solid {PESSEGO};border-radius:40px;padding:10px 28px;color:{PESSEGO};text-decoration:line-through">“o difícil”</span>
<span style="border:3px solid {PESSEGO};border-radius:40px;padding:10px 28px;color:{PESSEGO};text-decoration:line-through">“a dramática”</span>
<span style="border:3px solid {PESSEGO};border-radius:40px;padding:10px 28px;color:{PESSEGO};text-decoration:line-through">“a que dá trabalho”</span>
<span style="border:3px solid {PESSEGO};border-radius:40px;padding:10px 28px;color:{PESSEGO};text-decoration:line-through">“a ovelha negra”</span></div>
{tit('Apelido é o que os outros enxergam.',520,82,900)}
<div class="a Rb" style="left:88px;top:710px;width:900px;font-size:82px;color:{PESSEGO};-webkit-text-stroke:2.5px {PESSEGO}">Nome é quem a gente é.</div>
{txt('O rótulo descreve um comportamento. O nome chama uma pessoa. E toda criança precisa, primeiro, ser chamada pelo nome.',940,40,880)}''')
# 4 o rebanho
P[4]=page(4,'rosa2',f'''{tit('Por isso, o nome dela não podia vir de uma pessoa só.',170,76,900)}
{txt('Ele precisava vir do rebanho.<br>O mesmo rebanho que, um dia, não soube o que fazer com ela.',460,38,900)}
{sheep(160,700,'#fff')}{sheep(400,690,'#A8724F',1.15,'#5A3324')}{sheep(680,700,'#fff')}
<div class="a" style="left:90px;top:850px;width:900px;height:4px;border-radius:4px;background:{SALVIA}"></div>
{txt('Vocês votaram, comentaram, marcaram amigos.<br>E, dessa vez, o rebanho escolheu <b>acolher</b>.',930,38,900)}
{cr('obrigada por cada voto',1110,ROSE,68)}''')
# 5 revelação
P[5]=page(5,'creme',f'''<div class="a P" style="left:0;width:1080px;text-align:center;top:150px;font-size:38px">O nome dela é</div>
<div class="a Rb" style="left:0;width:1080px;text-align:center;top:200px;font-size:230px;color:{AMEIXA};-webkit-text-stroke:4px {AMEIXA}">Canela</div>
{cr('escolhido por vocês',425,ROSE,72,0,1080,'center')}
{polar('abraco.png',250,580,540,560,'no quartinho dela',-2,'50% 40%')}''')
# 6 por que canela
P[6]=page(6,'rosa',f'''{lab('POR QUE CANELA',170,AMEIXA)}
{tit('Nem branca como o rebanho esperava. Nem negra como o rótulo dizia.',220,66,900)}
{cr('marrom, cor de canela.',450,AMEIXA,70)}
{txt('Canela é pequena, mas muda o sabor de tudo.<br>Aquece. Tem cheiro de casa.<br><b>E nunca passa despercebida.</b>',600,36,470)}
{cr('igual às crianças que fogem do padrão',950,ROSE,54,90,460)}
{polar('cama.png',590,590,380,470,'a primeira noite',3,'40% 50%')}''')
# 7 em casa
P[7]=page(7,'creme',f'''{tit('Agora ela está em casa.',170,86,900)}
{txt('E começa a parte que ninguém vê: aprender o jeitinho dela, no tempo dela. Sem pressa de que ela caiba em algum lugar.',300,36,900)}
{polar('mamando.png',70,560,280,330,'colo',-4,'50% 40%')}
{polar('banho-bebe.png',400,600,280,330,'banho',2,'50% 60%')}
{polar('sofa.png',730,560,280,330,'cansaço',-2,'55% 50%')}
{cr('nenhuma criança vem com manual',1110,ROSE,62,0,1080,'center')}''')
# 8 fechamento
P[8]=page(8,'vinho',f'''{tit('E você?',180,96,900)}
{txt('Qual apelido você ganhou na infância?<br>E qual palavra gostaria de ter ouvido no lugar dele?',330,40,900)}
{cr('conta nos comentários',520,PESSEGO,72)}
<div class="a" style="left:90px;top:690px;width:900px;height:3px;background:rgba(240,235,231,.3)"></div>
{arch('bebe.png',90,760,300,380,'50% 50%')}
{txt('A partir de agora, toda sexta-feira a <b>Canela</b> aparece por aqui no nosso Sextou.',800,34,540,440)}
<div class="a P" style="left:440px;top:990px;padding:16px 30px;border-radius:40px;background:{PESSEGO};color:{VINHO};font-size:28px;font-weight:600">ative as notificações</div>
<div class="a" style="left:440px;top:1120px;display:flex;align-items:center;gap:16px;z-index:6"><img src="file://{S}simbolo.png" style="height:66px;filter:brightness(0) invert(.93) sepia(.15)"><span class="R" style="font-size:38px;color:{CREME};-webkit-text-stroke:1px {CREME}">Querida Psiquiatria</span></div>''')
for k,v in P.items(): open(S+'ov/out2/s%02d.html'%k,'w').write(v)
