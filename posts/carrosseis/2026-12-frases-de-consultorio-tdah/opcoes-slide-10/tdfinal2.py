S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
src=open(S+'tdfinal.py').read(); exec(src[:src.index('V={}')])
V={}
def bolha(html,l,t,w,rot=0,bg='#fff'):
    return f'<div class="a" style="left:{l}px;top:{t}px;width:{w}px;background:{bg};border-radius:28px;padding:22px 26px;box-shadow:0 12px 30px rgba(66,30,40,.16);transform:rotate({rot}deg)">{html}</div>'
# 6: post do Instagram + comentários
V['f']=pg('creme',f'''{HDR}
<div class="a" style="left:80px;right:80px;top:140px">{CONF(fs=58)}{TIT(fs=66)}</div>
<div class="a" style="left:80px;top:440px;width:440px;background:#fff;border-radius:26px;box-shadow:0 14px 34px rgba(66,30,40,.16);padding:18px 18px 20px">
 <div style="display:flex;align-items:center;gap:12px;margin-bottom:14px"><div style="width:52px;height:52px;border-radius:50%;background:url(file://{S}perfil.png) 50% 50%/cover;border:2px solid {ROSE}"></div><div class="P" style="font-size:21px;font-weight:700;color:#262626">queridapsiquiatria</div></div>
 <div style="width:404px;height:606px;border-radius:14px;overflow:hidden"><img src="{FOTO}" style="width:100%;height:100%;object-fit:cover;{FLT}"></div>
 <div style="display:flex;gap:16px;margin-top:14px">{heart}<svg viewBox="0 0 24 24" style="width:34px;height:34px"><path d="M21 11.5a8.4 8.4 0 0 1-12.6 7.3L3 20l1.3-5A8.4 8.4 0 1 1 21 11.5z" fill="none" stroke="#555" stroke-width="1.8"/></svg></div></div>
{bolha(COM(fs=25),560,500,440,-2)}
{bolha(AVAL(fs=25,m=0),580,720,420,1.5,'#fbe6e2')}
<div class="a" style="left:560px;width:450px;top:950px;display:flex;flex-direction:column;align-items:center">{PIL(0)}{ASS(m=22)}{LG(180,16)}</div>
{sp('right:70px;top:420px',PESSEGO,54)}''')
# 7: fundo dividido rosa/creme, foto oval na divisa
V['g']=pg('creme',f'''<div class="a" style="left:0;right:0;top:0;height:640px;background:{PESSEGO};opacity:.75"></div>{HDR}
<div class="a" style="left:80px;width:520px;top:150px">{CONF()}{TIT(fs=66)}</div>
<div class="a" style="left:640px;top:250px;width:370px;height:555px;border-radius:50%;background:{ROSE};transform:translate(14px,14px)"></div>
{foto(640,250,370,rad='50%',extra='border:8px solid #fff')}
<div class="a" style="left:80px;width:520px;top:690px">{COM(fs=28)}{AVAL(fs=28,m=26)}</div>
<div class="a" style="left:80px;right:80px;top:1010px;display:flex;flex-direction:column;align-items:center">{PIL(0,'font-size:28px;padding:10px 34px 14px')}{ASS(m=22)}{LG(190,16)}</div>
{sp('left:560px;top:560px',SALVIA,46)}{sp('right:60px;top:180px',CREME,56)}''')
# 8: pílulas inclinadas + foto grande
V['h']=pg('rosa',f'''{HDR}
{foto(580,170,440,rad='34px',extra='border:8px solid #fff;box-shadow:0 14px 34px rgba(66,30,40,.18)')}
<div class="a" style="left:60px;width:480px;top:170px">{CONF(fs=58)}{TIT(fs=56)}{TRACO()}</div>
<div class="a pil" style="left:50px;top:560px;font-size:27px;padding:10px 28px 14px;background:#fff;color:{VINHO};transform:rotate(-3deg);white-space:nowrap"><b>Conta aqui nos comentários!</b></div>
<div class="a pil" style="left:90px;top:650px;font-size:21px;padding:9px 22px 13px;background:{SALVIA};color:{VINHO};transform:rotate(2deg);white-space:nowrap;font-style:italic">sem julgamento, eu também já ouvi todas</div>
<div class="a" style="left:70px;width:420px;top:770px">{AVAL(VINHO,27,0)}</div>
<div class="a pil" style="left:60px;top:940px;font-size:26px;padding:10px 30px 14px;transform:rotate(-2deg);white-space:nowrap">O link para agendar está na bio</div>
<div class="a" style="left:560px;width:480px;top:1000px;display:flex;flex-direction:column;align-items:center">{ASS(m=0)}{LG(180,14)}</div>
{sp('left:440px;top:1120px',CREME,50)}''')
# 9: folha de caderno com fita
LINHAS=''.join(f'<div style="position:absolute;left:0;right:0;top:{y}px;height:2px;background:rgba(179,105,120,.18)"></div>' for y in range(120,1000,52))
V['i']=pg('rosa',f'''{HDR}
<div class="a" style="left:70px;right:70px;top:140px;bottom:200px;background:#fdfbf7;border-radius:10px;box-shadow:0 14px 34px rgba(66,30,40,.15);transform:rotate(-1deg);overflow:hidden">{LINHAS}<div style="position:absolute;left:70px;top:0;bottom:0;width:2px;background:rgba(179,105,120,.45)"></div></div>
<div class="a" style="left:160px;right:110px;top:180px">{CONF(fs=56)}{TIT(fs=60)}</div>
{foto(600,440,360,rad='6px',extra='border:10px solid #fff;box-shadow:0 8px 20px rgba(66,30,40,.18);transform:rotate(3deg)')}
<div class="a" style="left:680px;top:415px;width:150px;height:44px;background:{SALVIA};opacity:.9;transform:rotate(-6deg)"></div>
<div class="a" style="left:160px;width:410px;top:470px">{COM(fs=26)}{AVAL(fs=26,m=24)}{PIL(28,'font-size:22px')}</div>
<div class="a" style="left:140px;right:140px;top:1040px;text-align:center">{ASS(m=0)}</div>
<div class="a" style="left:0;right:0;bottom:50px;display:flex;justify-content:center">{LG(190,0)}</div>''')
# 10: foto em selo serrilhado, título embaixo
V['j']=pg('creme',f'''{HDR}
<div class="a" style="left:345px;top:120px;width:390px;height:560px;background:#fff;-webkit-mask:radial-gradient(circle 12px at 12px 12px,transparent 11px,#000 12px) -12px -12px/32px 32px;transform:rotate(-2deg);filter:drop-shadow(0 10px 20px rgba(66,30,40,.18))"></div>
{foto(380,150,320,rad='4px',extra='transform:rotate(-2deg)')}
<div class="a" style="left:150px;top:560px;transform:rotate(-8deg)">{CONF(fs=56)}</div>
<div class="a" style="left:70px;right:70px;top:690px;text-align:center">{TIT(fs=60)}</div>
<div class="a" style="left:80px;width:440px;top:880px">{COM(fs=25)}</div>
<div class="a" style="left:560px;width:440px;top:880px">{AVAL(fs=25,m=0)}</div>
<div class="a" style="left:80px;right:80px;top:1050px;display:flex;flex-direction:column;align-items:center">{PIL(0,'font-size:26px;padding:10px 30px 14px')}{ASS(m=16)}{LG(170,10)}</div>
{sp('left:780px;top:170px',PESSEGO,60)}{sp('left:260px;top:300px',SALVIA,40)}''')
for k,v in V.items(): open(S+f'td/f10{k}.html','w').write(v)
