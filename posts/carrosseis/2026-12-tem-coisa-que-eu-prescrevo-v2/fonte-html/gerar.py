S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
src=open(S+'gen2.py').read(); exec(src[:src.index('P={}')])
LOGO='file://'+S+'logo.png'
import json
NOV=json.load(open(S+'nov.json'))
FOTO='file:///root/.claude/uploads/dd765379-9e4a-53e2-ba7e-a1a50ea79544/ccf19ef4-image.png'
arrows={'d':'<path d="M20 20 C 150 0, 200 120, 120 210" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/><path d="M95 175 L118 214 L160 196" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
        'l':'<path d="M40 10 C 0 120, 40 200, 170 205" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/><path d="M135 172 L172 206 L132 232" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'}
def slide(img,pos,t1,t2,ty=520,ax='d',left=110,right=110,dark=.35,src=None,dk=False):
    s=src or ('file://'+NOV[img] if isinstance(img,str) else m(img))
    arr=f'<svg class="a" viewBox="0 0 220 240" style="{"right:150px" if ax=="d" else "left:120px"};top:{ty+100}px;width:160px;height:170px;z-index:6;filter:drop-shadow(0 2px 6px rgba(0,0,0,.35))">{arrows[ax]}</svg>'
    h=_slide(img,pos,t1,t2,ty,ax,left,right,dark,src)
    if dk:
        h=h.replace('.w{{color:#fff;text-shadow:0 2px 14px rgba(40,10,20,.55)}}'.replace('{{','{').replace('}}','}'),'.w{color:#4a1c2e;text-shadow:0 0 18px rgba(255,255,255,.9)}').replace('stroke="#fff"','stroke="#4a1c2e"').replace('-webkit-text-stroke:1.5px #fff','-webkit-text-stroke:1.5px #4a1c2e').replace('filter:brightness(0) invert(1) drop-shadow(0 2px 8px rgba(40,10,20,.5))','filter:none').replace('rgba(60,20,35,','rgba(255,240,236,')
    return h
def _slide(img,pos,t1,t2,ty=520,ax='d',left=110,right=110,dark=.35,src=None):
    s=src or ('file://'+NOV[img] if isinstance(img,str) else m(img))
    arr=f'<svg class="a" viewBox="0 0 220 240" style="{"right:150px" if ax=="d" else "left:120px"};top:{ty+100}px;width:160px;height:170px;z-index:6;filter:drop-shadow(0 2px 6px rgba(0,0,0,.35))">{arrows[ax]}</svg>'
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}
.w{{color:#fff;text-shadow:0 2px 14px rgba(40,10,20,.55)}}</style></head><body><div id="post">
<div class="ph" style="inset:0"><img src="{s}" style="object-position:{pos};filter:saturate(.85) sepia(.12) brightness(1.02)"></div>
<div class="a" style="inset:0;background:#F4C3BE;mix-blend-mode:soft-light;opacity:.55"></div>
<div class="a" style="inset:0;background:radial-gradient(ellipse 80% 45% at 50% {ty/13.5+15:.0f}%,rgba(60,20,35,{dark}),rgba(60,20,35,0) 75%)"></div>
<div class="a w" style="left:{left}px;right:{right}px;top:{ty}px;z-index:7">
 <div class="R" style="font-size:96px;line-height:1;-webkit-text-stroke:1.5px #fff">{t1}</div></div>
{arr}
<div class="a w P" style="left:{left+60}px;right:{right-20}px;top:{ty+245}px;z-index:7;font-size:46px;line-height:1.18;letter-spacing:-.01em">{t2}</div>
<div class="a" style="left:0;right:0;bottom:48px;display:flex;justify-content:center;z-index:8"><img src="{LOGO}" style="width:220px;filter:brightness(0) invert(1) drop-shadow(0 2px 8px rgba(40,10,20,.5))"></div>
<div class="tex" style="opacity:.25"></div><div class="grao"></div></div></body></html>'''
D=[
 ('n083','50% 55%','Rotina com<br>quatro marcos.','Acordar, banho, refeições e dormir, mais ou menos no mesmo horário.',760),
 ('n041','50% 45%','Mochila de<br>brinquedos.','Pronta para as esperas. Para o adolescente, um livro de papel.',760,'l'),
 ('n010','50% 35%','Limite com<br>motivo.','“O chão está molhado, você pode se machucar” ensina mais que “porque eu mandei”.',780),
 ('n078','50% 40%','Adultos na<br>mesma língua.','Combinem as regras antes, longe da criança, e sustentem juntos.',840,'l','Fonte: AAP, Pediatrics, 2018.'),
 ('n089','50% 40%','“Preciso da<br>sua ajuda!”','Uma tarefa por dia, do tamanho da idade. Vira parceria, não ordem.',760),
 ('n099','50% 45%','Um programa<br>por semana.','Não precisa ser caro. Precisa ser junto, com o celular guardado.',180,'l'),
 ('n060','50% 40%','No lugar do<br>“olha fulano”,','um “olha você”. Compare a criança com ela mesma.',150),
 ('n107','50% 40%','Combinado<br>de telas.','Escrito, na geladeira e assinado por todos. Adultos também.',760,'l'),
 ('n065','50% 30%','Movimento,<br>2x por semana.','Adolescente também. E um “eu vou com você” quando der.',760),
 ('n077','50% 40%','Uma história<br>por noite.','Pode ser a mesma, de novo e de novo. A repetição acalma.',760,'l','Fonte: AAP, Pediatrics, 2024.'),
]
P={}
for i,d in enumerate(D):
    img,pos,t1,t2,ty=d[:5]; ax=d[5] if len(d)>5 else 'd'; src=d[6] if len(d)>6 else ''
    h=slide(img,pos,t1,t2,ty,ax)
    if src: h=h.replace('<div class="a" style="left:0;right:0;bottom:48px',f'<div class="a P" style="left:0;right:0;bottom:178px;text-align:center;font-size:22px;font-style:italic;color:#fff;opacity:.85;z-index:8;text-shadow:0 1px 6px rgba(0,0,0,.5)">{src}</div><div class="a" style="left:0;right:0;bottom:48px',1)
    P[i+2]=h
for k,v in P.items(): open(S+'tc3/s%02d.html'%k,'w').write(v)
