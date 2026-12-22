from kit import *
W,H=1080,1920
R='/home/claude/render/out/'
def circ(bg,foto_n,pos,k,t1,t2,sub,ac1,ac2):
    return page(bg,f'''{acu(ac1,-180,-140,620,0,.5)}{acu(ac2,600,1480,600,0,.6)}
<div class="abs" style="left:220px;top:200px;width:640px;height:640px;border-radius:320px;border:3px solid {C['oro']}"></div>
{foto(foto_n,240,220,600,600,'300px',pos)}
<div class="abs" style="left:465px;top:760px;width:150px;height:150px;border-radius:75px;background:{C['crema']};border:2px solid {C['oro']}"></div>
<img class="abs" src="file://{A}/logo_color2.png" style="left:487px;top:779px;width:106px">
<p class="abs kicker" style="left:120px;top:1000px;width:840px;text-align:center;letter-spacing:6px;font-size:30px">{k}</p>
<h1 class="abs" style="left:60px;top:1070px;width:960px;text-align:center;font-size:100px;line-height:1.06">{t1}<br><em>{t2}</em></h1>
<p class="abs" style="left:150px;top:1340px;width:780px;text-align:center;font-size:40px;line-height:1.3;font-weight:500">{sub}</p>
<div class="abs" style="left:375px;top:1550px;width:330px;height:84px;border-radius:42px;background:{C['crema']}"></div>
<p class="abs" style="left:375px;top:1568px;width:330px;text-align:center;font-size:40px;font-weight:600">@lorepsi.uy</p>''',W,H)
def horizonte(bg,foto_n,pos,k,t1,t2,sub,panel):
    return page(bg,f'''{foto(foto_n,0,0,1080,880,'0',pos)}
<div class="abs" style="left:0;top:880px;width:1080px;height:4px;background:{C['oro']}"></div>
<div class="abs" style="left:440px;top:810px;width:200px;height:150px;border-radius:24px;background:{C['crema']};border:2px solid {C['oro']}"></div>
<img class="abs" src="file://{A}/logo_color2.png" style="left:487px;top:818px;width:106px">
<div class="abs" style="left:0;top:1680px;width:1080px;height:240px;background:{panel}"></div>
<p class="abs kicker" style="left:120px;top:1030px;width:840px;text-align:center;letter-spacing:6px;font-size:30px">{k}</p>
<h1 class="abs" style="left:60px;top:1100px;width:960px;text-align:center;font-size:98px;line-height:1.06">{t1}<br><em>{t2}</em></h1>
<p class="abs" style="left:150px;top:1370px;width:780px;text-align:center;font-size:40px;line-height:1.3;font-weight:500">{sub}</p>
<p class="abs" style="left:0;top:1560px;width:1080px;text-align:center;font-size:42px;font-weight:600">@lorepsi.uy</p>''',W,H)
def editorial(bg,foto_n,pos,k,t1,t2,sub,panel):
    return page(bg,f'''<div class="abs" style="left:0;top:0;width:140px;height:1920px;background:{panel}"></div>
<div class="abs" style="left:138px;top:0;width:4px;height:1920px;background:{C['oro']}"></div>
{foto(foto_n,220,220,760,820,'24px',pos)}
<img class="abs" src="file://{A}/logo_color2.png" style="left:220px;top:1110px;width:120px">
<p class="abs kicker" style="left:220px;top:1280px;width:760px;letter-spacing:6px;font-size:30px">{k}</p>
<h1 class="abs" style="left:220px;top:1340px;width:780px;font-size:96px;line-height:1.06">{t1}<br><em>{t2}</em></h1>
<p class="abs" style="left:220px;top:1580px;width:740px;font-size:38px;line-height:1.3;font-weight:500">{sub}</p>
<p class="abs" style="left:220px;top:1740px;font-size:40px;font-weight:600">@lorepsi.uy</p>''',W,H)
K0='NUEVO EN INSTAGRAM'
L=[('camuflaje-autista',horizonte(C['crema'],'sabana-silueta','50% 35%','2 DE ABRIL · '+K0,'Cuando encajar','agota','El camuflaje social en personas autistas',C['menta'])),
('tres-zonas-darse-cuenta',circ(C['arena'],'mano-persiana','40% 50%',K0,'Las tres zonas','del darse cuenta','Un ejercicio de la Gestalt para guardar','menta1','lavanda2')),
('fenomeno-impostora',editorial(C['menta'],'mesa-pensando','40% 40%',K0,'«Me van a','descubrir»','El fenómeno de la impostora',C['arena'])),
('atomo-social',horizonte(C['arena'],'hilo-rojo','30% 50%',K0,'Tu átomo','social','Un mapa de los vínculos que te sostienen',C['lavanda'])),
('rumiar-no-es-resolver',circ(C['menta'],'escalera-espiral','50% 50%',K0,'Rumiar','no es resolver','Del por qué al cómo','arena1','lavanda0')),
('cuidar-a-quien-te-cuido',editorial(C['crema'],'manos-mayores','50% 55%',K0,'Cuidar a quien','te cuidó','La sobrecarga de quien cuida',C['verde'])),
('el-enojo-tambien-cuida',horizonte(C['menta'],'tormenta-mar','50% 40%',K0,'El enojo','también cuida','Escucharlo como una señal',C['arena'])),
('burnout-desgaste',editorial(C['arena'],'vela-derretida','50% 40%','28 DE ABRIL · '+K0,'Burnout no es','solo cansancio','Lo que dice la OMS y lo que pesa en el trabajo',C['lavanda']))]
only=sys.argv[1:]
for d,h in L:
    if only and d not in only: continue
    print(render(h,R+d+'/historia.jpg',W,H))
