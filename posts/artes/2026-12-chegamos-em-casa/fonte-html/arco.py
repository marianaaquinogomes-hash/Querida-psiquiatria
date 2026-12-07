S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
src=open(S+'tdah.py').read(); exec(src[:src.index('def frase(')])
F='file://'+S+'arco/foto.png'
def pg(cls,body): return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div id="post" class="{cls}">{body}<div class="tex"></div><div class="tex2"></div><div class="grao"></div></div></body></html>'
TOP=f'<div class="a P" style="left:60px;right:60px;top:52px;display:flex;justify-content:space-between;font-size:21px;color:{VINHO};z-index:12"><span>Dra. Mariana Aquino</span><span>Psiquiatria Infantil</span></div>'
ROD=f'<div class="rod" style="color:{VINHO}">Dra Mariana Aquino | <b>Psiquiatria Infantil</b></div>'
def arco(l,t,w,h,off=18,c=VINHO):
    r=w//2
    return f'''<div class="a" style="left:{l+off}px;top:{t+off}px;width:{w}px;height:{h}px;border-radius:{r}px {r}px 34px 34px;background:{c};z-index:4"></div>
<div class="a" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px;border-radius:{r}px {r}px 34px 34px;overflow:hidden;border:10px solid #fff;box-sizing:border-box;z-index:5;box-shadow:0 14px 30px rgba(66,30,40,.18)"><img src="{F}" style="width:100%;height:100%;object-fit:cover;object-position:50% 60%"></div>'''
H=lambda css,s=34,c=ROSE: f'<svg class="a" viewBox="0 0 24 24" style="{css};width:{s}px;height:{s}px;z-index:9"><path d="M12 21s-7-4.5-9.5-9A5.2 5.2 0 0 1 12 6a5.2 5.2 0 0 1 9.5 6c-2.5 4.5-9.5 9-9.5 9z" fill="{c}"/></svg>'
# opção 1: título Roca + Cretina, arco central grande
o1=pg('rosa',f'''{TOP}
<div class="a c" style="left:0;right:0;top:130px"><div class="R" style="font-size:118px;color:{VINHO}">Chegamos</div><div class="C" style="font-size:96px;color:{AMEIXA};-webkit-text-stroke:1.5px {AMEIXA};margin-top:4px">em casa!</div></div>
{arco(250,400,580,820)}
{sp('left:170px;top:470px',CREME,56)}{sp('right:150px;top:1100px',SALVIA,44)}
{H('right:190px;top:420px',38,ROSE)}{H('left:200px;top:1000px',30,AMEIXA)}
{ROD}''')
# opção 2: creme, título igual ao modelo, arco + etiqueta
o2=pg('creme',f'''{TOP}
<div class="a R c" style="left:0;right:0;top:120px;font-size:112px;color:{AMEIXA};-webkit-text-stroke:2px {AMEIXA};line-height:1">Chegamos<br>em casa!</div>
{arco(260,390,560,800,18,PESSEGO)}
<div class="a P" style="left:0;right:0;top:1218px;display:flex;justify-content:center;z-index:12"><div style="background:{VINHO};color:{PESSEGO};border-radius:40px;padding:10px 34px 13px;font-size:28px"><span class="C" style="font-size:36px;-webkit-text-stroke:1px {PESSEGO}">a nova rotina começa agora</span></div></div>
{sp('left:180px;top:450px',ROSE,52)}{H('right:180px;top:1080px',36,ROSE)}''')
o2=o2  # sem rodapé para não colidir com a etiqueta
open(S+'arco/o1.html','w').write(o1); open(S+'arco/o2.html','w').write(o2)
fim=pg('creme',f'''{TOP}
<div class="a R c" style="left:0;right:0;top:135px;font-size:92px;color:{AMEIXA};-webkit-text-stroke:2px {AMEIXA};line-height:1.02">Saímos dois e<br>voltamos três.</div>
{arco(270,380,540,780,18,PESSEGO)}
<div class="a C c" style="left:0;right:0;top:1205px;font-size:66px;color:{VINHO};-webkit-text-stroke:1.2px {VINHO}">e uma bolsa cheia de dúvidas</div>
{sp('left:185px;top:440px',ROSE,52)}{H('right:180px;top:1060px',36,ROSE)}{sp('right:190px;top:400px',SALVIA,40)}''')
open(S+'arco/fim.html','w').write(fim)
