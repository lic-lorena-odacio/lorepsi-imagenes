import sys; sys.path.insert(0,'/home/claude/render/src')
from base import *
OUT='/home/claude/render/out/el-estres-no-es-el-enemigo'
N=10
def hdr(i,col=None):
    s=f'color:{col}' if col else ''
    return f'<div class="marca" style="{s}">C R I S Á L I D A</div><div class="num" style="{s}">{i}/{N}</div>'
S={}
# 1 Portada: foto a la izquierda, panel verde a la derecha con línea dorada
S[1]=(C['verde'],f'''{foto('trepar',0,0,560,1350,'0','40% 50%')}
<div class="abs" style="left:558px;top:0;width:4px;height:1350px;background:{C['oro']}"></div>
<div class="abs" style="left:250px;top:420px;width:690px;background:rgba(242,239,237,.97);border-radius:30px;padding:52px 54px 48px;box-shadow:0 14px 36px rgba(44,44,44,.18)">
<p class="kicker">ESTRÉS EN LA INFANCIA</p>
<h1 style="font-size:90px;margin-top:22px">El estrés no es <em>el enemigo</em></h1>
<p style="font-size:34px;line-height:1.35;margin-top:26px">Lo que importa es volver a la calma</p></div>
<p class="abs" style="left:620px;top:1060px;width:320px;font-size:22px;letter-spacing:2px;line-height:1.4;color:#4A4757">Center on the Developing Child, Harvard</p>
<div class="abs" style="left:620px;top:1140px;font-size:28px;letter-spacing:5px;font-weight:700;color:{C['violeta']}">DESLIZA →</div>
''')
# 2 Reaccionar, adaptarse, volver (ciclo)
def nodo(cx,cy,t,col):
    return f'''<circle cx="{cx}" cy="{cy}" r="92" fill="{col}" stroke="{C['oro']}" stroke-width="2"/>
<text x="{cx}" y="{cy+10}" text-anchor="middle" font-family="Lora" font-style="italic" font-size="34" fill="{C['violeta']}">{t}</text>'''
S[2]=(C['crema'],f'''{hdr(2)}
{acu('menta1',700,-120,460,0,.5)}
<h2 class="abs" style="left:140px;top:280px;width:800px;font-size:60px">Un sistema que <em>protege</em></h2>
<p class="abs body" style="left:140px;top:380px;width:800px;font-size:32px">La respuesta al estrés es el primer respondedor del cuerpo. Funciona en tres tiempos:</p>
<svg class="abs" style="left:140px;top:520px" width="800" height="440" viewBox="0 0 800 440">
<defs><marker id="m" markerWidth="12" markerHeight="12" refX="6" refY="6" orient="auto"><path d="M0,0 L12,6 L0,12 z" fill="{C['oro']}"/></marker></defs>
<path d="M210,110 L300,110" stroke="{C['oro']}" stroke-width="3" fill="none" marker-end="url(#m)" transform="translate(110,0)"/>
<path d="M560,210 L470,320" stroke="{C['oro']}" stroke-width="3" fill="none" marker-end="url(#m)"/>
<path d="M300,330 L220,220" stroke="{C['oro']}" stroke-width="3" fill="none" marker-end="url(#m)"/>
{nodo(200,110,'Reaccionar',C['menta'])}{nodo(600,110,'Adaptarse',C['arena'])}{nodo(400,330,'Volver',C['lavanda'])}
</svg>
<p class="abs" style="left:140px;top:1000px;width:800px;font-size:31px;line-height:1.38">Cada vez que el ciclo se completa, el cuerpo queda mejor preparado para el próximo desafío.</p>
''')
# 3 Volver a la línea de base
S[3]=(C['menta'],f'''{hdr(3)}
<h2 class="abs" style="left:140px;top:280px;width:800px;font-size:60px">La clave es <em>poder volver</em></h2>
<svg class="abs" style="left:140px;top:450px" width="800" height="300" viewBox="0 0 800 300">
<line x1="0" y1="230" x2="800" y2="230" stroke="#9aa7a2" stroke-width="2" stroke-dasharray="6 8"/>
<text x="0" y="270" font-family="Raleway" font-size="22" font-weight="600" fill="#4A4757">calma</text>
<path d="M0,230 C60,230 80,70 140,70 C200,70 210,230 270,230 C330,230 350,90 410,90 C470,90 480,230 540,230 C600,230 620,80 680,80 C740,80 750,230 800,230" fill="none" stroke="{C['violeta']}" stroke-width="5"/>
</svg>
<svg class="abs" style="left:140px;top:800px" width="800" height="200" viewBox="0 0 800 200">
<line x1="0" y1="170" x2="800" y2="170" stroke="#9aa7a2" stroke-width="2" stroke-dasharray="6 8"/>
<path d="M0,170 C60,170 80,40 140,40 C200,40 230,60 300,55 C380,50 420,35 500,45 C580,55 650,38 800,42" fill="none" stroke="#4A4757" stroke-opacity=".8" stroke-width="5"/>
</svg>
<p class="abs" style="left:140px;top:410px;font-size:24px;letter-spacing:4px;font-weight:700;color:{C['violeta']}">SE ACTIVA Y VUELVE</p>
<p class="abs" style="left:140px;top:770px;font-size:24px;letter-spacing:4px;font-weight:700;color:#4A4757">SE QUEDA EN ALERTA</p>
<p class="abs" style="left:140px;top:1030px;width:800px;font-size:29px;line-height:1.36">Si la alarma no se apaga, el cuerpo se adapta a vivir en guardia, y lo paga con su salud a largo plazo.</p>
''')
# 4 Un continuo, no cajas
S[4]=(C['arena'],f'''{hdr(4)}
{acu('lavanda1',-150,900,520,0,.5)}
<h2 class="abs" style="left:140px;top:280px;width:800px;font-size:60px">No son cajas: es <em>un continuo</em></h2>
<p class="abs body" style="left:140px;top:400px;width:800px;font-size:31px">Antes se hablaba de estrés positivo, tolerable y tóxico. Hoy se lo piensa como un recorrido continuo entre dos extremos.</p>
<div class="abs" style="left:140px;top:640px;width:800px;height:26px;border-radius:13px;background:linear-gradient(90deg,{C['verde']},{C['lavanda']} 55%,{C['violeta']})"></div>
<p class="abs lora" style="left:140px;top:690px;width:360px;font-size:34px;font-style:italic;color:{C['violeta']}">Respuesta de estrés positiva</p>
<p class="abs lora" style="left:580px;top:690px;width:360px;text-align:right;font-size:34px;font-style:italic;color:#2C2C2C">Respuesta de estrés tóxica</p>
<p class="abs" style="left:140px;top:790px;width:360px;font-size:27px;line-height:1.36">Se activa, enfrenta el desafío y vuelve. Construye resiliencia.</p>
<p class="abs" style="left:580px;top:790px;width:360px;text-align:right;font-size:27px;line-height:1.36">Se activa demasiado, o por demasiado tiempo. Desgasta.</p>
<p class="abs" style="left:140px;top:1030px;width:800px;font-size:30px;line-height:1.38">La mayor parte de lo que vivimos está en la zona sana.</p>
''')
# 5 Metáfora del motor (foto)
S[5]=(C['crema'],f'''{foto('tablero',0,0,1080,560,'0','50% 50%')}
<div class="abs" style="left:0;top:560px;width:1080px;height:3px;background:{C['oro']}"></div>
<div class="abs" style="left:0;top:0;width:1080px;height:290px;background:linear-gradient(rgba(44,44,44,.55),rgba(44,44,44,0))"></div>
{hdr(5,'#F2EFED')}
<h2 class="abs" style="left:140px;top:620px;width:800px;font-size:56px">Acelerar para pasar un camión <em>no es lo mismo</em> que acelerar en el garaje</h2>
<p class="abs body" style="left:140px;top:850px;width:800px;font-size:31px">El estrés tóxico es como acelerar el motor del auto en el garaje durante horas, todos los días, en lugar de hacerlo solo cuando hace falta para pasar un camión en la ruta.</p>
<p class="abs lora" style="left:140px;top:1070px;width:800px;font-size:31px;font-style:italic;color:{C['violeta']}">El problema no es el motor: es no poder bajar la marcha.</p>
''')
# 6 Evitar todo desafío no sirve
S[6]=(C['verde'],f'''{hdr(6)}
{acu('arena2',700,-130,440,0,.55)}
<h2 class="abs" style="left:140px;top:280px;width:800px;font-size:62px">Evitar todo desafío <em>no protege</em></h2>
<p class="abs body" style="left:140px;top:460px;width:800px;font-size:33px">Sacar del camino cualquier dificultad no es una estrategia para construir resiliencia.</p>
<div class="abs" style="left:140px;top:650px;width:800px;background:{C['crema']};border-radius:28px;padding:38px 44px;border-left:4px solid {C['oro']}">
<p style="font-size:32px;line-height:1.4">Lo que fortalece es enfrentar desafíos a la medida de cada niño o niña, con una persona adulta disponible para volver a la calma después.</p></div>
<p class="abs lora" style="left:140px;top:1020px;width:800px;font-size:36px;font-style:italic;color:{C['violeta']}">Desafío y sostén, juntos.</p>
''')
# 7 Qué inclina la balanza
fac=['La intensidad, la duración y la previsibilidad de lo que estresa','El momento del desarrollo, desde el embarazo','La sensibilidad de cada niño o niña','Las cargas que viven quienes cuidan','La pobreza, el racismo y otras desigualdades']
fl=''.join(f'<div style="display:flex;gap:22px;margin-bottom:34px"><div style="flex:none;width:20px;height:20px;margin-top:11px;border-radius:10px;background:{C["lavanda"]};border:2px solid {C["oro"]}"></div><p style="font-size:32px;line-height:1.34">{t}</p></div>' for t in fac)
S[7]=(C['crema'],f'''{hdr(7)}
<h2 class="abs" style="left:140px;top:280px;width:800px;font-size:60px">Qué <em>inclina la balanza</em></h2>
<svg class="abs" style="left:700px;top:980px" width="240" height="160" viewBox="0 0 240 160">
<line x1="120" y1="30" x2="120" y2="150" stroke="{C['oro']}" stroke-width="3"/>
<line x1="20" y1="58" x2="220" y2="38" stroke="{C['oro']}" stroke-width="3"/>
<path d="M0,58 Q20,98 40,58 Z" fill="{C['lavanda']}"/><path d="M200,38 Q220,78 240,38 Z" fill="{C['verde']}"/>
<rect x="95" y="148" width="50" height="6" rx="3" fill="{C['oro']}"/></svg>
<div class="abs" style="left:140px;top:420px;width:800px">{fl}</div>
''')
# 8 Lo que protege
def pro(t,d,bg,x,y,w=385,h=250):
    return f'''<div class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{bg};border-radius:28px;padding:30px 32px">
<p class="lora" style="font-size:34px;font-style:italic;color:{C['violeta']}">{t}</p>
<p style="font-size:26px;line-height:1.34;margin-top:10px">{d}</p></div>'''
S[8]=(C['arena'],f'''{hdr(8)}
<h2 class="abs" style="left:140px;top:280px;width:800px;font-size:60px">Lo que <em>protege</em></h2>
{pro('Un vínculo','Estable, cálido y receptivo, con al menos una persona adulta. Es lo más importante.',C['crema'],140,400,800,190)}
{pro('Cuidado de calidad','En la casa, en el centro de cuidados y en la escuela.',C['menta'],140,620)}
{pro('Comida suficiente','Una alimentación adecuada, desde el embarazo.',C['crema'],555,620)}
{pro('Naturaleza para jugar','Espacios verdes, seguros y cercanos.',C['crema'],140,900)}
{pro('Comunidad','Vivienda, redes de apoyo y políticas que cuidan.',C['menta'],555,900)}
''')
# 9 Cuando quien cuida acompaña
S[9]=(C['menta'],f'''{hdr(9)}
{acu('lavanda2',690,920,480,0,.5)}
<h2 class="abs" style="left:140px;top:280px;width:800px;font-size:60px">Cuando quien cuida <em>acompaña</em></h2>
<p class="abs body" style="left:140px;top:470px;width:800px;font-size:32px">Cuando la persona adulta muestra cómo afrontar, consuela, reconoce el esfuerzo y ayuda a aprender de lo vivido, el cuerpo aprende a activarse y a volver.</p>
<div class="abs" style="left:140px;top:780px;width:800px;background:{C['crema']};border-radius:28px;padding:38px 44px;border-left:4px solid {C['oro']}">
<p class="lora" style="font-size:36px;font-style:italic;line-height:1.32;color:{C['violeta']}">Fortalecer lo que protege puede inclinar la balanza, aun cuando la adversidad es importante.</p></div>
''')
# 10 Cierre
S[10]=(C['crema'],f'''<div class="num">10/{N}</div>
{acu('verde0',-120,-80,560,0,.6)}{acu('lavanda1',650,880,520,20,.55)}
<img class="abs" src="file://{A}/logo_color2.png" style="left:440px;top:230px;width:200px">
<h1 class="abs" style="left:140px;top:530px;width:800px;text-align:center;font-size:104px">Volver a<br><em>la calma.</em></h1>
<div class="abs" style="left:490px;top:830px;width:100px;height:2px;background:{C['oro']}"></div>
<img class="abs" src="file://{A}/firma_nombre.png" style="left:300px;top:880px;width:480px">
<div class="abs" style="left:510px;top:950px;width:60px;height:1.5px;background:{C['oro']}"></div>
<p class="abs" style="left:140px;top:974px;width:800px;text-align:center;font-family:Raleway;font-size:25px;font-weight:300;letter-spacing:6px;line-height:1.6;color:#6b6b6b">PSICÓLOGA · PSICOTERAPEUTA<br>PSICOTRAUMATÓLOGA</p>
''')
only=[int(x) for x in sys.argv[1:]] or list(S)
for i in only:
    bg,inner=S[i]; print(render(page(bg,inner),f'{OUT}/{i:02d}.jpg'))
