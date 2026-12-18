exec(open('/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/story.py').read().split("\nbody=f'''")[0])
def cwm(t,fs,c=None): return cw(t,fs,c).replace('style="','style="margin-left:26px;',1)
def bleed(f,pos='50% 50%'):
    return f'<img class="a" src="{I}{f}" style="left:0;top:0;width:1080px;height:1350px;object-fit:cover;object-position:{pos};z-index:1">'
def fade(top,h,c,rev=False):
    return f'<div class="a" style="left:0;top:{top}px;width:1080px;height:{h}px;background:linear-gradient({"0deg" if rev else "180deg"},{c} 0%,transparent 100%);z-index:2"></div>'
def check(t):
    return f'<div style="display:flex;align-items:center;gap:26px;padding:20px 0;border-bottom:3px dashed #E9D4CF"><span style="flex:none;width:58px;height:58px;border-radius:14px;background:{SALV};border:4px solid {AMEIXA};display:flex;align-items:center;justify-content:center;font-size:40px;color:{AMEIXA};font-weight:700">✓</span><span>{t}</span></div>'
def balao(t,l,top,rot,bg,fc=VINHO,fs=34,tail='left'):
    tl='left:60px' if tail=='left' else 'right:60px'
    return f'<div class="a P" style="left:{l}px;top:{top}px;background:{bg};color:{fc};font-size:{fs}px;line-height:1.2;padding:22px 34px;border-radius:40px;transform:rotate({rot}deg);z-index:9;max-width:620px">{t}<div style="position:absolute;{tl};bottom:-22px;width:0;height:0;border-left:22px solid transparent;border-right:22px solid transparent;border-top:28px solid {bg}"></div></div>'
Q={}
Q[1]=pg('rosa',f'''{bleed('cc-choro.png','50% 100%')}
{fade(0,520,'rgba(226,160,160,.55)')}
<div class="a P" style="left:0;top:110px;width:1080px;text-align:center;font-size:42px;color:{VINHO};z-index:9">todo fim de tarde,</div>
{ads('ela chora.',0,165,1080,132)}
<div class="a C" style="left:0;top:330px;width:1080px;text-align:center;font-size:66px;color:{VINHO};-webkit-text-stroke:.9px {VINHO};z-index:9">e ninguém sabe dizer por quê.</div>''','top')
Q[2]=pg('creme',f'''<div class="a P" style="left:0;top:150px;width:1080px;text-align:center;font-size:26px;font-weight:700;letter-spacing:.16em;color:{ROSE};z-index:9">LISTA DO FIM DE TARDE</div>
<div class="a Rb" style="left:0;top:195px;width:1080px;text-align:center;font-size:92px;z-index:8">Missões{cwm('impossíveis',116)}</div>
<div class="a P" style="left:130px;top:450px;width:820px;box-sizing:border-box;background:#fff;border-radius:34px;padding:24px 50px 34px;font-size:40px;line-height:1.2;transform:rotate(-1.5deg);box-shadow:0 20px 40px rgba(40,15,22,.1);z-index:8">
{check('Trocou a fralda')}{check('Mamou')}{check('Arrotou')}<div style="border-bottom:none">{check('Balançou, cantou, andou pela casa').replace('border-bottom:3px dashed #E9D4CF','border-bottom:none')}</div></div>
{tag('missão cumprida?',700,420,PESSEGO,VINHO,30,6)}
<div class="a Rb" style="left:0;top:1080px;width:1080px;text-align:center;font-size:90px;z-index:8">E o choro{cwm('continua.',112)}</div>''')
Q[3]=pg('vinho',f'''<div class="a P" style="left:90px;top:150px;font-size:40px;color:{CREME};z-index:9">O que os pais <b>escutam:</b></div>
{balao('“é manha”',90,250,-3,CREME)}
{balao('“seu leite é fraco”',480,300,3,PESSEGO,VINHO,34,'right')}
{balao('“acostumou no colo”',150,430,2,PESSEGO)}
{balao('“você deve estar fazendo algo errado”',230,580,-2,CREME,VINHO,34,'right')}
<div class="a" style="left:90px;top:790px;width:900px;height:3px;background:{ROSE};opacity:.6;z-index:9"></div>
<div class="a P" style="left:0;top:850px;width:1080px;text-align:center;font-size:40px;color:{CREME};z-index:9">O que eles <b>sentem:</b></div>
<div class="a C" style="left:0;top:900px;width:1080px;text-align:center;font-size:200px;line-height:1.1;color:{PESSEGO};-webkit-text-stroke:1px {PESSEGO};z-index:9">culpa.</div>''')
Q[4]=pg('salvia',f'''<div class="a P" style="left:90px;top:150px;font-size:40px;z-index:9">O que quase ninguém conta:</div>
<div class="a Rb" style="left:90px;top:205px;width:900px;font-size:76px;line-height:1.04;z-index:8">o choro tem uma{cwm('curva',96)}</div>
<div class="a" style="left:60px;top:350px;width:660px;height:430px;background:#fff;border-radius:34px;box-shadow:0 14px 30px rgba(40,15,22,.08);z-index:8"><div style="position:absolute;left:10px;top:4px;width:640px;height:420px"><svg width="640" height="420" style="position:absolute;left:0;top:0">
<rect x="239" y="40" width="53" height="290" fill="#F4C3BE" opacity=".55"/>
<line x1="239" y1="40" x2="239" y2="330" stroke="#B36978" stroke-width="2" stroke-dasharray="7 6"/><line x1="292" y1="40" x2="292" y2="330" stroke="#B36978" stroke-width="2" stroke-dasharray="7 6"/>
<path d="M80 300 C 140 282, 185 150, 232 112 C 250 98, 278 96, 298 112 C 350 165, 430 258, 500 285 C 550 300, 590 302, 610 303 L 610 330 L 80 330 Z" fill="#F4C3BE" opacity=".45"/>
<path d="M80 300 C 140 282, 185 150, 232 112 C 250 98, 278 96, 298 112 C 350 165, 430 258, 500 285 C 550 300, 590 302, 610 303" fill="none" stroke="#9B506E" stroke-width="7" stroke-linecap="round"/>
<line x1="80" y1="330" x2="622" y2="330" stroke="#421E28" stroke-width="3"/><path d="M614 322 L624 330 L614 338" fill="none" stroke="#421E28" stroke-width="3"/>
<line x1="80" y1="330" x2="80" y2="28" stroke="#421E28" stroke-width="3"/><path d="M72 38 L80 26 L88 38" fill="none" stroke="#421E28" stroke-width="3"/>
<line x1="80" y1="330" x2="80" y2="338" stroke="#421E28" stroke-width="2" opacity=".5"/><text x="80" y="362" font-size="20" text-anchor="middle" fill="#421E28" font-family="P">0</text><line x1="133" y1="330" x2="133" y2="338" stroke="#421E28" stroke-width="2" opacity=".5"/><text x="133" y="362" font-size="20" text-anchor="middle" fill="#421E28" font-family="P">2</text><line x1="186" y1="330" x2="186" y2="338" stroke="#421E28" stroke-width="2" opacity=".5"/><text x="186" y="362" font-size="20" text-anchor="middle" fill="#421E28" font-family="P">4</text><line x1="239" y1="330" x2="239" y2="338" stroke="#421E28" stroke-width="2" opacity=".5"/><text x="239" y="362" font-size="20" text-anchor="middle" fill="#421E28" font-family="P">6</text><line x1="292" y1="330" x2="292" y2="338" stroke="#421E28" stroke-width="2" opacity=".5"/><text x="292" y="362" font-size="20" text-anchor="middle" fill="#421E28" font-family="P">8</text><line x1="345" y1="330" x2="345" y2="338" stroke="#421E28" stroke-width="2" opacity=".5"/><text x="345" y="362" font-size="20" text-anchor="middle" fill="#421E28" font-family="P">10</text><line x1="398" y1="330" x2="398" y2="338" stroke="#421E28" stroke-width="2" opacity=".5"/><text x="398" y="362" font-size="20" text-anchor="middle" fill="#421E28" font-family="P">12</text><line x1="451" y1="330" x2="451" y2="338" stroke="#421E28" stroke-width="2" opacity=".5"/><text x="451" y="362" font-size="20" text-anchor="middle" fill="#421E28" font-family="P">14</text><line x1="504" y1="330" x2="504" y2="338" stroke="#421E28" stroke-width="2" opacity=".5"/><text x="504" y="362" font-size="20" text-anchor="middle" fill="#421E28" font-family="P">16</text><line x1="557" y1="330" x2="557" y2="338" stroke="#421E28" stroke-width="2" opacity=".5"/><text x="557" y="362" font-size="20" text-anchor="middle" fill="#421E28" font-family="P">18</text><line x1="610" y1="330" x2="610" y2="338" stroke="#421E28" stroke-width="2" opacity=".5"/><text x="610" y="362" font-size="20" text-anchor="middle" fill="#421E28" font-family="P">20</text>
<text x="345" y="400" font-size="22" text-anchor="middle" fill="#421E28" font-family="P">idade do bebê (semanas)</text>
<text transform="translate(50,185) rotate(-90)" font-size="22" text-anchor="middle" fill="#421E28" font-family="P">intensidade do choro</text>
</svg></div>
<div class="P" style="position:absolute;left:166px;top:-6px;width:220px;text-align:center;font-size:22px;font-weight:700;background:{PESSEGO};color:{VINHO};padding:5px 0;border-radius:16px">pico: 6 a 8 semanas</div></div>
<div class="a" style="left:745px;top:410px;background:{CREME};padding:12px 12px 0;transform:rotate(5deg);box-shadow:0 18px 34px rgba(40,15,22,.22);z-index:9"><div style="width:250px;height:250px;overflow:hidden"><img src="{I}cc-dorme.png" style="width:100%;height:100%;object-fit:cover;object-position:42% 66%"></div><div class="C" style="height:58px;text-align:center;font-size:32px;line-height:58px;color:{AMEIXA}">e depois, passa</div></div>
<div class="a C" style="left:950px;top:345px;font-size:52px;color:{ROSE};transform:rotate(8deg);z-index:10">zZz</div>
{T('É mais comum <b>no fim da tarde e à noite</b>. E, na maioria das vezes, <b>não significa doença.</b>',90,820,900,34)}
<div class="a C" style="left:40px;top:975px;width:1000px;text-align:center;font-size:52px;line-height:1.14;color:{AMEIXA};-webkit-text-stroke:.8px {AMEIXA};z-index:9">é um sistema nervoso amadurecendo,<br>que se sobrecarrega ao longo do dia<br>e usa o choro para descarregar.</div>''')
Q[5]=pg('rosa',f'''{bleed('cc-exausta.png','50% 100%')}
{fade(1170,180,'rgba(240,235,231,.92)',True)}
{fade(0,560,'rgba(226,160,160,.6)')}
<div class="a P" style="left:90px;top:120px;font-size:38px;color:{VINHO};z-index:9">No consultório, eu escuto muito:</div>
<div class="a P" style="left:90px;top:185px;width:720px;box-sizing:border-box;background:{CREME};color:{VINHO};border-radius:38px 38px 38px 8px;padding:24px 34px;font-size:38px;line-height:1.25;box-shadow:0 14px 30px rgba(40,15,22,.15);transform:rotate(-1.5deg);z-index:9">“Eu achei que era só eu que não conseguia acalmar.”</div>
<div class="a C" style="left:560px;top:360px;font-size:72px;color:{VINHO};-webkit-text-stroke:.9px {VINHO};transform:rotate(-4deg);z-index:9;white-space:nowrap">não é só você.</div>''')
Q[6]=pg('creme',f'''<div class="a Rb" style="left:0;top:170px;width:1080px;text-align:center;font-size:72px;line-height:1.04;z-index:8;white-space:nowrap">Quando o choro{cwm('não para:',90)}</div>
{card('1','Confira o básico:','fome, fralda, calor ou frio.',90,320,430,200) if False else ''}
<div class="a P" style="left:90px;top:330px;width:900px;font-size:33px;line-height:1.25;z-index:9;display:grid;grid-template-columns:1fr 1fr;gap:20px">
<div style="background:#fff;border-radius:28px;padding:22px 26px"><b>Confira o básico:</b> fome, fralda, calor ou frio.</div>
<div style="background:#fff;border-radius:28px;padding:22px 26px"><b>Diminua</b> luz e barulho.</div>
<div style="background:#fff;border-radius:28px;padding:22px 26px"><b>Colo</b>, balanço suave e o “shhh” perto do ouvido.</div>
<div style="background:#fff;border-radius:28px;padding:22px 26px"><b>Revezem.</b> Quem está no limite sai um pouco.</div></div>
{box('Se sentir que está perdendo a paciência, coloque o bebê <b>deitado de barriga para cima no berço</b> e se afaste alguns minutos para respirar.<br><b style="color:'+PESSEGO+';font-size:40px;display:block;margin-top:12px">Nunca sacuda um bebê.</b>',90,720,900,AMEIXA,CREME,32,34,'30px 44px')}
{T('🩺 Choro diferente do habitual, com febre, vômitos ou recusa para mamar: <b>procure o pediatra.</b>',90,1110,900,30,None,'center')}''')
Q[7]=pg('rosa2',f'''<div class="a Rb" style="left:0;top:120px;width:1080px;text-align:center;font-size:66px;line-height:1.06;color:{VINHO};z-index:9">E na sua casa, o fim de tarde<br>também era assim?</div>
<div class="a C" style="left:0;top:285px;width:1080px;text-align:center;font-size:64px;color:{AMEIXA};-webkit-text-stroke:.9px {AMEIXA};transform:rotate(-2deg);z-index:9">conta nos comentários</div>
<div class="a" style="left:110px;top:400px;width:860px;height:640px;border-radius:60px;overflow:hidden;border:12px solid #fff;box-shadow:0 24px 44px rgba(40,15,22,.2);transform:rotate(-1.5deg);z-index:6"><img src="{I}cc-berco.png" style="width:100%;height:100%;object-fit:cover;object-position:50% 62%"></div>
<div class="a C" style="left:770px;top:1000px;font-size:58px;color:{ROSE};z-index:9">✦</div><div class="a C" style="left:80px;top:380px;font-size:46px;color:{AMEIXA};z-index:9">✦</div>
<div class="a P" style="left:0;top:1075px;width:1080px;display:flex;justify-content:center;z-index:12"><span style="background:{AMEIXA};color:{CREME};font-size:32px;padding:18px 44px;border-radius:999px;box-shadow:0 12px 24px rgba(40,15,22,.2)">📌 salva e envia para quem está nessa fase 💕</span></div>
<div class="a" style="left:0;top:1170px;width:1080px;display:flex;justify-content:center;align-items:center;gap:24px;z-index:12"><img src="file://{S}simbolo.png" style="height:58px"><div class="P" style="font-size:22px;line-height:1.35;color:{VINHO}"><b>Dra. Mariana Aquino</b><br>Médica pediatra · Pós-graduada em Psiquiatria Infantil<br>CRM 52-1253247 · RQE 59.816</div></div>''',None)
POST={'choro-fim-de-tarde':Q}
