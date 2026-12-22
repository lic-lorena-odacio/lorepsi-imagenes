from kit import *
OUT='/home/claude/render/out/rumiar-no-es-resolver'; N=9
S={}
S[1]=(C['crema'],f'''{acu('lavanda0',-160,-120,600,0,.4)}{acu('menta2',720,1000,420,0,.5)}
<div class="abs" style="left:280px;top:150px;width:680px;height:680px;border-radius:340px;border:3px solid {C['oro']}"></div>
{foto('escalera-espiral',300,170,640,640,'320px','50% 50%')}
{K(870,'PENSAMIENTO REPETITIVO')}
<h1 class="abs" style="left:140px;top:920px;width:820px;font-size:84px">Rumiar <em>no es</em> resolver</h1>
<p class="abs" style="left:142px;top:1120px;font-size:22px;letter-spacing:3px;color:{GL}">Nolen-Hoeksema (1991) · Watkins (2008)</p>
{desliza(720,1116)}''')
S[2]=(C['arena'],f'''{hdr(2,N)}{acu('menta1',690,960,470,0,.5)}
{T(290,'¿Qué es <em>rumiar</em>?',64)}
{P(410,'Darle vueltas una y otra vez a lo que preocupa o duele: por qué pasó, qué significa, qué dice de mí, qué hubiera pasado si…',35)}
{card(720,f'<p style="font-size:33px;line-height:1.42">Se siente como pensar para encontrar una salida. Muchas veces es un circuito que vuelve al mismo lugar.</p>',C['crema'])}''')
S[3]=(C['crema'],f'''{hdr(3,N)}
{K(290,'LO QUE MOSTRÓ LA INVESTIGACIÓN')}
{T(340,'Más vueltas, <em>más tiempo</em>',62)}
{P(470,'Susan Nolen-Hoeksema encontró que las personas que respondían a la tristeza rumiando seguían deprimidas por más tiempo que quienes podían hacer algo que las sacara de ese circuito.',34)}
{card(830,f'<p style="font-size:32px;line-height:1.42">Rumiar tiñe el pensamiento con el ánimo bajo y frena la acción.</p>',C['menta'])}''')
S[4]=(C['menta'],f'''{hdr(4,N)}{acu('arena2',-150,940,460,0,.5)}
{T(290,'Un proceso <em>transdiagnóstico</em>',60)}
{P(420,'Edward Watkins reunió décadas de estudios: el pensamiento repetitivo negativo aparece en muchos cuadros distintos.',33)}
{chips(['depresión','ansiedad generalizada','ansiedad social','estrés postraumático','insomnio','problemas de salud física'],650,C['crema'],fs=31)}''')
S[5]=(C['arena'],f'''{foto('escalera-espiral',0,0,1080,620,'0','50% 60%')}
<div class="abs" style="left:0;top:620px;width:1080px;height:3px;background:{C['oro']}"></div>
<div class="abs" style="left:0;top:0;width:1080px;height:290px;background:linear-gradient(rgba(44,44,44,.45),rgba(44,44,44,0))"></div>
{hdr(5,N,'#F2EFED')}
{T(680,'No todo pensar <em>daña</em>',60)}
{P(820,'Watkins mostró que pensar una y otra vez en algo puede ayudar o empeorar las cosas. La diferencia está en cómo se piensa.',32)}''')
S[6]=(C['crema'],f'''{hdr(6,N)}
{K(290,'LA DIFERENCIA')}
{compare(360,'Abstracto',['¿Por qué siempre me pasa a mí?','¿Qué dice esto de mí?','¿Qué hice mal en mi vida?'],'Concreto',['¿Qué pasó exactamente?','¿Qué parte depende de mí?','¿Cuál es el próximo paso?'],C['arena'],C['menta'],h=560,fs=29)}
{P(980,'Lo abstracto y evaluativo suele dejarnos peor. Lo concreto, centrado en el cómo, suele ayudar.',28)}''')
S[7]=(C['menta'],f'''{hdr(7,N)}{acu('lavanda1',700,980,440,0,.4)}
{T(290,'Señales de que <em>estás rumiando</em>',60)}
{row(1,'Sin novedad','Llevas un rato y no llegaste a nada nuevo.',470,C['crema'])}
{row(2,'Peor que antes','Te sientes peor que cuando empezaste.',680,C['crema'])}
{row(3,'Sin respuesta','Vuelves a preguntas que no tienen respuesta posible.',890,C['crema'])}''')
S[8]=(C['arena'],f'''{hdr(8,N)}
{K(290,'PARA GUARDAR')}
{T(340,'Qué puede <em>ayudar</em>',62)}
{items(['Pasar del por qué al cómo.','Volver al cuerpo y a lo que tengo alrededor.','Escribir la preocupación y ponerle un tiempo.','Hablarlo con alguien, en lugar de pensarlo a solas.'],480,C['crema'],gap=150,fs=32)}''')
S[9]=cierre(N,C['crema'],'Del por qué<br><em>al cómo.</em>')
run(S,OUT)
