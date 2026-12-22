from kit import *
OUT='/home/claude/render/out/interrumpir-el-contacto'; N=10
S={}
S[1]=(C['menta'],f'''{foto('manos-alcanzan',0,0,1080,1350,'0','50% 40%')}
<div class="abs" style="left:110px;top:740px;width:860px;height:470px;background:rgba(242,239,237,.96);border-radius:30px"></div>
{K(780,'PSICOTERAPIA GESTÁLTICA',left=150)}
<h1 class="abs" style="left:150px;top:830px;width:780px;font-size:80px">Cinco formas de <em>interrumpir</em> el contacto</h1>
<p class="abs" style="left:152px;top:1150px;font-size:22px;letter-spacing:3px;color:{GL}">Polster y Polster (1973)</p>
{desliza(720,1146)}''')
S[2]=(C['crema'],f'''{hdr(2,N)}{acu('menta1',690,960,470,0,.55)}
{T(290,'¿Qué es el <em>contacto</em>?',62)}
{P(420,'En Gestalt, el contacto es el encuentro en el límite entre yo y lo otro: una persona, una emoción, el ambiente.',35)}
{card(700,f'<p style="font-size:34px;line-height:1.42">Ahí ocurren el <b>darse cuenta</b>, el intercambio y el crecimiento. Cuando el contacto se interrumpe, la necesidad queda sin completarse.</p>',C['menta'])}''')
def mec(i,bg,n,nom,defi,ej,v=0):
    cb='#F2EFED' if bg!=C['crema'] else C['menta']
    q=f'<p class="lora" style="font-size:34px;font-style:italic;line-height:1.36">{ej}</p>'
    if v==0:
        body=f'''<p class="abs lora" style="left:140px;top:270px;font-size:150px;color:{C['oro']};opacity:.7;line-height:1">{n}</p>{T(450,f'<em>{nom}</em>',72)}{P(560,defi,36)}{card(860,q,cb)}{acu('lavanda1',700,1000,420,0,.4)}'''
    elif v==1:
        body=f'''<div class="abs" style="left:760px;top:260px;width:180px;height:180px;border-radius:90px;border:3px solid {C['oro']};text-align:center"><p class="lora" style="font-size:110px;color:{C['violeta']};line-height:170px">{n}</p></div>{T(300,f'<em>{nom}</em>',72,w=600)}{P(480,defi,36)}{card(720,q,cb)}{acu('menta2',-160,960,460,0,.5)}'''
    elif v==2:
        body=f'''<div class="abs" style="left:0;top:0;width:300px;height:1350px;background:{C['crema']}"></div><div class="abs" style="left:298px;top:0;width:4px;height:1350px;background:{C['oro']}"></div><p class="abs lora" style="left:90px;top:520px;width:140px;text-align:center;font-size:200px;color:{C['violeta']};line-height:1">{n}</p>{T(300,f'<em>{nom}</em>',68,w=600,left=360)}{P(420,defi,34,w=580,left=360)}{card(800,q,'#F2EFED',left=360,w=580)}{hdr(i,N)}'''
    elif v==3:
        body=f'''<div class="abs" style="left:140px;top:280px;width:800px;height:170px;border-radius:85px;background:{C['crema']}"></div><p class="abs lora" style="left:180px;top:300px;font-size:110px;color:{C['oro']};line-height:1.2">{n}</p><h2 class="abs" style="left:300px;top:322px;width:600px;font-size:66px"><em>{nom}</em></h2>{P(540,defi,36)}{card(800,q,'#F2EFED')}{acu('verde0',690,1000,440,0,.5)}'''
    else:
        body=f'''{acu('arena1',-120,-100,520,0,.55)}<p class="abs lora" style="left:0;top:250px;width:1080px;text-align:center;font-size:140px;color:{C['oro']};opacity:.75;line-height:1">{n}</p>{T(420,f'<em>{nom}</em>',72,extra='text-align:center')}{P(540,defi,36,extra='text-align:center')}{card(820,q,cb,border=False,extra='text-align:center')}'''
    return (bg,hdr(i,N)+body)
S[3]=mec(3,C['arena'],1,'Introyección','Tragar entero lo que viene de afuera, sin masticarlo: normas, mandatos, opiniones.','«Hay que…», «Tengo que…», «Una buena madre siempre…»',0)
S[4]=mec(4,C['crema'],2,'Proyección','Ver en el otro lo que es propio y no se reconoce.','«Me mira con bronca», cuando la bronca es mía.',1)
S[5]=mec(5,C['menta'],3,'Retroflexión','Volver hacia adentro lo que iba hacia el otro: hacerse lo que se querría hacer, o darse lo que se querría recibir.','Apretar la mandíbula en lugar de decir. Criticarse en lugar de reclamar.',2)
S[6]=mec(6,C['arena'],4,'Deflexión','Esquivar el encuentro directo, enfriar el contacto.','El chiste a tiempo, cambiar de tema, hablar en general, no mirar.',3)
S[7]=mec(7,C['crema'],5,'Confluencia','Borrar el límite entre yo y el otro: no saber dónde termino yo y empiezas tú.','«Nosotros pensamos…», «Si tú estás bien, yo estoy bien».',4)
S[8]=(C['lavanda'],f'''{foto('manos-alcanzan',0,0,1080,560,'0','50% 45%')}
<div class="abs" style="left:0;top:560px;width:1080px;height:1350px;background:{C['menta']}"></div>
<div class="abs" style="left:0;top:560px;width:1080px;height:3px;background:{C['oro']}"></div>
{hdr(8,N,'#F2EFED')}
{K(620,'NO SON ERRORES')}
{T(670,'Fueron <em>ajustes creativos</em>',62)}
{P(800,'Cada una fue la mejor forma posible de seguir en contacto en un momento en que el encuentro pleno no era posible. El problema es cuando se vuelven automáticas.',32)}''')
S[9]=(C['crema'],f'''{hdr(9,N)}{acu('lavanda2',-150,920,470,0,.45)}
{T(290,'En sesión, <em>qué y cómo</em>',60)}
{P(400,'Más que el porqué, la Gestalt pregunta por el proceso:',30,extra=f'color:{GL}')}
{quotes(['¿Qué estás haciendo ahora?','¿Cómo lo estás haciendo?','¿Qué sientes en el cuerpo mientras lo dices?'],500,C['menta'],gap=150,fs=35)}''')
S[10]=cierre(N,C['arena'],'Volver<br><em>al contacto.</em>',acus=acu('menta0',-120,-80,560,0,.6)+acu('lavanda1',650,880,520,20,.5))
run(S,OUT)
