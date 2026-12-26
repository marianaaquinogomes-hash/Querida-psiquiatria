S='/tmp/claude-0/s/364436118792/scratchpad/c3/'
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
pg(1,f'''<div class="a" style="left:0;right:0;top:100px;text-align:center"><span class="pill" style="background:#fff;color:{VINHO};font-size:30px;font-weight:700;letter-spacing:2px;box-shadow:0 10px 22px rgba(66,30,40,.14);transform:rotate(-2deg);display:inline-block">JANEIRO BRANCO 🤍</span></div>
<div class="a stk" style="left:40px;right:40px;top:185px;text-align:center;font-size:78px;line-height:1.06">"Chorando por quê, com um bebê lindo desses?"</div>''')
# 2
pg(2,f'''<div class="a" style="left:0;right:0;top:105px;text-align:center;font-size:36px">Todo mundo pergunta</div>
<div class="a R" style="left:0;right:0;top:152px;text-align:center;font-size:92px;line-height:1">da Canela.</div>
<div class="a" style="left:0;right:0;top:268px;text-align:center;font-size:36px">Quase ninguém pergunta</div>
<div class="a C" style="left:0;right:0;top:335px;text-align:center;font-size:84px;color:{AMEIXA};line-height:1">da mãe.</div>''')
# 3
pg(3,f'''<div class="a" style="left:80px;right:80px;top:105px;text-align:center;font-size:36px;line-height:1.3">Nos primeiros dias, <b>chorar fácil é comum.</b></div>
<div class="a" style="left:150px;right:150px;top:185px;background:{AMEIXA};color:{CREME};border-radius:30px;padding:26px 36px;text-align:center;transform:rotate(-1.5deg);box-shadow:0 12px 26px rgba(66,30,40,.2)"><div class="R" style="font-size:64px;line-height:1">baby blues</div><div style="font-size:30px;line-height:1.35;margin-top:10px">costuma passar em cerca de<br><b>duas semanas.</b></div></div>''')
# 4
P=lambda t:f'<span class="pill" style="background:#fff;font-size:25px;font-weight:700;padding:9px 22px;margin:5px;display:inline-block;box-shadow:0 8px 18px rgba(66,30,40,.12)">{t}</span>'
pg(4,f'''<div class="a" style="left:0;right:0;top:95px;text-align:center;font-size:32px">A Canela já tem</div>
<div class="a R" style="left:0;right:0;top:136px;text-align:center;font-size:84px;line-height:1">6 semanas.</div>
<div class="a" style="left:150px;right:150px;top:232px;text-align:center;line-height:1.2">{P("tristeza que não passa")}{P("culpa")}{P("ansiedade intensa")}{P("falta de prazer")}</div>
<div class="a C" style="left:0;right:0;top:372px;text-align:center;font-size:56px;color:{AMEIXA}">merecem avaliação.</div>''')
# 5
pg(5,f'''<div class="a bub" style="left:90px;right:90px;top:95px;text-align:center;font-size:33px;padding:18px 30px">"Isso é frescura.<br><b>No meu tempo a gente dava conta."</b><i class="tl" style="left:240px"></i></div>
<div class="a" style="left:80px;right:80px;top:268px;text-align:center;font-size:31px;line-height:1.3">Depressão pós-parto <b>não é falta de amor nem de força.</b></div>
<div class="a R" style="left:0;right:0;top:370px;text-align:center;font-size:74px;color:{AMEIXA};line-height:1">Tem tratamento.</div>''')
# 6
pg(6,f'''<div class="a" style="left:0;right:0;top:105px;text-align:center;font-size:36px">Hoje, pergunte:</div>
<div class="a stk" style="left:30px;right:30px;top:160px;text-align:center;font-size:104px;line-height:1.02">"E você,<br>como está?"</div>
<div class="a" style="left:0;right:0;top:390px;text-align:center"><span class="pill" style="background:{AMEIXA};color:#fff;font-size:30px;font-weight:700;box-shadow:0 10px 22px rgba(66,30,40,.2)">📲 manda para uma mãe</span></div>''')
# 7 fechamento
pg(7,f'''<div class="a" style="left:70px;right:70px;top:80px;height:300px;background:{CREME};border-radius:40px;transform:rotate(-1.5deg);box-shadow:0 16px 34px rgba(66,30,40,.16)"></div>
<div class="a" style="left:420px;top:62px;width:240px;height:44px;background:{SALV};opacity:.9;transform:rotate(3deg)"></div>
<div class="a R" style="left:0;right:0;top:125px;text-align:center;font-size:112px;line-height:1;color:{VINHO}">Cuidar da mãe</div>
<div class="a C" style="left:40px;right:40px;top:262px;text-align:center;font-size:58px;line-height:1;color:{AMEIXA};white-space:nowrap">também é cuidar do bebê</div>
<img class="a" src="sw1.png" style="left:900px;top:330px;width:170px">
<img class="a" src="sw2.png" style="left:30px;top:800px;width:110px">
<div class="a" style="left:120px;top:440px;width:340px;height:440px;transform:rotate(-3deg)">
 <div style="position:absolute;left:18px;top:18px;width:340px;height:440px;border-radius:170px 170px 26px 26px;background:{VINHO}"></div>
 <div style="position:absolute;inset:0;border-radius:170px 170px 26px 26px;border:12px solid #fff;overflow:hidden;background:url(canela-crop.jpg) center/cover;box-sizing:border-box"></div></div>
<img class="a" src="dra.png" style="right:0;bottom:0;width:560px">
<div class="a" style="left:60px;top:930px;width:470px;background:{AMEIXA};color:#fff;font-size:28px;line-height:1.35;padding:24px 32px;border-radius:30px;box-sizing:border-box;box-shadow:0 12px 26px rgba(66,30,40,.2)">Para apoio emocional, o <b>CVV atende pelo 188.</b> Em caso de emergência, <b>ligue 192 (SAMU).</b></div>
<div class="a" style="left:70px;top:1165px;display:flex;align-items:center;gap:22px"><img src="simbolo-logo.png" style="height:66px;opacity:.85"><div style="font-size:25px;line-height:1.35"><b>Dra. Mariana Aquino</b><br>Psiquiatria Infantil<br>CRM 52-1253247</div></div>''',bg='#F9C5CF',foot=False)
