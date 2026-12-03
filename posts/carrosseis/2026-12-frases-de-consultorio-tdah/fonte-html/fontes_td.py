# uso: python3 fontes.py saida.png "linha|r" "linha|i" ...
import sys,numpy as np
from PIL import Image,ImageDraw,ImageFont
S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
im=np.asarray(Image.open(S+'vf4.png').convert('RGB')).astype(float)
old=np.array([216,170,171.]);target=np.array([0xF4,0xC3,0xBE],float)
dist=np.sqrt(((im-old)**2).sum(2));w=np.clip((48-dist)/20,0,1)
out=im*(1-w[...,None])+np.clip(im+(target-old),0,255)*w[...,None]
r,g=im[...,0],im[...,1];tt=np.zeros(dist.shape,bool);tt[415:485,415:655]=True
tw=np.clip(((r-g)-55)/15,0,1)*tt;out=out*(1-tw[...,None])+np.array([0x9B,0x50,0x6E])*tw[...,None]
base=Image.fromarray(out.astype(np.uint8));d=ImageDraw.Draw(base)
reg='/usr/share/fonts/opentype/inter/Inter-Regular.otf';ita='/usr/share/fonts/opentype/inter/Inter-Italic.otf'
f=ImageFont.truetype(reg,20);d.rectangle((447,1015,668,1040),fill=(252,250,242));asc=f.getbbox('D')[1];d.text((452,1020-asc),'Dra. Mariana Aquino •',font=f,fill=(50,50,48))
L=['Faraone SV et al. Nat Rev Dis Primers, 2015.','Faraone SV et al. World Federation of ADHD','International Consensus Statement, 2021.','Faraone SV, Larsson H. Mol Psychiatry, 2019.','Lange KW et al. ADHD Atten Def Hyp Disord, 2010.','Layton TJ et al. N Engl J Med, 2018.','Shaw P et al. PNAS, 2007.','Wolraich ML et al. (AAP). Pediatrics, 2019.','Young S et al. BMC Psychiatry, 2020.','APA. DSM-5-TR, 2022.']
f=ImageFont.truetype(reg,25);y=515
for t in L:
    wd=f.getlength(t);d.text((540-wd/2,y),t,font=f,fill=(0x4A,0x1C,0x2E));y+=33
base.save(S+'td/s11.png')
