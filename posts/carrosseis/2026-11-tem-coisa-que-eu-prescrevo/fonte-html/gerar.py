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
 ('n082','50% 40%','Rotina com<br>três âncoras.','Refeição, banho e hora de dormir.',760),
 ('n072','50% 50%','Mudança<br>avisada antes.','Antes, uma conversa. Depois, um colo.',200,'l'),
 ('n040','50% 40%','Mochila de<br>brinquedo.','Pronta perto da porta. Saiu de casa, ela vai junto.',760),
 ('n026','50% 60%','Limite com<br>motivo.','Voz calma e os adultos no mesmo time.',200,'l'),
 ('n062','50% 35%','Sol fora<br>do pico.','Antes das 10h ou depois das 15h, com proteção. Vitamina D, só com o pediatra.',760),
 ('n079','50% 40%','Uma tarefa<br>por dia.','Com nome de ajuda, não de castigo.',780,'l'),
 ('n075','50% 50%','Um programa<br>em família.','Uma vez por semana, sem telas.',180),
 ('n059','50% 35%','Menos<br>comparação.','No lugar do “olha o fulano”, um “olha você”.',780,'l'),
 ('n103','50% 30%','Combinado<br>de telas.','Na geladeira, assinado por todos. Adultos incluídos.',780),
 ('n095','50% 40%','Livro de papel<br>antes de dormir.','Luz baixa, colo e a mesma história pela décima vez.',760,'l'),
 ('n073','50% 50%','Movimento<br>de verdade.','Duas vezes por semana na agenda. E um “eu vou com você”.',180),
 ('n104','50% 40%','Celular longe<br>do jantar.','Prato na mesa, celular na caixinha.',90,'l'),
 ('n037','50% 40%','Sentimento<br>com nome.','“Eu fiquei com raiva, vou respirar um pouco.” Um por dia.',780),
 ('n022','50% 50%','Uma história<br>por noite.','Lida, inventada ou repetida. Uso contínuo.',180,'l'),
 ('n081','50% 30%','Lembranças da<br>sua infância.','Uma por semana. Ela vai pedir mais.',800),
]
P={}
for i,d in enumerate(D):
    img,pos,t1,t2,ty=d[:5]; ax=d[5] if len(d)>5 else 'd'
    P[i+2]=slide(img,pos,t1,t2,ty,ax,dk=img in ('n104','n072','n026'))
P[17]=slide('n108','50% 50%','E o remédio?','Quando indicado, entra no mesmo receituário. Não no lugar dessas receitas: junto com elas.',140,'l',dk=True)
P[18]=slide(None,'50% 18%','Cada família,<br>uma combinação.','Escolha uma receita e comece hoje. Agende pelo link da bio.',680,'d',src=FOTO)
for k,v in P.items(): open(S+'fx/s%02d.html'%k,'w').write(v)
