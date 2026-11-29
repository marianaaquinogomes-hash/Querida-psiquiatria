S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
src=open(S+'ads.py').read(); exec(src[:src.index('A={}')])
import re
h=story('rosa','''
<div class="a" style="left:70px;top:490px;width:940px;height:940px;border-radius:50%;border:3px solid rgba(74,28,46,.2)"></div>
<div class="a c" style="left:120px;right:120px;top:560px;height:800px;display:flex;flex-direction:column;justify-content:center;align-items:center">
<div class="R" style="font-size:118px;line-height:1.02">Quando<br>procurar um<br>psiquiatra</div>
<div class="C" style="font-size:156px;color:#9B506E;-webkit-text-stroke:2px #9B506E;margin-top:6px">infantil?</div></div>''')
h=re.sub(r'<div class="rod"[^>]*>.*?</div>','',h,count=1)
open(S+'destaque.html','w').write(h)
