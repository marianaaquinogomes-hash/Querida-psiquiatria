exec(open('/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/s2share.py').read().split("\nbody=f'''")[0])
def etq(t,top,bg=None,fc=None,sh=None):
    bg=bg or CREME; fc=fc or VINHO; sh=sh or AMEIXA
    return f'<div class="a P" style="left:0;top:{top}px;width:1080px;text-align:center;z-index:9"><span style="display:inline-block;background:{bg};color:{fc};font-size:36px;font-weight:600;padding:8px 30px 12px;border-radius:6px;transform:rotate(-2deg);box-shadow:6px 6px 0 {sh}">{t}</span></div>'
def arco(f,l,t,w,h,pos):
    return f'<div class="a" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px;border-radius:{w//2}px {w//2}px 40px 40px;overflow:hidden;border:14px solid #fff;box-shadow:0 26px 50px rgba(40,15,22,.25);z-index:6"><img src="{I}{f}" style="width:100%;height:100%;object-fit:cover;object-position:{pos}"></div>'
def render(bg,body,out):
    h=pg(bg,body,None).replace('id="post" style="','id="post" style="height:1920px;',1)
    open(S+out+'.html','w').write(h); subprocess.run(['node',S+'shotstory.js',S+out+'.html',S+out+'.png'],check=True)
b1=f'''<div class="a P" style="left:0;top:170px;width:1080px;text-align:center;font-size:24px;letter-spacing:.06em;color:{VINHO};z-index:20">DRA MARIANA AQUINO&nbsp;|&nbsp;<b>PSIQUIATRIA INFANTIL</b></div>
{hand('toda sexta tem um cheirinho<br>de Canela por aqui ♡',0,240,54,AMEIXA,-2,1080,'center')}
{etq('e hoje tem Canela em dobro 🎄',410)}
<div class="a P" style="left:0;top:520px;width:1080px;text-align:center;font-size:30px;font-weight:700;letter-spacing:.14em;color:{ROSE};z-index:9">POST 1 DE 2</div>
<div class="a Rb" style="left:0;top:570px;width:1080px;text-align:center;font-size:96px;line-height:1.02;color:{VINHO};z-index:9">o primeiro<br>Natal dela</div>
{arco('cn-ceia.png',90,810,660,700,'50% 70%')}
{hand('essa<br>carinha<br>já diz<br>muito…',790,1200,54,VINHO,4)}
{arrow('M790 1215 C 740 1195, 670 1215, 600 1255','M612 1218 L 597 1258 L 640 1260',VINHO,5)}
{star(800,860,52,AMEIXA)}{star(940,1000,38,ROSE)}
{hand('ceia com recém-nascido: o recado<br>que a família inteira precisa ler 👀',0,1560,50,AMEIXA,-1,1080,'center')}
<div class="a P" style="left:0;top:1720px;width:1080px;text-align:center;font-size:30px;color:{VINHO};opacity:.75;z-index:9">toque para continuar →</div>'''
render('rosa',b1,'duplo1')
b2=f'''{etq('e tem mais… 👀',230,PESSEGO,VINHO,CREME)}
<div class="a P" style="left:0;top:340px;width:1080px;text-align:center;font-size:30px;font-weight:700;letter-spacing:.14em;color:{PESSEGO};z-index:9">POST 2 DE 2</div>
<div class="a Rb" style="left:0;top:390px;width:1080px;text-align:center;font-size:92px;line-height:1.02;color:{CREME};-webkit-text-stroke:2.5px {CREME};z-index:9">o choro do<br>fim de tarde</div>
{arco('cc-choro.png',90,630,660,720,'50% 75%')}
{hand('todo dia,<br>no mesmo<br>horário…',790,960,54,PESSEGO,4)}
{arrow('M800 980 C 740 960, 650 980, 575 1030','M588 990 L 572 1032 L 615 1036',PESSEGO,5)}
{star(810,690,52,PESSEGO)}{star(950,820,36,ROSE)}
{hand('por que o choro do bebê chega no auge<br>no fim da tarde e à noite?',0,1400,50,PESSEGO,-1,1080,'center')}
<div class="a Rb" style="left:0;top:1540px;width:1080px;text-align:center;font-size:60px;color:{CREME};-webkit-text-stroke:2px {CREME};z-index:9">hoje, mais tarde, eu conto 💗</div>
<div class="a" style="left:0;top:1680px;width:1080px;display:flex;justify-content:center;align-items:center;gap:22px;z-index:12"><img src="file://{S}simbolo.png" style="height:56px;filter:brightness(0) invert(.93) sepia(.15)"><div class="P" style="font-size:24px;line-height:1.35;color:{CREME}"><b>Dra. Mariana Aquino</b><br>Psiquiatria Infantil<br>CRM 52-1253247</div></div>'''
render('vinho',b2,'duplo2')
