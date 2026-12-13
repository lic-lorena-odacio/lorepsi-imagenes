import sys; sys.path.insert(0,'/home/claude/render/src')
from base import *
OUT='/home/claude/render/out/ver-al-adolescente'
N=9
def hdr(i): return f'<div class="marca">C R I S Á L I D A</div><div class="num">{i}/{N}</div>'
S={}
S[1]=(C['arena'],f'''{foto('joven-ventana',0,0,1080,1350,'0','22% 50%')}
<div class="abs" style="left:140px;top:545px;width:560px;background:rgba(242,239,237,.93);border-radius:6px;padding:46px 48px 40px 48px;border-top:4px solid {C['oro']}">
<p class="kicker" style="font-size:22px">ADULTOCENTRISMO</p>
<h1 style="font-size:84px;margin-top:20px;line-height:1.05">Ver al adolescente <em>como es</em></h1>
<p style="font-size:28px;letter-spacing:2px;font-weight:500;margin-top:30px">Klaudio Duarte Quapper</p>
<p style="font-size:26px;letter-spacing:5px;font-weight:700;color:{C['violeta']};margin-top:30px;text-align:right">DESLIZA →</p>
</div>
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
S[5]=(C['menta'],f'''{foto('chica-auto',0,0,470,1350,'0','36% 50%')}
<div class="abs" style="left:470px;top:0;width:3px;height:1350px;background:{C['oro']}"></div>
<div class="marca" style="left:520px">C R I S Á L I D A</div><div class="num">5/{N}</div>
<h2 class="abs" style="left:520px;top:270px;width:420px;font-size:54px">¿Qué aprende un adolescente cuando su voz <em>no cuenta</em>?</h2>
<div class="abs" style="left:520px;top:640px;width:420px;height:130px;border-radius:26px;background:{C['crema']};padding:20px 30px"><p style="font-family:Lora;font-size:48px;line-height:1.1">Callar</p><p style="font-size:27px;margin-top:4px">se retira, se cierra</p></div>
<div class="abs" style="left:520px;top:790px;width:420px;height:130px;border-radius:26px;background:{C['crema']};padding:20px 30px"><p style="font-family:Lora;font-size:48px;line-height:1.1">Gritar</p><p style="font-size:27px;margin-top:4px">se opone, se enfrenta</p></div>
<p class="abs body" style="left:520px;top:950px;width:420px;font-size:34px;line-height:1.38">En los dos casos se pierde lo mismo: <b>la confianza para contar lo que le pasa</b>.</p>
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
<div class="abs" style="left:0;top:250px;width:100px;height:480px;background:{C['lavanda']}"></div>
<div class="abs" style="left:100px;top:250px;width:3px;height:480px;background:{C['oro']}"></div>
<h2 class="abs" style="left:170px;top:280px;width:770px;font-size:62px">Escuchar no es renunciar a la <em>autoridad</em></h2>
<p class="abs body" style="left:170px;top:450px;width:760px;font-size:36px">Ver al adolescente como es no significa dejar de poner límites.</p>
<p class="abs lora" style="left:170px;top:575px;width:760px;font-size:52px;line-height:1.2">Significa poner límites <em>con</em> alguien, no <em>sobre</em> alguien.</p>
{foto('conversando-escalones',0,760,1080,590,'0','50% 60%')}
<div class="abs" style="left:0;top:757px;width:1080px;height:3px;background:{C['oro']}"></div>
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
