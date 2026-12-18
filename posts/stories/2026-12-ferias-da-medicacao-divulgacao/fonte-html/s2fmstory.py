exec(open('/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/s2share.py').read().split("\nbody=f'''")[0])
body=f'''<div class="a P" style="left:0;top:170px;width:1080px;text-align:center;font-size:24px;letter-spacing:.06em;color:{CREME};z-index:20">DRA MARIANA AQUINO&nbsp;|&nbsp;<b>PSIQUIATRIA INFANTIL</b></div>
<div class="a P" style="left:0;top:262px;width:1080px;text-align:center;font-size:38px;color:{CREME};z-index:9">uma pergunta que muita família me faz nas férias:</div>
<div class="a Rb" style="left:0;top:340px;width:1080px;text-align:center;font-size:104px;line-height:1.02;color:{CREME};-webkit-text-stroke:2.5px {CREME};z-index:9">“posso dar férias<br>pro{cw('remédio?',128,PESSEGO).replace('style="','style="margin-left:28px;',1)}”</div>
<div class="a P" style="left:140px;top:640px;width:800px;box-sizing:border-box;background:{CREME};color:{VINHO};border-radius:999px;padding:22px 40px;font-size:42px;text-align:center;z-index:9">a resposta é: <span style="display:inline-block;vertical-align:middle;width:330px;height:58px;border-radius:12px;background:repeating-linear-gradient(-45deg,{AMEIXA} 0 14px,{ROSE} 14px 28px)"></span></div>
{hand('spoiler: não é<br>sim nem não 👀',90,770,62,PESSEGO,-5)}
{star(560,770,44,PESSEGO)}
{arrow('M300 920 C 300 1010, 380 1060, 480 1080','M444 1048 L 484 1080 L 436 1098',PESSEGO)}
<div class="a" style="left:500px;top:900px;width:500px;background:#fff;padding:12px;border-radius:30px;transform:rotate(5deg);box-shadow:0 26px 50px rgba(0,0,0,.35);z-index:8"><img src="{I}fm-capa.png" style="width:100%;display:block;border-radius:20px"></div>
{hand('tem remédio que<br>pode pausar…<br>e tem remédio<br>que <u>não</u> pode.',50,1150,52,CREME,-3)}
{hand('a resposta completa<br>tá no carrossel 💗',0,1640,74,PESSEGO,-2,1080,'center')}
{star(80,1580,36,ROSE)}{star(960,1700,40,PESSEGO)}'''
h=pg('vinho',body,None).replace('id="post" style="','id="post" style="height:1920px;',1)
open(S+'fmstory.html','w').write(h)
subprocess.run(['node',S+'shotstory.js',S+'fmstory.html',S+'fmstory.png'],check=True)
