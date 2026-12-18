exec(open('/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/s2share.py').read().split("\nbody=f'''")[0])
def cwm(t,fs,c=None): return cw(t,fs,c).replace('style="','style="margin-left:26px;',1)
body=f'''<div class="a P" style="left:0;top:170px;width:1080px;text-align:center;font-size:24px;letter-spacing:.06em;color:{CREME};z-index:20">DRA MARIANA AQUINO&nbsp;|&nbsp;<b>PSIQUIATRIA INFANTIL</b></div>
<div class="a P" style="left:0;top:250px;width:1080px;text-align:center;z-index:9"><span style="display:inline-block;background:{CREME};color:{VINHO};font-size:34px;font-weight:600;padding:8px 28px 12px;border-radius:6px;transform:rotate(-2deg);box-shadow:6px 6px 0 {AMEIXA}">capítulo novo da Canela 🎄</span></div>
<div class="a Rb" style="left:0;top:370px;width:1080px;text-align:center;font-size:96px;line-height:1.04;color:{CREME};-webkit-text-stroke:2.5px {CREME};z-index:9">o primeiro Natal<br>dela vem aí…</div>
{hand('e a família inteira<br>já quer segurar 👀',0,600,64,PESSEGO,-2,1080,'center')}
<div class="a" style="left:250px;top:800px;background:{CREME};padding:16px 16px 0;transform:rotate(-4deg);box-shadow:0 26px 50px rgba(0,0,0,.4);z-index:8"><div style="width:540px;height:540px;overflow:hidden;position:relative"><div style="width:100%;height:100%;background:url({I}cn-ceia.png) no-repeat;background-size:1400px auto;background-position:-690px -1010px"></div></div><div class="C" style="height:96px;text-align:center;font-size:52px;line-height:96px;color:{AMEIXA}">essa carinha diz tudo…</div></div>
{star(160,830,50,PESSEGO)}{star(880,1360,42,ROSE)}
{pillrow(['14 colos?','23 beijinhos?','0 cochilos?'],1500,36,AMEIXA,CREME,True,90,900)}
{hand('o que vai acontecer nessa ceia?<br>hoje, mais tarde, eu conto 💗',0,1610,56,PESSEGO,-2,1080,'center')}'''
h=pg('vinho',body,None).replace('id="post" style="','id="post" style="height:1920px;',1)
open(S+'nteaser.html','w').write(h)
subprocess.run(['node',S+'shotstory.js',S+'nteaser.html',S+'nteaser.png'],check=True)
