import sys; sys.path.insert(0,'/home/claude/render/src')
from base import *
OUT='/home/claude/render/out/ver-al-adolescente'
N=9
def hdr(i): return f'<div class="marca">C R I S Á L I D A</div><div class="num">{i}/{N}</div>'
S={}
S[1]=(C['arena'],f'''
{acu('lavanda1',620,60,520,-10,.75)}{acu('menta2',-180,900,560,30,.8)}
<div class="abs kicker" style="left:140px;top:220px">ADULTOCENTRISMO</div>
<svg class="abs" style="left:520px;top:300px" width="420" height="300" viewBox="0 0 420 300">
 <line x1="0" y1="250" x2="420" y2="250" stroke="{C['oro']}" stroke-width="3"/>
 <circle cx="120" cy="150" r="100" fill="{C['crema']}"/><circle cx="120" cy="150" r="100" fill="none" stroke="{C['carbon']}" stroke-width="2"/>
 <circle cx="310" cy="190" r="60" fill="{C['verde']}"/><circle cx="310" cy="190" r="60" fill="none" stroke="{C['violeta']}" stroke-width="2"/>
 <line x1="80" y1="140" x2="350" y2="140" stroke="{C['violeta']}" stroke-width="2" stroke-dasharray="6 8"/>
</svg>
<h1 class="abs" style="left:140px;top:590px;width:800px;font-size:112px">Ver al adolescente <em>como es</em></h1>
<p class="abs" style="left:142px;top:1010px;font-size:30px;letter-spacing:2px;font-weight:500">Klaudio Duarte Quapper</p>
<div class="abs" style="left:142px;top:1062px;width:90px;height:2px;background:{C['oro']}"></div>
<div class="abs" style="left:760px;top:1140px;font-size:28px;letter-spacing:5px;font-weight:700;color:{C['violeta']}">DESLIZA →</div>
''')
S[2]=(C['crema'],f'''{hdr(2)}
{acu('verde1',700,-140,480,0,.7)}
<h2 class="abs" style="left:140px;top:280px;width:800px">¿Qué es el <em>adultocentrismo</em>?</h2>
<p class="abs body" style="left:140px;top:480px;width:800px;font-size:42px">Es una forma de organizar la vida social que pone a la adultez como medida de todo: lo que está bien, lo que vale, lo que es «maduro».</p>
<div class="abs card" style="left:140px;top:850px;width:800px;background:{C['menta']}">
<p class="body" style="font-size:40px">Desde ahí, la adolescencia se mira como algo <b>incompleto</b>: una etapa que hay que aguantar hasta que pase.</p></div>
''')
pills=['En la familia','En la escuela','En las instituciones']
pl=''.join(f'<div style="position:absolute;left:{i*60}px;top:{i*135}px;width:560px;height:110px;border-radius:55px;background:{C["crema"]};border:2px solid {C["oro"]};line-height:106px;padding-left:50px;font-family:Lora;font-size:44px">{t}</div>' for i,t in enumerate(pills))
S[3]=(C['verde'],f'''{hdr(3)}
<h2 class="abs" style="left:140px;top:280px;width:800px">No es solo una idea: es una relación de <em>poder</em></h2>
<p class="abs body" style="left:140px;top:500px;width:800px;font-size:40px">Se aprende y se repite, muchas veces sin darnos cuenta y con las mejores intenciones.</p>
<div class="abs" style="left:200px;top:730px;width:740px;height:420px">{pl}</div>
''')
fr=[('«Cuando seas grande vas a entender.»',140,300,C['menta']),('«Es la edad, ya se le va a pasar.»',260,520,C['arena']),('«Mientras vivas bajo mi techo…»',140,740,C['lavanda']),('«Eso no es un problema de verdad.»',260,960,C['verde'])]
bub=''.join(f'<div class="abs" style="left:{x}px;top:{y}px;width:680px;background:{c};border-radius:36px 36px 36px 8px;padding:34px 42px"><p class="lora" style="font-size:40px;line-height:1.3;font-style:italic">{t}</p></div>' for t,x,y,c in fr)
S[4]=(C['crema'],f'''{hdr(4)}
<p class="abs kicker" style="left:140px;top:250px">FRASES QUE LO MUESTRAN</p>
{bub}
''')
S[5]=(C['menta'],f'''{hdr(5)}
{acu('arena1',720,900,460,0,.8)}
<h2 class="abs" style="left:140px;top:280px;width:800px">¿Qué aprende un adolescente cuando su voz <em>no cuenta</em>?</h2>
<div class="abs" style="left:140px;top:580px;width:380px;height:220px;border-radius:30px;background:{C['crema']};text-align:center;padding-top:50px"><p style="font-family:Lora;font-size:58px">Callar</p><p style="font-size:30px;margin-top:6px">se retira, se cierra</p></div>
<div class="abs" style="left:560px;top:580px;width:380px;height:220px;border-radius:30px;background:{C['crema']};text-align:center;padding-top:50px"><p style="font-family:Lora;font-size:58px">Gritar</p><p style="font-size:30px;margin-top:6px">se opone, se enfrenta</p></div>
<p class="abs body" style="left:140px;top:870px;width:800px;font-size:41px">En los dos casos se pierde lo mismo: <b>la confianza para contar lo que le pasa</b>.</p>
''')
S[6]=(C['crema'],f'''{hdr(6)}
{acu('lavanda0',-160,880,520,0,.6)}
<p class="abs lora" style="left:140px;top:240px;font-size:220px;line-height:1;color:{C['violeta']};font-style:italic">12</p>
<p class="abs kicker" style="left:420px;top:330px;width:520px;line-height:1.6">ARTÍCULO DE LA CONVENCIÓN SOBRE LOS DERECHOS DEL NIÑO (1989)</p>
<h2 class="abs" style="left:140px;top:560px;width:800px">Niñas, niños y adolescentes son <em>sujetos de derecho</em></h2>
<p class="abs body" style="left:140px;top:850px;width:800px;font-size:40px">Tienen derecho a expresar su opinión en los asuntos que los afectan, y a que esa opinión se tenga en cuenta según su edad y su madurez.</p>
''')
rows=[('«Es la edad.»','«¿Qué te está pasando?»'),('«Cuando seas grande vas a entender.»','«Explícame cómo lo ves tú.»'),('«Porque lo digo yo.»','«Esto no se negocia, y te explico por qué.»'),('«Eso no es un problema.»','«Para ti es importante. Cuéntame.»')]
tr=''.join(f'<tr><td style="padding:20px 18px;border-top:2px solid rgba(184,150,79,.5);font-size:33px;line-height:1.3;color:#6b6b6b;width:46%">{a}</td><td style="padding:20px 18px;border-top:2px solid rgba(184,150,79,.5);font-size:35px;line-height:1.3;font-family:Lora;font-style:italic;color:{C["violeta"]}">{b}</td></tr>' for a,b in rows)
S[7]=(C['arena'],f'''{hdr(7)}
<h2 class="abs" style="left:140px;top:270px;width:800px">En lugar de… <em>prueba</em></h2>
<table class="abs" style="left:140px;top:430px;width:800px;border-collapse:collapse;background:rgba(242,239,237,.7)">
<tr><td style="padding:20px 18px;font-size:25px;letter-spacing:4px;font-weight:700;color:#6b6b6b">EN LUGAR DE</td><td style="padding:20px 18px;font-size:25px;letter-spacing:4px;font-weight:700;color:{C['violeta']}">PRUEBA</td></tr>{tr}</table>
''')
S[8]=(C['verde'],f'''{hdr(8)}
<div class="abs" style="left:0;top:250px;width:100px;height:940px;background:{C['lavanda']}"></div>
<div class="abs" style="left:100px;top:250px;width:3px;height:940px;background:{C['oro']}"></div>
{acu('arena2',720,880,460,0,.8)}
<h2 class="abs" style="left:170px;top:290px;width:770px">Escuchar no es renunciar a la <em>autoridad</em></h2>
<p class="abs body" style="left:170px;top:520px;width:760px;font-size:40px">Ver al adolescente como es no significa dejar de poner límites.</p>
<p class="abs lora" style="left:170px;top:740px;width:760px;font-size:60px;line-height:1.2">Significa poner límites <em>con</em> alguien, no <em>sobre</em> alguien.</p>
''')
S[9]=(C['crema'],f'''<div class="num">9/{N}</div>
{acu('lavanda2',650,-100,520,0,.7)}{acu('arena0',-180,900,520,0,.8)}
<img class="abs" src="file://{A}/logo_color2.png" style="left:440px;top:230px;width:200px">
<h1 class="abs" style="left:140px;top:520px;width:800px;text-align:center;font-size:104px">Mirar para<br><em>comprender.</em></h1>
<div class="abs" style="left:490px;top:820px;width:100px;height:2px;background:{C['oro']}"></div>
<img class="abs" src="file://{A}/firma_nombre.png" style="left:300px;top:870px;width:480px">
<div class="abs" style="left:510px;top:940px;width:60px;height:1.5px;background:{C['oro']}"></div>
<p class="abs" style="left:140px;top:964px;width:800px;text-align:center;font-family:Raleway;font-size:25px;font-weight:300;letter-spacing:6px;line-height:1.6;color:#6b6b6b">PSICÓLOGA · PSICOTERAPEUTA<br>PSICOTRAUMATÓLOGA</p>
''')
only=[int(x) for x in sys.argv[1:]] or list(S)
for i in only:
    bg,inner=S[i]; print(render(page(bg,inner),f'{OUT}/{i:02d}.jpg'))
