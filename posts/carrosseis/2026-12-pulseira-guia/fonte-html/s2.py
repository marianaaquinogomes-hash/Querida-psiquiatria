S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
o=open(S+'ov3.py').read(); exec(o[:o.index('\nO={}')])
import os,math
ROSA='#F2C9C3'; ROSA2='#F7D9D4'; SALV='#DCE5D8'
BG2={'rosa':ROSA,'rosa2':ROSA2,'creme':CREME,'vinho':VINHO,'salvia':SALV}
def pg(bg,body,foot='bottom'):
    dark=bg=='vinho'; fc=CREME if dark else VINHO
    ft=f'<div class="a P" style="left:0;width:1080px;text-align:center;{"top:52px" if foot=="top" else "top:1282px"};font-size:21px;letter-spacing:.06em;color:{fc};z-index:20">DRA MARIANA AQUINO&nbsp;|&nbsp;<b>PSIQUIATRIA INFANTIL</b></div>' if foot else ''
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}
.Rb{{font-family:R;letter-spacing:-.02em;line-height:.98;-webkit-text-stroke:2.5px currentColor}}
.C{{font-family:C}}
.dots{{background-image:radial-gradient(rgba(66,30,40,.55) 1.1px,transparent 1.7px);background-size:6px 6px;mix-blend-mode:multiply;opacity:.28}}
</style></head><body><div id="post" style="background:{BG2[bg]};color:{fc}">{body}{ft}
<div class="tex"></div><div class="tex2" style="opacity:.22"></div><div class="grao" style="opacity:{.45 if dark else .9}"></div></div></body></html>'''
def duo(f,l,t,w,h,pos='50% 50%',veil=ROSE,vop=.35,r=0,extra='',z=3):
    return f'''<div class="a" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px;overflow:hidden;border-radius:{r}px;z-index:{z};{extra}">
<img src="{I}{f}" style="width:100%;height:100%;object-fit:cover;object-position:{pos};filter:saturate(.75) brightness(1.06) contrast(1.02)">
<div style="position:absolute;inset:0;background:{veil};mix-blend-mode:multiply;opacity:{vop}"></div>
<div style="position:absolute;inset:0;background:#F7D9D4;mix-blend-mode:screen;opacity:.18"></div>
<div class="dots" style="position:absolute;inset:0"></div></div>'''
def sticker(f,l,t,w,h,pos='50% 40%',rot=0):
    return f'''<div class="a" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px;transform:rotate({rot}deg);border-radius:70px;border:16px solid {VINHO};box-shadow:0 0 0 12px {PESSEGO},0 24px 40px rgba(40,15,22,.25);overflow:hidden;z-index:6">
<img src="{I}{f}" style="width:100%;height:100%;object-fit:cover;object-position:{pos};filter:saturate(.9) brightness(1.05)"><div class="dots" style="position:absolute;inset:0;opacity:.18"></div></div>'''
def cloud(l,t,w,h,c=VINHO,R=58):
    circ=[]
    nx=max(2,int((w-2*R)/(R*1.25))); ny=max(2,int((h-2*R)/(R*1.25)))
    for i in range(nx+1):
        x=R+i*(w-2*R)/nx; circ+= [(x,R),(x,h-R)]
    for j in range(ny+1):
        y=R+j*(h-2*R)/ny; circ+= [(R,y),(w-R,y)]
    cs=''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{R*1.18:.0f}"/>' for x,y in circ)
    return f'<svg class="a" style="left:{l}px;top:{t}px;z-index:4;overflow:visible" width="{w}" height="{h}"><g fill="{c}"><rect x="{R*0.6:.0f}" y="{R*0.6:.0f}" width="{w-1.2*R:.0f}" height="{h-1.2*R:.0f}"/>{cs}</g></svg>'
def tag(t,l,top,bg=PESSEGO,fc=VINHO,fs=34,rot=0):
    return f'<div class="a P" style="left:{l}px;top:{top}px;background:{bg};color:{fc};font-size:{fs}px;padding:2px 18px 6px;transform:rotate({rot}deg);z-index:9">{t}</div>'
def H(t,l,top,w,fs,c=VINHO,al='left',z=8,stroke=2.5):
    return f'<div class="a Rb" style="left:{l}px;top:{top}px;width:{w}px;font-size:{fs}px;color:{c};-webkit-text-stroke:{stroke}px {c};text-align:{al};z-index:{z}">{t}</div>'
def cw(t,fs=96,c=None):
    c=c or ROSE
    return f'<span class="C" style="font-size:{fs}px;color:{c};-webkit-text-stroke:.8px {c};letter-spacing:0;font-weight:400">{t}</span>'
def T(t,l,top,w,fs=36,c=None,al='left',z=8,extra=''):
    return f'<div class="a P" style="left:{l}px;top:{top}px;width:{w}px;font-size:{fs}px;line-height:1.3;text-align:{al};{"color:"+c+";" if c else ""}z-index:{z};{extra}">{t}</div>'
def bubble(t,l,top,w,h,c=PESSEGO,fs=52):
    return f'''<svg class="a" style="left:{l}px;top:{top}px;z-index:7;overflow:visible" width="{w}" height="{h+70}"><ellipse cx="{w/2}" cy="{h/2}" rx="{w/2-4}" ry="{h/2-4}" fill="none" stroke="{c}" stroke-width="4"/><path d="M{w*0.72} {h*0.93} Q{w*0.8} {h+40} {w*0.95} {h+50} Q{w*0.82} {h+30} {w*0.84} {h*0.86}" fill="{VINHO}" stroke="{c}" stroke-width="4"/></svg>
<div class="a C" style="left:{l}px;top:{top}px;width:{w}px;height:{h}px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:{fs}px;line-height:1.15;color:{c};-webkit-text-stroke:.7px {c};z-index:8;padding:0 60px;box-sizing:border-box">{t}</div>'''
def joined(items,l,top,w,fs=34,h=150,bg=AMEIXA,fc=CREME):
    n=len(items); sw=(w+30*(n-1))/n
    segs=''.join(f'<div class="P" style="position:absolute;left:{i*(sw-30):.0f}px;top:0;width:{sw:.0f}px;height:{h}px;box-sizing:border-box;background:{bg};color:{fc};border:4px solid {PESSEGO};border-radius:34px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:{fs}px;line-height:1.15;padding:0 26px;z-index:{10+i}">{t}</div>' for i,t in enumerate(items))
    return f'<div class="a" style="left:{l}px;top:{top}px;width:{w}px;height:{h}px;z-index:9">{segs}</div>'
def pillrow(items,top,fs=34,bg='#F9E1DD',fc=VINHO,center=True,l=90,w=900,border=None):
    sp=''.join(f'<span style="background:{bg};color:{fc};border-radius:28px;padding:6px 22px 9px;{"border:3px solid "+border+";" if border else ""}">{t}</span>' for t in items)
    return f'<div class="a P" style="left:{l}px;top:{top}px;width:{w}px;display:flex;flex-wrap:wrap;gap:14px 14px;justify-content:{"center" if center else "flex-start"};font-size:{fs}px;z-index:9">{sp}</div>'
def box(t,l,top,w,bg=AMEIXA,fc=CREME,fs=36,r=34,pad='26px 40px',al='center',z=9,extra=''):
    return f'<div class="a P" style="left:{l}px;top:{top}px;width:{w}px;box-sizing:border-box;background:{bg};color:{fc};border-radius:{r}px;padding:{pad};font-size:{fs}px;line-height:1.25;text-align:{al};z-index:{z};{extra}">{t}</div>'
def ghost(word,top,fs=330,c=AMEIXA,op=.13):
    return f'<div class="a C" style="left:-40px;top:{top}px;width:1160px;text-align:center;font-size:{fs}px;color:{c};opacity:{op};white-space:nowrap;z-index:1">{word}</div>'
def reptext(t,l,top,w,lines=7,fs=26,op=.28):
    return f'<div class="a P" style="left:{l}px;top:{top}px;width:{w}px;font-size:{fs}px;line-height:1.05;opacity:{op};z-index:1;overflow:hidden;height:{int(lines*fs*1.05)}px">{(t+" ")*lines*2}</div>'
def logo2(l,t,dark=False,al=None):
    c=CREME if dark else VINHO; f='filter:brightness(0) invert(.93) sepia(.15)' if dark else ''
    return f'<div class="a" style="left:{l}px;top:{t}px;display:flex;align-items:center;gap:14px;z-index:12"><img src="file://{S}simbolo.png" style="height:60px;{f}"><span class="R" style="font-size:36px;color:{c};-webkit-text-stroke:1px {c}">Querida Psiquiatria</span></div>'
def ring(f,l,t,w,h,pos='50% 30%'):
    return f'<div class="a" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px;border-radius:{w//2}px {w//2}px 28px 28px;overflow:hidden;border:10px solid #fff;box-shadow:0 18px 36px rgba(40,15,22,.2);z-index:5"><img src="{I}{f}" style="width:100%;height:100%;object-fit:cover;object-position:{pos}"></div>'
P={}
