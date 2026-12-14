exec(open('/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/story.py').read().split("body=f'''")[0])
import subprocess
def tape(l,t,w,rot,c='rgba(209,220,204,.85)'):
    return f'<div class="a" style="left:{l}px;top:{t}px;width:{w}px;height:56px;background:{c};transform:rotate({rot}deg);z-index:11;box-shadow:0 2px 4px rgba(0,0,0,.06)"></div>'
def star(l,t,fs,c): return f'<div class="a C" style="left:{l}px;top:{t}px;font-size:{fs}px;color:{c};z-index:12">✦</div>'
body=f'''<div class="a C" style="left:0;top:330px;width:1080px;text-align:center;font-size:80px;color:{AMEIXA};-webkit-text-stroke:.9px {AMEIXA};z-index:9">dezembro também</div>
<div class="a Rb" style="left:0;top:450px;width:1080px;text-align:center;font-size:124px;line-height:1.02;color:{VINHO};-webkit-text-stroke:2.5px {VINHO};z-index:9">é feito disso</div>
{star(110,370,56,ROSE)}{star(930,560,44,AMEIXA)}
<div class="a" style="left:80px;top:740px;width:920px;background:#fff;padding:14px;border-radius:26px;transform:rotate(-2.5deg);box-shadow:0 24px 48px rgba(40,15,22,.22);z-index:10"><img src="{I}print-mae.png" style="width:100%;display:block;border-radius:16px"></div>
{tape(40,750,200,-35)}{tape(860,700,200,30,'rgba(244,195,190,.9)')}
<div class="a P" style="left:80px;top:1310px;width:920px;text-align:center;font-size:36px;line-height:1.4;color:{VINHO};z-index:9">Cada um tem seu tempo e seus desafios. Ver meus pacientes chegando ao ensino médio, se formando no inglês, conquistando o que um dia pareceu tão distante… <b>não existe gratificação maior.</b></div>
<div class="a C" style="left:0;top:1640px;width:1080px;text-align:center;font-size:72px;color:{AMEIXA};-webkit-text-stroke:.8px {AMEIXA};z-index:9">orgulho de cada um 💗</div>
{star(70,1655,40,ROSE)}{star(975,1645,48,AMEIXA)}'''
h=pg('rosa2',body,None).replace('id="post" style="','id="post" style="height:1920px;',1)
open(S+'pess1.html','w').write(h)
subprocess.run(['node',S+'shotstory.js',S+'pess1.html',S+'pess1.png'],check=True)
