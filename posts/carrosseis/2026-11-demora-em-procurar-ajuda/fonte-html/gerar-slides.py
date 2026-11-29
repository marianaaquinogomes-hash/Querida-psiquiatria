import math
S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
src=open(S+'gen2.py').read(); exec(src[:src.index('P={}')])
def contorno(cor,r):
    s=[]
    for k in (1,.7,.4):
        for a in range(24):
            t=a/24*math.pi*2; s.append(f'{math.cos(t)*r*k:.1f}px {math.sin(t)*r*k:.1f}px 0 {cor}')
    return ','.join(s)
cur=lambda t,c='#9B506E',fs='1.08em':f'<span class="C" style="color:{c};-webkit-text-stroke:1.6px {c};font-size:{fs}">{t}</span>'
P={}
# CAPA
P[0]=page('rosa',f'''
<div class="a c P" style="left:0;right:0;top:150px;font-size:34px;letter-spacing:.05em">POR QUE TANTOS PAIS</div>
<div class="a c R" style="left:40px;right:40px;top:205px;font-size:110px;line-height:1">demoram a<br>procurar ajuda</div>
<div class="a c C" style="left:0;right:0;top:418px;font-size:92px;-webkit-text-stroke:1.6px #4a1c2e">na psiquiatria infantil?</div>
<div class="ph" style="left:165px;right:165px;top:570px;height:560px"><img src="{m(27)}" style="object-position:50% 60%"></div>
<div class="a P" style="right:135px;top:590px;font-size:30px;background:#FCC8BF;border:2px solid #4a1c2e;padding:2px 20px 6px;transform:rotate(4deg);z-index:5">arrasta pro lado</div>
''')
# 1
P[1]=page('creme',f'''
<div class="a c R" style="left:80px;right:80px;top:230px;font-size:86px">Nem sempre a demora<br>em procurar ajuda<br>é {cur("descuido.")}</div>
<div class="a" style="left:170px;right:170px;top:600px;display:flex;flex-direction:column;gap:8px">
<div class="pil" style="font-size:44px">Às vezes, é medo.</div><div class="pil" style="font-size:44px">Às vezes, é dúvida.</div>
<div class="pil" style="font-size:38px;line-height:1.2;padding:18px 40px 22px">Às vezes, é não saber o que fazer<br>com aquilo que já se percebe.</div></div>''')
# 2
q2=['“É só uma fase.”','“Depois melhora.”','“Cada criança tem seu tempo.”','“Eu também era assim.”']
P[2]=page('rosa',f'''
<div class="a R" style="left:90px;top:150px;font-size:88px">No começo, parece<br>{cur("pouca coisa.")}</div>
<div class="ph" style="left:0;right:0;top:400px;height:330px"><img src="{m(20)}" style="object-position:50% 22%"></div>
<div class="a P" style="left:90px;right:90px;top:780px;font-size:44px;line-height:1.55">{"<br>".join(f'<span style="background:#D6E5DA;padding:2px 14px 6px">{q}</span>' for q in q2)}</div>
<div class="a P" style="left:90px;right:90px;top:1135px;font-size:36px">E, por algum tempo, essas explicações <b>tranquilizam.</b></div>''')
# 3
cards=['Com a culpa.','Com as expectativas.','Com a sensação de responsabilidade.']
P[3]=page('vinho',f'''
<div class="a c P" style="left:60px;right:60px;top:160px;font-size:38px;color:#F7EFEA">Porque perceber que um filho pode não estar bem</div>
<div class="a c R" style="left:0;right:0;top:270px;font-size:104px">mexe com<br>muita coisa.</div>
<div class="a" style="left:0;right:0;top:530px;display:flex;flex-direction:column;align-items:center;gap:14px">
{"".join(f'<div class="P" style="border:2px solid #FCC8BF;color:#FCC8BF;font-size:40px;padding:10px 34px 14px;transform:rotate({r}deg) translateX({x}px)">{c}</div>' for c,r,x in zip(cards,[-2,2,-1.5],[-60,50,0]))}</div>
<div class="a c P" style="left:120px;right:120px;top:830px;font-size:36px;color:#F7EFEA">E com aquela pergunta que muitos pais fazem em silêncio:</div>
<div class="a c C" style="left:60px;right:60px;top:950px;font-size:84px;line-height:1.15;-webkit-text-stroke:1.5px #FCC8BF">“Será que estou fazendo<br>alguma coisa errada?”</div>''','#F7EFEA')
# 4
tags=['“Ele é muito<br>sensível.”','“Ela é muito<br>apegada.”','“Ele sempre<br>foi agitado.”','“É o jeito<br>dela.”']
pos=['left:110px;top:520px;transform:rotate(-3deg)','right:100px;top:525px;transform:rotate(4deg)','left:80px;top:810px;transform:rotate(3deg)','right:110px;top:800px;transform:rotate(-4deg)']
P[4]=page('creme',f'''
<div class="a c P" style="left:0;right:0;top:170px;font-size:40px">Então, a família tenta</div>
<div class="a c R" style="left:0;right:0;top:230px;font-size:104px">explicar de<br>outro {cur("jeito.")}</div>
<div class="ph" style="left:150px;right:150px;top:560px;height:330px"><img src="{m(0)}" style="object-position:50% 40%"></div>
{"".join(f'<div class="a P c" style="{p};z-index:6;background:#FCC8BF;color:#4a1c2e;font-size:34px;line-height:1.1;padding:10px 24px 14px;border-radius:14px">{t}</div>' for t,p in zip(tags,pos))}
<div class="a c P" style="left:100px;right:100px;top:1000px;font-size:40px">E pode ser mesmo.</div>
<div class="a c R" style="left:0;right:0;top:1065px;font-size:64px">Mas, às vezes, existe {cur("algo além.","#9B506E","1.1em")}</div>''')
# 5
it=['no sono,','na irritabilidade,','nas dores físicas,','no isolamento,','na dificuldade de aprender,','nas mudanças de comportamento.']
cells="".join(f'<div class="P c" style="font-size:40px;padding:16px 0 18px;{"" if k>=4 else "border-bottom:2px solid #4a1c2e"}">{x}</div>' for k,x in enumerate([it[0],it[3],it[1],it[4],it[2],it[5]]))
P[5]=page('rosa',f'''
<div class="a c P" style="left:110px;right:110px;top:150px;font-size:38px">Porque nem sempre uma criança consegue colocar em palavras aquilo que sente.</div>
<div class="a c R" style="left:0;right:0;top:330px;font-size:96px">O sofrimento<br>pode {cur("aparecer:")}</div>
<div class="a" style="left:110px;right:110px;top:600px;display:grid;grid-template-columns:1fr 1fr;column-gap:40px">{cells}</div>
<div class="a" style="left:539px;top:600px;width:2px;height:370px;background:#4a1c2e"></div>
<div class="a c R" style="left:0;right:0;top:1050px;font-size:72px">Nem sempre <span class="C" style="color:#9B506E;-webkit-text-stroke:1.6px #9B506E;font-size:1.1em">parece</span><br>sofrimento.</div>''')
# 6
P[6]=page('vinho',f'''
<div class="ph" style="inset:0"><img src="{m(21)}" style="object-position:40% 40%;filter:saturate(.6) brightness(.55) contrast(.95)"></div>
<div class="a P" style="left:90px;top:170px;font-size:40px;color:#F7EFEA">E, aos poucos, a família vai se</div>
<div class="a C" style="left:80px;top:230px;font-size:150px;color:#FCC8BF;-webkit-text-stroke:2px #FCC8BF">adaptando.</div>
<div class="a" style="left:90px;top:470px;display:flex;flex-direction:column;gap:12px;align-items:flex-start">
{"".join(f'<div class="P" style="font-size:42px;color:#F7EFEA;border-left:4px solid #FCC8BF;padding-left:20px">{x}</div>' for x in ['Vai contornando.','Vai evitando situações.','Vai reorganizando a rotina.'])}</div>
<div class="a P" style="left:90px;right:120px;top:780px;font-size:40px;color:#F7EFEA">Até que aquilo que antes causava preocupação começa a <b>parecer normal.</b></div>
<div class="a" style="left:90px;top:1000px;width:260px;height:3px;background:#FCC8BF"></div>
<div class="a P" style="left:90px;right:120px;top:1030px;font-size:36px;color:#FCC8BF;font-style:italic">Mesmo quando já compromete a qualidade de vida de todos.</div>''','#F7EFEA')
# 7
def bal(t,css,flip=False,fs=36):
    tr='transform:scaleX(-1);' if flip else ''
    return f'<div class="a" style="{css};width:470px;height:270px"><svg viewBox="0 0 360 250" style="position:absolute;inset:0;width:100%;height:100%;{tr}overflow:visible"><path d="M95,196.6 A170,100 0 1 0 49.8,174.3 L12,238 Z" fill="none" stroke="#4a1c2e" stroke-width="3.5"/></svg><div class="P c" style="position:absolute;left:40px;right:40px;top:0;height:228px;display:flex;align-items:center;justify-content:center;font-size:{fs}px;line-height:1.15">{t}</div></div>'
P[7]=page('creme',f'''
<div class="a c P" style="left:0;right:0;top:150px;font-size:40px">Quando pensam em procurar ajuda,</div>
<div class="a c R" style="left:0;right:0;top:210px;font-size:104px">surgem outras {cur("vozes.")}</div>
{bal("“É falta de<br>limite.”","left:110px;top:380px")}
{bal("“Na minha época<br>não existia isso.”","left:500px;top:560px",True)}
{bal("“Hoje em dia tudo<br>virou transtorno.”","left:130px;top:740px")}
<div class="a c P" style="left:110px;right:110px;top:1080px;font-size:36px">E, no meio de tantas opiniões, muitos pais começam a <b>duvidar daquilo que eles mesmos percebem.</b></div>''')
# 8 (adesivo)
medos=['Do rótulo.','Da medicação.','Do julgamento.','Do que aquela avaliação pode revelar.']
P[8]=page('rosa',f'''
<div class="a c R" style="left:40px;right:40px;top:150px;font-size:110px;line-height:1.08;color:#FCC8BF;-webkit-text-stroke:0;letter-spacing:0;text-shadow:{contorno('#4a1c2e',22)}">Há também o medo<br>do diagnóstico.</div>
<div class="a" style="left:100px;right:100px;top:450px;display:flex;flex-wrap:wrap;justify-content:center;gap:14px">
{"".join(f'<div class="pil" style="font-size:38px;padding:10px 32px 14px">{x}</div>' for x in medos)}</div>
<div class="a c P" style="left:110px;right:110px;top:760px;font-size:40px">Mas procurar ajuda <b>não significa confirmar a existência de um transtorno.</b></div>
<div class="a c P" style="left:0;right:0;top:930px;font-size:40px">Significa permitir que aquela dificuldade seja</div>
<div class="a c C" style="left:0;right:0;top:995px;font-size:120px">compreendida.</div>''')
# 9
P[9]=page('creme',f'''
<div class="ph" style="left:0;right:0;top:0;height:500px"><img src="{m(1)}" style="object-position:50% 62%"></div>
<div class="a" style="left:0;right:0;top:500px;bottom:0;background:radial-gradient(ellipse 60% 50% at 30% 30%,#c27d8a,transparent 70%),#B36978"></div>
<div class="a c R" style="left:0;right:0;top:560px;font-size:80px;color:#F7EFEA;-webkit-text-stroke:2px #F7EFEA">Nem todo comportamento<br>difícil é um {cur("transtorno.","#FCC8BF")}</div>
<div class="a" style="left:240px;right:240px;top:790px;height:3px;background:#F7EFEA"></div>
<div class="a c P" style="left:100px;right:100px;top:830px;font-size:36px;color:#F7EFEA">Mas, quando uma dificuldade é intensa, persistente ou começa a comprometer a vida da criança, <b>merece atenção.</b></div>
<div class="a c P" style="left:100px;right:100px;top:1040px;font-size:38px;color:#F7EFEA">Não é preciso esperar que ela piore.<br><b>Nem que a família chegue à exaustão.</b></div>''','#F7EFEA')
# 10
P[10]=page('vinho',f'''
<div class="a c R" style="left:0;right:0;top:300px;font-size:130px">Avaliar cedo<br>não é {cur("rotular.","#FCC8BF")}</div>
<div class="a" style="left:300px;right:300px;top:640px;height:3px;background:#FCC8BF"></div>
<div class="a c P" style="left:120px;right:120px;top:700px;font-size:46px;color:#F7EFEA;line-height:1.35">É ampliar a chance de <b>cuidado, compreensão e intervenção</b> no tempo certo.</div>''','#F7EFEA')
for k,v in P.items(): open(S+'dem/s%02d.html'%k,'w').write(v)
