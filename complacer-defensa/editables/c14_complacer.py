from kit import *
OUT='/home/claude/render/out/complacer-defensa'; N=9
S={}
S[1]=(C['menta'],f'''{acu('lavanda0',600,-160,600,0,.5)}
<div class="abs" style="left:540px;top:150px;width:420px;height:420px;border-radius:210px;border:3px solid {C['oro']}"></div>
{foto('taza',560,170,380,380,'190px','50% 50%')}
{K(210,'TRAUMA Y RESPUESTAS<br>DE SUPERVIVENCIA',w=360)}
<div class="abs" style="left:110px;top:640px;width:860px;height:490px;background:rgba(242,239,237,.96);border-radius:30px"></div>
<h1 class="abs" style="left:150px;top:690px;width:780px;font-size:96px">Complacer también es una <em>defensa</em></h1>
<p class="abs" style="left:152px;top:1060px;font-size:22px;letter-spacing:3px;color:{GL}">Walker (2013) · Schauer y Elbert (2010)</p>
{desliza(720,1056)}''')
S[2]=(C['crema'],f'''{hdr(2,N)}{acu('arena1',700,980,440,0,.55)}
{T(280,'¿Te suena <em>alguna</em>?',62)}
{quotes(['Pido perdón aunque no hice nada.','Sé lo que el otro necesita antes de que lo diga.','Digo que sí y después me pesa.','Si alguien se enoja, siento que es mi culpa.','Me cuesta saber qué quiero yo.'],400,C['menta'],gap=135,fs=33)}''')
steps=[('Congelamiento','en alerta, sin moverse'),('Huida',''),('Lucha',''),('Inmovilidad','paralizarse con miedo'),('Colapso','el cuerpo se apaga'),('Desmayo','')]
st=''.join(f'''<div class="abs" style="left:{140+(k%2)*410}px;top:{430+(k//2)*190}px;width:390px;height:170px;background:{[C['crema'],C['menta'],C['crema'],C['lavanda'],C['crema'],C['lavanda']][k]};border-radius:24px;padding:26px 30px">
<p class="lora" style="font-size:42px;color:{C['violeta']}">{k+1}</p><p style="font-size:34px;font-weight:600;margin-top:-6px">{a}</p><p style="font-size:26px;color:{GL}">{b}</p></div>''' for k,(a,b) in enumerate(steps))
S[3]=(C['arena'],f'''{hdr(3,N)}
{T(270,'La cascada <em>de defensa</em>',60)}
{P(355,'Schauer y Elbert (2010) la describen como una secuencia:',28)}
{st}''')
S[4]=(C['crema'],f'''<div class="abs" style="left:0;top:0;width:380px;height:1350px;background:{C['lavanda']}"></div>
<div class="abs" style="left:378px;top:0;width:4px;height:1350px;background:{C['oro']}"></div>
{hdr(4,N)}<h1 class="abs" style="left:110px;top:300px;width:240px;font-size:150px;color:{C['violeta']};font-style:italic">+1</h1>
<p class="abs kicker" style="left:110px;top:520px;width:240px;line-height:1.6;color:#2C2C2C">LA QUE SE NOMBRA MENOS</p>
<h2 class="abs" style="left:440px;top:300px;width:520px;font-size:66px"><em>Complacer</em></h2>
<p class="abs" style="left:440px;top:410px;width:520px;font-size:33px;line-height:1.42">Pete Walker (2013) sumó desde la clínica una respuesta más: aplacar a quien representa la amenaza.</p>
<p class="abs" style="left:440px;top:700px;width:520px;font-size:33px;line-height:1.42">Anticiparse, volverse útil, no molestar, estar de acuerdo.</p>
<p class="abs" style="left:440px;top:900px;width:520px;font-size:30px;line-height:1.4;font-family:Lora;font-style:italic;color:{C['violeta']}">Cuando no se puede huir ni enfrentar, acomodarse al otro también protege.</p>''')
S[5]=(C['menta'],f'''{hdr(5,N)}{acu('violeta1',-160,940,460,0,.35)}
{T(320,'Por qué se <em>aprende</em>',66)}
{P(450,'Una niña o un niño no puede huir de quien lo cuida ni enfrentarlo: depende de esa persona para vivir.',38)}
{card(760,f'<p style="font-size:35px;line-height:1.42">Leer los estados del adulto y adelantarse fue <b>inteligencia de supervivencia</b>. Lo que se aprendió para estar a salvo suele seguir activo en los vínculos adultos.</p>')}''')
S[6]=(C['crema'],f'''{foto('taza',0,0,1080,560,'0','50% 55%')}
<div class="abs" style="left:0;top:560px;width:1080px;height:3px;background:{C['oro']}"></div>
<div class="abs" style="left:0;top:0;width:1080px;height:290px;background:linear-gradient(rgba(44,44,44,.45),rgba(44,44,44,0))"></div>
{hdr(6,N,'#F2EFED')}
{K(620,'EL COSTO')}
{T(670,'Perder el <em>propio borde</em>',62)}
{P(800,'Las propias necesidades, el enojo y los límites quedan afuera. En Gestalt lo llamamos confluencia: no saber dónde termino yo y empiezas tú.',32)}''')
S[7]=(C['arena'],f'''{hdr(7,N)}
{T(280,'Amabilidad <em>no es</em> complacencia',58)}
{compare(440,'Amabilidad',['Nace de la libertad.','Puede decir que no.','Deja calma.'],'Complacencia defensiva',['Nace del miedo.','No puede decir que no.','Deja cansancio o resentimiento.'],C['crema'],C['lavanda'],h=520,fs=31)}
{P(1010,'No son dos tipos de persona: es una estrategia que se activa más o menos según el vínculo y el momento.',27,extra=f'color:{GL}')}''')
S[8]=(C['crema'],f'''{hdr(8,N)}{acu('menta1',690,950,460,0,.55)}
{T(280,'Lo que <em>ayuda</em>',62)}
{row(1,'Notar el momento','El cuerpo avisa antes: un nudo, la respiración corta.',390,C['menta'],ds=28)}
{row(2,'Hacer una pausa','«Lo pienso y te digo» da tiempo para saber qué quiero.',590,C['arena'],ds=28)}
{row(3,'Practicar pequeños no','Primero en vínculos donde decir que no es seguro.',790,C['menta'],ds=28)}
{row(4,'Compasión','Con la parte que aprendió a protegerse así.',990,C['arena'],ds=28)}''')
S[9]=cierre(N,C['menta'],'Elegir,<br><em>no complacer.</em>',acus=acu('arena0',-120,-80,560,0,.55)+acu('lavanda2',650,880,520,20,.5))
run(S,OUT)
