import json
S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
src=open(S+'gen2.py').read(); exec(src[:src.index('P={}')])
LOGO='file://'+S+'logo.png'
NOV=json.load(open(S+'nov.json'));NOV['TIME']=S+'drive3/1V5n6e2n5t-dS2dhtK-FH-g_Hx2vhH_EB.jpg';NOV['CESTA']=S+'cesta.jpg'
AMEIXA,SALVIA,CREME,PESSEGO,ROSE,VINHO='#9B506E','#D1DCCC','#F0EBE7','#F4C3BE','#B36978','#421E28'
def arrow(c,flip=False):
    tr='transform:scaleX(-1);' if flip else ''
    return f'<svg viewBox="0 0 120 130" style="flex:none;width:110px;height:120px;{tr}overflow:visible"><path d="M70 8 C 10 20, 0 90, 70 112" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round"/><path d="M44 96 L72 113 L50 128" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def sparkle(css,c=PESSEGO,s=90):
    return f'<svg class="a" viewBox="0 0 100 100" style="{css};width:{s}px;height:{s}px;z-index:9;filter:drop-shadow(0 0 6px rgba(255,255,255,.4))"><path d="M50 0 C54 38 62 46 100 50 C62 54 54 62 50 100 C46 62 38 54 0 50 C38 46 46 38 50 0Z" fill="{c}"/></svg>'
def slide(img,pos,tag,t1,t2,ty,ax='d',fonte='',dk=False,spk='right'):
    s='file://'+NOV[img]
    tc= VINHO if dk else '#fff'
    shadow='none' if dk else '0 2px 14px rgba(40,10,20,.55)'
    anchor=f'top:{ty}px' if ty<600 else f'bottom:{1350-ty-300 if ty<820 else 215}px'
    row_dir='row' if ax=='l' else 'row-reverse'
    veil=f'radial-gradient(ellipse 85% 40% at 40% {"30%" if ty<600 else "75%"},rgba(60,20,35,.45),rgba(60,20,35,0) 75%)' if not dk else f'radial-gradient(ellipse 85% 40% at 40% {"25%" if ty<600 else "75%"},rgba(255,245,240,.7),rgba(255,245,240,0) 75%)'
    sp=sparkle('right:70px;top:'+('620px' if ty<600 else '230px'),PESSEGO,80)+sparkle('right:150px;top:'+('710px' if ty<600 else '320px'),SALVIA,40) if spk else ''
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}
.w{{color:{tc};text-shadow:{shadow}}}</style></head><body><div id="post">
<div class="ph" style="inset:0"><img src="{s}" style="object-position:{pos};filter:saturate(.85) sepia(.12) brightness(1.02)"></div>
<div class="a" style="inset:0;background:{PESSEGO};mix-blend-mode:soft-light;opacity:.55"></div>
<div class="a" style="inset:0;background:{veil}"></div>
<div class="a P" style="right:0;top:70px;z-index:9;background:{PESSEGO};color:{VINHO};font-weight:700;font-size:28px;letter-spacing:.06em;padding:10px 34px 12px 30px">{tag}</div>
{sp}
<div class="a w" style="left:100px;right:100px;{anchor};z-index:7;display:flex;flex-direction:column">
 <div class="R" style="font-size:96px;line-height:1;-webkit-text-stroke:1.5px {tc}">{t1}</div>
 <svg viewBox="0 0 300 14" style="width:300px;height:14px;margin:18px 0 6px"><path d="M4 9 C 70 3, 150 12, 296 5" fill="none" stroke="{SALVIA if not dk else ROSE}" stroke-width="7" stroke-linecap="round"/></svg>
 <div style="display:flex;flex-direction:{row_dir};align-items:center;gap:18px">{arrow(tc, ax!='l')}<div class="P" style="font-size:44px;line-height:1.2;letter-spacing:-.01em;flex:1">{t2}</div></div>
 {f'<div class="P" style="font-size:22px;font-style:italic;opacity:.85;margin-top:16px">{fonte}</div>' if fonte else ''}
</div>
<div class="a" style="left:0;right:0;bottom:48px;display:flex;justify-content:center;z-index:8"><img src="{LOGO}" style="width:220px;{'' if dk else 'filter:brightness(0) invert(1) drop-shadow(0 2px 8px rgba(40,10,20,.5))'}"></div>
<div class="tex" style="opacity:.25"></div><div class="grao"></div></div></body></html>'''
D=[
 ('n083','50% 55%','ROTINA','Rotina com<br>quatro marcos.','Acordar, banho, refeições e dormir, mais ou menos no mesmo horário.',760),
 ('n041','50% 45%','ESPERA SEM TELA','Mochila de<br>brinquedos.','Pronta para as esperas. Para o adolescente, um livro de papel.',760,'l'),
 ('n010','50% 35%','LIMITES','Limite com<br>motivo.','“O chão está molhado, você pode se machucar” ensina mais que “porque eu mandei”.',780),
 ('n078','50% 40%','FAMÍLIA','Adultos na<br>mesma língua.','Combinem as regras antes, longe da criança, e sustentem juntos.',840,'l','Fonte: AAP, Pediatrics, 2018.'),
 ('n089','50% 40%','AUTONOMIA','“Preciso da<br>sua ajuda!”','Uma tarefa por dia, do tamanho da idade. Vira parceria, não ordem.',760),
 ('n099','50% 45%','VÍNCULO','Um programa<br>por semana.','Não precisa ser caro. Precisa ser junto, com o celular guardado.',170,'l'),
 ('n060','50% 40%','AUTOESTIMA','No lugar do<br>“olha fulano”,','um “olha você”. Compare a criança com ela mesma.',160),
 ('n107','50% 40%','TELAS','Combinado<br>de telas.','Escrito, na geladeira e assinado por todos. Adultos também.',760,'l'),
 ('TIME','50% 30%','MOVIMENTO','Movimento,<br>2x por semana.','Adolescente também. E um “eu vou com você” quando der.',830,'l'),
 ('n077','50% 40%','LEITURA','Uma história<br>por noite.','Pode ser a mesma, de novo e de novo. A repetição acalma.',760,'l','Fonte: AAP, Pediatrics, 2024.'),
]
P={}
for i,d in enumerate(D):
    img,pos,tag,t1,t2,ty=d[:6]; ax=d[6] if len(d)>6 else 'd'; fo=d[7] if len(d)>7 else ''
    P[i+2]=slide(img,pos,tag,t1,t2,ty,ax,fo)
# 12 cesta: título no alto, frase embaixo
h=slide('CESTA','50% 50%','TRATAMENTO','E o remédio?','Quando indicado, entra no mesmo receituário.',140,'l',dk=True,spk=False)
h=h.replace(NOV['CESTA'],S+'cesta2.jpg')

h=h.replace('<div class="tex"','<div class="a P c" style="left:110px;right:110px;top:1080px;z-index:7;font-size:42px;line-height:1.25;color:#421E28"><b>Não no lugar dessas receitas:</b><br>junto com elas.</div><div class="tex"',1)
P[12]=h
for k,v in P.items(): open(S+'tc4/s%02d.html'%k,'w').write(v)
