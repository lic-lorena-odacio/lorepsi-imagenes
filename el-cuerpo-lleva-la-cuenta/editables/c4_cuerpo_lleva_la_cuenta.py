import sys; sys.path.insert(0,'/home/claude/render/src')
from base import *
OUT='/home/claude/render/out/el-cuerpo-lleva-la-cuenta'
N=9
def hdr(i,col=None):
    s=f'color:{col}' if col else ''
    return f'<div class="marca" style="{s}">C R I S Á L I D A</div><div class="num" style="{s}">{i}/{N}</div>'
S={}
# 1 Portada: foto completa, papel abajo
S[1]=(C['crema'],f'''{foto('raices',0,0,1080,1350,'0','50% 55%')}
<div class="abs" style="left:110px;top:640px;width:860px;height:590px;background:rgba(242,239,237,.95);border-radius:34px"></div>
<div class="abs" style="left:110px;top:640px;width:4px;height:590px;background:{C['oro']}"></div>
<div class="abs kicker" style="left:170px;top:700px">TRAUMA Y CUERPO</div>
<h1 class="abs" style="left:170px;top:760px;width:760px;font-size:96px">El cuerpo lleva<br>la <em>cuenta</em></h1>
<p class="abs" style="left:172px;top:990px;width:700px;font-size:38px;line-height:1.3;font-weight:500">Lo que se recuerda sin palabras</p>
<p class="abs" style="left:172px;top:1130px;font-size:24px;letter-spacing:3px;color:#6b6b6b">Bessel van der Kolk</p>
<div class="abs" style="left:740px;top:1126px;font-size:28px;letter-spacing:5px;font-weight:700;color:{C['violeta']}">DESLIZA →</div>
''')
# 2
S[2]=(C['menta'],f'''{hdr(2)}
{acu('lavanda1',650,900,520,30,.6)}
<h2 class="abs" style="left:140px;top:320px;width:800px;font-size:74px">Hay experiencias que no se recuerdan como una <em>historia</em>.</h2>
<p class="abs body" style="left:140px;top:680px;width:780px;font-size:42px">Se guardan como fragmentos: una opresión en el pecho, una imagen, un olor, un sobresalto que aparece sin aviso.</p>
''')
# 3 dos memorias
def col(t,items,bg):
    r=''.join(f'<p style="font-size:31px;line-height:1.32;margin-top:22px;padding-left:30px;position:relative"><span class="oro" style="position:absolute;left:0">●</span>{x}</p>' for x in items)
    return f'<div style="width:385px;height:560px;background:{bg};border-radius:28px;padding:36px 34px;display:inline-block;vertical-align:top"><p style="font-family:Lora;font-size:40px;font-weight:500;line-height:1.15">{t}</p>{r}</div>'
S[3]=(C['crema'],f'''{hdr(3)}
{acu('arena0',720,-140,460,0,.6)}
<h2 class="abs" style="left:140px;top:280px;width:800px">Recordar no es lo mismo que <em>revivir</em></h2>
<div class="abs" style="left:140px;top:520px;width:820px">{col('Memoria narrativa',['Tiene principio y final','Se puede contar','Se ubica en el pasado'],C['menta'])}<span style="display:inline-block;width:30px"></span>{col('Memoria <em>traumática</em>',['Llega en fragmentos sensoriales','Cuesta ponerla en palabras','Se vive como si ocurriera ahora'],C['arena'])}</div>
''')
# 4 foto vertical + alarma
S[4]=(C['arena'],f'''{foto('mano-en-el-arbol',0,0,470,1350,'0','40% 50%')}
<div class="abs" style="left:470px;top:0;width:3px;height:1350px;background:{C['oro']}"></div>
<div class="abs" style="left:0;top:0;width:470px;height:300px;background:linear-gradient(rgba(44,44,44,.4),rgba(44,44,44,0))"></div>
<div class="marca" style="color:#F2EFED">C R I S Á L I D A</div><div class="num">4/{N}</div>
<h2 class="abs" style="left:530px;top:300px;width:420px;font-size:62px">La alarma que <em>no se apaga</em></h2>
<p class="abs body" style="left:530px;top:560px;width:410px;font-size:34px;line-height:1.4">La amígdala funciona como un detector de humo: avisa del peligro antes de que podamos pensarlo.</p>
<p class="abs body" style="left:530px;top:860px;width:410px;font-size:34px;line-height:1.4">Después de un trauma puede seguir sonando aunque el peligro <b>ya haya pasado</b>.</p>
''')
# 5 diagrama
S[5]=(C['verde'],f'''{hdr(5)}
{acu('menta2',-160,980,480,0,.6)}
<h2 class="abs" style="left:140px;top:280px;width:800px;font-size:62px">Entre la alarma y la <em>torre de vigilancia</em></h2>
<svg class="abs" style="left:140px;top:470px" width="800" height="420" viewBox="0 0 800 420">
 <circle cx="190" cy="200" r="170" fill="{C['arena']}"/><circle cx="190" cy="200" r="170" fill="none" stroke="{C['oro']}" stroke-width="2.5"/>
 <circle cx="610" cy="200" r="170" fill="{C['crema']}"/><circle cx="610" cy="200" r="170" fill="none" stroke="{C['violeta']}" stroke-width="2"/>
 <text x="190" y="150" text-anchor="middle" font-family="Raleway" font-size="22" letter-spacing="4" font-weight="700" fill="{C['violeta']}">AMÍGDALA</text>
 <text x="190" y="210" text-anchor="middle" font-family="Lora" font-size="38" fill="#2C2C2C">detecta</text>
 <text x="190" y="255" text-anchor="middle" font-family="Lora" font-size="38" fill="#2C2C2C">la amenaza</text>
 <text x="610" y="130" text-anchor="middle" font-family="Raleway" font-size="20" letter-spacing="3" font-weight="700" fill="{C['violeta']}">CORTEZA</text>
 <text x="610" y="158" text-anchor="middle" font-family="Raleway" font-size="20" letter-spacing="3" font-weight="700" fill="{C['violeta']}">PREFRONTAL MEDIAL</text>
 <text x="610" y="215" text-anchor="middle" font-family="Lora" font-size="38" fill="#2C2C2C">observa y</text>
 <text x="610" y="260" text-anchor="middle" font-family="Lora" font-size="38" fill="#2C2C2C">da contexto</text>
</svg>
<p class="abs body" style="left:140px;top:930px;width:800px;font-size:38px">En el estrés traumático, el equilibrio se inclina hacia la alarma y cuesta más registrar que hoy estamos <em>a salvo</em>.</p>
''')
# 6 sin palabras
bars=''.join(f'<rect x="{i*34}" y="{110-h/2}" width="18" height="{h}" rx="9" fill="{C["violeta"]}" opacity="{max(.12,1-i*.05):.2f}"/>' for i,h in enumerate([60,120,90,180,140,200,110,160,70,120,60,90,40,60,30,40,20,24,14,16,10,12,8]))
S[6]=(C['crema'],f'''{hdr(6)}
{acu('lavanda0',650,-160,520,0,.55)}
<div class="abs kicker" style="left:140px;top:290px">TERROR SIN PALABRAS</div>
<h2 class="abs" style="left:140px;top:350px;width:800px;font-size:64px">Cuando el cuerpo recuerda y la voz <em>no encuentra cómo</em></h2>
<svg class="abs" style="left:140px;top:600px" width="800" height="220" viewBox="0 0 800 220">{bars}</svg>
<p class="abs body" style="left:140px;top:870px;width:800px;font-size:37px">Durante una reviviscencia disminuye la actividad del área de Broca, vinculada al lenguaje. Lo vivido se siente con toda la intensidad del cuerpo, y no aparecen las palabras para decirlo.</p>
''')
# 7 foto completa
S[7]=(C['arena'],f'''{foto('luz-en-el-rostro',0,0,1080,1350,'0','50% 50%')}
<div class="abs" style="left:0;top:0;width:1080px;height:320px;background:linear-gradient(rgba(44,44,44,.4),rgba(44,44,44,0))"></div>
{hdr(7,'#F2EFED')}
<div class="abs" style="left:140px;top:270px;width:800px;background:rgba(242,239,237,.93);border-radius:30px;padding:44px 52px;border-left:4px solid {C['oro']}">
<h2 style="font-size:58px">Por eso no alcanza con <em>entenderlo</em></h2>
<p class="body" style="font-size:35px;margin-top:24px">Comprender lo que pasó es importante. El cuerpo, además, necesita vivir experiencias que le muestren que hoy está a salvo.</p></div>
''')
# 8 dos caminos
def camino(t,sub,items,bg):
    r=''.join(f'<p style="font-size:31px;line-height:1.3;margin-top:16px">{x}</p>' for x in items)
    return f'<div style="background:{bg};border-radius:28px;padding:30px 40px;margin-bottom:28px"><p style="font-size:22px;letter-spacing:5px;font-weight:700;color:{C["violeta"]}">{sub}</p><p style="font-family:Lora;font-size:42px;font-weight:500;margin-top:8px">{t}</p>{r}</div>'
S[8]=(C['menta'],f'''{hdr(8)}
{acu('arena2',680,-140,460,0,.6)}
<h2 class="abs" style="left:140px;top:280px;width:800px">Dos caminos que se <em>encuentran</em></h2>
<div class="abs" style="left:140px;top:470px;width:800px">
{camino('Poner en palabras','DE ARRIBA HACIA ABAJO',['Darle un lugar y un sentido a lo vivido, reconectar con otras personas.'],C['crema'])}
{camino('Volver a habitar el cuerpo','DE ABAJO HACIA ARRIBA',['Movimiento, respiración, ritmo: experiencias que contradicen la impotencia.'],C['arena'])}
</div>
<p class="abs lora" style="left:140px;top:1050px;width:800px;font-size:34px;font-style:italic;color:{C['violeta']}">La Terapia EMDR trabaja en ese puente entre recuerdo, cuerpo y sentido.</p>
''')
# 9 cierre
S[9]=(C['crema'],f'''<div class="num">9/{N}</div>
{acu('verde0',-120,-80,560,0,.7)}{acu('lavanda2',650,880,520,20,.6)}
<img class="abs" src="file://{A}/logo_color2.png" style="left:440px;top:230px;width:200px">
<h1 class="abs" style="left:140px;top:520px;width:800px;text-align:center;font-size:104px">El cuerpo<br>también <em>sana.</em></h1>
<div class="abs" style="left:490px;top:820px;width:100px;height:2px;background:{C['oro']}"></div>
<img class="abs" src="file://{A}/firma_nombre.png" style="left:300px;top:870px;width:480px">
<div class="abs" style="left:510px;top:940px;width:60px;height:1.5px;background:{C['oro']}"></div>
<p class="abs" style="left:140px;top:964px;width:800px;text-align:center;font-family:Raleway;font-size:25px;font-weight:300;letter-spacing:6px;line-height:1.6;color:#6b6b6b">PSICÓLOGA · PSICOTERAPEUTA<br>PSICOTRAUMATÓLOGA</p>
''')
only=[int(x) for x in sys.argv[1:]] or list(S)
for i in only:
    bg,inner=S[i]; print(render(page(bg,inner),f'{OUT}/{i:02d}.jpg'))
