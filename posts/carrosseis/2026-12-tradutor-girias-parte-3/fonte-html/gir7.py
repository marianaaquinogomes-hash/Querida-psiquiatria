S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
g=open(S+'gir5d.py').read(); exec(g[:g.index('\nP={}')])
g6=open(S+'gir6.py').read(); exec(g6[g6.index('def bl('):g6.index('\nP={}')])
E='Mas na sua época era...'; Es='Mas na sua época seria...'
P={}
P[2]=pg('rosa',f'''{bl('','vibe check',E,'Ver se o santo bate.','Conheci a namorada dele. Passou no vibe check.','',80,'p3vibe','50% 35%',fs=110)}
{SEP(665,AMEIXA)}
{bl('','check',Es,'Olha só! Dá uma conferida nisso!','Fit check antes de sair!','',700,'p3check','50% 18%')}''')
P[3]=pg('rosa2',f'''{foto('n066','50% 40%',590,110,400,520)}
<div class="a Rb" style="left:82px;top:230px;font-size:128px;line-height:.92">babi-<br>lônica</div>
{epoca(E,'Meu amor, ela não chegou. Ela fez uma entrada triunfal!',670,AMEIXA,fs=46)}
{pratica('Amiga, você tá simplesmente babilônica nesse look!','',910)}''')
P[4]=pg('vinho',f'''{foto('p3goat','45% 50%',590,110,400,520)}
<div class="a Rb" style="left:82px;top:285px;font-size:140px;color:{CREME}">GOAT</div>
{epoca(E,'O maior de todos! Ninguém chega aos pés dele.',670,PESSEGO,CREME,fs=46)}
{pratica('Messi é o GOAT, não tem discussão.','',910,dark=True)}''',True)
P[5]=pg('rosa',f'''{bl('','coded',E,'Isso é muito a sua cara!','Essa playlist é muito você coded.','',80,'p3coded','50% 35%')}
{SEP(665,AMEIXA)}
{bl('','slop',Es,'Um monte de porcaria feita de qualquer jeito.','Meu feed tá cheio de AI slop.','',700,'p3slop','50% 30%')}''')
P[6]=pg('rosa2',f'''{foto('p3rent','50% 50%',470,130,520,340,30)}
<div class="a Rb" style="left:82px;top:170px;font-size:128px;line-height:.92">rent<br>free</div>
{epoca(E,'Isso não sai da minha cabeça nem por um decreto!',580,AMEIXA,fs=50)}
{pratica('Esse vídeo tá vivendo rent free na minha cabeça.','',830)}''')
P[7]=pg('rosa',f'''{bl('','cracked',E,'O cara é fera nisso!','Mano, você tá cracked nesse jogo!','',80,'p3cracked','55% 40%')}
{SEP(665,AMEIXA)}
{bl('','fire',E,'Isso ficou sensacional!','Essa música tá fire!','',700,'p3fire','50% 35%')}''')
P[8]=pg('rosa2',f'''{bl('','ASMR',Es,'Aquele barulhinho tão gostoso de ouvir que dá até arrepio.','Vou colocar um vídeo de ASMR pra dormir.','',80,'p3asmr','50% 25%')}
{SEP(665,AMEIXA)}
{bl('','subtweet',E,'Jogar uma indireta. E quem vestiu a carapuça, vestiu!','Isso foi um subtweet pra ex dele, certeza.','',700,'p3subtweet','50% 30%')}''')
for k,v in P.items(): open(S+'g7/s%02d.html'%k,'w').write(v)
