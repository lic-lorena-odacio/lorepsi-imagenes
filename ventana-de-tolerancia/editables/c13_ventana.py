from kit import *
OUT='/home/claude/render/out/ventana-de-tolerancia'; N=10
S={}
S[1]=(C['crema'],f'''{foto('cortina',560,0,520,1350,'0','40% 50%')}
<div class="abs" style="left:556px;top:0;width:4px;height:1350px;background:{C['oro']}"></div>
{acu('menta1',-160,-120,560,0,.55)}{acu('lavanda2',-120,980,460,0,.45)}
{K(300,'UNA HERRAMIENTA<br>PARA GUARDAR',w=380)}
<h1 class="abs" style="left:140px;top:430px;width:400px;font-size:92px">Tu <em>ventana</em> de tolerancia</h1>
<div class="abs" style="left:140px;top:850px;width:100px;height:2px;background:{C['oro']}"></div>
<p class="abs" style="left:140px;top:880px;width:390px;font-size:31px;line-height:1.35">Cuándo podemos sentir y pensar a la vez, y qué hacer cuando nos salimos.</p>
<p class="abs" style="left:140px;top:1060px;font-size:22px;letter-spacing:3px;color:{GL}">Siegel (1999) · Ogden (2006)</p>
{desliza(140,1120)}''')
S[2]=(C['menta'],f'''{hdr(2,N)}{acu('lavanda1',690,960,470,0,.5)}
{T(290,'¿Qué es la <em>ventana de tolerancia</em>?',62)}
{P(460,'Es el margen de activación en el que una emoción, aunque sea intensa, se puede sentir y pensar al mismo tiempo.',37)}
{card(720,f'<p style="font-size:34px;line-height:1.42">Adentro de la ventana podemos <b>registrar</b> lo que pasa, <b>conectar</b> con otras personas y <b>elegir</b> cómo responder.</p>')}
{P(1040,'El concepto es de Daniel Siegel, y en psicotraumatología es una brújula para trabajar a un ritmo tolerable.',27,extra=f'color:{GL}')}''')
def banda(top,h,bg,t,items,col='#2C2C2C'):
    return f'''<div class="abs" style="left:140px;top:{top}px;width:800px;height:{h}px;background:{bg};border-radius:26px;padding:24px 34px">
<p class="lora" style="font-size:36px;font-style:italic;color:{col}">{t}</p><p style="font-size:29px;line-height:1.35;margin-top:8px">{items}</p></div>'''
S[3]=(C['crema'],f'''{hdr(3,N)}
{T(270,'Arriba, adentro <em>y abajo</em>',58)}
{banda(380,215,C['lavanda'],'Hiperactivación','Ansiedad, enojo, pánico, pensamientos acelerados, estar en alerta todo el tiempo.')}
{banda(615,250,C['menta'],'Ventana de tolerancia','Presencia, curiosidad, conexión. Siento y pienso a la vez. Puedo pedir ayuda.',C['violeta'])}
{banda(885,215,C['arena'],'Hipoactivación','Desconexión, vacío, entumecimiento, cansancio que no se va, «no siento nada».')}
<svg class="abs" style="left:880px;top:380px" width="60" height="720"><path d="M30 10 C 0 120, 60 200, 30 300 S 0 520, 30 710" fill="none" stroke="{C['oro']}" stroke-width="3"/></svg>''')
S[4]=(C['arena'],f'''{hdr(4,N)}{acu('verde1',-150,900,480,0,.5)}
{T(290,'No es un defecto: <em>es protección</em>',60)}
{P(470,'Cuando salimos de la ventana, el sistema nervioso hace lo que aprendió para sobrevivir.',36)}
{card(660,f'<p style="font-size:34px;line-height:1.42"><b>Arriba</b>, prepara al cuerpo para defenderse.<br><b>Abajo</b>, apaga y desconecta cuando defenderse no parece posible.</p>')}
{P(960,'Mirarlo así cambia la pregunta: de «¿qué me pasa?» a «¿de qué me está protegiendo?».',34,extra=f'font-family:Lora;font-style:italic;color:{C["violeta"]}')}''')
def ventana(x,top,h,lab):
    return f'''<div class="abs" style="left:{x}px;top:{top}px;width:330px;height:540px;border-radius:24px;background:{C['lavanda']}"></div>
<div class="abs" style="left:{x}px;top:{top+270-h//2}px;width:330px;height:{h}px;background:{C['menta']};border-top:3px solid {C['oro']};border-bottom:3px solid {C['oro']}"></div>
<p class="abs" style="left:{x}px;top:{top+560}px;width:330px;text-align:center;font-size:27px;font-weight:600">{lab}</p>'''
S[5]=(C['crema'],f'''{hdr(5,N)}
{T(270,'Lo abrumador <em>la achica</em>',60)}
{ventana(180,400,300,'Más amplia')}{ventana(570,400,110,'Más angosta')}
{P(1010,'Experiencias abrumadoras sin sostén estrechan la ventana: lo cotidiano desborda o apaga más rápido.',32)}''')
S[6]=(C['menta'],f'''{foto('cortina',0,0,1080,560,'0','50% 40%')}
<div class="abs" style="left:0;top:560px;width:1080px;height:3px;background:{C['oro']}"></div>
<div class="abs" style="left:0;top:0;width:1080px;height:290px;background:linear-gradient(rgba(44,44,44,.5),rgba(44,44,44,0))"></div>
{hdr(6,N,'#F2EFED')}
{K(620,'LA BUENA NOTICIA')}
{T(670,'La ventana <em>se puede ampliar</em>',62)}
{P(840,'En vínculos seguros y en psicoterapia, trabajando en el borde de la ventana y no afuera de ella, de a poco se ensancha.',31)}''')
def lista(t,items,top,bg):
    li=''.join(f'<p style="font-size:33px;line-height:1.3;margin-top:20px">· {i}</p>' for i in items)
    return card(top,f'<p class="lora" style="font-size:38px;font-style:italic;color:{C["violeta"]}">{t}</p>{li}',bg)
S[7]=(C['crema'],f'''{hdr(7,N)}
<div class="abs" style="left:0;top:0;width:60px;height:1350px;background:#CBCBFD"></div>{K(310,'SI ESTÁS ARRIBA')}
{T(360,'Para <em>bajar</em>',62)}
{lista('Hacia la calma',['Exhalar más largo de lo que inhalas.','Apoyar los pies y sentir el piso.','Nombrar cinco cosas que ves.','Una voz amable, propia o de alguien.','Mover el cuerpo para descargar.'],500,C['crema'])}''')
S[8]=(C['arena'],f'''{hdr(8,N)}
{K(310,'SI ESTÁS ABAJO')}
{T(360,'Para <em>volver</em>',62)}
{lista('Hacia la presencia',['Moverte despacio, estirarte.','Mirar alrededor y orientarte: dónde estás, qué día es.','Un aroma, un sabor, una textura.','Sentir el peso del cuerpo en la silla.','Un mensaje breve a alguien de confianza.'],500,C['crema'])}''')
S[9]=(C['verde'],f'''{hdr(9,N)}{acu('menta2',680,940,480,0,.55)}
{T(320,'Para <em>conocerte</em>',66)}
{quotes(['¿Qué me saca de mi ventana?','¿Cómo me doy cuenta de que salí?','¿Qué me ayuda a volver?','¿Con quién me siento dentro de ella?'],470,C['crema'],gap=140,fs=34)}''')
S[10]=cierre(N,C['crema'],'Ampliar<br><em>la ventana.</em>')
run(S,OUT)
