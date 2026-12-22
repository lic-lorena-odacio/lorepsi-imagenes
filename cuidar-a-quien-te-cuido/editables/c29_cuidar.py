from kit import *
OUT='/home/claude/render/out/cuidar-a-quien-te-cuido'; N=9
S={}
S[1]=(C['arena'],f'''{foto('manos-mayores',0,0,1080,1350,'0','50% 55%')}
<div class="abs" style="left:110px;top:760px;width:860px;height:450px;background:rgba(242,239,237,.96);border-radius:30px"></div>
{K(800,'CUIDADOS Y VEJEZ',left=150)}
<h1 class="abs" style="left:150px;top:850px;width:780px;font-size:84px">Cuidar a quien <em>te cuidó</em></h1>
<p class="abs" style="left:152px;top:1140px;font-size:22px;letter-spacing:3px;color:{GL}">Zarit y colegas (1980)</p>
{desliza(720,1136)}''')
S[2]=(C['crema'],f'''{hdr(2,N)}{acu('menta1',690,960,470,0,.5)}
{T(290,'Cuando los roles <em>se invierten</em>',60)}
{P(470,'Madres, padres, tías o abuelos empiezan a necesitar ayuda. Muchas veces, el cuidado termina recayendo en una sola persona de la familia, sin que nadie lo haya hablado.',34)}
{card(840,f'<p style="font-size:32px;line-height:1.42">Lo que empezó como una ayuda puntual se vuelve, de a poco, una tarea de todos los días.</p>',C['arena'])}''')
S[3]=(C['menta'],f'''{hdr(3,N)}
{K(290,'UN NOMBRE PARA ESO')}
{T(340,'La <em>sobrecarga</em> de quien cuida',60)}
{P(500,'Steven Zarit y su equipo estudiaron en 1980 el peso que sienten los familiares que cuidan a personas mayores. Su escala para medir la sobrecarga se sigue usando hoy.',33)}
{chips(['sin tiempo propio','la salud se resiente','la vida social se achica','no saber cuánto más se puede'],820,C['crema'],fs=30)}''')
S[4]=(C['crema'],f'''{foto('manos-mayores',540,0,540,1350,'0','50% 60%')}
<div class="abs" style="left:536px;top:0;width:4px;height:1350px;background:{C['oro']}"></div>
{hdr(4,N)}
{T(300,'Todo <em>junto</em>',62,w=380)}
{P(420,'Amor, cansancio, culpa, enojo, ternura, impaciencia, tristeza.',32,w=380)}
{card(760,f'<p style="font-size:30px;line-height:1.42">Sentir enojo o ganas de que termine no borra el amor.</p>',C['menta'],w=380,pad='30px 34px')}''')
S[5]=(C['arena'],f'''{hdr(5,N)}{acu('lavanda1',700,980,440,0,.4)}
{T(290,'Un duelo <em>en vida</em>',62)}
{P(410,'Erich Lindemann lo llamó duelo anticipado: empezar a despedirse de alguien antes de su muerte.',35)}
{card(680,f'<p style="font-size:33px;line-height:1.42">En las demencias se vuelve muy concreto: la persona está, pero ya no es como era. Ese dolor también merece lugar.</p>',C['crema'])}''')
S[6]=(C['crema'],f'''{hdr(6,N)}
{T(290,'No puede ser de <em>una sola persona</em>',60)}
{row(1,'Repartir','Hablar en familia quién hace qué, y por escrito si ayuda.',540,C['menta'])}
{row(2,'Pedir','Ayudas concretas: un día, un trámite, una noche.',750,C['arena'])}
{row(3,'Aceptar','Que otras personas lo hagan distinto.',960,C['menta'])}''')
S[7]=(C['menta'],f'''{hdr(7,N)}{acu('arena2',-150,940,460,0,.55)}
{K(290,'EN URUGUAY')}
{T(340,'El cuidado también es <em>un tema social</em>',58)}
{P(500,'El Sistema Nacional Integrado de Cuidados ofrece apoyos para personas mayores en situación de dependencia:',33)}
{chips(['asistentes personales','teleasistencia','centros de día'],720,C['crema'],fs=32)}
{P(900,'Informarse sobre estos apoyos es parte de cuidar.',30,extra=f'color:{GL}')}''')
S[8]=(C['arena'],f'''{hdr(8,N)}
{K(290,'PARA GUARDAR')}
{T(340,'Preguntas para <em>quien cuida</em>',60)}
{quotes(['¿Quién me cuida a mí?','¿Qué tarea podría delegar esta semana?','¿Qué necesito yo, hoy?','¿A quién le puedo contar cómo estoy?'],480,C['crema'],gap=150,fs=33)}''')
S[9]=cierre(N,C['crema'],'Cuidar a<br><em>quien cuida.</em>')
run(S,OUT)
