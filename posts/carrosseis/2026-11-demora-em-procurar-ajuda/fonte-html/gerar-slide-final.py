S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
src=open(S+'gen2.py').read(); exec(src[:src.index('P={}')])
FOTO='file:///root/.claude/uploads/dd765379-9e4a-53e2-ba7e-a1a50ea79544/ccf19ef4-image.png'
LOGO='file://'+S+'logo.png'
pin='<svg viewBox="0 0 24 24" width="34" height="34" style="flex:none;margin-top:4px"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z" fill="#9B506E"/></svg>'
tela='<svg viewBox="0 0 24 24" width="34" height="34" style="flex:none;margin-top:4px"><path d="M4 5h16a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1h-6l1 2h2v1H7v-1h2l1-2H4a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm1 2v8h14V7z" fill="#9B506E"/></svg>'
def card(ic,tag,tit,linhas):
    return f'''<div style="display:flex;gap:18px;align-items:flex-start;padding:14px 0;border-bottom:2px solid rgba(74,28,46,.25)">{ic}
<div><div class="P" style="font-size:22px;letter-spacing:.08em;text-transform:uppercase;color:#9B506E;font-weight:700">{tag}</div>
<div class="R" style="font-size:42px;margin:2px 0 4px">{tit}</div>
<div class="P" style="font-size:27px;line-height:1.3">{linhas}</div></div></div>'''
html=page('creme',f'''<style>.semlinha>div{{border-bottom:0!important}}</style>
<div class="a" style="left:80px;top:120px;width:380px;height:520px;border-radius:190px 190px 26px 26px;background:#F4C3BE;transform:translate(22px,22px)"></div>
<div class="ph" style="left:80px;top:120px;width:380px;height:520px;border-radius:190px 190px 26px 26px"><img src="{FOTO}" style="object-position:50% 18%;filter:saturate(.9) brightness(1.03)"></div>
<div class="a" style="left:500px;right:40px;top:120px;height:520px;display:flex;align-items:center;justify-content:center"><img src="{LOGO}" style="width:480px;display:block"></div>
<div class="a" style="left:90px;right:90px;top:675px">
<div style="display:grid;grid-template-columns:1fr 2px 1fr;column-gap:26px;border-bottom:2px solid rgba(74,28,46,.25)">
<div class="semlinha">{card(pin,"quartas-feiras · Zona Sul","Largo do Machado","Clínica Humanae Vitae<br>Largo do Machado, 39,<br>sala 8, 4º andar")}</div>
<div style="background:rgba(74,28,46,.35);margin:18px 0"></div>
<div class="semlinha">{card(pin,"Zona Sul","Botafogo","SPIA · IPUB-UFRJ<br>Av. Venceslau Brás, 71<br>Campus da Praia Vermelha")}</div></div>
{card(pin,"sábados quinzenais","Barra da Tijuca","Clínica Almada · Shopping Vogue Square<br>Av. das Américas, 8585, sala 484")}
{card(tela,"on-line","Teleatendimento","Consultas por vídeo")}
</div>
<div class="a pil" style="left:50%;transform:translateX(-50%);top:1250px;white-space:nowrap;font-size:30px;padding:10px 40px 14px;display:none">Agende pelo link da bio</div>''')
html=html.replace('<div class="rod" style="color:#4a1c2e">Dra Mariana Aquino | <b>Psiquiatria Infantil</b></div>','<div class="rod" style="color:#4a1c2e"><span style="display:block;font-size:24px;text-transform:none;letter-spacing:0;margin-bottom:6px">Médica pediatra · Pós-graduada em Psiquiatria da Infância e Adolescência</span><b>CRM 52-1253247 · RQE 59.816</b></div>')
open(S+'dem/s11.html','w').write(html)
