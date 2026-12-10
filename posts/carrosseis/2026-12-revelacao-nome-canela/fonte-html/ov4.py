S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
o=open(S+'ov3.py').read(); exec(o[:o.index('\nO={}')])
N=5
def capa(n,lb,t,fs,ttop,c,ctop):
    return page(n,'rosa2',f'''{lab(lb,170,AMEIXA) if lb else ''}{tit(t,ttop,fs,900)}
{cr(c,ctop,ROSE,80)}
{arch('bebe.png',300,ctop+150,480,min(600,1200-ctop-150),'50% 55%')}
<div class="a P" style="left:90px;top:1250px;font-size:30px;font-weight:600">arraste para o lado →</div>''')
def rebanho(n,t,mid,c):
    return page(n,'rosa2',f'''{tit(t,190,86,900)}
{mid}
{sheep(160,760,'#fff')}{sheep(400,750,'#A8724F',1.15,'#5A3324')}{sheep(680,760,'#fff')}
<div class="a" style="left:90px;top:910px;width:900px;height:4px;border-radius:4px;background:{SALVIA}"></div>
{cr(c,990,ROSE,70,90,900)}''')
def fim(n,t,q,c,sub):
    return page(n,'vinho',f'''{tit(t,180,90,900)}
{txt(q,320,42,900)}
{cr(c,540,PESSEGO,64,90,900)}
<div class="a" style="left:90px;top:740px;width:900px;height:3px;background:rgba(240,235,231,.3)"></div>
{arch('bebe.png',90,800,280,350,'50% 50%')}
{txt(sub,830,34,540,430)}
<div class="a P" style="left:430px;top:990px;padding:16px 30px;border-radius:40px;background:{PESSEGO};color:{VINHO};font-size:28px;font-weight:600">ative as notificações</div>
{logo(430,1110)}''')
X={}
X['A']={1:capa(1,'','Ela ganhou um apelido antes de ganhar um nome.',86,170,'hoje, isso muda.',470),
2:page(2,'vinho',f'''{txt('Na escola, em casa, nas festas de família:',190,36)}
{pills(['o difícil','a dramática','a que dá trabalho','a ovelha negra'],270)}
{tit('Apelido é o que os outros enxergam.',600,84,900)}
<div class="a Rb" style="left:88px;top:800px;width:900px;font-size:84px;color:{PESSEGO};-webkit-text-stroke:2.5px {PESSEGO}">Nome é quem a gente é.</div>
{txt('O rótulo descreve um comportamento. O nome chama uma pessoa.',1020,40,880)}'''),
3:rebanho(3,'Por isso, o nome dela veio de vocês.',txt('O mesmo rebanho que um dia não soube o que fazer com ela.',440,40,900),'e, dessa vez, escolheu acolher.'),
4:reveal(4,'O nome dela é','escolhido por vocês'),
5:fim(5,'E você?','Qual apelido você ganhou na infância?','conta nos comentários','Toda sexta-feira, a <b>Canela</b> aparece aqui no Sextou.')}
X['B']={1:capa(1,'UMA CARTA DA NOSSA OVELHINHA','Para quem me deu um nome.',96,220,'com carinho, de óculos',440),
2:page(2,'vinho',f'''{tit('Me chamavam de muitas coisas.',190,86,900)}
{pills(['o difícil','a dramática','a ovelha negra'],430)}
{txt('Mas quase ninguém perguntava como eu estava.',680,44,880)}
{cr('e a gente acaba acreditando no apelido.',900,PESSEGO,64,90,900)}'''),
3:rebanho(3,'Aí vocês fizeram diferente.',f'''{txt('Cada voto foi alguém dizendo:',420,40,900)}<div class="a Rb" style="left:88px;top:500px;width:900px;font-size:76px;color:{AMEIXA};-webkit-text-stroke:2px {AMEIXA}">“A gente quer te conhecer.”</div>''','o rebanho que me acolheu'),
4:reveal(4,'Agora eu me chamo','e eu amei'),
5:fim(5,'Um pedido meu:','Chama a sua ovelhinha pelo nome hoje.','marca quem te chamou pelo nome, e não pelo rótulo','Com amor, <b>Canela</b> 🤎<br>Toda sexta no Sextou.')}
X['C']={1:capa(1,'','A primeira pergunta que eu faço no consultório não é sobre o problema.',76,170,'é sobre o nome.',470),
2:page(2,'vinho',f'''{txt('As famílias chegam com uma lista:',190,38)}
{pills(['não para quieto','não obedece','explode por tudo'],270,PESSEGO,False)}
{tit('Tudo isso importa.',560,90,900)}
<div class="a Rb" style="left:88px;top:675px;width:900px;font-size:90px;color:{PESSEGO};-webkit-text-stroke:2.5px {PESSEGO}">Mas não vem primeiro.</div>
{txt('Quando a criança vira a lista, a gente para de enxergar quem ela é.',1000,40,880)}'''),
3:page(3,'creme',f'''{txt('Antes, eu pergunto:',190,40)}
<div class="a Rb" style="left:88px;top:270px;width:900px;font-size:88px;line-height:1.12">Qual é o nome dela?<br>Do que ela gosta?</div>
<div class="a" style="left:90px;top:540px;width:900px;height:4px;border-radius:4px;background:{SALVIA}"></div>
{txt('Com a nossa ovelhinha, cheia de apelidos, eu fiz a mesma pergunta a vocês.',610,40,900)}
{cr('e vocês responderam com carinho.',880,ROSE,70,90,900)}'''),
4:reveal(4,'O nome dela é','escolhido por vocês'),
5:fim(5,'Agora eu pergunto:','O que a sua criança tem de mais bonito, que ninguém vê de primeira?','conta nos comentários','Toda sexta-feira, a <b>Canela</b> aparece aqui no Sextou.')}
for nm,D in X.items():
    os.makedirs(S+'ov/curta'+nm,exist_ok=True)
    for k,v in D.items(): open(S+'ov/curta%s/s%02d.html'%(nm,k),'w').write(v)
