S='/tmp/claude-0/s/364436118792/scratchpad/c2/'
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
pg(1,f'''<div class="a stk" style="left:30px;right:30px;top:130px;text-align:center;font-size:104px;line-height:1.02">Vai ficar<br>mal-acostumada</div>
<div class="a bub" style="left:330px;top:380px;width:640px;font-size:33px;text-align:center;padding:20px 30px">"Larga essa menina no berço,<br><b>senão ela vicia em colo!</b>"<i class="tl" style="left:230px"></i></div>''')
# 2
pg(2,f'''<div class="a" style="left:0;right:0;top:105px;text-align:center;font-size:34px">A Canela tem</div>
<div class="a R" style="left:0;right:0;top:150px;text-align:center;font-size:96px;line-height:1">5 semanas.</div>
<div class="a C" style="left:0;right:0;top:258px;text-align:center;font-size:52px;color:{AMEIXA}">Até outro dia, ela morava dentro da mãe.</div>''')
# 3
pg(3,f'''<div class="a bub" style="left:240px;right:240px;top:100px;text-align:center;font-size:40px;padding:18px 30px"><span class="R">"Ela tá te manipulando."</span></div>
<div class="a" style="left:110px;right:110px;top:232px;text-align:center;font-size:33px;line-height:1.35">Um bebê dessa idade <b>não faz chantagem.</b></div>
<div class="a C" style="left:0;right:0;top:290px;text-align:center;font-size:56px;color:{AMEIXA}">Ele chora porque precisa de alguém.</div>''')
# 4
pg(4,f'''<div class="a" style="left:70px;top:100px"><span class="pill R" style="background:#fff;font-size:52px;box-shadow:0 12px 26px rgba(66,30,40,.14);transform:rotate(-2deg);display:inline-block">"Deixa chorar que aprende."</span></div>
<div class="a" style="left:420px;top:225px;width:590px;background:{AMEIXA};color:{CREME};border-radius:28px;padding:24px 32px;font-size:31px;line-height:1.35;transform:rotate(1.5deg);box-shadow:0 12px 26px rgba(66,30,40,.2)">Nessa fase, ela se acalma <b>com a ajuda de um adulto.</b></div>''')
# 5
pg(5,f'''<div class="a bub" style="left:80px;top:95px;width:400px;font-size:36px;padding:18px 32px">"Então não posso<br><b>largar nunca?"</b></div>
<div class="a R" style="left:640px;top:105px;font-size:104px;color:{AMEIXA};transform:rotate(-4deg)">Pode.</div>
<div class="a" style="left:80px;top:262px;font-size:31px;line-height:1.35">Colo não é <b>prova de resistência:</b></div>
<div class="a C" style="left:80px;top:300px;font-size:58px;color:{AMEIXA}">reveze e descanse.</div>''')
# 6
pg(6,f'''<div class="a stk" style="left:40px;right:40px;top:110px;text-align:center;font-size:76px;line-height:1.05">Ninguém chega aos 30 anos pedindo colo para dormir.</div>
<div class="a C" style="left:0;right:0;top:350px;text-align:center;font-size:66px;color:{AMEIXA}">Ou chega? 😅</div>
<div class="a" style="left:0;right:0;top:450px;text-align:center"><span class="pill" style="background:{AMEIXA};color:#fff;font-size:30px;font-weight:700;box-shadow:0 10px 22px rgba(66,30,40,.2)">💬 marca quem não larga o bebê</span></div>''')
# 7 fechamento
pg(7,f'''<div class="a" style="left:70px;right:70px;top:80px;height:300px;background:{CREME};border-radius:40px;transform:rotate(-1.5deg);box-shadow:0 16px 34px rgba(66,30,40,.16)"></div>
<div class="a" style="left:420px;top:62px;width:240px;height:44px;background:{SALV};opacity:.9;transform:rotate(3deg)"></div>
<div class="a R" style="left:0;right:0;top:125px;text-align:center;font-size:124px;line-height:1;color:{VINHO}">Colo é cuidado</div>
<div class="a C" style="left:40px;right:40px;top:266px;text-align:center;font-size:52px;line-height:1;color:{AMEIXA};white-space:nowrap">e quem cuida também precisa de colo</div>
<img class="a" src="sw1.png" style="left:900px;top:330px;width:170px">
<img class="a" src="sw2.png" style="left:30px;top:800px;width:110px">
<div class="a" style="left:120px;top:440px;width:340px;height:440px;transform:rotate(-3deg)">
 <div style="position:absolute;left:18px;top:18px;width:340px;height:440px;border-radius:170px 170px 26px 26px;background:{VINHO}"></div>
 <div style="position:absolute;inset:0;border-radius:170px 170px 26px 26px;border:12px solid #fff;overflow:hidden;background:url(canela-crop.jpg) center/cover;box-sizing:border-box"></div></div>
<img class="a" src="dra.png" style="right:0;bottom:0;width:560px">
<div class="a" style="left:60px;top:930px;width:470px;background:{AMEIXA};color:#fff;font-size:34px;line-height:1.3;padding:26px 34px;border-radius:30px;box-sizing:border-box;box-shadow:0 12px 26px rgba(66,30,40,.2)">Qual palpite sobre colo você mais ouviu?</div>
<div class="a" style="left:70px;top:1165px;display:flex;align-items:center;gap:22px"><img src="simbolo-logo.png" style="height:66px;opacity:.85"><div style="font-size:25px;line-height:1.35"><b>Dra. Mariana Aquino</b><br>Psiquiatria Infantil<br>CRM 52-1253247</div></div>''',bg='#F9C5CF',foot=False)
