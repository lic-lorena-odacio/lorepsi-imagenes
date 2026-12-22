import sys; sys.path.insert(0,'/home/claude/render/src')
from base import *
OUT='/home/claude/render/out/criar-se-aprende'
N=10
def hdr(i,col=None):
    s=f'color:{col}' if col else ''
    return f'<div class="marca" style="{s}">C R I S Á L I D A</div><div class="num" style="{s}">{i}/{N}</div>'
S={}
# 1 Portada: foto arriba a sangre, banda arena abajo con filete dorado
S[1]=(C['arena'],f'''{foto('amasar',0,0,1080,760,'0','50% 22%')}
<div class="abs" style="left:0;top:760px;width:1080px;height:3px;background:{C['oro']}"></div>
<div class="abs" style="left:140px;top:610px;width:800px;background:rgba(242,239,237,.97);border-radius:30px;padding:50px 56px 46px;box-shadow:0 14px 36px rgba(44,44,44,.16)">
<p class="kicker">COMPETENCIAS PARENTALES</p>
<h1 style="font-size:100px;margin-top:22px">Criar se <em>aprende</em></h1>
<p style="font-size:34px;line-height:1.35;margin-top:26px">No hay un instinto: hay historias, oportunidades y sostén</p></div>
<p class="abs" style="left:142px;top:1120px;font-size:23px;letter-spacing:3px;color:#4A4757">Esteban Gómez Muzzio</p>
<div class="abs" style="left:740px;top:1116px;font-size:28px;letter-spacing:5px;font-weight:700;color:{C['violeta']}">DESLIZA →</div>
''')
# 2 ¿Instinto materno?
S[2]=(C['menta'],f'''{hdr(2)}
{acu('lavanda1',690,960,470,0,.5)}
<h2 class="abs" style="left:140px;top:280px;width:800px;font-size:70px">¿Instinto <em>materno</em>?</h2>
<p class="abs body" style="left:140px;top:410px;width:800px;font-size:34px">Durante mucho tiempo se pensó la crianza como algo con lo que se nace: un instinto que algunas personas tienen y otras no.</p>
<div class="abs" style="left:140px;top:600px;width:800px;background:{C['crema']};border-radius:28px;padding:38px 44px;border-left:4px solid {C['oro']}">
<p style="font-size:32px;line-height:1.38">Esa idea deja solo dos casilleros: <b>competente</b> o <b>incompetente</b>. Cuando la soltamos, aparece otra pregunta:</p>
<p class="lora" style="font-size:40px;font-style:italic;color:{C['violeta']};margin-top:20px;line-height:1.25">¿qué oportunidades tuvo esta persona para aprender a cuidar?</p></div>
<p class="abs" style="left:140px;top:1010px;width:800px;font-size:31px;line-height:1.38">La parentalidad es un aprendizaje: necesita oportunidades para aprenderse y condiciones para desplegarse.</p>
''')
# 3 Nadie puede ofrecer lo que no se le dio
S[3]=(C['crema'],f'''{hdr(3)}
{acu('verde1',-170,820,560,0,.55)}
<div class="abs" style="left:140px;top:300px;width:6px;height:250px;background:{C['lavanda']}"></div>
<h1 class="abs" style="left:180px;top:300px;width:760px;font-size:76px;line-height:1.12">Nadie puede ofrecer lo que <em>no se le dio</em>.</h1>
<p class="abs body" style="left:140px;top:610px;width:800px;font-size:33px">Quien cría ofrece las interacciones que quedaron inscritas en su propia historia: el tono, los gestos y las respuestas que aprendió de niña o de niño.</p>
<p class="abs" style="left:140px;top:850px;width:800px;font-size:32px;line-height:1.38">Comprenderlo cambia la pregunta. Ya no es «¿qué le pasa a esta madre?», sino:</p>
<p class="abs lora" style="left:140px;top:980px;width:800px;font-size:40px;font-style:italic;color:{C['violeta']};line-height:1.25">«¿qué necesitó y su historia le negó?»</p>
''')
# 4 Cuatro competencias (2x2)
def comp(t,d,bg,x,y):
    return f'''<div class="abs" style="left:{x}px;top:{y}px;width:385px;height:300px;background:{bg};border-radius:28px;padding:34px 32px">
<div style="width:46px;height:2px;background:{C['oro']};margin-bottom:20px"></div>
<p class="lora" style="font-size:40px;font-weight:500;color:{C['violeta']};font-style:italic">{t}</p>
<p style="font-size:27px;line-height:1.36;margin-top:14px">{d}</p></div>'''
S[4]=(C['arena'],f'''{hdr(4)}
<h2 class="abs" style="left:140px;top:275px;width:800px;font-size:60px">Cuatro competencias que se <em>aprenden</em></h2>
{comp('Vinculares','Promueven un apego seguro y un buen desarrollo socioemocional.',C['crema'],140,450)}
{comp('Formativas','Acompañan el aprendizaje y la socialización.',C['menta'],555,450)}
{comp('Protectoras','Cuidan, resguardan y atienden las necesidades básicas.',C['menta'],140,780)}
{comp('Reflexivas','Permiten pensar en la propia crianza: de dónde viene y hacia dónde va.',C['crema'],555,780)}
<p class="abs" style="left:140px;top:1120px;width:800px;font-size:21px;letter-spacing:1px;color:#6b6b6b">Gómez y Muñoz (2014), Escala de Parentalidad Positiva</p>
''')
# 5 Lo que no es una competencia
chips=['salud mental','empleo','ingresos','vivienda','adicciones','entorno violento']
pos=[(0,0),(270,0),(540,0),(0,86),(270,86),(540,86)]
ch=''.join(f'<div class="abs" style="left:{x}px;top:{y}px;width:250px;height:64px;border-radius:32px;background:{C["crema"]};text-align:center;line-height:64px;font-size:{23 if len(t)>14 else 27}px;font-weight:600">{t}</div>' for t,(x,y) in zip(chips,pos))
S[5]=(C['verde'],f'''{hdr(5)}
{acu('arena1',700,-130,440,0,.55)}
<h2 class="abs" style="left:140px;top:280px;width:800px;font-size:62px">Lo que <em>no</em> es una competencia</h2>
<div class="abs" style="left:140px;top:470px;width:800px;height:160px">{ch}</div>
<p class="abs body" style="left:140px;top:680px;width:800px;font-size:33px">Son condiciones que facilitan o dificultan la crianza. Influyen, y mucho, pero no definen quién es una madre o un padre.</p>
<div class="abs" style="left:140px;top:910px;width:800px;background:{C['crema']};border-radius:28px;padding:32px 40px;border-left:4px solid {C['oro']}">
<p class="lora" style="font-size:32px;font-style:italic;line-height:1.35">Mirar la crianza sin mirar el contexto deja a cada persona sola con una responsabilidad que también es de la comunidad.</p></div>
''')
# 6 Foto: interacciones S.E.A.
def sea(l,t,d,top):
    return f'''<p class="abs lora" style="left:140px;top:{top}px;font-size:64px;color:{C['violeta']};font-style:italic;width:70px">{l}</p>
<p class="abs" style="left:225px;top:{top+10}px;width:715px;font-size:31px;line-height:1.32"><b>{t}</b> {d}</p>'''
S[6]=(C['crema'],f'''{foto('colorear',0,0,1080,560,'0','50% 45%')}
<div class="abs" style="left:0;top:560px;width:1080px;height:3px;background:{C['oro']}"></div>
<div class="abs" style="left:0;top:0;width:1080px;height:290px;background:linear-gradient(rgba(44,44,44,.5),rgba(44,44,44,0))"></div>
{hdr(6,'#F2EFED')}
<h2 class="abs" style="left:140px;top:610px;width:800px;font-size:54px">Lo que importa está en las <em>interacciones</em></h2>
<p class="abs" style="left:140px;top:760px;width:800px;font-size:29px;line-height:1.36">En los momentos de todos los días, se busca que sean:</p>
{sea('S','Sensibles:','notar y entender lo que el niño o la niña necesita.',830)}
{sea('E','Eficaces','para regular y acompañar sus emociones.',940)}
{sea('A','Afectuosas:','buen trato, también en los límites.',1050)}
''')
# 7 Zona de desarrollo próximo de la crianza
S[7]=(C['menta'],f'''{hdr(7)}
<div class="abs kicker" style="left:140px;top:280px">VIGOTSKY, LLEVADO A LA CRIANZA</div>
<h2 class="abs" style="left:140px;top:335px;width:800px;font-size:56px">Crecer desde <em>lo que ya está</em></h2>
<svg class="abs" style="left:140px;top:490px" width="800" height="430" viewBox="0 0 800 430">
<circle cx="195" cy="215" r="190" fill="{C['crema']}" stroke="{C['oro']}" stroke-width="2" stroke-dasharray="6 8"/>
<circle cx="195" cy="215" r="125" fill="{C['lavanda']}" opacity=".55"/>
<circle cx="195" cy="215" r="62" fill="{C['violeta']}"/>
<line x1="257" y1="215" x2="420" y2="120" stroke="{C['oro']}" stroke-width="2"/>
<line x1="320" y1="215" x2="420" y2="215" stroke="{C['oro']}" stroke-width="2"/>
<line x1="385" y1="215" x2="420" y2="310" stroke="{C['oro']}" stroke-width="2"/>
<text x="432" y="128" font-family="Raleway" font-size="28" font-weight="600" fill="#2C2C2C">lo que ya hago</text>
<text x="432" y="223" font-family="Raleway" font-size="28" font-weight="600" fill="#2C2C2C">lo que puedo con sostén</text>
<text x="432" y="318" font-family="Raleway" font-size="28" font-weight="600" fill="#2C2C2C">lo que todavía no</text>
</svg>
<p class="abs body" style="left:140px;top:960px;width:800px;font-size:32px">Toda persona que cría maneja algo, aunque sea poco. Desde ahí se crece: reforzando lo que ya sale bien y abriendo oportunidades donde hubo carencia.</p>
''')
# 8 Los modelos internos cambian
S[8]=(C['arena'],f'''{hdr(8)}
{acu('menta2',660,900,520,0,.6)}
<h2 class="abs" style="left:140px;top:280px;width:800px;font-size:62px">Los modelos internos <em>no quedan fijos</em></h2>
<p class="abs body" style="left:140px;top:460px;width:800px;font-size:33px">Lo que esperamos de los demás y de nosotros se arma en la infancia, en los <b>modelos operativos internos</b>. Con nuevas experiencias y nuevos vínculos significativos, esos modelos cambian.</p>
<div class="abs" style="left:140px;top:770px;width:800px;background:{C['crema']};border-radius:28px;padding:36px 44px;border-left:4px solid {C['oro']}">
<p class="kicker" style="font-size:21px">BOWLBY</p>
<p class="lora" style="font-size:33px;font-style:italic;line-height:1.36;margin-top:14px">En psicoterapia es posible explorarlos, volver a evaluarlos y reestructurarlos a la luz de una comprensión nueva y de lo vivido en el vínculo.</p></div>
''')
# 9 No hay edad
S[9]=(C['crema'],f'''{hdr(9)}
{acu('lavanda2',-140,-60,480,0,.5)}{acu('arena0',690,930,480,0,.55)}
<h1 class="abs" style="left:140px;top:340px;width:800px;font-size:72px;line-height:1.14">No hay una edad a partir de la cual la recuperación sea <em>imposible</em>.</h1>
<div class="abs" style="left:140px;top:720px;width:120px;height:2px;background:{C['oro']}"></div>
<p class="abs body" style="left:140px;top:760px;width:800px;font-size:33px">Es un principio de la salud mental infantil, y vale también para quienes crían. La historia cuenta, y también se puede reescribir.</p>
<p class="abs" style="left:140px;top:1120px;width:800px;font-size:21px;letter-spacing:1px;color:#6b6b6b">Zeanah et al. (2011), en Gómez Muzzio, Silva y Maureira (2024)</p>
''')
# 10 Cierre en menta con logo blanco
S[10]=(C['menta'],f'''<div class="num">10/{N}</div>
{acu('lavanda0',-120,-80,560,0,.5)}{acu('verde0',650,880,520,20,.6)}
<div class="abs" style="left:415px;top:205px;width:250px;height:250px;border-radius:125px;background:{C['crema']};border:2px solid {C['oro']}"></div>
<img class="abs" src="file://{A}/logo_color2.png" style="left:455px;top:240px;width:170px">
<h1 class="abs" style="left:140px;top:530px;width:800px;text-align:center;font-size:110px">Criar se<br><em>aprende.</em></h1>
<div class="abs" style="left:490px;top:830px;width:100px;height:2px;background:{C['oro']}"></div>
<img class="abs" src="file://{A}/firma_nombre.png" style="left:300px;top:880px;width:480px">
<div class="abs" style="left:510px;top:950px;width:60px;height:1.5px;background:{C['oro']}"></div>
<p class="abs" style="left:140px;top:974px;width:800px;text-align:center;font-family:Raleway;font-size:25px;font-weight:300;letter-spacing:6px;line-height:1.6;color:#5f6b66">PSICÓLOGA · PSICOTERAPEUTA<br>PSICOTRAUMATÓLOGA</p>
''')
only=[int(x) for x in sys.argv[1:]] or list(S)
for i in only:
    bg,inner=S[i]; print(render(page(bg,inner),f'{OUT}/{i:02d}.jpg'))
