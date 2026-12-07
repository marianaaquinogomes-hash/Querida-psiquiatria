S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
g3=open(S+'gir3.py').read(); exec(g3[:g3.index('P={}')])
BG['salvia']=SALVIA
def T(t,fs=80,l=90,top=110,w=900,c='inherit',center=False):
    return f'<div class="a Rb{" c" if center else ""}" style="left:{l}px;top:{top}px;width:{w}px;font-size:{fs}px;line-height:1.02;color:{c}">{t}</div>'
def Pt(t,l,top,w,fs=30,c='inherit',extra=''):
    return f'<div class="a P" style="left:{l}px;top:{top}px;width:{w}px;font-size:{fs}px;line-height:1.42;color:{c};{extra}">{t}</div>'
def kick(t,c=AMEIXA): return f'<div class="a P" style="left:90px;top:80px;font-size:22px;letter-spacing:.14em;text-transform:uppercase;color:{c}">{t}</div>'
arco=f'<img src="file://{S}simbolo.png" style="height:58px;vertical-align:-6px;margin-left:14px">'
K=lambda k: f'file://{S}ken/{k}.jpg'
P={}
# 1 capa: espelho
P[1]=pg('creme',f'''
<div class="a P c" style="left:0;right:0;top:120px;font-size:40px">Seu adolescente fala em</div>
<div class="a Rb c" style="left:0;right:0;top:180px;font-size:112px;color:{VINHO}">looksmaxxing?</div>
<div class="a" style="left:250px;top:390px;width:580px;height:690px;border-radius:290px 290px 34px 34px;background:{SALVIA};box-shadow:inset 0 0 0 14px #F8F5EC,0 14px 30px rgba(66,30,40,.14)"></div>
<div class="a" style="left:276px;top:416px;width:528px;height:638px;border-radius:264px 264px 22px 22px;border:2px solid rgba(66,30,40,.25)"></div>
<div class="a R c" style="left:320px;top:620px;width:440px;font-size:50px;line-height:1.12;-webkit-text-stroke:1px {VINHO}">O que a internet está ensinando aos nossos <span class="C" style="margin-left:8px;color:{AMEIXA};-webkit-text-stroke:1px {AMEIXA};font-size:1.15em">meninos</span> sobre a própria aparência?</div>
<div class="a c" style="left:0;right:0;top:1140px">{ep('Vale entender o que existe por trás dessa tendência.',AMEIXA,38)}</div>''')
# 2 o que é
P[2]=pg('rosa',f'''
{kick('O que é looksmaxxing?')}
<div class="a R" style="left:90px;top:140px;width:900px;font-size:58px;line-height:1.12;-webkit-text-stroke:1.2px {VINHO}">Imagine acreditar que, para ser <span class="C" style="color:{ROSE};-webkit-text-stroke:1px {ROSE};font-size:1.12em">amado, respeitado e admirado,</span> você precisa alcançar uma aparência física ideal.</div>
{Pt('Essa é uma das ideias que circulam nas comunidades de looksmaxxing.',90,560,900,32)}
<div class="a" style="left:90px;top:690px;width:900px;height:330px;filter:drop-shadow(0 10px 20px rgba(66,30,40,.14))">{selo(900,330,'#F8F5EC')}
<div class="a" style="left:70px;right:70px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center">
<div class="Rb" style="font-size:54px">looks·maxxing</div>
<div class="P" style="font-size:30px;line-height:1.42;margin-top:10px">Buscar a <b>máxima atratividade física</b>. O termo ganhou popularidade principalmente entre meninos e jovens adultos.</div></div></div>
<div class="a" style="left:90px;top:1090px">{ep('Mas de onde veio essa tendência?',AMEIXA,54)}</div>''')
# 3 linha do tempo
def passo(n,tit,txt,top):
    return f'''<div class="a" style="left:110px;top:{top}px;width:30px;height:30px;border-radius:50%;background:{ROSE}"></div>
<div class="a R" style="left:170px;top:{top-12}px;font-size:40px;color:{ROSE};-webkit-text-stroke:.8px {ROSE}">{tit}</div>
{Pt(txt,170,top+44,820,30)}'''
P[3]=pg('creme',f'''
{T('Não começou no TikTok',84)}
<div class="a" style="left:124px;top:330px;width:2px;height:560px;background:{PESSEGO}"></div>
{passo(1,'No começo','O looksmaxxing surgiu em comunidades masculinas na internet que associavam o sucesso amoroso e social à aparência física.',320)}
{passo(2,'Com o tempo','Essas ideias chegaram às redes sociais e passaram a circular entre adolescentes.',560)}
{passo(3,'Hoje','Muitas vezes, aparecem disfarçadas de dicas de autocuidado, desenvolvimento pessoal e disciplina.',740)}
<div class="a" style="left:90px;top:960px">{ep('A promessa?',AMEIXA,54)}</div>
<div class="a" style="left:90px;top:1050px;width:900px">{pill('“Se você melhorar sua aparência, poderá melhorar toda a sua vida.”',VINHO,CREME,38,0,'border-radius:34px;padding:22px 40px 26px')}</div>''')
# 4 soft x hard
def card(tit,txt,bg,c,l):
    return f'''<div class="a" style="left:{l}px;top:450px;width:430px;height:400px;background:{bg};border-radius:30px;padding:40px 36px;box-sizing:border-box;color:{c}">
<div class="Rb" style="font-size:52px">{tit}</div><div class="P" style="font-size:29px;line-height:1.4;margin-top:18px">{txt}</div></div>'''
P[4]=pg('rosa',f'''
{T('Quando o autocuidado muda de significado',72)}
{Pt('Dentro dessa tendência, existem duas categorias:',90,350,900,31)}
{card('softmaxxing','Cuidados com a pele, cabelo, higiene, roupas e atividade física.','#F8F5EC',VINHO,90)}
{card('hardmaxxing','Intervenções mais invasivas, procedimentos estéticos e práticas potencialmente perigosas.',VINHO,CREME,560)}
<div class="a R" style="left:90px;top:920px;width:900px;font-size:46px;-webkit-text-stroke:1px {VINHO}">Cuidar da aparência não é um problema.</div>
{Pt('Mas precisamos observar <b>o que motiva esse cuidado</b> e quais limites o adolescente está disposto a ultrapassar.',90,1000,900,31)}''')
# 5 competição (vinho)
itens=['Formato do nariz.','Simetria facial.','Mandíbula.','Altura.','Musculatura.']
rot=[-2,1.5,-1,2,-1.5]; lefts=[90,330,140,420,200]
pills=''.join(f'<div class="a" style="left:{lefts[i]}px;top:{480+i*78}px">{pill(t,[PESSEGO,ROSE][i%2],[VINHO,CREME][i%2],38,rot[i])}</div>' for i,t in enumerate(itens))
P[5]=pg('vinho',f'''
{T('Quando a beleza vira uma competição',74,c=CREME)}
{Pt('Você sabia que existem aplicativos e comunidades que <b>atribuem notas à aparência</b> dos adolescentes?',90,330,900,31,CREME)}
{pills}
<div class="a" style="left:780px;top:440px;width:210px;height:210px;border-radius:50%;overflow:hidden;border:6px solid #F4C3BE;z-index:5"><img src="file:///tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/ken/simu.jpg" style="width:100%;height:100%;object-fit:cover"></div><div class="a" style="left:780px;top:670px;width:210px;height:210px;border-radius:50%;overflow:hidden;border:6px solid #B36978;z-index:5"><img src="file:///tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/ken/kingsley.jpg" style="width:100%;height:100%;object-fit:cover"></div>
{Pt('Características físicas passam a ser classificadas e comparadas. E, muitas vezes, o adolescente começa a enxergar como defeitos características que antes nem o incomodavam.',90,900,900,29,CREME)}
<div class="a R" style="left:90px;top:1110px;width:900px;font-size:44px;line-height:1.12;color:{PESSEGO};-webkit-text-stroke:1px {PESSEGO}">O próprio rosto se transforma em um projeto de correção permanente.</div>''',True)
# 6 algoritmo: feed
vids=[('Ele assiste a um vídeo sobre cuidados com a pele.','#F8F5EC',VINHO,'cera'),('Depois, recebe outro sobre definição da mandíbula.',PESSEGO,VINHO,'scott'),('Outro sobre musculatura.',ROSE,CREME,'ncuti'),('Outro sobre como deveria ser um rosto masculino ideal.',VINHO,CREME,'ryan')]
feed=''.join(f'''<div style="display:flex;align-items:center;gap:26px;background:{bg};color:{c};border-radius:26px;padding:16px 26px;margin-left:{i*34}px;box-shadow:0 8px 18px rgba(66,30,40,.12)">
<div style="flex:none;width:96px;height:96px;border-radius:18px;overflow:hidden;position:relative"><img src="{K(k)}" style="width:100%;height:100%;object-fit:cover"></div>
<div class="P" style="font-size:29px;line-height:1.32">{t}</div></div>''' for i,(t,bg,c,k) in enumerate(vids))
P[6]=pg('creme',f'''
{T('O papel do algoritmo',84)}
<div class="a" style="left:90px;top:250px;width:800px;display:flex;flex-direction:column;gap:20px">{feed}</div>
{Pt('A repetição desses conteúdos pode fazer <b>padrões extremos parecerem cada vez mais normais.</b>',90,850,900,32)}
<div class="ln" style="left:90px;top:1000px;width:60px;height:150px;color:{ROSE}"></div>
{Pt('E aquilo que antes era apenas uma curiosidade pode começar a ocupar grande parte dos seus pensamentos.',180,1010,810,32)}''')
# 7 por que atrai
P[7]=pg('rosa',f'''
{T('Por que isso atrai tanto os adolescentes?',72)}
{Pt('Na adolescência, o corpo muda em uma velocidade que nem sempre conseguimos acompanhar emocionalmente. É uma fase de construção da identidade, comparação social e busca por pertencimento.',90,300,900,30)}
{Pt('Para alguns adolescentes, especialmente aqueles que já vivenciam inseguranças, rejeição ou bullying, o looksmaxxing pode oferecer uma <b>falsa sensação de controle.</b>',90,500,900,30)}
<div class="a" style="left:90px;top:700px;width:900px;height:230px;border-radius:30px;overflow:hidden"><img src="{K('praia')}" style="width:100%;height:100%;object-fit:cover;object-position:50% 25%"></div>
<div class="a" style="left:90px;top:960px;width:900px;height:240px;filter:drop-shadow(0 10px 20px rgba(66,30,40,.16))">{selo(900,240,VINHO)}
<div class="a" style="left:70px;right:70px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;color:{CREME}">
<div class="R" style="font-size:34px;line-height:1.15;-webkit-text-stroke:1px {CREME}">Talvez ele não esteja procurando apenas um rosto mais bonito.</div>
<div class="R" style="font-size:34px;line-height:1.15;margin-top:12px;color:{PESSEGO};-webkit-text-stroke:1px {PESSEGO}">Talvez esteja procurando uma maneira de se sentir aceito.</div></div></div>''')
# 8 meninos sofrem
cond=['Insatisfação corporal','Ansiedade social','Sintomas depressivos','Transtornos alimentares','Transtorno dismórfico corporal','Dismorfia muscular']
tags=''.join(f'<div class="P" style="display:inline-block;margin:0 12px 14px 0;padding:10px 24px 12px;border-radius:40px;font-size:27px;font-weight:600;background:{[PESSEGO,SALVIA][i%2]};color:{VINHO}">{t}</div>' for i,t in enumerate(cond))
P[8]=pg('creme',f'''
{T('Meninos também sofrem com a própria imagem',70)}
<div class="a" style="left:90px;top:285px">{ep('E esse sofrimento nem sempre é percebido pelos adultos.',AMEIXA,36)}</div>
{Pt('A preocupação excessiva com a aparência pode estar associada a:',90,380,900,30)}
<div class="a" style="left:90px;top:485px;width:900px">{tags}</div>
<div class="a" style="left:690px;top:690px;width:300px;height:400px;border-radius:30px;overflow:hidden"><img src="{K('jeans')}" style="width:100%;height:100%;object-fit:cover;object-position:50% 20%"></div>
<div class="a" style="left:90px;top:720px;width:560px;background:#F8F5EC;border-radius:28px;padding:30px 36px;box-sizing:border-box;border-left:6px solid {ROSE}">
<div class="P" style="font-size:28px;line-height:1.42">Na <b>dismorfia muscular</b>, por exemplo, a pessoa pode se perceber pequena ou insuficientemente musculosa, mesmo apresentando musculatura desenvolvida.</div></div>
<div class="a R" style="left:90px;top:1125px;width:900px;font-size:46px;line-height:1.1;-webkit-text-stroke:1.2px {VINHO}">Nem toda dedicação à academia é <span class="C" style="color:{ROSE};-webkit-text-stroke:1px {ROSE};font-size:1.12em">sinônimo de saúde.</span></div>''')
# 9 sinais
sinais=['Passa cada vez mais tempo analisando o próprio rosto ou corpo.','Busca constantemente aprovação sobre sua aparência.','Fica irritado ou angustiado quando não consegue seguir suas rotinas estéticas.','Apresenta restrições alimentares ou exercícios excessivos.','Evita fotografias, encontros ou atividades sociais por vergonha do próprio corpo.','Começa a utilizar substâncias ou experimentar práticas perigosas.']
lst=''.join(f'<div style="display:flex;gap:20px;align-items:flex-start;margin-bottom:14px"><div style="flex:none;width:30px;height:30px;border:3px solid {ROSE};border-radius:8px;margin-top:4px"></div><div class="P" style="font-size:27px;line-height:1.34">{s}</div></div>' for s in sinais)
P[9]=pg('rosa',f'''
{T('Quando devemos nos preocupar?',78)}
{Pt('Mais importante do que saber se seu filho pratica looksmaxxing é observar se ele:',90,300,900,30,extra='font-weight:600')}
<div class="a" style="left:90px;top:405px;width:900px">{lst}</div>
<div class="a" style="left:90px;top:1000px;width:900px;height:200px;filter:drop-shadow(0 10px 20px rgba(66,30,40,.16))">{selo(900,200,VINHO)}
<div class="a R c" style="left:60px;right:60px;top:0;bottom:0;display:flex;align-items:center;justify-content:center;font-size:36px;line-height:1.18;color:{CREME};-webkit-text-stroke:1px {CREME}"><div>Quando a busca por melhorar a aparência começa a limitar a vida, <span class="C" style="margin-left:8px;color:{PESSEGO};-webkit-text-stroke:1px {PESSEGO};font-size:1.12em">precisamos olhar com mais atenção.</span></div></div></div>''')
# 10 como ajudar
qs=['Quem você acompanha na internet?','O que você admira nessas pessoas?','Como você se sente depois de assistir a esses vídeos?','O que você acredita que mudaria na sua vida se tivesse outra aparência?']
bq=''.join(f'<div style="display:flex;justify-content:{"flex-start" if i%2==0 else "flex-end"}"><div class="R" style="max-width:720px;background:{[ROSE,VINHO][i%2]};color:{CREME};-webkit-text-stroke:.8px {CREME};border-radius:{"30px 30px 30px 8px" if i%2==0 else "30px 30px 8px 30px"};padding:14px 28px 18px;font-size:30px;line-height:1.15">“{q}”</div></div>' for i,q in enumerate(qs))
P[10]=pg('creme',f'''
{T('Como os pais podem ajudar?',78)}
{Pt('Antes de criticar ou proibir, experimente <b>conhecer o conteúdo</b> que seu filho consome.',90,300,900,30)}
<div class="a" style="left:90px;top:425px">{ep('Pergunte:',AMEIXA,48)}</div>
<div class="a" style="left:90px;top:500px;width:900px;display:flex;flex-direction:column;gap:14px">{bq}</div>
{Pt('Conversem sobre algoritmos, publicidade, padrões de beleza e expectativas de masculinidade. Valorizem também habilidades, interesses e qualidades que não dependem da aparência.',90,930,900,27)}
{Pt('<b>Se houver sofrimento persistente, prejuízo na rotina ou comportamentos de risco, procure ajuda profissional.</b>',90,1125,900,27,AMEIXA)}''')
# 11 encerramento
TJx=lambda t,l,top,bg,c,fs=34: f'<div class="a R" style="left:{l}px;top:{top}px;background:{bg};color:{c};padding:8px 24px 14px;font-size:{fs}px;-webkit-text-stroke:1px {c};z-index:6">{t}</div>'
P[11]=pg('creme',f'''
{T('Talvez seu filho não esteja tentando apenas ficar mais bonito.',62)}
<div class="a R" style="left:90px;top:300px;width:900px;font-size:40px;line-height:1.15;color:{AMEIXA};-webkit-text-stroke:1px {AMEIXA}">Talvez esteja tentando se sentir suficientemente bom para ser amado, respeitado e aceito.</div>
{Pt('Precisamos ensinar nossos meninos que eles podem cuidar do próprio corpo <b>sem transformar a aparência na medida do seu valor.</b>',90,480,900,31)}
{TJx('Que podem ser sensíveis sem serem fracos.',90,680,PESSEGO,VINHO)}
{TJx('Que podem ser admirados sem serem perfeitos.',150,770,SALVIA,VINHO)}
<div class="a" style="left:90px;top:870px;width:900px;background:{VINHO};padding:18px 28px 22px;box-sizing:border-box"><div class="R" style="font-size:34px;line-height:1.18;color:{CREME};-webkit-text-stroke:1px {CREME}">E que não precisam conquistar um determinado rosto ou corpo para merecer afeto.</div></div>
<div class="a c" style="left:0;right:0;top:1100px">{ep('Com carinho,',AMEIXA,46)}<div class="R" style="font-size:42px;margin-top:2px;-webkit-text-stroke:1px {VINHO}">Querida Psiquiatria{arco}</div></div>''')
for k,v in P.items(): open(S+'lk/s%02d.html'%k,'w').write(v)
