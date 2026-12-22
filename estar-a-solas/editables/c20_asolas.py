from kit import *
OUT='/home/claude/render/out/estar-a-solas'; N=9
S={}
S[1]=(C['crema'],f'''{acu('menta0',-160,-120,600,0,.55)}{acu('lavanda2',700,1000,440,0,.45)}
<div class="abs" style="left:280px;top:150px;width:680px;height:680px;border-radius:340px;border:3px solid {C['oro']}"></div>
{foto('nina-pasto',300,170,640,640,'320px','62% 55%')}
{K(870,'UNA PARADOJA DE WINNICOTT')}
<h1 class="abs" style="left:140px;top:920px;width:820px;font-size:80px">La capacidad de <em>estar a solas</em></h1>
<p class="abs" style="left:142px;top:1120px;font-size:22px;letter-spacing:3px;color:{GL}">Winnicott (1958)</p>
{desliza(720,1116)}''')
S[2]=(C['crema'],f'''{hdr(2,N)}{acu('lavanda1',690,960,470,0,.5)}
{T(290,'Estar a solas <em>no es</em> soledad',60)}
{P(420,'Donald Winnicott distinguió la capacidad de estar a solas del aislamiento y de la soledad que duele.',35)}
{card(680,f'<p style="font-size:34px;line-height:1.42">Es poder estar con una misma o con uno mismo <b>sin sentir abandono</b>, con calma y con lugar para lo propio.</p>',C['menta'])}''')
S[3]=(C['arena'],f'''{hdr(3,N)}
{K(290,'LA PARADOJA')}
<h2 class="abs" style="left:140px;top:350px;width:800px;font-size:70px;line-height:1.15">Se aprende a estar a solas <em>en presencia de otro</em>.</h2>
{card(780,f'<p style="font-size:33px;line-height:1.42">El bebé juega tranquilo mientras alguien confiable está cerca, disponible y sin invadir.</p>')}''')
S[4]=(C['crema'],f'''{foto('nina-pasto',0,0,1080,620,'0','60% 50%')}
<div class="abs" style="left:0;top:620px;width:1080px;height:3px;background:{C['oro']}"></div>
<div class="abs" style="left:0;top:0;width:1080px;height:290px;background:linear-gradient(rgba(44,44,44,.4),rgba(44,44,44,0))"></div>
{hdr(4,N,'#F2EFED')}
{T(680,'Una presencia que <em>no interrumpe</em>',58)}
{P(840,'Esa compañía se va haciendo propia. Con el tiempo, quien estuvo cerca queda adentro, y podemos estar con nosotros sin sentir que nos falta alguien.',31)}''')
S[5]=(C['menta'],f'''{hdr(5,N)}{acu('arena2',-150,930,480,0,.55)}
{T(290,'Cuando esa presencia <em>faltó</em>',60)}
{P(420,'Si la compañía fue invasiva o ausente, estar a solas puede sentirse como vacío, amenaza o angustia.',35)}
{chips(['llenar cada minuto','pantalla siempre prendida','no soportar el silencio','buscar compañía a cualquier precio'],680,C['crema'],fs=31)}''')
S[6]=(C['crema'],f'''{hdr(6,N)}
{K(290,'SEMANA DE TURISMO')}
{T(340,'El tiempo <em>no ocupado</em>',62)}
{P(450,'Las vacaciones pueden ser un buen momento para notar cómo nos llevamos con nosotros mismos.',33)}
{quotes(['¿Qué pasa cuando no tengo nada que hacer?','¿Puedo quedarme un rato en silencio?','¿Qué aparece cuando paro?'],640,C['arena'],gap=145,fs=34)}''')
S[7]=(C['arena'],f'''{hdr(7,N)}{acu('menta1',690,950,460,0,.55)}
{T(290,'Con <em>niñas y niños</em>',62)}
{P(410,'Aburrirse cerca de un adulto disponible es parte de desarrollar esta capacidad.',35)}
{card(640,f'<p style="font-size:33px;line-height:1.42">No hace falta llenar cada minuto. Del aburrimiento suelen nacer el juego propio, la imaginación y el deseo.</p>')}''')
S[8]=(C['menta'],f'''{hdr(8,N)}
{T(290,'Se puede <em>recuperar</em>',62)}
{P(410,'Winnicott pensaba que, cuando esta capacidad no pudo desarrollarse, a veces se construye después en un vínculo terapéutico suficientemente seguro.',34)}
{card(760,f'<p class="lora" style="font-size:36px;font-style:italic;color:{C["violeta"]};line-height:1.36">Estar en compañía para aprender a estar a solas.</p>',C['crema'])}''')
S[9]=cierre(N,C['crema'],'La propia<br><em>compañía.</em>')
run(S,OUT)
