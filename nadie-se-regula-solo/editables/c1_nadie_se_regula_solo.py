import sys; sys.path.insert(0,'/home/claude/render/src')
from base import *
OUT='/home/claude/render/out/nadie-se-regula-solo'
N=9
def hdr(i): return f'<div class="marca">C R I S Á L I D A</div><div class="num">{i}/{N}</div>'
S={}
# 1 Portada
S[1]=(C['crema'],f'''
<div class="abs" style="left:0;top:0;width:118px;height:1350px;background:{C['lavanda']}"></div>
<div class="abs" style="left:118px;top:0;width:3px;height:1350px;background:{C['oro']}"></div>
{acu('menta0',640,40,560,15,.9)}{acu('arena2',700,860,420,-20,.8)}
<svg class="abs" style="left:610px;top:250px" width="330" height="330" viewBox="0 0 330 330">
 <circle cx="165" cy="165" r="150" fill="{C['verde']}" opacity=".75"/>
 <circle cx="165" cy="165" r="150" fill="none" stroke="{C['oro']}" stroke-width="2.5"/>
 <circle cx="200" cy="190" r="62" fill="{C['lavanda']}"/>
 <circle cx="200" cy="190" r="62" fill="none" stroke="{C['violeta']}" stroke-width="2"/>
</svg>
<div class="abs kicker" style="left:190px;top:300px">CORREGULACIÓN</div>
<h1 class="abs" style="left:190px;top:620px;width:760px;font-size:122px">Nadie se<br>regula <em>solo</em></h1>
<p class="abs" style="left:192px;top:930px;width:660px;font-size:44px;line-height:1.3;font-weight:500">Cómo prestarle tu calma a un adolescente</p>
<div class="abs" style="left:192px;top:1090px;width:90px;height:2px;background:{C['oro']}"></div>
<div class="abs" style="left:760px;top:1140px;font-size:28px;letter-spacing:5px;font-weight:700;color:{C['violeta']}">DESLIZA →</div>
''')
# 2
S[2]=(C['menta'],f'''{hdr(2)}
{acu('lavanda1',-160,980,520,40,.7)}
<h2 class="abs" style="left:140px;top:300px;width:800px;font-size:70px">Cuando un adolescente se desborda, no necesita un <em>sermón</em>.</h2>
<p class="abs body" style="left:140px;top:640px;width:780px;font-size:44px">Necesita un adulto que pueda sostener lo que todavía no puede sostener por sí mismo.</p>
<div class="abs card" style="left:140px;top:900px;width:800px;background:{C['crema']}">
<p class="body" style="font-size:41px">A eso le llamamos <b>corregulación</b> o <b>heterorregulación</b>.</p></div>
''')
# 3 por que - grafico
pts=[(0,560),(80,545),(160,520),(240,480),(320,420),(400,350),(480,280),(560,230),(640,200),(700,190)]
path='M'+' L'.join(f'{x+60},{y-150}' for x,y in pts)
S[3]=(C['crema'],f'''{hdr(3)}
{acu('verde0',720,-120,460,0,.7)}
<h2 class="abs" style="left:140px;top:270px;width:800px">Su cerebro no está «roto»: se está <em>reorganizando</em>.</h2>
<svg class="abs" style="left:140px;top:520px" width="800" height="440" viewBox="0 0 800 440">
 <line x1="60" y1="410" x2="780" y2="410" stroke="#2C2C2C" stroke-width="2"/>
 <line x1="60" y1="20" x2="60" y2="410" stroke="#2C2C2C" stroke-width="2"/>
 <path d="{path} L760,410 L60,410 Z" fill="{C['menta']}" opacity=".9"/>
 <path d="{path}" fill="none" stroke="{C['violeta']}" stroke-width="5" stroke-linecap="round"/>
 <text x="60" y="438" font-family="Raleway" font-size="24" fill="#2C2C2C">infancia</text>
 <text x="330" y="438" font-family="Raleway" font-size="24" fill="#2C2C2C">adolescencia</text>
 <text x="600" y="438" font-family="Raleway" font-size="24" fill="#2C2C2C">adultez joven</text>
 <text x="90" y="60" font-family="Raleway" font-size="28" font-weight="700" fill="{C['violeta']}">corteza prefrontal</text>
 <text x="90" y="96" font-family="Raleway" font-size="26" fill="#2C2C2C">frenar, planificar, pensar</text>
</svg>
<p class="abs body" style="left:140px;top:990px;width:800px;font-size:40px">Mientras la corteza prefrontal madura, <b>tu sistema nervioso funciona como su apoyo externo</b>.</p>
''')
# 4 paso 1
S[4]=(C['arena'],f'''{foto('mar-en-calma',0,0,1080,1350,'0','50% 50%')}
{hdr(4)}
<div class="abs paso" style="left:140px;top:280px;background:rgba(242,239,237,.75)">1</div>
<h2 class="abs" style="left:290px;top:290px;width:650px">Primero, tu propia <em>tormenta</em></h2>
<p class="abs lora" style="left:140px;top:500px;width:800px;font-size:44px;line-height:1.35;font-style:italic;color:#2C2C2C">«Para poder ofrecer calma, primero necesitamos aprender a atravesar nuestras propias tormentas emocionales.»</p>
<div class="abs" style="left:140px;top:850px;width:800px;background:rgba(242,239,237,.9);border-radius:28px;padding:34px 40px 18px 40px;border-left:4px solid {C['oro']}">
<p class="body" style="font-size:37px;margin-bottom:16px;padding-left:44px;position:relative"><span class="oro" style="position:absolute;left:0;top:0">●</span>Respira más lento que de costumbre.</p><p class="body" style="font-size:37px;margin-bottom:16px;padding-left:44px;position:relative"><span class="oro" style="position:absolute;left:0;top:0">●</span>Afloja los hombros y la mandíbula.</p><p class="body" style="font-size:37px;margin-bottom:16px;padding-left:44px;position:relative"><span class="oro" style="position:absolute;left:0;top:0">●</span>Si te desbordaste, date un minuto antes de intervenir.</p></div>
''')
# 5 paso 2
items=[('Voz más baja y más lenta','tu tono le llega antes que tu argumento'),('A su altura, de costado','no de frente ni desde arriba'),('Menos palabras','más presencia')]
rows=''.join(f'''<div style="position:relative;height:190px;border-top:2px solid rgba(184,150,79,.55);padding-top:30px">
<p style="font-family:Lora;font-size:44px;font-weight:500">{a}</p><p style="font-size:35px;margin-top:8px;color:#4a4a4a">{b}</p></div>''' for a,b in items)
S[5]=(C['crema'],f'''{hdr(5)}
<div class="abs" style="left:0;top:250px;width:1080px;height:14px;background:{C['lavanda']}"></div>
{acu('arena0',-200,-200,520,0,.6)}
<div class="abs paso" style="left:140px;top:320px">2</div>
<h2 class="abs" style="left:290px;top:325px;width:660px">Tu cuerpo habla antes que tus <em>palabras</em></h2>
<div class="abs" style="left:140px;top:600px;width:800px">{rows}</div>
''')
# 6 paso 3 tabla
pares=[('«Veo que esto te enojó mucho.»','«No es para tanto.»'),('«Estoy acá.»','«Cálmate ya.»'),('«Cuando quieras, lo hablamos.»','«¿Por qué siempre haces lo mismo?»')]
tr=''.join(f'<tr><td style="padding:12px 18px;border-top:2px solid rgba(255,255,255,.9);font-size:33px;line-height:1.3;width:50%">{a}</td><td style="padding:12px 18px;border-top:2px solid rgba(255,255,255,.9);font-size:33px;line-height:1.3;color:#6b6b6b">{b}</td></tr>' for a,b in pares)
S[6]=(C['verde'],f'''{foto('abrazo',0,0,1080,470,'0','50% 38%')}
<div class="abs" style="left:0;top:470px;width:1080px;height:3px;background:{C['oro']}"></div>
<div class="abs" style="left:0;top:0;width:1080px;height:300px;background:linear-gradient(rgba(44,44,44,.5),rgba(44,44,44,0))"></div>
<div class="marca" style="color:#F2EFED">C R I S Á L I D A</div><div class="num" style="color:#F2EFED">6/{N}</div>
<div class="abs paso" style="left:140px;top:510px;background:{C['crema']}">3</div>
<h2 class="abs" style="left:290px;top:515px;width:660px;font-size:60px">Validar no es estar de <em>acuerdo</em></h2>
<p class="abs body" style="left:140px;top:680px;width:800px;font-size:36px">Es decirle que lo que siente tiene sentido, aunque lo que hizo no esté bien.</p>
<table class="abs" style="left:140px;top:800px;width:800px;border-collapse:collapse;background:rgba(242,239,237,.6);border-radius:20px">
<tr><td style="padding:12px 18px;font-size:24px;letter-spacing:4px;font-weight:700;color:{C['violeta']}">ACERCA</td><td style="padding:12px 18px;font-size:24px;letter-spacing:4px;font-weight:700;color:#6b6b6b">ALEJA</td></tr>{tr}</table>
''')
# 7 paso 4
S[7]=(C['crema'],f'''{hdr(7)}
{acu('lavanda2',700,900,480,0,.6)}
<div class="abs paso" style="left:140px;top:280px">4</div>
<h2 class="abs" style="left:290px;top:290px;width:660px">El límite llega después de la <em>calma</em></h2>
<p class="abs body" style="left:140px;top:500px;width:800px;font-size:41px">Si no estás listo es mejor tomarte una pausa que hacerlo desde la desregulación</p>
<div class="abs" style="left:140px;top:740px;width:340px;height:170px;border-radius:85px;background:{C['menta']};text-align:center;line-height:170px;font-family:Lora;font-size:46px">Conectar</div>
<div class="abs" style="left:505px;top:800px;font-size:50px;color:{C['oro']}">→</div>
<div class="abs" style="left:600px;top:740px;width:340px;height:170px;border-radius:85px;background:{C['arena']};text-align:center;line-height:170px;font-family:Lora;font-size:46px">Redirigir</div>
<p class="abs body" style="left:140px;top:960px;width:800px;font-size:39px">Con el cuerpo en calma se puede hablar de lo que pasó y de lo que no se negocia.</p>
''')
# 8 paso 5
S[8]=(C['menta'],f'''{foto('abrazo-dos-mujeres',560,0,520,1350,'0','36% 50%')}
<div class="abs" style="left:557px;top:0;width:3px;height:1350px;background:{C['oro']}"></div>
<div class="abs" style="left:560px;top:0;width:520px;height:300px;background:linear-gradient(rgba(44,44,44,.45),rgba(44,44,44,0))"></div>
<div class="marca">C R I S Á L I D A</div><div class="num" style="color:#F2EFED">8/{N}</div>
<div class="abs paso" style="left:140px;top:270px">5</div>
<h2 class="abs" style="left:140px;top:410px;width:390px;font-size:56px">Si te desbordaste, <em>repara</em></h2>
<p class="abs body" style="left:140px;top:640px;width:385px;font-size:33px;line-height:1.38">Nadie acompaña sin equivocarse. Lo que fortalece el vínculo no es no fallar nunca: es volver, ponerle palabras y reparar.</p>
<div class="abs" style="left:140px;top:975px;width:620px;background:rgba(242,239,237,.94);border-radius:34px 34px 34px 6px;padding:32px 40px;box-shadow:0 8px 24px rgba(44,44,44,.15)">
<p class="lora" style="font-size:35px;line-height:1.34;font-style:italic">«Ayer te grité. No estuvo bien, y no fue tu culpa. Estoy aprendiendo a hacerlo distinto.»</p></div>
''')
# 9 cierre
S[9]=(C['crema'],f'''<div class="num">9/{N}</div>
{acu('menta2',-120,-80,560,0,.8)}{acu('lavanda0',650,880,520,20,.7)}
<img class="abs" src="file://{A}/logo_color2.png" style="left:440px;top:230px;width:200px">
<h1 class="abs" style="left:140px;top:520px;width:800px;text-align:center;font-size:104px">Calma<br><em>compartida.</em></h1>
<div class="abs" style="left:490px;top:820px;width:100px;height:2px;background:{C['oro']}"></div>
<img class="abs" src="file://{A}/firma_nombre.png" style="left:300px;top:870px;width:480px">
<div class="abs" style="left:510px;top:940px;width:60px;height:1.5px;background:{C['oro']}"></div>
<p class="abs" style="left:140px;top:964px;width:800px;text-align:center;font-family:Raleway;font-size:25px;font-weight:300;letter-spacing:6px;line-height:1.6;color:#6b6b6b">PSICÓLOGA · PSICOTERAPEUTA<br>PSICOTRAUMATÓLOGA</p>
<p class="abs" style="left:140px;top:1090px;width:800px;text-align:center;font-size:30px;color:{C['violeta']};font-weight:600">Guárdalo para cuando lo necesites</p>
''')
only=[int(x) for x in sys.argv[1:]] or list(S)
for i in only:
    bg,inner=S[i]; print(render(page(bg,inner),f'{OUT}/{i:02d}.jpg'))
