exec(open('/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/s2.py').read())
def cwm(t,fs,c=None): return cw(t,fs,c).replace('style="','style="margin-left:16px;',1)
P={}
P[1]=pg('salvia',f'''{reptext('segurança ou exagero? segurança ou exagero?',40,1010,520,8,30,.15)}
{cloud(40,170,680,700)}
{H('Pulseira guia:<br>segurança ou exagero?',100,290,580,80,CREME)}
<div class="a C" style="left:104px;top:560px;width:500px;line-height:1.1;font-size:58px;color:{PESSEGO};-webkit-text-stroke:.8px {PESSEGO};z-index:9">vamos ouvir os dois lados?</div>
{tag('arrasta pro lado',110,770)}
{sticker('pulseira.png',600,560,400,560,'50% 40%',4)}''','top')
P[2]=pg('creme',f'''{reptext('é cuidado · é exagero · é cuidado · é exagero ·',60,1110,960,4,26,.14)}
<div class="a Rb" style="left:0;top:290px;width:1080px;text-align:center;font-size:84px;line-height:1.02;z-index:8">Poucos acessórios<br>dividem tanto<br>a {cw('internet.',110)}</div>
{box('Para uns, é <b>cuidado</b> em lugar lotado.<br>Para outros, lembra uma <b>coleira</b>.',150,720,780,PESSEGO,VINHO,38,40,'30px 44px')}
{T('Antes de escolher um lado, vale ouvir os dois.',90,980,900,42,None,'center',8,'font-weight:600')}''')
P[3]=pg('rosa2',f'''{T('O que diz quem',0,190,1080,40,None,'center')}
<div class="a Rb" style="left:0;top:250px;width:1080px;text-align:center;font-size:84px;z-index:8">{cwm('critica',100).replace('margin-left:16px;','')}</div>
{duo('pulseira-punho.png',290,380,500,500,'50% 50%',ROSE,.25,30)}
{joined(['“Parece coleira.”','“Substitui a conversa.”','“Um puxão pode machucar.”'],120,830,840,28,140)}
{T('O argumento central: limite se aprende <b>na relação</b>, pela voz e pelo toque.',150,1030,780,38,None,'center')}''')
P[4]=pg('rosa2',f'''{T('O que diz quem',0,190,1080,40,None,'center')}
<div class="a Rb" style="left:0;top:250px;width:1080px;text-align:center;font-size:84px;z-index:8">{cw('defende',100)}</div>
{duo('n049.jpg',110,400,860,420,'50% 72%')}
{joined(['“Um segundo basta para sumir.”','“Anda sem ficar presa no carrinho.”','“Para meu filho, é segurança.”'],120,760,840,28,140)}
{T('O argumento central: em lugar lotado, <b>segurança vem primeiro</b>.',150,980,780,38,None,'center')}''')
P[5]=pg('vinho',f'''{T('Talvez a pergunta não seja “pode ou não pode”.',120,330,840,38,CREME,'center')}
{H('É: para quem, quando e como?',90,440,900,96,PESSEGO,'center')}
{T('Porque, nesse assunto,',150,800,320,38,CREME)}
{bubble('o contexto muda tudo.',480,770,480,290,PESSEGO,58)}''')
P[6]=pg('rosa',f'''{T('Quando costuma',150,290,440,40)}
<div class="a Rb" style="left:148px;top:350px;width:470px;font-size:88px;z-index:8">fazer {cw('sentido',104)}</div>
{duo('pulseira.png',640,260,310,360,'50% 40%')}
{box('Uso pontual em lugar de alto risco: aeroporto, rodoviária, evento lotado. Na fase em que a criança já corre rápido, mas ainda não entende o perigo. E para crianças que costumam fugir de repente, como algumas no espectro autista ou com TDAH.',150,680,800,AMEIXA,CREME,32)}
{T('Aí, ela pode ser <b>ferramenta de cuidado</b>.',150,1040,800,38,None,'center')}''')
P[7]=pg('rosa2',f'''{ghost('mãos dadas',20,240)}
{T('Quando pode virar',0,190,1080,40,None,'center')}
<div class="a Rb" style="left:0;top:240px;width:1080px;text-align:center;font-size:84px;z-index:8">{cw('problema',100)}</div>
{duo('n084.jpg',0,400,1080,360,'50% 35%',ROSE,.3)}
{joined(['No dia a dia, em lugar calmo.','No lugar da conversa.','No lugar de dar as mãos.'],80,700,920,30,120)}
<div class="a Rb" style="left:0;top:900px;width:1080px;text-align:center;font-size:72px;line-height:1.05;z-index:8">A criança precisa<br>treinar o{cwm('limite.',86)}</div>''')
def item(n,t,l,top):
    return f'<div class="a" style="left:{l}px;top:{top}px;width:430px;height:250px;box-sizing:border-box;background:#fff;border-radius:34px;padding:28px 30px;box-shadow:0 12px 26px rgba(40,15,22,.08);z-index:8"><div class="Rb" style="font-size:64px;color:{ROSE};-webkit-text-stroke:2px {ROSE}">{n}</div><div class="P" style="font-size:34px;line-height:1.2;margin-top:8px">{t}</div></div>'
P[8]=pg('creme',f'''<div class="a Rb" style="left:90px;top:200px;width:900px;font-size:84px;z-index:8">Se a sua família<br>decidir {cwm('usar:',100)}</div>
{item('1','Explique por que ela precisa ficar perto.',90,470)}{item('2','Use só onde o risco é alto.',560,470)}
{item('3','Prefira mochila-guia a cabo preso no punho.',90,750)}{item('4','Continue treinando o andar de mãos dadas.',560,750)}
{T('A pulseira pode ajudar. <b>Não substitui a presença.</b>',90,1060,900,40,None,'center')}''')
P[9]=pg('rosa2',f'''{ring('foto-1.jpg',620,150,370,600,'50% 25%')}
{H('E você?',90,180,500,104)}
{T('Usaria, já usou ou nunca usaria? <b>Sem julgamento.</b>',90,340,500,40)}
<div class="a C" style="left:96px;top:820px;font-size:76px;color:{ROSE};-webkit-text-stroke:.9px {ROSE}">conta nos comentários</div>
{T('Manda para aquela amiga que tem opinião forte sobre isso.',90,960,900,34)}
{logo2(90,1100)}''',None)

def card(n,tt,t,top):
    return f'<div class="a" style="left:90px;top:{top}px;width:900px;box-sizing:border-box;background:#fff;border-radius:34px;padding:26px 36px;box-shadow:0 12px 26px rgba(40,15,22,.08);z-index:8;display:flex;gap:28px;align-items:flex-start"><div class="Rb" style="font-size:70px;color:{ROSE};-webkit-text-stroke:2px {ROSE};line-height:1">{n}</div><div class="P" style="font-size:31px;line-height:1.25"><b>{tt}</b><br>{t}</div></div>'
A=pg('creme',f"""{reptext('o que a ciência diz? o que a ciência diz?',60,1110,960,4,26,.14)}
<div class="a Rb" style="left:0;top:250px;width:1080px;text-align:center;font-size:84px;line-height:1.02;z-index:8">E o que a<br>{cw('ciência',110)} diz?</div>
{box('Não há estudos que mostrem que a pulseira guia causa <b>dano emocional</b> ou <b>atraso no desenvolvimento</b>.<br>Também não há estudos que mostrem que ela é <b>inofensiva</b>.',130,560,820,PESSEGO,VINHO,38,40,'34px 46px')}
{T('O que existe: teoria do desenvolvimento, dados de segurança e pesquisas sobre fuga no autismo.',140,940,800,36,None,'center')}""")
B=pg('rosa2',f"""<div class="a Rb" style="left:90px;top:170px;width:900px;font-size:76px;z-index:8">O que sabemos,<br>em {cw('três frentes:',92).replace('style="','style="margin-left:14px;',1)}</div>
{card('1','Desenvolvimento.','A criança aprende limites na interação e na linguagem. Contenção usada sempre não ensina a avaliar o perigo.',420)}
{card('2','Corpo.','Puxões bruscos no braço podem causar a “pronação dolorosa”, um deslocamento parcial no cotovelo.',660)}
{card('3','Fuga no autismo.','Pesquisas mostram que cerca de metade das crianças autistas já tentou fugir depois dos 4 anos.',900)}
{T('Ou seja: a questão raramente é o objeto. <b>É como e quando ele é usado.</b>',110,1140,860,38,None,'center')}""")
Q={1:P[1],2:P[2],3:P[3],4:P[4],5:P[5],6:A,7:B,8:P[6],9:P[7],10:P[8],11:P[9]}
POST={'pulseira-guia':Q}

