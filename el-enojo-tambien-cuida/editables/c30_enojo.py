from kit import *
OUT='/home/claude/render/out/el-enojo-tambien-cuida'; N=9
S={}
S[1]=(C['crema'],f'''{foto('tormenta-mar',0,0,1080,760,'0','50% 40%')}
<div class="abs" style="left:0;top:760px;width:1080px;height:3px;background:{C['oro']}"></div>
{acu('lavanda2',720,1040,400,0,.4)}
{K(830,'EMOCIONES Y FEMINISMOS')}
<h1 class="abs" style="left:140px;top:880px;width:820px;font-size:86px">El enojo también <em>cuida</em></h1>
<p class="abs" style="left:142px;top:1120px;font-size:22px;letter-spacing:3px;color:{GL}">Harriet Lerner (1985)</p>
{desliza(720,1116)}''')
S[2]=(C['arena'],f'''{hdr(2,N)}{acu('menta1',690,960,470,0,.5)}
{T(290,'Nos enseñaron a <em>callarlo</em>',62)}
{P(420,'A muchas mujeres nos enseñaron que enojarse estaba mal: que era tener mal carácter, que había que ser buenas, comprensivas, no hacer escándalo.',35)}
{card(760,f'<p style="font-size:33px;line-height:1.42">El enojo no desaparece porque se lo calle. Cambia de forma.</p>',C['crema'])}''')
S[3]=(C['crema'],f'''{hdr(3,N)}
{K(290,'UNA SEÑAL')}
{T(340,'¿Qué <em>avisa</em> el enojo?',62)}
{P(450,'La psicóloga Harriet Lerner propone escucharlo como una señal. Puede estar avisando que:',33)}
{row(1,'Algo duele','Nos están lastimando.',580,C['menta'],ds=29)}
{row(2,'Un límite','Se está pasando por encima de algo nuestro.',770,C['arena'],ds=29)}
{row(3,'Una necesidad','Algo importante no está bien, o damos más de lo que podemos.',960,C['menta'],ds=29)}''')
S[4]=(C['menta'],f'''{hdr(4,N)}
{T(290,'Dos salidas que <em>no cambian nada</em>',58)}
{compare(470,'Silenciar',['callar y sonreír','decir «no pasa nada»','tragarse el malestar'],'Descargar',['explotar','quejarse sin pedir','reprochar sin dirección'],C['crema'],C['arena'],h=480,fs=30)}
{P(1000,'Las dos dejan las cosas como estaban.',29)}''')
S[5]=(C['arena'],f'''{foto('tormenta-mar',0,0,1080,560,'0','50% 30%')}
<div class="abs" style="left:0;top:560px;width:1080px;height:3px;background:{C['oro']}"></div>
<div class="abs" style="left:0;top:0;width:1080px;height:290px;background:linear-gradient(rgba(44,44,44,.45),rgba(44,44,44,0))"></div>
{hdr(5,N,'#F2EFED')}
{K(620,'PRIMARIO Y SECUNDARIO')}
{T(670,'A veces <em>protege</em>, a veces <em>cubre</em>',54)}
{P(820,'Leslie Greenberg distingue el enojo que defiende un límite del enojo que tapa otra emoción más difícil de mostrar: miedo, tristeza o vergüenza.',31)}''')
S[6]=(C['crema'],f'''{hdr(6,N)}{acu('lavanda1',700,980,440,0,.4)}
{K(290,'PARA GUARDAR')}
{T(340,'Escuchar el <em>enojo</em>',62)}
{quotes(['¿Qué me está avisando?','¿Qué límite se cruzó?','¿Hay otra emoción debajo?','¿Qué necesito pedir, y a quién?'],480,C['arena'],gap=150,fs=33)}''')
S[7]=(C['menta'],f'''{hdr(7,N)}
{T(290,'Del enojo <em>al pedido</em>',62)}
{P(410,'Decirlo con claridad, sin dañar y sin pedir perdón por sentirlo:',33)}
{items(['No estoy de acuerdo.','Esto no lo voy a hacer.','Necesito que esto cambie.'],560,C['crema'],gap=150,fs=36)}''')
S[8]=(C['arena'],f'''{hdr(8,N)}
{T(290,'Enojo <em>no es</em> violencia',62)}
{P(410,'La violencia busca dañar o controlar al otro. El enojo puede expresarse cuidando el vínculo y cuidándonos.',34)}
{card(700,f'<p style="font-size:28px;letter-spacing:3px;font-weight:700;color:{C["violeta"]}">SI EN TU VÍNCULO HAY VIOLENCIA</p><p style="font-size:34px;line-height:1.5;margin-top:14px"><b>Inmujeres</b> · 0800 4141 o *4141<br><b>Emergencias</b> · 911</p>',C['crema'])}''')
S[9]=cierre(N,C['crema'],'Escuchar<br><em>el enojo.</em>')
run(S,OUT)
