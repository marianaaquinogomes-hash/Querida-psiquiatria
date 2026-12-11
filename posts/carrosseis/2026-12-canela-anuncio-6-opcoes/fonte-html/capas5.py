exec(open('/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/s2.py').read())
BASE=f'<img class="a" src="{I}dra9.png" style="left:0;top:0;width:1080px;height:1350px;z-index:2">'
def ad(t,l,top,w,fs,al='left'):
    return f'<div class="a Rb" style="left:{l}px;top:{top}px;width:{w}px;text-align:{al};font-size:{fs}px;line-height:1.02;color:{CREME};-webkit-text-stroke:0;text-shadow:9.0px 0.0px 0 #421E28,8.7px 2.3px 0 #421E28,7.8px 4.5px 0 #421E28,6.4px 6.4px 0 #421E28,4.5px 7.8px 0 #421E28,2.3px 8.7px 0 #421E28,0.0px 9.0px 0 #421E28,-2.3px 8.7px 0 #421E28,-4.5px 7.8px 0 #421E28,-6.4px 6.4px 0 #421E28,-7.8px 4.5px 0 #421E28,-8.7px 2.3px 0 #421E28,-9.0px 0.0px 0 #421E28,-8.7px -2.3px 0 #421E28,-7.8px -4.5px 0 #421E28,-6.4px -6.4px 0 #421E28,-4.5px -7.8px 0 #421E28,-2.3px -8.7px 0 #421E28,-0.0px -9.0px 0 #421E28,2.3px -8.7px 0 #421E28,4.5px -7.8px 0 #421E28,6.4px -6.4px 0 #421E28,7.8px -4.5px 0 #421E28,8.7px -2.3px 0 #421E28,0 16px 0 #421E28,0 20px 0 {PESSEGO};z-index:8">{t}</div>'
def polar(f,l,t,w,h,cap,rot):
    return f'<div class="a" style="left:{l}px;top:{t}px;background:#fff;padding:18px 18px 0;transform:rotate({rot}deg);box-shadow:0 20px 40px rgba(40,15,22,.22);z-index:6"><div style="width:{w}px;height:{h}px;overflow:hidden"><img src="{I}{f}" style="width:100%;height:100%;object-fit:cover;object-position:50% 55%"></div><div class="C" style="text-align:center;font-size:50px;color:{AMEIXA};-webkit-text-stroke:.6px {AMEIXA};padding:12px 0 18px">{cap}</div></div>'
def circ(f,l,t,d,pos='50% 50%'):
    return f'<div class="a" style="left:{l}px;top:{t}px;width:{d}px;height:{d}px;border-radius:50%;overflow:hidden;border:14px solid {VINHO};box-shadow:0 0 0 12px {PESSEGO},0 20px 36px rgba(40,15,22,.25);z-index:6"><img src="{I}{f}" style="width:100%;height:100%;object-fit:cover;object-position:{pos}"></div>'
def bubL(t,l,top,w,h,c=AMEIXA,fs=60):
    return f'''<svg class="a" style="left:{l}px;top:{top}px;z-index:7;overflow:visible;transform:scaleX(-1)" width="{w}" height="{h+70}"><ellipse cx="{w/2}" cy="{h/2}" rx="{w/2-4}" ry="{h/2-4}" fill="{CREME}" fill-opacity=".85" stroke="{c}" stroke-width="5"/><path d="M{w*0.72} {h*0.93} Q{w*0.8} {h+40} {w*0.95} {h+50} Q{w*0.82} {h+30} {w*0.84} {h*0.86}" fill="{CREME}" stroke="{c}" stroke-width="5"/></svg>
<div class="a C" style="left:{l}px;top:{top}px;width:{w}px;height:{h}px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:{fs}px;line-height:1.1;color:{c};-webkit-text-stroke:.8px {c};z-index:8;padding:0 50px;box-sizing:border-box">{t}</div>'''
def cur(t,l,top,w,fs,c=AMEIXA,al='left',z=9):
    return f'<div class="a C" style="left:{l}px;top:{top}px;width:{w}px;text-align:{al};font-size:{fs}px;line-height:1.1;color:{c};-webkit-text-stroke:.9px {c};z-index:{z}">{t}</div>'
def spill(t,l,top,rot,bg=AMEIXA,fc=CREME,fs=40):
    return f'<div class="a P" style="left:{l}px;top:{top}px;background:{bg};color:{fc};font-size:{fs}px;font-weight:600;padding:14px 34px 18px;border-radius:60px;transform:rotate({rot}deg);border:4px solid {PESSEGO};box-shadow:0 10px 22px rgba(40,15,22,.18);z-index:7"><s style="text-decoration-thickness:4px">{t}</s></div>'
C={}
C[1]=pg('rosa2',f'''{BASE}
{ad('Antes, ela era<br>chamada de<br>muitas coisas.',80,150,940,104)}
{cur('hoje, ela tem nome.',90,520,700,82)}
{polar('canela-fralda.png',640,660,360,420,'(rufem os tambores)',5)}''','top')
C[2]=pg('rosa2',f'''{BASE}
{H('Antes, ela era chamada<br>de muitas coisas.',80,150,940,84)}
{tag('(rufem os tambores)',84,370,PESSEGO,VINHO,36,-2)}
{bubL('hoje, ela<br>tem nome.',500,520,440,250)}
{sticker('canela-fralda.png',650,860,360,400,'50% 50%',4)}''','top')
C[3]=pg('rosa2',f'''{BASE}
{H('Antes, ela era chamada de muitas coisas.',80,150,520,80)}
{spill('Ovelha negra.',640,150,-5)}{spill('Difícil.',700,265,4)}{spill('Exagerada.',650,380,-3)}{spill('A diferente.',690,495,3)}
{cur('hoje, ela<br>tem nome.',84,410,520,76)}
{circ('canela-fralda.png',650,690,370,'50% 40%')}
{tag('(rufem os tambores)',640,1130,PESSEGO,VINHO,36,-3)}''','top')
C[4]=pg('creme',f'''{reptext('ovelha negra · difícil · exagerada · a diferente ·',60,1235,960,3,26,.14)}
{H('Antes, ela era chamada<br>de muitas coisas.',60,190,960,84,VINHO,'center')}
{cur('hoje, ela tem nome.',0,400,1080,84,ROSE,'center')}
{ring('dra9-crop.png',70,560,450,640,'50% 10%')}
{ring('canela-fralda.png',560,560,450,640,'50% 45%')}
{tag('(rufem os tambores)',350,1150,PESSEGO,VINHO,40,-3)}''','top')
C[5]=pg('rosa2',f'''{duo('canela-fralda.png',0,0,1080,1350,'50% 50%',ROSE,.18)}
{box('Antes, ela era chamada<br>de muitas coisas.',90,130,900,'rgba(247,217,212,.93)',VINHO,58,40,'26px 40px','center',9,'font-family:R;-webkit-text-stroke:2px currentColor;line-height:1.02')}
{circ('dra9-rosto.png',50,1000,250,'50% 35%')}
{box(cur('hoje, ela tem nome.',0,0,560,66,AMEIXA,'center').replace('class="a C"','class="C"').replace('left:0px;top:0px;',''),470,1060,560,'rgba(247,217,212,.93)',AMEIXA,40,40,'14px 20px')}
{tag('(rufem os tambores)',560,1180,PESSEGO,VINHO,34,-3)}''','top')
POST={'canela-capas-extra':C}
