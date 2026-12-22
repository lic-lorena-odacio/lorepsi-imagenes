import sys; sys.path.insert(0,'/home/claude/render/src')
from base import *
W,H=1080,1920
h=page(C['crema'],f'''
<div class="abs" style="left:0;top:0;width:1080px;height:700px;background:{C['lavanda']}"></div>
{foto('playa-mano',140,170,800,440,'30px','50% 35%','border:3px solid '+C['crema'])}
<div class="abs" style="left:0;top:700px;width:1080px;height:3px;background:{C['oro']}"></div>
<div class="abs" style="left:450px;top:612px;width:180px;height:180px;border-radius:90px;background:{C['crema']};border:2px solid {C['oro']}"></div>
<img class="abs" src="file://{A}/logo_color2.png" style="left:477px;top:633px;width:126px">
{acu('menta1',-200,1480,620,0,.6)}
<p class="abs kicker" style="left:120px;top:900px;width:840px;text-align:center;letter-spacing:6px;font-size:30px">NUEVO EN INSTAGRAM</p>
<h1 class="abs" style="left:60px;top:980px;width:960px;text-align:center;font-size:104px;line-height:1.08">Lo que el apego<br><em>no es</em></h1>
<p class="abs" style="left:150px;top:1250px;width:780px;text-align:center;font-size:42px;line-height:1.3;font-weight:500">Seis ideas que simplifican<br>una teoría rica</p>
<div class="abs" style="left:375px;top:1450px;width:330px;height:84px;border-radius:42px;background:{C['menta']}"></div>
<p class="abs" style="left:375px;top:1468px;width:330px;text-align:center;font-size:40px;font-weight:600">@lorepsi.uy</p>
''',W,H)
render(h,'/home/claude/render/out/lo-que-el-apego-no-es/historia.jpg',W,H)
