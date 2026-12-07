S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
lk=open(S+'look.py').read(); exec(lk[:lk.index('\nP={}')])
Q='O que a internet está ensinando aos nossos meninos sobre a própria aparência?'
V='Vale entender o que existe por trás dessa tendência.'
def q(fs,c=VINHO,mn=AMEIXA):
    return f'O que a internet está ensinando aos nossos <span class="C" style="margin-left:6px;color:{mn};-webkit-text-stroke:1px {mn};font-size:1.15em">meninos</span> sobre a própria aparência?'
C={}
# 1 palavra gigante empilhada + faixa vinho
C[1]=pg('creme',f'''
<div class="a P" style="left:90px;top:120px;font-size:40px">Seu adolescente fala em</div>
<div class="a Rb" style="left:80px;top:180px;font-size:200px;line-height:.86">looks<br>maxxing?</div>
<div class="a" style="left:90px;top:620px">{ep(V,AMEIXA,38)}</div>
<div class="a" style="left:0;right:0;top:820px;height:330px;background:{VINHO}"></div>
<div class="a R" style="left:90px;top:870px;width:900px;font-size:54px;line-height:1.12;color:{CREME};-webkit-text-stroke:1px {CREME}">{q(54,CREME,PESSEGO)}</div>''')
# 2 vinho + título adesivo
ST=f"color:{VINHO};-webkit-text-stroke:0;text-shadow:"+",".join(f"{x}px {y}px 0 {PESSEGO}" for x,y in [(-6,0),(6,0),(0,-6),(0,6),(-4,-4),(4,4),(-4,4),(4,-4),(0,9),(-5,7),(5,7)])
C[2]=pg('vinho',f'''
<div class="a P c" style="left:0;right:0;top:170px;font-size:40px;color:{PESSEGO}">Seu adolescente fala em</div>
<div class="a R c" style="left:0;right:0;top:240px;font-size:126px;letter-spacing:.01em;{ST}">looksmaxxing?</div>
<div class="a" style="left:240px;top:470px;width:600px;height:2px;background:{ROSE}"></div>
<div class="a R c" style="left:120px;right:120px;top:540px;font-size:64px;line-height:1.12;color:{CREME};-webkit-text-stroke:1px {CREME}">{q(64,CREME,PESSEGO)}</div>
<div class="a c" style="left:0;right:0;top:1080px">{ep(V,PESSEGO,42)}</div>''',True)
# 3 espelho de mão
C[3]=pg('rosa',f'''
<div class="a P c" style="left:0;right:0;top:100px;font-size:38px">Seu adolescente fala em</div>
<div class="a Rb c" style="left:0;right:0;top:150px;font-size:112px">looksmaxxing?</div>
<div class="a" style="left:240px;top:350px;width:600px;height:640px;border-radius:50%;background:#F8F5EC;box-shadow:0 0 0 16px {ROSE},0 18px 34px rgba(66,30,40,.2)"></div>
<div class="a" style="left:505px;top:1000px;width:70px;height:150px;border-radius:0 0 35px 35px;background:{ROSE}"></div>
<div class="a R c" style="left:320px;top:520px;width:440px;font-size:50px;line-height:1.14;-webkit-text-stroke:1px {VINHO}">{q(50)}</div>
<div class="a c" style="left:0;right:0;top:1180px">{ep(V,AMEIXA,38)}</div>''')
# 4 nota /10
nums=''.join(f'<div class="R" style="width:72px;height:72px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:34px;-webkit-text-stroke:0;{"background:"+VINHO+";color:"+CREME if n==7 else "border:2.5px solid "+ROSE+";color:"+ROSE}">{n}</div>' for n in range(1,11))
C[4]=pg('creme',f'''
<div class="a P" style="left:90px;top:120px;font-size:40px">Seu adolescente fala em</div>
<div class="a Rb" style="left:82px;top:175px;font-size:124px">looksmaxxing?</div>
<div class="a" style="left:90px;top:380px">{ep('Sua aparência, nota:',AMEIXA,46)}</div>
<div class="a" style="left:90px;top:470px;width:900px;display:flex;justify-content:space-between">{nums}</div>
<div class="a R" style="left:90px;top:640px;width:900px;font-size:62px;line-height:1.12;-webkit-text-stroke:1.2px {VINHO}">{q(62)}</div>
<div class="a" style="left:90px;top:1110px">{pill(V,VINHO,CREME,32)}</div>''')
# 5 barra de busca
C[5]=pg('salvia',f'''
<div class="a P" style="left:90px;top:130px;font-size:40px">Seu adolescente fala em...</div>
<div class="a" style="left:90px;top:210px;width:900px;height:130px;border-radius:70px;background:#F8F5EC;box-shadow:0 12px 26px rgba(66,30,40,.14);display:flex;align-items:center;padding:0 46px;box-sizing:border-box;gap:28px">
<svg width="52" height="52" viewBox="0 0 24 24" fill="none" stroke="{ROSE}" stroke-width="2.6" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5 21 21"/></svg>
<div class="R" style="font-size:66px;-webkit-text-stroke:1.2px {VINHO}">looksmaxxing<span style="color:{ROSE};-webkit-text-stroke:0;font-family:P;font-weight:300">|</span></div></div>
<div class="a R" style="left:90px;top:470px;width:900px;font-size:76px;line-height:1.08;-webkit-text-stroke:1.4px {VINHO}">{q(76)}</div>
<div class="a" style="left:90px;top:1110px">{ep(V,AMEIXA,38)}</div>''')
# 6 celular com feed
C[6]=pg('rosa',f'''
<div class="a P" style="left:90px;top:130px;font-size:38px">Seu adolescente<br>fala em</div>
<div class="a Rb" style="left:82px;top:250px;font-size:96px">looks<br>maxxing?</div>
<div class="a R" style="left:90px;top:520px;width:430px;font-size:44px;line-height:1.14;-webkit-text-stroke:1px {VINHO}">{q(44)}</div>
<div class="a" style="left:90px;top:1100px;width:440px">{ep(V,AMEIXA,36)}</div>
<div class="a" style="left:600px;top:150px;width:390px;height:780px;border-radius:56px;background:{VINHO};padding:22px;box-sizing:border-box;box-shadow:0 18px 34px rgba(66,30,40,.22)">
<div style="width:100%;height:100%;border-radius:38px;background:#F8F5EC;overflow:hidden;position:relative">
<div style="position:absolute;left:24px;right:24px;top:40px;height:260px;border-radius:24px;background:{SALVIA}"></div>
<div style="position:absolute;left:24px;right:24px;top:320px;height:260px;border-radius:24px;background:{PESSEGO}"></div>
<div style="position:absolute;left:24px;right:24px;top:600px;height:200px;border-radius:24px;background:{ROSE}"></div>
<div class="P" style="position:absolute;left:44px;top:250px;font-size:22px;font-weight:700;color:{VINHO}">#looksmaxxing</div>
<div class="P" style="position:absolute;left:44px;top:530px;font-size:22px;font-weight:700;color:{VINHO}">#looksmaxxing</div>
<div style="position:absolute;left:142px;top:135px;width:0;height:0;border-left:44px solid {CREME};border-top:28px solid transparent;border-bottom:28px solid transparent"></div>
<div style="position:absolute;left:142px;top:415px;width:0;height:0;border-left:44px solid {CREME};border-top:28px solid transparent;border-bottom:28px solid transparent"></div></div></div>''')
# 7 editorial: pergunta gigante
C[7]=pg('creme',f'''
<div class="a" style="left:90px;top:120px">{pill('Seu adolescente fala em looksmaxxing?',ROSE,CREME,34)}</div>
<div class="a Rb" style="left:90px;top:300px;width:900px;font-size:104px;line-height:1">O que a internet está ensinando aos nossos <span class="C" style="margin-left:10px;color:{ROSE};-webkit-text-stroke:1.2px {ROSE};font-size:1.1em">meninos</span> sobre a própria aparência?</div>
<div class="a" style="left:90px;top:1060px;width:140px;height:3px;background:{ROSE}"></div>
<div class="a" style="left:90px;top:1090px">{ep(V,AMEIXA,38)}</div>''')
# 8 régua / fita métrica
ticks=''.join(f'<div style="position:absolute;left:{18+i*30}px;top:0;width:2px;height:{36 if i%5==0 else 20}px;background:{VINHO}"></div>' for i in range(34))
tn=''.join(f'<div class="R" style="position:absolute;left:{6+i*150}px;top:40px;font-size:22px;-webkit-text-stroke:0;color:{VINHO}">{i*5}</div>' for i in range(7))
C[8]=pg('rosa',f'''
<div class="a" style="left:-20px;top:120px;width:1120px;height:90px;background:{PESSEGO};transform:rotate(-3deg);box-shadow:0 8px 18px rgba(66,30,40,.15)"><div style="position:relative;margin-left:40px">{ticks}{tn}</div></div>
<div class="a P" style="left:90px;top:300px;font-size:40px">Seu adolescente fala em</div>
<div class="a Rb" style="left:82px;top:355px;font-size:124px">looksmaxxing?</div>
<div class="a R" style="left:90px;top:560px;width:900px;font-size:58px;line-height:1.12;-webkit-text-stroke:1.2px {VINHO}">{q(58)}</div>
<div class="a" style="left:-20px;top:1010px;width:1120px;height:90px;background:{SALVIA};transform:rotate(2deg);box-shadow:0 8px 18px rgba(66,30,40,.15)"><div style="position:relative;margin-left:40px">{ticks}{tn}</div></div>
<div class="a" style="left:90px;top:1150px">{ep(V,AMEIXA,40)}</div>''')
# 9 bloco dividido
C[9]=pg('creme',f'''
<div class="a" style="left:0;right:0;top:0;height:640px;background:{ROSE}"></div>
<div class="a P" style="left:90px;top:150px;font-size:40px;color:{CREME}">Seu adolescente fala em</div>
<div class="a Rb" style="left:82px;top:210px;font-size:150px;line-height:.9;color:{CREME}">looks-<br>maxxing?</div>
<div class="a" style="left:90px;top:1150px;z-index:6;width:520px">{ep(V,AMEIXA,36)}</div>
<div class="a R" style="left:90px;top:740px;width:500px;font-size:54px;line-height:1.12;-webkit-text-stroke:1.2px {VINHO}">{q(54)}</div>
<div class="a" style="left:630px;top:470px;width:370px;height:720px;border-radius:185px 185px 30px 30px;overflow:hidden;z-index:7;box-shadow:0 16px 30px rgba(66,30,40,.2);border:10px solid #F8F5EC"><img src="file://{S}ken/poster.jpg" style="width:100%;height:100%;object-fit:cover;object-position:50% 30%"></div>''')
for k,v in C.items(): open(S+'lkc/c%d.html'%k,'w').write(v)
