import sys; sys.path.insert(0,'/home/claude/render/src')
from base import *
W,H=1080,1920
h5=page(C['verde'],f'''
{acu('lavanda0',560,-120,620,0,.55)}{acu('menta2',-180,1450,620,0,.6)}
<div class="abs" style="left:120px;top:330px;width:3px;height:1180px;background:{C['oro']}"></div>
<img class="abs" src="file://{A}/logo_bn1_t.png" style="left:170px;top:360px;width:150px">
<p class="abs kicker" style="left:170px;top:640px;letter-spacing:6px;font-size:30px">NUEVO EN INSTAGRAM</p>
<h1 class="abs" style="left:166px;top:740px;width:820px;font-size:96px;line-height:1.1">Cuando el trauma no fue un hecho,<br><em>sino un clima</em></h1>
<p class="abs" style="left:170px;top:1210px;width:760px;font-size:42px;line-height:1.3;font-weight:500">Qué es el trauma complejo</p>
<div class="abs" style="left:170px;top:1370px;width:330px;height:84px;border-radius:42px;background:{C['lavanda']}"></div>
<p class="abs" style="left:170px;top:1388px;width:330px;text-align:center;font-size:40px;font-weight:600">@lorepsi.uy</p>
''',W,H)
tape=lambda l,t,r:f'<div class="abs" style="left:{l}px;top:{t}px;width:200px;height:56px;background:rgba(203,203,253,.75);transform:rotate({r}deg)"></div>'
h6=page(C['arena'],f'''
{acu('verde0',-160,-120,640,0,.7)}{acu('lavanda2',560,1400,620,15,.6)}
<div class="abs" style="left:110px;top:430px;width:860px;height:1050px;background:#FBFAF8;border-radius:6px;box-shadow:0 18px 40px rgba(44,44,44,.15);transform:rotate(-1.5deg)"></div>
{tape(150,400,-8)}{tape(730,400,7)}
<div class="abs" style="left:180px;top:530px;width:720px;transform:rotate(-1.5deg)">
<p class="kicker" style="letter-spacing:6px;font-size:30px">NUEVO EN INSTAGRAM</p>
<h1 style="font-size:104px;line-height:1.08;margin-top:50px">Los <em>deberías</em><br>que tragamos<br>enteros</h1>
<p style="font-size:42px;line-height:1.3;font-weight:500;margin-top:50px">Mandatos que se heredan, y cómo masticarlos</p>
<div style="width:120px;height:2px;background:{C['oro']};margin-top:60px"></div>
<p style="font-size:40px;font-weight:600;margin-top:40px">@lorepsi.uy</p></div>
''',W,H)
render(h5,'/home/claude/render/out/trauma-complejo/historia.jpg',W,H)
render(h6,'/home/claude/render/out/los-deberias/historia.jpg',W,H)
from PIL import Image
a=Image.open('/home/claude/render/out/trauma-complejo/historia.jpg').resize((450,800)); b=Image.open('/home/claude/render/out/los-deberias/historia.jpg').resize((450,800))
c=Image.new('RGB',(910,800),'white'); c.paste(a,(0,0)); c.paste(b,(460,0)); c.save('/home/claude/render/check/hist3.jpg')
