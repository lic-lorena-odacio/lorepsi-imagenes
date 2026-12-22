import sys; sys.path.insert(0,'/home/claude/render/src')
from base import *
W,H=1080,1920
h=page(C['verde'],f'''
{acu('lavanda2',-180,-140,600,0,.5)}
{foto('amasar',420,260,560,640,'280px 280px 30px 30px','50% 15%','border:3px solid '+C['oro'])}
<div class="abs" style="left:100px;top:300px;width:200px;height:200px;border-radius:100px;background:{C['crema']}"></div>
<img class="abs" src="file://{A}/logo_color2.png" style="left:125px;top:322px;width:150px">
{acu('arena2',620,1520,520,0,.6)}
<div class="abs" style="left:100px;top:1080px;width:6px;height:330px;background:{C['oro']}"></div>
<p class="abs kicker" style="left:140px;top:1080px;letter-spacing:6px;font-size:30px">NUEVO EN INSTAGRAM</p>
<h1 class="abs" style="left:136px;top:1150px;width:860px;font-size:112px;line-height:1.05">Criar se<br><em>aprende</em></h1>
<p class="abs" style="left:140px;top:1440px;width:800px;font-size:42px;line-height:1.3;font-weight:500">No hay un instinto: hay historias, oportunidades y sostén</p>
<div class="abs" style="left:140px;top:1640px;width:330px;height:84px;border-radius:42px;background:{C['crema']}"></div>
<p class="abs" style="left:140px;top:1658px;width:330px;text-align:center;font-size:40px;font-weight:600">@lorepsi.uy</p>
''',W,H)
render(h,'/home/claude/render/out/criar-se-aprende/historia.jpg',W,H)
