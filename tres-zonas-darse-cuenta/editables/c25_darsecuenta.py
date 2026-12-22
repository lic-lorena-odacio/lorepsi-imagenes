from kit import *
OUT='/home/claude/render/out/tres-zonas-darse-cuenta'; N=10
S={}
S[1]=(C['crema'],f'''{acu('menta0',-160,-120,600,0,.55)}{acu('arena2',720,1000,420,0,.5)}
<div class="abs" style="left:140px;top:150px;width:800px;height:640px;border-radius:320px 320px 24px 24px;border:3px solid {C['oro']}"></div>
{foto('mano-persiana',160,170,760,600,'300px 300px 18px 18px','40% 50%')}
{K(850,'PSICOTERAPIA GESTÁLTICA')}
<h1 class="abs" style="left:140px;top:900px;width:820px;font-size:80px">Las tres zonas del <em>darse cuenta</em></h1>
<p class="abs" style="left:142px;top:1150px;font-size:22px;letter-spacing:3px;color:{GL}">John O. Stevens (1971)</p>
{desliza(720,1146)}''')
S[2]=(C['arena'],f'''{hdr(2,N)}{acu('lavanda1',690,960,470,0,.45)}
{T(290,'Todo empieza por <em>notar</em>',62)}
{P(420,'En Gestalt, el darse cuenta es el punto de partida: notar lo que está pasando ahora, antes de explicarlo o de juzgarlo.',35)}
{card(740,f'<p style="font-size:33px;line-height:1.42">John O. Stevens, en su libro <i>El darse cuenta</i>, lo ordenó en tres zonas.</p>')}''')
circ=lambda x,y,r,bg,t: f'<div class="abs" style="left:{x-r}px;top:{y-r}px;width:{2*r}px;height:{2*r}px;border-radius:{r}px;background:{bg};border:2px solid {C["oro"]}"></div><p class="abs lora" style="left:{x-r}px;top:{y-22}px;width:{2*r}px;text-align:center;font-size:34px;font-style:italic;color:{C["violeta"]}">{t}</p>'
S[3]=(C['crema'],f'''{hdr(3,N)}
{T(290,'Tres <em>zonas</em>',64)}
{circ(330,560,160,C['menta'],'Externa')}{circ(750,560,160,C['arena'],'Interna')}{circ(540,850,160,C['lavanda'],'Intermedia')}
{P(1060,'Lo que percibo afuera, lo que siento adentro y lo que hace mi mente.',30,extra='text-align:center')}''')
def zona(i,bg,n,nom,defi,ejs,cb,v):
    q=''.join(f'<p class="lora" style="font-size:32px;font-style:italic;line-height:1.4;margin-top:10px">{e}</p>' for e in ejs)
    if v==0:
        b=f'''<p class="abs lora" style="left:140px;top:270px;font-size:150px;color:{C['oro']};opacity:.7;line-height:1">{n}</p>{T(450,nom,66)}{P(550,defi,34)}{card(800,q,cb)}'''
    elif v==1:
        b=f'''<div class="abs" style="left:0;top:0;width:300px;height:1350px;background:{cb}"></div><div class="abs" style="left:298px;top:0;width:4px;height:1350px;background:{C['oro']}"></div><p class="abs lora" style="left:80px;top:520px;width:140px;text-align:center;font-size:200px;color:{C['violeta']};line-height:1">{n}</p>{T(300,nom,64,w=600,left=360)}{P(420,defi,33,w=580,left=360)}{card(780,q,'#F2EFED',left=360,w=580)}'''
    else:
        b=f'''<div class="abs" style="left:760px;top:260px;width:180px;height:180px;border-radius:90px;border:3px solid {C['oro']};text-align:center"><p class="lora" style="font-size:110px;color:{C['violeta']};line-height:170px">{n}</p></div>{T(300,nom,64,w=600)}{P(480,defi,34)}{card(760,q,cb)}{acu('menta2',-160,980,440,0,.45)}'''
    return (bg,b+hdr(i,N))
S[4]=zona(4,C['menta'],1,'Zona <em>externa</em>','Lo que llega por los sentidos: lo que veo, escucho, huelo, toco y saboreo.',['Ahora me doy cuenta de la luz en la ventana.','Ahora me doy cuenta del ruido de la calle.'],C['crema'],0)
S[5]=zona(5,C['arena'],2,'Zona <em>interna</em>','Lo que pasa adentro de la piel: respiración, tensiones, temperatura, latidos, emociones en el cuerpo.',['Ahora me doy cuenta de que aprieto los hombros.','Ahora me doy cuenta de un nudo en el estómago.'],C['menta'],1)
S[6]=zona(6,C['crema'],3,'Zona <em>intermedia</em>','La actividad de la mente: pensar, recordar, planificar, imaginar, anticipar, juzgar.',['Ahora me doy cuenta de que estoy pensando en mañana.','Ahora me doy cuenta de que me estoy juzgando.'],C['arena'],2)
S[7]=(C['menta'],f'''{foto('mano-persiana',0,0,1080,560,'0','45% 50%')}
<div class="abs" style="left:0;top:560px;width:1080px;height:3px;background:{C['oro']}"></div>
<div class="abs" style="left:0;top:0;width:1080px;height:290px;background:linear-gradient(rgba(44,44,44,.45),rgba(44,44,44,0))"></div>
{hdr(7,N,'#F2EFED')}
{T(620,'Cuando la mente <em>se adueña</em>',58)}
{P(780,'Muchas veces vivimos en la zona intermedia: anticipando lo que puede pasar o imaginando lo que el otro piensa. Eso nos aleja de lo que de verdad está pasando, afuera y adentro.',31)}''')
S[8]=(C['crema'],f'''{hdr(8,N)}{acu('lavanda2',700,1000,420,0,.4)}
{K(290,'PARA GUARDAR · 3 MINUTOS')}
{T(340,'Ahora me <em>doy cuenta</em> de…',62)}
{row(1,'Completa la frase','En voz alta o por escrito, una y otra vez.',520,C['menta'])}
{row(2,'Pasa de zona en zona','Afuera, adentro, la mente. Sin elegir qué es lo correcto.',730,C['arena'])}
{row(3,'Observa','¿Adónde vuelves más seguido? ¿Qué zona cuesta más?',940,C['menta'])}''')
S[9]=(C['arena'],f'''{hdr(9,N)}
{T(290,'Darse cuenta <em>no es</em> cambiar',62)}
{P(420,'Arnold Beisser lo llamó la teoría paradójica del cambio: el cambio ocurre cuando una persona se vuelve lo que es, no cuando intenta ser lo que no es.',34)}
{card(760,f'<p class="lora" style="font-size:35px;font-style:italic;color:{C["violeta"]};line-height:1.38">Notar lo que hay abre la posibilidad de elegir.</p>',C['crema'])}''')
S[10]=cierre(N,C['menta'],'Notar para<br><em>elegir.</em>',acus=acu('arena0',-120,-80,560,0,.6)+acu('lavanda1',650,880,520,20,.45))
run(S,OUT)
