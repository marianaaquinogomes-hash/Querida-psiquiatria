S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
o=open(S+'ov3.py').read(); exec(o[:o.index('\nO={}')])
N=7
def bub(t,l,top,side='L',bg=None,fc=None,fs=34):
    bg=bg or '#fff'; fc=fc or VINHO
    r='34px 34px 34px 8px' if side=='L' else '34px 34px 8px 34px'
    pos=f'left:{l}px' if side=='L' else f'right:{l}px'
    return f'<div class="a P" style="{pos};top:{top}px;max-width:760px;background:{bg};color:{fc};font-size:{fs}px;font-weight:600;padding:22px 34px;border-radius:{r};box-shadow:0 10px 24px rgba(40,15,22,.12);z-index:5">{t}</div>'
def num(n,t,top,c=AMEIXA,dark=False):
    return f'''<div class="a Rb" style="left:90px;top:{top}px;width:130px;font-size:92px;color:{c};-webkit-text-stroke:2.5px {c};text-align:right">{n}</div>
<div class="a P" style="left:250px;top:{top+18}px;width:740px;font-size:38px;line-height:1.3">{t}</div>'''
P={}
P[1]=page(1,'ameixa',f'''{bub('“Dá um beijo na tia!”',90,180,'L',CREME,VINHO,48)}
{tit('A frase que pode estragar a ceia do seu filho.',340,90,900)}
{cr('e não é falta de educação.',660,PESSEGO,66,90,460)}
<div class="a" style="left:570px;top:620px;width:420px;height:600px;border-radius:210px 210px 28px 28px;overflow:hidden;border:10px solid #fff;box-shadow:0 18px 36px rgba(0,0,0,.25);z-index:3"><img src="{I}dra3.jpg" style="width:100%;height:100%;object-fit:cover;object-position:50% 30%"></div>
<div class="a P" style="left:90px;top:1232px;font-size:30px;font-weight:600">arraste para o lado →</div>''')
P[2]=page(2,'rosa2',f'''{lab('A NOITE DE NATAL, VISTA DE 1 METRO DE ALTURA',170,AMEIXA)}
{num('23','pessoas falando ao mesmo tempo.',260)}
{num('4','horas depois do horário de dormir.',440)}
{num('1','roupa nova que pinica.',620)}
{num('0','lugares para se esconder.',800)}
<div class="a" style="left:90px;top:1000px;width:900px;height:4px;border-radius:4px;background:{SALVIA}"></div>
{cr('e ainda esperam que ela sorria na foto.',1050,ROSE,66,90,900)}''')
P[3]=page(3,'creme',f'''{tit('E aí começa:',170,90,900)}
{bub('Nossa, como cresceu! Lembra de mim?',90,330)}
{bub('Dá um abraço no vovô!',90,470,'R',AMEIXA,CREME)}
{bub('Para de chorar, hoje é Natal!',90,610)}
{bub('Só mais uma foto!',90,750,'R',AMEIXA,CREME)}
{bub('Não vai dormir agora, né?',90,890)}
{cr('tudo com amor. tudo ao mesmo tempo.',1070,ROSE,66,0,1080,'center')}''')
P[4]=page(4,'vinho',f'''{tit('O que parece birra, muitas vezes é sobrecarga.',230,100,900)}
{txt('O choro às 23h. O “não” para o abraço. O esconderijo embaixo da mesa.',660,44,900)}
{cr('é o corpo dela avisando que chegou no limite.',930,PESSEGO,80,90,900)}''')
P[5]=page(5,'rosa',f'''{txt('Todo janeiro, no consultório, eu escuto alguma versão de:',190,40,900)}
<div class="a Rb" style="left:88px;top:330px;width:900px;font-size:100px;color:{AMEIXA};-webkit-text-stroke:2.5px {AMEIXA}">“Ele estragou o Natal.”</div>
<div class="a" style="left:90px;top:620px;width:900px;height:4px;border-radius:4px;background:{SALVIA}"></div>
{txt('E, quando a gente conversa com calma, quase nunca foi ele.',680,40,900)}
{cr('foi o excesso.',880,ROSE,110)}''')
P[6]=page(6,'creme',f'''{tit('4 combinados que salvam a ceia:',170,82,900)}
{num('1','Conte antes como vai ser a noite: quem vai, onde, até que horas.',380)}
{num('2','Combine um sinal secreto para “preciso de uma pausa”.',560)}
{num('3','Troque o beijo obrigatório por um tchau ou um “toca aqui”.',740)}
{num('4','Separe um cantinho calmo para quando ficar demais.',920)}
{cr('respeitar também é celebrar.',1120,ROSE,62,0,1080,'center')}''')
P[7]=page(7,'vinho',f'''<div class="a" style="left:610px;top:160px;width:380px;height:620px;border-radius:190px 190px 28px 28px;overflow:hidden;border:10px solid #fff;box-shadow:0 18px 36px rgba(0,0,0,.25);z-index:3"><img src="{I}mariana2.png" style="width:100%;height:100%;object-fit:cover;object-position:50% 25%"></div>
{tit('E você?',190,96,480)}
{txt('Qual frase de Natal você ouvia quando criança e prometeu nunca repetir?',350,40,470)}
{cr('conta nos comentários',870,PESSEGO,76,90,900)}
{txt('Salve este post e mande para quem vai estar na sua ceia.',1000,34,900)}
{logo(90,1130)}''')
for k,v in P.items(): open(S+'natal/out/s%02d.html'%k,'w').write(v)
