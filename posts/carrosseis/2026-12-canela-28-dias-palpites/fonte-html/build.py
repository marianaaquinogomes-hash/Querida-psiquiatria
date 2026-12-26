S='/tmp/claude-0/s/364436118792/scratchpad/cn/'
VINHO='#421E28';AMEIXA='#9B506E';CREME='#F0EBE7';PESS='#F4C3BE';ROSE='#B36978';SALV='#D1DCCC'
css=open(S+'fonts.css').read()+f'''
body{{margin:0}} .s{{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:Poppins;color:{VINHO}}}
.bg{{position:absolute;inset:0;background-size:cover}}
.a{{position:absolute}} .R{{font-family:'Roca Two'}} .C{{font-family:Cretina;font-weight:normal}}
.foot{{position:absolute;top:42px;left:0;right:0;text-align:center;font-size:19px;letter-spacing:2px;color:{VINHO};opacity:.8}} .foot b{{font-weight:700}}
.stk{{font-family:'Roca Two';color:{PESS};-webkit-text-stroke:14px {VINHO};paint-order:stroke fill;letter-spacing:1px}}
.bub{{background:#fff;border:4px solid {VINHO};border-radius:46px;padding:26px 40px;font-size:40px;line-height:1.22;box-shadow:0 14px 30px rgba(66,30,40,.15)}}
.tl{{position:absolute;bottom:-22px;width:38px;height:38px;background:#fff;border-right:4px solid {VINHO};border-bottom:4px solid {VINHO};transform:rotate(45deg);border-bottom-right-radius:6px}}
.pill{{display:inline-block;border-radius:999px;padding:14px 34px}}
.tex{{position:absolute;inset:0;pointer-events:none;opacity:.06;background:radial-gradient(circle at 1px 1px,#421E28 1px,transparent 1.4px) 0 0/6px 6px;mix-blend-mode:multiply}}
'''
FOOT='<div class="foot">DRA MARIANA AQUINO | <b>PSIQUIATRIA INFANTIL</b></div>'
def pg(n,inner,bg=None,foot=True):
    b=f'<div class="bg" style="background-image:url(f{n}.jpg)"></div>' if bg is None else f'<div class="bg" style="background:{bg}"></div>'
    open(S+f's{n}.html','w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head><body><div class="s">{b}<div class="tex"></div>{FOOT if foot else ""}{inner}</div></body></html>')
# 1 capa
pg(1,f'''<div class="a" style="left:0;right:0;top:110px;text-align:center"><span class="pill R" style="background:{VINHO};color:{CREME};font-size:46px;transform:rotate(-3deg);display:inline-block">28 dias de vida</span></div>
<div class="a stk" style="left:40px;right:40px;top:200px;text-align:center;font-size:96px;line-height:1.02">e a Canela já<br>ouviu tudo isso 🐑</div><div class="a" style="left:34px;top:601px;width:200px;text-align:center;font-size:25px;line-height:1.15;font-weight:700;color:{VINHO}">É a cara<br>do pai!</div><div class="a" style="left:49px;top:808px;width:190px;text-align:center;font-size:25px;line-height:1.15;font-weight:700;color:{VINHO}">Tá magrinha,<br>hein?</div><div class="a" style="left:102px;top:976px;width:170px;text-align:center;font-size:25px;line-height:1.15;font-weight:700;color:{VINHO}">Só um<br>beijinho!</div><div class="a" style="left:708px;top:606px;width:200px;text-align:center;font-size:25px;line-height:1.15;font-weight:700;color:{VINHO}">Dorme quando<br>ela dormir!</div><div class="a" style="left:771px;top:798px;width:200px;text-align:center;font-size:25px;line-height:1.15;font-weight:700;color:{VINHO}">Colo demais<br>vicia!</div>''')
# 2
pg(2,f'''<div class="a bub R" style="left:90px;top:120px;width:620px;font-size:52px;line-height:1.1">"É a cara do pai.<br>Da mãe não tem nada!"<i class="tl" style="left:540px"></i></div>
<div class="a" style="left:110px;top:345px;font-size:34px;line-height:1.3">A mãe, que carregou por <b>nove meses:</b> <span style="font-size:46px">🙂</span></div>''')
# 3
pg(3,f'''<div class="a bub" style="left:120px;right:120px;top:95px;text-align:center;font-size:34px;padding:18px 30px">"Tá magrinha.<br><b>Será que esse leite sustenta?</b>"</div>
<div class="a" style="left:80px;right:80px;top:238px;text-align:center;font-size:30px">Quem responde isso é a</div>
<div class="a R" style="left:0;right:0;top:278px;text-align:center;font-size:66px;line-height:1">balança da consulta,</div>
<div class="a C" style="left:0;right:0;top:348px;text-align:center;font-size:52px;color:{AMEIXA}">não o olhar da visita.</div>''')
# 4
pg(4,f'''<div class="a bub" style="left:400px;top:100px;width:520px;font-size:34px;border-radius:40px">"Deixa eu dar um beijinho,<br><b>eu nem tô gripada.</b>"<i class="tl" style="left:420px"></i></div>
<div class="a" style="left:60px;top:265px;width:560px;background:{AMEIXA};color:{CREME};border-radius:28px;padding:24px 32px;font-size:28px;line-height:1.35;transform:rotate(-1.5deg);box-shadow:0 12px 26px rgba(66,30,40,.2)">Beijo em recém-nascido <b>pode transmitir infecções</b>, mesmo de quem não tem sintomas.</div>''')
# 5
pg(5,f'''<div class="a" style="left:70px;top:105px"><span class="pill R" style="background:#fff;font-size:50px;box-shadow:0 12px 26px rgba(66,30,40,.14);transform:rotate(-2deg);display:inline-block">"Dorme quando o bebê dorme!"</span></div>
<div class="a C" style="left:80px;top:225px;font-size:56px;color:{AMEIXA};line-height:1.1">E a louça, a roupa e o banho?</div>
<div class="a" style="left:80px;top:318px;font-size:36px">Quem quer ajudar&nbsp;<b style="background:#fff;padding:2px 14px;border-radius:10px">pega a louça.</b></div>''')
# 6
pg(6,f'''<div class="a" style="left:0;right:0;top:105px;text-align:center"><span class="pill R" style="background:{AMEIXA};color:{CREME};font-size:44px;transform:rotate(2deg);display:inline-block">Para 2027:</span></div>
<div class="a stk" style="left:30px;right:30px;top:185px;text-align:center;font-size:92px;line-height:1.02">menos palpite,<br>mais marmita.</div>
<div class="a" style="left:0;right:0;top:395px;text-align:center"><span class="pill" style="background:#fff;font-size:28px;font-weight:700;box-shadow:0 10px 22px rgba(66,30,40,.14)">📲 manda para quem vai visitar um bebê</span></div>''')
# 7 fechamento
pg(7,f'''<div class="a" style="left:70px;right:70px;top:80px;height:300px;background:{CREME};border-radius:40px;transform:rotate(-1.5deg);box-shadow:0 16px 34px rgba(66,30,40,.16)"></div>
<div class="a" style="left:420px;top:62px;width:240px;height:44px;background:{SALV};opacity:.9;transform:rotate(3deg)"></div>
<div class="a R" style="left:0;right:0;top:125px;text-align:center;font-size:124px;line-height:1;color:{VINHO}">Visita boa</div>
<div class="a C" style="left:40px;right:40px;top:262px;text-align:center;font-size:60px;white-space:nowrap;line-height:1;color:{AMEIXA}">chega para cuidar de quem cuida</div>
<img class="a" src="sw1.png" style="left:900px;top:330px;width:170px">
<img class="a" src="sw2.png" style="left:30px;top:800px;width:110px">
<div class="a" style="left:120px;top:440px;width:340px;height:440px;transform:rotate(-3deg)">
 <div style="position:absolute;left:18px;top:18px;width:340px;height:440px;border-radius:170px 170px 26px 26px;background:{VINHO}"></div>
 <div style="position:absolute;inset:0;border-radius:170px 170px 26px 26px;border:12px solid #fff;overflow:hidden;background:url(canela-crop.jpg) center/cover;box-sizing:border-box"></div></div>
<img class="a" src="dra.png" style="right:0;bottom:0;width:560px">
<div class="a" style="left:60px;top:930px;width:470px;background:{AMEIXA};color:#fff;font-size:34px;line-height:1.3;padding:26px 34px;border-radius:30px;box-sizing:border-box;box-shadow:0 12px 26px rgba(66,30,40,.2)">Qual palpite você mais ouviu quando o bebê chegou?</div>
<div class="a" style="left:70px;top:1165px;display:flex;align-items:center;gap:22px"><img src="simbolo-logo.png" style="height:66px;opacity:.85"><div style="font-size:25px;line-height:1.35"><b>Dra. Mariana Aquino</b><br>Psiquiatria Infantil<br>CRM 52-1253247</div></div>''',bg='#F9C5CF',foot=False)
