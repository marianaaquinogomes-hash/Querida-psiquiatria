exec(open('/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/story.py').read().split("body=f'''")[0])
def cwm(t,fs,c=None): return cw(t,fs,c).replace('style="','style="margin-left:26px;',1)
def card(n,tt,t,l,top,w=430,h=260,bg='#fff'):
    return f'<div class="a" style="left:{l}px;top:{top}px;width:{w}px;height:{h}px;box-sizing:border-box;background:{bg};border-radius:34px;padding:26px 30px;box-shadow:0 12px 26px rgba(40,15,22,.08);z-index:8"><div class="Rb" style="font-size:58px;color:{ROSE};-webkit-text-stroke:2px {ROSE};line-height:1">{n}</div><div class="P" style="font-size:30px;line-height:1.22;margin-top:10px"><b>{tt}</b> {t}</div></div>'
def rev(l,t): return f'<div class="a P" style="left:{l}px;top:{t}px;font-size:20px;font-weight:700;color:#fff;background:#C0392B;padding:4px 12px;border-radius:8px;z-index:30">[REVISAR]</div>'
# caderno + celular (ilustração)
def caderno(l,t,w,h,rot=-4):
    return f'''<div class="a" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px;background:#FFFDF9;border-radius:10px 26px 26px 10px;transform:rotate({rot}deg);box-shadow:0 24px 44px rgba(40,15,22,.18);z-index:4;overflow:hidden;
background-image:linear-gradient(90deg,transparent 88px,{PESSEGO} 88px,{PESSEGO} 92px,transparent 92px),repeating-linear-gradient(180deg,transparent 0 52px,#D1DCCC 52px 55px)">
<div class="C" style="position:absolute;left:120px;top:58px;font-size:48px;color:{AMEIXA};opacity:.75">Redação: meio ambiente</div>
<div class="C" style="position:absolute;left:120px;top:165px;font-size:44px;color:{AMEIXA};opacity:.55">A importância de...</div>
<div style="position:absolute;left:0;top:0;bottom:0;width:40px;background:repeating-linear-gradient(180deg,transparent 0 34px,{VINHO} 34px 46px);opacity:.25"></div></div>'''
def celular(l,t,w,h,rot=7):
    return f'''<div class="a" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px;background:{VINHO};border-radius:58px;padding:16px;box-sizing:border-box;transform:rotate({rot}deg);box-shadow:0 30px 50px rgba(40,15,22,.35);z-index:7">
<div style="width:100%;height:100%;background:{CREME};border-radius:44px;position:relative;overflow:hidden">
<div style="position:absolute;left:50%;top:14px;width:110px;height:28px;margin-left:-55px;background:{VINHO};border-radius:20px"></div>
<div class="P" style="position:absolute;right:22px;top:80px;max-width:240px;background:{PESSEGO};color:{VINHO};font-size:25px;line-height:1.25;padding:14px 20px;border-radius:24px 24px 6px 24px">faz minha redação pra amanhã?</div>
<div class="P" style="position:absolute;left:22px;top:220px;max-width:250px;background:#fff;color:{VINHO};font-size:25px;line-height:1.25;padding:14px 20px;border-radius:24px 24px 24px 6px">Claro! Aqui está o texto completo ✨</div>
<div style="position:absolute;left:22px;top:370px;width:250px;height:14px;background:#E9DCD8;border-radius:8px"></div>
<div style="position:absolute;left:22px;top:396px;width:220px;height:14px;background:#E9DCD8;border-radius:8px"></div>
<div style="position:absolute;left:22px;top:422px;width:240px;height:14px;background:#E9DCD8;border-radius:8px"></div>
</div></div>'''
Q={}
Q[1]=pg('rosa2',f'''<div class="a P" style="left:0;top:130px;width:1080px;text-align:center;font-size:40px;z-index:9">Seu filho usa IA para fazer</div>
{ads('o dever<br>de casa?',0,190,1080,128)}
{caderno(110,560,620,520,-5)}
{celular(560,500,330,600,8)}
<div class="a C" style="left:60px;top:1120px;width:760px;font-size:50px;line-height:1.05;color:{AMEIXA};-webkit-text-stroke:.8px {AMEIXA};z-index:9;transform:rotate(-3deg)">um estudo novo trouxe<br>um alerta (e muitas perguntas)</div>
{tag('arrasta →',830,1210)}''','top')
Q[2]=pg('creme',f'''{rev(820,110)}
<div class="a P" style="left:0;top:190px;width:1080px;text-align:center;font-size:40px;z-index:9">Primeiro, entenda</div>
<div class="a Rb" style="left:0;top:245px;width:1080px;text-align:center;font-size:100px;z-index:8">o{cwm('estudo',120)}</div>
<div class="a" style="left:90px;top:470px;width:900px;display:flex;gap:30px;z-index:9">
<div style="flex:1;background:{AMEIXA};color:{CREME};border-radius:40px;padding:36px 30px;text-align:center"><div class="Rb" style="font-size:120px;-webkit-text-stroke:2px {CREME}">780</div><div class="P" style="font-size:32px;margin-top:10px">adolescentes</div></div>
<div style="flex:1;background:{PESSEGO};color:{VINHO};border-radius:40px;padding:36px 30px;text-align:center"><div class="Rb" style="font-size:120px">16</div><div class="P" style="font-size:32px;margin-top:10px">anos, em média</div></div></div>
{pillrow(['📱 uso de apps de IA medido pelo celular','🧠 testes de raciocínio, memória e vocabulário'],820,32,'#fff',VINHO,True,90,900)}
{T('Fonte: BMC Medicine, dezembro de 2026',90,1150,900,26,ROSE,'center')}''')
Q[3]=pg('salvia',f'''{rev(820,110)}
<div class="a Rb" style="left:90px;top:200px;width:900px;font-size:88px;line-height:1.02;z-index:8">O que eles<br>{cw('encontraram',112)}</div>
<div class="a" style="left:90px;top:470px;width:900px;background:#fff;border-radius:40px;padding:40px 44px;box-sizing:border-box;z-index:8;box-shadow:0 14px 30px rgba(40,15,22,.08)">
<div class="P" style="font-size:26px;font-weight:700;letter-spacing:.08em;color:{ROSE}">APPS “PARA ESTUDAR”</div>
<div class="P" style="font-size:36px;line-height:1.3;margin-top:12px">Mais uso esteve ligado a <b>pontuação mais baixa</b> em raciocínio, vocabulário e memória.</div></div>
<div class="a" style="left:90px;top:810px;width:900px;background:{CREME};border:4px dashed {AMEIXA};border-radius:40px;padding:36px 44px;box-sizing:border-box;z-index:8">
<div class="P" style="font-size:26px;font-weight:700;letter-spacing:.08em;color:{AMEIXA}">IA DE CONVERSA GERAL</div>
<div class="P" style="font-size:36px;line-height:1.3;margin-top:12px">Não mostrou essa diferença.</div></div>
{T('A diferença pode estar <b>no jeito de usar</b>.',90,1120,900,36,None,'center')}''')
Q[4]=pg('vinho',f'''{rev(820,110)}
<div class="a P" style="left:0;top:200px;width:1080px;text-align:center;font-size:40px;color:{CREME};z-index:9">⚠️ importante:</div>
<div class="a Rb" style="left:0;top:260px;width:1080px;text-align:center;font-size:84px;line-height:1.05;color:{CREME};-webkit-text-stroke:2.5px {CREME};z-index:8">o que o estudo<br>{cw('não',104,PESSEGO)} prova</div>
{box('<b>Não mostra causa.</b> Só aponta que as duas coisas aparecem juntas.',110,540,860,CREME,VINHO,34)}
{box('<b>Pode ser o contrário:</b> quem já tem mais dificuldade talvez busque mais esses apps.',110,720,860,PESSEGO,VINHO,34)}
<div class="a C" style="left:0;top:960px;width:1080px;text-align:center;font-size:72px;line-height:1.1;color:{PESSEGO};-webkit-text-stroke:.8px {PESSEGO};z-index:9">é uma pista importante,<br>não uma sentença.</div>''')
Q[5]=pg('creme',f'''{reptext('tentar · errar · insistir · tentar · errar · insistir ·',60,1120,960,4,26,.14)}
<div class="a Rb" style="left:0;top:210px;width:1080px;text-align:center;font-size:84px;line-height:1.04;z-index:8">Por que isso<br>{cw('importa?',108)}</div>
{joined(['tentar','errar','insistir'],120,480,840,40,140,AMEIXA,CREME)}
{T('É assim que o cérebro aprende: no esforço de chegar à resposta.',140,660,800,36,None,'center')}
{box('Quando a IA entrega tudo pronto, o risco é <b>terceirizar o raciocínio</b>, justamente a parte que faz aprender.',110,850,860,PESSEGO,VINHO,36)}''')
Q[6]=pg('rosa',f'''<div class="a P" style="left:0;top:180px;width:1080px;text-align:center;font-size:40px;z-index:9">3 combinados</div>
<div class="a Rb" style="left:0;top:235px;width:1080px;text-align:center;font-size:100px;z-index:8">{cw('práticos',124)}</div>
{card('1','Tentar antes:','primeiro sozinho, com caderno e cabeça. Depois, se precisar, a IA.',90,450,900,190)}
{card('2','IA como professora, não como cola:','pedir explicação e exemplos, não a resposta pronta.',90,670,900,190)}
{card('3','Contar o que aprendeu:','explicar com as próprias palavras mostra se o conteúdo ficou.',90,890,900,190)}''')
Q[7]=pg('salvia',f'''<div class="a Rb" style="left:90px;top:200px;width:900px;font-size:84px;line-height:1.04;z-index:8">Quando vale<br>procurar{cwm('ajuda',108)}</div>
{pillrow(['não consegue começar nenhuma tarefa sem a IA','fica ansioso ou irritado quando não pode usar','queda nas notas, na atenção ou na memória'],470,34,'#fff',VINHO,False,90,900)}
{box('Nesses casos, uma conversa com o pediatra ou com um especialista em saúde mental infantil ajuda a entender o que está por trás.',110,760,860,AMEIXA,CREME,34)}''')
Q[8]=pg('creme',f'''<div class="a Rb" style="left:0;top:200px;width:1080px;text-align:center;font-size:82px;line-height:1.05;z-index:8">A tecnologia<br>não é a {cw('vilã.',104)}</div>
<div class="a C" style="left:0;top:420px;width:1080px;text-align:center;font-size:70px;color:{AMEIXA};-webkit-text-stroke:.8px {AMEIXA};z-index:9">o jeito de usar faz a diferença</div>
{box('💬 Me conta nos comentários: como é o uso de IA aí na sua casa?<br>📌 Salve para lembrar dos combinados.',130,580,820,PESSEGO,VINHO,32)}
<div class="a" style="left:0;top:930px;width:1080px;display:flex;justify-content:center;z-index:12"><img src="file://{S}simbolo.png" style="height:76px"></div>
<div class="a P" style="left:0;top:1040px;width:1080px;text-align:center;font-size:28px;line-height:1.45;color:{VINHO};z-index:9"><b>Dra. Mariana Aquino</b><br>Médica pediatra · Pós-graduada em Psiquiatria Infantil<br>CRM 52-1253247 · RQE 59.816</div>''')
POST={'ia-dever':Q}
