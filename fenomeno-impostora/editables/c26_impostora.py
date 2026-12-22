from kit import *
OUT='/home/claude/render/out/fenomeno-impostora'; N=10
S={}
S[1]=(C['arena'],f'''{foto('mesa-pensando',540,0,540,1350,'0','40% 50%')}
<div class="abs" style="left:536px;top:0;width:4px;height:1350px;background:{C['oro']}"></div>
{acu('menta0',-160,-120,560,0,.5)}
{K(560,'EL FENÓMENO DE LA IMPOSTORA',w=380)}
<h1 class="abs" style="left:140px;top:650px;width:380px;font-size:76px">«Me van a <em>descubrir</em>»</h1>
<p class="abs" style="left:142px;top:1060px;width:380px;font-size:22px;letter-spacing:3px;color:{GL}">Clance e Imes (1978)</p>
{desliza(140,1130)}''')
S[2]=(C['crema'],f'''{hdr(2,N)}{acu('lavanda1',690,960,470,0,.45)}
{T(290,'¿Te suena?',64)}
{quotes(['Tuve suerte.','Me sobrevaloran.','En cualquier momento se dan cuenta de que no sé.'],430,C['arena'],gap=165,fs=36)}''')
S[3]=(C['menta'],f'''{hdr(3,N)}
{K(290,'DE DÓNDE VIENE')}
{T(340,'150 mujeres <em>con logros</em>',62)}
{P(470,'En 1978, las psicólogas Pauline Clance y Suzanne Imes describieron esta experiencia en mujeres con títulos, reconocimientos y cargos importantes.',34)}
{card(800,f'<p style="font-size:33px;line-height:1.42">Aun así, no se sentían capaces. Lo llamaron <b>fenómeno del impostor</b>.</p>',C['crema'])}''')
S[4]=(C['crema'],f'''{hdr(4,N)}{acu('menta2',-160,980,440,0,.45)}
{T(290,'Tres <em>rasgos</em>',64)}
{row(1,'Creer','Que los demás tienen una idea inflada de mis capacidades.',430,C['arena'])}
{row(2,'Temer','Que en algún momento se descubra que no soy capaz.',650,C['menta'])}
{row(3,'Atribuir','Los logros a la suerte o al esfuerzo de más, nunca a la capacidad.',870,C['arena'])}''')
def flecha(x,y): return f'<p class="abs" style="left:{x}px;top:{y}px;font-size:40px;color:{C["oro"]}">↓</p>'
pasos=['Una tarea nueva','Ansiedad','Prepararse de más, o postergar','Sale bien','«Fue suerte» o «me esforcé de más»']
cyc=''.join(f'<div class="abs" style="left:200px;top:{400+k*138}px;width:680px;height:92px;border-radius:46px;background:{[C["crema"],C["menta"]][k%2]};text-align:center"><p style="font-size:31px;line-height:92px;font-weight:600">{t}</p></div>'+(flecha(528,488+k*138) if k<4 else '') for k,t in enumerate(pasos))
S[5]=(C['arena'],f'''{hdr(5,N)}{T(280,'El <em>ciclo</em>',60)}{cyc}
{P(1100,'El logro no queda registrado adentro, y la próxima vez el miedo vuelve.',28,extra='text-align:center')}''')
S[6]=(C['crema'],f'''{hdr(6,N)}
{T(290,'<em>No es</em> un diagnóstico',62)}
{P(410,'No figura en el DSM ni en la CIE. Una revisión de 62 estudios encontró que la frecuencia iba del 9 % al 82 %, según cómo se midiera (Bravata y colegas, 2020).',32)}
{hbars([('Menor frecuencia',9,C['verde']),('Mayor frecuencia',82,C['lavanda'])],690,100,' %')}
{P(1060,'Lo viven mujeres y varones.',30,extra=f'color:{GL}')}''')
S[7]=(C['menta'],f'''{foto('mesa-pensando',0,0,1080,560,'0','40% 55%')}
<div class="abs" style="left:0;top:560px;width:1080px;height:3px;background:{C['oro']}"></div>
<div class="abs" style="left:0;top:0;width:1080px;height:290px;background:linear-gradient(rgba(44,44,44,.45),rgba(44,44,44,0))"></div>
{hdr(7,N,'#F2EFED')}
{K(620,'UNA MIRADA FEMINISTA')}
{T(670,'La duda también <em>viene de afuera</em>',56)}
{P(830,'Cuando alguien es minoría en un lugar, o le cuestionan la capacidad por su género, su origen o su clase, la duda puede instalarse y sentirse propia. En la revisión, la frecuencia fue más alta en grupos étnicos minoritarios.',29)}''')
S[8]=(C['crema'],f'''{hdr(8,N)}{acu('arena2',690,960,470,0,.55)}
{K(290,'PARA GUARDAR')}
{T(340,'Preguntas para <em>pensarlo</em>',60)}
{quotes(['¿Qué evidencia tengo de mi capacidad?','¿A quién le atribuyo mis logros?','¿Qué me diría alguien que me conoce bien?','¿De quién es esta voz que duda?'],480,C['menta'],gap=150,fs=33)}''')
S[9]=(C['arena'],f'''{hdr(9,N)}
<div class="abs" style="left:140px;top:280px;width:800px;height:170px;border-radius:85px;background:{C['crema']}"></div>
<h2 class="abs" style="left:200px;top:322px;width:700px;font-size:64px">Nombrarlo <em>ayuda</em></h2>
{P(540,'Hablarlo con otras personas suele mostrar que es mucho más común de lo que parece, y que quien lo vive no está fingiendo nada.',35)}
{card(820,f'<p style="font-size:32px;line-height:1.42">Reconocer un logro como propio no es soberbia: es registrar lo que hiciste.</p>',C['crema'])}''')
S[10]=cierre(N,C['crema'],'Habitar<br><em>mis logros.</em>')
run(S,OUT)
