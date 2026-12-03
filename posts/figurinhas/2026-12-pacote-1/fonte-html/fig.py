import json
S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
src=open(S+'tdah.py').read(); exec(src[:src.index('def frase(')])
NOV=json.load(open(S+'nov.json'))
def doc(body): return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS} html,body{{margin:0;background:transparent}} #post{{width:1024px;height:1024px;background:transparent!important;position:relative}}</style></head><body><div id="post">{body}</div></body></html>'
def foto(k,pos,txt,bg,fg,rot=-4,fs=80,font='R',ring=ROSE):
    return doc(f'''
<div class="a" style="left:192px;top:80px;width:640px;height:640px;border-radius:50%;background:{ring};transform:rotate({rot}deg)"></div>
<div class="ph" style="left:212px;top:100px;width:600px;height:600px;border-radius:50%"><img src="file://{NOV[k]}" style="object-position:{pos};filter:saturate(.9) sepia(.08) brightness(1.04)"></div>
<div class="a" style="left:40px;right:40px;top:610px;display:flex;justify-content:center"><div class="{font}" style="background:{bg};color:{fg};font-size:{fs}px;line-height:1.05;padding:24px 52px 30px;border-radius:70px;transform:rotate({-rot/2}deg);text-align:center;{'-webkit-text-stroke:1.2px '+fg+';' if font=='R' else 'font-weight:700;'}">{txt}</div></div>
{sp('left:210px;top:110px',PESSEGO,100)}{sp('right:215px;top:530px',SALVIA,64)}''')
def tipo(shape,txt,bg,fg,fs=92,sub=''):
    shp={'nuvem':'border-radius:46% 54% 50% 50% / 60% 55% 45% 40%','coracao':'','selo':'border-radius:50%','pilula':'border-radius:220px'}[shape]
    h=720 if shape!='pilula' else 420
    return doc(f'''
<div class="a" style="left:112px;top:{(1024-h)//2}px;width:800px;height:{h}px;background:{bg};{shp};display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:40px;box-sizing:border-box">
 <div class="R" style="font-size:{fs}px;line-height:1.02;color:{fg};-webkit-text-stroke:1.6px {fg}">{txt}</div>
 {f'<div class="C" style="font-size:84px;color:{fg};-webkit-text-stroke:1px {fg};margin-top:14px">{sub}</div>' if sub else ''}</div>
{sp('right:150px;top:'+str((1024-h)//2+10)+'px',PESSEGO if bg!=PESSEGO else ROSE,110)}{sp('left:160px;bottom:'+str((1024-h)//2+20)+'px',SALVIA,70)}''')
F={
'01-paciencia':foto('n004','50% 40%','paciência<br>em construção',VINHO,'#FCC8BF'),
'02-raiva':foto('n005','50% 35%','tô com raiva<br>(e tudo bem)',PESSEGO,VINHO,4),
'03-consegui':foto('n011','50% 40%','consegui!',SALVIA,VINHO,-3,100),
'04-combinado':foto('n006','50% 30%','combinado<br>é combinado',ROSE,'#fff',3),
'05-ja-vou':foto('n009','50% 40%','já vou!<br><span style="font-size:50px">(daqui a pouquinho)</span>','#fff',VINHO,-4),
'06-mandou-bem':foto('n013','40% 35%','mandou bem!',VINHO,'#FCC8BF',4,90),
'07-acolhe':tipo('nuvem','acolhe<br>primeiro,',PESSEGO,VINHO,116,'corrige depois'),
'08-birra':tipo('selo','birra<br>não é<br>manha',VINHO,'#FCC8BF',128),
'09-orgulho':tipo('pilula','tô orgulhosa<br>de você',ROSE,'#fff',110),
'10-sono-rotina':tipo('nuvem','sono, rotina<br>e abraço',SALVIA,VINHO,116),
}
for k,v in F.items(): open(S+f'fig/{k}.html','w').write(v)
print(' '.join(S+f'fig/{k}.html' for k in F))
