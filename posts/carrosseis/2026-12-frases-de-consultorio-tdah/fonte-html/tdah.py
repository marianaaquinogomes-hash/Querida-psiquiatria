import json
S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
src=open(S+'gen2.py').read(); exec(src[:src.index('P={}')])
NOV=json.load(open(S+'nov.json'))
LOGO='file://'+S+'logo.png'
F5='file://'+S+'capas/9793ee0b.jpg'; F6='file://'+S+'capas/54de3f55.jpg'
AMEIXA,SALVIA,CREME,PESSEGO,ROSE,VINHO='#9B506E','#D1DCCC','#F0EBE7','#F4C3BE','#B36978','#421E28'
def sp(css,c,s): return f'<svg class="a" viewBox="0 0 100 100" style="{css};width:{s}px;height:{s}px;z-index:9"><path d="M50 0 C54 38 62 46 100 50 C62 54 54 62 50 100 C46 62 38 54 0 50 C38 46 46 38 50 0Z" fill="{c}"/></svg>'
heart='<svg viewBox="0 0 24 24" style="width:34px;height:34px"><path d="M12 21s-7-4.5-9.5-9A5.2 5.2 0 0 1 12 6a5.2 5.2 0 0 1 9.5 6c-2.5 4.5-9.5 9-9.5 9z" fill="none" stroke="#555" stroke-width="1.8"/></svg>'
HDR=f'<div class="a P" style="left:60px;top:46px;font-size:21px;letter-spacing:.1em;color:{VINHO};z-index:12;line-height:1.3"><span style="opacity:.85">DRA. MARIANA AQUINO</span><br><b>PSIQUIATRIA INFANTIL</b></div>'
def card(txt,top,rot=-2,fs=36):
    return f'''<div class="a" style="left:70px;right:70px;top:{top}px;z-index:10;background:#fff;border-radius:30px;padding:26px 30px 24px;box-shadow:0 14px 34px rgba(66,30,40,.22);transform:rotate({rot}deg);display:flex;gap:22px;align-items:flex-start">
<div style="flex:none;width:72px;height:72px;border-radius:50%;background:radial-gradient(circle at 35% 35%,{PESSEGO},{ROSE});filter:blur(1.5px)"></div>
<div style="flex:1"><div style="width:190px;height:16px;border-radius:8px;background:#d9d4d6;filter:blur(2px);margin:4px 0 12px"></div>
<div class="P" style="font-size:{fs}px;line-height:1.22;color:#262626;letter-spacing:-.01em">{txt}</div>
<div class="P" style="font-size:22px;color:#8e8e8e;font-weight:700;margin-top:8px">Responder</div></div>
<div style="flex:none;margin-top:30px">{heart}</div></div>'''
def page2(body): 
    h=page('creme',body)
    return h.replace('<div class="rod" style="color:#4a1c2e">Dra Mariana Aquino | <b>Psiquiatria Infantil</b></div>','')
def frase(n,img,pos,fr,tit,resp,fonte):
    return page2(f'''
<div class="ph" style="left:0;right:0;top:0;height:660px">{('<img src="file://'+NOV[img]+'" style="filter:blur(18px) saturate(.8);transform:scale(1.2)"><img src="file://'+NOV[img]+'" style="position:absolute;inset:0 0 70px 0;width:100%;height:590px;object-fit:contain;filter:saturate(.85) sepia(.1)">') if pos=='fit' else '<img src="file://'+NOV[img]+'" style="object-position:'+pos+';filter:saturate(.85) sepia(.1)">'}</div>
<div class="a" style="left:0;right:0;top:0;height:660px;background:{PESSEGO};mix-blend-mode:soft-light;opacity:.6"></div>
<div class="a" style="left:0;right:0;top:0;height:200px;background:linear-gradient(180deg,rgba(240,235,231,.85),rgba(240,235,231,0))"></div>
{HDR}

{card(fr,600,-1.5 if n%2 else 1.5)}
<div class="a" style="left:80px;right:80px;top:{850 if len(fr)<48 else 885}px">
 <div class="R" style="font-size:54px;line-height:1.08;color:{VINHO};-webkit-text-stroke:1px {VINHO}">{tit}</div>
 <svg viewBox="0 0 300 14" style="width:240px;height:14px;margin:12px 0 14px"><path d="M4 9 C 70 3, 150 12, 296 5" fill="none" stroke="{SALVIA}" stroke-width="8" stroke-linecap="round"/></svg>
 <div class="P" style="font-size:30px;line-height:1.38;color:#3f3536;letter-spacing:-.01em">{resp}</div>
 <div class="P" style="font-size:19px;line-height:1.3;color:#8a7478;margin-top:14px;font-style:italic">Fonte: {fonte}</div>
</div>
{sp('right:60px;top:150px',PESSEGO,58)}{sp('right:130px;top:200px',SALVIA,30)}
<div class="a" style="left:0;right:0;bottom:30px;display:flex;justify-content:center"><img src="{LOGO}" style="width:150px"></div>''')
D=[
 ('n003','50% 42%','Mas no videogame ele fica horas concentrado!','O videogame é o professor mais divertido do mundo.','Jogo e tela dão recompensa rápida e o tempo todo. No TDAH, o difícil é sustentar a atenção no que é monótono e demora a recompensar: lição, leitura, banho. <b>Prestar atenção na tela não exclui TDAH.</b>','Faraone et al., Nat Rev Dis Primers, 2015.'),
 ('n008','50% 40%','No consultório ele ficou um anjo. Então não é nada, né?','Comigo eles sempre se comportam. É um talento meu.','O consultório é calmo, novo e tem um adulto só pra criança. Muita criança consegue segurar ali. Por isso o diagnóstico junta o que pais, cuidadores e escola veem no dia a dia, <b>em mais de um ambiente.</b>','Wolraich et al. (AAP), Pediatrics, 2019.'),
 ('n080','50% 30%','TDAH não é doença da moda? No meu tempo não tinha isso.','Tinha. Só usava outro nome.','Já era descrito em 1798 e chegou a se chamar “disfunção cerebral mínima”. Hoje atinge cerca de 5 a 6% das crianças e adolescentes: mais ou menos 1 aluno por turma. <b>Não aumentou de repente, a gente só aprendeu a reconhecer.</b>','Lange et al., 2010; Faraone et al. (consenso da World Federation of ADHD), 2021.'),
 ('nMM','50% 15%','Ele é desligado igualzinho ao pai. Normal, né?','Às vezes o diagnóstico chega pro filho e a ficha cai pro pai.','Quando o Maurício Meirelles contou ao pai que tinha TDAH, o pai achou que era um carro, tipo Jeep, e perguntou se ele estava chateado porque os outros tinham HB20. A gente ri, mas a cena diz muito: muitos pais cresceram sem nunca ouvir falar de TDAH. Como ele é muito herdável (cerca de 74% vem dos genes), o "desligado igualzinho ao pai" pode ser o mesmo jeito de funcionar passando de geração. <b>Não é culpa de ninguém.</b> E quando um adulto da casa se reconhece, ajuda muito a criança.','Faraone e Larsson, Molecular Psychiatry, 2019.'),
 ('n034','50% 45%','Mas ela é tão organizada! Menina com TDAH?','Às vezes a organização é o disfarce.','Nas meninas, costuma predominar a desatenção quieta, sem bagunça. Muitas criam estratégias para compensar, como uma adolescente que usava 25 alarmes no celular pra lembrar de banho, comida e mochila. <b>Por isso o diagnóstico chega mais tarde.</b>','Young et al., BMC Psychiatry, 2020.'),
 ('n025','50% 50%','Ele é o mais novinho da turma e o mais agitado.','Às vezes é TDAH. Às vezes é só ser o caçula da sala.','Num estudo com mais de 400 mil crianças, as mais novas da turma tiveram 34% mais diagnóstico de TDAH que as mais velhas. <b>A comparação certa é com o esperado para a idade dele, não da turma.</b>','Layton et al., New England Journal of Medicine, 2018.'),
 ('n029','50% 50%','Doutora, pede logo um exame pra confirmar.','Se existisse, eu pedia junto com o hemograma.','O diagnóstico é clínico: sintomas por 6 meses ou mais, desde antes dos 12 anos, em dois ou mais ambientes e com prejuízo. Ressonância, eletro e teste neuropsicológico não confirmam nem descartam. <b>Exames entram pra investigar sono, visão, audição, tireoide e anemia.</b>','DSM-5-TR (APA), 2022; Wolraich et al. (AAP), 2019.'),
 ('n102','50% 35%','Entrou no banho, começou a brincar e esqueceu de lavar o cabelo.','Não é descaso. É a memória de trabalho.','No TDAH, o cérebro amadurece em média cerca de 3 anos mais tarde nas áreas que planejam e seguram o “próximo passo”. Ajuda muito: tarefas curtas, uma etapa de cada vez, rotina previsível e lista visual. <b>Distração não é desrespeito.</b>','Shaw et al., PNAS, 2007.'),
]
P={}
for i,d in enumerate(D,1): P[i+1]=frase(i,*d)
P[5]=P[5].replace('height:660px','height:560px').replace('top:600px;z-index:10','top:500px;z-index:10').replace('right:80px;top:850px','right:80px;top:745px').replace('font-size:30px;line-height:1.38','font-size:26px;line-height:1.4')
# capa
P[1]=page2(f'''
<div class="a" style="right:70px;top:640px;width:470px;height:620px;border-radius:235px 235px 26px 26px;background:{PESSEGO};transform:translate(16px,16px)"></div><div class="ph" style="right:70px;top:640px;width:470px;height:620px;border-radius:235px 235px 26px 26px"><img src="{F5}" style="object-position:50% 18%"></div>

{HDR}
{card('Não é TDAH, ele joga videogame por 3 horas seguidas!',150,-2,50)}
<div class="a" style="left:80px;right:60px;top:480px">
 <div class="C" style="font-size:70px;color:{AMEIXA};-webkit-text-stroke:1.2px {AMEIXA}">frases de consultório</div>
 <svg viewBox="0 0 300 14" style="width:260px;height:14px;margin:4px 0 10px"><path d="M4 9 C 70 3, 150 12, 296 5" fill="none" stroke="{ROSE}" stroke-width="7" stroke-linecap="round"/></svg>
 <div class="P" style="font-size:34px;line-height:1.3;color:{VINHO};width:440px;margin-top:20px;text-shadow:0 0 16px rgba(255,255,255,.9)"><b>As que eu mais escuto sobre TDAH,</b> e o que a ciência responde.</div></div>
{sp('right:80px;top:470px',PESSEGO,70)}{sp('right:170px;top:540px',SALVIA,36)}
<div class="a P" style="left:80px;bottom:200px;font-size:26px;background:{VINHO};color:{PESSEGO};border-radius:30px;padding:6px 26px 10px;transform:rotate(-3deg)">arrasta pro lado →</div>
<div class="a" style="left:0;right:0;bottom:30px;display:flex;justify-content:center"><img src="{LOGO}" style="width:170px"></div>''')
# 10 final
P[10]=page2(f'''
{HDR}
<div class="a" style="left:80px;right:80px;top:140px">
 <div class="C" style="font-size:66px;color:{AMEIXA};-webkit-text-stroke:1.1px {AMEIXA}">confessa…</div>
 <div class="R" style="font-size:74px;line-height:1.04;color:{VINHO};-webkit-text-stroke:1.4px {VINHO};margin-top:6px">Qual dessas frases já morou aí na sua casa?</div>
 <svg viewBox="0 0 300 14" style="width:260px;height:14px;margin-top:16px"><path d="M4 9 C 70 3, 150 12, 296 5" fill="none" stroke="{SALVIA}" stroke-width="8" stroke-linecap="round"/></svg></div>
<div class="a" style="left:80px;top:470px;width:470px;height:705px;border-radius:30px;background:{PESSEGO};transform:translate(18px,18px) rotate(1.5deg)"></div>
<div class="ph" style="left:80px;top:470px;width:470px;height:705px;border-radius:30px;border:8px solid #fff;box-shadow:0 10px 30px rgba(66,30,40,.15)"><img src="file://{S}capas/sofa.jpg" style="object-fit:contain;background:#f6f3ef;filter:saturate(.95) sepia(.06) brightness(1.05)"></div>
<div class="a" style="left:610px;right:60px;top:560px">
 <div class="P" style="font-size:29px;line-height:1.4;color:#3f3536"><b>Conta aqui nos comentários!</b><br><span style="font-style:italic">(sem julgamento, eu também já ouvi todas)</span></div>
 <div class="P" style="font-size:28px;line-height:1.4;color:#3f3536;margin-top:26px">Se alguma delas pesa no dia a dia do seu filho, <b>vale uma avaliação com calma.</b></div>
 <div class="pil" style="font-size:24px;padding:8px 22px 12px;margin-top:28px;display:inline-block;white-space:nowrap">O link para agendar está na bio</div>
 <div class="C" style="font-size:48px;color:{AMEIXA};-webkit-text-stroke:.8px {AMEIXA};margin-top:34px;line-height:1.05">com carinho,<br>Dra. Mariana</div>
 <img src="{LOGO}" style="width:220px;margin-top:22px;display:block"></div>
{sp('right:90px;top:430px',PESSEGO,60)}{sp('right:170px;top:480px',SALVIA,30)}''')
for k,v in P.items(): open(S+'td/s%02d.html'%k,'w').write(v)
