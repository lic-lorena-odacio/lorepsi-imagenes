from kit import *
OUT='/home/claude/render/out/camuflaje-autista'; N=10
S={}
S[1]=(C['crema'],f'''{foto('sabana-silueta',0,0,1080,1350,'0','50% 40%')}
<div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:linear-gradient(rgba(242,239,237,0) 35%,rgba(242,239,237,.92) 62%)"></div>
{K(800,'2 DE ABRIL · AUTISMO')}
<h1 class="abs" style="left:140px;top:850px;width:820px;font-size:84px">Camuflaje: cuando <em>encajar</em> agota</h1>
<p class="abs" style="left:142px;top:1150px;font-size:22px;letter-spacing:3px;color:{GL}">Hull y colegas (2017)</p>
{desliza(720,1146)}''')
S[2]=(C['menta'],f'''{hdr(2,N)}{acu('lavanda1',690,960,470,0,.45)}
{T(290,'¿Qué es el <em>camuflaje social</em>?',62)}
{P(430,'Muchas personas autistas aprenden a ocultar o compensar sus rasgos para pasar desapercibidas en los vínculos y en los espacios sociales.',35)}
{card(760,f'<p style="font-size:33px;line-height:1.42">No es mentir ni actuar por gusto. Suele ser una forma de cuidarse en entornos que no fueron pensados para ellas.</p>',C['crema'])}''')
S[3]=(C['crema'],f'''{hdr(3,N)}
{K(290,'DOS FORMAS')}
{compare(360,'Enmascarar',['contener movimientos que regulan','disimular intereses intensos','copiar gestos y expresiones'],'Compensar',['ensayar conversaciones','forzar el contacto visual','seguir reglas aprendidas para charlar'],C['menta'],C['arena'],h=640,fs=29)}''')
S[4]=(C['arena'],f'''{hdr(4,N)}{acu('menta2',-160,960,460,0,.5)}
{T(290,'¿Para qué <em>se camufla</em>?',62)}
{P(410,'Laura Hull y su equipo entrevistaron a 92 personas autistas adultas. Aparecieron dos motivos principales:',33)}
{row(1,'Encajar','Pasar desapercibidas y evitar quedar en evidencia.',650,C['crema'])}
{row(2,'Vincularse','Poder hacer amistades y sostener relaciones.',860,C['crema'])}''')
S[5]=(C['crema'],f'''{foto('sabana-silueta',0,0,1080,600,'0','50% 35%')}
<div class="abs" style="left:0;top:600px;width:1080px;height:3px;background:{C['oro']}"></div>
<div class="abs" style="left:0;top:0;width:1080px;height:290px;background:linear-gradient(rgba(44,44,44,.45),rgba(44,44,44,0))"></div>
{hdr(5,N,'#F2EFED')}
{K(660,'EL COSTO MÁS REPETIDO')}
{T(710,'<em>Agotamiento</em>',72)}
{P(830,'Mental, físico y emocional. Muchas personas contaron que después de cada encuentro necesitaban tiempo a solas para recuperarse, y que repasaban una y otra vez lo que habían dicho.',31)}''')
S[6]=(C['menta'],f'''{hdr(6,N)}
{T(290,'«No soy <em>yo</em>»',72)}
{P(420,'Otra consecuencia que describieron fue sentir que los vínculos se apoyan en una actuación:',33)}
{chips(['perder la noción de quién soy','sentirme falsa o falso','soledad aun con otros','no saber qué me gusta'],640,C['crema'],fs=31)}''')
S[7]=(C['arena'],f'''{hdr(7,N)}{acu('lavanda2',700,980,440,0,.45)}
<div class="abs" style="left:0;top:0;width:300px;height:1350px;background:{C['crema']}"></div>{acu('menta1',-120,420,420,0,.55)}<div class="abs" style="left:298px;top:0;width:4px;height:1350px;background:{C['oro']}"></div>
{hdr(7,N)}
{T(300,'Diagnósticos <em>tardíos</em>',62,w=600,left=360)}
{P(470,'Como «parece que puede», a varias personas no se les creyó cuando pidieron una evaluación, sobre todo a mujeres.',33,w=580,left=360)}
{card(820,f'<p style="font-size:31px;line-height:1.42">Lo que no se ve tampoco recibe apoyo.</p>','#F2EFED',left=360,w=580)}''')
S[8]=(C['crema'],f'''{hdr(8,N)}
{T(290,'Un dato para <em>tomar en serio</em>',60)}
{P(420,'En un estudio con 164 personas autistas adultas, el camuflaje se asoció con más riesgo de pensamientos y conductas suicidas, más allá de la depresión y la ansiedad (Cassidy y colegas, 2018).',31)}
{card(770,f'<p style="font-size:28px;letter-spacing:3px;font-weight:700;color:{C["violeta"]}">SI NECESITAS AYUDA AHORA</p><p style="font-size:34px;line-height:1.5;margin-top:14px"><b>Línea Vida</b> · 0800 0767 o *0767<br><b>Emergencias</b> · 911</p>',C['menta'])}''')
S[9]=(C['menta'],f'''{hdr(9,N)}{acu('arena2',690,960,470,0,.55)}
{T(290,'Lo que <em>ayuda</em>',64)}
{row(1,'Preguntar','Qué necesita la persona, en lugar de suponerlo.',430,C['crema'])}
{row(2,'Permitir pausas','Tiempo a solas sin pedir explicaciones.',640,C['crema'])}
{row(3,'Valorar','La forma propia de vincularse, sin corregirla.',850,C['crema'])}''')
S[10]=cierre(N,C['arena'],'Ser sin<br><em>disimular.</em>',acus=acu('menta0',-120,-80,560,0,.6)+acu('lavanda1',650,880,520,20,.45))
run(S,OUT)
