exec(open('/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/story.py').read().split("body=f'''")[0])
def cwm(t,fs,c=None): return cw(t,fs,c).replace('style="','style="margin-left:26px;',1)
def item(ic,tt,l,top,w=900,bg='#fff'):
    return f'<div class="a P" style="left:{l}px;top:{top}px;width:{w}px;box-sizing:border-box;background:{bg};border-radius:30px;padding:22px 32px;display:flex;gap:24px;align-items:center;font-size:32px;line-height:1.25;box-shadow:0 10px 22px rgba(40,15,22,.07);z-index:8"><span style="font-size:46px">{ic}</span><span>{tt}</span></div>'
Q={}
Q[1]=pg('rosa2',f'''<div class="a P" style="left:0;top:130px;width:1080px;text-align:center;font-size:40px;z-index:9">acabaram as aulas…</div>
{ads('férias do<br>remédio?',0,190,1080,132)}
{sticker('n054.jpg',230,540,620,560,'50% 40%',-3)}
<div class="a C" style="left:0;top:1145px;width:1080px;text-align:center;font-size:60px;color:{AMEIXA};-webkit-text-stroke:.8px {AMEIXA};z-index:9">o que vale saber antes de pausar</div>
{tag('arrasta →',830,1225)}''','top')
Q[2]=pg('creme',f'''{reptext('depende · depende · depende · depende · depende ·',60,1150,960,4,26,.13)}
<div class="a P" style="left:0;top:220px;width:1080px;text-align:center;font-size:40px;z-index:9">A resposta curta é:</div>
<div class="a Rb" style="left:0;top:290px;width:1080px;text-align:center;font-size:150px;z-index:8">{cw('depende.',190)}</div>
{joined(['do<br>remédio','da<br>criança','do<br>momento'],120,560,840,36,150,AMEIXA,CREME)}
{box('Por isso, essa decisão <b>nunca deve ser tomada sozinha</b>, sem conversar com quem acompanha o seu filho.',130,820,820,PESSEGO,VINHO,36)}''')
Q[3]=pg('salvia',f'''<div class="a Rb" style="left:90px;top:200px;width:900px;font-size:80px;line-height:1.04;z-index:8">Quando a pausa<br>pode ser {cwm('conversada',100)}</div>
{T('No <b>TDAH</b>, alguns estimulantes permitem <b>pausas planejadas</b>, sempre com orientação médica. [REVISAR]'.replace(' [REVISAR]',''),90,450,900,36)}
<div class="a P" style="left:90px;top:600px;font-size:26px;font-weight:700;letter-spacing:.08em;color:{AMEIXA};z-index:9">ÀS VEZES, PARA:</div>
{item('🍽️','recuperar o apetite',90,650)}
{item('📏','ganhar peso e acompanhar o crescimento',90,780)}
{item('🔍','reavaliar se o remédio ainda é necessário',90,910)}
{T('É uma decisão feita <b>junto</b> com o médico, nunca por conta própria.',90,1080,900,32,None,'center')}''')
Q[4]=pg('rosa',f'''{ghost('férias',1090,260)}
<div class="a" style="left:0;top:280px;width:1080px;display:flex;justify-content:center;z-index:9"><div style="position:relative;transform:rotate(-2deg)">
<div style="position:absolute;left:14px;top:14px;right:-14px;bottom:-14px;border:4px solid {VINHO};border-radius:999px"></div>
<div class="Rb" style="position:relative;background:{PESSEGO};border-radius:999px;padding:26px 60px 34px;font-size:64px;color:{VINHO};-webkit-text-stroke:2px {VINHO};white-space:nowrap">O TDAH não tira<span style="margin-left:22px"></span>{cw('férias',82,AMEIXA)}</div>
<div class="C" style="position:absolute;left:-46px;top:-30px;font-size:60px;color:{ROSE}">✦</div><div class="C" style="position:absolute;right:-50px;bottom:-40px;font-size:46px;color:{AMEIXA}">✦</div></div></div>
{T('Ele não aparece só na sala de aula. Também está:',90,520,900,36,None,'center')}
{pillrow(['🏠 na convivência em casa','🤝 nas amizades','⚽ nos esportes','🚲 na segurança'],610,36,'#fff',VINHO,True,90,900)}
{box('A impulsividade pode aumentar o risco de acidentes na piscina, na rua e na bicicleta. Para muitas crianças, <b>manter o remédio nas férias é o melhor caminho.</b>',110,860,860,AMEIXA,CREME,33)}''')
Q[5]=pg('vinho',f'''<div class="a P" style="left:0;top:200px;width:1080px;text-align:center;font-size:42px;color:{CREME};z-index:9">⚠️ atenção:</div>
<div class="a Rb" style="left:0;top:265px;width:1080px;text-align:center;font-size:84px;line-height:1.05;color:{CREME};-webkit-text-stroke:2.5px {CREME};z-index:8">não suspenda<br>por conta{cwm('própria',104,PESSEGO)}</div>
{pillrow(['antidepressivos','estabilizadores de humor','antipsicóticos','remédios para ansiedade'],530,38,CREME,VINHO,True,90,900)}
{box('Parar de repente pode trazer <b>sintomas de retirada</b> e a <b>volta dos sintomas</b>, justo quando a rotina muda.',110,820,860,PESSEGO,VINHO,34)}''')
Q[6]=pg('creme',f'''<div class="a Rb" style="left:0;top:200px;width:1080px;text-align:center;font-size:88px;line-height:1.05;z-index:8">Férias da escola<br>≠ férias do{cwm('cuidado',110)}</div>
{sticker('n087.jpg',350,480,380,420,'50% 50%',3)}
{T('Antes de qualquer mudança, converse com o médico que acompanha o seu filho. <b>Cada criança tem o seu plano.</b>',120,980,840,36,None,'center')}''')
Q[7]=pg('salvia',f'''<div class="a Rb" style="left:0;top:220px;width:1080px;text-align:center;font-size:80px;line-height:1.06;z-index:8">E aí na sua casa,<br>vocês costumam<br>pausar ou{cwm('manter?',100)}</div>
{box('💬 Me conta nos comentários<br>📌 Salve e mande para outra família que está com essa dúvida',150,590,780,'#fff',VINHO,32)}
<div class="a" style="left:0;top:880px;width:1080px;display:flex;justify-content:center;z-index:12"><img src="file://{S}simbolo.png" style="height:76px"></div>
<div class="a P" style="left:0;top:990px;width:1080px;text-align:center;font-size:28px;line-height:1.45;color:{VINHO};z-index:9"><b>Dra. Mariana Aquino</b><br>Médica pediatra · Pós-graduada em Psiquiatria Infantil<br>CRM 52-1253247 · RQE 59.816</div>
{T('Conteúdo informativo. Não substitui a consulta.',90,1170,900,24,ROSE,'center')}''')
POST={'ferias-medicacao':Q}
