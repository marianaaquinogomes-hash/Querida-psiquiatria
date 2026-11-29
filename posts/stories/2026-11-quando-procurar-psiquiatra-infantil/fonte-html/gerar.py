import re
S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
src=open(S+'ads.py').read(); exec(src[:src.index('A={}')])
cards=lambda its,fs=40:"".join(f'<div class="P c" style="border:2.5px solid #4a1c2e;background:rgba(255,255,255,.35);font-size:{fs}px;line-height:1.15;padding:14px 34px 18px;transform:rotate({r}deg) translateX({x}px)">{t}</div>' for t,r,x in zip(its,[-2,2,-1.5,2.5,-2],[-40,40,-20,30,0]))
Q={}
Q[1]=story('rosa',f'''
<div class="a c R" style="left:40px;right:40px;top:400px;font-size:100px;line-height:1.05">Quando procurar<br>um psiquiatra<br>{cur("infantil?")}</div>
<div class="a c P" style="left:100px;right:100px;top:740px;font-size:40px">Toda criança tem dias difíceis.<br>Três perguntas ajudam a separar:</div>
<div class="a" style="left:0;right:0;top:900px;display:flex;flex-direction:column;align-items:center;gap:8px">{cards(["Com que <b>frequência</b> acontece?","Há <b>quanto tempo</b> dura?","Está <b>atrapalhando</b> a vida dela?"],44)}</div>
{toque()}''')
pil=lambda its,fs=38:"".join(f'<div class="pil" style="font-size:{fs}px;padding:12px 34px 16px;line-height:1.2">{t}</div>' for t in its)
Q[2]=story('creme',f'''
<div class="a c R" style="left:40px;right:40px;top:370px;font-size:104px;line-height:1.02">Sinais que<br>merecem um<br>{cur("olhar atento:")}</div>
<div class="a" style="left:70px;right:70px;top:760px;display:flex;flex-direction:column;align-items:center;gap:12px">{pil(["Sofrimento visível: medos intensos,<br>choro frequente, ansiedade constante","Mudança de comportamento<br>que dura semanas","Queda na escola ou recusa de ir","Sono que piorou","Isolamento ou dificuldade<br>com os amigos"],36)}</div>
<div class="a c P" style="left:100px;right:100px;top:1400px;font-size:30px;font-style:italic">Um sinal isolado não é diagnóstico.</div>''')
Q[3]=story('vinho',f'''
<div class="a c P" style="left:80px;right:80px;top:380px;font-size:40px;color:#F7EFEA">Chegou um irmão. Trocou de escola.<br>Os pais se separaram. Houve uma perda.</div>
<div class="a c R" style="left:40px;right:40px;top:560px;font-size:100px;line-height:1.05">Mudanças grandes<br>mexem com<br>{cur("todo mundo.","#FCC8BF")}</div>
<div class="a" style="left:300px;right:300px;top:940px;height:3px;background:#FCC8BF"></div>
<div class="a c P" style="left:110px;right:110px;top:1000px;font-size:40px;color:#F7EFEA;line-height:1.35">Irritação, insegurança, sono pior e até “regredir” um pouco podem ser reações esperadas.</div>
<div class="a c P" style="left:110px;right:110px;top:1260px;font-size:40px;color:#F7EFEA;line-height:1.35"><b>Vale observar se vai passando<br>ou se vai ficando mais intenso.</b></div>''','#F7EFEA')
mito=lambda t:f'<div class="P" style="display:flex;gap:22px;align-items:center;font-size:40px;padding:22px 0;border-bottom:2px solid rgba(74,28,46,.3)"><span class="R" style="font-size:56px;color:#B36978;-webkit-text-stroke:2px #B36978">✕</span><span>{t}</span></div>'
Q[4]=story('rosa',f'''
<div class="a c R" style="left:40px;right:40px;top:370px;font-size:110px;line-height:1">Não é {cur("bem assim:")}</div>
<div class="a" style="left:110px;right:110px;top:600px">{mito("“Vou sair da consulta com<br>um rótulo.”")}{mito("“Toda consulta termina<br>em remédio.”")}{mito("“Procurar ajuda é exagero.”")}</div>
<div class="a c P" style="left:100px;right:100px;top:1170px;font-size:40px">Avaliar é <b>entender</b> o que a criança está vivendo. Às vezes, o caminho é orientação, ajuste de rotina ou terapia.</div>''')
Q[5]=story('creme',f'''
<div class="a c P" style="left:0;right:0;top:330px;font-size:38px">E como é a avaliação?</div>
<div class="a c R" style="left:40px;right:40px;top:390px;font-size:96px;line-height:1.02">Você não precisa<br>chegar com um<br>{cur("diagnóstico.")}</div>
<div class="a c P" style="left:110px;right:110px;top:770px;font-size:36px;line-height:1.35">A gente conversa sobre a história, o desenvolvimento, o sono, a escola e a rotina. Se fizer sentido, a escola e outros profissionais entram na conversa.</div>
<div class="a" style="left:170px;top:1040px;width:240px;height:300px;border-radius:120px 120px 22px 22px;background:#F4C3BE;transform:translate(14px,14px)"></div>
<div class="ph" style="left:170px;top:1040px;width:240px;height:300px;border-radius:120px 120px 22px 22px"><img src="{FOTO}" style="object-position:50% 15%"></div>
<div class="a" style="left:460px;right:60px;top:1060px">
<div class="R" style="font-size:56px;line-height:1.05">Na dúvida,<br>vamos<br>{cur("conversar?")}</div>
<div class="P" style="font-size:30px;margin-top:18px;line-height:1.35">Fale com a minha equipe<br>pelo <b>WhatsApp</b></div></div>''')
for k,v in Q.items():
    cor='#F7EFEA' if k==3 else '#4a1c2e'
    v=re.sub(r'<div class="rod"[^>]*>Dra Mariana Aquino \| <b>Psiquiatria Infantil</b></div>','',v)
    v=re.sub(r'<div class="a P" style="left:50%;transform:translateX\(-50%\);top:1425px([^>]*)>toque para continuar →</div>',r'<div class="a P" style="left:50%;transform:translateX(-50%);top:1560px\1>toque para continuar →</div>',v)
    hdr=f'<div class="a c P" style="left:0;right:0;top:262px;font-size:25px;letter-spacing:.06em;color:{cor};z-index:40"><b>DRA. MARIANA AQUINO</b> · PSIQUIATRIA INFANTIL</div>'
    ftr=f'<div class="a c P" style="left:0;right:0;top:{1680 if k==5 else 1715}px;font-size:24px;line-height:1.45;color:{cor};z-index:40">'+('Médica pediatra · Pós-graduada em Psiquiatria Infantil<br>' if k==5 else '')+'CRM 52-1253247 · RQE 59.816</div>'
    tq=f'<div class="a P" style="left:50%;transform:translateX(-50%);top:1560px;font-size:30px;background:{"#FCC8BF" if k!=3 else "#FCC8BF"};color:#4a1c2e;border-radius:40px;padding:8px 30px 12px;white-space:nowrap">{k}/5 · toque para continuar →</div>'
    v=re.sub(r'<div class="a P" style="left:50%;transform:translateX\(-50%\);top:1560px[^>]*>toque para continuar →</div>','',v)
    v=v.replace('<div class="tex"></div>',(hdr if k==1 else '')+(ftr if k==5 else '')+(tq if k<5 else '')+'<div class="tex"></div>',1)
    open(S+'qp/s%d.html'%k,'w').write(v)
