from kit import *
OUT='/home/claude/render/out/la-danza-de-la-pareja'; N=9
S={}
S[1]=(C['arena'],f'''{acu('lavanda0',-160,-120,600,0,.5)}
{foto('tazas',140,190,800,600,'24px','50% 55%','border:3px solid '+C['crema'])}
{K(820,'APEGO EN LA PAREJA')}
<h1 class="abs" style="left:140px;top:860px;width:860px;font-size:80px">Discutimos<br><em>siempre igual</em></h1>
<p class="abs" style="left:142px;top:1050px;width:800px;font-size:30px;line-height:1.35">Cuando el problema es la danza, no la pareja.</p>
<p class="abs" style="left:142px;top:1130px;font-size:22px;letter-spacing:3px;color:{GL}">Sue Johnson (2008)</p>
{desliza(720,1126)}''')
S[2]=(C['crema'],f'''{hdr(2,N)}{acu('menta1',690,960,470,0,.55)}
{T(290,'El apego <em>no termina</em> en la infancia',58)}
{P(450,'Cindy Hazan y Phillip Shaver (1987) mostraron que el amor adulto también es un vínculo de apego.',35)}
{card(700,f'<p style="font-size:34px;line-height:1.42">En la pareja buscamos lo mismo que buscábamos de chicos: <b>cercanía</b>, un <b>refugio</b> cuando algo asusta y una <b>base segura</b> desde donde salir al mundo.</p>',C['menta'])}''')
S[3]=(C['lavanda'],f'''<div class="abs" style="left:60px;top:60px;width:960px;height:1230px;background:{C['crema']};border-radius:34px"></div>{hdr(3,N)}
{K(300,'LA PREGUNTA DE FONDO')}
{P(360,'Detrás de muchas discusiones por la loza, el celular o la familia política, Sue Johnson encuentra otra pregunta:',33)}
<p class="abs lora" style="left:140px;top:620px;width:800px;font-size:64px;font-style:italic;color:{C['violeta']};line-height:1.2">¿Estás ahí para mí?</p>
{P(820,'¿Te importo? ¿Vas a responder si te necesito?',36,extra='font-family:Lora;font-style:italic')}''')
def danza(i,bg,n,nom,d,ej,acc):
    return (bg,f'''{hdr(i,N)}{acc}
<p class="abs kicker" style="left:140px;top:290px">DANZA {n} DE 3</p>
{T(340,f'<em>{nom}</em>',68)}
{P(470,d,35)}
{card(800,f'<p class="lora" style="font-size:33px;font-style:italic;line-height:1.36">{ej}</p>','#F2EFED' if bg!=C['crema'] else C['menta'])}''')
S[4]=danza(4,C['menta'],1,'Encontrar al malo','Los dos se acusan. Cada uno ve al otro como el problema, y la discusión se vuelve una pelea por quién tiene razón.','«Si tú no hubieras…» «¡Pero tú empezaste!»',acu('arena1',700,1000,420,0,.5))
def ciclo():
    return f'''<div class="abs" style="left:140px;top:480px;width:360px;height:150px;border-radius:75px;background:{C["menta"]};text-align:center;padding-top:28px"><p class="lora" style="font-size:38px;font-style:italic;color:{C["violeta"]}">reclama</p><p style="font-size:24px">critica, persigue</p></div>
<div class="abs" style="left:580px;top:480px;width:360px;height:150px;border-radius:75px;background:{C['lavanda']};text-align:center;padding-top:28px"><p class="lora" style="font-size:38px;font-style:italic;color:{C['violeta']}">se retira</p><p style="font-size:24px">calla, se defiende</p></div>
<svg class="abs" style="left:140px;top:430px" width="800" height="260"><path d="M340 40 Q400 0 460 40" fill="none" stroke="{C['oro']}" stroke-width="3"/><path d="M460 220 Q400 260 340 220" fill="none" stroke="{C['oro']}" stroke-width="3"/><path d="M450 30 l12 12 l-16 4" fill="none" stroke="{C['oro']}" stroke-width="3"/><path d="M350 230 l-12 -12 l16 -4" fill="none" stroke="{C['oro']}" stroke-width="3"/></svg>'''
S[5]=(C['crema'],f'''{hdr(5,N)}
<p class="abs kicker" style="left:140px;top:290px">DANZA 2 DE 3</p>
{T(330,'<em>La polka de la protesta</em>',60)}
{ciclo()}
{P(720,'Uno protesta por la distancia. El otro se aleja para que la pelea no crezca.',34)}
{card(900,'<p style="font-size:31px;line-height:1.42">Cuanto más uno persigue, más el otro se retira, y cuanto más se retira, más el primero persigue.</p>',C['menta'])}''')
S[6]=danza(6,C['arena'],3,'Congelarse y huir','Los dos se retiran. Hay silencio y distancia. Parece calma, pero suele ser desesperanza.','Cada uno con su pantalla, en la misma habitación.',acu('menta2',-150,960,460,0,.5))
S[7]=(C['menta'],f'''{foto('tazas',0,0,1080,560,'0','50% 55%')}
<div class="abs" style="left:0;top:560px;width:1080px;height:3px;background:{C['oro']}"></div>
<div class="abs" style="left:0;top:0;width:1080px;height:290px;background:linear-gradient(rgba(44,44,44,.4),rgba(44,44,44,0))"></div>
{hdr(7,N,'#F2EFED')}
{T(620,'El enemigo <em>es la danza</em>',62)}
{P(750,'Nombrar el ciclo juntos permite salir de la culpa: no eres tú ni soy yo, es lo que nos pasa cuando nos asustamos de perdernos.',32)}
{P(1010,'Esto no vale cuando hay violencia: ahí no hay una danza de dos, hay control.',26,extra=f'color:{GL}')}''')
S[8]=(C['crema'],f'''{hdr(8,N)}{acu('lavanda2',690,960,460,0,.45)}
{T(280,'Para salir <em>del ciclo</em>',62)}
{row(1,'Darse cuenta','Notar cuándo empieza la danza, no solo de qué se discute.',390,C['menta'],ds=28)}
{row(2,'Bajar a lo que hay debajo','Del enojo de arriba al miedo o la soledad de abajo.',600,C['arena'],ds=28)}
{row(3,'Pedir en lugar de reclamar','«Te extraño» en lugar de «Nunca estás».',810,C['menta'],ds=28)}''')
S[9]=cierre(N,C['menta'],'Volver<br><em>a encontrarnos.</em>')
run(S,OUT)
