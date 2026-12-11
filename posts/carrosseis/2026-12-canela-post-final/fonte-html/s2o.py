exec(open('/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/s2.py').read())
def ades(t,top,fs=220,c=CREME,o=VINHO):
    return f'<div class="a Rb" style="left:0;top:{top}px;width:1080px;text-align:center;font-size:{fs}px;line-height:1;color:{c};-webkit-text-stroke:22px {o};paint-order:stroke fill;z-index:8;text-shadow:0 14px 0 {PESSEGO}">{t}</div>'
def build(o):
    X={}; ph=o['fotos']
    for k in ('a2','e2'): o[k]=o[k].replace(' <span class="C" style="',' <span class="C" style="margin-left:18px;')
    X[1]=pg('salvia',f'''{cloud(40,170,680,o.get('ch',720))}
{H(o['c1'],100,o.get('ct',280),580,o.get('cfs',84),CREME)}
<div class="a C" style="left:104px;top:{o.get('cct',560)}px;width:470px;line-height:1.1;font-size:{o.get('ccfs',56)}px;color:{PESSEGO};-webkit-text-stroke:.8px {PESSEGO};z-index:9">{o['c2']}</div>
{tag('arrasta pro lado',110,o.get('tagt',770))}
{sticker(ph[0],590,600,410,560,'50% 35%',3)}''','top')
    X[2]=pg('rosa2',f'''{T(o['a1'],0,190,1080,40,None,'center')}
<div class="a Rb" style="left:60px;top:250px;width:960px;text-align:center;font-size:{o.get('afs',72)}px;line-height:1.05;z-index:8">{o['a2']}</div>
{duo(ph[1],110,450,860,380,'50% 30%')}
{joined(o['ap'],130,790,820,30,130)}
{T(o['a3'],150,990,780,40,None,'center')}''')
    X[3]=pg('vinho',f'''{T(o['b1'],120,340,840,38,CREME,'center')}
{H(o['b2'],90,450,900,o.get('bfs',92),PESSEGO,'center')}
{T(o['b3'],150,820,300,38,CREME)}
{bubble(o['b4'],480,780,480,290,PESSEGO,58)}''')
    X[4]=pg('creme',f'''{reptext(o['rep'],50,860,280,12,24,.15)}{reptext(o['rep'],760,860,280,12,24,.15)}
{T(o['d1'],140,300,800,42,None,'center',8,'font-weight:600')}
{ades(o.get('dg','Canela.'),380,o.get('dfs',220))}
{box(o['d2'],190,680,700,PESSEGO,VINHO,36,40,'24px 40px')}
{sticker(ph[2],375,880,330,340,'50% 35%',-3)}''')
    X[5]=pg('rosa',f'''{T(o['e1'],150,290,480,o.get('e1fs',40))}
<div class="a Rb" style="left:148px;top:350px;width:470px;font-size:{o.get('efs',88)}px;line-height:1.02;z-index:8">{o['e2']}</div>
{duo(ph[3],640,260,310,360,o.get('p3','50% 35%'))}
{box(o['e3'],150,680,800,AMEIXA,CREME,34)}
{T(o['e4'],150,o.get('e4t',960),800,38,None,'center')}''')
    X[6]=pg('rosa2',f'''{ring(ph[4],620,150,370,600,o.get('p4','50% 35%'))}
{H(o['f1'],90,180,500,96)}
{T(o['f2'],90,o.get('f2t',330),500,40)}
<div class="a C" style="left:96px;top:820px;font-size:76px;color:{ROSE};-webkit-text-stroke:.9px {ROSE}">{o['f3']}</div>
{T('A partir de agora, a Canela aparece aqui <b>toda sexta</b>.',90,960,900,34)}
{logo2(90,1100)}''',None)
    return X
O={}
O[1]=dict(fotos=['bebe.png','porta.png','abraco.png','cama.png','canela-quarto-fone.png'],p4='50% 20%',
c1='Ela quase ficou conhecida pelo apelido.',c2='até vocês darem um nome.',
a1='Lembra dela?',a2=f'A ovelhinha que não cabia no {cw("padrão.",92)}',ap=['Sentia tudo forte.','Perguntava demais.','Não parava na fila.'],a3='E o rebanho logo arrumou um <b>apelido</b>.',
b1='“Ovelha negra.”',b2='Um apelido conta o que os outros veem.',b3='Um nome conta',b4='quem ela é.',
rep='ovelha negra · a diferente · a difícil ·',d1='O nome dela é',d2='Escolhido por vocês, <b>voto a voto</b>.',
e1='Por que',e2=f'{cw("Canela?",120)}',e3='Nem branca como o rebanho esperava. Nem negra como o apelido dizia. Marrom, cor de canela: pequena, mas muda o sabor de tudo.',e4='Igual às crianças que <b>fogem do padrão</b>.',
f1='E você?',f2='Qual apelido você ganhou na infância?',f3='conta nos comentários')
O[2]=dict(fotos=['canela-quarto-fone.png','choro.png','abraco.png','porta.png','sofa.png'],
c1='POV: você é a ovelhinha diferente do rebanho',cfs=72,c2='e alguém finalmente te chama pelo nome.',cct=620,tagt=870,
a1='Durante muito tempo,',a2=f'ela foi só {cw("“a diferente”.",88)}',ap=['A sensível demais.','A que pergunta tudo.','A do contra.'],a3='Ninguém perguntou <b>o que ela sentia</b>.',
b1='Até que o rebanho resolveu fazer diferente.',b2='Em vez de um apelido, ela ganhou uma votação.',b3='E a pergunta virou',b4='qual é o seu nome?',
rep='a diferente · a sensível demais · a do contra ·',d1='Prazer,',d2='Agora é assim que <b>ela é chamada</b>.',
e1='O que muda quando',e2=f'chamam pelo {cw("nome",110)}',e3='O rótulo fala de um comportamento. O nome chama uma pessoa inteira, com o jeito, o tempo e a cor dela.',e4='Toda criança merece <b>ser chamada assim</b>.',
f1='Marca aqui',f2='a pessoa que te chamou pelo nome quando todo mundo só via o rótulo.',f3='marca nos comentários')
O[3]=dict(fotos=['bebe.png','porta.png','abraco.png','cama.png','canela-escola-mochila.png'],p4='50% 15%',
c1='O nome que vocês escolheram esconde um detalhe.',cfs=70,cct=640,tagt=800,c2='quase ninguém percebeu.',
a1='Vocês votaram,',a2=f'e o rebanho {cw("decidiu.",96)}',ap=['Votos.','Comentários.','Marcações.'],a3='Obrigada por <b>cada um deles</b>.',
b1='O nome dela é Canela.',b2='Mas, antes de seguir, repara na cor dela.',b3='Dica:',b4='não é branca. nem preta.',
rep='nem branca · nem negra ·',d1='Ela é',dg='marrom.',d2='Nem branca como o rebanho esperava. Nem negra como o apelido dizia.',
e1='E canela é pequena, mas',e1fs=34,e2=f'muda o {cw("sabor",110)} de tudo.',efs=84,e3='Como as crianças que não cabem no padrão: mudam o jeito como o rebanho inteiro enxerga o mundo.',e4='Não é defeito. <b>É tempero.</b>',
f1='E você?',f2='Que palavra descreve o jeito único do seu filho?',f3='conta nos comentários')
O[4]=dict(fotos=['bebe.png','choro.png','abraco.png','canela-escola-mochila.png','porta.png'],p3='50% 12%',
c1='Antes, ela era chamada de muitas coisas.',c2='hoje, ela tem nome.',
a1='Ela já foi chamada de',a2=f'quase {cw("tudo.",104)}',ap=['<s>Ovelha negra.</s>','<s>Difícil.</s>','<s>Exagerada.</s>'],a3='Quase sempre por quem <b>não perguntou</b> o que ela sentia.',
b1='Apelido gruda rápido.',b2='E criança costuma acreditar no que escuta sobre ela.',bfs=84,b3='Por isso, cuidado com',b4='o que vira apelido.',
rep='difícil · exagerada · ovelha negra ·',d1='Agora, ela é',d2='Nome escolhido <b>por vocês</b>.',
e1='Troque o',e2=f'apelido pelo {cw("olhar.",110)}',e3='“Difícil” pode ser “sente muito”. “Exagerada” pode ser “intensa”. “Do contra” pode ser “tem opinião”.',e4='A criança é a mesma. <b>O olhar muda tudo.</b>',
f1='E você?',f2='Qual apelido você trocaria por um olhar mais gentil?',f3='conta nos comentários')
O[5]=dict(fotos=['abraco.png','sofa.png','abraco.png','cama.png','porta.png'],
c1='Para quem cria uma ovelhinha que não cabe no padrão:',cfs=74,c2='esse post é seu.',cct=620,
a1='A família dela também',a2=f'ouviu de {cw("tudo.",104)}',ap=['“Ela é difícil.”','“Falta limite.”','“Mimam demais.”'],a3='E foi aprendendo o jeitinho dela, <b>no tempo dela</b>.',
b1='Ninguém vê o cansaço, as noites, as dúvidas.',b2='Mas cada criança tem o seu ritmo.',b3='E nenhuma criança',b4='vem com manual.',
rep='difícil · sem limite · mimada ·',d1='Hoje, ela tem nome:',d2='E uma família que escolheu <b>enxergá-la por inteiro</b>.',
e1='Se você também',e2=f'cria uma {cw("Canela,",110)}',e3='que você encontre gente que chame seu filho pelo nome, e não pelo rótulo. E que também olhe para você com gentileza.',e4='Ninguém precisa fazer isso <b>sozinho</b>.',
f1='Marca aqui',f2='alguém que cria uma Canela com muito amor.',f3='marca nos comentários')
O[6]=dict(fotos=['bebe.png','porta.png','abraco.png','mamando.png','canela-escola-mochila.png'],p4='50% 15%',
c1='O rebanho errou com ela.',c2='dessa vez, acertou.',cct=470,
a1='Quando ela chegou,',a2=f'o rebanho {cw("estranhou.",96)}',ap=['Cor diferente.','Jeito diferente.','Tempo diferente.'],a3='E o estranhamento <b>virou apelido</b>.',
b1='Até que vocês entraram na história.',b2='E o mesmo rebanho escolheu acolher.',b3='Cada voto dizia:',b4='aqui tem lugar pra você.',
rep='ovelha negra · ovelha negra ·',d1='O nome escolhido pelo rebanho é',d2='Obrigada por <b>cada voto</b> e cada comentário.',
e1='Acolher é',e2=f'abrir {cw("espaço.",110)}',e3='Não é esperar que a criança mude para caber. É ajustar o rebanho para que ela caiba do jeito que é.',e4='Na escola, na família, <b>na festa de fim de ano</b>.',
f1='E você?',f2='Quem te acolheu do jeito que você era?',f3='conta nos comentários')
POST={f'canela-opcao-{k}':build(v) for k,v in O.items()}
