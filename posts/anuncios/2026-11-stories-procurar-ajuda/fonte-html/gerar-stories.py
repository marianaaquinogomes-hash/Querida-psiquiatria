S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
src=open(S+'gen2.py').read(); exec(src[:src.index('P={}')])
FOTO='file:///root/.claude/uploads/dd765379-9e4a-53e2-ba7e-a1a50ea79544/ccf19ef4-image.png'
LOGO='file://'+S+'logo.png'
def story(cls,body,cor='#4a1c2e'):
    h=page(cls,body,cor).replace(f'<div id="post" class="{cls}">',f'<div id="post" class="{cls}" style="height:1920px">')
    return h.replace('<div class="rod"','<div class="rod" style="bottom:360px!important"',1) if False else h
cur=lambda t,c='#9B506E':f'<span class="C" style="color:{c};-webkit-text-stroke:1.6px {c}">{t}</span>'
toque=lambda c='#4a1c2e',bg='#FCC8BF':f'<div class="a P" style="left:50%;transform:translateX(-50%);top:1425px;font-size:30px;background:{bg};color:{c};border-radius:40px;padding:8px 30px 12px;white-space:nowrap">toque para continuar →</div>'
A={}
A[1]=story('rosa',f'''
<div class="a c P" style="left:0;right:0;top:270px;font-size:40px;letter-spacing:.04em">SEU FILHO ANDA DIFERENTE</div>
<div class="a c R" style="left:50px;right:50px;top:335px;font-size:104px;line-height:1.02">e você não sabe<br>se é só uma</div>
<div class="a c C" style="left:0;right:0;top:545px;font-size:150px">fase?</div>
<div class="ph" style="left:150px;right:150px;top:745px;height:620px;border-radius:300px 300px 28px 28px"><img src="{m(27)}" style="object-position:50% 55%"></div>
{toque()}''')
A[2]=story('creme',f'''
<div class="a c R" style="left:60px;right:60px;top:280px;font-size:98px;line-height:1.05">Procurar ajuda<br>não é confirmar<br>um {cur("transtorno.")}</div>
<div class="a" style="left:300px;right:300px;top:640px;height:3px;background:#4a1c2e"></div>
<div class="a c P" style="left:100px;right:100px;top:690px;font-size:46px;line-height:1.3">É entender o que seu filho<br>está vivendo.</div>
<div class="a c P" style="left:100px;right:100px;top:860px;font-size:36px">Às vezes, o sofrimento aparece</div>
<div class="a" style="left:110px;right:110px;top:930px;display:flex;flex-wrap:wrap;justify-content:center;gap:14px">
{"".join(f'<div class="pil" style="font-size:38px;padding:10px 32px 14px">{x}</div>' for x in ["no sono","na irritabilidade","no isolamento","nas dores físicas","na dificuldade de aprender"])}</div>
<div class="a c P" style="left:100px;right:100px;top:1240px;font-size:38px">Quando persiste e atrapalha o dia a dia,<br><b>merece um olhar cuidadoso.</b></div>
{toque()}''')
A[3]=story('creme',f'''
<div class="a" style="left:300px;top:250px;width:480px;height:600px;border-radius:240px 240px 26px 26px;background:#F4C3BE;transform:translate(22px,22px)"></div>
<div class="ph" style="left:300px;top:250px;width:480px;height:600px;border-radius:240px 240px 26px 26px"><img src="{FOTO}" style="object-position:50% 15%"></div>
<div class="a" style="left:0;right:0;top:885px;display:flex;justify-content:center"><img src="{LOGO}" style="width:380px"></div>
<div class="a c R" style="left:0;right:0;top:1110px;font-size:76px">Agende uma {cur("avaliação")}</div>
<div class="a c P" style="left:60px;right:60px;top:1225px;font-size:32px;line-height:1.45">Largo do Machado · Botafogo · Barra da Tijuca<br><b>e teleatendimento</b></div>
<div class="a pil" style="left:50%;transform:translateX(-50%);top:1345px;white-space:nowrap;font-size:36px;padding:12px 44px 16px">Fale com a equipe pelo WhatsApp</div>
<div class="a c P" style="left:40px;right:40px;top:1460px;font-size:24px;line-height:1.4">Médica pediatra · Pós-graduada em Psiquiatria da Infância e Adolescência<br><b>CRM 52-1253247 · RQE 59.816</b></div>''')
for k,v in A.items():
    v=v.replace('<div class="rod" style="color:#4a1c2e">Dra Mariana Aquino | <b>Psiquiatria Infantil</b></div>','' if k==3 else '<div class="rod" style="color:#4a1c2e;bottom:350px">Dra Mariana Aquino | <b>Psiquiatria Infantil</b></div>')
    open(S+'ad/a%d.html'%k,'w').write(v)
