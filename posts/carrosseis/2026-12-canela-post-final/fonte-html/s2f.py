exec(open('/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/s2.py').read())
import math
def sheep(x,y,s=1,body='#FFFFFF',head=VINHO,tilt=0):
    cs=[(0,0,34),(-30,6,28),(30,6,28),(-14,-20,26),(16,-20,26),(-24,22,22),(4,24,26),(28,20,20)]
    b=''.join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{body}"/>' for cx,cy,r in cs)
    legs=f'<rect x="-30" y="34" width="11" height="34" rx="5" fill="{head}"/><rect x="12" y="34" width="11" height="34" rx="5" fill="{head}"/>'
    return f'<g transform="translate({x},{y}) rotate({tilt}) scale({s})" filter="url(#sh)">{legs}{b}<circle cx="52" cy="-6" r="26" fill="{head}"/><circle cx="60" cy="-10" r="6" fill="#fff"/></g>'
def rebanho(top):
    row=''.join(sheep(x,90) for x in (130,345,560,900))
    return f'''<svg class="a" style="left:0;top:{top}px;z-index:6" width="1080" height="420" viewBox="0 0 1080 420">
<defs><filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="6" stdDeviation="6" flood-color="#421E28" flood-opacity=".12"/></filter></defs>
{row}<line x1="70" y1="180" x2="1010" y2="180" stroke="{SALV}" stroke-width="5" stroke-linecap="round"/>
{sheep(760,280,1.05,'#A9774F','#5A3226',-6)}
<text x="760" y="395" text-anchor="middle" font-family="C" font-size="44" fill="{ROSE}">ela</text></svg>'''
def ads(t,l,top,w,fs,al='left'):
    sh=','.join(f'{9*math.cos(a*math.pi/12):.1f}px {9*math.sin(a*math.pi/12):.1f}px 0 {VINHO}' for a in range(24))
    return f'<div class="a Rb" style="left:{l}px;top:{top}px;width:{w}px;text-align:{al};font-size:{fs}px;line-height:1;color:{CREME};-webkit-text-stroke:0;text-shadow:{sh},0 16px 0 {VINHO},0 20px 0 {PESSEGO};z-index:9">{t}</div>'
def circ(f,l,t,d,pos='50% 50%'):
    return f'<div class="a" style="left:{l}px;top:{t}px;width:{d}px;height:{d}px;border-radius:50%;overflow:hidden;border:14px solid {VINHO};box-shadow:0 0 0 12px {PESSEGO},0 20px 36px rgba(40,15,22,.25);z-index:6"><img src="{I}{f}" style="width:100%;height:100%;object-fit:cover;object-position:{pos}"></div>'
def cwm(t,fs):
    return cw(t,fs).replace('style="','style="margin-left:18px;',1)
P={}
P[2]=pg('rosa2',f'''{T('Lembra dela?',0,200,1080,40,None,'center')}
<div class="a Rb" style="left:60px;top:260px;width:960px;text-align:center;font-size:76px;line-height:1.05;z-index:8">A ovelhinha que não cabia no {cwm('padrão.',92)}</div>
{rebanho(480)}
{T('E o rebanho logo arrumou um <b>apelido</b>.',90,990,900,44,None,'center')}''')
P[4]=pg('rosa2',f'''{T('Quando um bebê chega em casa,',0,190,1080,40,None,'center')}
<div class="a Rb" style="left:60px;top:250px;width:960px;text-align:center;font-size:80px;z-index:8">a família ouve de {cwm('tudo.',104)}</div>
{duo('sofa.png',110,400,860,460,'50% 8%')}
{joined(['“Ela precisa de chupeta.”','“Se der colo, vai viciar.”','“Seu leite é fraco.”'],120,800,840,28,140)}
{T('E foi aprendendo o jeitinho dela, <b>no tempo dela</b>.',150,1010,780,40,None,'center')}''')
P[5]=pg('rosa',f'''{T('Por isso, o nome dela não podia vir de uma pessoa só.',140,190,800,38,None,'center')}
<div class="a Rb" style="left:60px;top:300px;width:960px;text-align:center;font-size:80px;z-index:8">Ele veio do {cwm('rebanho.',100)}</div>
{duo('porta.png',110,440,860,420,'50% 12%')}
{joined(['Votos.','Comentários.','Marcações.'],150,800,780,32,120)}
{T('Obrigada por <b>cada um deles</b>.',150,1000,780,42,None,'center')}''')
P[6]=pg('rosa2',f'''{duo('canela-fralda.png',0,0,1080,1350,'50% 50%',ROSE,.18)}
{box('Vocês escolheram,<br>e o nome dela é',140,130,800,'rgba(247,217,212,.93)',VINHO,60,40,'26px 40px','center',9,'font-family:R;-webkit-text-stroke:2px currentColor;line-height:1.05')}
{circ('dra9-rosto.png',40,1000,240,'50% 35%')}
{ads('Canela.',330,960,720,190,'center')}
<div class="a" style="left:430px;top:1195px;background:rgba(247,217,212,.93);border-radius:40px;padding:10px 26px 12px;z-index:9">{logo2(0,0).replace('class="a"','style="position:relative"',1)}</div>''','top')
EX=[('Nem branca como o rebanho esperava. Nem negra como o apelido dizia. Marrom, cor de canela.','Do <b>jeitinho dela</b>.'),
('Canela é pequena, mas muda o sabor de tudo. Como as crianças que fogem do padrão: mudam o jeito como o rebanho inteiro enxerga o mundo.','Não é defeito. <b>É tempero.</b>'),
('Canela tem cheiro de casa, de bolo no forno, de colo. Um nome aconchegante para uma ovelhinha que só precisava ser acolhida.','Acolher vem <b>antes de entender</b>.'),
('O mesmo rebanho que um dia deu um apelido, dessa vez deu um nome. Canela foi a escolha de vocês.','O rebanho também <b>aprende</b>.'),
('Canela é doce e forte ao mesmo tempo. Como as crianças que sentem tudo mais intenso: muito afeto e muita emoção, juntos.','Intensidade também <b>é afeto</b>.'),
('Canela não precisa de corante para ter cor. Ela já nasce assim. Nenhuma criança precisa se apagar para caber no rebanho.','Caber não é <b>deixar de ser</b>.'),
('Uma pitada de canela perfuma a casa inteira. Às vezes, uma criança diferente é o que faltava para a família mudar o jeito de olhar.','O olhar <b>muda tudo</b>.')]
for i,(b,f) in enumerate(EX):
    P[70+i]=pg('rosa',f'''{T('Por que',150,290,440,40)}
<div class="a Rb" style="left:148px;top:350px;width:470px;font-size:88px;z-index:8">{cw('Canela?',120)}</div>
{duo('bebe.png',640,260,310,360,'50% 40%')}
{box(b,150,680,800,AMEIXA,CREME,34)}
{T(f,150,960,800,40,None,'center')}''')
POST={'canela-post-final':P}
