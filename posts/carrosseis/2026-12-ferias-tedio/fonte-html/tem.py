S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
o=open(S+'natal.py').read(); exec(o[:o.index('\nP={}')])
def pills(items,top,c=PESSEGO,strike=False,fs=32,q=False):
    sp=''.join(f'<span style="border:3px solid {c};border-radius:40px;padding:10px 28px;color:{c};{"text-decoration:line-through" if strike else ""}">{"“"+t+"”" if q else t}</span>' for t in items)
    return f'<div class="a P" style="left:90px;top:{top}px;width:900px;display:flex;flex-wrap:wrap;gap:18px 20px;font-size:{fs}px;font-weight:600">{sp}</div>'
import os
def photo(f,l,t,w,h,pos='50% 30%'):
    return f'<div class="a" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px;border-radius:{w//2}px {w//2}px 28px 28px;overflow:hidden;border:10px solid #fff;box-shadow:0 18px 36px rgba(40,15,22,.22);z-index:3"><img src="{I}{f}" style="width:100%;height:100%;object-fit:cover;object-position:{pos}"></div>'
def line(top): return f'<div class="a" style="left:90px;top:{top}px;width:900px;height:4px;border-radius:4px;background:{SALVIA}"></div>'
def swipe(): return '<div class="a P" style="left:90px;top:1250px;font-size:30px;font-weight:600">arraste para o lado →</div>'
def big2(a,b,top,fs=92,c2=PESSEGO):
    return f'''{tit(a,top,fs,900)}<div class="a Rb" style="left:88px;top:{top+int(fs*2.25)}px;width:900px;font-size:{fs}px;color:{c2};-webkit-text-stroke:2.5px {c2}">{b}</div>'''
def closing(n,q,f,pos='50% 30%'):
    return page(n,'vinho',f'''{photo(f,610,160,380,620,pos)}
{tit('E você?',190,96,480)}
{txt(q,350,40,470)}
{cr('conta nos comentários',870,PESSEGO,76,90,900)}
{txt('Salve este post e mande para quem precisa ler.',1000,34,900)}
{logo(90,1130)}''')
POSTS={}
# ===== ADOLESCENTE =====
N=7; A={}
A[1]=page(1,'rosa2',f'''{bub('Como foi seu dia?',90,170,'R',AMEIXA,CREME,36)}
{bub('normal',90,280,'L','#fff',VINHO,36)}
{tit('Antes ele contava tudo. Agora, tudo é “normal”.',430,90,900)}
{cr('e o silêncio assusta.',760,ROSE,80)}
{photo('foto-8-sofa.jpg',590,850,400,360,'50% 25%')}
{swipe()}''')
A[2]=page(2,'creme',f'''{lab('PEQUENO DICIONÁRIO DO ADOLESCENTE',170,AMEIXA)}
{bub('“Normal.”',90,240,'L','#fff',VINHO,40)}
{txt('Aconteceu coisa demais para resumir agora.',350,36,900)}
{bub('“Nada.”',90,480,'L','#fff',VINHO,40)}
{txt('Não quero falar disso na frente de todo mundo.',590,36,900)}
{bub('“Nada não.”',90,720,'L','#fff',VINHO,40)}
{txt('Tem algo, sim. Mas não agora.',830,36,900)}
{line(960)}
{cr('quase nunca “nada” quer dizer nada.',1020,ROSE,64,90,900)}''')
A[3]=page(3,'vinho',f'''{big2('Ele não parou de falar com você.','Parou de falar no interrogatório.',230,92)}
{txt('Pergunta atrás de pergunta, na hora que a gente escolhe, soa como cobrança. E adolescente se defende de cobrança com silêncio.',720,40,880)}''')
A[4]=page(4,'rosa',f'''{tit('Repare onde as melhores conversas acontecem:',170,78,900)}
{num('1','no carro, sem precisar olhar nos olhos.',430)}
{num('2','na cozinha, com as mãos ocupadas.',590)}
{num('3','tarde da noite, quando a casa silencia.',750)}
{num('4','num meme que ele te manda.',910)}
{cr('lado a lado, não cara a cara.',1100,ROSE,70,0,1080,'center')}''')
A[5]=page(5,'creme',f'''{txt('Quando ele contar algo difícil, antes de aconselhar, pergunte:',190,40,900)}
<div class="a Rb" style="left:88px;top:380px;width:900px;font-size:86px;color:{AMEIXA};-webkit-text-stroke:2.5px {AMEIXA}">“Você quer minha opinião ou quer que eu só escute?”</div>
{line(820)}
{txt('Sem correção imediata. Sem comparação. Sem palestra.',880,40,900)}
{cr('é assim que a porta fica aberta.',1040,ROSE,70)}''')
A[6]=page(6,'vinho',f'''{big2('Querer privacidade é esperado.','Se fechar para tudo, não.',200,86)}
{txt('Vale procurar ajuda se, por semanas, você notar:',650,38,900)}
{pills(['isolamento de todos, não só de você','perda de interesse no que gostava','mudança forte no sono, apetite ou humor'],730,PESSEGO,False,30)}
{cr('aí, converse com um profissional.',1020,PESSEGO,70,90,900)}''')
A[7]=closing(7,'Qual foi a última coisa que seu filho te contou sem você perguntar?','foto-8-sofa.jpg','50% 25%')
POSTS['adolescente-contava-tudo']=(A,'''# Legenda: "Antes ele contava tudo"

Slides: 1) Antes ele contava tudo · 2) Pequeno dicionário do adolescente · 3) Parou de falar no interrogatório · 4) Onde as conversas acontecem · 5) Opinião ou só escuta? · 6) Privacidade x isolamento · 7) E você?

## Legenda

Muitos pais me contam que sentem falta do filho que voltava da escola narrando o dia inteiro. Esse afastamento costuma fazer parte do crescimento: o adolescente está construindo um mundo próprio, e isso não significa que ele deixou de precisar de você.

O que muda é o jeito de chegar perto. Menos perguntas em sequência, mais presença nos momentos comuns: o caminho de carro, a louça, o meme compartilhado. E, quando ele finalmente falar, ouvir antes de consertar.

Fique atento apenas quando o silêncio vira isolamento de tudo e de todos, por semanas. Nesse caso, vale conversar com um profissional.

Qual foi a última coisa que seu filho te contou sem você perguntar? Conta aqui.

Se você ou alguém próximo estiver em sofrimento, ligue 188 (CVV) ou, em emergência, 192 (SAMU).

#Adolescência #PsiquiatriaInfantil #RelaçãoEntrePaisEFilhos
''')
# ===== BOLETIM =====
B={}
B[1]=page(1,'rosa2',f'''{lab('O BOLETIM CHEGOU',170,AMEIXA)}
{tit('Meu filho tirou 5. E agora?',220,104,900)}
{cr('antes da bronca, arrasta pro lado.',470,ROSE,70,90,480)}
{photo('foto-6.jpg',590,560,400,640,'50% 30%')}
<div class="a" style="left:90px;top:760px;width:400px;height:330px;border-radius:24px;background:#fff;box-shadow:0 14px 30px rgba(40,15,22,.12);transform:rotate(-3deg);z-index:4">
<div class="P" style="padding:26px 30px;font-size:24px;letter-spacing:.14em;font-weight:600;color:#8b7078">BOLETIM · 4º BIMESTRE</div>
<div class="P" style="padding:0 30px;font-size:30px;display:flex;justify-content:space-between">Matemática<b class="R" style="font-size:44px;color:{ROSE}">5,0</b></div>
<div class="P" style="padding:14px 30px 0;font-size:30px;display:flex;justify-content:space-between">Português<b class="R" style="font-size:44px">7,5</b></div>
<div class="P" style="padding:14px 30px 0;font-size:30px;display:flex;justify-content:space-between">Ciências<b class="R" style="font-size:44px">8,0</b></div></div>
{swipe()}''')
def card(l,t,ttl,body,rot):
    return f'<div class="a" style="left:{l}px;top:{t}px;width:420px;background:#fff;border-radius:26px;padding:34px;box-sizing:border-box;transform:rotate({rot}deg);box-shadow:0 14px 30px rgba(40,15,22,.12)"><div class="Rb" style="font-size:96px;color:{ROSE};-webkit-text-stroke:2px {ROSE}">5,0</div><div class="P" style="font-size:24px;letter-spacing:.14em;font-weight:600;color:#8b7078;margin:8px 0 14px">{ttl}</div><div class="P" style="font-size:31px;line-height:1.35">{body}</div></div>'
B[2]=page(2,'creme',f'''{tit('Duas crianças tiraram a mesma nota.',170,84,900)}
{card(90,500,'CRIANÇA 1','Estudou a semana inteira. Na hora da prova, deu branco.',-2)}
{card(570,530,'CRIANÇA 2','Não conseguiu ficar sentada para estudar nem 10 minutos.',2)}
{cr('mesma nota. histórias opostas.',1060,ROSE,72,0,1080,'center')}''')
B[3]=page(3,'vinho',f'''{big2('A nota mostra onde a criança chegou.','Não mostra o caminho.',240,90)}
{txt('E é no caminho que a gente descobre do que ela precisa.',740,44,880)}''')
B[4]=page(4,'rosa',f'''{tit('O que pode estar por trás de uma nota baixa:',170,78,900)}
{pills(['dificuldade de aprendizagem','sono ruim','ansiedade na prova','desatenção','problema de visão ou audição','algo difícil acontecendo na escola'],430,AMEIXA,False,31)}
{line(820)}
{cr('nem sempre é falta de esforço.',890,ROSE,80,90,900)}''')
B[5]=page(5,'creme',f'''{lab('TROQUE A PERGUNTA',170,AMEIXA)}
<div class="a P" style="left:90px;top:230px;width:900px;font-size:44px;color:#9c8088;text-decoration:line-through;text-decoration-thickness:3px">“Por que você não tirou uma nota melhor?”</div>
{tit('Como foi chegar até aqui?',420,84,900)}
{tit('Em que matéria você se sentiu mais seguro?',640,84,900)}
{cr('a resposta conta mais do que a nota.',1060,ROSE,60,0,1080,'center')}''')
B[6]=page(6,'rosa2',f'''{tit('Vale investigar quando:',170,90,900)}
{num('1','as notas caem de repente.',420)}
{num('2','ele se esforça muito e o resultado não aparece.',570)}
{num('3','surgem choro, dor de barriga ou recusa antes da escola.',740)}
{num('4','a escola percebe o mesmo que você.',910)}
{cr('a escola e o pediatra são bons parceiros nisso.',1070,ROSE,60,90,900)}''')
B[7]=closing(7,'O que o seu filho conquistou este ano que não aparece no boletim?','foto-5.jpg','50% 25%')
POSTS['boletim-tirou-5']=(B,'''# Legenda: "Meu filho tirou 5. E agora?"

Slides: 1) Meu filho tirou 5 · 2) Duas crianças, a mesma nota · 3) A nota não mostra o caminho · 4) O que pode estar por trás · 5) Troque a pergunta · 6) Vale investigar quando · 7) E você?

## Legenda

O boletim é uma fotografia de um momento, não o filme inteiro. Antes de qualquer conversa sobre nota, vale olhar para o ano todo: o que ficou mais fácil, em que momento ele pediu ajuda, o que mudou no sono, no humor, na vontade de ir para a escola.

Uma nota baixa pode ter muitas explicações, e quase nenhuma delas se resolve com bronca. Quando a criança se sente acusada, ela se fecha. Quando se sente vista, ela conta o que está difícil.

Se você percebe um esforço grande sem resultado, ou uma queda repentina, converse com a escola e com o pediatra. Às vezes, uma avaliação mais completa responde perguntas que o boletim não responde.

E me conta: o que o seu filho conquistou este ano que não aparece no boletim?

#DesempenhoEscolar #PsiquiatriaInfantil #FamíliaEEscola
''')
# ===== FÉRIAS / TÉDIO =====
C={}
C[1]=page(1,'rosa2',f'''{bub('Mãe, tô entediado.',90,180,'L','#fff',VINHO,48)}
{tit('A frase mais ouvida das férias é uma boa notícia.',360,88,900)}
{cr('juro.',660,ROSE,90)}
{photo('foto-1.jpg',570,640,420,570,'50% 35%')}
{swipe()}''')
C[2]=page(2,'creme',f'''{lab('O CALENDÁRIO REAL DAS FÉRIAS',170,AMEIXA)}
<div class="a" style="left:90px;top:230px;width:900px">
{''.join(f'<div style="display:flex;align-items:center;gap:30px;margin-bottom:70px"><div class="Rb" style="width:240px;font-size:72px;color:{AMEIXA};-webkit-text-stroke:2px {AMEIXA}">Dia {d}</div><div class="P" style="font-size:40px;line-height:1.3;flex:1">{t}</div></div>' for d,t in [('1','“Que delícia, sem escola!”'),('3','“Tô entediado.”'),('5','“Posso ver só mais um vídeo?”'),('8','“Não tem NADA pra fazer nessa casa.”'),('15','“Quando volta a aula?”')])}</div>
{cr('se identificou? calma, tem solução.',1110,ROSE,64,0,1080,'center')}''')
C[3]=page(3,'vinho',f'''{big2('O tédio não é um problema para resolver.','É um espaço para a criança se encontrar.',200,86)}
{txt('Quando a gente preenche cada minuto, tira dela a chance de inventar o próprio jeito de brincar.',760,40,880)}''')
C[4]=page(4,'rosa',f'''{tit('No “nada pra fazer”, a criança aprende a:',170,80,900)}
{num('1','inventar uma brincadeira do zero.',440)}
{num('2','esperar, sem tela, sem pressa.',600)}
{num('3','descobrir do que ela gosta de verdade.',760)}
{num('4','lidar com um pouco de frustração.',920)}
{cr('e nada disso cabe numa agenda lotada.',1090,ROSE,64,0,1080,'center')}''')
C[5]=page(5,'creme',f'''{tit('Mas tédio não é deixar solto.',170,86,900)}
{txt('Algumas referências ajudam o dia a ter começo, meio e fim:',380,38,900)}
{num('1','horários parecidos para dormir e acordar.',520)}
{num('2','refeições em horários conhecidos.',690)}
{num('3','telas combinadas antes, não na hora.',850)}
{num('4','uma “caixa do tédio”: papel, fita, sucata, livros.',1010)}''')
C[6]=page(6,'rosa2',f'''{tit('E para quem trabalha enquanto os filhos estão de férias:',170,78,900)}
{txt('Avós, tios, colônia de férias, revezamento entre famílias. A rotina não precisa ser igual em todas as casas.',500,40,900)}
{line(780)}
<div class="a Rb" style="left:88px;top:860px;width:900px;font-size:84px;color:{AMEIXA};-webkit-text-stroke:2.5px {AMEIXA}">Não precisa ser perfeita. Precisa ser previsível.</div>''')
C[7]=closing(7,'Qual era a sua brincadeira favorita quando você “não tinha nada pra fazer”?','foto-1.jpg','50% 35%')
POSTS['ferias-tedio']=(C,'''# Legenda: "Mãe, tô entediado"

Slides: 1) A frase mais ouvida das férias · 2) O calendário real das férias · 3) O tédio é um espaço · 4) O que a criança aprende · 5) Tédio não é deixar solto · 6) Para quem trabalha nas férias · 7) E você?

## Legenda

Nas férias, muitos pais sentem que precisam ocupar cada hora do dia. E aí vem a culpa quando a criança reclama que não tem nada para fazer.

Só que um pouco de tédio faz bem. É nesse intervalo, sem tela e sem programação, que a criança inventa, imagina e descobre do que gosta. O nosso papel não é acabar com o tédio, é deixar materiais simples por perto e algumas referências fixas no dia, como sono e refeições.

E, para as famílias que seguem trabalhando, vale lembrar: a rotina das férias pode passar pela casa dos avós, pela colônia ou por um revezamento. O que acalma é a criança saber o que esperar.

Qual era a sua brincadeira favorita quando você "não tinha nada pra fazer"? Conta aqui.

#FériasEscolares #PsiquiatriaInfantil #InfânciaComRespeito
''')

def stk(f,l,t,w,rot=0,z=8):
    return f'<div class="a" style="left:{l}px;top:{t}px;width:{w}px;transform:rotate({rot}deg);border:8px solid #fff;border-radius:22px;overflow:hidden;box-shadow:0 12px 26px rgba(40,15,22,.22);z-index:{z};background:#fff"><img src="{I}{f}" style="width:100%;display:block"></div>'
# ---- memes: adolescente
A[2]=A[2].replace('<div class="tex">',stk('m171.jpg',780,740,210,5)+'<div class="tex">',1).replace('width:900px;text-align:left;top:1020px','width:640px;text-align:left;top:1020px').replace('left:90px;top:960px;width:900px','left:90px;top:960px;width:640px')
A[4]=A[4].replace("{num('4','num meme que ele te manda.',910)}","")
A[4]=A[4].replace('<div class="tex">',num('4','num meme que ele te manda.',910)+stk('m174.jpg',830,860,170,6)+'<div class="tex">',1)
A[5]=A[5].replace('<div class="tex">',stk('m166.jpg',730,1010,250,-4)+'<div class="tex">',1).replace('top:1040px;font-size:70px','top:1040px;font-size:62px').replace('width:900px;text-align:left;top:1040px','width:600px;text-align:left;top:1040px')
# ---- boletim
B[2]=B[2].replace('<div class="tex">',stk('m135.jpg',330,360,190,6,9)+stk('m048.jpg',820,390,170,-5,9)+'<div class="tex">',1)
B[4]=B[4].replace('<div class="tex">',stk('m154.jpg',760,1000,220,5)+'<div class="tex">',1)
# ---- férias
dias=[('m098.jpg',-5),('m094.jpg',4),('m112.jpg',-3),('m072.jpg',5),('m045.jpg',-4)]
ex=''.join(stk(f,850,215+i*142,118,r) for i,(f,r) in enumerate(dias))
C[2]=C[2].replace('<div class="tex">',ex+'<div class="tex">',1)
C[3]=C[3].replace('tira dela a chance de inventar o próprio jeito de brincar.',"tira dela a chance de inventar o próprio jeito de brincar.")
C[3]=C[3].replace('<div class="tex">',polar('n021.jpg',600,820,360,330,'modo tédio: ativado',4,'50% 45%')+'<div class="tex">',1)
C[3]=C[3].replace('top:760px;width:880px','top:760px;width:470px')
C[4]=C[4].replace('<div class="tex">',polar('n052.jpg',690,420,280,380,'cabana',4,'50% 50%')+'<div class="tex">',1)
for k in ("inventar uma brincadeira do zero.","esperar, sem tela, sem pressa.","descobrir do que ela gosta de verdade.","lidar com um pouco de frustração."):
    pass

def numw(n,t,top,w):
    return num(n,t,top).replace('width:740px',f'width:{w}px')
C[2]=C[2].replace('left:90px;top:230px;width:900px','left:90px;top:230px;width:740px')
c4=C[4]
for n,t,top in (('1','inventar uma brincadeira do zero.',440),('2','esperar, sem tela, sem pressa.',600),('3','descobrir do que ela gosta de verdade.',760),('4','lidar com um pouco de frustração.',920)):
    c4=c4.replace(num(n,t,top),numw(n,t,top,410))
C[4]=c4

for nm,(D,leg) in POSTS.items():
    os.makedirs(S+'tem/'+nm,exist_ok=True)
    for k,v in D.items(): open(S+'tem/%s/s%02d.html'%(nm,k),'w').write(v)
    open(S+'tem/%s/legenda.md'%nm,'w').write(leg)
