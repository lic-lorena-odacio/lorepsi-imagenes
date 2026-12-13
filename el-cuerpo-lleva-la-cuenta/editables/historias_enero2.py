import sys; sys.path.insert(0,'/home/claude/render/src')
from base import *
W,H=1080,1920
h3=page(C['arena'],f'''
<div class="abs" style="left:0;top:0;width:250px;height:1920px;background:{C['lavanda']}"></div>
<div class="abs" style="left:250px;top:0;width:3px;height:1920px;background:{C['oro']}"></div>
{acu('menta1',620,-100,560,10,.7)}{acu('verde2',560,1420,600,-10,.7)}
<img class="abs" src="file://{A}/logo_bn1_t.png" style="left:330px;top:400px;width:170px">
<p class="abs kicker" style="left:330px;top:680px;letter-spacing:6px;font-size:30px">NUEVO EN INSTAGRAM</p>
<h1 class="abs" style="left:326px;top:790px;width:700px;font-size:100px;line-height:1.1">Cuidar al niño<br><em>que fuiste</em></h1>
<p class="abs" style="left:330px;top:1080px;width:640px;font-size:42px;line-height:1.3;font-weight:500">Lo que la infancia dejó sin abrazar</p>
<p class="abs" style="left:330px;top:1400px;font-size:40px;font-weight:600">@lorepsi.uy</p>
''',W,H)
h4=page(C['crema'],f'''
<div class="abs" style="left:0;top:0;width:1080px;height:760px;background:{C['menta']}"></div>
{acu('verde1',-160,-100,620,0,.7)}
<div class="abs" style="left:0;top:760px;width:1080px;height:3px;background:{C['oro']}"></div>
<div class="abs" style="left:430px;top:650px;width:220px;height:220px;border-radius:110px;background:{C['crema']}"></div>
<img class="abs" src="file://{A}/logo_color2.png" style="left:440px;top:660px;width:200px">
{acu('arena2',600,1500,560,0,.8)}
<p class="abs kicker" style="left:140px;top:990px;width:800px;text-align:center;letter-spacing:6px;font-size:30px">NUEVO EN INSTAGRAM</p>
<h1 class="abs" style="left:60px;top:1100px;width:960px;text-align:center;font-size:100px;line-height:1.08">El cuerpo lleva<br>la <em>cuenta</em></h1>
<p class="abs" style="left:140px;top:1360px;width:800px;text-align:center;font-size:42px;font-weight:500">Lo que se recuerda sin palabras</p>
<p class="abs" style="left:140px;top:1500px;width:800px;text-align:center;font-size:40px;font-weight:600">@lorepsi.uy</p>
''',W,H)
render(h3,'/home/claude/render/out/cuidar-al-nino-interior/historia.jpg',W,H)
render(h4,'/home/claude/render/out/el-cuerpo-lleva-la-cuenta/historia.jpg',W,H)
from PIL import Image
a=Image.open('/home/claude/render/out/cuidar-al-nino-interior/historia.jpg').resize((450,800)); b=Image.open('/home/claude/render/out/el-cuerpo-lleva-la-cuenta/historia.jpg').resize((450,800))
c=Image.new('RGB',(910,800),'white'); c.paste(a,(0,0)); c.paste(b,(460,0)); c.save('/tmp/hist2.jpg')
