import json,math
S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
src=open(S+'tdah.py').read(); exec(src[:src.index('def frase(')])
NOV=json.load(open(S+'nov.json'))
def im(k): return 'file://'+(NOV[k] if k in NOV else S+'ser/'+k+'.jpg')
def pg(cls,body,dark=False):
    bg={'creme':CREME,'rosa':'#F6CFC9','vinho':VINHO}[cls]
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}.G{{font-family:R;letter-spacing:-.02em;line-height:.95;-webkit-text-stroke:2.5px currentColor}}</style></head><body><div id="post" style="background:{bg};color:{CREME if dark else VINHO}">{body}<div class="tex"></div><div class="tex2" style="opacity:.25"></div><div class="grao" style="opacity:{.5 if dark else 1}"></div></div></body></html>'
def wavy(w,h,a=9,n=None,inset=0):
    # wavy rectangle path
    pts=[];m=a+inset
    def side(x0,y0,x1,y1,nx,ny):
        L=math.hypot(x1-x0,y1-y0);k=max(2,round(L/62));st=int(L/1.5)
        for i in range(st):
            t=i/st;ph=math.sin(t*k*2*math.pi)
            pts.append((x0+(x1-x0)*t+nx*a*ph,y0+(y1-y0)*t+ny*a*ph))
    side(m,m,w-m,m,0,-1);side(w-m,m,w-m,h-m,1,0);side(w-m,h-m,m,h-m,0,1);side(m,h-m,m,m,-1,0)
    return 'M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)+'Z'
def selo(w,h,fill='#F3F1E4',r=17):
    import math
    cs=[]
    nx=max(3,round((w-2*r)/62)); ny=max(3,round((h-2*r)/62))
    for i in range(nx):
        x=r*2+ (w-4*r)*(i+.5)/nx; cs+= [(x,0),(x,h)]
    for j in range(ny):
        y=r*2+ (h-4*r)*(j+.5)/ny; cs+= [(0,y),(w,y)]
    circ=''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#000"/>' for x,y in cs)
    mid=f'm{w}{h}'
    return f'<svg class="a" style="left:0;top:0" width="{w}" height="{h}"><defs><mask id="{mid}"><rect width="{w}" height="{h}" fill="#fff"/>{circ}</mask></defs><rect width="{w}" height="{h}" fill="{fill}" mask="url(#{mid})"/></svg>'
def card(html,l,t,w,h,rot=0,fill='#F3F1E4',fs=34):
    return f'''<div class="a" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px;transform:rotate({rot}deg);z-index:9;filter:drop-shadow(0 12px 22px rgba(66,30,40,.2))">
{selo(w,h,fill)}
<div class="a R c" style="left:56px;right:56px;top:0;bottom:0;display:flex;align-items:center;justify-content:center;font-size:{fs}px;line-height:1.12;color:{VINHO};-webkit-text-stroke:1.2px {VINHO}"><div>{html}</div></div></div>'''
def polaroid(k,pos,l,t,w,h,rot=-3,tape=SALVIA):
    return f'''<div class="a" style="left:{l}px;top:{t}px;width:{w}px;padding:18px 18px 70px;background:#fff;transform:rotate({rot}deg);box-shadow:0 18px 38px rgba(66,30,40,.25);z-index:6">
<div style="height:{h}px;overflow:hidden"><img src="{im(k)}" style="width:100%;height:100%;object-fit:cover;object-position:{pos};filter:sepia(.15) saturate(.9) contrast(.97) brightness(1.03)"></div>
<div class="a" style="left:50%;top:-22px;width:170px;height:46px;margin-left:-85px;background:{tape};opacity:.85;transform:rotate(3deg)"></div></div>'''
def trad(c,bg):
    return f'''<div class="a P" style="left:0;right:0;top:48px;display:flex;justify-content:center;align-items:center;gap:16px;font-size:20px;letter-spacing:.08em;font-weight:700;z-index:12;color:{c}">
<span style="background:{bg};padding:8px 20px 10px;border-radius:30px">ADOLESCENTÊS</span><svg viewBox="0 0 24 24" style="width:30px"><path d="M4 9h15l-4-4M20 15H5l4 4" fill="none" stroke="{c}" stroke-width="2.2"/></svg><span style="border:2px solid {c};padding:6px 20px 8px;border-radius:30px">PAIS</span></div>'''
def hl(txt,fs,bg=PESSEGO,rot=-1.5):
    return f'<span class="G" style="display:inline-block;font-size:{fs}px;background:{bg};padding:6px 26px 16px;border:3px dashed {VINHO};transform:rotate({rot}deg)">{txt}</span>'
ROD=lambda c: f'<div class="rod" style="color:{c};bottom:44px">Dra Mariana Aquino | <b>Psiquiatria Infantil</b></div>'
def girias(cls,intro,g,gfs,epoca,trd,k,pos,lado,n,tfs=34,hlbg=PESSEGO):
    pl,cl=(80,560) if lado=='e' else (560,80)
    rot=-3 if lado=='e' else 3
    return pg(cls,f'''{trad(VINHO,'#fff' if cls!='creme' else PESSEGO)}
<div class="a P c" style="left:0;right:0;top:150px;font-size:40px">{intro}</div>
<div class="a c" style="left:40px;right:40px;top:225px">{hl(g,gfs,hlbg)}</div>
<div class="a C c" style="left:0;right:0;top:420px;font-size:56px;color:{AMEIXA};-webkit-text-stroke:1px {AMEIXA}">{epoca}</div>
{polaroid(k,pos,pl,540,440,560,rot)}
{card(trd,cl-10,600,470,520,2 if lado=='e' else -2,fs=tfs)}
{sp(('left:500px;top:1150px' if lado=='e' else 'left:520px;top:1150px'),ROSE,46)}
<div class="a P" style="right:70px;top:1230px;font-size:22px;font-weight:700;color:{AMEIXA}">{n}/10</div>
{ROD(VINHO)}''')
D=[('Hoje eles chamam de...','FARMAR AURA',130,'Mas na sua época era...','“Ganhar moral com a galera.”','aura','50% 30%','e'),
('Hoje eles dizem...','FIQUEI GAG',140,'Mas na sua época era...','“Fiquei de queixo caído!”','gag','50% 30%','d'),
('Hoje eles dizem...','SIX SEVEN (67)',112,'Mas na sua época também existiam...','“Aquelas piadas sem sentido que só a sua turma achava engraçadas.”','six','50% 30%','e'),
('Hoje eles chamam de...','DELULU',160,'Mas na sua época era...','“Criar uma novela inteira na cabeça.”','delulu','50% 40%','d'),
('Hoje eles chamam de...','RIZZ',170,'Mas na sua época era...','“Ter lábia e saber conquistar alguém.”','rizz','55% 30%','e'),
('Hoje eles chamam de...','BRAINROT',150,'Mas na sua época seria...','“Aquelas bobagens que a gente repetia tanto que não saíam mais da cabeça.”','brain','50% 30%','d'),
('Hoje eles dizem...','JANTOU',160,'Mas na sua época era...','“Deu uma resposta na lata e deixou todo mundo calado.”','jantou','50% 30%','e'),
('Hoje eles chamam de...','DIX',170,'Mas na sua época era...','“Aquele cantinho reservado para os amigos mais chegados.”','dix','50% 30%','d'),
('Hoje eles dizem...','NÃO TANKO',140,'Mas na sua época era...','“Essa eu não aguento!”','tanko','50% 25%','e')]
P={}
for i,(a,g,fs,e,t,k,pos,l) in enumerate(D):
    n=i+2; cls='rosa' if n%2==0 else 'creme'
    tfs=50 if len(t)<45 else 40
    P[n]=girias(cls,a,g,fs,e,t,k,pos,l,n-1,tfs,SALVIA if cls=='rosa' else PESSEGO)
# capa
P[1]=pg('creme',f'''{trad(VINHO,PESSEGO)}
<div class="a" style="left:80px;top:170px;line-height:1">{hl('Cringe?',118,PESSEGO,-2)}</div>
<div class="a" style="left:200px;top:340px">{hl('Delulu?',118,SALVIA,1.5)}</div>
<div class="a" style="left:110px;top:510px">{hl('Rizz?',118,'#fff',-1)}</div>
<div class="a" style="left:640px;top:560px;width:380px;height:470px;border-radius:190px 190px 30px 30px;background:{AMEIXA};z-index:4;transform:translate(16px,16px)"></div>
<div class="a" style="left:640px;top:560px;width:380px;height:470px;border-radius:190px 190px 30px 30px;overflow:hidden;border:10px solid #fff;box-sizing:border-box;z-index:5"><img src="{im('capa')}" style="width:100%;height:100%;object-fit:cover;object-position:50% 30%"></div>
<div class="a" style="left:80px;top:740px"><div class="C" style="font-size:66px;color:{AMEIXA};-webkit-text-stroke:1.3px {AMEIXA}">Calma.</div><div class="R" style="font-size:84px;margin-top:4px">Eu traduzo.</div></div>
<div class="a P" style="left:80px;top:1000px;width:500px;font-size:32px;line-height:1.3">Um tradutor das <b>gírias adolescentes</b> para pais.</div>
{sp('left:560px;top:180px',ROSE,56)}{sp('right:90px;top:460px',SALVIA,44)}
<div class="a P" style="right:70px;top:1130px;background:{VINHO};color:{PESSEGO};border-radius:36px;padding:10px 28px 12px;font-size:24px;z-index:10">arrasta pro lado →</div>
{ROD(VINHO)}''')
# encerramento
P[11]=pg('vinho',f'''{trad(CREME,AMEIXA).replace('border:2px solid '+CREME,'border:2px solid '+CREME)}
<div class="a" style="left:80px;top:150px;width:720px"><div class="R" style="font-size:92px;color:{CREME}">Mudaram as palavras.</div><div class="C" style="font-size:66px;color:{PESSEGO};-webkit-text-stroke:1.3px {PESSEGO};margin-top:10px">Nem tanto os sentimentos.</div></div>
<div class="a" style="right:70px;top:150px;width:190px;height:280px;padding:12px;background:#fff;transform:rotate(6deg);box-shadow:0 14px 30px rgba(0,0,0,.3);z-index:6"><img src="{im('n105')}" style="width:100%;height:100%;object-fit:cover;filter:sepia(.2)"></div>
<div class="a P" style="left:80px;right:80px;top:520px;font-size:33px;line-height:1.38;color:{CREME}">A vontade de pertencer, as primeiras paixões, as inseguranças e aquelas piadas que só os amigos entendiam...<br><br><b style="color:{PESSEGO}">Tudo isso também fez parte da sua adolescência, lembra?</b><br><br>Você não precisa falar como seu adolescente para se conectar com ele. Mas <b>ter curiosidade pelo universo dele</b> pode ser um ótimo começo.</div>
{card('E aí, de quantas dessas gírias você<br><span class="C" style="color:'+ROSE+';-webkit-text-stroke:1px '+ROSE+';font-size:1.25em">precisou de tradução?</span>',90,990,900,200,0,fs=40)}
<div class="a c" style="left:0;right:0;top:1205px"><span class="C" style="font-size:44px;color:{PESSEGO};-webkit-text-stroke:1px {PESSEGO}">Querida Psiquiatria</span></div>
<img class="a" src="{LOGO}" style="left:50%;transform:translateX(-50%);bottom:30px;width:120px;z-index:12;filter:brightness(0) invert(.93) sepia(.2)">
{sp('left:930px;top:470px',PESSEGO,40)}''',True)
for k,v in P.items(): open(S+'gir/s%02d.html'%k,'w').write(v)
