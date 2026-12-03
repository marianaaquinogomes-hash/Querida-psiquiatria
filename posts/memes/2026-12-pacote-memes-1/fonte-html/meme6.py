import json
from PIL import Image
S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
t=open(S+'meme/meme3.py').read(); exec(t[:t.index('V={}')])
N=json.load(open(S+'nov.json'))
def box(k,maxw=820,maxh=640):
    im=Image.open(N[k]).convert('RGB'); im.save(S+f'meme/{k}.jpg'); w,h=im.size; r=w/h
    return (maxw,int(maxw/r)) if maxw/r<=maxh else (int(maxh*r),maxh)
PILL=lambda s,top,fs=56:f'<div class="a" style="left:0;right:0;top:{top}px;display:flex;justify-content:center"><div class="R" style="background:{VINHO};color:#FCC8BF;font-size:{fs}px;padding:14px 50px 20px;border-radius:60px;transform:rotate(-2deg);box-shadow:0 12px 26px rgba(66,30,40,.2);white-space:nowrap">{s}</div></div>'
L=[('n01','rosa','Como foi na escola hoje?',None,'n016','50% 40%','“Nada.”'),
('n02','creme','Eu: a gente sai em 5 minutos',None,'n023','50% 50%','“Cadê meu outro sapato?”'),
('n03','rosa','A psiquiatra perguntando se ele dorme bem',None,'n036','50% 50%','“Define bem.”'),
('n04','creme','Ele disse “tô frustrado” em vez de jogar o brinquedo','eu, emocionada','n032','50% 40%',None),
('n05','rosa','Quando os adultos da casa falam a mesma língua','a birra perde a plateia','n007','50% 40%',None),
('n06','creme','Hora de desligar a tela',None,'n028','50% 50%','“O mundo vai acabar.”')]
for k,cls,tit,sub,img,pos,pill in L:
    lines=1 if len(tit)<26 else (2 if len(tit)<52 else 3)
    tt=90+lines*74+(80 if sub else 0)+60
    w,h=box(img,820,1060-tt if pill else 1170-tt)
    top=tt; ptop=top+h+60
    open(S+f'meme/{k}.html','w').write(m(cls,tit,sub,img,w,h,top,pos,PILL(pill,ptop) if pill else ''))
