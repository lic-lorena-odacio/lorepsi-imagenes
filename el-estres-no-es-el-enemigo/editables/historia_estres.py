import sys; sys.path.insert(0,'/home/claude/render/src')
from base import *
W,H=1080,1920
h=page(C['arena'],f'''
<div class="abs" style="left:780px;top:0;width:300px;height:1920px;background:{C['verde']}"></div>
<div class="abs" style="left:778px;top:0;width:4px;height:1920px;background:{C['oro']}"></div>
{foto('trepar',0,0,778,760,'0','40% 40%')}
<div class="abs" style="left:0;top:760px;width:778px;height:3px;background:{C['oro']}"></div>
<div class="abs" style="left:840px;top:330px;width:180px;height:180px;border-radius:90px;background:{C['crema']};border:2px solid {C['oro']}"></div>
<img class="abs" src="file://{A}/logo_color2.png" style="left:867px;top:351px;width:126px">
{acu('lavanda1',300,1520,560,0,.5)}
<p class="abs kicker" style="left:80px;top:850px;letter-spacing:6px;font-size:30px">NUEVO EN INSTAGRAM</p>
<h1 class="abs" style="left:76px;top:930px;width:690px;font-size:88px;line-height:1.08">El estrés<br>no es <em>el enemigo</em></h1>
<p class="abs" style="left:80px;top:1180px;width:640px;font-size:40px;line-height:1.3;font-weight:500">Lo que importa es volver a la calma</p>
<div class="abs" style="left:80px;top:1420px;width:330px;height:84px;border-radius:42px;background:{C['crema']}"></div>
<p class="abs" style="left:80px;top:1438px;width:330px;text-align:center;font-size:40px;font-weight:600">@lorepsi.uy</p>
''',W,H)
render(h,'/home/claude/render/out/el-estres-no-es-el-enemigo/historia.jpg',W,H)
