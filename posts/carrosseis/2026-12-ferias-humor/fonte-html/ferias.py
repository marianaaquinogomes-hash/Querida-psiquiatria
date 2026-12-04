import json
S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
src=open(S+'tdah.py').read(); exec(src[:src.index('def frase(')])
NOV=json.load(open(S+'nov.json'))
def img(k,pos,extra=''): return f'<img src="file://{NOV[k]}" style="object-position:{pos};filter:saturate(.88) sepia(.1) brightness(1.04);{extra}">'
TR=f'<svg viewBox="0 0 300 14" style="width:220px;height:14px;margin:10px 0 14px"><path d="M4 9 C 70 3, 150 12, 296 5" fill="none" stroke="{SALVIA}" stroke-width="8" stroke-linecap="round"/></svg>'
def corpo(lab,tit,txt,fonte,fs=28):
    ts=62 if fs>=32 else 54
    return f'''<div class="C" style="font-size:50px;color:{AMEIXA};-webkit-text-stroke:.8px {AMEIXA};line-height:1">{lab}</div>
 <div class="R" style="font-size:{ts}px;line-height:1.06;color:{VINHO};-webkit-text-stroke:1px {VINHO};margin-top:6px">{tit}</div>{TR}
 <div class="P" style="font-size:{fs}px;line-height:1.4;color:#3f3536">{txt}</div>
 {f'<div class="P" style="font-size:19px;color:#8a7478;margin-top:14px;font-style:italic">Fonte: {fonte}</div>' if fonte else ''}'''
LOGO_B=f'<div class="a" style="left:0;right:0;bottom:28px;display:flex;justify-content:center"><img src="{LOGO}" style="width:140px"></div>'
# A: faixa de foto + cartão de comentário
def A(k,pos,bal,lab,tit,txt,fonte,n):
    return page2(f'''
<div class="ph" style="left:0;right:0;top:0;height:580px">{img(k,pos,"filter:blur(20px) saturate(.8);transform:scale(1.2)")}<img src="file://{NOV[k]}" style="position:absolute;inset:0 0 50px 0;width:100%;height:530px;object-fit:contain;filter:saturate(.88) sepia(.1) brightness(1.04)"></div>
<div class="a" style="left:0;right:0;top:0;height:580px;background:{PESSEGO};mix-blend-mode:soft-light;opacity:.55"></div>
<div class="a" style="left:0;right:0;top:0;height:190px;background:linear-gradient(180deg,rgba(240,235,231,.85),rgba(240,235,231,0))"></div>
{HDR}{card(bal,520,-1.5 if n%2 else 1.5,34)}
<div class="a" style="left:80px;right:80px;top:740px">{corpo(lab,tit,txt,fonte,28)}</div>
{sp('right:60px;top:130px',PESSEGO,56)}{sp('right:130px;top:180px',SALVIA,28)}{LOGO_B}''')
# B: balão de fala + foto redonda, fundo rosa
def B(k,pos,bal,lab,tit,txt,fonte,cls='rosa'):
    return page(cls,f'''{HDR}
<div class="a" style="left:60px;width:540px;top:200px;z-index:5"><div style="position:relative;background:#fff;border-radius:40px;padding:34px 40px 38px;box-shadow:0 14px 30px rgba(66,30,40,.15)">
 <div class="P" style="font-size:38px;line-height:1.2;font-weight:700;color:{VINHO}">{bal}</div>
 <svg viewBox="0 0 60 50" style="position:absolute;right:-38px;bottom:34px;width:60px;height:50px"><path d="M0 0 L60 30 L0 46 Z" fill="#fff"/></svg></div></div>
<div class="a" style="right:50px;top:120px;width:420px;height:420px;border-radius:50%;background:{VINHO};transform:translate(12px,12px)"></div>
<div class="ph" style="right:50px;top:120px;width:420px;height:420px;border-radius:50%;border:8px solid #fff">{img(k,pos)}</div>
<div class="a" style="left:80px;right:80px;top:640px">{corpo(lab,tit,txt,fonte,32)}</div>
{sp('left:80px;top:520px',CREME,54)}''').replace('<div class="rod"','<div class="rod" style="display:none"').replace('</div><div class="tex">',f'</div>{LOGO_B}<div class="tex">',1)
P={}
P[1]=page('rosa',f'''{HDR}
<div class="a P" style="left:80px;top:150px;font-size:25px;font-weight:700;background:{SALVIA};color:{VINHO};padding:8px 24px 11px;border-radius:30px;letter-spacing:.04em">rotina e emoções nas férias</div>
<div class="a" style="left:80px;right:80px;top:225px">
 <div class="R" style="font-size:96px;line-height:1;color:{VINHO};-webkit-text-stroke:1.8px {VINHO}">Férias chegaram,</div>
 <div class="C" style="font-size:74px;line-height:1.15;color:{AMEIXA};-webkit-text-stroke:1.1px {AMEIXA};margin-top:6px">e o humor saiu de férias?</div></div>
<div class="a" style="left:250px;top:450px;width:580px;height:650px;border-radius:290px 290px 30px 30px;background:{VINHO};transform:translate(18px,18px)"></div>
<div class="ph" style="left:250px;top:450px;width:580px;height:650px;border-radius:290px 290px 30px 30px;border:9px solid #fff">{img('n090','40% 50%')}</div>
<div class="a P" style="left:110px;right:110px;top:1140px;text-align:center;font-size:29px;line-height:1.35;color:#3f3536">Por que a mudança de rotina mexe com as crianças,<br><b>e 3 dicas rápidas.</b></div>
<div class="a P" style="right:60px;top:1040px;font-size:26px;background:{VINHO};color:{PESSEGO};border-radius:30px;padding:6px 26px 10px;transform:rotate(-3deg);z-index:11">arrasta pro lado →</div>
{sp('left:130px;top:520px',CREME,70)}{sp('right:150px;top:470px',SALVIA,40)}''')
P[2]=A('n018','50% 55%','Era pra ser descanso… por que ele está mais irritado?','o porquê','Saber o que vem a seguir traz segurança.','As férias são tempo de descanso e de convivência. Mesmo assim, algumas crianças e adolescentes ficam mais irritados, ansiosos ou agitados quando a rotina muda de repente. Isso porque a previsibilidade, ou seja, <b>saber o que vem a seguir, ajuda muitas crianças a se sentirem seguras.</b>','Spagnola e Fiese, Infants &amp; Young Children, 2007.',1)
P[3]=B('n001','50% 60%','Então vou ter que montar uma agenda pras férias?','a boa notícia','Não precisa de agenda rígida.','Sem a estrutura da escola, é comum o sono atrasar e as telas ganharem espaço. Mas não é preciso transformar as férias numa agenda: <b>manter alguns pontos fixos ao longo do dia já pode trazer mais tranquilidade para toda a família.</b>','Brazendale et al., Int J Behav Nutr Phys Act, 2017.','creme')
P[4]=A('n033','50% 45%','Mantenha âncoras na rotina','na prática','Dormir, acordar e comer em horários parecidos.','Horários aproximados para dormir, acordar e fazer as refeições ajudam a organizar o dia, mesmo nas férias. Não precisa ser no relógio: o importante é o dia ter um começo, um meio e um fim reconhecíveis. E o sono pesa no humor: <b>dormir menos deixa as emoções mais à flor da pele.</b>','Paruthi et al. (AASM), J Clin Sleep Med, 2016; Gruber et al., Pediatrics, 2012.',2)
P[5]=B('n028','55% 45%','Combine o uso de telas com antecedência','na prática','Acordo feito com calma funciona melhor.','Acordos feitos antes do momento de desligar, com calma, costumam funcionar melhor do que decisões de última hora. Vale combinar quanto tempo, em que momentos e onde, e deixar a criança participar. <b>Avisar "faltam 10 minutos" também ajuda na transição.</b>','AAP, Family Media Plan; Council on Communications and Media (AAP), Pediatrics, 2016.','rosa')
P[6]=A('n058','50% 40%','Abra espaço para conversar','na prática','"Como foi o seu dia?" abre muitas portas.','Perguntar como foi o dia e acolher o que a criança sente fortalece o vínculo e ajuda a nomear as emoções: "você ficou frustrado porque a gente teve que ir embora da praia, né?". <b>Acolher o sentimento não é concordar com tudo: o limite continua, com carinho.</b>','Havighurst et al., J Child Psychol Psychiatry, 2010.',3)
P[7]=B('n020','50% 40%','E se a mudança no comportamento não passar?','fica atento','Cada criança reage de um jeito.','Se você notar mudanças de comportamento que preocupam, que duram muito tempo ou que atrapalham o dia a dia, <b>o caminho é conversar com o pediatra ou com um profissional de saúde mental</b> para uma avaliação individual.',None,'creme')
for k,v in P.items(): open(S+'fer/s%02d.html'%k,'w').write(v)

f2=open(S+'tdfinal2.py').read(); exec(f2[:f2.index('\nV={}')])

def bolha(html,l,t,w,rot=0,bg='#fff'):
    return f'<div class="a" style="left:{l}px;top:{t}px;width:{w}px;background:{bg};border-radius:28px;padding:22px 26px;box-shadow:0 12px 30px rgba(66,30,40,.16);transform:rotate({rot}deg)">{html}</div>'
FOTO8='file://'+S+'capas/18248f14.jpg'
P[8]=pg('creme',f'''{HDR}
<div class="a" style="left:80px;right:80px;top:140px"><div class="C" style="font-size:58px;color:{AMEIXA};-webkit-text-stroke:1px {AMEIXA}">me conta</div>
 <div class="R" style="font-size:68px;line-height:1.04;color:{VINHO};-webkit-text-stroke:1.4px {VINHO};margin-top:6px">Como estão as férias aí na sua casa?</div></div>
<div class="a" style="left:80px;top:440px;width:440px;background:#fff;border-radius:26px;box-shadow:0 14px 34px rgba(66,30,40,.16);padding:18px 18px 20px">
 <div style="display:flex;align-items:center;gap:12px;margin-bottom:14px"><div style="width:52px;height:52px;border-radius:50%;background:url(file://{S}perfil.png) 50% 50%/cover;border:2px solid {ROSE}"></div><div class="P" style="font-size:21px;font-weight:700;color:#262626">queridapsiquiatria</div></div>
 <div style="width:404px;height:606px;border-radius:14px;overflow:hidden"><img src="{FOTO8}" style="width:100%;height:100%;object-fit:cover;{FLT}"></div>
 <div style="display:flex;gap:16px;margin-top:14px">{heart}<svg viewBox="0 0 24 24" style="width:34px;height:34px"><path d="M21 11.5a8.4 8.4 0 0 1-12.6 7.3L3 20l1.3-5A8.4 8.4 0 1 1 21 11.5z" fill="none" stroke="#555" stroke-width="1.8"/></svg></div></div>
{bolha('<div class="P" style="font-size:25px;line-height:1.4;color:#3f3536"><b>Conta aqui nos comentários!</b><br><i>(e qual âncora já funciona por aí?)</i></div>',560,470,440,-2)}
{bolha('<div class="P" style="font-size:22px;line-height:1.4;color:#3f3536">Se alguma mudança está pesando no dia a dia do seu filho, <b>vale uma avaliação com calma.</b> Atendo no Largo do Machado, na Barra e online.</div>',580,670,420,1.5,'#fbe6e2')}
<div class="a" style="left:560px;width:450px;top:950px;display:flex;flex-direction:column;align-items:center">{PIL(0)}{ASS(m=22)}{LG(180,16)}</div>
{sp('right:70px;top:420px',PESSEGO,54)}''')
open(S+'fer/s08.html','w').write(P[8])
for k,v in P.items(): open(S+'fer/s%02d.html'%k,'w').write(v)
