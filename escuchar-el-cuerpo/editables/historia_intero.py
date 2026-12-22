import sys; sys.path.insert(0,'/home/claude/render/src')
from base import *
W,H=1080,1920
h=page(C['menta'],f'''
{acu('lavanda2',-180,-140,620,0,.5)}{acu('arena1',600,1480,600,0,.6)}
<div class="abs" style="left:220px;top:200px;width:640px;height:640px;border-radius:320px;border:3px solid {C['oro']}"></div>
{foto('manos-pecho',240,220,600,600,'300px','50% 30%')}
<div class="abs" style="left:465px;top:760px;width:150px;height:150px;border-radius:75px;background:{C['crema']};border:2px solid {C['oro']}"></div>
<img class="abs" src="file://{A}/logo_color2.png" style="left:487px;top:779px;width:106px">
<p class="abs kicker" style="left:120px;top:1000px;width:840px;text-align:center;letter-spacing:6px;font-size:30px">NUEVO EN INSTAGRAM</p>
<h1 class="abs" style="left:60px;top:1070px;width:960px;text-align:center;font-size:108px;line-height:1.06">Escuchar<br><em>el cuerpo</em></h1>
<p class="abs" style="left:150px;top:1340px;width:780px;text-align:center;font-size:42px;line-height:1.3;font-weight:500">Cuando el trauma temprano nos desconecta de lo que sentimos</p>
<div class="abs" style="left:375px;top:1540px;width:330px;height:84px;border-radius:42px;background:{C['crema']}"></div>
<p class="abs" style="left:375px;top:1558px;width:330px;text-align:center;font-size:40px;font-weight:600">@lorepsi.uy</p>
''',W,H)
render(h,'/home/claude/render/out/escuchar-el-cuerpo/historia.jpg',W,H)
