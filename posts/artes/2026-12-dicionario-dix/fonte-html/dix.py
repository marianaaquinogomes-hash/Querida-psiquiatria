import json
S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
src=open(S+'tdah.py').read(); exec(src[:src.index('def frase(')])
g=open(S+'girias.py').read(); exec(g[g.index('def selo('):g.index('def card(')])
NOV=json.load(open(S+'nov.json'))
def im(k): return 'file://'+(NOV[k] if k in NOV else S+'ser/'+k+'.jpg')
BG={'creme':CREME,'rosa':'#F2C9C3','vinho':VINHO,'rose':'#C98A95'}
def pg(c,body,dark=False):
    fc=CREME if dark else VINHO
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}
.Rb{{font-family:R;letter-spacing:-.025em;line-height:.9;-webkit-text-stroke:2.5px currentColor}}
.ln{{position:absolute;border-left:2px solid currentColor;border-bottom:2px solid currentColor;opacity:.7}}
</style></head><body><div id="post" style="background:{BG[c]};color:{fc}">{body}
<div class="a P" style="left:0;right:0;bottom:50px;text-align:center;font-size:20px;letter-spacing:.06em;color:{fc}">DRA. MARIANA AQUINO&nbsp;&nbsp;|&nbsp;&nbsp;PSIQUIATRIA INFANTIL</div>
<div class="tex"></div><div class="tex2" style="opacity:.22"></div><div class="grao" style="opacity:{.45 if dark else .9}"></div></div></body></html>'''
def foto(k,pos,l,t,w,h,r=34,extra='',sc=1):
    return f'<div class="a" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px;border-radius:{r}px;overflow:hidden;z-index:4;{extra}"><img src="{im(k)}" style="width:100%;height:100%;object-fit:cover;object-position:{pos};transform:scale({sc});filter:saturate(.9) contrast(.97)"></div>'
def ep(t,c,fs=54): return f'<span class="C" style="font-size:{fs}px;color:{c};-webkit-text-stroke:1px {c}">{t}</span>'
def pill(t,bg,c,fs=34,rot=0,extra=''):
    return f'<div class="R" style="display:inline-block;background:{bg};color:{c};-webkit-text-stroke:1px {c};border-radius:60px;padding:16px 40px 20px;font-size:{fs}px;line-height:1.1;transform:rotate({rot}deg);box-shadow:0 10px 24px rgba(40,15,22,.18);{extra}">{t}</div>'
def b(t,quem,top=0):
    ad = quem=='a'
    bg = ROSE if ad else VINHO
    al = 'flex-start' if ad else 'flex-end'
    rad = '34px 34px 34px 8px' if ad else '34px 34px 8px 34px'
    return f'<div style="display:flex;justify-content:{al}"><div class="P" style="max-width:740px;background:{bg};color:{CREME};border-radius:{rad};padding:15px 26px 17px;font-size:25px;line-height:1.3;box-shadow:0 8px 18px rgba(66,30,40,.12)">{t}</div></div>'
def nome(t,quem): return f'<div class="P" style="font-size:20px;letter-spacing:.08em;text-transform:uppercase;color:{AMEIXA};text-align:{"left" if quem=="a" else "right"};margin:0 10px -8px">{t}</div>'
pens=f'''<div style="display:flex;justify-content:flex-end;position:relative"><div style="position:relative;max-width:700px;background:#F8F5EC;border:3px dashed {ROSE};border-radius:60px;padding:12px 30px 16px">
<div class="P" style="font-size:24px;line-height:1.32;font-style:italic;color:{VINHO}"><span class="C" style="font-size:34px;color:{ROSE};-webkit-text-stroke:.8px {ROSE};font-style:normal">pensando...</span><br>Meu Deus, o que é um dix? É uma seita? Um aplicativo novo? Uma gíria pra algum perigo?</div></div>
<div style="position:absolute;right:120px;bottom:-26px;width:22px;height:22px;border-radius:50%;background:#F8F5EC;border:3px dashed {ROSE}"></div>
<div style="position:absolute;right:96px;bottom:-50px;width:13px;height:13px;border-radius:50%;background:#F8F5EC;border:3px dashed {ROSE}"></div></div>'''
chat=''.join([
 nome('Adolescente','a'), b('Doutora, eu tô surtando de ansiedade desde ontem!','a'),
 nome('Psiquiatra','p'), b('Respira fundo. O que aconteceu?','p'),
 b('A fulana pediu pra seguir meu <b>dix</b> e eu aceitei! E pior: segui de volta!','a'),
 pens,
 f'<div style="height:30px"></div>',
 b('<span style="opacity:.75;font-size:22px">(mantendo a postura profissional)</span><br>E o que isso significa pra você nesse momento?','p'),
 b('Significa que a gente tá praticamente casada, né?! Ela já sabe que eu sou bi e entrou no meu perfil privado!','a'),
])
html=pg('creme',f'''
<div class="a" style="left:90px;right:90px;top:80px;bottom:96px;display:flex;flex-direction:column;justify-content:space-between">
<div class="Rb" style="font-size:56px;line-height:1.02">O dicionário que a faculdade de Medicina <span class="C" style="margin-left:16px;color:{ROSE};-webkit-text-stroke:1px {ROSE};font-size:1.08em">não ensina:</span></div>
<div style="display:flex;flex-direction:column;gap:12px">{chat}</div>
<div><div style="position:relative;margin:0 -20px;height:215px;filter:drop-shadow(0 10px 20px rgba(66,30,40,.16))">{selo(940,215,VINHO)}
<div class="a" style="left:58px;right:58px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;color:{CREME}">
<div>{ep('Tradução simultânea do consultório:',PESSEGO,38)}</div>
<div class="P" style="font-size:23px;line-height:1.35;margin-top:4px"><b>Dix</b> = perfil secundário e super fechado no Instagram (só pra íntimos).<br><b>Na prática:</b> dar o dix pra crush é o equivalente moderno a apresentar pra família. 💍😅</div></div></div>
<div class="P c" style="margin-top:14px;font-size:21px;line-height:1.35;color:{AMEIXA}">(Quem atende adolescente sabe: metade da consulta é acolhimento, a outra metade é atualizar o vocabulário!)</div></div>
</div>''')
open(S+'dix/arte.html','w').write(html)
