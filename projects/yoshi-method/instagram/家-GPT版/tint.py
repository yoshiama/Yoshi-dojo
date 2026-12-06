import sys; sys.path.insert(0,'../pylib')
from PIL import Image, ImageDraw, ImageChops, ImageFilter
import numpy as np
src=Image.open('/tmp/claude-0/-home-user-Yoshi-dojo/128fe9b6-9f4d-5c2f-a13d-0aa80ff565ab/images/39.webp').convert('RGB')
a=np.asarray(src).astype(float)
W,H=src.size
# paper estimate: blurred large
paper=np.asarray(src.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(20))).astype(float)
lum=a.mean(2); plum=paper.mean(2)
dark=np.clip(((plum-lum)/plum-0.06)/0.8,0,1)  # ink amount 0..1
RED=np.array([190,55,38.])
def render(mask_polys, name, gain=1.35):
    m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m)
    for kind,pts in mask_polys:
        if kind=='r': d.rectangle(pts,fill=255)
        elif kind=='p': d.polygon(pts,fill=255)
        elif kind=='xr': d.rectangle(pts,fill=0)
        else: d.polygon(pts,fill=0)
    m=np.asarray(m.filter(ImageFilter.GaussianBlur(2))).astype(float)/255
    grey=paper*(1-dark[...,None]*0.55)+np.array([90,88,85.])*dark[...,None]*0.0
    # grey ink: paper darkened partially
    g=paper - (paper-np.array([95,92,88.]))*dark[...,None]*0.75
    r=paper - (paper-RED)*np.clip(dark[...,None]*gain,0,1)
    out=g*(1-m[...,None])+r*m[...,None]
    Image.fromarray(np.clip(out,0,255).astype('uint8')).save(name)
ground=[('r',(0,925,W,1060))]
blue=[('p',[(90,560),(562,350),(1040,560),(1040,640),(990,640),(562,395),(150,640),(90,640)]),
      ('r',(95,590,240,935)),('r',(895,590,1035,935)),('r',(170,908,960,928)),('xp',[(120,650),(562,400),(1000,650),(905,700),(905,950),(235,950),(235,700)]),('xr',(300,905,540,950)),('xr',(585,905,840,950)),('xp',[(130,615),(255,615),(255,670),(130,650)]),('xp',[(870,615),(995,615),(995,650),(870,670)])]
pill=[('r',(238,615,300,945)),('r',(538,460,588,945)),('r',(838,615,900,945)),('r',(240,615,900,665))]
door=[('r',(335,690,518,942)),('r',(625,685,818,838))]
for mk,n,gn in [(ground,'h2',1.35),(blue,'h3',4.0),(pill,'h4',1.35),(door,'h5',1.35)]:
    render(mk,f'{n}.png',gn)
render(ground+[m for m in blue if m[0] in ('p','r')]+pill+door,'h6.png',1.6)
