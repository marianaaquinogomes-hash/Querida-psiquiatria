exec(open('/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/s2.py').read())
B={}
bol=f'''<div class="a" style="left:110px;top:900px;width:400px;border-radius:24px;background:#fff;box-shadow:0 14px 30px rgba(40,15,22,.15);transform:rotate(-4deg);z-index:7;padding-bottom:22px">
<div class="P" style="padding:24px 30px 10px;font-size:22px;letter-spacing:.14em;font-weight:600;color:#8b7078">BOLETIM · 4º BIMESTRE</div>
<div class="P" style="padding:6px 30px 0;font-size:30px;display:flex;justify-content:space-between">Matemática<b class="R" style="font-size:44px;color:{ROSE}">5,0</b></div>
<div class="P" style="padding:6px 30px 0;font-size:30px;display:flex;justify-content:space-between">Português<b class="R" style="font-size:44px">7,5</b></div>
<div class="P" style="padding:6px 30px 0;font-size:30px;display:flex;justify-content:space-between">Ciências<b class="R" style="font-size:44px">8,0</b></div></div>'''
B[1]=pg('salvia',f'''{cloud(40,170,660,620)}
{H('Meu filho<br>tirou 5.',100,290,560,100,CREME)}
<div class="a C" style="left:104px;top:520px;font-size:76px;color:{PESSEGO};-webkit-text-stroke:.8px {PESSEGO};z-index:9">e agora?</div>
{tag('arrasta pro lado',110,660)}
{bol}
{sticker('foto-6.jpg',600,560,400,640,'50% 30%',3)}''','top')
B[2]=pg('rosa',f'''{duo('n086.jpg',0,0,1080,1350,'50% 50%',AMEIXA,.62)}
{H('Duas crianças tiraram a mesma nota.',90,190,900,96,PESSEGO,'center')}
{pillrow(['Uma estudou a semana inteira e deu branco.','A outra não conseguiu sentar para estudar.'],560,34)}
<div class="a P" style="left:0;top:860px;width:1080px;text-align:center;font-size:44px;color:{CREME};font-weight:600;z-index:9"><span style="border-bottom:3px solid {CREME};padding-bottom:6px">Mesma nota. Histórias opostas.</span></div>''','top')
B[3]=pg('creme',f'''{reptext('A nota não mostra o caminho.',90,250,360,7,24,.12)}{reptext('A nota não mostra o caminho.',640,520,350,7,24,.12)}
<div class="a Rb" style="left:0;top:300px;width:1080px;text-align:center;font-size:100px;line-height:1;z-index:8">A nota mostra<br>onde a criança<br>{cw('chegou.',120)}</div>
{box('Ela <b>não mostra o caminho</b>. E é no caminho que a gente descobre do que a criança precisa.',150,720,780,PESSEGO,VINHO,38,40,'30px 44px')}''')
B[4]=pg('rosa2',f'''{T('Às vezes, a nota baixa',0,190,1080,40,None,'center')}
<div class="a Rb" style="left:0;top:250px;width:1080px;text-align:center;font-size:80px;z-index:8">tem outras {cw('explicações.',88)}</div>
{duo('n094.jpg',110,400,860,400,'50% 30%')}
{joined(['Sono ruim.','Ansiedade na prova.','Dificuldade de aprender.'],150,740,780,32,140)}
{T('Nem sempre é <b>falta de esforço</b>.',150,960,780,44,None,'center')}''')
B[5]=pg('vinho',f'''{T('Em vez de perguntar por que a nota foi baixa,',140,290,800,38,CREME,'center')}
{H('pergunte como foi chegar até aqui.',90,410,900,96,PESSEGO,'center')}
{T('E depois:',200,720,360,38,CREME)}
{bubble('em que matéria você se sentiu mais seguro?',470,700,480,280,PESSEGO,46)}''')
B[6]=pg('rosa',f'''{T('Vale investigar',150,290,440,40)}
<div class="a Rb" style="left:148px;top:350px;width:480px;font-size:96px;line-height:1;z-index:8">quando<br>{cw('algo muda.',90)}</div>
{duo('m154.jpg',640,260,310,360,'50% 40%')}
{box('As notas caem de repente, o esforço é grande e o resultado não aparece, ou surgem choro e dor de barriga antes da escola.',150,680,800,AMEIXA,CREME,36)}
{T('A escola e o pediatra são <b>bons parceiros</b> nisso.',150,960,800,38,None,'center')}''')
B[7]=pg('rosa2',f'''{ghost('conquistas',20,260)}
{T('Às vezes, as maiores',0,190,1080,38,None,'center')}
<div class="a Rb" style="left:0;top:240px;width:1080px;text-align:center;font-size:84px;z-index:8">{cw('conquistas',96)} do ano</div>
{T('não aparecem no boletim.',0,345,1080,40,None,'center',8,'font-weight:600')}
{duo('n061.jpg',0,440,1080,330,'50% 30%',ROSE,.3)}
{joined(['Fez um amigo.','Pediu ajuda.','Não desistiu.','Perdeu um medo.'],60,750,960,30,110)}
<div class="a Rb" style="left:0;top:930px;width:1080px;text-align:center;font-size:84px;line-height:1.05;z-index:8">Isso também<br>merece {cw('parabéns.',96)}</div>''')
B[8]=pg('creme',f'''{ring('foto-5.jpg',620,150,370,600,'50% 25%')}
{H('E você?',90,180,500,104)}
{T('O que o seu filho conquistou este ano que não aparece no boletim?',90,340,500,40)}
<div class="a C" style="left:96px;top:820px;font-size:80px;color:{ROSE};-webkit-text-stroke:.9px {ROSE}">conta nos comentários</div>
{T('Salve este post para a próxima entrega de boletim.',90,960,900,34)}
{logo2(90,1100)}''',None)
POST={'boletim-tirou-5':B}
