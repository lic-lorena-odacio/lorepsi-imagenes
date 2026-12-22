from kit import *
OUT='/home/claude/render/out/limites-con-calidez'; N=9
S={}
S[1]=(C['arena'],f'''{foto('caminar-cerca',0,0,1080,760,'0','45% 50%')}
<div class="abs" style="left:0;top:760px;width:1080px;height:3px;background:{C['oro']}"></div>
<div class="abs" style="left:880px;top:0;width:200px;height:760px;background:rgba(203,203,253,.55)"></div>
{acu('menta1',720,1000,440,0,.5)}
{K(810,'CRIANZA EN LA ADOLESCENCIA')}
<h1 class="abs" style="left:140px;top:860px;width:860px;font-size:84px">Límites <em>con calidez</em></h1>
<p class="abs" style="left:142px;top:975px;width:800px;font-size:33px;line-height:1.35">Firmeza y afecto no son opuestos.</p>
<p class="abs" style="left:142px;top:1110px;font-size:22px;letter-spacing:3px;color:{GL}">Baumrind · Steinberg (2001)</p>
{desliza(720,1106)}''')
S[2]=(C['crema'],f'''{hdr(2,N)}{acu('lavanda1',690,960,470,0,.5)}
{T(290,'Dos <em>dimensiones</em>',62)}
{P(400,'La investigación sobre estilos de crianza mira dos cosas a la vez:',32,extra=f'color:{GL}')}
{row('♡','Calidez','Responder, escuchar, mostrar afecto, interesarse por su mundo.',520,C['menta'],ds=30)}
{row('↕','Exigencia','Normas claras, supervisión, expectativas acordes a la edad.',760,C['arena'],ds=30)}''')
def cuad(x,y,t,d,bg,b=False):
    bd=f'border:3px solid {C["oro"]};' if b else ''
    return f'<div class="abs" style="left:{x}px;top:{y}px;width:390px;height:250px;background:{bg};border-radius:24px;padding:28px 30px;{bd}"><p class="lora" style="font-size:38px;font-style:italic;color:{C["violeta"]}">{t}</p><p style="font-size:27px;line-height:1.3;margin-top:8px">{d}</p></div>'
S[3]=(C['menta'],f'''{hdr(3,N)}
{T(270,'Cuatro <em>tendencias</em>',60)}
<p class="abs" style="left:140px;top:360px;font-size:24px;letter-spacing:3px;color:{GL}">↑ MÁS EXIGENCIA · → MÁS CALIDEZ</p>
{cuad(140,420,'Autoritario','Mucha exigencia, poca calidez.',C['crema'])}{cuad(550,420,'Con autoridad','Exigencia y calidez a la vez.',C['crema'],True)}
{cuad(140,690,'Negligente','Poca exigencia, poca calidez.',C['crema'])}{cuad(550,690,'Permisivo','Mucha calidez, poca exigencia.',C['crema'])}
{P(990,'Son tendencias, no etiquetas: cambian con el cansancio, la edad y el momento.',28,extra=f'color:{GL}')}''')
S[4]=(C['crema'],f'''{hdr(4,N)}
{K(290,'LO QUE MUESTRA LA INVESTIGACIÓN')}
{T(340,'Calidez, firmeza <em>y autonomía</em>',60)}
{P(510,'Laurence Steinberg (2001) revisó décadas de estudios: la crianza que combina afecto, límites claros y respeto por la autonomía psicológica se asocia con mejor desarrollo adolescente.',33)}
{card(860,f'<p style="font-size:31px;line-height:1.42">Mejor ajuste emocional, más competencia y menos conductas de riesgo, en muchos contextos distintos.</p>',C['menta'])}''')
S[5]=(C['lavanda'],f'''<div class="abs" style="left:60px;top:60px;width:960px;height:1230px;background:{C['arena']};border-radius:34px"></div>{hdr(5,N)}
{T(290,'Autonomía <em>psicológica</em>',62)}
{P(410,'Respetar que piense distinto. No usar la culpa, la vergüenza ni retirar el afecto como forma de control.',35)}
{card(720,f'<p class="lora" style="font-size:35px;font-style:italic;color:{C["violeta"]};line-height:1.36">Se puede poner un límite a lo que hace sin atacar lo que siente ni lo que piensa.</p>')}''')
S[6]=(C['crema'],f'''{hdr(6,N)}
{T(280,'Cómo <em>suena</em>',62)}
{quotes(['Entiendo que quieras quedarte. La hora sigue siendo la una. Te voy a buscar.','Puedes estar enojada conmigo. El celular igual se queda afuera del cuarto a la noche.','No estoy de acuerdo, y quiero entender por qué lo ves así.'],400,C['menta'],gap=200,fs=32)}''')
S[7]=(C['menta'],f'''{foto('caminar-cerca',540,0,540,1350,'0','35% 50%')}
<div class="abs" style="left:536px;top:0;width:4px;height:1350px;background:{C['oro']}"></div>
{hdr(7,N)}
<h2 class="abs" style="left:140px;top:300px;width:370px;font-size:58px">El límite <em>también cuida</em></h2>
<p class="abs" style="left:140px;top:560px;width:370px;font-size:31px;line-height:1.42">Un límite sostenido con calma le dice:</p>
<p class="abs lora" style="left:140px;top:700px;width:370px;font-size:36px;line-height:1.36;font-style:italic;color:{C['violeta']}">«Estoy acá. Me importa lo que te pase.»</p>''')
S[8]=(C['arena'],f'''{hdr(8,N)}{acu('verde1',-150,930,470,0,.5)}
{T(290,'Lo que <em>no es</em> un límite',60)}
{chips(['gritar','humillar','castigos desproporcionados','amenazas que no se cumplen','ceder siempre para evitar el conflicto'],430,C['crema'],fs=33)}
{card(820,'<p style="font-size:32px;line-height:1.42">Si se pierde la calma, se puede reparar: volver, nombrar lo que pasó y sostener el límite.</p>',C['menta'])}''')
S[9]=cierre(N,C['crema'],'Firmeza<br><em>amorosa.</em>')
run(S,OUT)
