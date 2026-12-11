import sys; sys.path.insert(0,'/home/claude/render/src')
from base import *
W,H=1080,1920
h1=page(C['menta'],f'''
{acu('lavanda1',600,-120,620,10,.7)}{acu('arena2',-200,1450,620,-15,.8)}
<div class="abs" style="left:140px;top:330px;width:3px;height:1200px;background:{C['oro']}"></div>
<p class="abs kicker" style="left:190px;top:560px;letter-spacing:6px;font-size:30px">NUEVO EN INSTAGRAM</p>
<h1 class="abs" style="left:186px;top:680px;width:880px;font-size:100px;line-height:1.1">Nadie se regula<br><em>solo</em></h1>
<p class="abs" style="left:190px;top:990px;width:700px;font-size:44px;line-height:1.3;font-weight:500">Cómo prestarle tu calma a un adolescente</p>
<p class="abs" style="left:190px;top:1380px;font-size:40px;font-weight:600;letter-spacing:1px">@lorepsi.uy</p>
''',W,H)
h2=page(C['arena'],f'''
<div class="abs" style="left:0;top:0;width:1080px;height:820px;background:{C['verde']}"></div>
{acu('menta1',560,80,600,0,.7)}
<div class="abs" style="left:0;top:820px;width:1080px;height:3px;background:{C['oro']}"></div>
<div class="abs" style="left:430px;top:700px;width:220px;height:220px;border-radius:110px;background:{C['crema']}"></div>
<img class="abs" src="file://{A}/logo_color2.png" style="left:440px;top:710px;width:200px">
<p class="abs kicker" style="left:140px;top:1040px;width:800px;text-align:center;letter-spacing:6px;font-size:30px">NUEVO EN INSTAGRAM</p>
<h1 class="abs" style="left:60px;top:1150px;width:960px;text-align:center;font-size:96px;line-height:1.08">Ver al adolescente<br><em>como es</em></h1>
<p class="abs" style="left:140px;top:1480px;width:800px;text-align:center;font-size:40px;font-weight:600">@lorepsi.uy</p>
''',W,H)
render(h1,'/home/claude/render/out/nadie-se-regula-solo/historia.jpg',W,H)
render(h2,'/home/claude/render/out/ver-al-adolescente/historia.jpg',W,H)
from PIL import Image
a=Image.open('/home/claude/render/out/nadie-se-regula-solo/historia.jpg').resize((540,960)); b=Image.open('/home/claude/render/out/ver-al-adolescente/historia.jpg').resize((540,960))
c=Image.new('RGB',(1100,960),'white'); c.paste(a,(0,0)); c.paste(b,(560,0)); c.save('/tmp/hist.jpg')
