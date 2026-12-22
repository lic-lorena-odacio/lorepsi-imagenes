import sys; sys.path.insert(0,'/home/claude/render/src')
from base import *
OUT='/home/claude/render/out/sensibilidad-parental'
N=10
def hdr(i,col=None):
    s=f'color:{col}' if col else ''
    return f'<div class="marca" style="{s}">C R I S Á L I D A</div><div class="num" style="{s}">{i}/{N}</div>'
S={}
# 1 Portada: panel lavanda a la izquierda + foto a la derecha + tarjeta que cruza
S[1]=(C['crema'],f'''<div class="abs" style="left:0;top:0;width:400px;height:1350px;background:{C['lavanda']}"></div>
{foto('mano-bebe',400,0,680,1350,'0','50% 45%')}
<div class="abs" style="left:398px;top:0;width:4px;height:1350px;background:{C['oro']}"></div>
<div class="abs" style="left:140px;top:430px;width:640px;background:rgba(242,239,237,.96);border-radius:30px;padding:56px 56px 50px;box-shadow:0 14px 36px rgba(44,44,44,.18)">
<p class="kicker">SENSIBILIDAD PARENTAL</p>
<h1 style="font-size:88px;margin-top:26px">Ver, entender y <em>responder</em></h1>
<p style="font-size:34px;line-height:1.35;margin-top:30px">Lo que un bebé necesita de quien lo cuida, y por qué se puede aprender</p></div>
<p class="abs" style="left:142px;top:1110px;font-size:23px;letter-spacing:3px;color:#4A4757">Mary Ainsworth · Mary Dozier</p>
<div class="abs" style="left:700px;top:1106px;font-size:28px;letter-spacing:5px;font-weight:700;color:#F2EFED;text-shadow:0 2px 8px rgba(0,0,0,.4)">DESLIZA →</div>
''')
# 2 Tres pasos
def paso(n,t,d,top):
    return f'''<div class="abs paso" style="left:140px;top:{top}px">{n}</div>
<p class="abs lora" style="left:290px;top:{top+8}px;width:650px;font-size:46px;font-weight:500">{t}</p>
<p class="abs" style="left:290px;top:{top+72}px;width:650px;font-size:31px;line-height:1.35">{d}</p>'''
S[2]=(C['menta'],f'''{hdr(2)}
{acu('arena1',720,1000,480,0,.6)}
<h2 class="abs" style="left:140px;top:280px;width:800px;font-size:64px">¿Qué es la <em>sensibilidad parental</em>?</h2>
{paso(1,'Notar','las señales del bebé: el llanto, la mirada, el cuerpo que se tensa.',470)}
<div class="abs" style="left:198px;top:595px;width:2px;height:70px;background:{C['oro']}"></div>
{paso(2,'Interpretarlas','preguntarse qué necesita, sin dar por hecho que molesta.',680)}
<div class="abs" style="left:198px;top:805px;width:2px;height:70px;background:{C['oro']}"></div>
{paso(3,'Responder','de una manera adecuada y a tiempo.',890)}
<p class="abs lora" style="left:140px;top:1060px;width:800px;font-size:33px;font-style:italic;color:{C['violeta']}">No es una respuesta aislada: es un modo de responder que se repite en el tiempo.</p>
''')
# 3 Gradientes (Ainsworth)
def barra(izq,der,pos,top):
    return f'''<p class="abs" style="left:140px;top:{top}px;width:380px;font-size:28px;font-weight:600;color:#6b6b6b">{izq}</p>
<p class="abs" style="left:540px;top:{top}px;width:400px;text-align:right;font-size:28px;font-weight:600;color:{C['violeta']}">{der}</p>
<div class="abs" style="left:140px;top:{top+52}px;width:800px;height:10px;border-radius:5px;background:linear-gradient(90deg,{C['arena']},{C['lavanda']})"></div>
<div class="abs" style="left:{140+pos}px;top:{top+40}px;width:34px;height:34px;border-radius:17px;background:{C['crema']};border:3px solid {C['oro']}"></div>'''
S[3]=(C['crema'],f'''{hdr(3)}
{acu('verde2',-150,-60,460,0,.5)}
<h2 class="abs" style="left:140px;top:280px;width:800px;font-size:62px">No es todo <em>o nada</em></h2>
<p class="abs body" style="left:140px;top:380px;width:800px;font-size:32px">Mary Ainsworth describió cuatro dimensiones en las que se mueve quien cuida:</p>
{barra('falta de sintonía','sensibilidad',520,520)}
{barra('rechazo','aceptación',610,640)}
{barra('control','colaboración',430,760)}
{barra('lejanía','disponibilidad emocional',560,880)}
<p class="abs lora" style="left:140px;top:1030px;width:800px;font-size:33px;font-style:italic;color:{C['violeta']};line-height:1.3">Todas las personas que crían se mueven en estos gradientes, según el día, el cansancio y su propia historia.</p>
''')
# 4 Especularización marcada
S[4]=(C['arena'],f'''{hdr(4)}
{acu('lavanda2',650,-120,480,0,.55)}
<div class="abs kicker" style="left:140px;top:290px">GERGELY Y WATSON</div>
<h2 class="abs" style="left:140px;top:345px;width:800px;font-size:62px">Un espejo que <em>devuelve</em></h2>
<p class="abs body" style="left:140px;top:470px;width:800px;font-size:33px">Cuando el bebé se asusta, la persona adulta le devuelve esa emoción con la cara y la voz, un poco exagerada y sin perder la calma. Lo llamaron <b>especularización marcada y contingente</b>.</p>
<div class="abs" style="left:200px;top:760px;width:640px;background:{C['crema']};border-radius:40px 40px 40px 8px;padding:34px 44px;box-shadow:0 8px 24px rgba(44,44,44,.12)">
<p class="lora" style="font-size:44px;font-style:italic;color:{C['violeta']}">«¡Uy, qué susto te dio ese ruido!»</p></div>
<p class="abs body" style="left:140px;top:960px;width:800px;font-size:32px">Así el bebé empieza a descubrir su propia mente en la mente de otra persona, y aprende que lo que siente tiene nombre y no lo pone en peligro.</p>
''')
# 5 ABC tres conductas
def card(n,t,d,bg):
    return f'''<div style="background:{bg};border-radius:28px;padding:34px 36px 36px 130px;margin-bottom:30px;position:relative">
<div class="paso" style="position:absolute;left:22px;top:30px;width:86px;height:86px;line-height:80px;font-size:44px">{n}</div>
<p style="font-family:Lora;font-size:44px;font-weight:500">{t}</p><p style="font-size:34px;line-height:1.3;margin-top:10px">{d}</p></div>'''
S[5]=(C['verde'],f'''{hdr(5)}
<div class="abs kicker" style="left:140px;top:280px">PROGRAMA ABC · MARY DOZIER</div>
<h2 class="abs" style="left:140px;top:330px;width:800px;font-size:58px">Tres conductas que se pueden <em>aprender</em></h2>
<div class="abs" style="left:140px;top:520px;width:800px">
{card(1,'Dar cariño y atención','también cuando el niño o la niña no lo pide.',C['crema'])}
{card(2,'Seguir su iniciativa','y disfrutar de estar juntos.',C['menta'])}
{card(3,'Evitar lo intrusivo','y lo que asusta: gritos, amenazas, golpes.',C['crema'])}
</div>''')
# 6 Foto arriba: seguir la iniciativa y deleitarse
S[6]=(C['crema'],f'''{foto('padre-hijo-suelo',0,0,1080,640,'0','50% 40%')}
<div class="abs" style="left:0;top:640px;width:1080px;height:3px;background:{C['oro']}"></div>
<div class="abs" style="left:0;top:0;width:1080px;height:300px;background:linear-gradient(rgba(44,44,44,.55),rgba(44,44,44,0))"></div>
{hdr(6,'#F2EFED')}
<h2 class="abs" style="left:140px;top:700px;width:800px;font-size:58px">Seguir su juego y <em>disfrutarlo</em></h2>
<p class="abs body" style="left:140px;top:850px;width:800px;font-size:32px">Por ejemplo, una niña juega con un camión y su padre le sigue la idea: «¡Ahí viene la conductora!», mientras le sonríe. En esos pequeños momentos, guiados por ella, se construye la autorregulación.</p>
<p class="abs lora" style="left:140px;top:1090px;width:800px;font-size:31px;font-style:italic;color:{C['violeta']}">Los bebés se regulan primero en el cuerpo de otra persona.</p>
''')
# 7 Cuando no lo pide
S[7]=(C['menta'],f'''{hdr(7)}
{acu('lavanda0',700,880,480,10,.5)}
<h2 class="abs" style="left:140px;top:280px;width:800px;font-size:62px">Cuando <em>no lo pide</em></h2>
<p class="abs body" style="left:140px;top:400px;width:800px;font-size:33px">Muchos niños y niñas que vivieron adversidad temprana no muestran que necesitan consuelo, o rechazan a quien se acerca. Sin darse cuenta, la persona adulta responde igual: se aleja.</p>
<div class="abs" style="left:140px;top:700px;width:800px;background:{C['crema']};border-radius:28px;padding:36px 44px;border-left:4px solid {C['oro']}">
<p class="lora" style="font-size:52px;font-style:italic;color:{C['violeta']}">«Deja de llorar.»</p>
<p style="font-size:30px;line-height:1.35;margin-top:16px">Cuando las señales se ignoran una y otra vez, el mensaje se introyecta: pedir molesta, o no sirve.</p></div>
<p class="abs body" style="left:140px;top:1060px;width:800px;font-size:32px">Por eso el cariño también se ofrece cuando no se pide.</p>
''')
# 8 Datos
def bar(x,h,col,lab,val):
    return f'''<rect x="{x}" y="{360-h}" width="110" height="{h}" rx="10" fill="{col}"/>
<text x="{x+55}" y="{350-h}" text-anchor="middle" font-family="Lora" font-size="42" fill="#2C2C2C">{val}</text>
<text x="{x+55}" y="400" text-anchor="middle" font-family="Raleway" font-size="24" font-weight="600" fill="#4A4757">{lab}</text>'''
S[8]=(C['arena'],f'''{hdr(8)}
<h2 class="abs" style="left:140px;top:280px;width:800px;font-size:58px">Lo que mostró la <em>investigación</em></h2>
<p class="abs" style="left:140px;top:460px;width:800px;font-size:30px;line-height:1.35">Bebés de familias acompañadas por el sistema de protección infantil, después de diez visitas en el hogar:</p>
<svg class="abs" style="left:140px;top:580px" width="800" height="430" viewBox="0 0 800 430">
<text x="0" y="30" text-anchor="start" font-family="Raleway" font-size="24" font-weight="700" fill="#584E8C" letter-spacing="3">APEGO DESORGANIZADO</text>
<text x="475" y="30" text-anchor="start" font-family="Raleway" font-size="24" font-weight="700" fill="#584E8C" letter-spacing="3">APEGO SEGURO</text>
{bar(55,int(57*4.4),'#FBFAF8','control','57 %')}{bar(195,int(32*4.4),C['violeta'],'ABC','32 %')}
{bar(475,int(33*4.4),'#FBFAF8','control','33 %')}{bar(615,int(52*4.4),C['violeta'],'ABC','52 %')}
<line x1="0" y1="360" x2="800" y2="360" stroke="{C['oro']}" stroke-width="2"/>
</svg>
<p class="abs" style="left:140px;top:1025px;width:800px;font-size:29px;line-height:1.35">Los efectos en la regulación del estrés (el ritmo del cortisol) seguían a los 3 y a los 7 años.</p>
<p class="abs" style="left:140px;top:1135px;width:800px;font-size:21px;letter-spacing:1px;color:#6b6b6b">Bernard et al. (2012), en Benito-Gómez et al. (2022)</p>
''')
# 9 No ocurre en el vacío
chips=['pobreza','discriminación','salud física o mental','trauma no elaborado','estrés de crianza','soledad']
pos=[(0,0),(270,0),(540,0),(0,86),(270,86),(540,86)]
ch=''.join(f'<div class="abs" style="left:{x}px;top:{y}px;width:250px;height:64px;border-radius:32px;background:{C["crema"]};text-align:center;line-height:64px;font-size:{24 if len(t)>14 else 27}px;font-weight:600">{t}</div>' for t,(x,y) in zip(chips,pos))
S[9]=(C['verde'],f'''{hdr(9)}
{acu('arena2',700,-140,440,0,.55)}
<h2 class="abs" style="left:140px;top:280px;width:800px;font-size:60px">Los cuidados no ocurren <em>en el vacío</em></h2>
<div class="abs" style="left:140px;top:470px;width:800px;height:160px">{ch}</div>
<p class="abs body" style="left:140px;top:680px;width:800px;font-size:32px">Todo esto hace más difícil responder con sensibilidad. Criar necesita sostén: de la pareja, de la familia, de la comunidad y de las políticas de cuidado.</p>
<div class="abs" style="left:140px;top:950px;width:800px;background:{C['crema']};border-radius:28px;padding:30px 40px;border-left:4px solid {C['oro']}">
<p class="lora" style="font-size:31px;font-style:italic;line-height:1.35">Bowlby ya advertía que la energía dedicada a criar no aparece en ningún índice económico.</p></div>
''')
# 10 Cierre
S[10]=(C['crema'],f'''<div class="num">10/{N}</div>
{acu('lavanda0',-120,-80,560,0,.6)}{acu('menta1',650,880,520,20,.65)}
<img class="abs" src="file://{A}/logo_color2.png" style="left:440px;top:230px;width:200px">
<h1 class="abs" style="left:140px;top:520px;width:800px;text-align:center;font-size:104px">Ver para<br><em>responder.</em></h1>
<div class="abs" style="left:490px;top:820px;width:100px;height:2px;background:{C['oro']}"></div>
<img class="abs" src="file://{A}/firma_nombre.png" style="left:300px;top:870px;width:480px">
<div class="abs" style="left:510px;top:940px;width:60px;height:1.5px;background:{C['oro']}"></div>
<p class="abs" style="left:140px;top:964px;width:800px;text-align:center;font-family:Raleway;font-size:25px;font-weight:300;letter-spacing:6px;line-height:1.6;color:#6b6b6b">PSICÓLOGA · PSICOTERAPEUTA<br>PSICOTRAUMATÓLOGA</p>
''')
only=[int(x) for x in sys.argv[1:]] or list(S)
for i in only:
    bg,inner=S[i]; print(render(page(bg,inner),f'{OUT}/{i:02d}.jpg'))
