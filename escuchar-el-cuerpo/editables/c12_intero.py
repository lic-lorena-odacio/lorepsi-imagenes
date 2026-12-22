import sys; sys.path.insert(0,'/home/claude/render/src')
from base import *
OUT='/home/claude/render/out/escuchar-el-cuerpo'
N=10
def hdr(i,col=None):
    s=f'color:{col}' if col else ''
    return f'<div class="marca" style="{s}">C R I S Á L I D A</div><div class="num" style="{s}">{i}/{N}</div>'
S={}
# 1 Portada: crema, panel lavanda izq con foto en arco
S[1]=(C['crema'],f'''<div class="abs" style="left:0;top:0;width:470px;height:1350px;background:{C['lavanda']}"></div>
<div class="abs" style="left:468px;top:0;width:4px;height:1350px;background:{C['oro']}"></div>
{foto('manos-pecho',140,190,520,640,'260px 260px 24px 24px','50% 30%','border:3px solid '+C['crema'])}
{acu('menta1',700,-100,460,0,.55)}
<p class="abs kicker" style="left:700px;top:300px;width:260px;line-height:1.6">INTEROCEPCIÓN Y TRAUMA</p>
<div class="abs" style="left:110px;top:870px;width:860px;height:300px;background:rgba(242,239,237,.97);border-radius:30px;box-shadow:0 12px 30px rgba(44,44,44,.12)"></div>
<h1 class="abs" style="left:150px;top:900px;width:800px;font-size:84px">Cuando dejamos de <em>escuchar el cuerpo</em></h1>
<p class="abs" style="left:152px;top:1110px;font-size:23px;letter-spacing:3px;color:#4A4757">Schmitz y colegas (2023)</p>
<div class="abs" style="left:720px;top:1106px;font-size:28px;letter-spacing:5px;font-weight:700;color:{C['violeta']}">DESLIZA →</div>
''')
# 2 Qué es la interocepción
chips=['latidos','respiración','hambre','tensión','cansancio','un nudo en el estómago']
ch=''.join(f'<div style="display:inline-block;margin:0 14px 16px 0;padding:0 30px;height:62px;line-height:62px;border-radius:31px;background:{C["crema"]};font-size:28px;font-weight:600">{t}</div>' for t in chips)
S[2]=(C['menta'],f'''{hdr(2)}
{acu('lavanda1',690,960,470,0,.5)}
<h2 class="abs" style="left:140px;top:280px;width:800px;font-size:64px">¿Qué es la <em>interocepción</em>?</h2>
<p class="abs body" style="left:140px;top:420px;width:800px;font-size:34px">Es la capacidad de percibir y procesar las señales que vienen de adentro del cuerpo.</p>
<div class="abs" style="left:140px;top:600px;width:820px">{ch}</div>
<p class="abs" style="left:140px;top:900px;width:800px;font-size:31px;line-height:1.38">Esas señales nos ayudan a saber qué necesitamos y qué sentimos. Son la base de la regulación emocional.</p>
''')
# 3 Tres maneras de medirla
def dim(n,t,d,top,bg):
    return f'''<div class="abs" style="left:140px;top:{top}px;width:800px;background:{bg};border-radius:28px;padding:30px 40px 30px 130px">
<div class="paso" style="position:absolute;left:24px;top:26px;width:84px;height:84px;line-height:78px;font-size:42px">{n}</div>
<p class="lora" style="font-size:38px;font-style:italic;color:{C['violeta']}">{t}</p>
<p style="font-size:28px;line-height:1.34;margin-top:8px">{d}</p></div>'''
S[3]=(C['crema'],f'''{hdr(3)}
<h2 class="abs" style="left:140px;top:280px;width:800px;font-size:60px">Tres maneras de <em>medirla</em></h2>
{dim(1,'Precisión','Qué tan bien percibimos una señal real, por ejemplo, contando los propios latidos.',420,C['menta'])}
{dim(2,'Sensibilidad','Cómo cada persona describe su relación con lo que siente en el cuerpo.',640,C['arena'])}
{dim(3,'Conciencia','Cuánto coincide lo que creemos percibir con lo que de verdad percibimos.',860,C['menta'])}
''')
# 4 El estudio
def grupo(t,x,y,bg):
    return f'<div class="abs" style="left:{x}px;top:{y}px;width:385px;height:130px;background:{bg};border-radius:24px;padding:0 28px;display:flex;align-items:center"><p style="font-size:30px;font-weight:600;line-height:1.25">{t}</p></div>'
S[4]=(C['arena'],f'''{hdr(4)}
<h2 class="abs" style="left:140px;top:280px;width:800px;font-size:60px">Lo que <em>estudiaron</em></h2>
<p class="abs body" style="left:140px;top:390px;width:800px;font-size:32px"><b>136 personas</b> con distintas experiencias traumáticas en la infancia, en cuatro grupos:</p>
{grupo('Depresión mayor',140,560,C['crema'])}{grupo('Estrés postraumático',555,560,C['menta'])}
{grupo('Síntomas somáticos',140,715,C['menta'])}{grupo('Sin diagnóstico',555,715,C['crema'])}
<p class="abs" style="left:140px;top:900px;width:800px;font-size:31px;line-height:1.38">Midieron las tres facetas de la interocepción, las experiencias de la infancia y la desregulación emocional.</p>
''')
# 5 Contar latidos no marcó la diferencia
S[5]=(C['verde'],f'''{hdr(5)}
{acu('arena1',700,-130,440,0,.55)}
<h2 class="abs" style="left:140px;top:280px;width:800px;font-size:60px">El cuerpo <em>sí</em> manda las señales</h2>
<p class="abs body" style="left:140px;top:460px;width:800px;font-size:33px">Contar los latidos no marcó diferencias claras entre los grupos.</p>
<div class="abs" style="left:140px;top:640px;width:800px;background:{C['crema']};border-radius:28px;padding:38px 44px;border-left:4px solid {C['oro']}">
<p style="font-size:32px;line-height:1.4">Lo que cambiaba no era la capacidad de percibir, sino la <b>relación con el propio cuerpo</b>: cuánto lo atendemos y cuánto nos sentimos en él.</p></div>
''')
# 6 Disociación corporal (foto)
S[6]=(C['crema'],f'''{foto('manos-pecho',0,0,1080,600,'0','50% 30%')}
<div class="abs" style="left:0;top:600px;width:1080px;height:3px;background:{C['oro']}"></div>
<div class="abs" style="left:0;top:0;width:1080px;height:290px;background:linear-gradient(rgba(44,44,44,.55),rgba(44,44,44,0))"></div>
{hdr(6,'#F2EFED')}
<p class="abs kicker" style="left:140px;top:650px">EL HALLAZGO</p>
<h2 class="abs" style="left:140px;top:700px;width:800px;font-size:66px"><em>Disociación corporal</em></h2>
<p class="abs body" style="left:140px;top:810px;width:800px;font-size:33px">Evitar o desatender lo que pasa adentro del cuerpo, y sentirse separado de él.</p>
<p class="abs" style="left:140px;top:1000px;width:800px;font-size:30px;line-height:1.38">Fue la única medida ligada tanto a las experiencias traumáticas de la infancia como a la desregulación emocional.</p>
''')
# 7 El puente
def caja(t,top,bg):
    return f'<div class="abs" style="left:240px;top:{top}px;width:600px;height:120px;background:{bg};border-radius:24px;text-align:center;line-height:120px;font-size:32px;font-weight:600">{t}</div>'
def flecha(top):
    return f'<div class="abs" style="left:538px;top:{top}px;width:4px;height:46px;background:{C["oro"]}"></div><div class="abs" style="left:526px;top:{top+40}px;width:0;height:0;border-left:14px solid transparent;border-right:14px solid transparent;border-top:18px solid {C["oro"]}"></div>'
S[7]=(C['menta'],f'''{hdr(7)}
<h2 class="abs" style="left:140px;top:280px;width:800px;font-size:60px">El <em>puente</em></h2>
{caja('Experiencias traumáticas en la infancia',400,C['crema'])}
{flecha(528)}
<div class="abs" style="left:240px;top:600px;width:600px;height:120px;background:{C['violeta']};border-radius:24px;text-align:center;line-height:120px;font-size:36px;font-family:Lora;font-style:italic;color:{C['crema']}">disociación corporal</div>
{flecha(728)}
{caja('Desregulación emocional',800,C['crema'])}
<p class="abs" style="left:140px;top:980px;width:800px;font-size:30px;line-height:1.38">Se repitió en todos los grupos, con y sin diagnóstico: es un rasgo <b>transdiagnóstico</b>.</p>
''')
# 8 Una estrategia que protegió
S[8]=(C['arena'],f'''{hdr(8)}
{acu('lavanda2',-140,880,480,0,.5)}
<h2 class="abs" style="left:140px;top:280px;width:800px;font-size:60px">Una estrategia que <em>protegió</em></h2>
<p class="abs body" style="left:140px;top:450px;width:800px;font-size:33px">Más que un déficit, desconectarse del cuerpo puede ser una forma de afrontar: poner la atención afuera cuando adentro era demasiado.</p>
<div class="abs" style="left:140px;top:720px;width:800px;background:{C['crema']};border-radius:28px;padding:36px 44px;border-left:4px solid {C['oro']}">
<p class="kicker" style="font-size:21px">DESDE LA GESTALT</p>
<p class="lora" style="font-size:33px;font-style:italic;line-height:1.36;margin-top:14px">Lo que se apaga es la zona interna del darse cuenta: las sensaciones, el latido, la respiración.</p></div>
''')
# 9 Volver al cuerpo
S[9]=(C['crema'],f'''{hdr(9)}
{acu('verde1',690,920,480,0,.55)}
<h2 class="abs" style="left:140px;top:280px;width:800px;font-size:60px">Volver al cuerpo, <em>de a poco</em></h2>
<p class="abs body" style="left:140px;top:400px;width:800px;font-size:33px">Por eso tiene sentido un trabajo integrativo, que ayude a volver a atender las señales del cuerpo para reconocer lo que sentimos y necesitamos.</p>
<div class="abs" style="left:140px;top:690px;width:120px;height:2px;background:{C['oro']}"></div>
<p class="abs lora" style="left:140px;top:730px;width:800px;font-size:36px;font-style:italic;color:{C['violeta']};line-height:1.32">A un ritmo seguro, dentro de la ventana de tolerancia, y en compañía.</p>
''')
# 10 Cierre
S[10]=(C['menta'],f'''<div class="num">10/{N}</div>
{acu('lavanda0',-120,-80,560,0,.5)}{acu('arena2',650,880,520,20,.6)}
<div class="abs" style="left:415px;top:205px;width:250px;height:250px;border-radius:125px;background:{C['crema']};border:2px solid {C['oro']}"></div>
<img class="abs" src="file://{A}/logo_color2.png" style="left:455px;top:240px;width:170px">
<h1 class="abs" style="left:140px;top:530px;width:800px;text-align:center;font-size:110px">Volver a<br><em>habitarse.</em></h1>
<div class="abs" style="left:490px;top:830px;width:100px;height:2px;background:{C['oro']}"></div>
<img class="abs" src="file://{A}/firma_nombre.png" style="left:300px;top:880px;width:480px">
<div class="abs" style="left:510px;top:950px;width:60px;height:1.5px;background:{C['oro']}"></div>
<p class="abs" style="left:140px;top:974px;width:800px;text-align:center;font-family:Raleway;font-size:25px;font-weight:300;letter-spacing:6px;line-height:1.6;color:#4A4757">PSICÓLOGA · PSICOTERAPEUTA<br>PSICOTRAUMATÓLOGA</p>
''')
only=[int(x) for x in sys.argv[1:]] or list(S)
for i in only:
    bg,inner=S[i]; print(render(page(bg,inner),f'{OUT}/{i:02d}.jpg'))
