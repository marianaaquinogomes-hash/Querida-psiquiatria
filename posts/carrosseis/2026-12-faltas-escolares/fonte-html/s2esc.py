exec(open('/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/story.py').read().split("body=f'''")[0])
def cwm(t,fs,c=None): return cw(t,fs,c).replace('style="','style="margin-left:26px;',1)
def msg(t,l,top,w,sent=False,fs=36,label=None,rot=0):
    bg=PESSEGO if sent else '#FFFFFF'; rad='38px 38px 8px 38px' if sent else '38px 38px 38px 8px'
    lab=f'<div class="P" style="font-size:22px;font-weight:600;color:{ROSE};margin-bottom:6px;letter-spacing:.03em">{label}</div>' if label else ''
    return f'<div class="a P" style="left:{l}px;top:{top}px;width:{w}px;box-sizing:border-box;background:{bg};color:{VINHO};border-radius:{rad};padding:24px 32px 26px;font-size:{fs}px;line-height:1.3;box-shadow:0 14px 30px rgba(40,15,22,.12);transform:rotate({rot}deg);z-index:9">{lab}{t}</div>'
def shot(f,l,t,w,rot=0,z=9):
    return f'<div class="a" style="left:{l}px;top:{t}px;width:{w}px;background:#fff;padding:12px;border-radius:28px;transform:rotate({rot}deg);box-shadow:0 20px 40px rgba(40,15,22,.2);z-index:{z}"><img src="{I}{f}" style="width:100%;display:block;border-radius:18px"></div>'
def card(n,tt,t,l,top,w=430,h=260):
    return f'<div class="a" style="left:{l}px;top:{top}px;width:{w}px;height:{h}px;box-sizing:border-box;background:#fff;border-radius:34px;padding:26px 30px;box-shadow:0 12px 26px rgba(40,15,22,.08);z-index:8"><div class="Rb" style="font-size:58px;color:{ROSE};-webkit-text-stroke:2px {ROSE};line-height:1">{n}</div><div class="P" style="font-size:30px;line-height:1.22;margin-top:10px"><b>{tt}</b> {t}</div></div>'
Q={}
Q[1]=pg('rosa2',f'''{msg('Tenho uma notícia boa: <b>ela passou de ano!</b> 💗',140,230,800,False,46,'MENSAGEM DE UMA MÃE',-2)}
{T('Mensagens assim me fazem lembrar de quantas crianças chegam ao fim do ano depois de muitas faltas na escola.',90,610,900,38,None,'left',8)}
{ads('Quando a criança<br>falta muito à escola',0,800,1080,96)}
<div class="a C" style="left:0;width:1080px;text-align:center;font-size:64px;color:{AMEIXA};-webkit-text-stroke:.8px {AMEIXA};z-index:9;top:1090px">o que isso pode estar dizendo?</div>
{tag('arrasta pro lado',400,1200)}''','top')
Q[2]=pg('creme',f'''{reptext('não é preguiça · não é manha · não é preguiça · não é manha ·',60,1190,960,3,26,.14)}
<div class="a Rb" style="left:0;top:220px;width:1080px;text-align:center;font-size:86px;line-height:1.04;z-index:8">Faltar muito<br>costuma ser um{cwm('sinal,',108)}</div>
<div class="a Rb" style="left:0;top:440px;width:1080px;text-align:center;font-size:64px;line-height:1.04;z-index:8;opacity:.85">não preguiça.</div>
{duo('canela-quarto-fone.png',240,560,600,380,'50% 12%',ROSE,.18,36)}
{box('Muitas vezes, a criança não consegue dizer com palavras o que está sentindo. E o corpo, o sono ou o comportamento acabam falando por ela.',120,975,840,PESSEGO,VINHO,32,36,'26px 40px')}''')
Q[3]=pg('rosa2',f'''<div class="a P" style="left:0;top:180px;width:1080px;text-align:center;font-size:40px;z-index:9">O que pode estar</div>
<div class="a Rb" style="left:0;top:235px;width:1080px;text-align:center;font-size:90px;z-index:8">por {cw('trás',110)}</div>
{pillrow(['sono desregulado','ansiedade','dificuldade de aprendizagem','conflitos ou bullying na escola','tristeza persistente','dores frequentes','<b style="background:#F4C3BE;border-radius:28px;padding:6px 22px 9px;margin:-6px -22px -9px">anemia</b>'],430,38,'#FFFFFF',VINHO,True,90,900)}
{box('<b>Nem tudo é emocional.</b> A anemia, por exemplo, pode deixar a criança cansada, sem disposição e com dificuldade de concentração. Por isso, a avaliação começa pelo corpo também. [REVISAR]'.replace(' [REVISAR]',''),110,870,860,AMEIXA,CREME,32,36,'28px 40px')}
{T('Geralmente, não é um motivo só.',90,1180,900,36,None,'center',8,'font-weight:600')}''')
Q[4]=pg('salvia',f'''<div class="a" style="left:0;top:290px;width:1080px;display:flex;justify-content:center;z-index:9"><div style="position:relative;transform:rotate(-2deg)">
<div style="position:absolute;left:14px;top:14px;right:-14px;bottom:-14px;border:4px solid {VINHO};border-radius:999px"></div>
<div class="Rb" style="position:relative;background:{PESSEGO};border-radius:999px;padding:26px 64px 34px;font-size:64px;color:{VINHO};-webkit-text-stroke:2px {VINHO};white-space:nowrap">Sinais para<span style="margin-left:22px"></span>{cw('observar',80,AMEIXA)}</div>
<div class="C" style="position:absolute;left:-46px;top:-30px;font-size:60px;color:{ROSE}">✦</div><div class="C" style="position:absolute;right:-50px;bottom:-40px;font-size:46px;color:{AMEIXA}">✦</div>
</div></div>
{card('1','Dor de barriga ou de cabeça','na manhã de aula, que melhora no fim de semana.',90,560)}
{card('2','Sono bagunçado:','demora para dormir, acorda cansada.',560,560)}
{card('3','Evita falar da escola','ou muda de assunto.',90,850)}
{card('4','Notas caindo','ou dificuldade para acompanhar.',560,850)}''')
Q[5]=pg('vinho',f'''{T('Antes de cobrar presença, vale',120,300,840,40,CREME,'center')}
{H('entender a ausência.',90,370,900,100,PESSEGO,'center')}
{joined(['Conversar<br>com a escola','Levar ao<br>pediatra','Buscar avaliação<br>se persistir'],50,700,980,30,170,AMEIXA,CREME)}
{T('Família, escola e saúde <b>do mesmo lado</b>, olhando para a mesma criança.',140,960,800,38,CREME,'center')}''')
Q[6]=pg('creme',f'''<div class="a Rb" style="left:90px;top:190px;width:900px;font-size:82px;z-index:8">O que a família<br>pode {cwm('fazer:',100)}</div>
{card('1','Pergunte sem julgar:','“O que está difícil na escola?”',90,470,430,250)}
{card('2','Proteja o sono','e a rotina da manhã.',560,470,430,250)}
{card('3','Evite que faltar','vire o caminho mais fácil. Combine passos pequenos.',90,750,430,250)}
{card('4','Comemore','cada dia que deu certo, não só o boletim.',560,750,430,250)}
{T('Cuidado e firmeza podem andar <b>juntos</b>.',90,1060,900,40,None,'center')}''')
Q[7]=pg('rosa',f'''{ghost('conquista',30,280)}
<div class="a Rb" style="left:0;top:250px;width:1080px;text-align:center;font-size:84px;line-height:1.05;z-index:8">Uma recuperação<br>também é{cwm('avanço.',104)}</div>
{shot('print-resposta.png',170,500,740,1.5)}
{T('Para uma criança ou adolescente que faltou muito, terminar o ano já é uma vitória. O próximo passo é ela acreditar que consegue.',130,1010,820,36,None,'center')}''')
Q[8]=pg('creme',f'''<div class="a Rb" style="left:0;top:260px;width:1080px;text-align:center;font-size:84px;line-height:1.05;z-index:8">Conhece alguém<br>vivendo um ano<br>escolar {cw('difícil?',104)}</div>
{sticker('canela-escola-mochila.png',370,620,340,400,'50% 45%',-4)}
{T('<b>Salve</b> este post e <b>compartilhe</b> com quem precisa ouvir que um ano difícil não define uma criança.',120,1080,840,34,None,'center')}
<div class="a" style="left:0;top:1190px;width:1080px;display:flex;justify-content:center;z-index:12"><img src="file://{S}simbolo.png" style="height:70px"></div>''')
POST={'faltas-escolares':Q}
