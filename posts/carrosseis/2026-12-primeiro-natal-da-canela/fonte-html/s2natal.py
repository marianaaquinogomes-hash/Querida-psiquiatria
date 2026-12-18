exec(open('/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/s2choro.py').read().split("\nQ={}")[0])
def item(ic,tt,l,top,w=900,bg='#fff'):
    return f'<div class="a P" style="left:{l}px;top:{top}px;width:{w}px;box-sizing:border-box;background:{bg};border-radius:30px;padding:22px 32px;display:flex;gap:24px;align-items:center;font-size:32px;line-height:1.25;box-shadow:0 10px 22px rgba(40,15,22,.07);z-index:8"><span style="font-size:46px">{ic}</span><span>{tt}</span></div>'
def linha(n,t):
    return f'<div style="display:flex;align-items:baseline;gap:22px;padding:22px 0;border-bottom:3px dotted #D9C3BE"><span class="Rb" style="flex:none;width:130px;text-align:right;font-size:72px;color:{AMEIXA};-webkit-text-stroke:2px {AMEIXA}">{n}</span><span class="P" style="font-size:36px">{t}</span></div>'
Q={}
Q[1]=pg('rosa',f'''{bleed('cn-ceia.png','50% 100%')}
{fade(0,520,'rgba(226,160,160,.55)')}
<div class="a P" style="left:0;top:100px;width:1080px;text-align:center;font-size:40px;color:{VINHO};z-index:9">o primeiro Natal está chegando 🎄</div>
{ads('ela vai passar<br>de colo em colo',0,160,1080,96)}
<div class="a C" style="left:0;top:362px;width:1080px;text-align:center;font-size:52px;color:{VINHO};-webkit-text-stroke:.9px {VINHO};z-index:9">e ninguém vai perguntar se ela quer.</div>''','top')
Q[2]=pg('creme',f'''<div class="a P" style="left:0;top:150px;width:1080px;text-align:center;font-size:40px;z-index:9">A noite da Canela</div>
<div class="a Rb" style="left:0;top:205px;width:1080px;text-align:center;font-size:96px;z-index:8">em{cwm('números',120)}</div>
{tag('previsão 🔮',760,180,PESSEGO,VINHO,30,8)}
<div class="a" style="left:150px;top:440px;width:780px;box-sizing:border-box;background:#fff;padding:30px 50px 40px;border-radius:12px;box-shadow:0 20px 40px rgba(40,15,22,.1);transform:rotate(-1.5deg);z-index:8">
{linha('14','colos diferentes')}{linha('23','beijinhos na bochecha')}{linha('1','tio com perfume forte')}{linha('8','flashes de celular')}{linha('0','cochilos').replace('border-bottom:3px dotted #D9C3BE','border-bottom:none')}</div>
<div class="a" style="left:150px;top:1060px;width:780px;height:24px;background:radial-gradient(circle at 12px 0,transparent 12px,#fff 13px) repeat-x;background-size:24px 24px;transform:rotate(-1.5deg);z-index:7;opacity:0"></div>''')
Q[3]=pg('vinho',f'''<div class="a P" style="left:90px;top:170px;width:900px;font-size:38px;line-height:1.3;color:{CREME};z-index:9">Para quem chegou ao mundo há três semanas, o Natal vai ser:</div>
<div class="a Rb" style="left:90px;top:330px;width:900px;line-height:1.08;color:{CREME};-webkit-text-stroke:2.5px {CREME};z-index:9">
<div style="font-size:64px">luz demais,</div><div style="font-size:76px">barulho demais,</div><div style="font-size:88px">cheiro demais,</div><div style="font-size:100px">gente demais</div></div>
<div class="a C" style="left:0;top:880px;width:1080px;text-align:center;font-size:84px;line-height:1.1;color:{PESSEGO};-webkit-text-stroke:.9px {PESSEGO};z-index:9">e colo conhecido<br>de menos.</div>''')
Q[4]=pg('salvia',f'''<div class="a Rb" style="left:90px;top:180px;width:900px;font-size:72px;line-height:1.05;z-index:8">Quando o bebê fica<br>{cw('superestimulado',96)}, ele:</div>
{item('😭','chora mais e é difícil de acalmar',90,450)}
{item('🙈','vira o rosto, se agita, arqueia o corpo',90,580)}
{item('🌙','demora para dormir (mesmo exausto)',90,710)}
<div class="a Rb" style="left:0;top:900px;width:1080px;text-align:center;font-size:84px;z-index:8">Não é manha.</div>
<div class="a C" style="left:0;top:1010px;width:1080px;text-align:center;font-size:66px;color:{AMEIXA};-webkit-text-stroke:.8px {AMEIXA};z-index:9">é o corpinho dela pedindo pausa.</div>''')
Q[5]=pg('rosa',f'''{bleed('cn-pais.png','50% 100%')}
{fade(1170,180,'rgba(240,235,231,.92)',True)}
{fade(0,560,'rgba(226,160,160,.6)')}
<div class="a P" style="left:70px;top:110px;width:640px;font-size:36px;line-height:1.25;color:{VINHO};z-index:9">E os pais vão ficar no meio: entre o <b>“deixa eu segurar”</b> e o <b>“que exagero”</b>.</div>
<div class="a P" style="left:70px;top:270px;width:600px;box-sizing:border-box;background:{CREME};color:{VINHO};border-radius:34px;padding:22px 30px;font-size:30px;line-height:1.25;box-shadow:0 14px 30px rgba(40,15,22,.15);transform:rotate(-1.5deg);z-index:9"><b>Vocês podem pedir:</b> mãos lavadas, sem beijo no rosto, e quem está gripado espera para pegar.</div>
<div class="a C" style="left:640px;top:190px;font-size:62px;line-height:1.05;color:{VINHO};-webkit-text-stroke:.9px {VINHO};transform:rotate(-5deg);z-index:9;width:400px;text-align:center">dizer não<br>também é cuidar.</div>''')
Q[6]=pg('creme',f'''<div class="a Rb" style="left:0;top:180px;width:1080px;text-align:center;font-size:74px;white-space:nowrap;z-index:8">Combinados que{cwm('ajudam',94)}</div>
{item('🤫','Um quarto silencioso para as pausas',90,330)}
{item('⏰','Um horário para ir embora (e tudo bem cumprir)',90,460)}
{item('🙋','Um adulto “porta-voz” para dizer não por vocês',90,590)}
<div class="a P" style="left:90px;top:760px;font-size:26px;font-weight:700;letter-spacing:.1em;color:{ROSE};z-index:9">💬 FRASE PRONTA:</div>
{box('“Ela já está cansadinha, vamos deixar ela descansar um pouco?”',90,810,900,PESSEGO,VINHO,40,38,'30px 44px','left',9,'border-radius:38px 38px 38px 8px')}''')
Q[7]=pg('salvia',f'''<div class="a Rb" style="left:0;top:180px;width:1080px;text-align:center;font-size:84px;line-height:1.04;z-index:8">Feliz primeiro<br>Natal,{cwm('Canela',110)} 🎄</div>
<div class="a" style="left:400px;top:430px;width:280px;height:280px;border-radius:50%;overflow:hidden;border:12px solid #fff;box-shadow:0 18px 36px rgba(40,15,22,.2);z-index:8"><div style="width:100%;height:100%;background:url({I}cn-pais.png) no-repeat;background-size:1047px auto;background-position:-300px -790px"></div></div>
{T('E para você que vai viver um Natal diferente este ano:',140,770,800,36,None,'center')}
<div class="a C" style="left:0;top:880px;width:1080px;text-align:center;font-size:76px;color:{AMEIXA};-webkit-text-stroke:.9px {AMEIXA};z-index:9">tudo bem ir embora cedo.</div>
<div class="a P" style="left:0;top:1020px;width:1080px;display:flex;justify-content:center;z-index:12"><span style="background:{AMEIXA};color:{CREME};font-size:32px;padding:18px 44px;border-radius:999px;box-shadow:0 12px 24px rgba(40,15,22,.2)">📲 manda para quem vai receber visitas</span></div>
<div class="a" style="left:0;top:1130px;width:1080px;display:flex;justify-content:center;align-items:center;gap:24px;z-index:12"><img src="file://{S}simbolo.png" style="height:58px"><div class="P" style="font-size:24px;line-height:1.35;color:{VINHO}"><b>Dra. Mariana Aquino</b><br>Psiquiatria Infantil<br>CRM 52-1253247</div></div>''',None)
POST={'natal-canela':Q}
