import json
S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
src=open(S+'tdah.py').read(); exec(src[:src.index('def frase(')])
NOV=json.load(open(S+'nov.json'))
FLT='filter:saturate(.85) sepia(.08) contrast(.97)'
def im(k): return 'file://'+(NOV[k] if k in NOV else S+k)
def pg(bg,body,dark=False):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}.G{{font-family:R;letter-spacing:-.035em;line-height:.86;-webkit-text-stroke:3px currentColor}}</style></head><body><div id="post" style="background:{bg};color:{CREME if dark else VINHO}">{body}<div class="tex"></div><div class="tex2" style="opacity:.25"></div><div class="grao" style="opacity:{.5 if dark else 1}"></div></div></body></html>'
def handles(c,top=48):
    h=f'<span>DRA. MARIANA <b>AQUINO</b></span>'
    return f'<div class="a P" style="left:100px;right:100px;top:{top}px;display:flex;justify-content:space-between;font-size:19px;letter-spacing:.05em;color:{c};z-index:12">{h}{h}{h}</div>'
def fonte(t,c,top=1240,left=100):
    return f'<div class="a P" style="left:{left}px;right:100px;top:{top}px;font-size:19px;font-style:italic;color:{c};opacity:.8">Fonte: {t}</div>' if t else ''
def sticker(k,pos,l,t,w,h,rot=0,r=36,b=12,z=8):
    return f'<div class="a" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px;border:{b}px solid #fff;border-radius:{r}px;overflow:hidden;transform:rotate({rot}deg);box-shadow:0 18px 40px rgba(40,15,22,.28);z-index:{z}"><img src="{im(k)}" style="width:100%;height:100%;object-fit:cover;object-position:{pos};{FLT}"></div>'
def janela(k,pos,l,t,w,h,bar=VINHO):
    return f'''<div class="a" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px;border-radius:34px;overflow:hidden;background:#fff;z-index:5;box-shadow:0 14px 34px rgba(66,30,40,.14)">
<div style="height:66px;background:{bar};display:flex;gap:12px;align-items:center;padding-left:34px"><i style="width:13px;height:13px;border-radius:50%;background:{CREME}"></i><i style="width:13px;height:13px;border-radius:50%;background:{CREME}"></i><i style="width:13px;height:13px;border-radius:50%;background:{CREME}"></i></div>
<img src="{im(k)}" style="width:100%;height:{h-66}px;object-fit:cover;object-position:{pos};{FLT}"></div>'''
def circ(html,l,t,d,bg=SALVIA,c=VINHO,fs=30,pad=70,z=6):
    return f'<div class="a P" style="left:{l}px;top:{t}px;width:{d}px;height:{d}px;border-radius:50%;background:{bg};color:{c};display:flex;align-items:center;justify-content:center;text-align:center;padding:{pad}px;box-sizing:border-box;font-size:{fs}px;line-height:1.22;z-index:{z}"><div>{html}</div></div>'
def seta(txt,top,l=560,w=440,fs=40):
    return f'<div class="a" style="left:{l}px;top:{top}px;width:{w}px;display:flex;gap:14px;align-items:stretch"><div style="flex:none;width:60px;background:{AMEIXA};display:flex;align-items:center;justify-content:center"><svg viewBox="0 0 24 24" style="width:30px"><path d="M8 4l8 8-8 8" fill="none" stroke="#fff" stroke-width="3.2"/></svg></div><div class="P" style="flex:1;background:{SALVIA};font-size:{fs}px;padding:6px 26px 10px;color:{VINHO}">{txt}</div></div>'
def lab(t,c,fs=54): return f'<span class="C" style="font-size:{fs}px;color:{c};-webkit-text-stroke:1px {c}">{t}</span>'
def ac(l,c=ROSE): return f'<span class="C" style="font-size:1.25em;line-height:0;margin:0 -.04em 0 -.02em!important;color:{c};-webkit-text-stroke:1.5px {c};letter-spacing:0;margin:0 .02em">{l}</span>'
def ghost(word,top,c,n=4):
    row=('&nbsp;'+word)*3
    return ''.join(f'<div class="a P" style="left:-40px;right:-40px;top:{top+i*78}px;font-size:92px;font-weight:700;text-align:center;white-space:nowrap;letter-spacing:-.03em;color:{c};opacity:{.16-i*.03};z-index:2;line-height:1">{row}</div>' for i in range(n))
LG=lambda w,inv=False: f'<img class="a" src="{LOGO}" style="left:50%;transform:translateX(-50%);bottom:36px;width:{w}px;z-index:12;{"filter:brightness(0) invert(.93) sepia(.2)" if inv else ""}">'
def setas_nav(top=1250): return f'<div class="a" style="left:0;right:0;top:{top}px;display:flex;justify-content:center;gap:14px;z-index:12"><div style="width:46px;height:46px;border-radius:50%;background:#cfc3c1;display:flex;align-items:center;justify-content:center"><svg viewBox="0 0 24 24" style="width:22px"><path d="M15 5l-7 7 7 7" fill="none" stroke="#fff" stroke-width="3"/></svg></div><div style="width:46px;height:46px;border-radius:50%;background:{VINHO};display:flex;align-items:center;justify-content:center"><svg viewBox="0 0 24 24" style="width:22px"><path d="M9 5l7 7-7 7" fill="none" stroke="#fff" stroke-width="3"/></svg></div></div>'
CR,RS,VN=CREME,'#F4C3BE',VINHO
P={}
# 1 capa
P[1]=pg(CR,f'''<div class="a P" style="left:100px;right:100px;top:48px;display:flex;justify-content:space-between;font-size:20px;letter-spacing:.05em;z-index:12"><span>DRA. MARIANA <b>AQUINO</b></span><span>PSIQUIATRIA INFANTIL</span></div>
{janela('n090','18% 50%',330,150,670,610)}
{circ('Férias chegaram,<br><b>e o humor</b>',60,300,400,fs=50,pad=50)}
{sp('left:280px;top:190px',ROSE,50)}
<div class="a P" style="left:100px;top:800px;font-size:22px;letter-spacing:.12em;text-transform:uppercase;font-weight:700;color:{AMEIXA}">rotina e emoções nas férias</div>
<div class="a G" style="left:90px;top:850px;font-size:200px">saiu de</div>
<div class="a G" style="left:90px;top:1022px;font-size:200px">fé{ac('r')}ias?</div>
<div class="a P" style="left:735px;top:1050px;width:270px;font-size:23px;line-height:1.3;text-align:justify"><b>POR QUE A MUDANÇA DE ROTINA MEXE COM AS CRIANÇAS,</b> e 3 dicas rápidas.</div>
{setas_nav()}''')
# 2
P[2]=pg(RS,f'''{handles(VN)}
{sticker('n018','50% 45%',700,110,300,330,5,26,10)}
<div class="a P" style="left:100px;top:180px;font-size:38px">Era pra ser descanso…</div>
<div class="a G" style="left:92px;top:250px;font-size:128px">por que ele<br>está mais<br>irritado?</div>
<div class="a" style="left:100px;top:640px;width:880px">{lab('o porquê',AMEIXA)}<div class="R" style="font-size:52px;margin-top:4px">Saber o que vem a seguir traz segurança.</div></div>
<div class="a P" style="left:100px;top:820px;width:420px;font-size:28px;line-height:1.3">As férias são tempo de descanso e de convivência. Mesmo assim, algumas crianças e adolescentes ficam mais</div>
{seta('irritados,',830)}{seta('ansiosos ou',910)}{seta('agitados',990)}
<div class="a P" style="left:100px;top:1085px;width:880px;font-size:28px;line-height:1.3">quando a rotina muda de repente. Isso porque a previsibilidade, ou seja, <b>saber o que vem a seguir, ajuda muitas crianças a se sentirem seguras.</b></div>
{fonte('Spagnola e Fiese, Infants &amp; Young Children, 2007.',VN,1250)}''')
# 3
P[3]=pg(VN,f'''{handles(CR)}
<div class="a P c" style="left:80px;right:80px;top:130px;font-size:36px">Então vou ter que montar uma agenda pras férias?</div>
<div class="a C c" style="left:0;right:0;top:200px;font-size:170px;color:{RS};-webkit-text-stroke:2px {RS}">a boa notícia</div>
<div class="a R c" style="left:60px;right:60px;top:410px;font-size:72px;color:{CR}">Não precisa de agenda rígida.</div>
{circ('Sem a estrutura da escola, é comum o sono atrasar e as telas ganharem espaço. Mas não é preciso transformar as férias numa agenda: <b>manter alguns pontos fixos ao longo do dia já pode trazer mais tranquilidade para toda a família.</b>',450,560,580,fs=28,pad=80,z=4)}
{sticker('n001','50% 60%',70,600,420,560,-3)}
{fonte('Brazendale et al., Int J Behav Nutr Phys Act, 2017.',CR,1255)}''',True)
# 4
P[4]=pg(CR,f'''<div class="a" style="left:0;top:0;width:500px;height:800px;overflow:hidden;border-radius:0 0 40px 0"><img src="{im('n033')}" style="width:100%;height:100%;object-fit:cover;object-position:12% 40%;{FLT}"></div>
{sp('left:440px;top:110px',ROSE,56)}
<div class="a P" style="left:560px;top:60px;font-size:19px;letter-spacing:.05em">DRA. MARIANA <b>AQUINO</b></div>
<div class="a" style="left:560px;top:140px">{lab('na prática',AMEIXA,50)}<div class="P" style="font-size:36px;font-weight:700;margin-top:2px;width:440px">Mantenha âncoras na rotina</div></div>
<div class="a P" style="left:510px;right:50px;top:320px;background:{VN};color:{CR};border-radius:24px;padding:32px 38px;font-size:27px;line-height:1.38;z-index:6">Horários aproximados para dormir, acordar e fazer as refeições ajudam a organizar o dia, mesmo nas férias. Não precisa ser no relógio: o importante é o dia ter um começo, um meio e um fim reconhecíveis.</div>
<div class="a G" style="left:92px;top:850px;font-size:124px">Dormir, acordar<br>e comer</div>
<div class="a P" style="left:590px;top:990px;font-size:46px;line-height:1.05">em horários<br>parecidos.</div>
<div class="a P" style="left:100px;right:100px;top:1135px;font-size:28px;line-height:1.35">E o sono pesa no humor: <b>dormir menos deixa as emoções mais à flor da pele.</b></div>
{fonte('Paruthi et al. (AASM), J Clin Sleep Med, 2016; Gruber et al., Pediatrics, 2012.',VN,1250)}''')
# 5
P[5]=pg(VN,f'''{handles(CR)}
<div class="a c" style="left:0;right:0;top:130px"><div class="P" style="font-size:76px;line-height:1">Combine o uso de telas</div><div class="G" style="font-size:118px;margin-top:6px;color:{CR}">com antecedência.</div></div>
{ghost('TELAS',420,CR)}
{sticker('n028','55% 45%',335,385,410,380,-2,200,12)}
<div class="a c" style="left:80px;right:80px;top:810px">{lab('na prática',RS,50)}<div class="R" style="font-size:54px;color:{CR};margin-top:2px">Acordo feito com calma funciona melhor.</div>
<div class="P" style="font-size:27px;line-height:1.36;margin-top:22px">Acordos feitos antes do momento de desligar, com calma, costumam funcionar melhor do que decisões de última hora. Vale combinar quanto tempo, em que momentos e onde, e deixar a criança participar. <b style="color:{RS}">Avisar "faltam 10 minutos" também ajuda na transição.</b></div></div>
{fonte('AAP, Family Media Plan; Council on Communications and Media (AAP), Pediatrics, 2016.',CR,1265)}''',True)
# 6
P[6]=pg(RS,f'''{handles(VN)}
{janela('n058','50% 40%',330,120,670,520)}
{circ('<b>"Como foi o seu dia?"</b> abre muitas portas.',60,250,370,bg=SALVIA,fs=40,pad=50)}
<div class="a" style="left:100px;top:670px">{lab('na prática',AMEIXA,50)}</div>
<div class="a G" style="left:92px;top:735px;font-size:122px">Abra espaço<br>para conversar</div>
<div class="a P" style="left:100px;top:970px;width:880px;font-size:27px;line-height:1.34">Perguntar como foi o dia e acolher o que a criança sente fortalece o vínculo e ajuda a nomear as emoções: "você ficou frustrado porque a gente teve que ir embora da praia, né?". <b>Acolher o sentimento não é concordar com tudo: o limite continua, com carinho.</b></div>
{fonte('Havighurst et al., J Child Psychol Psychiatry, 2010.',VN,1250)}''')
# 7
P[7]=pg(CR,f'''<div class="a" style="right:0;top:0;width:450px;height:1350px;overflow:hidden"><img src="{im('n020')}" style="width:100%;height:100%;object-fit:cover;object-position:50% 40%;{FLT}"></div>
<div class="a P" style="left:80px;top:60px;font-size:19px;letter-spacing:.05em">DRA. MARIANA <b>AQUINO</b></div>
<div class="a" style="left:80px;top:150px;width:520px">{lab('fica atento',AMEIXA,56)}</div>
<div class="a P" style="left:80px;right:400px;top:240px;background:{SALVIA};border-radius:24px;padding:28px 34px;font-size:38px;line-height:1.2;font-weight:700;z-index:6">E se a mudança no comportamento não passar?</div>
<div class="a G" style="left:76px;top:520px;width:560px;font-size:112px">Cada criança reage de um jeito.</div>
<div class="a P" style="left:80px;top:1000px;width:520px;font-size:27px;line-height:1.36">Se você notar mudanças de comportamento que preocupam, que duram muito tempo ou que atrapalham o dia a dia, <b>o caminho é conversar com o pediatra ou com um profissional de saúde mental</b> para uma avaliação individual.</div>''')
# 8
P[8]=pg(VN,f'''{handles(CR)}
<div class="a c" style="left:0;right:0;top:120px">{lab('me conta',RS,130)}<div class="R" style="font-size:66px;color:{CR};margin:10px 90px 0">Como estão as férias aí na sua casa?</div></div>
{sticker('capas/18248f14.jpg','50% 35%',80,470,400,540,-3)}
{circ('<b>Conta aqui nos comentários!</b><br><span style="font-size:26px">(e qual âncora já funciona por aí?)</span>',540,450,440,fs=36,pad=60)}
<div class="a P" style="left:540px;width:450px;top:910px;font-size:25px;line-height:1.36">Se alguma mudança está pesando no dia a dia do seu filho, <b style="color:{RS}">vale uma avaliação com calma.</b> Atendo no Largo do Machado, na Barra e online.</div>
<div class="a" style="left:0;right:0;top:1080px;display:flex;flex-direction:column;align-items:center;gap:14px"><div class="P" style="background:{RS};color:{VN};border-radius:40px;padding:12px 36px 14px;font-size:30px;font-weight:700">O link para agendar está na bio</div>{lab('com carinho, Dra. Mariana',CR,34)}</div>
{LG(130,True)}''',True)
# 9
L=['Spagnola M, Fiese BH. Infants &amp; Young Children, 2007.','Brazendale K et al. Int J Behav Nutr Phys Act, 2017.','Paruthi S et al. (AASM). J Clin Sleep Med, 2016.','Gruber R et al. Pediatrics, 2012.','AAP. Family Media Plan.','Council on Communications and Media (AAP). Pediatrics, 2016.','Havighurst SS et al. J Child Psychol Psychiatry, 2010.']
P[9]=pg(CR,f'''{handles(VN)}
<div class="a G" style="left:92px;top:200px;font-size:190px">Fon{ac('t')}es</div>
<div class="a P" style="left:100px;top:420px;font-size:30px">usadas neste carrossel</div>
<div class="a" style="left:100px;right:100px;top:530px;display:flex;flex-direction:column;gap:22px">{''.join(f'<div style="display:flex;gap:18px;align-items:center"><div style="flex:none;width:40px;height:40px;background:{AMEIXA};display:flex;align-items:center;justify-content:center"><svg viewBox="0 0 24 24" style="width:20px"><path d="M8 4l8 8-8 8" fill="none" stroke="#fff" stroke-width="3.2"/></svg></div><div class="P" style="font-size:27px">{x}</div></div>' for x in L)}</div>
{LG(140)}''')
for k,v in P.items(): open(S+'ed/s%02d.html'%k,'w').write(v)
