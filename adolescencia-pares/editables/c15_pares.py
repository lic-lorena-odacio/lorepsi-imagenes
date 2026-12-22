from kit import *
OUT='/home/claude/render/out/adolescencia-pares'; N=9
S={}
S[1]=(C['crema'],f'''{foto('amigos-muro',0,0,1080,780,'0','50% 55%')}
<div class="abs" style="left:0;top:780px;width:1080px;height:3px;background:{C['oro']}"></div>
{acu('menta2',700,1000,480,0,.5)}
{K(830,'ADOLESCENCIAS')}
<h1 class="abs" style="left:140px;top:880px;width:800px;font-size:86px">El grupo es una <em>necesidad</em></h1>
<p class="abs" style="left:142px;top:1100px;font-size:22px;letter-spacing:3px;color:{GL}">Blakemore (2018)</p>
{desliza(720,1096)}''')
S[2]=(C['menta'],f'''{hdr(2,N)}{acu('arena1',690,960,470,0,.5)}
{T(300,'No es <em>capricho</em>',66)}
{P(430,'La importancia de los pares en la adolescencia no es superficialidad: es una tarea del desarrollo.',37)}
{card(700,f'<p style="font-size:34px;line-height:1.42">Separarse un poco de la familia y construir pertenencia con otros de la misma edad es parte de <b>formar una identidad propia</b>.</p>')}''')
S[3]=(C['crema'],f'''{hdr(3,N)}{acu('lavanda2',-150,920,470,0,.45)}
{T(290,'Un cerebro <em>muy social</em>',62)}
{P(410,'Las redes del cerebro que procesan qué piensan y sienten los demás siguen madurando durante la adolescencia.',35)}
{card(680,f'<p style="font-size:34px;line-height:1.42">Por eso la mirada de los pares pesa tanto: la <b>exclusión</b> duele más y la <b>aceptación</b> importa más que en otras edades.</p>',C['menta'])}''')
def edad(x,lab,sym,bg):
    return f'''<div class="abs" style="left:{x}px;top:560px;width:250px;height:330px;border-radius:26px;background:{bg};text-align:center">
<p class="lora" style="font-size:110px;color:{C['violeta']};margin-top:40px">{sym}</p><p style="font-size:29px;font-weight:600;margin-top:20px;line-height:1.25">{lab}</p></div>'''
S[4]=(C['arena'],f'''{hdr(4,N)}
{K(280,'UN EXPERIMENTO')}
{T(330,'Con pares <em>mirando</em>',60)}
{P(430,'Gardner y Steinberg (2005) propusieron un juego de manejo simulado a 306 personas, solas o acompañadas.',29)}
{edad(140,'Adolescentes<br>13 a 16','↑',C['crema'])}{edad(415,'Jóvenes<br>18 a 22','↑',C['crema'])}{edad(690,'Adultos<br>24 o más','≈',C['menta'])}
{P(940,'Con pares presentes, adolescentes y jóvenes arriesgaron más. En adultos, casi no cambió.',31)}''')
S[5]=(C['crema'],f'''{hdr(5,N)}{acu('verde1',690,940,470,0,.55)}
{T(290,'La misma fuerza <em>también cuida</em>',60)}
{P(450,'Esa sensibilidad a los otros no solo empuja al riesgo. También empuja a ayudar, a aprender y a sostener a un amigo que la está pasando mal.',35)}
{P(800,'El grupo puede ser un lugar de riesgo o un lugar de cuidado. Depende mucho de qué grupo y de qué adultos hay alrededor.',32,extra=f'font-family:Lora;font-style:italic;color:{C["violeta"]}')}''')
S[6]=(C['menta'],f'''{foto('amigos-muro',540,0,540,1350,'0','70% 50%')}
<div class="abs" style="left:536px;top:0;width:4px;height:1350px;background:{C['oro']}"></div>
{hdr(6,N)}
<h2 class="abs" style="left:140px;top:300px;width:370px;font-size:58px">Lo que necesita del <em>adulto</em></h2>
<p class="abs" style="left:140px;top:560px;width:370px;font-size:31px;line-height:1.42">No competir con el grupo.</p>
<p class="abs" style="left:140px;top:680px;width:370px;font-size:31px;line-height:1.42">Interesarse por sus amistades sin interrogar.</p>
<p class="abs" style="left:140px;top:850px;width:370px;font-size:31px;line-height:1.42">Seguir disponible, aunque parezca que no hace falta.</p>''')
S[7]=(C['crema'],f'''{hdr(7,N)}
{T(290,'Para mirar <em>con atención</em>',60)}
{P(390,'No como alarma, sino como señales a conversar:',29,extra=f'color:{GL}')}
{chips(['se aísla por semanas','evita ir al liceo','cambia de grupo de golpe','deja lo que le gustaba','miedo a las redes','duerme mucho o muy poco'],480,C['lavanda'],fs=29)}
{card(870,f'<p style="font-size:30px;line-height:1.42">Si algo de esto se sostiene en el tiempo, vale la pena consultar.</p>',C['menta'])}''')
S[8]=(C['arena'],f'''{hdr(8,N)}{acu('menta1',-150,920,480,0,.5)}
{T(290,'Un grupo que <em>acompaña</em>',62)}
{P(420,'En un grupo terapéutico, coordinado por una psicoterapeuta, el poder de los pares se pone a favor:',34)}
{row(1,'Universalidad','«No soy la única persona a la que le pasa.»',650,C['crema'],ds=29)}
{row(2,'Ensayar vínculos','Practicar decir, escuchar y poner límites.',850,C['crema'],ds=29)}''')
S[9]=cierre(N,C['menta'],'Crecer<br><em>entre otros.</em>')
run(S,OUT)
