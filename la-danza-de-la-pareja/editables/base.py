# Base de render para placas de @lorepsi.uy (HTML/CSS -> PDF con WeasyPrint -> JPG)
import os, weasyprint, pypdfium2 as pdfium
A='/home/claude/render/assets'
C=dict(menta='#D8EAE3',verde='#BFDBD1',lavanda='#CBCBFD',arena='#E7DAD1',crema='#F2EFED',carbon='#2C2C2C',violeta='#584E8C',oro='#B8964F')
CSS="""
@page{size:%(w)dpx %(h)dpx;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{width:%(w)dpx;height:%(h)dpx;position:relative;overflow:hidden;font-family:Raleway;color:#2C2C2C;font-weight:400}
.abs{position:absolute}
.lora{font-family:Lora}
em{font-family:Lora;font-style:italic;color:#584E8C;font-weight:500}
.marca{position:absolute;left:140px;top:178px;font-size:22px;letter-spacing:9px;font-weight:600;color:#2C2C2C}
.marca:after{content:'';display:block;width:120px;height:2px;background:#B8964F;margin-top:14px}
.num{position:absolute;right:140px;top:176px;font-size:24px;letter-spacing:3px;font-weight:500;color:#584E8C}
h1{font-family:Lora;font-weight:500;margin:0;line-height:1.08}
h2{font-family:Lora;font-weight:500;margin:0;line-height:1.12;font-size:66px}
p{margin:0}
.body{font-size:38px;line-height:1.42;font-weight:400}
.kicker{font-size:24px;letter-spacing:7px;font-weight:700;color:#584E8C}
.oro{color:#B8964F}
.paso{width:118px;height:118px;border-radius:59px;border:3px solid #B8964F;font-family:Lora;font-size:60px;color:#584E8C;text-align:center;line-height:110px;background:rgba(255,255,255,.35)}
.card{background:rgba(255,255,255,.55);border-radius:28px;padding:36px 44px}
"""
def acu(name,left,top,size,rot=0,op=1):
    return f'<img class="abs" src="file://{A}/acuarela/{name}.png" style="left:{left}px;top:{top}px;width:{size}px;opacity:{op};transform:rotate({rot}deg)">'
def page(bg,inner,w=1080,h=1350):
    return f"<html><head><meta charset='utf-8'><style>{CSS%dict(w=w,h=h)}</style></head><body style='background:{bg}'>{inner}</body></html>"
def render(html,out_jpg,w=1080,h=1350):
    os.makedirs(os.path.dirname(out_jpg),exist_ok=True)
    src=out_jpg.replace('.jpg','.html'); open(src,'w').write(html)
    pdf_path=out_jpg.replace('.jpg','.pdf')
    weasyprint.HTML(string=html,base_url='/').write_pdf(pdf_path)
    pdf=pdfium.PdfDocument(pdf_path); pg=pdf[0]
    img=pg.render(scale=w/pg.get_size()[0]).to_pil().convert('RGB')
    if img.size!=(w,h): img=img.resize((w,h))
    img.save(out_jpg,quality=93); pdf.close(); os.remove(pdf_path)
    return out_jpg
FOT='/home/claude/render/assets/fotos'
def foto(name,left,top,w,h,radius='0',pos='50% 50%',extra=''):
    return (f'<div class="abs" style="left:{left}px;top:{top}px;width:{w}px;height:{h}px;border-radius:{radius};'
            f'background-image:url(file://{FOT}/g_{name}.jpg);background-size:cover;background-position:{pos};{extra}"></div>')
