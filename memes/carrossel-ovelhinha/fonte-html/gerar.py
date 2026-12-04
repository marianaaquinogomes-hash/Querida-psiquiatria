import base64,os
S='/tmp/claude-0/s/447549710922/scratchpad/'
F=S+'fonts/'
b64=lambda p,mt:f'data:{mt};base64,'+base64.b64encode(open(p,'rb').read()).decode()
fr=lambda n:b64(F+n,'font/woff2')
img=lambda p:b64(p,'image/png')
LG=img(S+'car/lamb_g.png'); L3=img(S+'car/lamb3d_smile.png')
MP='/home/user/Querida-psiquiatria/memes/posts/'
M1=img(MP+'01-tentamos-de-tudo.png');M2=img(MP+'02-remedinho-natural.png');M9=img(MP+'09-diagnosticos-google.png')
CSS=f'''@font-face{{font-family:R;src:url({fr('Roca.woff2')})}}@font-face{{font-family:C;src:url({fr('Cretina.woff2')})}}
@font-face{{font-family:P;src:url({fr('Poppins400.woff2')});font-weight:400}}@font-face{{font-family:P;src:url({fr('Poppins700.woff2')});font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}}
#post{{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:P;color:#421E28}}
.rosa{{background:radial-gradient(ellipse 55% 40% at 25% 20%,#fff1ef,transparent 70%),radial-gradient(ellipse 55% 45% at 80% 85%,#f6cdc8,transparent 70%),#FADCD8}}
.creme{{background:radial-gradient(ellipse 60% 45% at 30% 25%,#fbf8f5,transparent 70%),radial-gradient(ellipse 60% 45% at 75% 80%,#e9e1db,transparent 70%),#F0EBE7}}
#post.vinho{{color:#F4C3BE;background:radial-gradient(ellipse 55% 40% at 22% 25%,#6a3042,transparent 70%),radial-gradient(ellipse 55% 45% at 80% 78%,#35151f,transparent 70%),#4f2432}}
.tex{{position:absolute;inset:0;z-index:30;pointer-events:none;opacity:.45;mix-blend-mode:multiply;background:repeating-linear-gradient(0deg,rgba(0,0,0,.03) 0 1px,transparent 1px 4px),repeating-linear-gradient(90deg,rgba(0,0,0,.028) 0 1px,transparent 1px 4px)}}
.tex2{{position:absolute;inset:0;z-index:31;pointer-events:none;opacity:.28;mix-blend-mode:overlay;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='300' height='300' filter='url(%23n)'/%3E%3C/svg%3E")}}
.a{{position:absolute}}
.R{{font-family:R;line-height:1;letter-spacing:.005em;-webkit-text-stroke:1.5px currentColor}}
.C{{font-family:C;line-height:1;-webkit-text-stroke:1.3px currentColor;color:#9B506E}}
.vinho .C{{color:#F4C3BE}}
.P{{font-family:P;letter-spacing:-.01em;line-height:1.32}}
.c{{text-align:center}}
.ln{{position:absolute;height:6px;border-radius:3px;background:#D1DCCC}}
.rod{{position:absolute;left:0;right:0;bottom:50px;text-align:center;font-size:20px;letter-spacing:.04em;text-transform:uppercase;z-index:25}}
.rod b{{font-weight:700}}
.pil{{position:absolute;background:#421E28;color:#F4C3BE;border-radius:44px;font-size:36px;padding:14px 38px 18px;letter-spacing:-.01em;white-space:nowrap}}
.tag{{position:absolute;border:3px solid #9B506E;color:#9B506E;background:#fff8f6;border-radius:40px;font-size:40px;padding:10px 34px 14px;white-space:nowrap;font-weight:700}}
.ph{{position:absolute;overflow:hidden}}.ph img{{width:100%;height:100%;object-fit:cover;display:block}}
'''
def star(x,y,s,c): return f'<svg class="a" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;z-index:6" viewBox="-10 -10 20 20"><path fill="{c}" d="M0,-10 L2.2,-2.2 10,0 2.2,2.2 0,10 -2.2,2.2 -10,0 -2.2,-2.2Z"/></svg>'
def heart(x,y,s,c='#B36978'): return f'<svg class="a" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;z-index:6" viewBox="0 0 100 90"><path fill="{c}" d="M50,88 C10,58 0,38 0,24 0,10 12,0 26,0 37,0 45,6 50,14 55,6 63,0 74,0 88,0 100,10 100,24 100,38 90,58 50,88Z"/></svg>'
def sheep(x,y,s,body,head,flip=False,rot=0):
    t=f'scale(-1,1) translate(-120,0)' if flip else ''
    return f'''<svg class="a" style="left:{x}px;top:{y}px;width:{s}px;height:{s*.8}px;transform:rotate({rot}deg);z-index:5" viewBox="0 0 120 96"><g transform="{t}">
<rect x="34" y="62" width="8" height="26" rx="4" fill="{head}"/><rect x="74" y="62" width="8" height="26" rx="4" fill="{head}"/>
<g fill="{body}"><circle cx="40" cy="48" r="20"/><circle cx="60" cy="38" r="22"/><circle cx="80" cy="48" r="20"/><circle cx="58" cy="60" r="20"/><circle cx="30" cy="40" r="14"/><circle cx="86" cy="36" r="14"/></g>
<ellipse cx="100" cy="42" rx="14" ry="17" fill="{head}"/><ellipse cx="96" cy="30" rx="9" ry="5" fill="{head}" transform="rotate(-25 96 30)"/>
<circle cx="104" cy="40" r="2.4" fill="#fff"/></g></svg>'''
def arch(x,y,w,h,src,pos='50% 40%',shadow='#421E28'):
    r=w/2
    d=f'M0,{h} L0,{r} A{r},{r} 0 0 1 {w},{r} L{w},{h-26} Q{w},{h} {w-26},{h} L26,{h} Q0,{h} 0,{h-26} Z'
    return f'''<div class="a" style="left:{x+16}px;top:{y+16}px;width:{w}px;height:{h}px;background:{shadow};clip-path:path('{d}')"></div>
<div class="a" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#fff;clip-path:path('{d}')"></div>
<div class="ph" style="left:{x+12}px;top:{y+12}px;width:{w-24}px;height:{h-24}px;clip-path:path('M0,{h-24} L0,{r-12} A{r-12},{r-12} 0 0 1 {w-24},{r-12} L{w-24},{h-48} Q{w-24},{h-24} {w-48},{h-24} L24,{h-24} Q0,{h-24} 0,{h-48} Z')"><img src="{src}" style="object-position:{pos}"></div>'''
def page(cls,body,rod='#421E28'):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div id="post" class="{cls}">{body}<div class="rod" style="color:{rod}">Dra Mariana Aquino | <b>Psiquiatria Infantil</b></div><div class="tex"></div><div class="tex2"></div></div></body></html>'
P={}
# 2 — rebanho desenhado: todas iguais e uma marrom fora da fila
herd=''.join(sheep(30+i*205,470,200,'#FFFFFF','#421E28',rot=0) for i in range(5) if i!=3)
P[2]=page('creme',f'''
<div class="a P" style="left:90px;top:130px;font-size:40px">Era uma vez um rebanho que andava sempre do mesmo jeito.</div>
<div class="a R" style="left:86px;top:250px;font-size:84px;line-height:1.02">Mesmo passo.<br>Mesmo caminho.</div>
{herd}{sheep(660,640,200,'#A4744F','#5a3a28',rot=-8)}
<div class="ln" style="left:60px;right:60px;top:640px;height:4px;background:#D1DCCC"></div>
<div class="a R" style="left:86px;top:850px;font-size:84px;line-height:1.02">Até que nasceu uma<br>ovelhinha <span class="C" style="font-size:104px">diferente.</span></div>
<div class="a P" style="left:90px;top:1080px;font-size:38px">E o rebanho <b>não soube o que fazer com ela.</b></div>
{star(930,170,46,'#F4C3BE')}{star(980,240,24,'#D1DCCC')}''')
# 3 — pílulas empilhadas
pills=[("Ela sentia tudo um pouco mais forte.",90,330,-2),("Perguntava o que ninguém perguntava.",170,450,1.5),("Não conseguia ficar parada na fila.",70,570,-1),("Chorava pelo que chamavam de “bobagem”.",130,690,1.5)]
P[3]=page('rosa',''.join(f'<div class="pil P" style="left:{x}px;top:{y}px;transform:rotate({r}deg)">{t}</div>' for t,x,y,r in pills)+f'''
<div class="a R c" style="left:0;right:0;top:150px;font-size:88px">Ela era assim:</div>
<div class="ln" style="left:425px;width:230px;top:262px"></div>
<div class="a P c" style="left:100px;right:100px;top:880px;font-size:40px">E, sem ninguém combinar,<br>ganhou um apelido:</div>
<div class="a c C" style="left:0;right:0;top:1000px;font-size:128px">a ovelha negra</div>
{heart(930,860,56)}{star(90,1010,40,'#fff')}''')
# 4 — vinho, título grande
P[4]=page('vinho',f'''
<div class="a P" style="left:100px;top:190px;font-size:42px;color:#F0EBE7">Mas quem estuda famílias sabe:</div>
<div class="a R" style="left:94px;top:290px;font-size:104px;line-height:1.02;color:#F0EBE7">esse rótulo fala<br>mais do <span style="color:#F4C3BE">rebanho</span><br>do que da ovelha.</div>
<div class="ln" style="left:100px;width:260px;top:640px"></div>
<div class="a P" style="left:100px;right:110px;top:700px;font-size:40px;color:#F0EBE7">Muitas vezes, ela é só quem mostra em voz alta <b>o que todo mundo sente em silêncio.</b></div>
<div class="a C" style="left:96px;top:960px;font-size:96px;line-height:1.05">a diferença dela era<br>um pedido de ajuda</div>
{star(900,200,52,'#F4C3BE')}{star(960,290,24,'#D1DCCC')}''','#F0EBE7')
# 5 — etiquetas inclinadas
tags=[("“o difícil”",90,500,-5),("“a dramática”",560,490,4),("“o que não para quieto”",150,620,2),("“a que dá trabalho”",430,740,-3)]
P[5]=page('creme',f'''
<div class="a P" style="left:90px;top:140px;font-size:40px">Eu encontro essa ovelhinha toda semana no consultório.</div>
<div class="a R" style="left:86px;top:250px;font-size:86px;line-height:1.05">Ela chega com<br><span class="C" style="font-size:104px">outros nomes:</span></div>
'''+''.join(f'<div class="tag P" style="left:{x}px;top:{y}px;transform:rotate({r}deg)">{t}</div>' for t,x,y,r in tags)+f'''
<div class="a P" style="left:90px;right:90px;top:880px;font-size:38px">E, por trás do apelido, quase sempre existe uma criança pedindo, <b>do jeito que consegue:</b></div>
<div class="a C c" style="left:0;right:0;top:1050px;font-size:80px">“me olha com mais calma”</div>
{heart(940,620,58)}{star(70,760,40,'#F4C3BE')}''')
# 6 — arco com a ovelhinha de óculos
P[6]=page('rosa',f'''
{arch(80,250,420,600,LG,'50% 30%')}
<div class="a P" style="left:560px;top:250px;width:440px;font-size:38px">Foi pensando nela que nasceu</div>
<div class="a R" style="left:556px;top:360px;width:460px;font-size:84px;line-height:1.02">a nossa<br>ovelhinha.</div>
<div class="ln" style="left:560px;width:200px;top:560px"></div>
<div class="a P" style="left:560px;top:600px;width:440px;font-size:34px">Nem branca como o rebanho esperava, nem negra como o rótulo dizia.</div>
<div class="a C" style="left:556px;top:780px;font-size:76px;line-height:1.1">marrom, do<br>jeitinho dela</div>
<div class="a P" style="left:90px;right:90px;top:1000px;font-size:38px;text-align:center">E de óculos, porque o convite é sempre o mesmo:<br><b>olhar de novo, com mais carinho, antes de rotular.</b></div>
{heart(40,190,60)}{star(980,200,40,'#fff')}{star(940,1080,26,'#D1DCCC')}''')
# 7 — lista com linhas + oval
rows=["a criança que não cabe no padrão.","a mãe que chora escondida no carro.","o pai que se reconheceu no filho.","a avó tentando entender um mundo novo."]
P[7]=page('creme',f'''
<div class="ph" style="right:70px;top:110px;width:250px;height:300px;border-radius:48% 52% 45% 55%/55% 45% 55% 45%;transform:rotate(6deg);border:8px solid #fff;box-shadow:12px 12px 0 #F4C3BE"><img src="{L3}" style="object-position:50% 20%"></div>
<div class="a R" style="left:86px;top:200px;font-size:96px;line-height:1">Às vezes<br>ela é…</div>
'''+''.join(f'<div class="a P" style="left:90px;right:90px;top:{470+i*118}px;font-size:40px;padding-bottom:22px;border-bottom:3px solid #D1DCCC"><b style="color:#9B506E">•</b>&nbsp; {t}</div>' for i,t in enumerate(rows))+f'''
<div class="a C" style="left:90px;right:60px;top:960px;font-size:62px;line-height:1.12">e às vezes sou eu, ouvindo tudo isso com o coração apertado e cheio de esperança</div>
{heart(60,140,44)}''')
# 8 — vinho, título em adesivo
P[8]=page('vinho',f'''
<div class="a P c" style="left:0;right:0;top:170px;font-size:42px;color:#F0EBE7">E sabe como essa história termina?</div>
<div class="a P c" style="left:110px;right:110px;top:300px;font-size:44px;color:#F0EBE7">A ovelhinha <b>não precisou mudar de cor</b> para ser amada.<br><br>Precisou só de alguém que olhasse pra ela e dissesse:</div>
<div class="a R c" style="left:0;right:0;top:700px;font-size:170px;color:#421E28;-webkit-text-stroke:22px #F4C3BE;paint-order:stroke fill">eu te vejo.</div>
<div class="a C c" style="left:0;right:0;top:930px;font-size:88px">e está tudo bem ser você</div>
{heart(505,1110,70,'#F4C3BE')}{star(120,640,44,'#F4C3BE')}{star(910,880,30,'#D1DCCC')}''','#F0EBE7')
# 9 — toda sexta + memes
cards=[(M1,70,560,-7),(M9,380,520,2),(M2,690,570,8)]
P[9]=page('rosa',f'''
<div class="a P c" style="left:0;right:0;top:140px;font-size:40px">A partir de agora, ela vai morar aqui com a gente.</div>
<div class="a R c" style="left:0;right:0;top:230px;font-size:120px">toda sexta-feira</div>
<div class="a C c" style="left:0;right:0;top:370px;font-size:96px">sextou com ovelhinha</div>
'''+''.join(f'<div class="ph" style="left:{x}px;top:{y}px;width:320px;height:400px;transform:rotate({r}deg);border:8px solid #fff;box-shadow:0 14px 30px rgba(66,30,40,.25);border-radius:6px"><img src="{s}"></div>' for s,x,y,r in cards)+f'''
<div class="a P c" style="left:90px;right:90px;top:1010px;font-size:36px">para rir (e às vezes se emocionar) com vocês das dores e das delícias de criar uma criança que foge do padrão.</div>
<div class="a P c" style="left:0;right:0;top:1150px;font-size:38px;font-weight:700;color:#9B506E">mas antes, ela precisa de um nome →</div>
{star(960,330,44,'#fff')}{heart(90,1170,50)}''')
# 10 — nomes
names=[("Mel","doce do jeito dela"),("Canela","marrom e cheia de personalidade"),("Cacau","pequena e intensa"),("Nina","para acalmar o rebanho")]
cardh=''.join(f'''<div class="a" style="left:{90+(i%2)*460}px;top:{430+(i//2)*250}px;width:440px;height:220px;background:{'#F4C3BE' if i in (0,3) else '#D1DCCC'};border-radius:28px;transform:rotate({[-1.5,1.5,1,-1][i]}deg)">
<div class="R c" style="margin-top:34px;font-size:84px">{n}</div><div class="P c" style="font-size:28px;margin-top:10px">{d}</div></div>''' for i,(n,d) in enumerate(names))
P[10]=page('creme',f'''
<div class="a R c" style="left:0;right:0;top:150px;font-size:100px">Me ajuda a escolher?</div>
<div class="a C c" style="left:0;right:0;top:280px;font-size:84px">o nome da nossa ovelhinha</div>
{cardh}
<div class="a P c" style="left:0;right:0;top:960px;font-size:38px"><b>Comenta o seu favorito</b> ou sugere outro!</div>
<div class="a P c" style="left:0;right:0;top:1030px;font-size:34px">O nome escolhido será revelado na próxima sexta.</div>
<div class="a C c" style="left:0;right:0;top:1110px;font-size:62px">quem é a ovelhinha da sua família?</div>
{heart(960,70,46)}{star(50,80,40,'#F4C3BE')}''')
os.makedirs(S+'car/html',exist_ok=True)
for k,v in P.items(): open(S+f'car/html/slide-{k:02d}.html','w').write(v)
