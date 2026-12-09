S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
g3=open(S+'gir3.py').read(); exec(g3[:g3.index('\nP={}')])
BG['salvia']=SALVIA
LOGO_S=f'<img src="file://{S}simbolo.png" style="height:58px;vertical-align:-6px;margin-left:14px">'
def C(t,c,fs): return f'<span class="C" style="font-size:{fs}px;color:{c};-webkit-text-stroke:.8px {c}">{t}</span>'
def pratica(ex,tr,top,dark=False,h=None,l=90,w=900,fs=46,fs2=31):
    bg = 'rgba(240,235,231,.10)' if dark else '#F8F5EC'
    c1 = PESSEGO if dark else ROSE
    tc = CREME if dark else VINHO
    return f'''<div class="a" style="left:{l}px;top:{top}px;width:{w}px;box-sizing:border-box;background:{bg};border-radius:30px;padding:28px 38px 32px;{"border:2px solid rgba(244,195,190,.35)" if dark else "box-shadow:0 10px 22px rgba(66,30,40,.10)"}">
<div>{C('Na prática:',c1,46)}</div>
<div class="R" style="font-size:{fs}px;line-height:1.14;margin-top:6px;color:{tc};-webkit-text-stroke:1px {tc}">“{ex}”</div>
<div class="P" style="font-size:{fs2}px;line-height:1.38;margin-top:10px;color:{tc};opacity:.85"><span style="color:{c1};font-weight:700">→</span> {tr}</div></div>'''
def epoca(lbl,t,top,c,tc='inherit',w=900,fs=50,l=90):
    return f'<div class="a" style="left:{l}px;top:{top}px;width:{w}px">{ep(lbl,c,44)}<div class="R" style="font-size:{fs}px;line-height:1.12;margin-top:6px;color:{tc};-webkit-text-stroke:1px currentColor">“{t}”</div></div>'
BG['rosa2']='#F7D9D4'
P={}
# 1 capa rosa
P[1]=pg('rosa',f'''
<div class="a" style="left:90px;top:120px"><div class="Rb" style="font-size:112px">Vibe check?<br>Babilônica?<br>GOAT?</div></div>
<div class="a" style="right:90px;top:110px">{pill('Parte 3',CREME,VINHO,34,4)}</div>
<div class="a" style="left:560px;top:345px">{ep('Calma.',AMEIXA,60)}<div class="R" style="font-size:66px;line-height:1;margin-top:6px">Eu traduzo.</div></div>
{foto('n002','50% 40%',90,560,900,580,34,'',1.12)}
<div class="a c" style="left:0;right:0;top:1170px;z-index:7">{pill('Um tradutor das gírias adolescentes para pais.',VINHO,CREME,32)}</div>''')
# 2 vibe check — foto à direita
P[2]=pg('rosa2',f'''
{foto('n091','50% 35%',590,110,400,520)}
{lab('Hoje eles<br>chamam de...',90,140,fs=34)}
<div class="a Rb" style="left:82px;top:250px;font-size:140px;line-height:.92">vibe<br>check</div>
{epoca('Mas na sua época era...','Ver se o santo bate.',670,AMEIXA,fs=60)}
{pratica('Conheci a namorada dele. Passou no vibe check.','Fui com a cara dela. Gostei da energia.',880)}''')
# 3 babilônica — rosa, foto em selo à esquerda
P[3]=pg('rosa',f'''
<div class="a" style="left:100px;top:110px;width:400px;height:520px;transform:rotate(-4deg);z-index:4;filter:drop-shadow(0 14px 26px rgba(66,30,40,.22))">{selo(400,520,'#F8F5EC',16)}
<div class="a" style="left:30px;top:30px;right:30px;bottom:30px;overflow:hidden"><img src="{im('n066')}" style="width:100%;height:100%;object-fit:cover;object-position:50% 40%;filter:saturate(.9)"></div></div>
{lab('Hoje eles<br>dizem...',560,190,fs=34)}
<div class="a Rb" style="left:552px;top:300px;font-size:96px;line-height:.95">babi-<br>lônica</div>
{epoca('Mas na sua época era...','Meu amor, ela não chegou. Ela fez uma entrada triunfal!',670,AMEIXA,fs=46)}
{pratica('Amiga, você tá simplesmente babilônica nesse look!','Amiga, você está maravilhosa com essa roupa!',910)}''')
# 4 check — creme, foto redonda
P[4]=pg('rosa2',f'''
{foto('n050','50% 30%',90,110,440,440,220)}
{lab('Hoje eles dizem...',590,230,fs=34)}
<div class="a Rb" style="left:582px;top:280px;font-size:150px">check</div>
{epoca('Mas na sua época seria...','Olha só! Dá uma conferida nisso!',620,AMEIXA,fs=58)}
{pratica('Fit check antes de sair!','Vou mostrar a roupa que escolhi para sair.',880,fs=48)}''')
# 5 GOAT — vinho
P[5]=pg('vinho',f'''
{foto('n064','50% 30%',90,110,420,560)}
{lab('Hoje eles<br>chamam de...',570,170,fs=34)}
<div class="a Rb" style="left:562px;top:290px;font-size:150px;color:{CREME}">GOAT</div>
{epoca('Mas na sua época era...','O maior de todos! Ninguém chega aos pés dele.',710,PESSEGO,CREME,fs=48)}
{pratica('Messi é o GOAT, não tem discussão.','Messi é o melhor de todos os tempos.',930,True)}''',True)
# 6 coded — rosa, foto no topo larga
P[6]=pg('rosa',f'''
{foto('n069','45% 28%',90,110,900,380,34,'',1.16)}
{lab('Hoje eles dizem...',90,530,fs=34)}
<div class="a Rb" style="left:82px;top:575px;font-size:140px">coded</div>
<div class="a" style="left:520px;top:600px;width:470px">{ep('Mas na sua época era...',AMEIXA,40)}<div class="R" style="font-size:46px;line-height:1.12;margin-top:6px;-webkit-text-stroke:1px currentColor">“Isso é muito a sua cara!”</div></div>
{pratica('Essa playlist é muito você coded.','Essa seleção de músicas combina demais com você.',880)}''')
# 7 rent free — creme, aspas gigantes
Qm=f'<div class="a R" style="left:70px;top:330px;font-size:420px;line-height:1;color:{ROSE};opacity:.3;-webkit-text-stroke:0">“</div>'
P[7]=pg('rosa2',f'''
{foto('n031','50% 35%',660,110,330,400,165)}
{lab('Hoje eles dizem...',90,140,fs=34)}
<div class="a Rb" style="left:82px;top:190px;font-size:130px;line-height:.92">rent<br>free</div>
{epoca('Mas na sua época era...','Isso não sai da minha cabeça nem por um decreto!',560,AMEIXA,fs=54,l=170,w=820)}
{pratica('Esse vídeo tá vivendo rent free na minha cabeça.','Não consigo parar de pensar nesse vídeo.',880)}''')
# blocos duplos
def bloco(lbl,termo_,epl,t,ex,tr,top,foto_k=None,dark=False):
    tc=CREME if dark else VINHO; c1=PESSEGO if dark else AMEIXA; c2=PESSEGO if dark else ROSE
    f=f'<div class="a" style="left:780px;top:{top}px;width:210px;height:210px;border-radius:50%;overflow:hidden;z-index:4"><img src="{im(foto_k)}" style="width:100%;height:100%;object-fit:cover;filter:brightness(1.18) saturate(.95);object-position:{ {"n098":"62% 45%","n044":"35% 20%"}.get(foto_k,"50% 30%") }"></div>' if foto_k else ''
    return f'''{f}{lab(lbl,90,top,fs=30)}
<div class="a Rb" style="left:82px;top:{top+40}px;font-size:120px;color:{tc}">{termo_}</div>
<div class="a" style="left:90px;top:{top+175}px;width:900px">{ep(epl,c1,40)}<br><span class="R" style="font-size:44px;line-height:1.14;color:{tc};-webkit-text-stroke:1px {tc}">“{t}”</span></div>
<div class="a" style="left:90px;top:{top+340}px;width:900px;border-left:5px solid {c2};padding-left:26px;box-sizing:border-box">
<div>{C('Na prática:',c2,38)}<br><span class="R" style="font-size:38px;line-height:1.15;color:{tc};-webkit-text-stroke:.8px {tc}">“{ex}”</span></div>
<div class="P" style="font-size:27px;line-height:1.36;margin-top:6px;color:{tc};opacity:.85">→ {tr}</div></div>'''
# 8 cracked / fire — creme
P[8]=pg('rosa2',f'''
{bloco('Hoje eles dizem...','cracked','Mas na sua época era...','O cara é fera nisso!','Mano, você tá cracked nesse jogo!','Cara, você joga muito bem!',80)}
{SEP(660)}
{bloco('Hoje eles também dizem...','fire','Mas na sua época era...','Isso ficou sensacional!','Essa música tá fire!','Essa música está incrível!',700,'n098')}''')
# 9 slop — sálvia, palavra gigante + foto
P[9]=pg('rosa2',f'''
{lab('Hoje eles chamam de...',90,120,fs=34)}
<div class="a Rb" style="left:82px;top:165px;font-size:230px;z-index:2">slop</div>
{foto('n070','50% 50%',540,150,450,420)}
{epoca('Mas na sua época seria...','Um monte de porcaria feita de qualquer jeito.',620,AMEIXA,fs=52)}
{pratica('Meu feed tá cheio de AI slop.','Meu feed está cheio de conteúdo de baixa qualidade produzido por inteligência artificial.',880,fs=46)}''')
# 10 ASMR / subtweet — rosa
P[10]=pg('rosa',f'''
{bloco('Hoje eles chamam de...','ASMR','Mas na sua época seria...','Aquele barulhinho tão gostoso de ouvir que dá até arrepio.','Vou colocar um vídeo de ASMR pra dormir.','Vou ouvir sons relaxantes para pegar no sono.',80,'n044')}
{SEP(660,AMEIXA)}
{bloco('Hoje eles também chamam de...','subtweet','Mas na sua época era...','Jogar uma indireta. E quem vestiu a carapuça, vestiu!','Isso foi um subtweet pra ex dele, certeza.','Ele publicou uma indireta para a ex, sem citar o nome dela.',700,'n030')}''')
# 11 encerramento
P[11]=pg('rosa2',f'''
<div class="a" style="left:90px;top:110px;width:900px"><div class="Rb" style="font-size:56px;line-height:1.04">Você não precisa atualizar o seu vocabulário na mesma velocidade que seu adolescente atualiza o <span class="C" style="margin-left:8px;color:{ROSE};-webkit-text-stroke:1px {ROSE};font-size:1.1em">feed.</span></div></div>
<div class="a P" style="left:90px;top:400px;width:520px;font-size:31px;line-height:1.42">Mas demonstrar interesse pelo universo dele pode abrir espaço para conversas que vão <b>muito além das gírias.</b></div>
{foto('n097','50% 35%',660,400,330,420,30)}
<div class="a" style="left:90px;top:830px;width:900px">{ep('Às vezes, a conexão começa com uma simples pergunta:',AMEIXA,42)}</div>
{bal('“Filho, o que isso quer dizer?”','e',VINHO,CREME,955,56)}
<div class="a c" style="left:0;right:0;top:1105px">{ep('Entre gerações, a gente se entende.',AMEIXA,56)}</div>
<div class="a R c" style="left:0;right:0;top:1190px;font-size:40px;-webkit-text-stroke:1px {VINHO}">Querida Psiquiatria{LOGO_S}</div>''')
for k,v in P.items(): open(S+'g5b/s%02d.html'%k,'w').write(v)
