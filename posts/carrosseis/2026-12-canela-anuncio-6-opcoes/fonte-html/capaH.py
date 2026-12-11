exec(open('/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/s2.py').read())
def corner(t,l,top,al='left',c=VINHO):
    return f'<div class="a P" style="left:{l}px;top:{top}px;width:420px;text-align:{al};font-size:22px;letter-spacing:.04em;color:{c};z-index:9">{t}</div>'
def hl(lines,l,top,fs=128):
    out=''
    for i,(t,cur) in enumerate(lines):
        inner=f'<span class="C" style="font-size:{int(fs*1.15)}px;color:{AMEIXA};-webkit-text-stroke:1.2px {AMEIXA};letter-spacing:0">{t}</span>' if cur else t
        out+=f'<div style="display:inline-block;background:{PESSEGO};padding:0 18px 6px;margin-bottom:10px;line-height:1">{inner}</div><br>'
    return f'<div class="a Rb" style="left:{l}px;top:{top}px;font-size:{fs}px;color:{VINHO};-webkit-text-stroke:3px {VINHO};z-index:9">{out}</div>'
def polar(f,l,t,w,h,cap,rot):
    return f'<div class="a" style="left:{l}px;top:{t}px;background:{CREME};padding:14px 14px 0;transform:rotate({rot}deg);box-shadow:0 18px 36px rgba(40,15,22,.25);z-index:8"><div style="width:{w}px;height:{h}px;overflow:hidden"><img src="{I}{f}" style="width:100%;height:100%;object-fit:cover;object-position:50% 50%"></div><div class="C" style="width:{w}px;white-space:nowrap;text-align:center;font-size:31px;color:{AMEIXA};-webkit-text-stroke:.6px {AMEIXA};padding:8px 0 14px">{cap}</div></div>'
def capa(foto,pos):
    return pg('rosa',f'''{duo(foto,0,0,1080,1350,pos,ROSE,.16)}
<div class="a" style="left:0;top:0;width:1080px;height:1350px;background:linear-gradient(180deg,rgba(247,217,212,.35),rgba(247,217,212,0) 30%,rgba(66,30,40,0) 75%,rgba(66,30,40,.35));z-index:4"></div>
{corner('@queridapsiquiatria',70,60)}{corner('arrasta pro lado →',590,60,'right')}
<div class="a P" style="left:60px;top:330px;width:380px;font-size:44px;line-height:1.02;color:{VINHO};letter-spacing:-.02em;z-index:9">Antes, ela era<br><b>chamada de</b><br><b>muitas</b> coisas.</div>
{polar('canela-fralda.png',700,140,290,320,'(rufem os tambores)',6)}
{hl([('hoje,',0),('ela tem',0),('nome.',1)],540,680)}
<div class="a P" style="left:0;top:1288px;width:1080px;text-align:center;font-size:22px;letter-spacing:.05em;color:{CREME};z-index:9">DRA MARIANA AQUINO | <b>PSIQUIATRIA INFANTIL</b></div>''',None)
C={1:capa('dra11.png','50% 50%'),2:capa('dra10.png','50% 50%')}
POST={'canela-capa-inspiracao':C}
