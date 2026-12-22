from kit import *
OUT='/home/claude/render/out/carga-mental'; N=10
S={}
S[1]=(C['crema'],f'''<div class="abs" style="left:0;top:0;width:470px;height:1350px;background:{C['verde']}"></div>
<div class="abs" style="left:468px;top:0;width:4px;height:1350px;background:{C['oro']}"></div>
{foto('post-it',140,200,560,640,'24px','40% 50%','border:3px solid '+C['crema'])}
{acu('lavanda1',720,-120,440,0,.5)}
<p class="abs kicker" style="left:740px;top:330px;width:220px;line-height:1.6">8M ·<br>CARGA MENTAL</p>
<div class="abs" style="left:110px;top:880px;width:860px;height:300px;background:rgba(242,239,237,.97);border-radius:30px;box-shadow:0 12px 30px rgba(44,44,44,.12)"></div>
<h1 class="abs" style="left:150px;top:910px;width:800px;font-size:80px">Lo que <em>no se ve</em> también es trabajo</h1>
<p class="abs" style="left:152px;top:1120px;font-size:22px;letter-spacing:3px;color:{GL}">Daminger (2019) · INE (2024)</p>
{desliza(720,1116)}''')
S[2]=(C['menta'],f'''{hdr(2,N)}{acu('arena1',690,960,470,0,.5)}
{T(280,'Antes de hacer, <em>alguien pensó</em>',60)}
{quotes(['Acordarme de la vacuna.','Notar que los championes quedaron chicos.','Saber qué hay para la cena del jueves.','Pensar el regalo del cumple del sábado.'],440,C['crema'],gap=140,fs=34)}''')
def paso(n,t,d,x,y,bg):
    return f'''<div class="abs" style="left:{x}px;top:{y}px;width:390px;height:250px;background:{bg};border-radius:26px;padding:28px 30px">
<p class="lora" style="font-size:46px;color:{C['violeta']}">{n}</p><p class="lora" style="font-size:36px;font-style:italic;margin-top:-4px">{t}</p><p style="font-size:28px;line-height:1.3;margin-top:6px">{d}</p></div>'''
S[3]=(C['crema'],f'''{hdr(3,N)}
{T(270,'El trabajo <em>cognitivo</em> del hogar',58)}
{P(360,'Allison Daminger (2019) lo describió en cuatro partes:',28,extra=f'color:{GL}')}
{paso(1,'Anticipar','Darse cuenta de lo que va a hacer falta.',140,440,C['menta'])}
{paso(2,'Buscar opciones','Averiguar, comparar, pedir datos.',550,440,C['arena'])}
{paso(3,'Decidir','Elegir qué se hace.',140,710,C['arena'])}
{paso(4,'Monitorear','Seguir que se haya hecho y salga bien.',550,710,C['menta'])}''')
S[4]=(C['lavanda'],f'''<div class="abs" style="left:60px;top:60px;width:960px;height:1230px;background:{C['crema']};border-radius:34px"></div>{hdr(4,N)}
{T(290,'Lo que <em>más pesa</em>',62)}
{P(410,'En las 35 parejas que entrevistó, las mujeres anticipaban y monitoreaban más. Decidir era más parejo.',35)}
{card(700,f'<p style="font-size:34px;line-height:1.42">Lo más invisible es lo que empieza <b>antes</b> de la tarea y sigue <b>después</b> de que la tarea terminó.</p>',C['menta'])}''')
S[5]=(C['crema'],f'''{hdr(5,N)}
{K(280,'URUGUAY · INE 2021-2022')}
{T(330,'Horas por semana de trabajo <em>no remunerado</em>',54)}
{hbars([('Mujeres',34.4,C['violeta']),('Varones',20.6,C['verde'])],520,34.4,' h')}
{card(900,f'<p style="font-size:34px;line-height:1.4">Son <b>13,9 horas más por semana</b>: más de una jornada y media de trabajo que no se paga ni se ve.</p>',C['menta'])}''')
S[6]=(C['arena'],f'''{hdr(6,N)}
{K(280,'URUGUAY · CUIDADO INFANTIL')}
{T(330,'¿Quién <em>cuida</em>?',60)}
{donut(73.3,330,700,r=150,sw=40,bg=C['crema'])}{donut(48.6,750,700,r=150,sw=40,col='#2C2C2C',bg=C['crema'])}
<p class="abs" style="left:180px;top:910px;width:300px;text-align:center;font-size:30px;font-weight:600">de las mujeres</p>
<p class="abs" style="left:600px;top:910px;width:300px;text-align:center;font-size:30px;font-weight:600">de los varones</p>
{P(1000,'Porcentaje que participa en el cuidado de niñas y niños de 0 a 12 años. Encuesta de Uso del Tiempo, INE e Inmujeres.',25,extra=f'color:{GL}')}''')
S[7]=(C['menta'],f'''{foto('post-it',0,0,1080,540,'0','50% 50%')}
<div class="abs" style="left:0;top:540px;width:1080px;height:3px;background:{C['oro']}"></div>
<div class="abs" style="left:0;top:0;width:1080px;height:290px;background:linear-gradient(rgba(44,44,44,.4),rgba(44,44,44,0))"></div>
{hdr(7,N,'#F2EFED')}
{K(600,'DESDE LOS FEMINISMOS')}
{T(650,'Lo que llamamos amor <em>también es trabajo</em>',56)}
{P(850,'Silvia Federici lo planteó en los setenta: el trabajo de cuidar y sostener la vida se naturalizó como algo que las mujeres hacen por amor, y por eso no se reconoce.',30)}''')
S[8]=(C['crema'],f'''{hdr(8,N)}{acu('verde1',690,940,470,0,.55)}
{T(290,'Una cabeza <em>que no descansa</em>',60)}
{P(420,'Cuando nadie ve ese trabajo, tampoco hay descanso de él: la lista sigue abierta mientras se duerme, se trabaja o se está de vacaciones.',35)}
{card(760,f'<p class="lora" style="font-size:34px;font-style:italic;color:{C["violeta"]};line-height:1.36">Ese cansancio no es falta de organización. Tiene que ver con cómo se reparte el pensar.</p>')}''')
S[9]=(C['arena'],f'''{hdr(9,N)}
{T(290,'Para conversar <em>en casa</em>',62)}
{quotes(['¿Quién se da cuenta de lo que falta?','¿Quién se acuerda de las fechas?','¿Quién controla que se haya hecho?','¿Qué parte del pensar puedo soltar?'],440,C['crema'],gap=140,fs=34)}''')
S[10]=cierre(N,C['menta'],'Nombrar<br><em>lo invisible.</em>')
run(S,OUT)
