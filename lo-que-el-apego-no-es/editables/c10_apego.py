import sys; sys.path.insert(0,'/home/claude/render/src')
from base import *
OUT='/home/claude/render/out/lo-que-el-apego-no-es'
N=10
def hdr(i,col=None):
    s=f'color:{col}' if col else ''
    return f'<div class="marca" style="{s}">C R I S Á L I D A</div><div class="num" style="{s}">{i}/{N}</div>'
def nro(n,top=270):
    return f'<div class="abs" style="left:140px;top:{top}px;font-family:Lora;font-size:30px;font-style:italic;color:{C["oro"]}">{n} de 6</div>'
S={}
# 1 Portada: foto a sangre con tarjeta menta abajo
S[1]=(C['crema'],f'''{foto('playa-mano',0,0,1080,1350,'0','50% 30%')}
<div class="abs" style="left:140px;top:640px;width:800px;background:rgba(216,234,227,.96);border-radius:30px;padding:50px 56px 46px;box-shadow:0 14px 36px rgba(44,44,44,.18)">
<p class="kicker">TEORÍA DEL APEGO</p>
<h1 style="font-size:96px;margin-top:22px">Lo que el apego <em>no</em> es</h1>
<p style="font-size:34px;line-height:1.35;margin-top:26px">Seis ideas que simplifican una teoría rica</p>
<div style="margin-top:34px;display:flex;justify-content:space-between;font-size:23px;letter-spacing:3px;color:#4A4757"><span>Antonio Galán Rodríguez</span><span style="font-size:27px;letter-spacing:5px;font-weight:700;color:{C['violeta']}">DESLIZA →</span></div></div>
''')
# 2 No es un rasgo de personalidad
S[2]=(C['menta'],f'''{hdr(2)}{nro(1)}
{acu('lavanda1',690,960,470,0,.5)}
<h2 class="abs" style="left:140px;top:320px;width:800px;font-size:64px">No es un rasgo de <em>personalidad</em></h2>
<p class="abs body" style="left:140px;top:500px;width:800px;font-size:34px">Seguro, evitativo o ambivalente describen <b>estrategias de adaptación</b>, no maneras de ser.</p>
<div class="abs" style="left:140px;top:690px;width:800px;background:{C['crema']};border-radius:28px;padding:38px 44px;border-left:4px solid {C['oro']}">
<p style="font-size:32px;line-height:1.4">Una niña puede mostrar un apego seguro con su madre y evitativo con su padre, y ese patrón puede cambiar en poco tiempo.</p></div>
<p class="abs lora" style="left:140px;top:1010px;width:800px;font-size:36px;font-style:italic;color:{C['violeta']}">El apego es dinámico y depende del contexto.</p>
''')
# 3 No se ve igual a cualquier edad (línea de tiempo)
S[3]=(C['crema'],f'''{hdr(3)}{nro(2)}
{acu('verde2',-160,900,520,0,.5)}
<h2 class="abs" style="left:140px;top:320px;width:800px;font-size:64px">No se ve igual a <em>cualquier edad</em></h2>
<p class="abs body" style="left:140px;top:500px;width:800px;font-size:32px">La Situación Extraña se pensó para bebés de alrededor de un año. Lo que se ve cambia a medida que crecen.</p>
<div class="abs" style="left:170px;top:720px;width:4px;height:300px;background:{C['oro']}"></div>
<div class="abs" style="left:154px;top:722px;width:36px;height:36px;border-radius:18px;background:{C['lavanda']};border:3px solid {C['oro']}"></div>
<p class="abs lora" style="left:230px;top:712px;font-size:40px;color:{C['violeta']};font-style:italic">12 meses</p>
<p class="abs" style="left:230px;top:770px;width:700px;font-size:30px">seguro · evitativo · ambivalente</p>
<div class="abs" style="left:154px;top:892px;width:36px;height:36px;border-radius:18px;background:{C['menta']};border:3px solid {C['oro']}"></div>
<p class="abs lora" style="left:230px;top:882px;font-size:40px;color:{C['violeta']};font-style:italic">21 a 36 meses</p>
<p class="abs" style="left:230px;top:940px;width:700px;font-size:30px">seguro · defensivo · coercitivo</p>
<p class="abs" style="left:140px;top:1080px;width:800px;font-size:29px;line-height:1.36">Cambian las conductas visibles, aunque la organización del apego tenga continuidad.</p>
''')
# 4 Un lugar no es todos (evitativo)
def caja(t,d,bg,x):
    return f'''<div class="abs" style="left:{x}px;top:560px;width:385px;height:360px;background:{bg};border-radius:28px;padding:36px 34px">
<p class="kicker" style="font-size:20px;letter-spacing:5px">{t}</p>
<p style="font-size:30px;line-height:1.38;margin-top:18px">{d}</p></div>'''
S[4]=(C['arena'],f'''{hdr(4)}{nro(3)}
<div class="abs kicker" style="left:640px;top:276px;font-size:20px">APEGO EVITATIVO</div>
<h2 class="abs" style="left:140px;top:320px;width:800px;font-size:58px">Lo que se ve en un lugar no es <em>lo que pasa en todos</em></h2>
{caja('EN EL LABORATORIO','Parece indiferente cuando su madre se va y la ignora cuando vuelve.',C['crema'],140)}
{caja('EN CASA','Se muestra ansioso y enojado, con malestar incluso ante separaciones breves.',C['menta'],555)}
<p class="abs body" style="left:140px;top:980px;width:800px;font-size:32px">Ante el estrés de la separación, desactiva su sistema de apego. Por eso importa observar en la vida cotidiana.</p>
''')
# 5 No es cualquier vínculo afectivo
S[5]=(C['verde'],f'''{hdr(5)}{nro(4)}
{acu('arena1',700,-130,440,0,.55)}
<h2 class="abs" style="left:140px;top:320px;width:800px;font-size:64px">No es cualquier <em>vínculo afectivo</em></h2>
<p class="abs body" style="left:140px;top:500px;width:800px;font-size:34px">Apego no es sinónimo de cariño. Es la búsqueda de seguridad en alguien que percibimos más fuerte o más sabio.</p>
<div class="abs" style="left:140px;top:760px;width:800px;background:{C['crema']};border-radius:28px;padding:36px 44px;border-left:4px solid {C['oro']}">
<p class="lora" style="font-size:34px;font-style:italic;line-height:1.36">Se ve con más claridad cuando hay miedo, dolor o peligro, y no en cualquier momento de la vida cotidiana.</p></div>
''')
# 6 No todo es apego (foto)
chips6=['guiar y poner límites','expresar las emociones','jugar con otros niños']
ch6=''.join(f'<div style="display:inline-block;margin:0 14px 14px 0;padding:0 30px;height:62px;line-height:62px;border-radius:31px;background:{C["menta"]};font-size:27px;font-weight:600">{t}</div>' for t in chips6)
S[6]=(C['crema'],f'''{foto('arenero',0,0,1080,560,'0','50% 50%')}
<div class="abs" style="left:0;top:560px;width:1080px;height:3px;background:{C['oro']}"></div>
<div class="abs" style="left:0;top:0;width:1080px;height:290px;background:linear-gradient(rgba(44,44,44,.5),rgba(44,44,44,0))"></div>
{hdr(6,'#F2EFED')}
<div class="abs" style="left:140px;top:600px;font-family:Lora;font-size:30px;font-style:italic;color:{C['oro']}">5 de 6</div>
<h2 class="abs" style="left:140px;top:650px;width:800px;font-size:62px">No todo es <em>apego</em></h2>
<p class="abs body" style="left:140px;top:760px;width:800px;font-size:32px">Criar también es:</p>
<div class="abs" style="left:140px;top:830px;width:820px">{ch6}</div>
<p class="abs" style="left:140px;top:1010px;width:800px;font-size:31px;line-height:1.38">Son funciones distintas de dar seguridad, y también importan.</p>
''')
# 7 Inseguro no es trastorno
S[7]=(C['menta'],f'''{hdr(7)}{nro(6)}
{acu('lavanda0',700,880,480,10,.5)}
<h2 class="abs" style="left:140px;top:320px;width:800px;font-size:64px">Inseguro <em>no es</em> trastorno</h2>
<p class="abs body" style="left:140px;top:450px;width:800px;font-size:33px">Los apegos evitativo y ambivalente son estrategias inseguras, pero no deberían considerarse un problema psicopatológico.</p>
<div class="abs" style="left:140px;top:680px;width:800px;background:{C['crema']};border-radius:28px;padding:36px 44px;border-left:4px solid {C['oro']}">
<p style="font-size:31px;line-height:1.4">Un cuidado muy inadecuado puede alterar el apego, pero no hay determinismo. Equiparar maltrato o institucionalización con «trastorno del apego» lleva al sobrediagnóstico y estigmatiza.</p></div>
''')
# 8 El desorganizado cambia de forma
def est(t,d,bg,top):
    return f'''<div class="abs" style="left:140px;top:{top}px;width:800px;background:{bg};border-radius:28px;padding:30px 40px">
<p class="lora" style="font-size:38px;font-style:italic;color:{C['violeta']}">{t}</p>
<p style="font-size:29px;line-height:1.36;margin-top:8px">{d}</p></div>'''
S[8]=(C['arena'],f'''{hdr(8)}
<div class="abs kicker" style="left:140px;top:280px">ADEMÁS</div>
<h2 class="abs" style="left:140px;top:330px;width:800px;font-size:58px">El apego desorganizado <em>cambia de forma</em></h2>
<p class="abs body" style="left:140px;top:500px;width:800px;font-size:31px">Entre los 3 y los 4 años, la desorganización muchas veces se transforma en control: la niña o el niño intenta poner las reglas de la relación.</p>
{est('Estrategia coercitiva','imposición, enojo, chantaje hacia quienes lo cuidan.',C['crema'],700)}
{est('Estrategia de cuidado','extrema solicitud: cuida a quienes deberían cuidarlo.',C['menta'],880)}
<p class="abs" style="left:140px;top:1080px;width:800px;font-size:28px;line-height:1.36">La desorganización sigue en el mundo interno; lo que cambia es la conducta.</p>
''')
# 9 Más que una etiqueta
def item(t,top):
    return f'''<div class="abs" style="left:140px;top:{top+12}px;width:22px;height:22px;border-radius:11px;background:{C['lavanda']};border:2px solid {C['oro']}"></div>
<p class="abs" style="left:190px;top:{top}px;width:750px;font-size:32px;line-height:1.3">{t}</p>'''
S[9]=(C['crema'],f'''{hdr(9)}
{acu('lavanda2',-140,-60,480,0,.5)}{acu('menta1',690,930,480,0,.55)}
<h2 class="abs" style="left:140px;top:290px;width:800px;font-size:64px">Más que una <em>etiqueta</em></h2>
<p class="abs body" style="left:140px;top:420px;width:800px;font-size:32px">El apego es el marco donde se desarrollan capacidades básicas:</p>
{item('responder al estrés y volver a la calma',560)}
{item('sostener la atención',640)}
{item('comprender los estados mentales propios y ajenos',720)}
<div class="abs" style="left:140px;top:860px;width:120px;height:2px;background:{C['oro']}"></div>
<p class="abs lora" style="left:140px;top:900px;width:800px;font-size:36px;font-style:italic;color:{C['violeta']};line-height:1.3">La pregunta deja de ser «¿qué apego tiene?» y pasa a ser «¿qué necesita para sentirse a salvo?»</p>
''')
# 10 Cierre
S[10]=(C['verde'],f'''<div class="num">10/{N}</div>
{acu('lavanda0',-120,-80,560,0,.5)}{acu('arena0',650,880,520,20,.6)}
<div class="abs" style="left:415px;top:205px;width:250px;height:250px;border-radius:125px;background:{C['crema']};border:2px solid {C['oro']}"></div>
<img class="abs" src="file://{A}/logo_color2.png" style="left:455px;top:240px;width:170px">
<h1 class="abs" style="left:140px;top:530px;width:800px;text-align:center;font-size:100px">Comprender,<br><em>no etiquetar.</em></h1>
<div class="abs" style="left:490px;top:830px;width:100px;height:2px;background:{C['oro']}"></div>
<img class="abs" src="file://{A}/firma_nombre.png" style="left:300px;top:880px;width:480px">
<div class="abs" style="left:510px;top:950px;width:60px;height:1.5px;background:{C['oro']}"></div>
<p class="abs" style="left:140px;top:974px;width:800px;text-align:center;font-family:Raleway;font-size:25px;font-weight:300;letter-spacing:6px;line-height:1.6;color:#55645e">PSICÓLOGA · PSICOTERAPEUTA<br>PSICOTRAUMATÓLOGA</p>
''')
only=[int(x) for x in sys.argv[1:]] or list(S)
for i in only:
    bg,inner=S[i]; print(render(page(bg,inner),f'{OUT}/{i:02d}.jpg'))
