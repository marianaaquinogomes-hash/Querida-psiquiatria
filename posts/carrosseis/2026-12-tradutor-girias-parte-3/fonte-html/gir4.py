S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
g3=open(S+'gir3.py').read(); exec(g3[:g3.index('\nP={}')])
BG['salvia']=SALVIA
LOGO_S=f'<img src="file://{S}simbolo.png" style="height:58px;vertical-align:-6px;margin-left:14px">'
P={}
# 1 capa
P[1]=pg('creme',f'''
<div class="a" style="left:90px;top:120px"><div class="Rb" style="font-size:132px">Slop?<br>Coded?<br>GOAT?</div></div>
<div class="a" style="right:90px;top:110px">{pill('Parte 3',PESSEGO,VINHO,34,4)}</div>
<div class="a" style="left:640px;top:300px">{ep('Calma.',AMEIXA,60)}<div class="R" style="font-size:66px;line-height:1;margin-top:6px">Eu traduzo.</div></div>
{foto('n002','50% 40%',90,580,900,560,34,'',1.12)}
<div class="a c" style="left:0;right:0;top:1170px;z-index:7">{pill('Um tradutor das gírias adolescentes para pais.',VINHO,CREME,32)}</div>''')
# 2 slop: palavra gigante + foto sobreposta
P[2]=pg('rosa',f'''
{lab('Hoje eles chamam de...',90,120,fs=34)}
<div class="a Rb" style="left:82px;top:165px;font-size:250px;z-index:2">slop</div>
{foto('n070','50% 50%',400,430,590,560)}
<div class="a" style="left:90px;top:1030px;width:900px">{ep('Mas na sua época seria...',AMEIXA)}<div class="R" style="font-size:58px;margin-top:8px;line-height:1.1">“Um monte de porcaria feita de qualquer jeito.”</div></div>''')
# 3 coded: foto redonda + balão
P[3]=pg('creme',f'''
{foto('n094','45% 30%',265,130,550,550,275)}
{lab('Hoje eles dizem...',0,730,fs=34,center=True)}
<div class="a Rb c" style="left:0;right:0;top:780px;font-size:150px">coded</div>
<div class="a c" style="left:0;right:0;top:975px">{ep('Mas na sua época era...',AMEIXA)}</div>
{bal('“Isso é muito a sua cara!”','d',ROSE,CREME,1070,56)}''')
# 4 babilônica: vinho + selo
P[4]=pg('vinho',f'''
{foto('n066','50% 40%',90,110,440,620)}
{lab('Hoje eles<br>dizem...',580,150,fs=34)}
<div class="a Rb" style="left:572px;top:260px;font-size:92px;color:{CREME}">babi-<br>lônica</div>
<div class="a" style="left:580px;top:500px">{ep('Mas na sua época era...',PESSEGO,42)}</div>
{caixa('“Meu amor, ela não chegou. Ela fez uma <span class="C" style="margin-left:12px;color:'+ROSE+';-webkit-text-stroke:1px '+ROSE+';font-size:1.12em">entrada triunfal!</span>”',90,800,900,330,'#F8F5EC',VINHO,58)}''',True)
# 5 goat: foto em moldura de selo
P[5]=pg('rosa',f'''
<div class="a" style="left:110px;top:120px;width:520px;height:700px;transform:rotate(-4deg);z-index:4;filter:drop-shadow(0 14px 26px rgba(66,30,40,.22))">{selo(520,700,'#F8F5EC',18)}
<div class="a" style="left:36px;top:36px;right:36px;bottom:36px;overflow:hidden"><img src="{im('n064')}" style="width:100%;height:100%;object-fit:cover;object-position:50% 30%;filter:saturate(.9)"></div></div>
{lab('Hoje eles<br>chamam de...',680,300,fs=34)}
<div class="a Rb" style="left:672px;top:410px;font-size:118px">GOAT</div>
<div class="a" style="left:110px;top:900px;width:880px">{ep('Mas na sua época era...',AMEIXA)}<div class="R" style="font-size:60px;margin-top:10px;line-height:1.1">“O maior de todos! Ninguém chega aos pés dele.”</div></div>''')
# 6 rent free: aspas gigantes
Qm=lambda y: f'<div class="a R" style="left:70px;top:{y}px;font-size:420px;line-height:1;color:{ROSE};opacity:.35;-webkit-text-stroke:0">“</div>'
P[6]=pg('creme',f'''
<div class="a" style="left:100px;top:150px"><div class="Rb" style="font-size:110px">Hoje eles</div>{ep('dizem',AMEIXA,80)}</div>
{Qm(300)}<div class="a P" style="left:170px;top:440px;font-size:80px;font-weight:700;z-index:3">Rent free</div>
{foto('n031','50% 35%',680,130,320,400,160)}
<div class="a" style="left:100px;top:660px"><div class="Rb" style="font-size:110px">Na sua época</div>{ep('era',AMEIXA,80)}</div>
{Qm(810)}<div class="a P" style="left:170px;top:950px;width:800px;font-size:60px;font-weight:700;line-height:1.12;z-index:3">Isso não sai da minha cabeça nem por um decreto!</div>''')
# 7 vibe check: tarjas
P[7]=pg('rosa',f'''
{lab('Hoje eles chamam de...',90,120,fs=34)}
<div class="a Rb" style="left:82px;top:165px;font-size:150px;line-height:.92">vibe<br>check</div>
{foto('n091','50% 35%',560,120,430,620)}
<div class="a" style="left:90px;top:820px">{ep('Mas na sua época era...',AMEIXA)}</div>
<div class="a R" style="left:90px;top:920px;background:#F8F5EC;padding:6px 26px 16px;font-size:86px;-webkit-text-stroke:1.2px {VINHO};z-index:6">“Ver se</div><div class="a R" style="left:200px;top:1050px;background:#F8F5EC;padding:6px 26px 16px;font-size:86px;-webkit-text-stroke:1.2px {VINHO};z-index:6">o santo bate.”</div>''')
# 8 cracked / fire
P[8]=pg('creme',f'''
{foto('n024','50% 62%',90,110,900,380)}
<div class="a" style="left:539px;top:560px;width:2px;height:600px;background:{PESSEGO}"></div>
{lab('Hoje eles dizem...',90,540)}{termo('cracked',90,585,110)}
{epa('Mas na sua época era...',90,740,AMEIXA,38)}{trad('O cara é fera nisso!',90,820,410,60)}
{lab('Hoje eles dizem...',600,540)}{termo('fire',600,585,110)}
{epa('Mas na sua época era...',600,740,AMEIXA,38)}{trad('Isso ficou sensacional!',600,820,400,60)}''')
# 9 ASMR: sálvia + linha em L
P[9]=pg('salvia',f'''
{foto('n047','50% 45%',540,110,450,600)}
{lab('Hoje eles<br>chamam de...',90,150,fs=34)}
<div class="a Rb" style="left:82px;top:300px;font-size:150px">ASMR</div>
<div class="a" style="left:90px;top:760px">{ep('Mas na sua época seria...',AMEIXA)}</div>
<div class="ln" style="left:100px;top:860px;width:150px;height:220px;color:{ROSE}"></div>
<div class="a R" style="left:290px;top:880px;width:700px;font-size:50px;line-height:1.15;-webkit-text-stroke:1px {VINHO}">“Aquele barulhinho tão gostoso de ouvir que dá até arrepio.”</div>''')
# 10 subtweet: rosé + contorno
P[10]=pg('rose',f'''
<div class="a P c" style="left:0;right:0;top:120px;font-size:34px;color:{VINHO}">Hoje eles chamam de...</div>
<div class="a R c" style="left:0;right:0;top:175px;font-size:150px;letter-spacing:.01em;color:{CREME};-webkit-text-stroke:0;{OUT}">subtweet</div>
{foto('n030','50% 8%',190,400,700,420)}
<div class="a c" style="left:0;right:0;top:880px">{ep('Mas na sua época era...',VINHO)}</div>
<div class="a R c" style="left:90px;right:90px;top:970px;font-size:54px;line-height:1.12;color:{CREME};-webkit-text-stroke:0;{OUT}">“Jogar uma indireta. E quem vestiu a carapuça, vestiu!”</div>''')
# 11 encerramento
P[11]=pg('creme',f'''
<div class="a" style="left:90px;top:110px;width:900px"><div class="Rb" style="font-size:56px;line-height:1.04">Você não precisa atualizar o seu vocabulário na mesma velocidade que seu adolescente atualiza o <span class="C" style="margin-left:8px;color:{ROSE};-webkit-text-stroke:1px {ROSE};font-size:1.1em">feed.</span></div></div>
{Pt('Mas demonstrar interesse pelo universo dele pode abrir espaço para conversas que vão <b>muito além das gírias.</b>',90,370,560,31) if False else ''}
<div class="a P" style="left:90px;top:400px;width:520px;font-size:31px;line-height:1.42">Mas demonstrar interesse pelo universo dele pode abrir espaço para conversas que vão <b>muito além das gírias.</b></div>
{foto('n097','50% 35%',660,400,330,420,30)}
<div class="a" style="left:90px;top:830px;width:900px">{ep('Às vezes, a conexão começa com uma simples pergunta:',AMEIXA,42)}</div>
{bal('“Filho, o que isso quer dizer?”','e',VINHO,CREME,955,56)}
<div class="a c" style="left:0;right:0;top:1105px">{ep('Entre gerações, a gente se entende.',AMEIXA,56)}</div>
<div class="a R c" style="left:0;right:0;top:1190px;font-size:40px;-webkit-text-stroke:1px {VINHO}">Querida Psiquiatria{LOGO_S}</div>''')
for k,v in P.items(): open(S+'g4/s%02d.html'%k,'w').write(v)
