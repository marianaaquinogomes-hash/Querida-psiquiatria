exec(open('/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/s2choro.py').read().split("\nQ={}")[0])
def item(ic,tt,l,top,w=900,bg='#fff'):
    return f'<div class="a P" style="left:{l}px;top:{top}px;width:{w}px;box-sizing:border-box;background:{bg};border-radius:30px;padding:22px 32px;display:flex;gap:24px;align-items:center;font-size:32px;line-height:1.25;box-shadow:0 10px 22px rgba(40,15,22,.07);z-index:8"><span style="font-size:46px">{ic}</span><span>{tt}</span></div>'
def linha(n,t):
    return f'<div style="display:flex;align-items:baseline;gap:22px;padding:15px 0;border-bottom:3px dotted #D9C3BE"><span class="Rb" style="flex:none;width:130px;text-align:right;font-size:72px;color:{AMEIXA};-webkit-text-stroke:2px {AMEIXA}">{n}</span><span class="P" style="font-size:36px">{t}</span></div>'
Q={}
Q[1]=pg('rosa',f"""{bleed('cn-ceia.png','50% 100%')}
{fade(0,470,'rgba(226,160,160,.35)')}
{fade(1190,160,'rgba(240,235,231,.9)',True)}
<div class="a P" style="left:0;top:88px;width:1080px;text-align:center;z-index:9"><span style="display:inline-block;background:{CREME};color:{VINHO};font-size:38px;font-weight:600;padding:8px 30px 12px;border-radius:6px;transform:rotate(-2deg);box-shadow:6px 6px 0 {AMEIXA}">recado para a família antes da ceia 🎄</span></div>
{H('bebê não é<br>amigo secreto',0,180,1080,104,VINHO,'center',9)}
<div class="a C" style="left:0;top:398px;width:1080px;text-align:center;font-size:50px;color:{VINHO};-webkit-text-stroke:.8px {VINHO};z-index:9">pra ficar passando de mão em mão.</div>""")
Q[2]=pg('creme',f"""<div class="a P" style="left:0;top:150px;width:1080px;text-align:center;font-size:40px;z-index:9">Previsão para a noite da Canela</div>
<div class="a Rb" style="left:0;top:205px;width:1080px;text-align:center;font-size:96px;z-index:8">em{cwm('números',120)}</div>
{tag('spoiler 🔮',850,110,PESSEGO,VINHO,30,8)}
<div class="a" style="left:150px;top:390px;width:780px;box-sizing:border-box;background:#fff;padding:20px 50px 26px;border-radius:12px;box-shadow:0 20px 40px rgba(40,15,22,.1);transform:rotate(-1.5deg);z-index:8">
{linha('14','colos diferentes')}{linha('23','beijinhos na bochecha')}{linha('1','tio com perfume forte')}{linha('8','flashes de celular')}{linha('0','cochilos').replace('border-bottom:3px dotted #D9C3BE','border-bottom:none')}</div>
{T('E, no fim da noite, alguém ainda vai dizer:',90,1040,900,34,None,'center')}
<div class="a C" style="left:0;top:1095px;width:1080px;text-align:center;font-size:66px;color:{AMEIXA};-webkit-text-stroke:.8px {AMEIXA};z-index:9">“nossa, que bebê chorão!”</div>""")
Q[3]=pg('vinho',f"""<div class="a P" style="left:90px;top:170px;width:900px;font-size:40px;line-height:1.32;color:{CREME};z-index:9">Imagina passar horas numa festa barulhenta, <b>sem poder ir embora</b>, sendo passado de colo em colo por gente que você nunca viu.</div>
<div class="a Rb" style="left:0;top:520px;width:1080px;text-align:center;font-size:100px;line-height:1.02;color:{CREME};-webkit-text-stroke:2.5px {CREME};z-index:9">Cansou só<br>de imaginar?</div>
<div class="a P" style="left:0;top:820px;width:1080px;text-align:center;font-size:40px;color:{CREME};opacity:.85;z-index:9">Agora imagina isso com</div>
<div class="a C" style="left:0;top:880px;width:1080px;text-align:center;font-size:84px;line-height:1.1;color:{PESSEGO};-webkit-text-stroke:1px {PESSEGO};z-index:9">três semanas de vida.</div>""")
Q[4]=pg('salvia',f"""<div class="a Rb" style="left:90px;top:170px;width:900px;font-size:68px;line-height:1.06;z-index:8">Não é manha.<br>Não é “mal-acostumada”.</div>
<div class="a P" style="left:90px;top:345px;font-size:34px;z-index:9">Bebê <b>superestimulado</b>:</div>
{item('😭','chora mais e é difícil de acalmar',90,420)}
{item('🙈','vira o rosto, se agita, arqueia o corpo',90,550)}
{item('🌙','demora para dormir (mesmo exausto)',90,680)}
<div class="a C" style="left:40px;top:880px;width:1000px;text-align:center;font-size:72px;line-height:1.1;color:{AMEIXA};-webkit-text-stroke:.8px {AMEIXA};z-index:9">é o corpinho dela dizendo:<br>“chega por hoje”.</div>""")
Q[5]=pg('rosa',f"""{bleed('cn-pais.png','50% 100%')}
{fade(1170,180,'rgba(240,235,231,.92)',True)}
{fade(0,560,'rgba(226,160,160,.6)')}
<div class="a P" style="left:70px;top:100px;width:560px;box-sizing:border-box;background:#fff;color:{VINHO};border-radius:34px 34px 34px 8px;padding:16px 26px;font-size:30px;transform:rotate(-2deg);z-index:9">“Deixa eu segurar só um pouquinho…”</div>
<div class="a P" style="left:330px;top:205px;width:680px;box-sizing:border-box;background:#fff;color:{VINHO};border-radius:34px 34px 8px 34px;padding:16px 26px;font-size:30px;transform:rotate(2deg);z-index:9">“Que exagero, no meu tempo não tinha isso.”</div>
<div class="a P" style="left:70px;top:330px;width:600px;box-sizing:border-box;background:{AMEIXA};color:{CREME};border-radius:30px;padding:20px 28px;font-size:29px;line-height:1.25;z-index:9">Mãos lavadas, sem beijo no rosto, gripado espera pra pegar. <b>Não é frescura.</b></div>
<div class="a C" style="left:690px;top:330px;width:360px;text-align:center;font-size:62px;line-height:1.05;color:{VINHO};-webkit-text-stroke:.9px {VINHO};transform:rotate(-5deg);z-index:9">quem decide<br>são os pais.</div>""")
Q[6]=pg('creme',f"""<div class="a P" style="left:0;top:160px;width:1080px;text-align:center;font-size:38px;z-index:9">kit de sobrevivência contra o</div>
<div class="a Rb" style="left:0;top:215px;width:1080px;text-align:center;font-size:78px;white-space:nowrap;z-index:8">“passa ela pra{cwm('cá',100)}”</div>
{item('🤫','Um quarto silencioso para as pausas',90,360)}
{item('⏰','Um horário para ir embora (e cumprir sem culpa)',90,490)}
{item('🙋','Um adulto “porta-voz” para dizer não por vocês',90,620)}
<div class="a P" style="left:90px;top:790px;font-size:26px;font-weight:700;letter-spacing:.1em;color:{ROSE};z-index:9">💬 FRASE PRONTA (PODE COPIAR):</div>
{box('“Ela já está cansadinha, vamos deixar ela descansar um pouco?”',90,840,900,PESSEGO,VINHO,40,38,'30px 44px','left',9,'border-radius:38px 38px 38px 8px')}""")
Q[7]=pg('salvia',f"""<div class="a Rb" style="left:0;top:170px;width:1080px;text-align:center;font-size:84px;line-height:1.04;z-index:8">Feliz primeiro<br>Natal,{cwm('Canela',110)} 🎄</div>
<div class="a" style="left:400px;top:420px;width:280px;height:280px;border-radius:50%;overflow:hidden;border:12px solid #fff;box-shadow:0 18px 36px rgba(40,15,22,.2);z-index:8"><div style="width:100%;height:100%;background:url({I}cn-pais.png) no-repeat;background-size:1047px auto;background-position:-300px -790px"></div></div>
{T('Ir embora cedo <b>não é falta de educação.</b>',90,760,900,40,None,'center')}
<div class="a C" style="left:0;top:830px;width:1080px;text-align:center;font-size:84px;color:{AMEIXA};-webkit-text-stroke:.9px {AMEIXA};z-index:9">é proteção.</div>
<div class="a P" style="left:0;top:990px;width:1080px;display:flex;justify-content:center;z-index:12"><span style="background:{AMEIXA};color:{CREME};font-size:32px;padding:18px 44px;border-radius:999px;box-shadow:0 12px 24px rgba(40,15,22,.2)">👀 manda no grupo da família antes da ceia</span></div>
<div class="a" style="left:0;top:1120px;width:1080px;display:flex;justify-content:center;align-items:center;gap:24px;z-index:12"><img src="file://{S}simbolo.png" style="height:58px"><div class="P" style="font-size:24px;line-height:1.35;color:{VINHO}"><b>Dra. Mariana Aquino</b><br>Psiquiatria Infantil<br>CRM 52-1253247</div></div>""",None)
POST={'natal-canela2':Q}
