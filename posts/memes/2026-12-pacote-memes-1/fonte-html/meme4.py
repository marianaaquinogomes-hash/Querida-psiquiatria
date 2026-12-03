import json
from PIL import Image
S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
t=open(S+'meme/meme3.py').read(); exec(t[:t.index('V={}')])
N=json.load(open(S+'nov.json'))
def box(k,maxw=860,maxh=700):
    im=Image.open(N[k]).convert('RGB')
    if k=='n076': im=im.crop((0,24,im.width,im.height))
    im.save(S+f'meme/{k}.jpg'); w,h=im.size; r=w/h
    W,H=(maxw,int(maxw/r)) if maxw/r<=maxh else (int(maxh*r),maxh)
    return max(W,520),max(min(H,maxh),420)
PILL=lambda s,fs=50:f'<div class="a" style="left:0;right:0;top:1100px;display:flex;justify-content:center"><div class="R" style="background:{VINHO};color:#FCC8BF;font-size:{fs}px;padding:14px 46px 20px;border-radius:60px;transform:rotate(-2deg);box-shadow:0 12px 26px rgba(66,30,40,.2);white-space:nowrap">{s}</div></div>'
L=[('m01','rosa','Quando a escola manda mensagem às 7h da manhã','boa coisa não é','n018','50% 40%',''),
('m02','creme','Eu explicando pela quinta vez que o tempo de tela acabou',None,'n019','50% 40%',PILL('“só mais um vídeo”')),
('m03','rosa','Deixei ele brincar sozinho por cinco minutos','autonomia, né?','n070','50% 50%',''),
('m04','creme','A sala depois de um fim de semana sem telas','valeu cada almofada','n052','50% 50%',''),
('m05','rosa','Ele quando eu digo “vamos conversar sobre o que aconteceu”','lá vem…','n001','50% 30%',''),
('m06','creme','A gente quando a rotina da casa finalmente encaixa',None,'n076','50% 50%','')]
for k,cls,tit,sub,img,pos,pill in L:
    w,h=box(img,860,(740 if len(tit)<48 else 690) if sub else (680 if pill else 800))
    top=(470 if len(tit)<48 else 500) if sub else 330
    if pill: top=360; h=min(h,640)
    open(S+f'meme/{k}.html','w').write(m(cls,tit,sub,img,w,h,top,pos,pill))
