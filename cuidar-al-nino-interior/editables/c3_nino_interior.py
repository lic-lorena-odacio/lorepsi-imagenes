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
# 2
S[2]=(C['menta'],f'''{hdr(2)}
{acu('arena2',620,860,560,-10,.8)}
<h2 class="abs" style="left:140px;top:330px;width:800px;font-size:72px">En cada adulto vive todavía un niño que, a veces, <em>sigue esperando</em>.</h2>
<p class="abs body" style="left:140px;top:720px;width:760px;font-size:44px">Esperando ser visto, escuchado, consolado.</p>
<div class="abs" style="left:140px;top:880px;width:4px;height:200px;background:{C['oro']}"></div>
<p class="abs body" style="left:180px;top:880px;width:700px;font-size:39px">Lo que en la infancia no tuvo lugar no desaparece: queda guardado en nosotros.</p>
''')
# 3 formas de esquivar
items=[('Exigencia','hacer más, rendir más, no parar'),('Apuro','no dejar espacio para sentir'),('Distracción','ruido, pantallas, ocupaciones'),('Enojo o desconexión','cuando el dolor se acerca demasiado')]
rows=''.join(f'''<div style="height:140px;border-top:2px solid rgba(184,150,79,.55);padding-top:24px">
<p style="font-family:Lora;font-size:42px;font-weight:500">{a}</p><p style="font-size:32px;margin-top:6px;color:#4a4a4a">{b}</p></div>''' for a,b in items)
S[3]=(C['crema'],f'''{hdr(3)}
{acu('verde0',720,-120,460,0,.65)}
<h2 class="abs" style="left:140px;top:280px;width:800px">Muchas veces lo <em>esquivamos</em></h2>
<p class="abs body" style="left:140px;top:475px;width:800px;font-size:36px">Tiene sentido: acercarnos a ese dolor da miedo.</p>
<div class="abs" style="left:140px;top:580px;width:800px">{rows}</div>
''')
# 4 foto completa
S[4]=(C['arena'],f'''{foto('rio-calmo',0,0,1080,1350,'0','50% 60%')}
<div class="abs" style="left:0;top:0;width:1080px;height:320px;background:linear-gradient(rgba(44,44,44,.35),rgba(44,44,44,0))"></div>
{hdr(4,'#F2EFED')}
<div class="abs" style="left:140px;top:620px;width:800px;background:rgba(242,239,237,.93);border-radius:30px;padding:46px 52px;border-left:4px solid {C['oro']}">
<h2 style="font-size:58px">Cuando un bebé llora, quien lo cuida <em>lo toma en brazos</em>.</h2>
<p class="body" style="font-size:35px;margin-top:26px">No necesita saber primero por qué llora: la ternura con que lo sostiene ya empieza a calmarlo. Thich Nhat Hanh propone hacer lo mismo con nuestro propio dolor.</p></div>
''')
# 5 tres gestos
pasos=[('1','Reconocer','Notar que algo duele y nombrarlo: «te veo».'),('2','Abrazar','Sostener la emoción con ternura, sin echarla y sin dejarse arrastrar.'),('3','Mirar en profundidad','Con calma, preguntarse de dónde viene ese dolor.')]
ps=''.join(f'''<div style="position:relative;height:225px">
<div class="paso" style="position:absolute;left:0;top:0;width:100px;height:100px;line-height:94px;font-size:52px">{n}</div>
<p style="position:absolute;left:140px;top:6px;font-family:Lora;font-size:44px;font-weight:500">{t}</p>
<p style="position:absolute;left:140px;top:66px;width:660px;font-size:33px;line-height:1.36">{d}</p></div>''' for n,t,d in pasos)
S[5]=(C['arena'],f'''{hdr(5)}
{acu('lavanda2',660,-140,520,0,.6)}
<h2 class="abs" style="left:140px;top:290px;width:800px">Tres gestos de <em>atención plena</em></h2>
<div class="abs" style="left:140px;top:500px;width:800px">{ps}</div>
''')
# 6 respiracion, foto en banda
S[6]=(C['crema'],f'''{hdr(6)}
{acu('menta1',-180,-160,500,0,.6)}
<h2 class="abs" style="left:140px;top:290px;width:800px">Volver al cuerpo como a una <em>casa</em></h2>
<p class="abs body" style="left:140px;top:480px;width:800px;font-size:38px">La respiración y los pies en el suelo dan un lugar seguro desde donde mirar lo que duele.</p>
{foto('pies-en-el-pasto',0,680,1080,380,'0','50% 55%')}
<div class="abs" style="left:0;top:677px;width:1080px;height:3px;background:{C['oro']}"></div>
<div class="abs" style="left:0;top:1060px;width:1080px;height:3px;background:{C['oro']}"></div>
<p class="abs lora" style="left:140px;top:1090px;width:800px;font-size:34px;font-style:italic;color:{C['violeta']}">No se trata de revivir el pasado, sino de acompañarlo desde el presente.</p>
''')
# 7 hablarle
S[7]=(C['verde'],f'''{hdr(7)}
{acu('arena0',650,880,520,10,.7)}
<h2 class="abs" style="left:140px;top:290px;width:800px">Hablarle al niño <em>que fuiste</em></h2>
<p class="abs body" style="left:140px;top:480px;width:780px;font-size:38px">Hay quienes le escriben una carta y quienes le hablan en voz baja. Importa el tono: el que hubieras necesitado escuchar.</p>
<div class="abs" style="left:140px;top:820px;width:700px;background:{C['crema']};border-radius:40px 40px 40px 8px;padding:44px 52px;box-shadow:0 10px 26px rgba(44,44,44,.14)">
<p class="lora" style="font-size:48px;line-height:1.32;font-style:italic">«Te veo. Estoy acá.<br>Ahora puedo cuidarte.»</p></div>
''')
# 8 no en soledad
S[8]=(C['menta'],f'''{hdr(8)}
<div class="abs" style="left:0;top:0;width:118px;height:1350px;background:{C['lavanda']}"></div>
<div class="abs" style="left:118px;top:0;width:3px;height:1350px;background:{C['oro']}"></div>
{acu('verde1',640,-120,520,0,.6)}{acu('arena2',600,900,520,0,.7)}
<h2 class="abs" style="left:190px;top:330px;width:750px;font-size:70px">No es un camino para hacer en <em>soledad</em></h2>
<p class="abs body" style="left:190px;top:640px;width:740px;font-size:39px">Cuando las heridas nacieron en el vínculo con quienes nos cuidaban, sanar también necesita de un vínculo.</p>
<p class="abs body" style="left:190px;top:900px;width:740px;font-size:39px">La psicoterapia puede ser ese lugar donde ese niño, por fin, es <em>acompañado</em>.</p>
''')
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
