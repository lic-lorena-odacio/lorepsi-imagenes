# Genera manchas de acuarela delicadas (PNG con transparencia)
import numpy as np, sys
from PIL import Image, ImageFilter
def mancha(path, color, w=900, h=900, seed=1, alpha=0.55):
    rng=np.random.default_rng(seed)
    yy,xx=np.mgrid[0:h,0:w]
    field=np.zeros((h,w))
    for _ in range(12):
        cx,cy=rng.uniform(0.2,0.8)*w,rng.uniform(0.2,0.8)*h
        rx,ry=rng.uniform(0.08,0.22)*w,rng.uniform(0.08,0.22)*h
        field+=np.exp(-(((xx-cx)/rx)**2+((yy-cy)/ry)**2))
    # ruido de papel
    noise=rng.normal(0,1,(h//40,w//40))
    n=np.array(Image.fromarray(((noise-noise.min())/np.ptp(noise)*255).astype('uint8')).resize((w,h),Image.BICUBIC).filter(ImageFilter.GaussianBlur(10)))/255.
    field=field/field.max()*0.85+n*0.35
    mask=np.clip((field-0.42)*7,0,1)
    # borde más intenso (efecto acuarela)
    m_img=Image.fromarray((mask*255).astype('uint8'))
    blur=np.array(m_img.filter(ImageFilter.GaussianBlur(14)))/255.
    edge=np.clip(mask-blur,0,1)*1.6
    fine=np.array(Image.fromarray((rng.normal(128,40,(h//3,w//3))).clip(0,255).astype('uint8')).resize((w,h),Image.BICUBIC))/255.-0.5
    a=np.clip(mask*0.5+edge+fine*0.25*mask,0,1)*alpha
    a=np.array(Image.fromarray((a*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2)))
    r,g,b=[int(color[i:i+2],16) for i in (1,3,5)]
    out=np.zeros((h,w,4),dtype='uint8'); out[...,0]=r; out[...,1]=g; out[...,2]=b; out[...,3]=a
    Image.fromarray(out,'RGBA').save(path)
if __name__=='__main__':
    import os; d=sys.argv[1]; os.makedirs(d,exist_ok=True)
    cols={'menta':'#9FCDBB','verde':'#8FC0AE','lavanda':'#A9A9F5','arena':'#D6BFAE','violeta':'#8C84C4'}
    for k,c in cols.items():
        for s in range(3): mancha(f'{d}/{k}{s}.png',c,seed=s*13+len(k))
    print('ok')
