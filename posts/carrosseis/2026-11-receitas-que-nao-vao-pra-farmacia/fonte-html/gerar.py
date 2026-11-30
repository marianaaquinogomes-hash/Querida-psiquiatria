S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
src=open(S+'gen2.py').read(); exec(src[:src.index('P={}')])
FOTO='file:///root/.claude/uploads/dd765379-9e4a-53e2-ba7e-a1a50ea79544/ccf19ef4-image.png'
cur=lambda t,c='#9B506E':f'<span class="C" style="color:{c};-webkit-text-stroke:1.5px {c}">{t}</span>'
R=[
("Rotina","O dia ganha ritmo","Acordar, comer, brincar, banho, dormir. Para a criança, isso é um mapa. Sabendo o que vem depois, sobra energia para brincar e aprender.","3 âncoras fixas no dia: refeição, banho e hora de dormir.",""),
("Previsibilidade","Avisar antes da mudança","Viagem, consulta, troca de escola. A surpresa costuma pesar mais que a mudança. Avise antes, conte o que vai acontecer e o que continua igual.","Antes da mudança, uma conversa. Depois, um colo.",""),
("Espera sem tela","Mochila de brinquedo, livro de papel","Fila, restaurante, viagem de carro. Deixe à mão massinha, giz, carrinho, livro. Para o adolescente, um livro ou um jogo de cartas.","Mochila pronta perto da porta. Saiu de casa, ela vai junto.",""),
("Limites","Firmeza e carinho na mesma frase","“Eu sei que você queria ficar mais. E agora é hora de ir.” Limite com motivo, voz calma e os adultos da casa combinando antes.","Limite com motivo, voz calma e os adultos no mesmo time.","Gritar e humilhar não melhoram o comportamento a longo prazo (AAP, 2018)."),
("Vitamina D","Sol com cuidado, suplemento com orientação","Não existe tempo de sol “seguro” para produzir vitamina D. Brinque ao ar livre fora do pico, com proteção. A vitamina D vem com orientação do pediatra.","Sol antes das 10h ou depois das 15h, com proteção. Dose de vitamina D só com o pediatra.","SBP, 2024 · Endocrine Society, 2024."),
("Participação","Combinar em vez de só mandar","“Preciso da sua ajuda!” Pôr a mesa, regar a planta, cozinhar um prato. Participar ensina responsabilidade e pertencimento.","Uma tarefa por dia, com nome de ajuda, não de castigo.",""),
("Tempo junto","Um programa em família, sem telas","Parque, piquenique na sala, jogo de tabuleiro, cozinhar juntos. Não precisa ser caro. Precisa ser junto, com atenção inteira.","Um programa por semana na agenda. Vale como compromisso.","Relações seguras e afetuosas são uma “necessidade biológica” (AAP, 2021)."),
("Sem comparação","Cada criança é única","“Seu irmão já lia nessa idade.” O que a criança escuta é “do jeito que eu sou, não basta”. Compare ela com ela mesma.","No lugar do “olha o fulano”, um “olha você”.",""),
("Telas","Um combinado para a casa toda","Onde e quando não entra tela, para todo mundo. Inclusive os adultos. Criança aprende mais pelo que vê do que pelo que ouve.","Um combinado escrito, na geladeira, assinado por todos.","Pais distraídos pela tecnologia previram um pouco mais de desatenção nos filhos. Efeito pequeno (Deneault, 2024)."),
("Leitura","Antes de dormir, no papel","O livro de papel convida o colo, o dedo na figura, a pergunta no meio da página. E avisa ao corpo que o dia está acabando.","Luz baixa, livro de papel, colo.","A AAP prioriza livros impressos na leitura em família (AAP, 2024)."),
("Movimento","Adolescente também precisa suar","Melhora o humor, o sono e a autoestima. E aproxima: time, treino, amigos. O melhor esporte é o que ele quer repetir.","Duas vezes por semana na agenda. E um “eu vou com você” quando der.","Mais atividade física se associou a menos depressão e ansiedade em jovens. Estudo observacional (Wang, 2025)."),
("À mesa","Celular longe do jantar","É ali que aparece o “sabe o que aconteceu hoje?”. Mas só se alguém estiver ouvindo. Celular de todo mundo fora da mesa.","Prato na mesa, celular na caixinha.","Refeições em família se associaram a melhor funcionamento familiar. Observacional (Robson, 2020)."),
("Emoções","Nomear o próprio sentimento","“Eu fiquei com raiva, vou respirar um pouco.” Quando o adulto dá nome ao que sente, a criança aprende que sentir não é perigoso.","Um sentimento seu, com nome, por dia.","Ensinar os pais a lidar com emoções reduziu dificuldades nas crianças (Zahl-Olsen, 2023)."),
("Ritual da noite","Uma história por noite","Lida, inventada, repetida. A mesma história de novo acalma e dá segurança. O que importa é o ritual: mesmo cantinho, mesma voz.","Uma história por noite. Uso contínuo.","Ler junto desde o nascimento fortalece o vínculo e a linguagem (AAP, 2024)."),
("Memórias","Contar de quando você era criança","“Na sua idade, eu tinha medo do escuro.” Descobrir que o adulto também teve medo aproxima e mostra que dá para atravessar.","Uma lembrança da sua infância por semana. Ela vai pedir mais.",""),
]
cores=['rosa','creme','vinho']
P={}
P[1]=page('rosa',f'''
<div class="a" style="left:120px;right:120px;top:170px;height:900px;background:#FBF6EE;transform:rotate(-2deg);box-shadow:0 18px 40px rgba(74,28,46,.18);border-top:18px solid #9B506E"></div>
<div class="a" style="left:160px;right:160px;top:230px;transform:rotate(-2deg)">
 <div class="P" style="font-size:24px;letter-spacing:.12em;color:#9B506E;font-weight:700">RECEITUÁRIO · DRA. MARIANA AQUINO</div>
 <div style="height:2px;background:#4a1c2e;opacity:.3;margin:18px 0 40px"></div>
 <div class="R" style="font-size:104px;line-height:1.02">Receitas<br>que não vão<br>para a</div>
 <div class="C" style="font-size:132px;color:#9B506E;-webkit-text-stroke:2px #9B506E;margin-top:4px">farmácia</div>
 <div class="P" style="font-size:38px;margin-top:40px;line-height:1.3">15 receitas de rotina<br>para a família toda.</div></div>
<div class="a P" style="right:130px;top:1110px;font-size:30px;background:#4a1c2e;color:#FCC8BF;border-radius:30px;padding:6px 26px 10px;transform:rotate(-3deg)">arrasta pro lado →</div>''')
for i,(tag,tit,txt,rx,ev) in enumerate(R):
    bg=cores[i%3]; paper='#F4C3BE' if bg=='creme' else '#FBF6EE'; rot=[-1.5,1.2,-1][i%3]; rodc='#F7EFEA' if bg=='vinho' else '#4a1c2e'
    evh=f'<div class="a c P" style="left:110px;right:110px;top:1135px;font-size:24px;font-style:italic;line-height:1.35;color:{rodc};opacity:.85">{ev}</div>' if ev else ''
    P[i+2]=page(bg,f'''
<div class="a" style="left:90px;right:90px;top:150px;height:950px;background:{paper};transform:rotate({rot}deg);box-shadow:0 16px 36px rgba(40,10,20,.18)"></div>
<div class="a" style="left:140px;right:140px;top:200px;height:860px;transform:rotate({rot}deg);display:flex;flex-direction:column;color:#4a1c2e">
 <div style="display:flex;justify-content:space-between;align-items:baseline"><div class="P" style="font-size:24px;letter-spacing:.12em;color:#9B506E;font-weight:700">RECEITA Nº <span class="R" style="font-size:30px;-webkit-text-stroke:1px #9B506E">{i+1:02d}</span></div><div class="P" style="font-size:24px;letter-spacing:.08em;color:#9B506E">{tag.upper()}</div></div>
 <div style="height:2px;background:#4a1c2e;opacity:.3;margin:16px 0 34px"></div>
 <div class="R" style="font-size:{86 if len(tit)<26 else 74}px;line-height:1.04">{tit}</div>
 <div class="P" style="font-size:43px;line-height:1.36;margin-top:34px">{txt}</div>
 <div style="margin-top:auto;border-top:3px dashed rgba(74,28,46,.35);padding-top:22px">
  <div class="C" style="font-size:62px;color:#9B506E;-webkit-text-stroke:1.2px #9B506E">Posologia:</div>
  <div class="P" style="font-size:40px;line-height:1.3;font-weight:700;margin-top:6px">{rx}</div></div></div>
{evh}''',rodc)
P[17]=page('vinho',f'''
<div class="a c P" style="left:0;right:0;top:210px;font-size:40px;color:#F7EFEA">E o remédio?</div>
<div class="a c R" style="left:60px;right:60px;top:280px;font-size:96px;line-height:1.05">Quando indicado,<br>ele entra no mesmo<br>{cur("receituário.","#FCC8BF")}</div>
<div class="a" style="left:300px;right:300px;top:660px;height:3px;background:#FCC8BF"></div>
<div class="a c P" style="left:110px;right:110px;top:710px;font-size:42px;line-height:1.38;color:#F7EFEA">É um tratamento sério e legítimo, que pode mudar a vida de uma criança. <b>Não substitui estas receitas. Caminha junto com elas.</b></div>
<div class="a c P" style="left:110px;right:110px;top:1020px;font-size:34px;color:#FCC8BF;font-style:italic">Sempre com avaliação e acompanhamento.</div>''','#F7EFEA')
P[18]=page('creme',f'''
<div class="a" style="left:140px;top:170px;width:330px;height:430px;border-radius:165px 165px 24px 24px;background:#F4C3BE;transform:translate(18px,18px)"></div>
<div class="ph" style="left:140px;top:170px;width:330px;height:430px;border-radius:165px 165px 24px 24px"><img src="{FOTO}" style="object-position:50% 15%"></div>
<div class="a" style="left:510px;right:70px;top:230px"><div class="R" style="font-size:74px;line-height:1.05">Cada família<br>precisa de uma<br>{cur("combinação.")}</div></div>
<div class="a c P" style="left:110px;right:110px;top:700px;font-size:40px;line-height:1.38">Não dá para seguir as 15 de uma vez. Escolha uma, comece pequeno e veja o que muda aí na sua casa.</div>
<div class="a" style="left:120px;right:120px;top:930px;display:flex;flex-direction:column;align-items:center;gap:10px">
<div class="pil" style="font-size:36px">Salve para lembrar</div><div class="pil" style="font-size:36px">Envie para quem precisa ler</div></div>
<div class="a c P" style="left:60px;right:60px;top:1130px;font-size:32px">Se quiser conversar, <b>agende pelo link da bio.</b></div>''')
for k,v in P.items(): open(S+'rx/s%02d.html'%k,'w').write(v)
