S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
g=open(S+'gir5d.py').read(); exec(g[:g.index('\nP={}')])
E=lambda top,fs=46: epoca('Mas na sua época era...','Meu amor, ela não chegou. Ela fez uma entrada triunfal!',top,AMEIXA,fs=fs)
Pr=lambda top: pratica('Amiga, você tá simplesmente babilônica nesse look!','',top)
V={}
V['a']=pg('rosa',f'''{foto('n066','50% 40%',590,110,400,520)}
<div class="a Rb" style="left:82px;top:230px;font-size:128px;line-height:.92">babi-<br>lônica</div>
{E(670)}{Pr(910)}''')
V['b']=pg('rosa',f'''{foto('n066','50% 40%',90,110,400,520)}
<div class="a Rb" style="left:540px;top:230px;font-size:120px;line-height:.92">babi-<br>lônica</div>
{E(670)}{Pr(910)}''')
V['c']=pg('rosa',f'''{foto('n066','50% 35%',90,110,900,470)}
<div class="a Rb" style="left:82px;top:615px;font-size:124px">babilônica</div>
{E(770,44)}{Pr(975)}''')
for k,v in V.items(): open(S+f'bab/{k}.html','w').write(v)
