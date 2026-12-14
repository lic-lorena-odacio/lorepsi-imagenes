import sys; sys.path.insert(0,'/home/claude/render/src')
from base import *
OUT='/home/claude/render/out/cuidar-al-nino-interior'
N=9
def hdr(i,col=None):
    s=f'color:{col}' if col else ''
    return f'<div class="marca" style="{s}">C R I S Á L I D A</div><div class="num" style="{s}">{i}/{N}</div>'
def li(t): return f'<p class="body" style="font-size:37px;margin-bottom:18px;padding-left:44px;position:relative"><span class="oro" style="position:absolute;left:0;top:0">●</span>{t}</p>'
S={}
# 1 Portada: foto arriba, papel abajo
S[1]=(C['crema'],f'''{foto('mano-en-el-pecho',0,0,1080,760,'0','50% 30%')}
<div class="abs" style="left:0;top:760px;width:1080px;height:3px;background:{C['oro']}"></div>
{acu('menta0',700,980,460,15,.75)}{acu('lavanda1',-200,1120,420,0,.55)}
<div class="abs" style="left:140px;top:150px;padding:10px 22px;background:rgba(242,239,237,.9);font-size:22px;letter-spacing:6px;font-weight:700;color:{C['violeta']}">NIÑO INTERIOR</div>
<h1 class="abs" style="left:140px;top:810px;width:800px;font-size:104px">Cuidar al niño<br><em>que fuiste</em></h1>
<p class="abs" style="left:142px;top:1065px;width:640px;font-size:38px;line-height:1.3;font-weight:500">Lo que la infancia dejó sin abrazar</p>
<p class="abs" style="left:142px;top:1150px;font-size:24px;letter-spacing:3px;color:#6b6b6b">Thich Nhat Hanh</p>
<div class="abs" style="left:740px;top:1146px;font-size:28px;letter-spacing:5px;font-weight:700;color:{C['violeta']}">DESLIZA →</div>
''')
# 2 vulnerabilidad (cita literal)
S[2]=(C['menta'],f"""{hdr(2)}
{acu('arena2',640,900,540,-10,.75)}
<h2 class="abs" style="left:140px;top:290px;width:800px;font-size:70px">En la infancia éramos muy <em>vulnerables</em>.</h2>
<div class="abs" style="left:140px;top:500px;width:4px;height:330px;background:{C['oro']}"></div>
<p class="abs lora" style="left:180px;top:500px;width:740px;font-size:42px;line-height:1.38;font-style:italic">«Una mirada severa de nuestro padre podía hacernos sentir desdichados. Una palabra fuerte de nuestra madre podía causarnos una herida en el corazón.»</p>
<p class="abs body" style="left:140px;top:900px;width:780px;font-size:38px">De niños sentíamos mucho, pero era difícil expresarlo, y no siempre había alguien que pudiera <em>escucharnos</em>.</p>
<p class="abs" style="left:140px;top:1120px;font-size:23px;letter-spacing:3px;color:#6b6b6b">THICH NHAT HANH</p>
""")
# 3 semilla de maiz + asunto inconcluso
S[3]=(C['crema'],f"""{hdr(3)}
{acu('verde0',720,-140,460,0,.6)}
<h2 class="abs" style="left:140px;top:280px;width:800px;font-size:64px">No es solo un <em>recuerdo</em></h2>
<p class="abs lora" style="left:140px;top:420px;width:800px;font-size:39px;line-height:1.38;font-style:italic;color:{C['violeta']}">«El niño interior es tan real como el adulto maduro. Es como la semilla de maíz que sigue siendo real en la planta de maíz.»</p>
{foto('raices',0,690,1080,300,'0','50% 50%')}
<div class="abs" style="left:0;top:687px;width:1080px;height:3px;background:{C['oro']}"></div>
<div class="abs" style="left:0;top:990px;width:1080px;height:3px;background:{C['oro']}"></div>
<p class="abs body" style="left:140px;top:1025px;width:800px;font-size:35px">En Gestalt lo llamamos <em>asunto inconcluso</em>: lo que quedó abierto sigue buscando cierre en el presente.</p>
""")
# 4 meditacion, foto completa
S[4]=(C['arena'],f"""{foto('rio-calmo',0,0,1080,1350,'0','50% 60%')}
<div class="abs" style="left:0;top:0;width:1080px;height:320px;background:linear-gradient(rgba(44,44,44,.35),rgba(44,44,44,0))"></div>
{hdr(4,'#F2EFED')}
<div class="abs" style="left:140px;top:430px;width:800px;background:rgba(242,239,237,.94);border-radius:30px;padding:46px 52px;border-left:4px solid {C['oro']}">
<p style="font-size:24px;letter-spacing:5px;font-weight:700;color:{C['violeta']}">UNA PRÁCTICA</p>
<p class="lora" style="font-size:40px;line-height:1.36;margin-top:22px">«Al inspirar, me veo a mí mismo como un niño de cinco años.<br>Al espirar, sonrío con compasión al niño de cinco años que hay en mí.»</p>
<p class="body" style="font-size:32px;margin-top:26px">Mirarlo con ternura, no con exigencia. Sin apuro, al ritmo que el cuerpo permita.</p></div>
""")
# 5 dos cojines / silla vacia
S[5]=(C['crema'],f"""{foto('dos-sillas',0,0,1080,600,'0','50% 88%')}
<div class="abs" style="left:0;top:0;width:1080px;height:300px;background:linear-gradient(rgba(44,44,44,.35),rgba(44,44,44,0))"></div>
{hdr(5,'#F2EFED')}
<div class="abs" style="left:0;top:600px;width:1080px;height:3px;background:{C['oro']}"></div>
{acu('lavanda1',800,1040,360,0,.5)}
<h2 class="abs" style="left:140px;top:640px;width:800px;font-size:60px">Dos almohadones, <em>dos voces</em></h2>
<p class="abs lora" style="left:140px;top:735px;width:800px;font-size:35px;line-height:1.36;font-style:italic;color:{C['violeta']}">Pones dos almohadones uno frente al otro. Te sientas en uno y miras al otro.</p>
<p class="abs body" style="left:140px;top:870px;width:800px;font-size:33px">Primero le hablas al niño. Después cambias de lugar y lo dejas hablar a él.</p>
<p class="abs body" style="left:140px;top:1000px;width:840px;font-size:33px">Esta práctica dialoga con la <em>silla vacía</em> de la Gestalt,<br>que nace del psicodrama de Moreno<br>y se nutre del zen.</p>
""")
# 6 dialogo
S[6]=(C['verde'],f"""{hdr(6)}
{acu('arena0',660,-120,480,10,.65)}
<h2 class="abs" style="left:140px;top:270px;width:800px;font-size:62px">Dar voz a <em>nuestro niño</em></h2>
<div class="abs" style="left:140px;top:440px;width:720px;background:{C['crema']};border-radius:40px 40px 40px 8px;padding:36px 46px;box-shadow:0 10px 26px rgba(44,44,44,.12)">
<p style="font-size:21px;letter-spacing:4px;font-weight:700;color:#6b6b6b">EL NIÑO</p>
<p class="lora" style="font-size:35px;line-height:1.34;font-style:italic;margin-top:10px">Tengo miedo, me siento frágil e indefenso. Deseo mucho que esté presente una persona adulta.</p></div>
<div class="abs" style="left:220px;top:760px;width:720px;background:{C['menta']};border-radius:40px 40px 8px 40px;padding:36px 46px;box-shadow:0 10px 26px rgba(44,44,44,.12)">
<p style="font-size:21px;letter-spacing:4px;font-weight:700;color:#6b6b6b">LA PERSONA ADULTA</p>
<p class="lora" style="font-size:35px;line-height:1.34;font-style:italic;margin-top:10px">«Bien, te he escuchado, mi niño interior, y comprendo totalmente tu sufrimiento.»</p></div>
<p class="abs body" style="left:140px;top:1075px;width:800px;font-size:33px">No pedía que el dolor desapareciera. Pedía <em>compañía</em>.</p>
""")
# 7 padres de cinco anos + responsabilidad
S[7]=(C['arena'],f"""{hdr(7)}
{acu('menta1',-180,-160,500,0,.6)}
<h2 class="abs" style="left:140px;top:290px;width:800px;font-size:64px">«Tu padre tuvo cinco años antes de <em>convertirse en padre</em>.»</h2>
<p class="abs body" style="left:140px;top:560px;width:790px;font-size:37px">Mirar la historia de quienes nos criaron ayuda a entender de dónde vino el daño.</p>
<div class="abs" style="left:140px;top:770px;width:800px;background:{C['crema']};border-radius:26px;padding:40px 48px;border-left:4px solid {C['oro']}">
<p class="body" style="font-size:35px">Puedo elegir poner límites, verlo por períodos cortos o incluso dejar de relacionarme, y aun así <em>comprender</em>.</p>
<p class="body" style="font-size:35px;margin-top:22px">Comprender no siempre es sinónimo de reconciliación. La compasión no borra la responsabilidad de quien dañó.</p></div>
""")
# 8 no en soledad (sangha)
S[8]=(C['menta'],f"""{hdr(8)}
<div class="abs" style="left:0;top:0;width:118px;height:1350px;background:{C['lavanda']}"></div>
<div class="abs" style="left:118px;top:0;width:3px;height:1350px;background:{C['oro']}"></div>
{acu('verde1',640,-120,520,0,.6)}{acu('arena2',600,920,500,0,.65)}
<h2 class="abs" style="left:190px;top:290px;width:750px;font-size:64px">No es un camino para hacer en <em>soledad</em></h2>
<p class="abs lora" style="left:190px;top:510px;width:740px;font-size:36px;line-height:1.38;font-style:italic;color:{C['violeta']}">«Practicar solo (…) sería demasiado difícil.»</p>
<p class="abs body" style="left:190px;top:630px;width:740px;font-size:36px">El mismo Thich Nhat Hanh lo dice: hace falta cuidado para que el dolor no abrume.</p>
<p class="abs body" style="left:190px;top:820px;width:740px;font-size:36px">Lo que se lastimó en un vínculo también se repara en un vínculo. Nadie se regula solo.</p>
""")
# 9 cierre
S[9]=(C['crema'],f'''<div class="num">9/{N}</div>
{acu('lavanda0',-120,-80,560,0,.7)}{acu('menta2',650,880,520,20,.8)}
<img class="abs" src="file://{A}/logo_color2.png" style="left:440px;top:230px;width:200px">
<h1 class="abs" style="left:140px;top:520px;width:800px;text-align:center;font-size:104px">Abrazar<br>la <em>herida.</em></h1>
<div class="abs" style="left:490px;top:820px;width:100px;height:2px;background:{C['oro']}"></div>
<img class="abs" src="file://{A}/firma_nombre.png" style="left:300px;top:870px;width:480px">
<div class="abs" style="left:510px;top:940px;width:60px;height:1.5px;background:{C['oro']}"></div>
<p class="abs" style="left:140px;top:964px;width:800px;text-align:center;font-family:Raleway;font-size:25px;font-weight:300;letter-spacing:6px;line-height:1.6;color:#6b6b6b">PSICÓLOGA · PSICOTERAPEUTA<br>PSICOTRAUMATÓLOGA</p>
''')
only=[int(x) for x in sys.argv[1:]] or list(S)
for i in only:
    bg,inner=S[i]; print(render(page(bg,inner),f'{OUT}/{i:02d}.jpg'))
