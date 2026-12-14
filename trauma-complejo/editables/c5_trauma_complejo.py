import sys; sys.path.insert(0,'/home/claude/render/src')
from base import *
OUT='/home/claude/render/out/trauma-complejo'
N=9
def hdr(i,col=None):
    s=f'color:{col}' if col else ''
    return f'<div class="marca" style="{s}">C R I S Á L I D A</div><div class="num" style="{s}">{i}/{N}</div>'
S={}
# 1 Portada: foto completa, papel a la izquierda
S[1]=(C['crema'],f'''{foto('ventana-lluvia',0,0,1080,1350,'0','50% 40%')}
<div class="abs" style="left:110px;top:560px;width:860px;height:660px;background:rgba(242,239,237,.95);border-radius:34px"></div>
<div class="abs" style="left:110px;top:560px;width:4px;height:660px;background:{C['oro']}"></div>
<div class="abs kicker" style="left:170px;top:620px">TRAUMA COMPLEJO</div>
<h1 class="abs" style="left:170px;top:680px;width:760px;font-size:84px">Cuando el trauma no fue un hecho, sino un <em>clima</em></h1>
<p class="abs" style="left:172px;top:1130px;font-size:24px;letter-spacing:3px;color:#6b6b6b">Judith Herman</p>
<div class="abs" style="left:740px;top:1126px;font-size:28px;letter-spacing:5px;font-weight:700;color:{C['violeta']}">DESLIZA →</div>
''')
# 2
S[2]=(C['menta'],f'''{hdr(2)}
{acu('lavanda1',650,920,520,30,.55)}
<h2 class="abs" style="left:140px;top:320px;width:800px;font-size:76px">Hay heridas que no caben en <em>un recuerdo</em>.</h2>
<p class="abs body" style="left:140px;top:640px;width:790px;font-size:42px">No hubo un día en que todo cambió. Hubo años: un clima de miedo, de silencio o de desprotección que se respiraba todos los días.</p>
<p class="abs lora" style="left:140px;top:960px;width:790px;font-size:40px;font-style:italic;color:{C['violeta']}">Lo traumático no fue un momento. Fue el aire.</p>
''')
# 3 sin salida
items=['una infancia con violencia o abuso','una casa donde el miedo organizaba todo','una pareja que controla y aísla','la guerra, la tortura, la persecución']
li=''.join(f'<p style="font-size:35px;line-height:1.3;margin-top:20px;padding-left:34px;position:relative"><span class="oro" style="position:absolute;left:0">●</span>{x}</p>' for x in items)
S[3]=(C['crema'],f'''{hdr(3)}
{acu('arena0',720,-140,460,0,.6)}
<h2 class="abs" style="left:140px;top:280px;width:800px">Cuando no había <em>salida</em></h2>
<p class="abs body" style="left:140px;top:420px;width:800px;font-size:37px">En 1992, Judith Herman propuso el término <b>trauma complejo</b> para el daño prolongado y repetido, en contextos de los que no se podía escapar:</p>
<div class="abs card" style="left:140px;top:660px;width:800px;background:{C['arena']}">{li}</div>
<p class="abs lora" style="left:140px;top:1065px;width:800px;font-size:34px;font-style:italic;color:{C['violeta']}">La clave no es solo lo que pasó, sino que no había adónde ir.</p>
''')
# 4 CIE-11 línea de tiempo
def hito(x,anio,txt):
    return f'''<circle cx="{x}" cy="90" r="16" fill="{C['crema']}" stroke="{C['oro']}" stroke-width="3"/>
<text x="{x}" y="50" text-anchor="middle" font-family="Lora" font-size="40" fill="{C['violeta']}">{anio}</text>
<text x="{x}" y="150" text-anchor="middle" font-family="Raleway" font-size="24" font-weight="600" fill="#2C2C2C">{txt[0]}</text>
<text x="{x}" y="182" text-anchor="middle" font-family="Raleway" font-size="24" font-weight="600" fill="#2C2C2C">{txt[1]}</text>'''
S[4]=(C['arena'],f'''{hdr(4)}
{acu('verde1',-160,960,520,0,.55)}
<div class="abs kicker" style="left:140px;top:290px">CIE-11 · OMS</div>
<h2 class="abs" style="left:140px;top:345px;width:800px">Hoy tiene <em>nombre propio</em></h2>
<svg class="abs" style="left:140px;top:500px" width="800" height="200" viewBox="0 0 800 200">
<line x1="110" y1="90" x2="690" y2="90" stroke="{C['oro']}" stroke-width="2"/>
{hito(110,'1992',('Herman lo','describe'))}{hito(400,'2019',('La OMS','lo aprueba'))}{hito(690,'2022',('Entra en','vigencia'))}
</svg>
<p class="abs body" style="left:140px;top:760px;width:800px;font-size:37px">La Clasificación Internacional de Enfermedades (CIE-11) reconoce el <b>TEPT complejo</b>: los síntomas del estrés postraumático más tres alteraciones persistentes en la manera de sentir, de verse y de vincularse.</p>
''')
# 5 tres huellas
def huella(n,t,d,bg):
    return f'''<div style="background:{bg};border-radius:28px;padding:26px 36px 28px 130px;margin-bottom:24px;position:relative">
<div class="paso" style="position:absolute;left:22px;top:24px;width:86px;height:86px;line-height:80px;font-size:44px">{n}</div>
<p style="font-family:Lora;font-size:40px;font-weight:500">{t}</p><p style="font-size:32px;line-height:1.3;margin-top:8px">{d}</p></div>'''
S[5]=(C['verde'],f'''{hdr(5)}
<h2 class="abs" style="left:140px;top:280px;width:800px;font-size:62px">Tres huellas que se <em>suman</em></h2>
<div class="abs" style="left:140px;top:430px;width:800px">
{huella(1,'Regular las emociones','Emociones que desbordan o se apagan, y cuesta volver a la calma.',C['crema'])}
{huella(2,'La imagen de sí','Sentirse sin valor, derrotada o derrotado, con culpa y vergüenza.',C['menta'])}
{huella(3,'Los vínculos','Cuesta sostener la cercanía; ante emociones intensas, la tendencia es alejarse.',C['crema'])}
</div>''')
# 6 foto vertical + vergüenza
S[6]=(C['crema'],f'''{foto('niebla-bosque',0,0,470,1350,'0','50% 50%')}
<div class="abs" style="left:470px;top:0;width:3px;height:1350px;background:{C['oro']}"></div>
<div class="marca">C R I S Á L I D A</div><div class="num">6/{N}</div>
<h2 class="abs" style="left:530px;top:300px;width:420px;font-size:58px">La vergüenza <em>no es de quien la siente</em></h2>
<p class="abs lora" style="left:530px;top:600px;width:410px;font-size:34px;font-style:italic;color:{C['violeta']};line-height:1.35">«La vergüenza es la experiencia vicaria del desprecio del otro.»</p>
<p class="abs" style="left:530px;top:780px;font-size:22px;letter-spacing:3px;color:#6b6b6b">JUDITH HERMAN</p>
<p class="abs body" style="left:530px;top:850px;width:410px;font-size:32px;line-height:1.4">Quien creció bajo amenaza aprendió a mirarse con los ojos de quien dañaba. Esa mirada no es propia: fue impuesta.</p>
''')
# 7 transdiagnóstico
chips=['ansiedad','depresión','insomnio','consumo','dolor crónico','disociación']
pos=[(0,0),(270,0),(540,0),(0,86),(270,86),(540,86)]
ch=''.join(f'<div class="abs" style="left:{x}px;top:{y}px;width:250px;height:64px;border-radius:32px;background:{C["crema"]};text-align:center;line-height:64px;font-size:28px;font-weight:600">{t}</div>' for t,(x,y) in zip(chips,pos))
S[7]=(C['menta'],f'''{hdr(7)}
{acu('arena2',700,-140,440,0,.55)}
<h2 class="abs" style="left:140px;top:280px;width:800px;font-size:62px">Muchos diagnósticos, <em>una misma historia</em></h2>
<div class="abs" style="left:140px;top:450px;width:800px;height:160px">{ch}</div>
<p class="abs body" style="left:140px;top:660px;width:800px;font-size:34px">Herman advirtió que los diagnósticos de personalidad que más se dan a las mujeres solían pasar por alto el impacto de la violencia vivida.</p>
<div class="abs" style="left:140px;top:910px;width:800px;background:{C['crema']};border-radius:28px;padding:30px 40px;border-left:4px solid {C['oro']}">
<p class="kicker" style="font-size:20px">ABORDAJE SENSIBLE AL TRAUMA</p>
<p class="lora" style="font-size:38px;margin-top:10px">No <em>¿qué tienes de malo?</em>, sino <em>¿qué te pasó?</em></p></div>
''')
# 8 foto completa: reparar en el vínculo
S[8]=(C['arena'],f'''{foto('manos-taza',0,0,1080,1350,'0','50% 50%')}
<div class="abs" style="left:0;top:0;width:1080px;height:320px;background:linear-gradient(rgba(44,44,44,.45),rgba(44,44,44,0))"></div>
{hdr(8,'#F2EFED')}
<div class="abs" style="left:140px;top:560px;width:800px;background:rgba(242,239,237,.94);border-radius:30px;padding:44px 52px;border-left:4px solid {C['oro']}">
<h2 style="font-size:56px">Si el daño fue en el vínculo, la reparación <em>también</em></h2>
<p class="body" style="font-size:33px;margin-top:22px">Vínculos predecibles, que respetan el ritmo y no exigen. Sanar no es olvidar: es que lo vivido deje de organizar el presente.</p></div>
''')
# 9 cierre
S[9]=(C['crema'],f'''<div class="num">9/{N}</div>
{acu('lavanda0',-120,-80,560,0,.6)}{acu('menta2',650,880,520,20,.65)}
<img class="abs" src="file://{A}/logo_color2.png" style="left:440px;top:230px;width:200px">
<h1 class="abs" style="left:140px;top:520px;width:800px;text-align:center;font-size:104px">Nombrar lo<br>que <em>pasó.</em></h1>
<div class="abs" style="left:490px;top:820px;width:100px;height:2px;background:{C['oro']}"></div>
<img class="abs" src="file://{A}/firma_nombre.png" style="left:300px;top:870px;width:480px">
<div class="abs" style="left:510px;top:940px;width:60px;height:1.5px;background:{C['oro']}"></div>
<p class="abs" style="left:140px;top:964px;width:800px;text-align:center;font-family:Raleway;font-size:25px;font-weight:300;letter-spacing:6px;line-height:1.6;color:#6b6b6b">PSICÓLOGA · PSICOTERAPEUTA<br>PSICOTRAUMATÓLOGA</p>
''')
only=[int(x) for x in sys.argv[1:]] or list(S)
for i in only:
    bg,inner=S[i]; print(render(page(bg,inner),f'{OUT}/{i:02d}.jpg'))
