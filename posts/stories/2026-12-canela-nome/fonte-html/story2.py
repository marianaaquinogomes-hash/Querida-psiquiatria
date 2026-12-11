exec(open('/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/story.py').read().split("body=f'''")[0])
def circ(f,l,t,d,pos='50% 50%'):
    return f'<div class="a" style="left:{l}px;top:{t}px;width:{d}px;height:{d}px;border-radius:50%;overflow:hidden;border:14px solid {VINHO};box-shadow:0 0 0 12px {PESSEGO},0 20px 36px rgba(40,15,22,.25);z-index:8"><img src="{I}{f}" style="width:100%;height:100%;object-fit:cover;object-position:{pos}"></div>'
def arch(f,l,t,w,h,pos='50% 30%'):
    return f'<div class="a" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px;border-radius:{w//2}px {w//2}px 28px 28px;overflow:hidden;border:10px solid #fff;box-shadow:0 18px 36px rgba(40,15,22,.2);z-index:5"><img src="{I}{f}" style="width:100%;height:100%;object-fit:cover;object-position:{pos}"></div>'
FRASE='Canela tem cheiro de casa, de bolo no forno, de colo.<br><b>Um nome aconchegante para uma ovelhinha que só precisava ser acolhida.</b>'
FT=lambda c=VINHO: f'<div class="a P" style="left:0;top:1820px;width:1080px;text-align:center;font-size:24px;letter-spacing:.06em;color:{c};z-index:20">DRA MARIANA AQUINO&nbsp;|&nbsp;<b>PSIQUIATRIA INFANTIL</b></div>'
def hl(lines,l,top,fs=150):
    out=''
    for t,cur in lines:
        inner=f'<span class="C" style="font-size:{int(fs*1.15)}px;color:{AMEIXA};-webkit-text-stroke:1.2px {AMEIXA};letter-spacing:0">{t}</span>' if cur else t
        out+=f'<div style="display:inline-block;background:{PESSEGO};padding:0 22px 8px;margin-bottom:12px;line-height:1">{inner}</div><br>'
    return f'<div class="a Rb" style="left:{l}px;top:{top}px;font-size:{fs}px;color:{VINHO};-webkit-text-stroke:3px {VINHO};z-index:9">{out}</div>'
ST={}
# B: foto inteira + blocos destacados
ST['b-foto-inteira-blocos']=pg('rosa2',f'''<img class="a" src="{I}dra10.png" style="left:-160px;top:0;width:1400px;height:1920px;object-fit:cover;object-position:50% 50%;z-index:2;filter:saturate(.85) brightness(1.04)">
<div class="a" style="inset:0;width:1080px;height:1920px;background:linear-gradient(180deg,rgba(247,217,212,.45),rgba(247,217,212,0) 25%,rgba(66,30,40,0) 70%,rgba(66,30,40,.35));z-index:3"></div>
<div class="a P" style="left:70px;top:250px;width:420px;font-size:46px;line-height:1.05;color:{VINHO};z-index:9">Vocês<br><b>escolheram,</b><br>e o nome<br>dela é</div>
{polar('canela-fralda.png',700,230,280,320,'(rufem os tambores)',6)}
{hl([('Canela.',1)],470,1010,140)}
{box(FRASE,80,1330,920,'rgba(247,217,212,.94)',VINHO,38,36,'28px 44px','center',9)}{FT(CREME)}''',None)
# C: creme com dois arcos
ST['c-creme-dois-arcos']=pg('creme',f'''{reptext('ovelha negra · difícil · exagerada · a diferente ·',60,1700,960,3,26,.13)}
<div class="a P" style="left:0;top:260px;width:1080px;text-align:center;font-size:44px;color:{VINHO};z-index:9">o nome dela é</div>
{ads('Canela.',0,330,1080,200)}
{arch('dra10-arco.png',70,640,450,640,'50% 20%')}
{arch('canela-fralda.png',560,640,450,640,'50% 45%')}
{tag('escolhido por vocês',360,1250,PESSEGO,VINHO,40,-3)}
{box(FRASE,90,1370,900,AMEIXA,CREME,38,36,'28px 44px')}{FT()}''',None)
# D: foto inteira da Canela + selo da Dra
ST['d-foto-inteira-canela']=pg('rosa2',f'''<img class="a" src="{I}canela-fralda.png" style="left:-230px;top:0;width:1540px;height:1920px;object-fit:cover;z-index:2;filter:saturate(.9) brightness(1.04)">
<div class="a" style="left:0;top:0;width:1080px;height:1920px;background:{ROSE};mix-blend-mode:multiply;opacity:.12;z-index:3"></div>
<div class="a P" style="left:60px;top:260px;background:rgba(247,217,212,.94);border-radius:40px;padding:14px 34px 18px;font-size:44px;color:{VINHO};z-index:9">o nome dela é</div>
{circ('dra10-rosto.png',790,230,230,'50% 40%')}
{ads('Canela.',0,1150,1080,210)}
{box(FRASE,80,1420,920,'rgba(247,217,212,.94)',VINHO,38,36,'28px 44px','center',9)}{FT()}''',None)
# E: sálvia com nuvem vinho
ST['e-nuvem-salvia']=pg('salvia',f'''{cloud(40,240,1000,520)}
<div class="a P" style="left:0;top:330px;width:1080px;text-align:center;font-size:44px;color:{PESSEGO};z-index:9">o nome dela é</div>
<div class="a Rb" style="left:0;top:400px;width:1080px;text-align:center;font-size:200px;color:{CREME};-webkit-text-stroke:3px {CREME};z-index:9">Canela.</div>
<div class="a C" style="left:0;top:620px;width:1080px;text-align:center;font-size:58px;color:{PESSEGO};-webkit-text-stroke:.7px {PESSEGO};z-index:9">escolhido por vocês</div>
{arch('dra10-arco.png',80,830,430,600,'50% 20%')}
{sticker('canela-fralda.png',560,860,420,520,'50% 50%',4)}
{box(FRASE,90,1470,900,PESSEGO,VINHO,36,36,'26px 40px')}{FT()}''',None)
for k,h in ST.items():
    h=h.replace('id="post" style="','id="post" style="height:1920px;',1)
    open(S+f'st-{k}.html','w').write(h)
    subprocess.run(['node',S+'shotstory.js',S+f'st-{k}.html',S+f'st-{k}.png'],check=True)
from PIL import Image
ks=list(ST); W=Image.new('RGB',(4*432,768),'white')
for i,k in enumerate(ks): W.paste(Image.open(S+f'st-{k}.png').convert('RGB').resize((432,768)),(i*432,0))
W.save(S+'st-chk.png')
