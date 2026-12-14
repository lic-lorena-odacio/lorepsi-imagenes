import sys; sys.path.insert(0,'/home/claude/render/src')
from base import *
OUT='/home/claude/render/out/los-deberias'
N=9
def hdr(i,col=None):
    s=f'color:{col}' if col else ''
    return f'<div class="marca" style="{s}">C R I S Á L I D A</div><div class="num" style="{s}">{i}/{N}</div>'
S={}
S[1]=(C['crema'],f'''{foto('jaula-abierta',0,0,1080,1350,'0','50% 45%')}
<div class="abs" style="left:110px;top:640px;width:860px;height:580px;background:rgba(242,239,237,.95);border-radius:34px"></div>
<div class="abs" style="left:110px;top:640px;width:4px;height:580px;background:{C['oro']}"></div>
<div class="abs kicker" style="left:170px;top:700px">MANDATOS E INTROYECTOS</div>
<h1 class="abs" style="left:170px;top:760px;width:760px;font-size:96px">Los <em>deberías</em> que tragamos enteros</h1>
<p class="abs" style="left:172px;top:1130px;font-size:24px;letter-spacing:3px;color:#6b6b6b">Fritz y Laura Perls</p>
<div class="abs" style="left:740px;top:1126px;font-size:28px;letter-spacing:5px;font-weight:700;color:{C['violeta']}">DESLIZA →</div>
''')
S[2]=(C['arena'],f'''{hdr(2)}
{acu('lavanda2',660,880,520,0,.6)}
<p class="abs lora" style="left:140px;top:300px;width:800px;font-size:64px;line-height:1.25">Deberías ser <em>fuerte</em>.</p>
<p class="abs lora" style="left:220px;top:430px;width:760px;font-size:64px;line-height:1.25">Deberías no <em>molestar</em>.</p>
<p class="abs lora" style="left:140px;top:560px;width:800px;font-size:64px;line-height:1.25">Deberías poder <em>con todo</em>.</p>
<div class="abs" style="left:140px;top:760px;width:120px;height:2px;background:{C['oro']}"></div>
<p class="abs body" style="left:140px;top:810px;width:800px;font-size:44px">¿De quién es esa voz?</p>
<p class="abs body" style="left:140px;top:900px;width:780px;font-size:36px;color:#4A4757">Muchas veces suena como propia, y no lo es.</p>
''')
S[3]=(C['crema'],f'''{hdr(3)}
{acu('menta0',700,-140,460,0,.6)}
<div class="abs kicker" style="left:140px;top:290px">INTROYECCIÓN · GESTALT</div>
<h2 class="abs" style="left:140px;top:345px;width:800px">Tragar sin <em>masticar</em></h2>
<p class="abs body" style="left:140px;top:500px;width:800px;font-size:42px">En <i>Yo, hambre y agresión</i>, Fritz y Laura Perls compararon la forma de incorporar ideas con la forma de comer.</p>
<p class="abs body" style="left:140px;top:790px;width:800px;font-size:42px">Antes de tener dientes, solo podemos tragar. Lo que se traga entero queda adentro sin digerir: <b>no se asimiló, no se hizo propio</b>.</p>
''')
def paso(n,t,d,x):
    return f'''<div class="abs" style="left:{x}px;top:0;width:250px;text-align:center">
<div class="paso" style="margin:0 auto">{n}</div>
<p class="lora" style="font-size:36px;margin-top:22px;font-weight:500">{t}</p>
<p style="font-size:27px;line-height:1.3;margin-top:10px">{d}</p></div>'''
S[4]=(C['menta'],f'''{hdr(4)}
{acu('arena1',-160,980,500,0,.55)}
<h2 class="abs" style="left:140px;top:280px;width:800px">Masticar es <em>darse cuenta</em></h2>
<div class="abs" style="left:140px;top:450px;width:800px;height:330px">
<div class="abs" style="left:190px;top:59px;width:420px;height:2px;background:{C['oro']}"></div>
{paso(1,'Tragar','el mandato tal como llegó',0)}{paso(2,'Masticar','de dónde viene, a quién servía',275)}{paso(3,'Elegir','asimilar lo que sirve, devolver lo que no',550)}
</div>
<p class="abs body" style="left:140px;top:860px;width:800px;font-size:37px">Masticar un mandato es mirarlo de cerca antes de decidir si sigue siendo tuyo.</p>
''')
S[5]=(C['crema'],f'''{foto('escribir-ventana',0,0,470,1350,'0','45% 50%')}
<div class="abs" style="left:470px;top:0;width:3px;height:1350px;background:{C['oro']}"></div>
<div class="abs" style="left:0;top:0;width:470px;height:330px;background:linear-gradient(rgba(44,44,44,.55),rgba(44,44,44,0))"></div>
<div class="marca" style="color:#F2EFED">C R I S Á L I D A</div><div class="num">5/{N}</div>
<div class="abs kicker" style="left:530px;top:300px;font-size:21px">FEMINISMOS</div>
<h2 class="abs" style="left:530px;top:350px;width:420px;font-size:62px">Ser <em>para otros</em></h2>
<p class="abs body" style="left:530px;top:470px;width:410px;font-size:32px;line-height:1.4">La antropóloga Marcela Lagarde describió cómo a muchas mujeres se las educó para una existencia volcada a otras personas: cuidar, sostener, postergarse.</p>
<p class="abs body" style="left:530px;top:850px;width:410px;font-size:32px;line-height:1.4">Lo llamó <em>cautiverio</em>: no una cárcel visible, sino un mandato cultural sobre lo que se espera de una mujer.</p>
''')
rows=[('«Una buena mujer no se queja»','El enojo legítimo se queda sin lugar'),('«Primero los demás»','Las propias necesidades se vuelven invisibles'),('«Un hombre no llora»','La tristeza busca salida en el aislamiento o la irritación'),('«Tienes que poder sin ayuda»','Pedir ayuda se vive como un fracaso')]
tr=''.join(f'<tr><td style="padding:20px 18px 20px 0;border-top:1.5px solid {C["oro"]};font-family:Lora;font-style:italic;color:{C["violeta"]};font-size:30px;width:380px;vertical-align:top">{a}</td><td style="padding:20px 0;border-top:1.5px solid {C["oro"]};font-size:29px;line-height:1.3;vertical-align:top">{b}</td></tr>' for a,b in rows)
S[6]=(C['arena'],f'''{hdr(6)}
<h2 class="abs" style="left:140px;top:280px;width:800px;font-size:60px">Los mandatos no tienen <em>un solo género</em></h2>
<table class="abs" style="left:140px;top:470px;width:800px;border-collapse:collapse">
<tr><td style="padding-bottom:12px;font-size:21px;letter-spacing:5px;font-weight:700;color:{C['violeta']}">EL MANDATO</td><td style="padding-bottom:12px;font-size:21px;letter-spacing:5px;font-weight:700;color:{C['violeta']}">LO QUE ESCONDE</td></tr>{tr}</table>
''')
S[7]=(C['verde'],f'''{hdr(7)}
{acu('lavanda1',680,-150,460,0,.55)}
<div class="abs kicker" style="left:140px;top:290px">MIRADA SENSIBLE AL TRAUMA</div>
<h2 class="abs" style="left:140px;top:345px;width:800px">No fueron <em>errores</em></h2>
<p class="abs body" style="left:140px;top:500px;width:800px;font-size:38px">Muchos mandatos fueron protección. En un ambiente hostil, no molestar o adelantarse a lo que otra persona necesitaba era una forma de estar a salvo.</p>
<div class="abs" style="left:140px;top:860px;width:800px;background:{C['crema']};border-radius:28px;padding:32px 42px;border-left:4px solid {C['oro']}">
<p class="lora" style="font-size:36px;line-height:1.3">No se trata de culparte por haberlos tragado, sino de revisarlos <em>hoy</em>, cuando el contexto ya es otro.</p></div>
''')
qs=['¿Con qué voz lo escucho?','¿Qué pasaba si no lo cumplía?','¿Para qué me sirvió?','¿Qué quiero conservar y qué quiero devolver?']
ql=''.join(f'<p style="font-family:Lora;font-size:38px;line-height:1.28;margin-top:30px;padding-left:44px;position:relative"><span class="oro" style="position:absolute;left:0;font-family:Raleway;font-size:30px;top:4px">{i+1}</span>{q}</p>' for i,q in enumerate(qs))
S[8]=(C['menta'],f'''{hdr(8)}
{acu('arena0',-150,960,500,0,.55)}
<div class="abs kicker" style="left:140px;top:290px">PARA MASTICAR</div>
<h2 class="abs" style="left:140px;top:345px;width:800px;font-size:60px">Elige un <em>debería</em> y pregúntale:</h2>
<div class="abs card" style="left:140px;top:510px;width:800px;background:{C['crema']};padding:14px 48px 40px">{ql}</div>
''')
S[9]=(C['crema'],f'''<div class="num">9/{N}</div>
{acu('arena2',-120,-80,560,0,.7)}{acu('verde1',650,880,520,20,.6)}
<img class="abs" src="file://{A}/logo_color2.png" style="left:440px;top:230px;width:200px">
<h1 class="abs" style="left:140px;top:520px;width:800px;text-align:center;font-size:104px">Masticar lo<br><em>heredado.</em></h1>
<div class="abs" style="left:490px;top:820px;width:100px;height:2px;background:{C['oro']}"></div>
<img class="abs" src="file://{A}/firma_nombre.png" style="left:300px;top:870px;width:480px">
<div class="abs" style="left:510px;top:940px;width:60px;height:1.5px;background:{C['oro']}"></div>
<p class="abs" style="left:140px;top:964px;width:800px;text-align:center;font-family:Raleway;font-size:25px;font-weight:300;letter-spacing:6px;line-height:1.6;color:#6b6b6b">PSICÓLOGA · PSICOTERAPEUTA<br>PSICOTRAUMATÓLOGA</p>
''')
only=[int(x) for x in sys.argv[1:]] or list(S)
for i in only:
    bg,inner=S[i]; print(render(page(bg,inner),f'{OUT}/{i:02d}.jpg'))
