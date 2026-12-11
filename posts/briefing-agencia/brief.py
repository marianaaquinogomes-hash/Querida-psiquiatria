S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
o=open(S+'ov3.py').read(); exec(o[:o.index('\nO={}')])
import re
fonts=re.findall(r'@font-face\{[^}]*\}',CSS)
F=''.join(fonts)
N_=S+'natal/out/'
def sec(n,t,body): return f'<div class="sec"><div class="n">{n}</div><div><h2>{t}</h2>{body}</div></div>'
rows=[('“O boletim chegou.”','“Meu filho tirou 5. E agora?”'),
('“O Natal que os adultos esperam…”','“Dá um beijo na tia!”: a frase que pode estragar a ceia do seu filho.'),
('“A criança tira férias da escola.”','“Férias: a criança ganha tempo livre, e o caos chega junto.”'),
('“Antes, seu filho contava tudo.” (boa!)','Mesma capa, terminando com: “Qual foi a última coisa que seu filho te contou sem você perguntar?”')]
tab=''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a,b in rows)
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>{F}
@page{{size:A4;margin:0}}
body{{margin:0;font-family:P;color:{VINHO};font-size:11.5pt;line-height:1.5}}
.pg{{width:210mm;min-height:297mm;box-sizing:border-box;padding:18mm 18mm 16mm;background:{CREME};page-break-after:always;position:relative}}
.pg.r{{background:#F7D9D4}}
.top{{font-size:8pt;letter-spacing:.2em;margin-bottom:10mm}}
h1{{font-family:R;font-size:34pt;line-height:1;margin:0 0 4mm;-webkit-text-stroke:.6px currentColor}}
.cr{{font-family:C;color:{ROSE};font-size:26pt;margin:0 0 8mm}}
h2{{font-family:R;font-size:15pt;margin:0 0 1.5mm;-webkit-text-stroke:.3px currentColor}}
.sec{{display:flex;gap:6mm;margin-bottom:6mm}}
.n{{font-family:R;font-size:26pt;color:{AMEIXA};min-width:12mm;text-align:right;line-height:1}}
p{{margin:0 0 2mm}} .s{{color:#7a5560;font-size:10pt}}
table{{width:100%;border-collapse:collapse;margin-top:4mm}} td,th{{padding:3mm;border-bottom:1px solid #e3cfcf;vertical-align:top;text-align:left}}
th{{font-family:R;font-size:12pt}} td:first-child{{color:#8b7078;width:42%}}
.box{{background:#fff;border-radius:6mm;padding:6mm 7mm;margin-top:5mm}}
.ck li{{margin-bottom:2mm}}
.imgs{{display:flex;gap:4mm;margin-top:4mm}} .imgs img{{width:56mm;border-radius:3mm;box-shadow:0 2mm 4mm rgba(40,15,22,.15)}}
.foot{{position:absolute;bottom:12mm;left:18mm;right:18mm;display:flex;align-items:center;gap:3mm;font-family:R;font-size:12pt}}
.foot img{{height:9mm}}
</style></head><body>
<div class="pg"><div class="top">DRA. MARIANA AQUINO | <b>PSIQUIATRIA INFANTIL</b> · @queridapsiquiatria</div>
<h1>Briefing de conteúdo</h1><div class="cr">o que eu espero dos posts</div>
<p>Os posts atuais estão organizados, na paleta certa e com temas oportunos. O que falta é <b>personalidade</b>: hoje eles poderiam ser de qualquer perfil de saúde infantil. Os pontos abaixo explicam o que muda.</p><br>
{sec(1,'A capa precisa abrir uma pergunta','<p>Capas que só anunciam o tema (“O boletim chegou.”) não fazem ninguém arrastar. A capa deve criar curiosidade, incômodo ou identificação.</p><p class="s">Ex.: “Ela ganhou um apelido antes de ganhar um nome.” · “Receita amarela: o mistério se aprofunda.”</p>')}
{sec(2,'Contar uma história, não listar dicas','<p>Cada carrossel precisa de começo, virada e fechamento. A pessoa arrasta para saber o que vem depois. Listas de itens soltos (“horário para dormir”, “tempo para brincar”) ficam para o final, como consequência da história.</p>')}
{sec(3,'O olhar da especialista','<p>Todo post precisa de pelo menos um ponto que só quem atende crianças diria. Frases corretas, mas óbvias (“o desempenho escolar merece atenção”), não geram salvamento nem compartilhamento.</p><p class="s">Ex.: “Todo janeiro, no consultório, eu escuto: ‘Ele estragou o Natal.’ Quase nunca foi ele. Foi o excesso.”</p>')}
{sec(4,'A minha voz','<p>Primeira pessoa, linguagem de conversa e humor quando o tema permitir. Evitar o tom de cartilha (“vale conversar”, “pode ajudar”, “é uma oportunidade”).</p>')}
<div class="foot"><img src="file://{S}simbolo.png"> Querida Psiquiatria</div></div>
<div class="pg r"><div class="top">BRIEFING DE CONTEÚDO · 2/3</div>
{sec(5,'Imagens próprias','<p>Prioridade: minhas fotos, memes, a ovelhinha Canela, prints reais. Banco de imagens só em último caso: crianças sorrindo para a câmera parecem anúncio.</p><p><b>Nunca texto por cima de rosto.</b> Nada de foto transparente atrás do texto.</p>')}
{sec(6,'Uma ideia por slide','<p>Letra grande, legível no celular. Um recurso visual por slide: se tem pílulas, não tem foto de fundo; se tem foto, o texto respira. Evitar repetir o mesmo recurso (pílulas) em todos os slides.</p>')}
{sec(7,'Fechar com conversa','<p>Último slide com uma pergunta fácil e pessoal para comentar, e o símbolo do logo. Nunca arco-íris.</p><p class="s">Ex.: “Qual frase de Natal você ouvia quando criança e prometeu nunca repetir?”</p>')}
{sec(8,'Legenda que complementa','<p>Não repetir os slides. Não começar com aspas. 90 a 150 palavras, 2 a 4 hashtags. Terminar com uma pergunta, não só com emoji. Em temas delicados, incluir a linha do CVV (188) / SAMU (192).</p>')}
<div class="box"><h2>Regras fixas</h2><ul class="ck">
<li>Fontes: Roca Two (títulos), Poppins (texto), Cretina (detalhes). Números nunca em letra cursiva.</li>
<li>Paleta: ameixa #9B506E · sálvia #D1DCCC · creme #F0EBE7 · pêssego #F4C3BE · rosé #B36978 · vinho #421E28. Preferir fundos rosados e claros.</li>
<li>Assinatura: Dra. Mariana Aquino | Psiquiatria Infantil.</li>
<li>Sem nomes de medicamentos. Sem citar atendimento presencial ou localização.</li></ul></div>
<div class="foot"><img src="file://{S}simbolo.png"> Querida Psiquiatria</div></div>
<div class="pg"><div class="top">BRIEFING DE CONTEÚDO · 3/3</div>
<h1>Na prática</h1><div class="cr">os mesmos temas, com outra capa</div>
<table><tr><th>Como está</th><th>Como poderia ser</th></tr>{tab}</table>
<h2 style="margin-top:9mm">Exemplo: o post de Natal refeito</h2>
<p class="s">Capa com gancho → a noite vista pela criança (com humor) → as frases dos parentes → a virada (“birra ou sobrecarga?”) → o olhar do consultório → combinados práticos → pergunta para comentar.</p>
<div class="imgs"><img src="file://{N_}s01.png"><img src="file://{N_}s03.png"><img src="file://{N_}s05.png"></div>
<div class="foot"><img src="file://{S}simbolo.png"> Querida Psiquiatria</div></div>
</body></html>'''
open(S+'brief/briefing.html','w').write(html)
