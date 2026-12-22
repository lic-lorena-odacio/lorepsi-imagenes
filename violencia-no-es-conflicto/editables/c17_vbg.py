from kit import *
OUT='/home/claude/render/out/violencia-no-es-conflicto'; N=9
S={}
S[1]=(C['arena'],f'''{foto('manos-juntas',0,0,1080,700,'0','50% 50%')}
<div class="abs" style="left:0;top:700px;width:1080px;height:3px;background:{C['oro']}"></div>
<div class="abs" style="left:0;top:0;width:60px;height:700px;background:{C['lavanda']}"></div>
{K(750,'8M · VIOLENCIA BASADA EN GÉNERO')}
<h1 class="abs" style="left:140px;top:800px;width:820px;font-size:76px">La violencia <em>no es</em> un conflicto de pareja</h1>
<p class="abs" style="left:142px;top:1110px;font-size:22px;letter-spacing:3px;color:{GL}">INE (2019) · Stark (2007)</p>
{desliza(720,1106)}''')
S[2]=(C['crema'],f'''{hdr(2,N)}
{K(280,'URUGUAY · INE 2019')}
{donut(76.7,540,620,r=200,sw=52,bg=C['arena'],fs=96)}
{P(900,'de las mujeres de 15 años y más vivió violencia basada en género en algún ámbito a lo largo de su vida.',34,extra='text-align:center')}''')
S[3]=(C['menta'],f'''{hdr(3,N)}
{K(280,'URUGUAY · INE 2019')}
{T(330,'En la pareja <em>y antes</em>',60)}
{hbars([('Por parte de la pareja o expareja, en su vida',47,C['violeta']),('Por la pareja o expareja, en el último año',19.5,C['violeta']),('En la infancia',37.1,'#4A4757')],460,47,'%')}
{P(1010,'Segunda Encuesta Nacional de Prevalencia sobre Violencia Basada en Género y Generaciones.',24,extra=f'color:{GL}')}''')
S[4]=(C['crema'],f'''{hdr(4,N)}
{T(280,'Conflicto <em>no es</em> violencia',60)}
{compare(420,'Conflicto',['Dos posiciones distintas.','Las dos personas opinan sin miedo.','Se discute y se negocia.'],'Violencia',['Una persona controla a la otra.','Hay miedo a su reacción.','La vida de una se va achicando.'],C['menta'],C['lavanda'],h=600,fs=34)}''')
S[5]=(C['arena'],f'''{hdr(5,N)}{acu('violeta1',700,980,420,0,.3)}
{T(280,'El <em>control coercitivo</em>',60)}
{P(380,'Evan Stark (2007) mostró que la violencia no se mide solo en golpes: es un patrón que va quitando libertad.',32)}
{chips(['aislar de amistades y familia','vigilar el celular','controlar el dinero','decidir horarios y ropa','humillar en público','amenazar'],560,C['crema'],fs=33)}
{card(900,'<p style="font-size:32px;line-height:1.42">Por eso puede pasar inadvertida durante años, incluso para quien la vive.</p>')}''')
S[6]=(C['crema'],f'''{foto('manos-juntas',560,0,520,1350,'0','35% 50%')}
<div class="abs" style="left:556px;top:0;width:4px;height:1350px;background:{C['oro']}"></div>
{hdr(6,N)}
<h2 class="abs" style="left:140px;top:300px;width:380px;font-size:56px">Cambiar <em>la pregunta</em></h2>
<p class="abs" style="left:140px;top:500px;width:380px;font-size:31px;line-height:1.42">«¿Por qué no se va?» pone el foco en ella.</p>
<p class="abs" style="left:140px;top:720px;width:380px;font-size:31px;line-height:1.42;font-family:Lora;font-style:italic;color:{C['violeta']}">La pregunta es otra: ¿qué hace el violento para que no pueda irse?</p>''')
S[7]=(C['menta'],f'''{hdr(7,N)}
{T(280,'Si alguien <em>te cuenta</em>',60)}
{row(1,'Creerle','Escuchar sin dudar de su relato.',400,C['crema'],ds=29)}
{row(2,'No juzgar','Ni lo que hizo ni lo que no pudo hacer.',590,C['crema'],ds=29)}
{row(3,'Respetar sus tiempos','Acompañar sin presionar decisiones.',780,C['crema'],ds=29)}
{row(4,'Conocer los recursos','Las líneas de ayuda están en la próxima placa.',970,C['crema'],ds=29)}''')
def linea(top,n,t,d):
    return f'''<div class="abs" style="left:140px;top:{top}px;width:800px;background:{C['crema']};border-radius:26px;padding:26px 36px;border-left:4px solid {C['oro']}">
<p style="font-size:26px;letter-spacing:3px;font-weight:700;color:{C['violeta']}">{t}</p>
<p class="lora" style="font-size:54px;margin-top:4px">{n}</p><p style="font-size:24px;color:{GL}">{d}</p></div>'''
S[8]=(C['lavanda'],f'''<div class="abs" style="left:60px;top:60px;width:960px;height:1230px;background:{C['arena']};border-radius:34px"></div>{hdr(8,N)}
{T(270,'Líneas de <em>ayuda</em> en Uruguay',56)}
{linea(390,'0800 4141 · *4141','VIOLENCIA BASADA EN GÉNERO','Inmujeres. Gratuita y confidencial. *4141 desde celular.')}
{linea(640,'911','EMERGENCIAS','Si hay riesgo inmediato.')}
{linea(840,'0800 0767 · *0767','LÍNEA VIDA','Prevención del suicidio. Las 24 horas.')}''')
S[9]=cierre(N,C['menta'],'No estás<br><em>sola.</em>')
run(S,OUT)
