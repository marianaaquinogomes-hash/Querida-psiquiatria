exec(open('/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/s2.py').read())
C={}
C[1]=pg('salvia',f'''{reptext('mãe, tô entediado. mãe, tô entediado.',40,1000,520,8,30,.16)}
{cloud(40,170,660,640)}
{H('A frase mais ouvida nas férias',100,280,560,84,CREME)}
<div class="a C" style="left:104px;top:560px;width:520px;line-height:1.1;font-size:62px;color:{PESSEGO};-webkit-text-stroke:.8px {PESSEGO};z-index:9">é uma boa notícia.</div>
{tag('arrasta pro lado',110,690)}
{sticker('n021.jpg',590,600,410,580,'45% 50%',3)}''','top')
dias=[('1','“Que delícia, sem escola!”','m098.jpg'),('3','“Tô entediado.”','m094.jpg'),('5','“Posso ver só mais um vídeo?”','m112.jpg'),('8','“Não tem NADA pra fazer.”','m072.jpg'),('15','“Quando volta a aula?”','m045.jpg')]
rows=''.join(f'<div class="a" style="left:90px;top:{300+i*165}px;width:900px;display:flex;align-items:center;gap:26px;z-index:8"><div class="Rb" style="width:210px;font-size:70px;color:{AMEIXA};-webkit-text-stroke:2px {AMEIXA}">Dia {d}</div><div class="P" style="flex:1;font-size:38px;line-height:1.25">{t}</div><div style="width:120px;height:120px;border:7px solid #fff;border-radius:22px;overflow:hidden;box-shadow:0 10px 20px rgba(40,15,22,.18);transform:rotate({(-1)**i*4}deg)"><img src="{I}{f}" style="width:100%;height:100%;object-fit:cover"></div></div>' for i,(d,t,f) in enumerate(dias))
C[2]=pg('creme',f'''{H('O calendário real das férias:',90,150,900,76)}{rows}''')
C[3]=pg('vinho',f'''{T('O tédio não é um problema para resolver.',120,300,840,38,CREME,'center')}
{H('É um espaço para a criança se encontrar.',90,400,900,96,PESSEGO,'center')}
{T('É nele que ela aprende a',200,720,380,38,CREME)}
{bubble('inventar o próprio jeito de brincar.',480,700,470,280,PESSEGO,46)}''')
C[4]=pg('rosa2',f'''{ghost('tédio',10,340)}
{T('No “nada pra fazer”,',0,190,1080,38,None,'center')}
<div class="a Rb" style="left:0;top:240px;width:1080px;text-align:center;font-size:84px;z-index:8">nascem as {cw('melhores',96)}</div>
{T('brincadeiras.',0,345,1080,40,None,'center',8,'font-weight:600')}
{duo('n052.jpg',0,440,1080,330,'50% 55%',ROSE,.3)}
{joined(['Inventar.','Esperar.','Descobrir.','Frustrar-se um pouco.'],60,710,960,30,110)}
<div class="a Rb" style="left:0;top:890px;width:1080px;text-align:center;font-size:84px;line-height:1.05;z-index:8">Nada disso cabe numa<br>agenda {cw('lotada.',96)}</div>''')
C[5]=pg('rosa',f'''{T('Uma ideia simples:',150,290,440,40)}
<div class="a Rb" style="left:148px;top:350px;width:460px;font-size:96px;z-index:8">a caixa do {cw('tédio.',104)}</div>
{duo('n088.jpg',640,260,310,360,'50% 50%')}
{box('Papel, fita, sucata, tinta, livros. Material simples, sem instrução.',150,680,800,AMEIXA,CREME,38)}
{T('A criança decide <b>o que fazer com ele</b>.',150,930,800,40,None,'center')}''')
C[6]=pg('rosa2',f'''{T('Mas tédio não é',0,190,1080,40,None,'center')}
<div class="a Rb" style="left:0;top:250px;width:1080px;text-align:center;font-size:84px;z-index:8">deixar {cw('solto.',96)}</div>
{duo('n076.jpg',110,400,860,400,'50% 50%')}
{joined(['Hora de dormir parecida.','Refeições conhecidas.','Telas combinadas antes.'],150,770,780,30,140)}
{T('Algumas referências dão <b>começo, meio e fim</b> ao dia.',150,990,780,40,None,'center')}''')
C[7]=pg('creme',f'''{reptext('Não precisa ser perfeita.',90,250,360,7,24,.12)}{reptext('Não precisa ser perfeita.',640,520,350,7,24,.12)}
<div class="a Rb" style="left:0;top:280px;width:1080px;text-align:center;font-size:92px;line-height:1;z-index:8">A rotina das férias<br>não precisa ser<br>{cw('perfeita.',120)}</div>
{box('Avós, tios, colônia de férias, revezamento entre famílias: cada casa faz do seu jeito.',150,700,780,PESSEGO,VINHO,38,40,'30px 44px')}
{T('Precisa ser <b>previsível</b>.',90,990,900,48,None,'center')}''')
C[8]=pg('rosa',f'''{duo('n063.jpg',0,0,1080,1350,'50% 60%',AMEIXA,.5)}
<div class="a Rb" style="left:0;top:190px;width:1080px;text-align:center;font-size:104px;color:{PESSEGO};-webkit-text-stroke:2.5px {PESSEGO};z-index:8">Férias são uma {cw('pausa.',120,CREME)}</div>
{box('Qual era a sua brincadeira favorita quando você “não tinha nada pra fazer”?',110,800,860,'rgba(247,217,212,.92)',VINHO,38,30,'28px 40px')}
{box('Conta nos comentários.',110,990,420,'rgba(244,195,190,.92)',VINHO,34,30,'22px 30px')}
{box('Salve este post.',550,990,420,'rgba(244,195,190,.92)',VINHO,34,30,'22px 30px')}
{logo2(330,1150,True)}''','top')
POST={'ferias-tedio':C}
