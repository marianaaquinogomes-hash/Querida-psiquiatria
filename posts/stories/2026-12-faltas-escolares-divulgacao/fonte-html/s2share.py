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
body=f'''{hand('um ano difícil<br>não define<br>uma criança.',36,160,66,AMEIXA,-4)}
{star(330,110,44,ROSE)}{star(40,470,32,AMEIXA)}
{arrow('M200 500 C 200 600, 250 660, 380 690','M346 652 L 384 690 L 334 706')}
<div class="a" style="left:410px;top:230px;width:600px;background:#fff;padding:12px;border-radius:30px;transform:rotate(4deg);box-shadow:0 26px 50px rgba(40,15,22,.25);z-index:8"><img src="{I}fe-capa.png" style="width:100%;display:block;border-radius:20px"></div>
{arch('dra10-arco.png',60,1160,420,600,'50% 20%',-3)}
{hand('vem ler<br>comigo 💗',540,1180,92,AMEIXA,-3)}
{arrow('M620 1170 C 610 1090, 650 1040, 720 1030','M688 1008 L 724 1030 L 686 1050')}
{hand('faltas, sinais<br>e o que a família<br>pode fazer',540,1440,60,ROSE,-2)}
{star(990,1780,34,ROSE)}'''
h=pg('salvia',body,None).replace('id="post" style="','id="post" style="height:1920px;',1)
open(S+'share1.html','w').write(h)
subprocess.run(['node',S+'shotstory.js',S+'share1.html',S+'share1.png'],check=True)
