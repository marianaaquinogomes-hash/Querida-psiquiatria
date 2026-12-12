import sys,os,subprocess
S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
exec(open(S+sys.argv[1]).read())
from PIL import Image
for nm,D in POST.items():
    d=S+'v2/'+nm+'/'; os.makedirs(d,exist_ok=True)
    for k,v in D.items():
        open(d+'s%02d.html'%k,'w').write(v)
        subprocess.run(['node',S+'shotcapa.js',d+'s%02d.html'%k,d+'s%02d.png'%k],check=True)
    n=len(D); c=Image.new('RGB',(1080*4,1350*((n+3)//4)),'white')
    for i in range(n): c.paste(Image.open(d+'s%02d.png'%(i+1)).convert('RGB'),((i%4)*1080,(i//4)*1350))
    c.resize((1728,int(1350*((n+3)//4)*0.4))).save(S+'v2/'+nm+'.png')
