exec(open('/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/s2share.py').read().split("\nbody=f'''")[0])
body=f'''<div class="a P" style="left:0;top:170px;width:1080px;text-align:center;font-size:24px;letter-spacing:.06em;color:{VINHO};z-index:20">DRA MARIANA AQUINO&nbsp;|&nbsp;<b>PSIQUIATRIA INFANTIL</b></div>
{hand('toda sexta tem um cheirinho<br>de Canela por aqui ♡',0,240,54,AMEIXA,-2,1080,'center')}
<div class="a P" style="left:0;top:410px;width:1080px;text-align:center;z-index:9"><span style="display:inline-block;background:{CREME};color:{VINHO};font-size:36px;font-weight:600;padding:8px 30px 12px;border-radius:6px;transform:rotate(-2deg);box-shadow:6px 6px 0 {AMEIXA}">e a de hoje é especial 🎄</span></div>
<div class="a Rb" style="left:0;top:510px;width:1080px;text-align:center;font-size:100px;line-height:1.02;color:{VINHO};z-index:9">o primeiro<br>Natal dela</div>
<div class="a" style="left:90px;top:770px;width:660px;height:740px;border-radius:330px 330px 40px 40px;overflow:hidden;border:14px solid #fff;box-shadow:0 26px 50px rgba(40,15,22,.25);z-index:6"><img src="{I}cn-ceia.png" style="width:100%;height:100%;object-fit:cover;object-position:50% 70%"></div>
{hand('essa<br>carinha<br>já diz<br>muito…',790,1180,54,VINHO,4)}
{arrow('M790 1190 C 740 1170, 670 1190, 600 1235','M612 1198 L 597 1238 L 640 1240',VINHO,5)}
{star(800,820,52,AMEIXA)}{star(940,960,38,ROSE)}
{hand('o que será que vai acontecer nessa ceia?',0,1560,52,AMEIXA,-1,1080,'center')}
<div class="a Rb" style="left:0;top:1640px;width:1080px;text-align:center;font-size:62px;color:{VINHO};z-index:9">hoje, mais tarde, eu conto 💗</div>'''
h=pg('rosa',body,None).replace('id="post" style="','id="post" style="height:1920px;',1)
open(S+'nteaser2.html','w').write(h)
subprocess.run(['node',S+'shotstory.js',S+'nteaser2.html',S+'nteaser2b.png'],check=True)
