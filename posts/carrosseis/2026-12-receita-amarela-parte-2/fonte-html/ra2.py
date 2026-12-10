S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
g=open(S+'gir5d.py').read(); exec(g[:g.index('\nP={}')])
I='file://'+S+'ra2/img/'
N=14
BGS={'ameixa':AMEIXA,'rosa':'#F2C9C3','rosa2':'#F7D9D4','creme':CREME,'vinho':VINHO}
def page(n,bg,body):
    dark=bg in('ameixa','vinho'); fc=CREME if dark else VINHO
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}
.Rb{{font-family:R;letter-spacing:-.025em;line-height:.98;-webkit-text-stroke:2.5px currentColor}}
.lb{{font-family:P;font-size:24px;letter-spacing:.24em;font-weight:600}}
.u{{text-decoration:underline;text-decoration-thickness:3px;text-underline-offset:8px}}
</style></head><body><div id="post" style="background:{BGS[bg]};color:{fc}">
<div class="a P" style="left:90px;top:62px;font-size:20px;letter-spacing:.18em;color:{fc}">DRA. MARIANA AQUINO&nbsp;|&nbsp;<b>PSIQUIATRIA INFANTIL</b></div>
<div class="a P" style="right:90px;top:50px;width:72px;height:46px;border-radius:30px;background:{"rgba(240,235,231,.22)" if dark else "rgba(66,30,40,.08)"};font-size:20px;font-weight:600;display:flex;align-items:center;justify-content:center">{n}/{N}</div>
{body}<div class="tex"></div><div class="tex2" style="opacity:.22"></div><div class="grao" style="opacity:{.45 if dark else .9}"></div></div></body></html>'''
def lab(t,top,c=None): return f'<div class="a lb" style="left:90px;top:{top}px;{"color:"+c if c else ""}">{t}</div>'
def tit(t,top,fs=96,w=900): return f'<div class="a Rb" style="left:88px;top:{top}px;width:{w}px;font-size:{fs}px">{t}</div>'
def txt(t,top,fs=34,w=900,l=90,extra=''): return f'<div class="a P" style="left:{l}px;top:{top}px;width:{w}px;font-size:{fs}px;line-height:1.38;{extra}">{t}</div>'
def punch(t,top,w=900,l=90,fs=40): return f'<div class="a R u" style="left:{l}px;top:{top}px;width:{w}px;font-size:{fs}px;line-height:1.35;-webkit-text-stroke:1px currentColor">{t}</div>'
def tape(x,y,w=150,rot=-3): return f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;height:38px;background:rgba(244,195,190,.85);transform:rotate({rot}deg);z-index:9"></div>'
def shot(f,l,t,w,rot=0,r=22,tp=True,shadow=True,bg='#fff'):
    tps=tape(l+w//2-80,t-18,160,rot-2) if tp else ''
    return f'{tps}<div class="a" style="left:{l}px;top:{t}px;width:{w}px;transform:rotate({rot}deg);border-radius:{r}px;overflow:hidden;background:{bg};z-index:5;{"box-shadow:0 18px 36px rgba(40,15,22,.25)" if shadow else ""}"><img src="{I}{f}" style="width:100%;display:block"></div>'
def stamp(t,c,l,t2,rot=-14,fs=62): return f'<div class="a" style="left:{l}px;top:{t2}px;transform:rotate({rot}deg);border:7px solid {c};border-radius:14px;color:{c};font-family:P;font-weight:800;font-size:{fs}px;letter-spacing:.06em;padding:2px 26px;z-index:8;background:rgba(255,255,255,.92)">{t}</div>'
def ficha(rows,l,t,w,rot=-3):
    rr=''.join(f'<div style="font-size:19px;letter-spacing:.1em;font-weight:600;color:#6b7c85;margin-top:18px">{a}</div><div style="font-size:27px;color:#2a2a2a;margin-top:2px">{b}</div>' for a,b in rows)
    return f'{tape(l+w//2-80,t-18,160,rot-2)}<div class="a P" style="left:{l}px;top:{t}px;width:{w}px;box-sizing:border-box;background:#fff;border-left:8px solid #1d6b80;border-radius:18px;padding:10px 34px 30px;transform:rotate({rot}deg);box-shadow:0 18px 36px rgba(40,15,22,.25);z-index:5">{rr}</div>'
P={}
# 1 capa (como a parte 1)
P[1]=page(1,'ameixa',f'''{lab('CASO EM ABERTO · PARTE 2',150)}
<div class="a" style="left:76px;top:205px"><span class="Rb" style="display:inline-block;background:{CREME};color:{VINHO};font-size:96px;padding:8px 22px 16px;border-radius:24px">Receita amarela:</span></div>
<div class="a Rb" style="left:88px;top:345px;font-size:96px;color:{CREME}">o mistério se</div>
<div class="a C" style="left:96px;top:430px;font-size:118px;color:{PESSEGO};-webkit-text-stroke:1.4px {PESSEGO}">aprofunda.</div>
{txt('Novas pistas. Nenhuma receita.',590,36)}
{shot('receita.png',70,720,940,-3,10)}
{shot('erro.png',150,960,800,3,18,False,True,'transparent')}
<div class="a P" style="left:90px;top:1232px;font-size:30px;font-weight:600">arraste para o lado →</div>''')
# 2 recap
P[2]=page(2,'rosa2',f'''{lab('NO EPISÓDIO ANTERIOR',170,AMEIXA)}{tit('Recapitulando.',220)}
{txt('Pedi a numeração da receita amarela.<br>Mandei e-mail. Mandei outro e-mail.',360)}
{punch('A resposta veio com a técnica mais avançada da investigação: o silêncio.',490)}
{shot('receita.png',95,720,640,-4,8)}
{shot('ivisa.png',640,1010,350,5,14)}''')
# 3 pedido
P[3]=page(3,'creme',f'''{lab('PISTA Nº 4',170,AMEIXA)}{tit('O pedido',220)}
{shot('pedido.png',150,400,640,-2,22)}
{txt('Eu estava otimista. Ingênua, até.',1000)}
{punch('Spoiler: nenhuma quarta-feira foi agendada.',1080)}''')
# 4 coincidência
P[4]=page(4,'rosa',f'''{lab('PISTA Nº 5',170,AMEIXA)}
<div class="a Rb" style="left:88px;top:220px;font-size:96px">A <span style="background:{ROSE};color:{CREME};padding:0 18px 6px;border-radius:16px">coincidência</span></div>
{txt('<b>27/10:</b> publiquei a parte 1 deste caso.<br><b>28/10, às 09:08:</b> chegou uma resposta!',370)}
{shot('resposta.png',150,560,700,2,22)}
{punch('Coincidência? Uma boa detetive não acredita em coincidências.',1000)}''')
# 5 31 minutos
P[5]=page(5,'vinho',f'''{lab('PISTA Nº 6',170,PESSEGO)}{tit('31 minutos.',220,110)}
{txt('Foi o tempo que levei para responder.<br>(Nem o meu delivery é tão rápido.)',370)}
{shot('31min.png',100,540,760,-2,22)}
<div class="a R" style="left:560px;top:890px;background:{CREME};color:{VINHO};border-radius:30px 30px 6px 30px;padding:18px 30px;font-size:36px;transform:rotate(2deg);z-index:7;box-shadow:0 12px 24px rgba(0,0,0,.25)">“Bom dia!!! Tenho sim...”</div>
{txt('E depois disso...',1050)}
{punch('...silêncio. Há 44 dias.',1110,fs=48)}''')
# 6 cadastro
P[6]=page(6,'rosa2',f'''{lab('PISTA Nº 7',170,AMEIXA)}{tit('O cadastro',220)}
{txt('10/11, às 20:41 (detetive não tem horário): cadastro de Pessoa Física feito no sistema do talonário. No mesmo dia, pedi a numeração para as receitas dos meus pacientes.',360,32)}
{ficha([('DT. SOLICITAÇÃO','10/11/2026 20:41'),('TIPO','Pessoa Física'),('FUNÇÃO','Sócio(a) / Profissional'),('SITUAÇÃO','Aprovado(a)')],100,640,500,-3)}
{stamp('APROVADO','#3f8a5a',300,1000,-12,54)}
<div class="a R" style="left:650px;top:720px;width:340px;font-size:44px;line-height:1.2;-webkit-text-stroke:1px {VINHO}">Finalmente<br>um sistema.</div>
{punch('O que poderia dar errado?',1160,fs=46)}''')
# 7 reviravolta
P[7]=page(7,'ameixa',f'''{lab('REVIRAVOLTA',170,PESSEGO)}{tit('Cadastro aprovado. Mas, em “Consultar Vínculos”...',220,78)}
{ficha([('TIPO VÍNCULO','Pessoa Física'),('TALÕES PERMITIDOS','[Talão Amarelo]'),('SITUAÇÃO','Vencido(a)')],100,520,470,-3)}
{stamp('VENCIDO?','#c62f2f',95,840,-8,58)}
{txt('...o vínculo do <b>talão amarelo</b> aparece como <b>vencido</b>.<br><br>Vencido o quê? O sistema não diz. Meus documentos estão todos atualizados.',550,32,390,610)}
{punch('Aprovada numa aba, vencida na outra. Nem Sherlock Holmes desvendaria essa.',1040)}''')
# 8 agenda
P[8]=page(8,'creme',f'''{lab('PISTA Nº 8',170,AMEIXA)}{tit('A agenda',220)}
{shot('agenda.png',90,360,460,-3,22)}
{txt('O calendário já abre em <b>janeiro de 2027</b>.<br><br>Status da documentação: <b style="color:#c62f2f">vencido</b>.',480,34,380,610)}
{punch('E o botão “Agendar”? Decorativo.',1110)}''')
# 9 testemunha
P[9]=page(9,'rosa',f'''{lab('PISTA Nº 9',170,AMEIXA)}{tit('A testemunha<br>que não fala',220)}
{txt('Fui atrás de explicações no sistema.<br>A resposta foi:',460)}
{shot('erro.png',90,640,900,-2,18,True,True,'transparent')}
{punch('“Mais tarde” quando? Em 2027?',1010,fs=48)}''')
# 10 ligação
P[10]=page(10,'vinho',f'''{lab('PISTA Nº 10',170,PESSEGO)}{tit('A ligação',220,110)}
{txt('Se o e-mail não responde, tento o telefone de suporte informado no próprio site:',370,34,900)}
{shot('rodape-site.jpg',90,500,900,-1.5,16)}
<div class="a" style="left:290px;top:700px;width:500px;box-sizing:border-box;background:{CREME};color:{VINHO};border-radius:44px;padding:26px 34px 30px;text-align:center;box-shadow:0 20px 40px rgba(0,0,0,.3);transform:rotate(-2deg)">
<div class="P" style="font-size:24px;letter-spacing:.2em;font-weight:600;color:{AMEIXA}">SUPORTE TALONÁRIO</div>
<div class="Rb" style="font-size:58px;margin-top:10px">(21) 3385-9811</div>
<div class="P" style="font-size:30px;margin-top:18px;opacity:.8">chamando... chamando... chamando...</div>
<div style="display:flex;justify-content:center;margin-top:26px"><div style="width:80px;height:80px;border-radius:50%;background:#c62f2f;display:flex;align-items:center;justify-content:center"><svg width="50" height="50" viewBox="0 0 24 24"><path fill="#fff" d="M12 9c-1.6 0-3.15.25-4.6.72v3.1c0 .39-.23.74-.56.9-.98.49-1.87 1.12-2.66 1.85-.18.18-.43.28-.7.28-.28 0-.53-.11-.71-.29L.29 13.08a.956.956 0 0 1-.29-.7c0-.28.11-.53.29-.71C3.34 8.78 7.46 7 12 7s8.66 1.78 11.71 4.67c.18.18.29.43.29.71 0 .28-.11.53-.29.71l-2.48 2.48c-.18.18-.43.29-.71.29-.27 0-.52-.11-.7-.28a11.27 11.27 0 0 0-2.67-1.85.996.996 0 0 1-.56-.9v-3.1C15.15 9.25 13.6 9 12 9z"/></svg></div></div></div>
{txt('Chama, chama, chama... e, no fim, a gravação avisa que o número está incorreto.',1075,32,900)}
{punch('O telefone do suporte também precisa de suporte.',1180,fs=40)}''')
# 10 quadro
def nota(num,t,l,top,rot,bg='#FFF6E0'):
    return f'<div class="a" style="left:{l}px;top:{top}px;width:410px;height:220px;background:{bg};transform:rotate({rot}deg);box-shadow:0 12px 22px rgba(40,15,22,.18);padding:26px 30px;box-sizing:border-box;z-index:5"><div style="position:absolute;left:190px;top:-12px;width:26px;height:26px;border-radius:50%;background:#c62f2f;box-shadow:0 3px 5px rgba(0,0,0,.3)"></div><div class="Rb" style="font-size:84px;color:{AMEIXA}">{num}</div><div class="P" style="font-size:26px;line-height:1.3;margin-top:6px;color:{VINHO}">{t}</div></div>'
P[11]=page(11,'rosa2',f'''{lab('QUADRO DE EVIDÊNCIAS',170,AMEIXA)}{tit('Até hoje, 11/12:',220)}
{nota('58','dias desde o pedido de agendamento',95,380,-2)}{nota('44','dias de silêncio no e-mail',570,390,2)}
{nota('31','dias desde o cadastro',95,640,1.5)}{nota('1','cadastro aprovado com vínculo vencido',570,650,-1.5)}
{nota('2','erros: um “inesperado” e um número “incorreto”',95,900,-1)}{nota('0','receitas amarelas',570,910,2,'#F4C3BE')}
{txt('Contagem até 11/12, dia deste post.',1170,24,extra='opacity:.75')}''')
# 11 promessa digital
P[12]=page(12,'creme',f'''{lab('PISTA Nº 11',170,AMEIXA)}{tit('A promessa',220)}
{txt('Enquanto isso, a notícia: as receitas azul e amarela vão passar a ser digitais.',360)}
{shot('digital.png',90,560,900,-2,22)}
{punch('Pista promissora. Mas, por enquanto, sigo no papel.',1010)}''')
# 12 conclusão
P[13]=page(13,'vinho',f'''{lab('CONCLUSÃO (AINDA PROVISÓRIA)',300,PESSEGO)}
<div class="a Rb" style="left:88px;top:350px;width:900px;font-size:92px;line-height:1.02">A receita amarela continua valendo <span style="color:{PESSEGO}">ouro.</span></div>
{txt('E eu sigo garimpando.',650,38)}
{txt('Enquanto isso, o combinado continua: avise <b>antes</b> de acabar, conte os comprimidos e mantenha os retornos em dia.',740)}
{punch('A gente segue fazendo de tudo para ninguém ficar sem.',960)}''')
# 13 encerramento
P[14]=page(14,'rosa',f'''<div class="a" style="left:575px;top:170px;width:415px;height:960px;border-radius:220px 220px 30px 30px;overflow:hidden;z-index:3;box-shadow:0 18px 36px rgba(40,15,22,.2)"><img src="{I}mariana2.png" style="width:100%;height:100%;object-fit:cover;object-position:50% 30%"></div>
<div class="a Rb" style="left:88px;top:240px;width:520px;font-size:96px;line-height:1">Caso encerrado?</div>
<div class="a" style="left:80px;top:470px"><span class="Rb" style="display:inline-block;background:{CREME};color:{AMEIXA};font-size:84px;padding:4px 20px 14px;border-radius:20px">Ainda não.</span></div>
{txt('(De novo.) Próximo episódio: quando — e se — o status mudar.',640,32,440)}
{punch('Curta este post e compartilhe com quem também vive essa saga.',850,440,fs=36)}
<div class="a R" style="left:90px;top:1180px;font-size:40px;-webkit-text-stroke:1px {VINHO};z-index:6">Querida Psiquiatria<img src="file://{S}simbolo.png" style="height:58px;vertical-align:-6px;margin-left:14px"></div>''')
for k,v in P.items(): open(S+'ra2/out/s%02d.html'%k,'w').write(v)
