S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
d=open(S+'dix.py').read(); exec(d[:d.index('pens=')])
def b(t,quem):
    ad=quem=='a'; bg=ROSE if ad else VINHO
    rad='38px 38px 38px 8px' if ad else '38px 38px 8px 38px'
    return f'<div style="display:flex;justify-content:{"flex-start" if ad else "flex-end"}"><div class="P" style="max-width:760px;background:{bg};color:{CREME};border-radius:{rad};padding:20px 32px 22px;font-size:34px;line-height:1.3;box-shadow:0 8px 18px rgba(66,30,40,.12)">{t}</div></div>'
def nome(t,quem): return f'<div class="P" style="font-size:24px;letter-spacing:.08em;text-transform:uppercase;color:{AMEIXA};text-align:{"left" if quem=="a" else "right"};margin:8px 10px -6px">{t}</div>'
pens=f'''<div style="display:flex;justify-content:flex-end;position:relative;margin-top:6px"><div style="max-width:720px;background:#F8F5EC;border:3px dashed {ROSE};border-radius:60px;padding:16px 38px 22px">
<div class="P" style="font-size:31px;line-height:1.32;font-style:italic;color:{VINHO}"><span class="C" style="font-size:42px;color:{ROSE};-webkit-text-stroke:.8px {ROSE};font-style:normal">pensando...</span><br>FOMO?! Isso é alguma coisa com que eu deveria me preocupar?</div></div></div>'''
chat=''.join([nome('Adolescente','a'),b('Mãe, posso ir na festa no sábado?','a'),
 nome('Mãe','p'),b('Mas você nem gosta muito desse pessoal...','p'),
 b('Eu sei. Vou mais por <b>FOMO</b> mesmo.','a'), pens])
html=pg('creme',f'''
<div class="a" style="left:90px;right:90px;top:230px;bottom:270px;display:flex;flex-direction:column;justify-content:space-between">
<div class="P c" style="font-size:22px;letter-spacing:.08em;margin-top:-50px">DRA. MARIANA AQUINO&nbsp;·&nbsp;PSIQUIATRIA INFANTIL</div>
<div class="Rb" style="font-size:82px;line-height:1.02">Você entenderia<br><span class="C" style="color:{ROSE};-webkit-text-stroke:1px {ROSE};font-size:1.05em">essa conversa?</span></div>
<div style="display:flex;flex-direction:column;gap:16px">{chat}</div>
<div class="c">{pill('Clique aqui e descubra<br><span class="C" style="font-size:54px;color:'+PESSEGO+';-webkit-text-stroke:1px '+PESSEGO+'">o que significa</span> FOMO',VINHO,CREME,48,extra='padding:26px 56px 30px')}</div>
<div class="c">
<div class="R" style="font-size:40px;color:{VINHO};-webkit-text-stroke:1px {VINHO}">Querida Psiquiatria<img src="file://{S}simbolo.png" style="height:58px;vertical-align:-6px;margin-left:14px"></div>
<div class="P" style="margin-top:14px;font-size:28px;color:{AMEIXA}">Amanhã tem a <b>parte 3</b> do tradutor de gírias!</div></div>
</div>''').replace('DRA. MARIANA AQUINO&nbsp;&nbsp;|&nbsp;&nbsp;PSIQUIATRIA INFANTIL','')
html=html.replace('</style>','#post{height:1920px!important}</style>',1)
open(S+'fomo/story.html','w').write(html)
