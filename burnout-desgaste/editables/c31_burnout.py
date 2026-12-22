from kit import *
OUT='/home/claude/render/out/burnout-desgaste'; N=9
S={}
S[1]=(C['arena'],f'''{foto('vela-derretida',540,0,540,1350,'0','50% 40%')}
<div class="abs" style="left:536px;top:0;width:4px;height:1350px;background:{C['oro']}"></div>
{acu('menta0',-160,-120,560,0,.5)}
{K(520,'28 DE ABRIL · SALUD EN EL TRABAJO',w=380)}
<h1 class="abs" style="left:140px;top:640px;width:380px;font-size:74px">Burnout no es <em>solo cansancio</em></h1>
<p class="abs" style="left:142px;top:1060px;width:380px;font-size:22px;letter-spacing:3px;color:{GL}">OMS (CIE-11) · Maslach y Leiter (2016)</p>
{desliza(140,1130)}''')
S[2]=(C['crema'],f'''{hdr(2,N)}{acu('lavanda1',690,960,470,0,.45)}
{T(290,'Qué dice <em>la OMS</em>',62)}
{P(410,'La CIE-11 lo describe como síndrome de desgaste ocupacional: el resultado del estrés crónico en el trabajo que no se ha manejado con éxito.',35)}
{card(740,f'<p style="font-size:33px;line-height:1.42">No lo clasifica como enfermedad, sino como un problema relacionado con el trabajo.</p>',C['menta'])}''')
S[3]=(C['menta'],f'''{hdr(3,N)}
{T(290,'Tres <em>dimensiones</em>',64)}
{row(1,'Agotamiento','Falta de energía, sensación de estar vacía o vacío.',430,C['crema'])}
{row(2,'Distancia','Sentimientos negativos o cínicos hacia el trabajo.',650,C['crema'])}
{row(3,'Ineficacia','Sensación de no rendir y de no lograr nada.',870,C['crema'])}''')
S[4]=(C['arena'],f'''{hdr(4,N)}{acu('menta2',-160,960,460,0,.5)}
{T(290,'Solo en el <em>trabajo</em>',62)}
{P(410,'La OMS reserva este término para el contexto laboral y pide no usarlo para otras áreas de la vida.',35)}
{card(700,f'<p style="font-size:33px;line-height:1.42">El trabajo de cuidados que no se paga también desgasta, aunque no entre en esta definición.</p>',C['crema'])}''')
S[5]=(C['crema'],f'''{foto('vela-derretida',0,0,1080,600,'0','50% 30%')}
<div class="abs" style="left:0;top:600px;width:1080px;height:3px;background:{C['oro']}"></div>
<div class="abs" style="left:0;top:0;width:1080px;height:290px;background:linear-gradient(rgba(44,44,44,.45),rgba(44,44,44,0))"></div>
{hdr(5,N,'#F2EFED')}
{T(660,'No es <em>debilidad</em>',64)}
{P(790,'Christina Maslach y Michael Leiter, que lo investigan hace décadas, lo ubican en el contexto: surge de un desajuste sostenido entre la persona y las condiciones de su trabajo.',31)}''')
def cell(x,y,t,bg): return f'<div class="abs" style="left:{x}px;top:{y}px;width:390px;height:150px;border-radius:26px;background:{bg};text-align:center"><p class="lora" style="font-size:36px;font-style:italic;color:{C["violeta"]};line-height:150px">{t}</p></div>'
S[6]=(C['menta'],f'''{hdr(6,N)}
{T(290,'Seis <em>áreas</em> del trabajo',62)}
{P(400,'Cuando alguna falla de forma sostenida, aumenta el riesgo:',30)}
{cell(140,500,'carga',C['crema'])}{cell(550,500,'control',C['arena'])}
{cell(140,680,'reconocimiento',C['arena'])}{cell(550,680,'comunidad',C['crema'])}
{cell(140,860,'justicia',C['crema'])}{cell(550,860,'valores',C['arena'])}''')
S[7]=(C['arena'],f'''{hdr(7,N)}
{T(290,'Algunas <em>señales</em>',62)}
{chips(['el domingo a la tarde pesa','ya no importa lo que antes importaba','cuesta concentrarse','irritabilidad','el cuerpo avisa: sueño, dolores'],420,C['crema'],fs=31)}
{card(860,f'<p style="font-size:30px;line-height:1.42">Si alguna se repite, vale la pena consultar con profesionales de la salud.</p>',C['menta'])}''')
S[8]=(C['crema'],f'''{hdr(8,N)}{acu('lavanda2',700,1000,420,0,.4)}
{K(290,'PARA GUARDAR')}
{T(340,'Más que <em>autocuidado</em>',62)}
{quotes(['¿Cuál de las seis áreas me pesa más?','¿Qué se puede negociar?','¿Con quién puedo hablarlo en el trabajo?','¿Qué necesito para recuperar energía?'],480,C['arena'],gap=150,fs=33)}''')
S[9]=cierre(N,C['menta'],'No es<br><em>debilidad.</em>',acus=acu('arena0',-120,-80,560,0,.6)+acu('lavanda1',650,880,520,20,.45))
run(S,OUT)
