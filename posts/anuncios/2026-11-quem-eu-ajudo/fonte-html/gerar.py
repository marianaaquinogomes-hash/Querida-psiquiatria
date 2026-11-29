S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
src=open(S+'ads.py').read(); exec(src[:src.index('A={}')])
rod='<div class="rod" style="color:#4a1c2e">Dra Mariana Aquino | <b>Psiquiatria Infantil</b></div>'
def fix(h,cor='#4a1c2e'):
    return h.replace(rod,f'<div class="rod" style="color:{cor};bottom:350px">Dra Mariana Aquino | <b>Psiquiatria Infantil</b></div>')
cards=lambda its,fs=40:"".join(f'<div class="P c" style="border:2.5px solid #4a1c2e;background:rgba(255,255,255,.35);font-size:{fs}px;line-height:1.15;padding:14px 34px 18px;transform:rotate({r}deg) translateX({x}px)">{t}</div>' for t,r,x in zip(its,[-2,2,-1.5,2.5,-2],[-50,40,-20,30,0]))
Q={}
Q[1]=fix(story('rosa',f'''
<div class="a c R" style="left:40px;right:40px;top:345px;font-size:94px;line-height:1.05;letter-spacing:.01em">CRIANÇAS QUE<br>EU COSTUMO<br>AJUDAR</div>
<div class="ph" style="left:240px;right:240px;top:690px;height:290px;border-radius:30px"><img src="{m(13)}" style="object-position:50% 45%"></div>
<div class="a" style="left:0;right:0;top:1015px;display:flex;flex-direction:column;align-items:center;gap:6px">{cards(["Irritabilidade fora do normal","Choro frequente","Birras intensas","Crises de agressividade com potencial<br>dano a terceiros ou a si mesmo"],38)}</div>
{toque()}'''))
barras=lambda its:"".join(f'<div class="P c" style="background:#4a1c2e;color:#F7EFEA;font-size:38px;line-height:1.2;padding:20px 30px 24px;margin-top:14px">{t}</div>' for t in its)
Q[2]=fix(story('creme',f'''
<div class="ph" style="left:0;right:0;top:325px;height:360px"><img src="{m(22)}" style="object-position:50% 30%"></div>
<div class="a c P" style="left:0;right:0;top:725px;font-size:38px">E também quando a dificuldade</div>
<div class="a c R" style="left:0;right:0;top:780px;font-size:110px">aparece na {cur("escola:")}</div>
<div class="a" style="left:90px;right:90px;top:945px">{barras(["Faltas frequentes","Dificuldade de atenção ou conversas<br>paralelas que prejudicam o desempenho","Dificuldade de adaptação escolar"])}</div>
{toque()}'''))
pil=lambda its:"".join(f'<div class="pil" style="font-size:36px;padding:10px 30px 14px">{t}</div>' for t in its)
Q[3]=fix(story('vinho',f'''
<div class="a c P" style="left:0;right:0;top:300px;font-size:38px;color:#F7EFEA">E quando o corpo e a rotina</div>
<div class="a c R" style="left:0;right:0;top:355px;font-size:104px">dão {cur("sinais:","#FCC8BF")}</div>
<div class="a" style="left:80px;right:80px;top:515px;display:flex;flex-direction:column;align-items:center;gap:10px">
<div class="pil" style="font-size:38px;background:#FCC8BF;color:#4a1c2e;padding:10px 34px 14px">Sono desregulado</div>
<div class="pil" style="font-size:38px;background:#FCC8BF;color:#4a1c2e;padding:10px 34px 14px">Xixi na cama</div>
<div class="pil c" style="font-size:36px;line-height:1.2;background:#FCC8BF;color:#4a1c2e;padding:12px 34px 16px">Tiques e manias, como vestir<br>a mesma roupa 3 vezes seguidas</div>
<div class="pil c" style="font-size:34px;line-height:1.2;background:#FCC8BF;color:#4a1c2e;padding:12px 34px 16px">Compulsão alimentar (comer em excesso<br>em pouco tempo e, muitas vezes, se<br>arrepender depois) ou comer escondido</div></div>
<div class="a" style="left:180px;top:990px;width:240px;height:300px;border-radius:120px 120px 22px 22px;background:#B36978;transform:translate(16px,16px)"></div>
<div class="ph" style="left:180px;top:990px;width:240px;height:300px;border-radius:120px 120px 22px 22px"><img src="{FOTO}" style="object-position:50% 15%"></div>
<div class="a" style="left:470px;right:60px;top:1000px">
<div class="R" style="font-size:58px;line-height:1.05;color:#F7EFEA;-webkit-text-stroke:1.5px #F7EFEA">Vamos<br>entender<br>juntos?</div>
<div class="P" style="font-size:30px;color:#F7EFEA;margin-top:22px;line-height:1.35">Fale com a minha equipe<br>pelo <b>WhatsApp</b></div></div>
<div class="a c P" style="left:40px;right:40px;top:1340px;font-size:28px;color:#F7EFEA;line-height:1.4">Largo do Machado · Botafogo · Barra da Tijuca · <b>teleatendimento</b></div>
<div class="a c P" style="left:40px;right:40px;top:1420px;font-size:24px;color:#F7EFEA;line-height:1.4">Pós-graduada em Psiquiatria da Infância e Adolescência<br><b>CRM 52-1253247 · RQE 59.816</b></div>''','#F7EFEA'),'#F7EFEA').replace('<div class="rod" style="color:#F7EFEA">Dra Mariana Aquino | <b>Psiquiatria Infantil</b></div>','')
import re
for k,v in Q.items():
    cor='#F7EFEA' if k==3 else '#4a1c2e'
    v=re.sub(r'<div class="rod"[^>]*>Dra Mariana Aquino \| <b>Psiquiatria Infantil</b></div>','',v)
    hdr=f'<div class="a c P" style="left:0;right:0;top:262px;font-size:25px;letter-spacing:.06em;color:{cor};z-index:40"><b>DRA. MARIANA AQUINO</b> · MÉDICA PEDIATRA · PSIQUIATRIA INFANTIL</div>'
    ftr=f'<div class="a c P" style="left:0;right:0;top:1530px;font-size:26px;color:{cor};z-index:40">Em caso de emergência, ligue <b>192 (SAMU)</b></div>'
    v=v.replace('<div class="tex"></div>',('' if k==3 else hdr)+ftr+'<div class="tex"></div>',1)
    open(S+'qa/q%d.html'%k,'w').write(v)
