exec(open('/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/s2.py').read())
A={}
# 1 capa: nuvem + foto adesivo (modelo 20)
A[1]=pg('salvia',f'''{reptext('como foi seu dia? normal. como foi seu dia? normal.',40,980,520,9,30,.16)}
{cloud(40,170,660,640)}
{H('Antes ele<br>contava tudo.',100,290,560,92,CREME)}
<div class="a C" style="left:104px;top:500px;width:500px;line-height:1.1;font-size:62px;color:{PESSEGO};-webkit-text-stroke:.8px {PESSEGO};z-index:9">agora, tudo é “normal”.</div>
{tag('arrasta pro lado',110,680)}
{sticker('p3capa.jpg',600,600,400,580,'50% 30%',3)}''','top')
# 2 balões (modelo 17)
def bq(t,top): return f'<div class="a P" style="left:90px;top:{top}px;background:{ROSE};color:{CREME};font-size:36px;font-weight:600;padding:18px 34px;border-radius:34px 34px 34px 8px;z-index:5">{t}</div>'
def br(t,top): return f'<div class="a P" style="right:90px;top:{top}px;background:{VINHO};color:{CREME};font-size:36px;font-weight:600;padding:18px 34px;border-radius:34px 34px 8px 34px;z-index:5">{t}</div>'
def tr(t,top): return f'<div class="a C" style="right:96px;top:{top}px;font-size:40px;color:{ROSE};-webkit-text-stroke:.6px {ROSE};z-index:5">{t}</div>'
A[2]=pg('creme',f'''{H('Conversa típica:',90,150,900,80)}
{bq('Como foi seu dia?',300)}{br('Normal.',400)}{tr('= aconteceu coisa demais',490)}
{bq('E na escola?',600)}{br('Nada.',700)}{tr('= não quero falar disso agora',790)}
{bq('Tá tudo bem?',900)}{br('Tá.',1000)}{tr('= talvez não',1090)}''')
# 3 vinho + balão contorno (modelo 22)
A[3]=pg('vinho',f'''{T('Pergunta atrás de pergunta parece cuidado.',120,300,840,38,CREME,'center')}
{H('Mas, para ele, soa como interrogatório.',90,400,900,96,PESSEGO,'center')}
{T('E adolescente costuma se defender de cobrança com',200,700,420,36,CREME)}
{bubble('silêncio.',520,760,420,240,PESSEGO,72)}''')
# 4 título + cursiva + faixa de foto + pílulas unidas (modelo 23)
A[4]=pg('rosa',f'''{T('Às vezes, o silêncio é só',0,190,1080,40,None,'center')}
<div class="a Rb" style="left:0;top:250px;width:1080px;text-align:center;font-size:78px;z-index:8">um mundo novo {cw('nascendo.',84)}</div>
{duo('p3praia.jpg',110,400,860,400,'50% 35%')}
{joined(['Opiniões próprias.','Amizades.','Novos interesses.'],170,740,740,34,140)}
{T('Querer privacidade não é, necessariamente, querer <b>menos afeto</b>.',150,960,780,40,None,'center')}''')
# 5 palavra gigante + faixa + pílulas (modelo 25)
A[5]=pg('rosa2',f'''{ghost('conversa',20,300)}
{T('As melhores conversas',0,150,1080,38,None,'center')}
<div class="a Rb" style="left:0;top:200px;width:1080px;text-align:center;font-size:84px;z-index:8">acontecem {cw('de lado,',88).replace('style="','style="margin-left:18px;',1)}</div>
{T('não cara a cara.',0,305,1080,40,None,'center',8,'font-weight:600')}
{duo('n096.jpg',110,390,860,560,'50% 60%',ROSE,.3,28)}
{joined(['No carro.','Na cozinha.','Tarde da noite.','Num meme.'],90,890,900,30,110)}
<div class="a Rb" style="left:0;top:1045px;width:1080px;text-align:center;font-size:76px;line-height:1.05;z-index:8">O vínculo mora nos<br>momentos {cw('comuns.',88).replace('style="','style="margin-left:18px;',1)}</div>''')
# 6 texto + foto quadrada + caixa (modelo 24)
A[6]=pg('rosa',f'''{T('Quando ele contar algo difícil,',150,280,440,34)}
<div class="a Rb" style="left:148px;top:400px;width:460px;font-size:80px;z-index:8">antes de aconselhar, {cw('pergunte:',92)}</div>
{duo('m166.jpg',620,260,330,400,'50% 40%')}
{box('“Você quer minha opinião ou quer que eu só escute?”',150,700,800,AMEIXA,CREME,42)}
{T('Sem correção imediata. <b>Sem comparação. Sem palestra.</b>',150,930,800,38,None,'center')}''')
# 7 creme texto repetido + caixa rosa (modelo 26)
A[7]=pg('creme',f'''{reptext('Querer privacidade é esperado.',90,250,360,7,24,.12)}{reptext('Querer privacidade é esperado.',640,500,350,7,24,.12)}
<div class="a Rb" style="left:0;top:300px;width:1080px;text-align:center;font-size:104px;line-height:1;z-index:8">Querer<br>privacidade é<br>{cw('esperado.',120)}</div>
{box('Vale procurar ajuda se, por semanas, ele se afastar de <b>todos</b>, perder o interesse pelo que gostava ou mudar muito o sono, o apetite ou o humor.',150,720,780,PESSEGO,VINHO,36,40,'30px 44px')}
{T('Aí, converse com um profissional.',90,1030,900,42,None,'center',8,'font-weight:600')}''')
# 8 fechamento
A[8]=pg('rosa2',f'''{ring('foto-8-sofa.jpg',620,150,370,600,'50% 25%')}
{H('E você?',90,180,500,104)}
{T('Qual foi a última coisa que seu filho te contou sem você perguntar?',90,340,500,40)}
<div class="a C" style="left:96px;top:820px;font-size:80px;color:{ROSE};-webkit-text-stroke:.9px {ROSE}">conta nos comentários</div>
{T('Salve este post e mande para quem precisa ler.',90,960,900,34)}
{logo2(90,1100)}''',None)
POST={'adolescente-contava-tudo':A}
