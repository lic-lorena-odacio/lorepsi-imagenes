import sys
from playwright.sync_api import sync_playwright
D='file:///home/claude/tarot/'
F=''.join(f"@font-face{{font-family:Raleway;font-weight:{w};src:url({D}node_modules/@fontsource/raleway/files/raleway-{s}-{w}-normal.woff2);unicode-range:{u}}}" for w in(400,500,600,700) for s,u in(('latin','U+0000-00FF,U+2000-206F,U+2190-21FF'),))
CSS=F+"""*{box-sizing:border-box;margin:0;padding:0}body{position:relative;overflow:hidden;font-family:Lora;color:#2C2C2C}
.a{position:absolute}em{color:#584E8C;font-style:italic}h1,h2{font-weight:400;line-height:1.14}
.chip{display:inline-block;border:1px solid #BDBBBB;border-radius:22px;background:#fff;font:600 19px Raleway;letter-spacing:2.4px;padding:8px 22px;color:#3d3a4a}
.c{border-radius:14px;box-shadow:0 18px 40px rgba(60,45,30,.28);background:#fff;padding:9px}.c img{display:block;width:100%;border-radius:8px}
.b{background:#fff;border-radius:20px;border-left:7px solid #B8964F}
.q{left:96px;width:888px;background:#fff;border-radius:8px;box-shadow:0 10px 24px rgba(90,70,55,.13);font-size:38px;font-style:italic;color:#584E8C;line-height:1.4;padding:26px 30px 26px 84px}
.q svg{position:absolute;left:34px;top:36px}"""
ST='<svg width="{0}" height="{0}" viewBox="-30 -30 60 60"><path d="M11.0 -23.8L10.6 -23.5L10.1 -23.2L9.7 -22.8L9.3 -22.4L9.0 -21.9L8.7 -21.5L8.2 -21.0L7.9 -20.6L7.5 -20.1L7.2 -19.7L6.9 -19.2L6.4 -18.8L6.0 -18.3L5.6 -17.9L5.3 -17.4L4.8 -17.0L4.6 -16.5L4.3 -16.1L3.8 -15.6L3.5 -15.2L3.0 -14.7L2.6 -14.4L2.1 -14.1L1.7 -13.7L1.2 -13.3L0.8 -12.9L0.3 -12.6L-0.1 -12.1L-0.6 -11.9L-1.0 -11.7L-1.5 -11.5L-1.9 -11.1L-2.4 -11.0L-2.8 -10.8L-3.3 -10.8L-3.7 -10.7L-4.2 -10.7L-4.6 -10.7L-5.1 -10.7L-5.5 -10.6L-6.0 -10.6L-6.4 -10.6L-6.9 -10.6L-7.3 -10.6L-7.8 -10.6L-8.2 -10.6L-8.7 -10.6L-9.1 -10.6L-9.6 -10.6L-10.0 -10.7L-10.5 -10.8L-10.9 -10.9L-11.4 -11.0L-11.8 -11.1L-12.3 -11.2L-12.7 -11.4L-13.2 -11.6L-13.6 -11.6L-14.1 -11.7L-14.5 -11.8L-14.9 -11.8L-15.4 -11.9L-15.8 -11.9L-16.3 -12.0L-16.7 -12.1L-17.2 -12.3L-17.6 -12.4L-18.1 -12.5L-18.5 -12.7L-19.0 -12.8L-19.4 -12.9L-19.9 -13.0L-20.3 -13.2L-20.8 -13.3L-21.2 -13.4L-21.7 -13.4L-22.1 -13.6L-22.6 -13.7L-23.0 -13.8L-23.5 -13.9L-23.9 -13.9L-24.4 -14.2L-24.8 -14.2L-25.3 -14.3L-25.7 -14.4L-26.2 -14.4L-26.6 -14.5L-27.1 -14.6L-27.5 -14.7L-28.0 -14.8L-28.4 -14.7L-28.9 -14.5L-29.0 -14.1L-28.9 -13.6L-28.6 -13.2L-28.1 -12.7L-27.7 -12.4L-27.2 -12.0L-26.8 -11.7L-26.3 -11.4L-25.9 -10.9L-25.4 -10.5L-25.0 -10.1L-24.5 -9.8L-24.1 -9.3L-23.6 -9.0L-23.2 -8.7L-22.7 -8.3L-22.3 -7.9L-21.8 -7.5L-21.4 -7.2L-20.9 -6.9L-20.5 -6.4L-20.0 -6.1L-19.6 -5.6L-19.1 -5.3L-18.7 -4.9L-18.2 -4.6L-17.8 -4.3L-17.3 -3.8L-16.9 -3.5L-16.4 -3.1L-16.0 -2.8L-15.5 -2.4L-15.1 -2.0L-14.6 -1.7L-14.2 -1.3L-13.7 -0.9L-13.3 -0.6L-12.8 -0.1L-12.4 0.3L-12.0 0.8L-11.6 1.2L-11.2 1.7L-10.9 2.1L-10.7 2.6L-10.3 3.0L-10.1 3.5L-9.9 3.9L-9.7 4.4L-9.6 4.8L-9.3 5.3L-9.2 5.7L-9.0 6.2L-8.9 6.6L-8.8 7.1L-8.8 7.5L-8.7 8.0L-8.7 8.4L-8.7 8.9L-8.7 9.3L-8.7 9.8L-8.7 10.2L-8.7 10.7L-8.7 11.1L-8.7 11.6L-8.8 12.0L-8.8 12.5L-8.8 12.9L-8.8 13.4L-8.9 13.8L-8.9 14.3L-8.9 14.7L-8.9 15.2L-8.9 15.6L-9.0 16.1L-9.0 16.5L-9.0 17.0L-9.1 17.4L-9.1 17.9L-9.1 18.3L-9.1 18.8L-9.1 19.2L-9.1 19.7L-9.1 20.1L-9.1 20.6L-9.1 21.0L-9.1 21.5L-9.1 21.9L-9.2 22.4L-9.2 22.8L-9.2 23.3L-9.0 23.7L-8.5 23.8L-8.1 23.7L-7.6 23.4L-7.2 22.9L-6.9 22.5L-6.5 22.0L-6.1 21.6L-5.6 21.1L-5.3 20.7L-4.9 20.2L-4.5 19.8L-4.2 19.3L-3.8 18.9L-3.4 18.4L-3.0 18.0L-2.7 17.5L-2.4 17.1L-2.0 16.6L-1.6 16.2L-1.1 15.7L-0.8 15.3L-0.3 14.8L0.0 14.4L0.4 13.9L0.9 13.5L1.2 13.0L1.7 12.7L2.1 12.3L2.6 11.9L3.0 11.6L3.5 11.4L3.9 11.0L4.4 10.7L4.8 10.5L5.3 10.3L5.7 10.2L6.2 10.1L6.6 9.9L7.1 9.8L7.5 9.7L8.0 9.6L8.4 9.4L8.9 9.3L9.3 9.3L9.8 9.3L10.2 9.3L10.7 9.3L11.1 9.3L11.6 9.4L12.0 9.4L12.5 9.6L12.9 9.6L13.4 9.6L13.8 9.6L14.3 9.6L14.7 9.7L15.2 9.8L15.6 10.0L16.1 10.1L16.5 10.1L17.0 10.2L17.4 10.3L17.9 10.3L18.3 10.5L18.8 10.6L19.2 10.6L19.7 10.7L20.1 10.7L20.6 10.8L21.0 10.9L21.5 10.9L21.9 11.0L22.4 11.1L22.8 11.2L23.3 11.4L23.7 11.5L24.2 11.6L24.6 11.6L25.1 11.7L25.5 11.8L26.0 11.9L26.4 11.9L26.9 12.0L27.3 12.1L27.8 12.1L28.2 12.3L28.7 12.1L29.0 11.8L29.0 11.4L28.7 10.9L28.2 10.6L27.8 10.2L27.3 9.9L26.9 9.6L26.4 9.3L26.0 8.9L25.5 8.5L25.1 8.2L24.6 7.9L24.2 7.5L23.7 7.1L23.3 6.7L22.8 6.3L22.4 6.0L21.9 5.6L21.5 5.2L21.0 4.8L20.6 4.5L20.1 4.3L19.7 3.9L19.2 3.5L18.8 3.1L18.3 2.7L17.9 2.4L17.4 1.9L17.0 1.6L16.5 1.3L16.1 0.9L15.6 0.6L15.2 0.1L14.7 -0.3L14.4 -0.8L14.1 -1.2L13.7 -1.7L13.5 -2.1L13.2 -2.6L12.8 -3.0L12.6 -3.5L12.5 -3.9L12.4 -4.4L12.1 -4.8L11.9 -5.3L11.8 -5.7L11.7 -6.2L11.6 -6.6L11.5 -7.1L11.5 -7.5L11.4 -8.0L11.4 -8.4L11.4 -8.9L11.4 -9.3L11.4 -9.8L11.4 -10.2L11.4 -10.7L11.4 -11.1L11.4 -11.6L11.4 -12.0L11.5 -12.5L11.5 -12.9L11.5 -13.4L11.5 -13.8L11.6 -14.3L11.6 -14.7L11.7 -15.2L11.8 -15.6L11.8 -16.1L11.9 -16.5L11.9 -17.0L12.0 -17.4L12.0 -17.9L12.1 -18.3L12.1 -18.8L12.1 -19.2L12.1 -19.7L12.1 -20.1L12.1 -20.6L12.3 -21.0L12.3 -21.5L12.3 -21.9L12.3 -22.4L12.3 -22.8L12.3 -23.3L11.9 -23.7L11.5 -23.8Z" fill="#B8964F"/></svg>'
st=lambda n:ST.format(n)
M=D+'dodal-limpio.jpg'
def bg(n,col,y0,y1): return f'<img class="a" src="{D}src/{n}.jpg" style="left:0;top:0;width:1080px"><div class="a" style="left:0;top:{y0}px;width:1080px;height:{y1-y0}px;background:{col}"></div>'
P={}
P['01']=(1350,bg('10f','#F2EFED',210,1030)+f'''
<img class="a" src="{D}arco.png" style="left:470px;top:148px;width:449px">
<div class="a c" style="left:182px;top:196px;width:290px;transform:rotate(-5deg)"><img src="{M}"></div>
<h1 class="a" style="left:140px;top:768px;width:800px;text-align:center;font-size:92px;line-height:1.04">Seguir <em>la estrella</em></h1>
<p class="a" style="left:140px;top:890px;width:800px;text-align:center;font-size:38px;line-height:1.36;color:#46435a">Los magos de Oriente<br>y El Mago del Tarot de Marsella</p>
<div class="a" style="left:140px;top:1022px;width:800px;text-align:center"><span class="chip">LECTURA SIMBÓLICA</span> &nbsp;<span class="chip">NO ADIVINATORIA</span></div>
<p class="a" style="left:140px;top:1112px;width:800px;text-align:center;font:500 24px Raleway;letter-spacing:5px">DESLIZA &nbsp;→</p>''')
P['03']=(1350,bg('03','#D9EAE3',262,1350)+f'''
<div class="a c" style="left:96px;top:282px;width:400px"><img src="{M}"></div>
<div class="a" style="left:536px;top:284px"><span class="chip">1 · EL MAGO</span></div>
<h2 class="a" style="left:536px;top:346px;width:470px;font-size:60px">Todo es posible: <em>falta elegir</em></h2>
<p class="a" style="left:536px;top:500px;width:452px;font-size:34px;line-height:1.4">El Mago es el arcano I, el comienzo. Tiene todo sobre la mesa y todavía no eligió.</p>
<p class="a" style="left:536px;top:712px;width:452px;font-size:34px;line-height:1.4">En el Tarot de Marsella, su mesa muestra tres patas. La cuarta queda fuera de la carta: es el paso de <em>lo posible a lo real</em>.</p>
<div class="a b" style="left:96px;top:1076px;width:888px;padding:18px 32px;font-size:32px;line-height:1.34">No adivina el futuro, pregunta por el presente. Quien no elige se queda en <em>un eterno comienzo</em>.</div>''')
def palo(x,y,t,d): return f'<div class="a" style="left:{x}px;top:{y}px;width:434px;height:128px;background:#F2EFED;border-radius:18px;padding:18px 28px"><p style="font-size:35px"><em>{t}</em></p><p style="font-size:29px;margin-top:4px">{d}</p></div>'
P['05']=(1350,bg('05','#fff',262,1350)+f'''
<div class="a" style="left:548px;top:262px;width:532px;height:438px;background:url({M}) -190px -930px/1028px;border-left:4px solid #B8964F"></div>
<div class="a" style="left:96px;top:284px"><span class="chip">3 · LA MESA</span></div>
<h2 class="a" style="left:96px;top:350px;width:430px;font-size:60px">Tomar una <em>herramienta</em></h2>
<p class="a" style="left:96px;top:512px;width:420px;font-size:34px;line-height:1.42">Nadie comienza con todo resuelto. Se comienza aquí y ahora, con lo que hay.</p>
<p class="a" style="left:96px;top:728px;width:888px;font-size:34px;line-height:1.4">En su mesa y en su mano, los cuatro palos del tarot:</p>
{palo(96,800,'Copas','lo que siento')}{palo(550,800,'Espadas','lo que pienso')}{palo(96,944,'Bastos','lo que deseo y creo')}{palo(550,944,'Oros','mi cuerpo y lo material')}
<p class="a" style="left:96px;top:1104px;width:888px;text-align:center;font-size:35px"><em>¿Qué eliges tomar hoy de tu mesa?</em></p>''')
P['09']=(1350,bg('09','#E7DAD1',262,1130)+f'''
<h2 class="a" style="left:96px;top:300px;width:888px;font-size:62px">Este 6 de enero, <em>te invito a preguntarte</em></h2>
<div class="a q" style="top:462px;transform:rotate(-1deg)">{st(28)}¿Hacia dónde te orienta tu estrella?</div>
<div class="a q" style="top:586px;transform:rotate(.8deg)">{st(28)}¿Qué te pide dejar atrás el camino?</div>
<div class="a q" style="top:712px;transform:rotate(-.6deg)">{st(28)}¿Qué eliges tomar hoy de tu mesa?</div>
<div class="a q" style="top:838px;transform:rotate(.6deg)">{st(28)}¿Qué regalo le llevarías al niño o a la niña que fuiste?</div>
<p class="a" style="left:96px;top:1040px;width:888px;text-align:center;font-size:33px;color:#46435a">Sin apuro: las preguntas también son parte del viaje.</p>''')
P['08']=(1350,f'''<img class="a" src="{D}src/08.jpg" style="left:0;top:0;width:1080px"><div class="a" style="left:392px;top:445px;width:680px;height:340px;background:#fff"></div>
<p class="a" style="left:400px;top:448px;width:584px;font-size:34px;line-height:47px">Antes de regresar, los magos fueron advertidos en un sueño. Freud, Jung y Perls les dieron a los sueños un lugar central: expresiones del inconsciente para Freud y Jung, mensaje existencial para Perls.</p>''')
P['historia']=(1920,f'''<div class="a" style="left:0;top:0;width:1080px;height:1920px;background:#F2EFED"></div>
<div class="a" style="left:0;top:0;width:360px;height:1920px;background:#D8EAE3;border-right:4px solid #B8964F"></div>
<div class="a c" style="left:130px;top:300px;width:470px;transform:rotate(-3deg)"><img src="{M}"></div>
<div class="a" style="left:760px;top:360px">{st(150)}</div>
<p class="a" style="left:660px;top:600px;width:360px;font:600 30px/1.5 Raleway;letter-spacing:5px">NUEVO EN<br>INSTAGRAM</p>
<h1 class="a" style="left:420px;top:1250px;width:620px;font-size:116px;line-height:1.05">Seguir<br><em>la estrella</em></h1>
<p class="a" style="left:424px;top:1520px;width:580px;font-size:42px;line-height:1.36;color:#46435a">Los magos de Oriente<br>y El Mago del Tarot de Marsella</p>
<p class="a" style="left:424px;top:1730px;font:600 38px Raleway">@lorepsi.uy</p>''')
with sync_playwright() as p:
    b=p.chromium.launch()
    for k,(h,html) in P.items():
        pg=b.new_page(viewport=dict(width=1080,height=h))
        open(f'{k}.html','w').write(f'<meta charset=utf-8><style>{CSS}</style><body style="width:1080px;height:{h}px">{html}')
        pg.goto(f'{D}{k}.html'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(200)
        pg.screenshot(path=f'out/{k}.jpg',type='jpeg',quality=94)
