S='/tmp/claude-0/-home-user-Querida-psiquiatria/dd765379-9e4a-53e2-ba7e-a1a50ea79544/scratchpad/'
g5=open(S+'gir5.py').read(); exec(g5[:g5.index('\nP={}')])
def bl(lbl,termo_,epl,t,ex,tr,top,fk=None,pos='50% 30%',dark=False,fs=120):
    tc=CREME if dark else VINHO; c1=PESSEGO if dark else AMEIXA; c2=PESSEGO if dark else ROSE
    f=f'<div class="a" style="left:780px;top:{top}px;width:210px;height:210px;border-radius:50%;overflow:hidden;z-index:4;border:5px solid {c2}"><img src="{im(fk)}" style="width:100%;height:100%;object-fit:cover;object-position:{pos}"></div>' if fk else ''
    return f'''{f}<div class="a" style="left:90px;top:{top}px;width:900px">
<div class="P" style="font-size:30px;color:{tc}">{lbl}</div>
<div class="Rb" style="font-size:{fs}px;color:{tc};margin-top:2px">{termo_}</div>
<div style="margin-top:14px;{"width:680px" if fk else ""}">{ep(epl,c1,40)}<div class="R" style="font-size:42px;line-height:1.14;color:{tc};-webkit-text-stroke:1px {tc}">“{t}”</div></div>
<div style="margin-top:20px;border-left:5px solid {c2};padding-left:26px">
<div>{C('Na prática:',c2,38)}</div><div class="R" style="font-size:37px;line-height:1.15;color:{tc};-webkit-text-stroke:.8px {tc}">“{ex}”</div>
<div class="P" style="font-size:27px;line-height:1.36;margin-top:6px;color:{tc};opacity:.85">→ {tr}</div></div></div>'''
H='Hoje eles dizem...'; Hc='Hoje eles chamam de...'; E='Mas na sua época era...'
P={}
P[2]=pg('rosa',f'''{bl(H,'old',E,'Isso é mais que óbvio!','Você vai nessa festa?” “Old que sim!','Claro! Com certeza.',80,'gag','50% 25%')}
{SEP(665,AMEIXA)}
{bl(H,'serviu',E,'Arrasou!','A apresentação dela serviu muito.','Ela arrasou na apresentação.',700)}''')
P[3]=pg('creme',f'''{bl(Hc,'hitar',E,'Fazer o maior sucesso!','Essa música vai hitar no TikTok.','Essa música vai fazer o maior sucesso.',80,'n093','50% 35%')}
{SEP(665)}
{bl(Hc,'flopar',E,'Dar um belo de um fiasco.','Meu post flopou, ninguém curtiu.','Meu post não deu certo, quase ninguém curtiu.',700)}''')
P[4]=pg('vinho',f'''{bl(Hc,'situationship',E,'Aquele rolo que ninguém sabia se era namoro ou não.','A gente não namora, é só um situationship.','Estamos ficando, mas sem compromisso definido.',80,'delulu','50% 20%',True,96)}
{SEP(665,ROSE)}
{bl(Hc,'ghosting',E,'Sumir do mapa sem dar satisfação.','Ele me deu ghosting depois do segundo encontro.','Ele sumiu sem dar nenhuma explicação.',700,dark=True)}''',True)
P[5]=pg('rosa',f'''
{lab(Hc,90,120,fs=34)}<div class="a Rb" style="left:82px;top:175px;font-size:150px">FOMO</div>
{foto('n057','50% 30%',590,110,400,420)}
<div class="a" style="left:90px;top:580px">{ep(E,AMEIXA,44)}</div>
{bal('“Nem tô com tanta vontade, mas vou só para não ficar de fora.”','d',VINHO,CREME,660,46,800)}
{pratica('Vou nessa festa só de FOMO.','Vou porque tenho medo de perder alguma coisa que todo mundo vai comentar depois.',900)}''')
P[6]=pg('creme',f'''{bl(Hc,'aesthetic',E,'Ter tudo combinando, cheio de estilo.','Meu quarto ficou muito aesthetic.','Meu quarto ficou bonito e todo combinando.',80,'n067','50% 35%')}
{SEP(665)}
{bl(Hc,'glow up',E,'Dar aquela repaginada no visual e voltar das férias irreconhecível.','Ela teve um glow up nas férias.','Ela voltou das férias com o visual todo renovado.',700)}''')
P[7]=pg('rosa',f'''{bl(Hc,'red flag',E,'Abre o olho, hein! Esse aí não parece ser boa peça.','Ele não deixa ela sair com as amigas? Red flag.','Isso é um sinal de alerta.',80,'tanko','50% 25%')}
{SEP(665,AMEIXA)}
{bl(Hc,'stalkear',E,'Fuxicar a vida dos outros.','Stalkeei o perfil dele até as fotos de 2019.','Olhei todas as fotos antigas dele.',700)}''')
P[8]=pg('vinho',f'''{bl(Hc,'low profile',E,'Ser discreto e não gostar de aparecer.','Eu sou mais low profile, quase não posto nada.','Sou discreto, não gosto de me expor.',80,'n045','50% 50%',True,104)}
{SEP(665,ROSE)}
{bl(Hc,'exposed',E,'Colocar a boca no trombone e contar tudo.','Fizeram um exposed dele no grupo da sala.','Espalharam coisas dele para a turma toda.',700,dark=True)}''',True)
P[9]=pg('creme',f'''
{lab(Hc,90,120,fs=34)}
<div class="a Rb" style="left:82px;top:165px;font-size:200px;z-index:2">cringe</div>
{foto('capa','50% 25%',600,330,390,420)}
<div class="a" style="left:90px;top:440px;width:500px">{ep(E,AMEIXA,36)}<div class="R" style="font-size:56px;line-height:1.12;margin-top:6px;-webkit-text-stroke:1.2px {VINHO}">“Que mico! Que vergonha alheia!”</div></div>
{pratica('Mãe, para de dançar na frente dos meus amigos, que cringe!','Que vergonha alheia! Por favor, para.',880)}''')
P[10]=pg('rosa',f'''{bl(Hc,'crush',E,'Aquela paixonite que fazia você escrever o nome da pessoa no final do caderno.','Ele é meu crush desde o sexto ano.','Sou apaixonada por ele desde o sexto ano.',80,'n007','50% 35%')}
{SEP(665,AMEIXA)}
{bl(Hc,'shippar',E,'Fazer campanha para aqueles dois namorarem.','Eu shippo muito esses dois!','Torço muito para esses dois ficarem juntos.',700,'dix','40% 30%')}''')
for k,v in P.items(): open(S+'g6/s%02d.html'%k,'w').write(v)
