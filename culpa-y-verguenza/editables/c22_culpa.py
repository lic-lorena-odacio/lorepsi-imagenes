from kit import *
OUT='/home/claude/render/out/culpa-y-verguenza'; N=9
S={}
S[1]=(C['crema'],f'''{foto('cara-manos',0,0,540,1350,'0','50% 30%')}
<div class="abs" style="left:540px;top:0;width:4px;height:1350px;background:{C['oro']}"></div>
{acu('lavanda0',640,-140,520,0,.5)}{acu('menta2',700,1000,420,0,.5)}
<p class="abs kicker" style="left:600px;top:330px;width:380px;line-height:1.6">DISTINGUIR<br>PARA COMPRENDER</p>
<h1 class="abs" style="left:600px;top:470px;width:340px;font-size:78px">Culpa <em>no es</em> vergüenza</h1>
<div class="abs" style="left:600px;top:880px;width:100px;height:2px;background:{C['oro']}"></div>
<p class="abs" style="left:600px;top:910px;width:360px;font-size:30px;line-height:1.35">Una mira lo que hice. La otra, lo que soy.</p>
<p class="abs" style="left:600px;top:1090px;font-size:21px;letter-spacing:3px;color:{GL}">Tangney y Dearing (2002)</p>
{desliza(600,1130)}''')
S[2]=(C['menta'],f'''{hdr(2,N)}
{T(280,'La <em>diferencia</em>',62)}
<div class="abs" style="left:140px;top:420px;width:390px;height:440px;background:{C['crema']};border-radius:28px;padding:40px 34px;text-align:center">
<p class="kicker">CULPA</p><p class="lora" style="font-size:52px;font-style:italic;color:{C['violeta']};margin-top:40px;line-height:1.2">«Hice algo mal.»</p><p style="font-size:27px;margin-top:40px">Mira la conducta.</p></div>
<div class="abs" style="left:550px;top:420px;width:390px;height:440px;background:{C['lavanda']};border-radius:28px;padding:40px 34px;text-align:center">
<p class="kicker" style="color:#2C2C2C">VERGÜENZA</p><p class="lora" style="font-size:52px;font-style:italic;margin-top:40px;line-height:1.2">«Soy una mala persona.»</p><p style="font-size:27px;margin-top:40px">Mira a la persona entera.</p></div>
{P(920,'La distinción viene de Helen Block Lewis (1971) y la desarrollaron June Tangney y Ronda Dearing.',27,extra=f'color:{GL}')}''')
def flecha(x,y,t,items,bg):
    li=''.join(f'<p style="font-size:30px;line-height:1.3;margin-top:14px">→ {i}</p>' for i in items)
    return f'<div class="abs" style="left:{x}px;top:{y}px;width:390px;height:470px;background:{bg};border-radius:28px;padding:34px 32px"><p class="lora" style="font-size:40px;font-style:italic;color:{C["violeta"]}">{t}</p>{li}</div>'
S[3]=(C['crema'],f'''{hdr(3,N)}
{T(280,'Hacia dónde <em>empujan</em>',60)}
{flecha(140,410,'La culpa',['reparar','pedir perdón','cambiar la conducta'],C['menta'])}
{flecha(550,410,'La vergüenza',['esconderse','negar o culpar a otros','querer desaparecer'],C['arena'])}
{P(940,'Por eso la culpa suele acercar y la vergüenza, aislar.',33,extra=f'font-family:Lora;font-style:italic;color:{C["violeta"]}')}''')
S[4]=(C['arena'],f'''{hdr(4,N)}{acu('verde1',690,950,460,0,.5)}
{T(290,'En el <em>cuerpo</em>',62)}
{row(1,'Vergüenza','Bajar la mirada, encogerse, calor en la cara, querer que la tierra te trague.',420,C['crema'],ds=30)}
{row(2,'Culpa','Inquietud, volver una y otra vez sobre lo que pasó.',690,C['crema'],ds=30)}''')
S[5]=(C['lavanda'],f'''<div class="abs" style="left:60px;top:60px;width:960px;height:1230px;background:{C['crema']};border-radius:34px"></div>{hdr(5,N)}
{T(290,'Vergüenza <em>y trauma</em>',62)}
{P(410,'Muchas personas que vivieron violencia o abandono cargan vergüenza por lo que les hicieron.',35)}
{card(680,f'<p class="lora" style="font-size:38px;font-style:italic;color:{C["violeta"]};line-height:1.34">La vergüenza no le corresponde a quien sufrió el daño.</p>',C['menta'])}''')
S[6]=(C['menta'],f'''{hdr(6,N)}
{K(290,'TERAPIA CENTRADA EN LA COMPASIÓN')}
{T(340,'Afuera <em>y adentro</em>',60)}
{P(450,'Paul Gilbert distingue dos caras de la vergüenza:',31,extra=f'color:{GL}')}
{row(1,'Vergüenza externa','Lo que creo que los otros piensan de mí.',550,C['crema'],ds=30)}
{row(2,'Vergüenza interna','Cómo me juzgo y me trato yo.',770,C['crema'],ds=30)}''')
S[7]=(C['crema'],f'''{foto('cara-manos',0,0,1080,560,'0','50% 25%')}
<div class="abs" style="left:0;top:560px;width:1080px;height:3px;background:{C['oro']}"></div>
<div class="abs" style="left:0;top:0;width:1080px;height:290px;background:linear-gradient(rgba(44,44,44,.45),rgba(44,44,44,0))"></div>
{hdr(7,N,'#F2EFED')}
{T(620,'De la vergüenza a <em>la responsabilidad</em>',56)}
{P(790,'Separar a la persona de la conducta permite mirar lo que pasó sin hundirse.',32)}
{card(920,'<p class="lora" style="font-size:36px;font-style:italic;line-height:1.4">«Me equivoqué», <span style="font-family:Raleway;font-style:normal;font-size:28px">en lugar de</span> «Soy un desastre».</p>',C['menta'])}''')
S[8]=(C['arena'],f'''{hdr(8,N)}
{T(290,'Preguntas <em>amables</em>',62)}
{quotes(['¿Lo que siento me lleva a reparar o a esconderme?','¿Le hablaría así a alguien que quiero?','¿Qué necesito para poder mirar lo que pasó?'],430,C['crema'],gap=165,fs=34)}''')
S[9]=cierre(N,C['menta'],'Mirarse<br><em>con compasión.</em>')
run(S,OUT)
