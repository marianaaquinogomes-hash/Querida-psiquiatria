exec(open('/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/s2.py').read())
import math,subprocess
def ads(t,l,top,w,fs,al='center'):
    sh=','.join(f'{10*math.cos(a*math.pi/12):.1f}px {10*math.sin(a*math.pi/12):.1f}px 0 {VINHO}' for a in range(24))
    return f'<div class="a Rb" style="left:{l}px;top:{top}px;width:{w}px;text-align:{al};font-size:{fs}px;line-height:1;color:{CREME};-webkit-text-stroke:0;text-shadow:{sh},0 18px 0 {VINHO},0 22px 0 {PESSEGO};z-index:9">{t}</div>'
def polar(f,l,t,w,h,cap,rot):
    return f'<div class="a" style="left:{l}px;top:{t}px;background:{CREME};padding:14px 14px 0;transform:rotate({rot}deg);box-shadow:0 18px 36px rgba(40,15,22,.25);z-index:8"><div style="width:{w}px;height:{h}px;overflow:hidden"><img src="{I}{f}" style="width:100%;height:100%;object-fit:cover;object-position:50% 50%"></div><div class="C" style="width:{w}px;white-space:nowrap;text-align:center;font-size:34px;color:{AMEIXA};-webkit-text-stroke:.6px {AMEIXA};padding:8px 0 14px">{cap}</div></div>'
body=f'''<img class="a" src="{I}dra10.png" style="left:-80px;top:470px;width:1240px;height:1550px;object-fit:cover;object-position:50% 30%;z-index:2;filter:saturate(.85) brightness(1.04)">
<div class="a" style="left:-80px;top:470px;width:1240px;height:1550px;background:{ROSE};mix-blend-mode:multiply;opacity:.14;z-index:3"></div>
<div class="a" style="left:0;top:420px;width:1080px;height:420px;background:linear-gradient(180deg,#F7D9D4 15%,rgba(247,217,212,0));z-index:4"></div>
<div class="a" style="left:0;top:0;width:1080px;height:520px;background:#F7D9D4;z-index:1"></div>
<div class="a P" style="left:0;top:250px;width:1080px;text-align:center;font-size:44px;color:{VINHO};z-index:9">o nome dela é</div>
{ads('Canela.',0,320,1080,210)}
{polar('canela-fralda.png',690,610,280,320,'escolhido por vocês',6)}
{box('Canela tem cheiro de casa, de bolo no forno, de colo.<br><b>Um nome aconchegante para uma ovelhinha que só precisava ser acolhida.</b>',90,1400,900,'rgba(244,195,190,.95)',VINHO,40,36,'30px 46px','center',9)}
<div class="a P" style="left:0;top:1820px;width:1080px;text-align:center;font-size:24px;letter-spacing:.06em;color:{CREME};z-index:20">DRA MARIANA AQUINO&nbsp;|&nbsp;<b>PSIQUIATRIA INFANTIL</b></div>'''
h=pg('rosa2',body,None).replace('id="post" style="','id="post" style="height:1920px;',1)
open(S+'story-canela.html','w').write(h)
subprocess.run(['node',S+'shotstory.js',S+'story-canela.html',S+'story-canela.png'],check=True)
