import sys; sys.path.insert(0,'/home/claude/render/src')
from base import *
OUT='/home/claude/render/out/fantasmas-y-angeles'
N=9
def hdr(i,col=None):
    s=f'color:{col}' if col else ''
    return f'<div class="marca" style="{s}">C R I S Á L I D A</div><div class="num" style="{s}">{i}/{N}</div>'
S={}
# 1 Portada: foto completa de fotos antiguas, tarjeta centrada abajo
S[1]=(C['crema'],f'''{foto('fotos-antiguas',0,0,1080,1350,'0','50% 50%')}
<div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:rgba(242,239,237,.18)"></div>
<div class="abs" style="left:140px;top:540px;width:800px;height:660px;background:rgba(242,239,237,.95);border-radius:34px;box-shadow:0 14px 36px rgba(44,44,44,.2)"></div>
<div class="abs" style="left:200px;top:600px;width:120px;height:2px;background:{C['oro']}"></div>
<div class="abs kicker" style="left:200px;top:630px">CRIANZA E HISTORIA</div>
<h1 class="abs" style="left:196px;top:690px;width:720px;font-size:84px">Fantasmas y <em>ángeles</em> en la crianza</h1>
<p class="abs" style="left:200px;top:1000px;width:680px;font-size:32px;line-height:1.35">Lo que traemos de nuestra infancia cuando cuidamos</p>
<p class="abs" style="left:200px;top:1130px;font-size:22px;letter-spacing:3px;color:#6b6b6b">Selma Fraiberg · Alicia Lieberman</p>
<div class="abs" style="left:700px;top:1126px;font-size:26px;letter-spacing:5px;font-weight:700;color:{C['violeta']}">DESLIZA →</div>
''')
# 2 escena en primera persona
S[2]=(C['arena'],f'''{hdr(2)}
{acu('lavanda1',650,900,520,30,.55)}
<div class="abs" style="left:140px;top:400px;width:120px;height:3px;background:{C['oro']}"></div>
<p class="abs lora" style="left:140px;top:470px;width:800px;font-size:56px;line-height:1.25">Me escuché decirle <em>«¡Deja de llorar!»</em> y no era mi voz.</p>
<p class="abs body" style="left:140px;top:770px;width:800px;font-size:35px">En el momento de más cansancio aparece una frase, un tono o un gesto que juramos no repetir. Muchas madres y padres lo viven, y suele llegar con culpa.</p>
''')
# 3 Fraiberg
S[3]=(C['menta'],f'''{hdr(3)}
{acu('arena0',720,-140,460,0,.6)}
<div class="abs kicker" style="left:140px;top:290px">SELMA FRAIBERG · 1975</div>
<h2 class="abs" style="left:140px;top:345px;width:800px;font-size:64px">Fantasmas en la habitación del <em>bebé</em></h2>
<p class="abs body" style="left:140px;top:560px;width:800px;font-size:34px">Así llamó a los visitantes del pasado de madres y padres que se cuelan en la crianza sin ser invitados.</p>
<div class="abs" style="left:140px;top:790px;width:800px;background:{C['crema']};border-radius:28px;padding:34px 44px;border-left:4px solid {C['oro']}">
<p class="kicker" style="font-size:20px">DESDE LA GESTALT</p>
<p style="font-size:32px;line-height:1.38;margin-top:12px">Lo que se tragó entero, sin poder masticarlo, vuelve a salir entero: un <b>introyecto</b> que habla con nuestra voz.</p></div>
''')
# 4 lo que se repite
S[4]=(C['crema'],f'''{hdr(4)}
{acu('verde1',-160,960,520,0,.55)}
<h2 class="abs" style="left:140px;top:290px;width:800px;font-size:62px">Lo que se repite no es <em>el recuerdo</em></h2>
<p class="abs body" style="left:140px;top:480px;width:800px;font-size:34px">Fraiberg observó que muchas madres y padres recordaban lo que les había pasado de niños. Lo que no podían recordar era lo que habían sentido.</p>
<div class="abs" style="left:140px;top:790px;width:380px;height:200px;border-radius:26px;background:{C['arena']};padding:30px 34px">
<p class="kicker" style="font-size:19px">SE RECUERDA</p><p class="lora" style="font-size:38px;margin-top:14px">lo que pasó</p></div>
<div class="abs" style="left:560px;top:790px;width:380px;height:200px;border-radius:26px;background:{C['lavanda']};padding:30px 34px">
<p class="kicker" style="font-size:19px;color:#2C2C2C">QUEDA SIN LUGAR</p><p class="lora" style="font-size:38px;margin-top:14px">lo que dolió</p></div>
<p class="abs lora" style="left:140px;top:1050px;width:800px;font-size:33px;font-style:italic;color:{C['violeta']}">El dolor que no pudo sentirse busca cómo volver.</p>
''')
# 5 poder pensarlo + dato Verhage
S[5]=(C['verde'],f'''{hdr(5)}
<h2 class="abs" style="left:140px;top:280px;width:800px;font-size:60px">No es el pasado: es poder <em>pensarlo</em></h2>
<p class="abs body" style="left:140px;top:470px;width:800px;font-size:31px">Peter Fonagy y su equipo vieron que la seguridad del apego de un bebé se podía prever por la capacidad de sus madres y padres de comprender su propia infancia: qué sentían, qué pensaban, qué necesitaban.</p>
<svg class="abs" style="left:140px;top:770px" width="800" height="250" viewBox="0 0 800 250">
<circle cx="125" cy="125" r="105" fill="none" stroke="{C['crema']}" stroke-width="34"/>
<circle cx="125" cy="125" r="105" fill="none" stroke="{C['violeta']}" stroke-width="34" stroke-dasharray="{2*3.1416*105*0.10:.1f} 1000" transform="rotate(-90 125 125)"/>
<text x="125" y="140" text-anchor="middle" font-family="Lora" font-size="52" fill="#2C2C2C">10 %</text>
<text x="275" y="95" font-family="Raleway" font-size="28" font-weight="600" fill="#2C2C2C">La historia de apego de quien cría</text>
<text x="275" y="133" font-family="Raleway" font-size="28" font-weight="600" fill="#2C2C2C">explica cerca del 10 % de la</text>
<text x="275" y="171" font-family="Raleway" font-size="28" font-weight="600" fill="#2C2C2C">seguridad del apego de sus hijos.</text>
<text x="275" y="215" font-family="Raleway" font-size="22" fill="#4A4757">95 estudios, casi 5.000 familias</text>
</svg>
<p class="abs" style="left:140px;top:1060px;width:800px;font-size:29px;line-height:1.35;font-weight:600;color:{C['violeta']}">Pesa, pero no decide.</p>
''')
# 6 ángeles con foto arriba
S[6]=(C['arena'],f'''{foto('mano-abuela',0,0,1080,600,'0','50% 50%')}
<div class="abs" style="left:0;top:600px;width:1080px;height:3px;background:{C['oro']}"></div>
<div class="abs" style="left:0;top:0;width:1080px;height:300px;background:linear-gradient(rgba(44,44,44,.55),rgba(44,44,44,0))"></div>
{hdr(6,'#F2EFED')}
<div class="abs kicker" style="left:140px;top:660px">ALICIA LIEBERMAN · 2005</div>
<h2 class="abs" style="left:140px;top:710px;width:800px;font-size:60px">También hay <em>ángeles</em></h2>
<p class="abs body" style="left:140px;top:810px;width:800px;font-size:31px">Son las memorias de haber sido cuidados con ternura: una abuela, un maestro, una vecina. Esas memorias también se transmiten.</p>
<p class="abs body" style="left:140px;top:1000px;width:800px;font-size:29px">En personas que vivieron maltrato en la infancia, recordar a esos ángeles se asoció con menos síntomas de estrés postraumático en la adultez.</p>
''')
# 7 seguridad ganada
S[7]=(C['crema'],f'''{hdr(7)}
{acu('menta2',700,-120,460,0,.6)}
<h2 class="abs" style="left:140px;top:280px;width:800px;font-size:60px">La transmisión es posible, <em>no un destino</em></h2>
<p class="abs body" style="left:140px;top:470px;width:800px;font-size:32px">La investigación llama <b>seguridad ganada</b> a la que se construye más tarde, en vínculos que ofrecen otra experiencia:</p>
<div class="abs" style="left:140px;top:650px;width:800px;height:170px">
''' + ''.join(f'<div class="abs" style="left:{x}px;top:{y}px;width:250px;height:64px;border-radius:32px;background:{C["menta"]};text-align:center;line-height:64px;font-size:27px;font-weight:600">{t}</div>' for t,(x,y) in zip(['una pareja','una amistad','una abuela','una docente','un grupo','la psicoterapia'],[(0,0),(270,0),(540,0),(0,86),(270,86),(540,86)])) + f'''</div>
<p class="abs body" style="left:140px;top:880px;width:800px;font-size:31px">El programa ABC dedica dos de sus diez sesiones a reconocer las voces del pasado. Quienes lo hicieron pudieron contar su propia historia con más coherencia.</p>
''')
# 8 preguntas guardables
qs=['¿Qué frase de tu infancia aparece cuando te desbordas?','¿De quién es esa voz?','¿Quién te hizo sentir que te veían?','¿Qué quieres transmitir tú?']
qq=''.join(f'<div style="display:flex;margin-bottom:26px"><div class="paso" style="flex:none;width:70px;height:70px;line-height:64px;font-size:34px">{i+1}</div><p class="lora" style="font-size:37px;line-height:1.25;margin-left:28px;padding-top:6px">{q}</p></div>' for i,q in enumerate(qs))
S[8]=(C['menta'],f'''{hdr(8)}
{acu('lavanda0',700,940,460,10,.5)}
<div class="abs kicker" style="left:140px;top:290px">PARA TENER A MANO</div>
<h2 class="abs" style="left:140px;top:345px;width:800px;font-size:58px">Escuchar a los <em>fantasmas</em></h2>
<div class="abs" style="left:140px;top:500px;width:800px">{qq}</div>
<p class="abs" style="left:140px;top:1080px;width:800px;font-size:27px;line-height:1.35;color:#4A4757">Si alguna pregunta te desborda, frena. No hace falta hacerlo en soledad.</p>
''')
# 9 cierre
S[9]=(C['crema'],f'''<div class="num">9/{N}</div>
{acu('arena0',-120,-80,560,0,.7)}{acu('lavanda2',650,880,520,20,.6)}
<img class="abs" src="file://{A}/logo_color2.png" style="left:440px;top:230px;width:200px">
<h1 class="abs" style="left:140px;top:520px;width:800px;text-align:center;font-size:104px">Elegir qué<br><em>transmitir.</em></h1>
<div class="abs" style="left:490px;top:820px;width:100px;height:2px;background:{C['oro']}"></div>
<img class="abs" src="file://{A}/firma_nombre.png" style="left:300px;top:870px;width:480px">
<div class="abs" style="left:510px;top:940px;width:60px;height:1.5px;background:{C['oro']}"></div>
<p class="abs" style="left:140px;top:964px;width:800px;text-align:center;font-family:Raleway;font-size:25px;font-weight:300;letter-spacing:6px;line-height:1.6;color:#6b6b6b">PSICÓLOGA · PSICOTERAPEUTA<br>PSICOTRAUMATÓLOGA</p>
<p class="abs" style="left:140px;top:1090px;width:800px;text-align:center;font-size:30px;color:{C['violeta']};font-weight:600">Guárdalo para cuando lo necesites</p>
''')
only=[int(x) for x in sys.argv[1:]] or list(S)
for i in only:
    bg,inner=S[i]; print(render(page(bg,inner),f'{OUT}/{i:02d}.jpg'))
