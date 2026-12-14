exec(open('/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/story.py').read().split("body=f'''")[0])
import subprocess,sys
def arch(f,l,t,w,h,pos='50% 30%',rot=0):
    return f'<div class="a" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px;border-radius:{w//2}px {w//2}px 28px 28px;overflow:hidden;border:12px solid #fff;box-shadow:0 20px 40px rgba(40,15,22,.22);transform:rotate({rot}deg);z-index:6"><img src="{I}{f}" style="width:100%;height:100%;object-fit:cover;object-position:{pos}"></div>'
def hand(t,l,top,fs,c=None,rot=0,w=None,al='left'):
    c=c or AMEIXA
    return f'<div class="a C" style="left:{l}px;top:{top}px;{"width:"+str(w)+"px;" if w else "white-space:nowrap;"}text-align:{al};font-size:{fs}px;line-height:1.05;color:{c};-webkit-text-stroke:.9px {c};transform:rotate({rot}deg);z-index:12">{t}</div>'
def arrow(d,head,c=None,sw=6):
    c=c or AMEIXA
    return f'<svg class="a" style="left:0;top:0;z-index:11;overflow:visible" width="1080" height="1920"><path d="{d}" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/><path d="{head}" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def star(l,t,fs,c): return f'<div class="a C" style="left:{l}px;top:{t}px;font-size:{fs}px;color:{c};z-index:12">✦</div>'
body=f'''{star(150,260,50,ROSE)}{star(110,420,34,AMEIXA)}{star(900,120,40,AMEIXA)}
<div class="a" style="left:260px;top:170px;width:620px;background:#fff;padding:12px;border-radius:30px;transform:rotate(4deg);box-shadow:0 26px 50px rgba(40,15,22,.25);z-index:8"><img src="{I}fe-capa.png" style="width:100%;display:block;border-radius:20px"></div>
{arch('dra10-arco.png',60,1160,420,600,'50% 20%',-3)}
{hand('vem ler<br>comigo 💗',540,1100,88,AMEIXA,-3)}
{arrow('M610 1090 C 600 1030, 640 990, 700 985','M668 962 L 704 985 L 666 1004')}
{hand('faltas, sinais e o que<br>a família pode fazer',520,1310,56,ROSE,-2)}
<div class="a Rb" style="left:520px;top:1560px;width:500px;font-size:58px;line-height:1.05;color:{VINHO};-webkit-text-stroke:2px {VINHO};z-index:9;transform:rotate(-2deg)">um ano difícil<br>não define<br>uma criança.</div>
{arrow('M1010 1470 C 1040 1540, 1010 1600, 920 1615','M944 1586 L 918 1616 L 956 1634')}{star(990,1780,34,ROSE)}'''
h=pg('salvia',body,None).replace('id="post" style="','id="post" style="height:1920px;',1)
open(S+'share1.html','w').write(h)
subprocess.run(['node',S+'shotstory.js',S+'share1.html',S+'share1.png'],check=True)
