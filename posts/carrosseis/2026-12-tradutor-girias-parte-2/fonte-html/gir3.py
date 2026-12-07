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
TJ=lambda t,l,top,fs=74: f'<div class="a R" style="left:{l}px;top:{top}px;background:{PESSEGO};padding:6px 22px 14px;font-size:{fs}px;-webkit-text-stroke:1.2px {VINHO};z-index:6">{t}</div>'
def bal(t,side,bg,c,top,fs=44,w=None):
    pos='left:90px' if side=='e' else 'right:90px'
    tail=f'<div class="a" style="{"left:-10px" if side=="e" else "right:-10px"};bottom:0;width:34px;height:34px;background:{bg};clip-path:polygon({"100% 0,100% 100%,0 100%" if side=="e" else "0 0,100% 100%,0 100%"})"></div>'
    return f'<div class="a R" style="{pos};top:{top}px;{"width:"+str(w)+"px;" if w else ""}background:{bg};color:{c};-webkit-text-stroke:1px {c};border-radius:40px;padding:22px 40px 28px;font-size:{fs}px;line-height:1.12;z-index:6">{tail}{t}</div>'
OUT=f"text-shadow:"+",".join(f"{x}px {y}px 0 {VINHO}" for x,y in [(-4,0),(4,0),(0,-4),(0,4),(-3,-3),(3,3),(-3,3),(3,-3),(0,6)])
def lab(t,l,top,c='inherit',fs=32,center=False):
    return f'<div class="a P{" c" if center else ""}" style="{"left:0;right:0" if center else "left:%dpx"%l};top:{top}px;font-size:{fs}px;color:{c}">{t}</div>'
def termo(t,l,top,fs,c='inherit',extra=''):
    return f'<div class="a Rb" style="left:{l}px;top:{top}px;font-size:{fs}px;color:{c};{extra}">{t}</div>'
def trad(t,l,top,w,fs=48,c='inherit'):
    return f'<div class="a R" style="left:{l}px;top:{top}px;width:{w}px;font-size:{fs}px;line-height:1.12;color:{c};-webkit-text-stroke:1px currentColor">“{t}”</div>'
def epa(t,l,top,c,fs=46): return f'<div class="a" style="left:{l}px;top:{top}px">{ep(t,c,fs)}</div>'
def caixa(t,l,top,w,h,fill,c,fs=44):
    return f'''<div class="a" style="left:{l}px;top:{top}px;width:{w}px;height:{h}px;z-index:6;filter:drop-shadow(0 10px 20px rgba(66,30,40,.16))">{selo(w,h,fill)}
<div class="a R c" style="left:50px;right:50px;top:0;bottom:0;display:flex;align-items:center;justify-content:center;font-size:{fs}px;line-height:1.12;color:{c};-webkit-text-stroke:1px {c}"><div>{t}</div></div></div>'''
SEP=lambda top,c=PESSEGO: f'<div class="a" style="left:90px;right:90px;top:{top}px;height:2px;background:{c}"></div>'
P={}
# 1 capa
P[1]=pg('creme',f'''
<div class="a" style="left:90px;top:120px"><div class="Rb" style="font-size:124px">Flopou?<br>Ghosting?<br>Red flag?</div></div>
<div class="a" style="right:90px;top:110px">{pill('Parte 2',PESSEGO,VINHO,34,4)}</div>
<div class="a" style="left:700px;top:300px">{ep('Calma.',AMEIXA,60)}<div class="R" style="font-size:62px;line-height:1;margin-top:6px">Eu ainda<br>traduzo.</div></div>
{foto('n085','50% 40%',90,560,900,580,34,'',1.14)}
<div class="a c" style="left:0;right:0;top:1170px;z-index:7">{pill('Um tradutor das gírias adolescentes para pais.',VINHO,CREME,32)}</div>''')
# 2 old / serviu
P[2]=pg('rosa',f'''
{foto('gag','50% 25%',680,110,310,380,155)}
{lab('Hoje eles dizem...',90,130)}{termo('old',82,175,190)}
{epa('Mas na sua época era...',90,375,AMEIXA)}{trad('Isso é mais que óbvio!',90,450,560,54)}
{SEP(660,AMEIXA)}
{lab('Hoje eles dizem...',90,720)}{termo('serviu',82,765,190)}
{epa('Mas na sua época era...',90,965,AMEIXA)}
<div class="a" style="left:90px;top:1050px">{pill('“Arrasou!”',VINHO,CREME,58,-2)}</div>''')
# 3 hitar / flopar
P[3]=pg('creme',f'''
{foto('n093','50% 35%',390,110,300,300,150)}
{lab('Hoje eles chamam de...',0,450,center=True)}
<div class="a" style="left:539px;top:540px;width:2px;height:600px;background:{PESSEGO}"></div>
{termo('hitar',90,600,130)}
{epa('Mas na sua época era...',90,770,AMEIXA,38)}{trad('Fazer o maior sucesso!',90,850,410,62)}
{termo('flopar',600,600,130)}
{epa('Mas na sua época era...',600,770,AMEIXA,38)}{trad('Dar um belo de um fiasco.',600,850,400,62)}''')
# 4 situationship / ghosting
P[4]=pg('vinho',f'''
{foto('delulu','50% 22%',90,110,900,330)}
{lab('Hoje eles chamam de...',90,480)}{termo('situationship',82,525,108,CREME)}
{epa('Mas na sua época era...',90,650,PESSEGO,42)}{trad('Aquele rolo que ninguém sabia se era namoro ou não.',90,715,900,44,CREME)}
{SEP(860,ROSE)}
{lab('Hoje eles chamam de...',90,895)}{termo('ghosting',82,940,108,CREME)}
{epa('Mas na sua época era...',90,1065,PESSEGO,42)}{trad('Sumir do mapa sem dar satisfação.',90,1130,900,44,CREME)}''',True)
# 5 fomo
P[5]=pg('rosa',f'''
{lab('Hoje eles chamam de...',90,120)}{termo('FOMO',82,165,250)}
{foto('n057','50% 30%',90,450,900,500)}
{epa('Mas na sua época era...',90,985,AMEIXA,48)}
{bal('“Mãe, todo mundo vai! Só eu que não vou?”','d',VINHO,CREME,1060,48,760)}''')
# 6 aesthetic / glow up
P[6]=pg('creme',f'''
{foto('n067','50% 40%',90,110,430,560)}
{lab('Hoje eles<br>chamam de...',570,140)}{termo('aesthetic',562,250,98)}
{epa('Mas na sua época era...',570,370,AMEIXA,40)}{trad('Ter tudo combinando, cheio de estilo.',570,435,420,48)}
{lab('Hoje eles chamam de...',90,730)}{termo('glow up',82,775,140)}
{epa('Mas na sua época era...',90,935,AMEIXA,40)}
{caixa('“Dar aquela repaginada no visual e voltar das férias&nbsp;<span class="C" style="color:'+ROSE+';-webkit-text-stroke:1px '+ROSE+';font-size:1.12em;margin-left:12px">irreconhecível.</span>”',90,1005,900,220,'#F8F5EC',VINHO,46)}''')
# 7 red flag / stalkear
P[7]=pg('rosa',f'''
{foto('tanko','50% 25%',620,110,370,480)}
{lab('Hoje eles chamam de...',90,130)}{termo('red<br>flag',82,175,150)}
{epa('Mas na sua época era...',90,470,AMEIXA,42)}{trad('Abre o olho, hein! Esse aí não parece ser boa peça.',90,540,500,48)}
{SEP(780,AMEIXA)}
{lab('Hoje eles chamam de...',90,830)}{termo('stalkear',82,875,150)}
{epa('Mas na sua época era...',90,1035,AMEIXA,42)}
<div class="a" style="left:90px;top:1110px">{pill('“Fuxicar a vida dos outros.”',VINHO,CREME,46,-2)}</div>''')
# 8 low profile / exposed
P[8]=pg('vinho',f'''
{foto('n045','50% 50%',90,110,400,540)}
{lab('Hoje eles<br>chamam de...',540,140)}{termo('low<br>profile',532,250,116,CREME)}
{epa('Mas na sua época era...',540,480,PESSEGO,40)}{trad('Ser discreto e não gostar de aparecer.',540,545,450,46,CREME)}
{lab('Hoje eles chamam de...',90,720)}{termo('exposed',82,765,150,CREME)}
{epa('Mas na sua época era...',90,945,PESSEGO,42)}
<div style='color:#421E28'>{TJ('Colocar a boca no trombone',90,1020,58)}{TJ('e contar tudo.',190,1110,58)}</div>''',True)
# 9 cringe
P[9]=pg('creme',f'''
{lab('Hoje eles chamam de...',90,120)}
<div class="a Rb" style="left:82px;top:165px;font-size:230px;z-index:2">cringe</div>
{foto('capa','50% 25%',430,420,560,560)}
{epa('Mas na sua época era...',90,1020,AMEIXA,50)}
<div class="a R" style="left:90px;top:1095px;font-size:66px;-webkit-text-stroke:1.2px {VINHO}">“Que mico! Que vergonha alheia!”</div>''')
# 10 crush / shippar
P[10]=pg('rosa',f'''
{foto('n007','50% 35%',700,110,290,290,145)}
{lab('Hoje eles chamam de...',90,130)}{termo('crush',82,175,170)}
{epa('Mas na sua época era...',90,350,AMEIXA,42)}{trad('Aquela paixonite que fazia você escrever o nome da pessoa no final do caderno.',90,420,900,46)}
{foto('dix','40% 30%',90,640,380,500,30)}
{lab('Hoje eles<br>chamam de...',520,660)}{termo('shippar',512,770,118)}
{epa('Mas na sua época era...',520,890,AMEIXA,40)}{trad('Fazer campanha para aqueles dois namorarem.',520,955,470,48)}''')
# 11 IACAPAP
qs=['O que você acha justo e injusto na sua vida?','O que você mais gostaria de mudar na escola, em casa ou no mundo?','Quais são os seus planos para os próximos 10 anos?']
li=''.join(f'''<div style="display:flex;gap:30px;align-items:flex-start;padding:24px 0;border-top:2px solid {PESSEGO}"><div class="R" style="font-size:60px;color:{ROSE};width:80px;line-height:1;-webkit-text-stroke:0">0{i+1}</div><div class="R" style="font-size:44px;line-height:1.12;-webkit-text-stroke:1px {VINHO}">“{q}”</div></div>''' for i,q in enumerate(qs))
P[11]=pg('creme',f'''
<div class="a" style="left:90px;top:110px;width:900px"><div class="Rb" style="font-size:84px;line-height:1">Quer entrar nesse<br>universo?</div><div style="margin-top:12px">{ep('Comece pelas perguntas certas.',AMEIXA,52)}</div></div>
<div class="a P" style="left:90px;top:385px;width:900px;font-size:31px;line-height:1.38">Adolescentes se preocupam muito em ser vistos como diferentes, em ficar de fora e com o que é justo. Perguntas assim abrem conversa:</div>
<div class="a" style="left:90px;top:540px;width:900px">{li}</div>
<div class="ln" style="left:90px;top:1020px;width:60px;height:100px;color:{ROSE}"></div>
<div class="a P" style="left:180px;top:1030px;width:810px;font-size:30px;line-height:1.35"><b>Ouça sem julgar</b> e evite parecer que os adultos estão todos do mesmo lado, contra ele.</div>
<div class="a P" style="left:90px;top:1180px;width:900px;font-size:19px;color:{AMEIXA};opacity:.8">Inspirado em: Lempp T. et al. A avaliação clínica de crianças, adolescentes e suas famílias. Tratado de Saúde Mental da Infância e Adolescência da IACAPAP, cap. A.5, 2020.</div>''')
# 12 encerramento A
P[12]=pg('rosa',f'''
<div class="a" style="left:90px;top:110px;width:900px"><div class="Rb" style="font-size:80px;line-height:1">Você também já foi o adolescente que seus pais <span class="C" style="color:{AMEIXA};-webkit-text-stroke:1px {AMEIXA};font-size:1.05em">não entendiam.</span></div></div>
<div class="a P" style="left:90px;top:400px;width:900px;font-size:33px;line-height:1.4">Também teve suas gírias, suas músicas, suas paixões e aquelas piadas que só os seus amigos entendiam.</div>
{foto('n109','50% 40%',90,560,900,400)}
{epa('Talvez até tenha ouvido seus pais dizerem:',90,995,AMEIXA,48)}
{bal('“Essa geração está perdida!”','d',VINHO,CREME,1075,52)}''')
# 13 encerramento B
arco=f'<svg width="74" height="40" viewBox="0 0 74 40" style="vertical-align:-4px;margin-left:10px"><g fill="none" stroke-width="7" stroke-linecap="round"><path d="M6 38 A31 31 0 0 1 68 38" stroke="{ROSE}"/><path d="M16 38 A21 21 0 0 1 58 38" stroke="{PESSEGO}"/><path d="M26 38 A11 11 0 0 1 48 38" stroke="{SALVIA}"/></g></svg>'
P[13]=pg('creme',f'''
<div class="a c" style="left:80px;right:80px;top:150px"><div class="Rb" style="font-size:86px;line-height:1">Hoje, você está do outro lado da conversa.</div></div>
<div class="a P c" style="left:140px;right:140px;top:400px;font-size:34px;line-height:1.4">E conhecer um pouquinho do universo do seu adolescente também é uma forma de dizer:</div>
{caixa('“Eu me interesso por quem <span class="C" style="color:'+PESSEGO+';-webkit-text-stroke:1px '+PESSEGO+';font-size:1.15em">você está se tornando.</span>”',90,580,900,280,VINHO,CREME,56)}
<div class="a c" style="left:0;right:0;top:950px">{ep('Entre gerações, a gente se entende.',AMEIXA,62)}</div>
<div class="a R c" style="left:0;right:0;top:1120px;font-size:40px;-webkit-text-stroke:1px {VINHO}">Querida Psiquiatria{arco}</div>''')
for k,v in P.items(): open(S+'g3/s%02d.html'%k,'w').write(v)
