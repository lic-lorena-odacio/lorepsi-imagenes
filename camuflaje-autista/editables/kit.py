import sys; sys.path.insert(0,'/home/claude/render/src')
from base import *
GL='#4A4757'
def hdr(i,N,col=None):
    s=f'color:{col}' if col else ''
    return f'<div class="marca" style="{s}">C R I S Á L I D A</div><div class="num" style="{s}">{i}/{N}</div>'
def T(top,html,size=60,w=800,left=140,extra=''):
    return f'<h2 class="abs" style="left:{left}px;top:{top}px;width:{w}px;font-size:{size}px;{extra}">{html}</h2>'
def P(top,html,size=33,w=800,left=140,extra=''):
    return f'<p class="abs" style="left:{left}px;top:{top}px;width:{w}px;font-size:{size}px;line-height:1.4;{extra}">{html}</p>'
def K(top,txt,left=140,col=None,w=800):
    c=f'color:{col};' if col else ''
    return f'<p class="abs kicker" style="left:{left}px;top:{top}px;width:{w}px;{c}">{txt}</p>'
def card(top,html,bg='#F2EFED',left=140,w=800,pad='36px 44px',border=True,extra=''):
    b=f'border-left:4px solid {C["oro"]};' if border else ''
    return f'<div class="abs" style="left:{left}px;top:{top}px;width:{w}px;background:{bg};border-radius:28px;padding:{pad};{b}{extra}">{html}</div>'
def row(n,t,d,top,bg,left=140,w=800,ts=36,ds=28):
    return f'''<div class="abs" style="left:{left}px;top:{top}px;width:{w}px;background:{bg};border-radius:26px;padding:26px 36px 26px 128px">
<div class="paso" style="position:absolute;left:22px;top:22px;width:84px;height:84px;line-height:78px;font-size:42px">{n}</div>
<p class="lora" style="font-size:{ts}px;font-style:italic;color:{C['violeta']}">{t}</p>
<p style="font-size:{ds}px;line-height:1.34;margin-top:6px">{d}</p></div>'''
def chips(items,top,bg='#F2EFED',left=140,w=820,fs=28):
    ch=''.join(f'<div style="display:inline-block;margin:0 14px 16px 0;padding:0 28px;height:62px;line-height:62px;border-radius:31px;background:{bg};font-size:{fs}px;font-weight:600">{t}</div>' for t in items)
    return f'<div class="abs" style="left:{left}px;top:{top}px;width:{w}px">{ch}</div>'
def quotes(items,top,bg='#F2EFED',left=140,w=800,gap=118,fs=31):
    return ''.join(f'<div class="abs" style="left:{left}px;top:{top+k*gap}px;width:{w}px;background:{bg};border-radius:22px;padding:22px 34px;border-left:4px solid {C["oro"]}"><p class="lora" style="font-size:{fs}px;font-style:italic">«{t}»</p></div>' for k,t in enumerate(items))
def compare(top,lt,li,rt,ri,lbg,rbg,h=560,fs=28):
    def col(x,t,items,bg):
        lis=''.join(f'<p style="font-size:{fs}px;line-height:1.32;margin-top:18px">· {i}</p>' for i in items)
        return f'<div class="abs" style="left:{x}px;top:{top}px;width:390px;height:{h}px;background:{bg};border-radius:28px;padding:34px 32px"><p class="lora" style="font-size:38px;font-style:italic;color:{C["violeta"]}">{t}</p>{lis}</div>'
    return col(140,lt,li,lbg)+col(550,rt,ri,rbg)
def hbars(data,top,mx,unit='',left=140,w=800,bh=90,gap=175,col=None):
    out=''
    for k,(lab,v,c) in enumerate(data):
        ww=int((w-210)*v/mx)
        out+=f'''<p class="abs" style="left:{left}px;top:{top+k*gap}px;font-size:32px;font-weight:600">{lab}</p>
<div class="abs" style="left:{left}px;top:{top+k*gap+48}px;width:{ww}px;height:{bh}px;border-radius:14px;background:{c}"></div>
<p class="abs lora" style="left:{left+ww+18}px;top:{top+k*gap+52}px;font-size:58px;color:{C['violeta']}">{str(v).replace('.',',')}{unit}</p>'''
    return out
def donut(pct,cx,cy,r=170,sw=46,col='#584E8C',bg='#F2EFED',txt=None,fs=78):
    import math
    L=2*math.pi*r; d=L*pct/100
    t=txt or (str(pct).replace('.',',')+'%')
    return f'''<svg class="abs" style="left:{cx-r-sw}px;top:{cy-r-sw}px" width="{2*(r+sw)}" height="{2*(r+sw)}" viewBox="0 0 {2*(r+sw)} {2*(r+sw)}">
<circle cx="{r+sw}" cy="{r+sw}" r="{r}" fill="none" stroke="{bg}" stroke-width="{sw}"/>
<circle cx="{r+sw}" cy="{r+sw}" r="{r}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-dasharray="{d:.1f} {L:.1f}" transform="rotate(-90 {r+sw} {r+sw})" stroke-linecap="round"/></svg>
<p class="abs lora" style="left:{cx-r}px;top:{cy-fs*0.62}px;width:{2*r}px;text-align:center;font-size:{fs}px;color:{col}">{t}</p>'''
def cierre(N,bg,frase,acus=None,top=530,size=110):
    a=acus if acus is not None else acu('lavanda0',-120,-80,560,0,.5)+acu('arena2',650,880,520,20,.6)
    return (bg,f'''<div class="num">{N}/{N}</div>{a}
<div class="abs" style="left:415px;top:205px;width:250px;height:250px;border-radius:125px;background:{C['crema']};border:2px solid {C['oro']}"></div>
<img class="abs" src="file://{A}/logo_color2.png" style="left:455px;top:240px;width:170px">
<h1 class="abs" style="left:110px;top:{top}px;width:860px;text-align:center;font-size:{size}px">{frase}</h1>
<div class="abs" style="left:490px;top:840px;width:100px;height:2px;background:{C['oro']}"></div>
<img class="abs" src="file://{A}/firma_nombre.png" style="left:300px;top:885px;width:480px">
<div class="abs" style="left:510px;top:955px;width:60px;height:1.5px;background:{C['oro']}"></div>
<p class="abs" style="left:140px;top:978px;width:800px;text-align:center;font-family:Raleway;font-size:25px;font-weight:300;letter-spacing:6px;line-height:1.6;color:{GL}">PSICÓLOGA · PSICOTERAPEUTA<br>PSICOTRAUMATÓLOGA</p>''')
DESL=f'<div class="abs" style="font-size:28px;letter-spacing:5px;font-weight:700;color:{C["violeta"]}">DESLIZA →</div>'
def desliza(left,top,col=None):
    c=col or C['violeta']
    return f'<div class="abs" style="left:{left}px;top:{top}px;font-size:28px;letter-spacing:5px;font-weight:700;color:{c}">DESLIZA →</div>'
def run(S,OUT):
    only=[int(x) for x in sys.argv[1:]] or list(S)
    for i in only:
        bg,inner=S[i]; print(render(page(bg,inner),f'{OUT}/{i:02d}.jpg'))
def historia(out,bg,foto_html,kicker,t1,t2,sub,extra=''):
    W,H=1080,1920
    h=page(bg,f'''{extra}{foto_html}
<p class="abs kicker" style="left:120px;top:1000px;width:840px;text-align:center;letter-spacing:6px;font-size:30px">{kicker}</p>
<h1 class="abs" style="left:60px;top:1070px;width:960px;text-align:center;font-size:100px;line-height:1.06">{t1}<br><em>{t2}</em></h1>
<p class="abs" style="left:150px;top:1340px;width:780px;text-align:center;font-size:40px;line-height:1.3;font-weight:500">{sub}</p>
<div class="abs" style="left:375px;top:1550px;width:330px;height:84px;border-radius:42px;background:{C['crema']}"></div>
<p class="abs" style="left:375px;top:1568px;width:330px;text-align:center;font-size:40px;font-weight:600">@lorepsi.uy</p>''',W,H)
    return render(h,out,W,H)
def sheet(d,out):
    import glob
    from PIL import Image,ImageDraw
    fs=sorted(glob.glob(d+'/[0-9]*.jpg')); W,H=324,405
    s=Image.new('RGB',(W*5+60,H*2+30),'white')
    for k,f in enumerate(fs[:10]):
        im=Image.open(f).copy(); dr=ImageDraw.Draw(im)
        for y in (170,1180): dr.line([(0,y),(1080,y)],fill='red',width=4)
        s.paste(im.resize((W,H)),(10+(k%5)*(W+10),10+(k//5)*(H+10)))
    s.save(out,quality=80)
def items(lst,top,bg='#F2EFED',left=140,w=800,gap=118,fs=31):
    return ''.join(f'<div class="abs" style="left:{left}px;top:{top+k*gap}px;width:{w}px;background:{bg};border-radius:22px;padding:22px 34px;border-left:4px solid {C["oro"]}"><p style="font-size:{fs}px;line-height:1.34">{t}</p></div>' for k,t in enumerate(lst))
