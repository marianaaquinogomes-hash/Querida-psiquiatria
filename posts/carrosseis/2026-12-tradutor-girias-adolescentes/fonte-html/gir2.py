import json
S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
src=open(S+'tdah.py').read(); exec(src[:src.index('def frase(')])
g=open(S+'girias.py').read(); exec(g[g.index('def selo('):g.index('def card(')])
NOV=json.load(open(S+'nov.json'))
def im(k): return 'file://'+(NOV[k] if k in NOV else S+'ser/'+k+'.jpg')
BG={'creme':CREME,'rosa':'#F2C9C3','vinho':VINHO,'rose':'#C98A95'}
def pg(c,body,dark=False):
    fc=CREME if dark else VINHO
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}
.Rb{{font-family:R;letter-spacing:-.025em;line-height:.9;-webkit-text-stroke:2.5px currentColor}}
.ln{{position:absolute;border-left:2px solid currentColor;border-bottom:2px solid currentColor;opacity:.7}}
</style></head><body><div id="post" style="background:{BG[c]};color:{fc}">{body}
<div class="a P" style="left:0;right:0;bottom:50px;text-align:center;font-size:20px;letter-spacing:.06em;color:{fc}">DRA. MARIANA AQUINO&nbsp;&nbsp;|&nbsp;&nbsp;PSIQUIATRIA INFANTIL</div>
<div class="tex"></div><div class="tex2" style="opacity:.22"></div><div class="grao" style="opacity:{.45 if dark else .9}"></div></div></body></html>'''
def foto(k,pos,l,t,w,h,r=34,extra='',sc=1):
    return f'<div class="a" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px;border-radius:{r}px;overflow:hidden;z-index:4;{extra}"><img src="{im(k)}" style="width:100%;height:100%;object-fit:cover;object-position:{pos};transform:scale({sc});filter:saturate(.9) contrast(.97)"></div>'
def ep(t,c,fs=54): return f'<span class="C" style="font-size:{fs}px;color:{c};-webkit-text-stroke:1px {c}">{t}</span>'
def pill(t,bg,c,fs=34,rot=0,extra=''):
    return f'<div class="R" style="display:inline-block;background:{bg};color:{c};-webkit-text-stroke:1px {c};border-radius:60px;padding:16px 40px 20px;font-size:{fs}px;line-height:1.1;transform:rotate({rot}deg);box-shadow:0 10px 24px rgba(40,15,22,.18);{extra}">{t}</div>'
P={}
# 1 capa
P[1]=pg('creme',f'''
<div class="a" style="left:90px;top:120px"><div class="Rb" style="font-size:150px">Cringe?<br>Delulu?<br>Rizz?</div></div>
<div class="a" style="left:640px;top:330px;width:360px;text-align:left">{ep('Calma.',AMEIXA,70)}<div class="R" style="font-size:70px;margin-top:2px">Eu traduzo.</div></div>
{foto('capa2','50% 40%',90,580,900,560)}
<div class="a" style="left:0;right:0;top:1170px;text-align:center;z-index:6">{pill('Um tradutor das gírias adolescentes para pais.',VINHO,CREME,32)}</div>''')
# 2 farmar aura: palavra gigante + foto sobrepondo a base
P[2]=pg('rosa',f'''
<div class="a P" style="left:90px;top:120px;font-size:34px">Hoje eles chamam de...</div>
<div class="a Rb" style="left:82px;top:170px;font-size:205px;z-index:2">farmar<br>aura</div>
{foto('aura','50% 30%',430,470,560,520)}
<div class="a" style="left:90px;top:1020px;width:900px">{ep('Mas na sua época era...',AMEIXA)}<div class="R" style="font-size:64px;margin-top:8px">“Ganhar moral com a galera.”</div></div>''')
# 3 fiquei gag: aspas gigantes (modelo próprio)
Q=lambda y: f'<div class="a R" style="left:70px;top:{y}px;font-size:420px;line-height:1;color:{ROSE};opacity:.35;-webkit-text-stroke:0">“</div>'
P[3]=pg('creme',f'''
<div class="a" style="left:100px;top:150px"><div class="Rb" style="font-size:110px">Hoje eles</div>{ep('dizem',AMEIXA,80)}</div>
{Q(300)}<div class="a P" style="left:170px;top:440px;font-size:76px;font-weight:700;z-index:3">Fiquei gag</div>
{foto('n038','50% 30%',680,130,320,400,160)}
<div class="a" style="left:100px;top:660px"><div class="Rb" style="font-size:110px">Na sua época</div>{ep('era',AMEIXA,80)}</div>
{Q(810)}<div class="a P" style="left:170px;top:950px;width:780px;font-size:76px;font-weight:700;line-height:1.1;z-index:3">Fiquei de queixo caído!</div>''')
# 4 six seven: vinho, foto arredondada + pílulas
P[4]=pg('vinho',f'''
<div class="a P c" style="left:0;right:0;top:110px;font-size:34px">Hoje eles dizem...</div>
<div class="a Rb c" style="left:0;right:0;top:165px;font-size:140px;color:{CREME}">six seven (67)</div>
{foto('n111','50% 50%',90,370,900,520)}
<div class="a c" style="left:0;right:0;top:920px">{ep('Mas na sua época também existiam...',PESSEGO,50)}</div>
<div class="a" style="left:90px;top:1010px;z-index:6">{pill('Aquelas piadas sem sentido',ROSE,CREME,46,-2)}</div>
<div class="a" style="right:70px;top:1110px;z-index:6">{pill('que só a sua turma achava engraçadas.',PESSEGO,VINHO,44,1.5)}</div>''',True)
# 5 delulu: selo
P[5]=pg('creme',f'''
<div class="a P" style="left:90px;top:120px;font-size:34px">Hoje eles chamam de...</div>
<div class="a Rb" style="left:82px;top:165px;font-size:200px">delulu</div>
{foto('n023','50% 50%',90,440,540,700)}
<div class="a" style="left:670px;top:470px;width:330px">{ep('Mas na sua época era...',AMEIXA,52)}</div>
<div class="a" style="left:530px;top:690px;width:480px;height:430px;z-index:6;filter:drop-shadow(0 12px 22px rgba(66,30,40,.18))">{selo(480,430,'#F8F5EC')}
<div class="a R c" style="left:60px;right:60px;top:0;bottom:0;display:flex;align-items:center;justify-content:center;font-size:52px;line-height:1.08;-webkit-text-stroke:1.2px {VINHO}"><div>“Criar uma novela inteira <span class="C" style="color:{ROSE};-webkit-text-stroke:1px {ROSE};font-size:1.1em">na cabeça.</span>”</div></div></div>''')
# 6 rizz: tarjas sobrepostas + linha em L
TJ=lambda t,l,top,fs=74: f'<div class="a R" style="left:{l}px;top:{top}px;background:{PESSEGO};padding:6px 22px 14px;font-size:{fs}px;-webkit-text-stroke:1.2px {VINHO};z-index:6">{t}</div>'
P[6]=pg('creme',f'''
<div class="a P" style="left:90px;top:120px;font-size:34px">Hoje eles chamam de...</div>
<div class="a Rb" style="left:82px;top:165px;font-size:210px">rizz</div>
{foto('rizz','55% 30%',540,130,450,620)}
<div class="a" style="left:90px;top:800px">{ep('Mas na sua época era...',AMEIXA)}</div>
{TJ('Ter lábia',90,900)}{TJ('e saber conquistar',170,1010)}{TJ('alguém.',90,1120)}
''')
# 7 brainrot: vinho, linha em L (modelo próprio)
P[7]=pg('vinho',f'''
{foto('pout','50% 30%',540,110,450,600)}
<div class="a P" style="left:90px;top:150px;font-size:34px">Hoje eles<br>chamam de...</div>
<div class="a Rb" style="left:82px;top:300px;font-size:120px;color:{CREME}">brain<br>rot</div>
<div class="a" style="left:90px;top:750px">{ep('Mas na sua época seria...',PESSEGO)}</div>
<div class="ln" style="left:100px;top:850px;width:150px;height:200px;color:{PESSEGO}"></div>
<div class="a P" style="left:290px;top:875px;width:700px;font-size:46px;font-weight:700;line-height:1.22">Aquelas bobagens que a gente repetia tanto que não saíam mais da cabeça.</div>''',True)
# 8 jantou: balões (modelo próprio)
def bal(t,side,bg,c,top,fs=44,w=None):
    pos='left:90px' if side=='e' else 'right:90px'
    tail=f'<div class="a" style="{"left:-10px" if side=="e" else "right:-10px"};bottom:0;width:34px;height:34px;background:{bg};clip-path:polygon({"100% 0,100% 100%,0 100%" if side=="e" else "0 0,100% 100%,0 100%"})"></div>'
    return f'<div class="a R" style="{pos};top:{top}px;{"width:"+str(w)+"px;" if w else ""}background:{bg};color:{c};-webkit-text-stroke:1px {c};border-radius:40px;padding:22px 40px 28px;font-size:{fs}px;line-height:1.12;z-index:6">{tail}{t}</div>'
P[8]=pg('creme',f'''
{foto('n017','50% 35%',290,110,500,500,250)}
<div class="a P c" style="left:0;right:0;top:660px;font-size:34px">Hoje eles dizem...</div>
{bal('Jantou.','d',VINHO,CREME,730,76)}
<div class="a P c" style="left:0;right:0;top:900px">{ep('Mas na sua época era...',AMEIXA)}</div>
{bal('“Deu uma resposta na lata e deixou todo mundo calado.”','e',ROSE,CREME,1000,52,820)}''')
# 9 dix: foto em moldura de selo
P[9]=pg('rosa',f'''
<div class="a" style="left:110px;top:120px;width:560px;height:660px;transform:rotate(-4deg);z-index:4;filter:drop-shadow(0 14px 26px rgba(66,30,40,.22))">{selo(560,660,'#F8F5EC',18)}
<div class="a" style="left:38px;top:38px;right:38px;bottom:38px;overflow:hidden"><img src="{im('n055')}" style="width:100%;height:100%;object-fit:cover;object-position:50% 30%;filter:saturate(.9)"></div></div>
<div class="a P" style="left:720px;top:300px;font-size:34px">Hoje eles<br>chamam de...</div>
<div class="a Rb" style="left:712px;top:420px;font-size:200px">dix</div>
<div class="a" style="left:110px;top:870px;width:880px">{ep('Mas na sua época era...',AMEIXA)}<div class="R" style="font-size:60px;margin-top:10px">“Aquele cantinho reservado para os amigos mais chegados.”</div></div>''')
# 10 não tanko: texto com contorno (modelo próprio)
OUT=f"text-shadow:0 0 0 {VINHO},"+",".join(f"{x}px {y}px 0 {VINHO}" for x,y in [(-6,0),(6,0),(0,-6),(0,6),(-4,-4),(4,4),(-4,4),(4,-4),(0,8),(-5,6),(5,6)])
P[10]=pg('rose',f'''
<div class="a P c" style="left:0;right:0;top:120px;font-size:34px;color:{VINHO}">Hoje eles dizem...</div>
<div class="a R c" style="left:0;right:0;top:175px;font-size:150px;letter-spacing:.01em;color:{CREME};-webkit-text-stroke:0;{OUT}">não tanko</div>
{foto('n019','50% 40%',190,400,700,520,34,'',1.12)}
<div class="a c" style="left:0;right:0;top:960px">{ep('Mas na sua época era...',VINHO)}</div>
<div class="a R c" style="left:0;right:0;top:1040px;font-size:76px;color:{CREME};-webkit-text-stroke:0;{OUT.replace('6px','4px').replace('-6px','-4px').replace('8px','5px')}">“Essa eu não aguento!”</div>''')
# 11 encerramento
itens=[('Os amigos no centro','Pertencer ao grupo passa a pesar muito.'),
('Medo de ser diferente','Receio de parecer estranho ou ficar de fora.'),
('Senso de justiça','O que é justo ou injusto vira assunto sério.'),
('Mais privacidade','Querem espaço e confiança no que contam.'),
('Identidade e paixões','Primeiros amores e descobertas sobre quem são.')]
li=''.join(f'''<div style="display:flex;gap:34px;align-items:flex-start;padding:26px 0;border-top:2px solid {PESSEGO}">
<div class="R" style="font-size:60px;color:{ROSE};width:90px;line-height:1">0{n+1}</div>
<div><div class="P" style="font-size:36px;font-weight:700;color:{VINHO}">{a}</div><div class="P" style="font-size:30px;color:{VINHO};opacity:.85;margin-top:4px">{b}</div></div></div>''' for n,(a,b) in enumerate(itens))
P[11]=pg('creme',f'''
<div class="a" style="left:90px;top:110px;width:900px"><div class="Rb" style="font-size:84px;line-height:1">O que é esperado<br>na adolescência?</div></div>
<div class="a" style="left:90px;top:330px;width:900px">{li}</div>
<div class="a P" style="left:90px;top:1190px;width:900px;font-size:20px;color:{AMEIXA};opacity:.8">Fonte: Lempp T. et al. A avaliação clínica de crianças, adolescentes e suas famílias. Tratado de Saúde Mental da Infância e Adolescência da IACAPAP, cap. A.5, 2020.</div>''')
P[12]=pg('creme',f'''
<div class="a c" style="left:0;right:0;top:130px"><div class="Rb" style="font-size:92px">Mudaram as palavras.</div><div style="margin-top:14px">{ep('Nem tanto os sentimentos.',AMEIXA,60)}</div></div>
{foto('n113','50% 35%',240,420,600,360,30)}
<div class="a P c" style="left:120px;right:120px;top:830px;font-size:33px;line-height:1.4;color:{VINHO}">Você não precisa falar como seu adolescente.<br><b>Basta ter curiosidade pelo universo dele.</b></div>
<div class="a" style="left:140px;top:975px;width:800px;height:160px;filter:drop-shadow(0 10px 20px rgba(66,30,40,.15))">{selo(800,160,VINHO)}
<div class="a R c" style="left:40px;right:40px;top:0;bottom:0;display:flex;align-items:center;justify-content:center;font-size:38px;line-height:1.1;color:{CREME};-webkit-text-stroke:1px {CREME}"><div>De quantas gírias você<br><span class="C" style="color:{PESSEGO};-webkit-text-stroke:1px {PESSEGO};font-size:1.15em">precisou de tradução?</span></div></div></div>
<div class="a c" style="left:0;right:0;top:1180px">{ep('com carinho, Querida Psiquiatria',AMEIXA,44)}</div>''')
for k,v in P.items(): open(S+'g2/s%02d.html'%k,'w').write(v)
