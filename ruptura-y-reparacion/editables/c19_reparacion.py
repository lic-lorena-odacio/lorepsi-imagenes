from kit import *
OUT='/home/claude/render/out/ruptura-y-reparacion'; N=9
S={}
S[1]=(C['arena'],f'''{acu('menta0',-160,-120,620,0,.55)}
{foto('nariz-bebe',140,190,800,600,'400px 400px 24px 24px','50% 40%','border:3px solid '+C['crema'])}
{K(830,'APEGO Y CRIANZA')}
<h1 class="abs" style="left:140px;top:870px;width:860px;font-size:80px">Ruptura y <em>reparación</em></h1>
<p class="abs" style="left:142px;top:975px;width:800px;font-size:32px;line-height:1.35">Lo que hace seguro a un vínculo no es la perfección.</p>
<p class="abs" style="left:142px;top:1120px;font-size:22px;letter-spacing:3px;color:{GL}">Tronick (2007)</p>
{desliza(720,1116)}''')
S[2]=(C['crema'],f'''{hdr(2,N)}
{T(280,'La sintonía perfecta <em>no existe</em>',58)}
{donut(70,330,680,r=170,sw=46,bg=C['menta'],txt='≈70%',fs=80)}
<p class="abs" style="left:590px;top:540px;width:360px;font-size:32px;line-height:1.4">del tiempo de interacción, madres y bebés <b>no están sincronizados</b>.</p>
{P(960,'Tronick y Cohn (1989), observando interacciones cara a cara de díadas sin dificultades.',26,extra=f'color:{GL}')}''')
def nodo(x,y,t,bg):
    return f'<div class="abs" style="left:{x}px;top:{y}px;width:300px;height:140px;border-radius:70px;background:{bg};text-align:center;line-height:140px;font-family:Lora;font-style:italic;font-size:40px;color:{C["violeta"]}">{t}</div>'
S[3]=(C['menta'],f'''{hdr(3,N)}
{T(280,'Lo que importa <em>es volver</em>',60)}
{nodo(390,410,'encuentro',C['crema'])}{nodo(140,700,'desencuentro',C['arena'])}{nodo(640,700,'reparación',C['lavanda'])}
<svg class="abs" style="left:140px;top:400px" width="800" height="460"><path d="M260 150 L170 290" stroke="{C['oro']}" stroke-width="3"/><path d="M310 370 L490 370" stroke="{C['oro']}" stroke-width="3"/><path d="M630 290 L540 150" stroke="{C['oro']}" stroke-width="3"/></svg>
{P(930,'Cada vez que el desencuentro se repara, el vínculo se fortalece. Ahí se aprende que la conexión se puede recuperar.',32)}''')
S[4]=(C['crema'],f'''{foto('nariz-bebe',0,0,1080,560,'0','50% 35%')}
<div class="abs" style="left:0;top:560px;width:1080px;height:3px;background:{C['oro']}"></div>
<div class="abs" style="left:0;top:0;width:1080px;height:290px;background:linear-gradient(rgba(44,44,44,.45),rgba(44,44,44,0))"></div>
{hdr(4,N,'#F2EFED')}
{K(620,'EL ROSTRO INMÓVIL')}
{T(670,'Un bebé <em>busca</em>',62)}
{P(790,'En el experimento de Tronick, cuando la madre deja de responder unos minutos, el bebé intenta reconectar: sonríe, señala, se inquieta. Cuando ella vuelve a responder, la conexión se recupera.',30)}''')
S[5]=(C['arena'],f'''{hdr(5,N)}{acu('lavanda1',690,960,470,0,.5)}
{T(290,'Lo que <em>se aprende</em> cuando hay reparación',56)}
{row(1,'Que se puede atravesar','Los desencuentros no rompen el vínculo.',470,C['crema'],ds=29)}
{row(2,'Que lo que siente cabe','Sus emociones no destruyen al otro.',670,C['crema'],ds=29)}
{row(3,'Que el otro vuelve','La conexión se recupera.',870,C['crema'],ds=29)}''')
S[6]=(C['crema'],f'''{hdr(6,N)}
{T(280,'Reparar con niños <em>más grandes</em>',58)}
{row(1,'Nombrar lo que pasó','Sin minimizar ni dramatizar.',420,C['menta'],ds=28)}
{row(2,'Asumir la parte propia','Sin justificarse con lo que hizo el otro.',610,C['arena'],ds=28)}
{row(3,'Validar lo que sintió','«Tiene sentido que te hayas asustado.»',800,C['menta'],ds=28)}
{row(4,'Decir qué vas a intentar','Algo concreto y posible.',990,C['arena'],ds=28)}''')
S[7]=(C['menta'],f'''{hdr(7,N)}
{K(290,'UN EJEMPLO')}
<div class="abs" style="left:140px;top:360px;width:800px;height:520px;background:{C['crema']};border-radius:30px;border:2px solid {C['oro']}"></div>
<p class="abs lora" style="left:200px;top:420px;width:680px;font-size:50px;font-style:italic;line-height:1.36;color:{C['violeta']}">«Hoy te grité y no estuvo bien. Estaba cansada, pero no es tu culpa. La próxima vez voy a parar y respirar antes de hablar.»</p>
{P(950,'Reparar no necesita palabras perfectas. Necesita volver.',36)}''')
S[8]=(C['crema'],f'''{hdr(8,N)}{acu('verde1',-150,920,470,0,.5)}
{T(290,'Reparar <em>no es</em>',62)}
{chips(['pedir perdón para que deje de llorar','explicar hasta convencer','prometer lo que no se puede cumplir','esperar que el niño cuide la emoción del adulto'],420,C['lavanda'],fs=34)}
{card(820,'<p style="font-size:32px;line-height:1.42">La reparación pone el foco en la experiencia del niño, no en aliviar la culpa del adulto.</p>',C['menta'])}''')
S[9]=cierre(N,C['menta'],'Volver<br><em>al encuentro.</em>')
run(S,OUT)
