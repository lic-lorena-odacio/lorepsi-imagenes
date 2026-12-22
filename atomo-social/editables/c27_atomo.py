from kit import *
OUT='/home/claude/render/out/atomo-social'; N=10
S={}
S[1]=(C['crema'],f'''{foto('hilo-rojo',0,0,1080,1350,'0','35% 50%')}
<div class="abs" style="left:110px;top:760px;width:860px;height:450px;background:rgba(242,239,237,.96);border-radius:30px"></div>
{K(800,'PSICODRAMA',left=150)}
<h1 class="abs" style="left:150px;top:850px;width:780px;font-size:84px">Tu <em>átomo social</em></h1>
<p class="abs" style="left:152px;top:990px;width:760px;font-size:32px;line-height:1.35">Un mapa de los vínculos que te sostienen</p>
<p class="abs" style="left:152px;top:1140px;font-size:22px;letter-spacing:3px;color:{GL}">Jacob L. Moreno</p>
{desliza(720,1136)}''')
S[2]=(C['menta'],f'''{hdr(2,N)}{acu('arena2',690,960,470,0,.55)}
{T(290,'Nadie existe <em>solo</em>',64)}
{P(420,'Jacob Levy Moreno, creador del psicodrama, pensaba a cada persona en relación. Llamó átomo social al núcleo de las personas con las que tenemos un vínculo emocionalmente significativo.',34)}
{card(760,f'<p style="font-size:33px;line-height:1.42">Mirar ese mapa también es una forma de conocerse.</p>',C['crema'])}''')
S[3]=(C['crema'],f'''{hdr(3,N)}
{T(290,'¿Quiénes <em>entran</em>?',62)}
{chips(['familia','amistades','pareja','colegas','vecinas y vecinos','personas que ya murieron','personas con las que hay conflicto','personas que extraño'],430,C['arena'],fs=31)}
{card(880,f'<p style="font-size:31px;line-height:1.42">No cuenta solo con quién hablo cada día: cuenta quién importa, para bien o para mal.</p>',C['menta'])}''')
def nodo(x,y,r,bg,t,fs=24): return f'<div class="abs" style="left:{x-r}px;top:{y-r}px;width:{2*r}px;height:{2*r}px;border-radius:{r}px;background:{bg};border:2px solid {C["oro"]};text-align:center"><p style="font-size:{fs}px;font-weight:600;line-height:{2*r}px">{t}</p></div>'
cx,cy=540,720
rings=''.join(f'<div class="abs" style="left:{cx-r}px;top:{cy-r}px;width:{2*r}px;height:{2*r}px;border-radius:{r}px;border:2px dashed {C["violeta"]};opacity:.35"></div>' for r in (190,320,440))
S[4]=(C['arena'],f'''{hdr(4,N)}
{T(270,'Un <em>mapa</em> de cercanías',56,extra='text-align:center',w=800)}
{rings}{nodo(cx,cy,78,C['crema'],'YO',34)}
{nodo(700,600,46,C['menta'],'')}{nodo(400,840,46,C['menta'],'')}{nodo(330,520,40,C['crema'],'')}
{nodo(840,880,40,C['crema'],'')}{nodo(200,760,34,C['lavanda'],'')}{nodo(940,640,34,C['menta'],'')}
<svg class="abs" style="left:0;top:0" width="1080" height="1350"><line x1="540" y1="720" x2="700" y2="600" stroke="{C['oro']}" stroke-width="3"/><line x1="540" y1="720" x2="400" y2="840" stroke="{C['oro']}" stroke-width="3"/><line x1="540" y1="720" x2="840" y2="880" stroke="{C['violeta']}" stroke-width="3" stroke-dasharray="10 9"/></svg>
{P(1110,'La distancia muestra qué tan cerca sientes a cada persona.',28,extra='text-align:center')}''')
S[5]=(C['crema'],f'''{hdr(5,N)}{acu('lavanda2',700,1000,420,0,.4)}
{K(290,'PARA GUARDAR · EJERCICIO')}
{T(340,'Dibuja <em>tu átomo</em>',62)}
{row(1,'Tú en el centro','Un círculo en el medio de una hoja.',470,C['menta'],ds=27)}
{row(2,'Las personas','Ubícalas más cerca o más lejos, según cómo las sientes.',650,C['arena'],ds=27)}
{row(3,'Los lazos','Línea continua si el vínculo te nutre, punteada si tiene tensión.',830,C['menta'],ds=27)}''')
S[6]=(C['menta'],f'''{hdr(6,N)}
{K(290,'DESPUÉS DE DIBUJAR')}
{T(340,'Mira el <em>dibujo</em>',62)}
{quotes(['¿Quién está más cerca? ¿Quién, más lejos?','¿Hay alguien en un lugar que no elegiste?','¿Quién falta?','¿Dónde te gustaría que estuviera cada persona?'],480,C['crema'],gap=150,fs=33)}''')
S[7]=(C['arena'],f'''{hdr(7,N)}{acu('menta1',-150,940,460,0,.5)}
{T(290,'El átomo <em>cambia</em>',64)}
{P(410,'Una mudanza, un nacimiento, una separación, un duelo o un trabajo nuevo cambian la forma del mapa.',35)}
{card(700,f'<p style="font-size:33px;line-height:1.42">Con los años, muchas personas sienten que su átomo se achica. Notarlo permite cuidar los vínculos que quedan y abrir lugar a otros.</p>',C['crema'])}''')
S[8]=(C['crema'],f'''{foto('hilo-rojo',540,0,540,1350,'0','18% 50%')}
<div class="abs" style="left:536px;top:0;width:4px;height:1350px;background:{C['oro']}"></div>
{hdr(8,N)}
{T(300,'Con <em>cuidado</em>',60,w=380)}
{P(420,'Mirar el propio átomo puede mover emociones intensas: ausencias, conflictos, personas que ya no están.',31,w=380)}
{P(800,'Si algo duele, vale la pena hablarlo con alguien de confianza.',31,w=380)}''')
S[9]=(C['menta'],f'''{hdr(9,N)}
<div class="abs" style="left:140px;top:280px;width:800px;height:170px;border-radius:85px;background:{C['crema']}"></div>
<h2 class="abs" style="left:200px;top:322px;width:700px;font-size:62px">En el <em>psicodrama</em></h2>
{P(540,'El átomo social se puede llevar a escena: ubicar a cada persona en el espacio, cambiar de lugar, hablar desde el rol del otro.',35)}
{card(820,f'<p style="font-size:32px;line-height:1.42">Lo que en la hoja es un dibujo, en el grupo se vuelve experiencia.</p>',C['crema'])}''')
S[10]=cierre(N,C['arena'],'Somos<br><em>con otros.</em>',acus=acu('menta0',-120,-80,560,0,.6)+acu('lavanda1',650,880,520,20,.45))
run(S,OUT)
