import json
S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
src=open(S+'gen2.py').read(); exec(src[:src.index('P={}')])
NOV=json.load(open(S+'nov.json'))
f=lambda k:'file://'+NOV[k]
cur=lambda t,c='#9B506E':f'<span class="C" style="color:{c};-webkit-text-stroke:1.4px {c}">{t}</span>'
CSS2='<style>.T{font-family:P;font-size:31px;line-height:1.4;letter-spacing:-.01em}.T p{margin:0 0 16px}.T i{font-style:italic}.li{display:flex;gap:14px}.li:before{content:"";flex:none;width:12px;height:12px;border-radius:50%;background:#9B506E;margin-top:14px}.src{font-family:P;font-size:22px;font-style:italic;opacity:.75}</style>'
def pg(cls,body,cor='#4a1c2e'): return page(cls,CSS2+body,cor)
def ph(k,css,pos='50% 40%',r='26px'): return f'<div class="ph" style="{css};border-radius:{r}"><img src="{f(k)}" style="object-position:{pos}"></div>'
P={}
# 2 Rotina — foto em cima, bloco embaixo
P[2]=pg('creme',f'''
{ph('n083','left:0;right:0;top:0;height:470px','50% 70%','0')}
<div class="a R" style="left:80px;right:80px;top:510px;font-size:62px;line-height:1.05">Rotina: pelo menos a hora de acordar, os banhos, as refeições e a hora de {cur("dormir.")}</div>
<div class="a T" style="left:80px;right:80px;top:730px"><p>O cérebro em desenvolvimento ainda está aprendendo a se organizar. Quando o dia tem um ritmo conhecido, ela não precisa gastar energia tentando adivinhar o que vem depois. Sobra energia pra brincar, aprender e se relacionar.</p><p>A rotina também ensina noções de tempo, de espera e de autocuidado. <b>“Depois do banho vem a história”</b> é uma aula de sequência.</p><p>Não precisa ser rígida. Os mesmos marcos, mais ou menos nos mesmos horários, quase todos os dias.</p></div>''')
# 3 Mochila — título + foto em arco à direita
P[3]=pg('rosa',f'''
<div class="a R" style="left:80px;top:150px;width:520px;font-size:84px;line-height:1">Mochila de<br>{cur("brinquedos")}</div>
<div class="a" style="right:80px;top:120px;width:340px;height:420px;border-radius:170px 170px 24px 24px;background:#9B506E;transform:translate(14px,14px)"></div>
{ph('n041','right:80px;top:120px;width:340px;height:420px','50% 40%','170px 170px 24px 24px')}
<div class="a T" style="left:80px;top:330px;width:520px"><p>Sala de espera, fila, restaurante, viagem de carro. A tela vira solução porque é o que está à mão.</p><p><b>Então coloque outra coisa à mão.</b></p></div>
<div class="a T" style="left:80px;right:80px;top:610px"><p><b>Pros pequenos,</b> uma mochila só pra sair: massinha, giz e bloquinho, carrinho, boneco, livro de figuras, adesivos. <i>(Brinquedos que só aparecem fora de casa viram novidade de novo.)</i></p><p><b>Pros adolescentes:</b> um livro de papel na bolsa. Ou um caderno, um jogo de cartas, uma conversa.</p><p>Esperar sem tela também é treino. De paciência, de criatividade e de convivência.</p></div>''')
# 4 Limites — foto inclinada + falas em balões de destaque
P[4]=pg('creme',f'''
<div class="a c R" style="left:60px;right:60px;top:140px;font-size:84px">Limites com {cur("lógica.")}</div>
{ph('n010','left:330px;width:420px;top:270px;height:330px;transform:rotate(-2deg);box-shadow:0 10px 24px rgba(74,28,46,.2)','50% 35%','20px')}
<div class="a T c" style="left:100px;right:100px;top:640px"><p>Criança é bem mais inteligente do que a gente imagina. Ela entende muito mais quando o limite vem com motivo.</p></div>
<div class="a" style="left:110px;right:110px;top:770px;display:flex;flex-direction:column;gap:12px">
<div class="pil" style="font-size:30px;line-height:1.3;text-align:left;border-radius:26px">“Não pode correr aqui porque o chão está molhado e você pode se machucar.” <span style="opacity:.8">É diferente de “porque eu mandei”.</span></div>
<div class="pil" style="font-size:30px;line-height:1.3;text-align:left;border-radius:26px;background:#FCC8BF;color:#4a1c2e">“Eu sei que você queria ficar mais. E agora é hora de ir embora.”</div></div>
<div class="a T c" style="left:100px;right:100px;top:1060px"><p><b>Firmeza e carinho não brigam.</b> Acolhe o sentimento e mantém o limite.</p></div>''')
# 5 Mesma língua — vinho, foto oval
P[5]=pg('vinho',f'''
<div class="a R" style="left:80px;top:150px;width:560px;font-size:70px;line-height:1.05">Os adultos da casa precisam falar a {cur("mesma língua.","#FCC8BF")}</div>
{ph('n078','right:70px;top:140px;width:330px;height:400px;transform:rotate(4deg)','50% 40%','48% 52% 45% 55%/55% 45% 55% 45%')}
<div class="a T" style="left:80px;right:80px;top:600px;color:#F7EFEA"><p><b>Conversem entre vocês antes, longe da criança.</b> Combinem as regras e sustentem juntos.</p><p>Comece reforçando o comportamento positivo, combinem as regras antes e sejam consistentes.</p><p style="border-left:4px solid #FCC8BF;padding-left:20px">Gritar e humilhar podem assustar na hora, mas não melhoram o comportamento a longo prazo e estão ligados a mais agressividade e problemas emocionais.</p></div>
<div class="a src" style="left:80px;right:80px;top:1150px;color:#FCC8BF">Fonte: AAP, Effective Discipline to Raise Healthy Children, Pediatrics, 2018.</div>''','#F7EFEA')
# 6 Combine funções — fala + tabela por idade
row=lambda a,b:f'<div style="display:grid;grid-template-columns:200px 1fr;gap:20px;padding:12px 0;border-bottom:2px solid rgba(74,28,46,.25)"><div class="R" style="font-size:34px;-webkit-text-stroke:.6px #4a1c2e">{a}</div><div class="T" style="font-size:29px">{b}</div></div>'
P[6]=pg('rosa',f'''
{ph('n089','left:80px;top:130px;width:330px;height:330px','50% 45%','20px')}
<div class="a" style="left:450px;right:70px;top:140px"><div class="R" style="font-size:76px">Combine<br>{cur("funções")}</div><div class="T" style="margin-top:20px;font-style:italic">“Hoje a mamãe vai preparar o almoço. Preciso da sua ajuda!”</div></div>
<div class="a T" style="left:80px;right:80px;top:500px"><p>Criança adora se sentir importante. Quando ela participa, a tarefa deixa de ser ordem e vira parceria. Dá pra começar pequeno, conforme a idade:</p></div>
<div class="a" style="left:80px;right:80px;top:650px">{row("Pequenos","colocar os guardanapos, levar o prato até a pia, regar a planta.")}{row("Maiores","pôr e tirar a mesa, lavar a louça, passar o pano no chão.")}{row("Adolescentes","ajudar a planejar o cardápio, cozinhar um prato.")}</div>
<div class="a T" style="left:80px;right:80px;top:1040px"><p>Participar ensina responsabilidade, autonomia e pertencimento. <b>“Eu faço parte desta casa.”</b></p></div>''')
# 7 Programa — foto faixa + pílulas de ideias
ideias=["Ida ao parque ou à praça","Almoço de domingo à mesa","Piquenique na sala","Jogo de tabuleiro, quebra-cabeça","Cozinhar uma receita nova","Caminhada, bicicleta, praia"]
P[7]=pg('creme',f'''
<div class="a R" style="left:80px;right:80px;top:140px;font-size:76px">Um programa em família {cur("por semana.")}</div>
{ph('n099','left:0;right:0;top:340px;height:330px','50% 50%','0')}
<div class="a T" style="left:80px;right:80px;top:700px"><p>Não precisa ser viagem nem passeio caro. <b>Precisa ser junto.</b> Ideias:</p></div>
<div class="a" style="left:80px;right:80px;top:800px;display:flex;flex-wrap:wrap;gap:10px">{''.join(f'<div class="pil" style="font-size:28px;padding:8px 24px 11px">{x}</div>' for x in ideias)}</div>
<div class="a T" style="left:80px;right:80px;top:1040px"><p>O que importa é a presença. Celulares guardados, atenção inteira. São esses momentos que viram memória e fortalecem o vínculo.</p></div>''')
# 8 Olha você — foto em quadro + bullets
P[8]=pg('rosa',f'''
<div class="a c R" style="left:60px;right:60px;top:140px;font-size:70px;line-height:1.05">No lugar do “olha fulano”,<br>um {cur("“olha você”.")}</div>
{ph('n060','left:300px;right:300px;top:350px;height:360px;border:12px solid #F7EFEA;box-shadow:0 10px 24px rgba(74,28,46,.2)','50% 40%','6px')}
<div class="a T" style="left:110px;right:110px;top:760px"><div class="li"><span>Compare ela com ela mesma. <b>“Lembra quando você não conseguia? Olha agora.”</b></span></div><div class="li" style="margin-top:10px"><span>Elogie o esforço, não só o resultado.</span></div></div>
<div class="a T" style="left:110px;right:110px;top:960px"><p>Cada criança tem seu tempo, seu temperamento e seu jeito de aprender. Comparar com o irmão ou com o colega costuma gerar insegurança, rivalidade e vergonha, e quase nunca muda o comportamento.</p></div>''')
# 9 Telas — bilhete de geladeira
P[9]=pg('creme',f'''
{ph('n107','left:0;top:0;width:470px;height:560px','50% 40%','0 0 40px 0')}
<div class="a R" style="left:510px;right:60px;top:150px;font-size:56px;line-height:1.06">Um combinado sobre telas escrito, na porta da geladeira, {cur("assinado por todos.")}</div>
<div class="a" style="left:90px;right:90px;top:610px;background:#FBF6EE;padding:34px 40px;transform:rotate(-1deg);box-shadow:0 10px 24px rgba(74,28,46,.15);border-top:14px solid #F4C3BE">
<div class="T"><p><b>Sentem juntos e decidam:</b></p><div class="li"><span>Onde não entra tela (mesa, quarto na hora de dormir).</span></div><div class="li"><span>Quando não entra tela (refeições, a hora antes de dormir).</span></div><div class="li"><span>O que fazer no lugar.</span></div></div></div>
<div class="a T" style="left:90px;right:90px;top:1010px"><p>E aí todo mundo segue. <b>Inclusive a gente.</b> Criança aprende muito mais pelo que vê do que pelo que ouve.</p></div>''')
# 10 Atividade física — foto inteira escurecida
P[10]=pg('vinho',f'''
<div class="ph" style="inset:0"><img src="{f('n065')}" style="object-position:50% 30%;filter:brightness(.5) saturate(.8)"></div>
<div class="a R" style="left:80px;right:80px;top:150px;font-size:70px;line-height:1.05;color:#F7EFEA;-webkit-text-stroke:1.5px #F7EFEA">Atividade física duas vezes por semana na agenda, e um {cur("“eu vou com você”","#FCC8BF")} quando der.</div>
<div class="a T" style="left:80px;right:80px;top:640px;color:#F7EFEA"><p>E não é só pra criança pequena: <b>adolescente também precisa suar.</b></p><p>Faz bem pro corpo e pra mente. Melhora o humor, o sono, a autoestima. E aproxima pessoas: time, treino, amigos, conversa no caminho.</p></div>''','#F7EFEA')
# 11 História — foto arco + fonte
P[11]=pg('rosa',f'''
<div class="a" style="left:80px;top:130px;width:400px;height:500px;border-radius:200px 200px 24px 24px;background:#F7EFEA;transform:translate(16px,16px)"></div>
{ph('n077','left:80px;top:130px;width:400px;height:500px','50% 40%','200px 200px 24px 24px')}
<div class="a R" style="left:530px;right:70px;top:200px;font-size:74px;line-height:1.02">Uma história por noite,<br>{cur("diariamente.")}</div>
<div class="a T" style="left:80px;right:80px;top:690px"><p>Não precisa ser longa. Não precisa ser livro novo. Muitas crianças pedem a mesma história de novo, e de novo. <b>A repetição acalma e dá segurança.</b></p><p>Vale história lida, inventada, com personagem que é a própria criança. O que importa é o ritual: o mesmo cantinho, a mesma luz, a mesma voz.</p></div>
<div class="a src" style="left:80px;right:80px;top:1150px">Fonte: AAP, Literacy Promotion: An Essential Component of Primary Care Pediatric Practice, Pediatrics, 2024.</div>''')
for k,v in P.items(): open(S+'tc/s%02d.html'%k,'w').write(v)
