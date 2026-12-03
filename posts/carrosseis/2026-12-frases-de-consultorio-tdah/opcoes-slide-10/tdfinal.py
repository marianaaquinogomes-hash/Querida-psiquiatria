import re
S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
src=open(S+'tdah.py').read(); exec(src[:src.index('def frase(')])
FOTO='file://'+S+'capas/sofa.jpg'
FLT='filter:saturate(.95) sepia(.06) brightness(1.05)'
def pg(cls,body): return re.sub(r'<div class="rod"[^>]*>.*?</div>','',page(cls,body))
def foto(l,t,w,rad='30px',extra=''): 
    h=round(w*1.5)
    return f'<div class="ph" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px;border-radius:{rad};{extra}"><img src="{FOTO}" style="object-fit:cover;{FLT}"></div>'
CONF=lambda c=AMEIXA,fs=62:f'<div class="C" style="font-size:{fs}px;color:{c};-webkit-text-stroke:1px {c}">confessa…</div>'
TIT=lambda c=VINHO,fs=74:f'<div class="R" style="font-size:{fs}px;line-height:1.04;color:{c};-webkit-text-stroke:1.4px {c};margin-top:6px">Qual dessas frases já morou aí na sua casa?</div>'
TRACO=lambda m='16px 0 0':f'<svg viewBox="0 0 300 14" style="width:240px;height:14px;margin:{m}"><path d="M4 9 C 70 3, 150 12, 296 5" fill="none" stroke="{SALVIA}" stroke-width="8" stroke-linecap="round"/></svg>'
COM=lambda c='#3f3536',fs=28:f'<div class="P" style="font-size:{fs}px;line-height:1.4;color:{c}"><b>Conta aqui nos comentários!</b><br><span style="font-style:italic">(sem julgamento, eu também já ouvi todas)</span></div>'
AVAL=lambda c='#3f3536',fs=27,m=24:f'<div class="P" style="font-size:{fs}px;line-height:1.4;color:{c};margin-top:{m}px">Se alguma delas pesa no dia a dia do seu filho, <b>vale uma avaliação com calma.</b></div>'
PIL=lambda m=26,st='':f'<div class="pil" style="font-size:24px;padding:8px 22px 12px;margin-top:{m}px;display:inline-block;white-space:nowrap;{st}">O link para agendar está na bio</div>'
ASS=lambda c=AMEIXA,m=24:f'<div class="C" style="font-size:34px;color:{c};-webkit-text-stroke:.5px {c};margin-top:{m}px;white-space:nowrap">com carinho, Dra. Mariana</div>'
LG=lambda w=200,m=20:f'<img src="{LOGO}" style="width:{w}px;margin-top:{m}px;display:block">'
V={}
# A: atual corrigida
V['a']=pg('creme',f'''{HDR}
<div class="a" style="left:80px;right:80px;top:140px">{CONF()}{TIT()}{TRACO()}</div>
<div class="a" style="left:80px;top:470px;width:470px;height:705px;border-radius:30px;background:{PESSEGO};transform:translate(18px,18px) rotate(1.5deg)"></div>
{foto(80,470,470,extra='border:8px solid #fff;box-shadow:0 10px 30px rgba(66,30,40,.15)')}
<div class="a" style="left:610px;width:410px;top:560px;display:flex;flex-direction:column;align-items:flex-start">
 {COM()}{AVAL()}{PIL()}{ASS()}<div style="align-self:stretch;display:flex;justify-content:center">{LG()}</div></div>
{sp('right:90px;top:430px',PESSEGO,60)}{sp('right:170px;top:480px',SALVIA,30)}''')
# B: tudo centralizado, foto em arco no meio
V['b']=pg('rosa',f'''{HDR}
<div class="a" style="left:60px;right:60px;top:130px;text-align:center">{CONF(fs=56)}{TIT(fs=64)}</div>
<div class="a" style="left:375px;top:410px;width:330px;height:495px;border-radius:165px 165px 26px 26px;background:{VINHO};transform:translate(14px,14px)"></div>
{foto(375,410,330,rad='165px 165px 26px 26px',extra='border:7px solid #fff')}
{sp('left:250px;top:450px',CREME,56)}{sp('right:260px;top:800px',SALVIA,40)}
<div class="a" style="left:110px;right:110px;top:935px;text-align:center;display:flex;flex-direction:column;align-items:center">
 {COM(fs=26)}{AVAL(fs=26,m=14)}{PIL(m=20)}{ASS(m=16)}{LG(170,10)}</div>''')
# C: polaroid inclinada com fita, texto à esquerda
V['c']=pg('creme',f'''{HDR}
<div class="a" style="left:80px;width:490px;top:190px">{CONF()}{TIT(fs=68)}{TRACO()}
 <div style="margin-top:36px">{COM(fs=29)}</div>{AVAL(fs=29,m=28)}</div>
<div class="a" style="left:600px;top:250px;width:410px;padding:20px 20px 90px;background:#fff;box-shadow:0 14px 34px rgba(66,30,40,.2);transform:rotate(3deg)">
 <div style="position:relative;width:370px;height:555px;overflow:hidden"><img src="{FOTO}" style="width:100%;height:100%;object-fit:cover;{FLT}"></div>
 <div class="C" style="position:absolute;left:0;right:0;bottom:24px;text-align:center;font-size:30px;white-space:nowrap;color:{AMEIXA}">com carinho, Dra. Mariana</div></div>
<div class="a" style="left:740px;top:228px;width:150px;height:44px;background:{SALVIA};opacity:.9;transform:rotate(-4deg)"></div>
<div class="a" style="left:80px;right:80px;top:1010px;display:flex;flex-direction:column;align-items:center">{PIL(0,'font-size:28px;padding:10px 34px 14px')}{LG(190,30)}</div>
{sp('left:90px;top:960px',PESSEGO,50)}''')
# D: fundo vinho, foto grande à direita sangrando
V['d']=pg('vinho',f'''
<div class="a P" style="left:60px;top:46px;font-size:21px;letter-spacing:.1em;color:{PESSEGO};line-height:1.3"><span style="opacity:.85">DRA. MARIANA AQUINO</span><br><b>PSIQUIATRIA INFANTIL</b></div>
{foto(560,170,460,rad='230px 230px 30px 30px',extra=f'border:8px solid {PESSEGO}')}
<div class="a" style="left:70px;width:470px;top:200px">{CONF(PESSEGO,60)}{TIT(CREME,64)}{TRACO('18px 0 0')}
 <div style="margin-top:28px">{COM(CREME,26)}</div>{AVAL(CREME,26)}</div>
<div class="a" style="left:60px;right:60px;top:1000px;display:flex;flex-direction:column;align-items:center">
 <div class="pil" style="font-size:28px;padding:10px 34px 14px;background:{PESSEGO};color:{VINHO};white-space:nowrap">O link para agendar está na bio</div>
 {ASS(PESSEGO,22)}
 <div style="margin-top:16px;background:{CREME};border-radius:20px;padding:12px 26px">{LG(170,0)}</div></div>
{sp('left:520px;top:150px',PESSEGO,56)}{sp('right:60px;top:900px',SALVIA,36)}''')
# E: bilhete — cartão creme sobre rosa
V['e']=pg('rosa',f'''{HDR}
<div class="a" style="left:60px;right:60px;top:150px;bottom:230px;background:#fbf8f3;border-radius:34px;box-shadow:0 16px 40px rgba(66,30,40,.15)"></div>
<div class="a" style="left:110px;right:110px;top:195px;text-align:center">{CONF(fs=54)}{TIT(fs=60)}</div>
{foto(110,430,380,rad='24px')}
<div class="a" style="left:530px;right:110px;top:470px">{COM(fs=27)}{AVAL(fs=27,m=24)}{PIL(28)}</div>
<div class="a" style="left:530px;right:110px;top:930px;border-top:2px dashed {ROSE};padding-top:18px">{ASS(m=0)}</div>
<div class="a" style="left:0;right:0;bottom:55px;display:flex;justify-content:center">{LG(190,0)}</div>
{sp('right:80px;top:120px',CREME,60)}{sp('left:40px;bottom:250px',SALVIA,40)}''')
for k,v in V.items(): open(S+f'td/f10{k}.html','w').write(v)
