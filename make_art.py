import math, random
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import numpy as np

# ---------- 1. Cadres d'arche nets (géométrie exacte des photos) ----------
def frame_svg(ratio, name):
    W=400; p=14; iw=W-2*p; ih=iw*ratio; H=p+ih+p
    cy=p+iw/2; cx=W/2
    random.seed(3)
    def path(d, jit):
        r=iw/2+d; pts=[]
        n=14
        for i in range(n+1): pts.append((cx-r+random.uniform(-jit,jit), H-1-(H-1-cy)*i/n))
        for i in range(1,48):
            a=math.pi-math.pi*i/48; rr=r+random.uniform(-jit,jit)
            pts.append((cx+rr*math.cos(a), cy-rr*math.sin(a)))
        for i in range(n+1): pts.append((cx+r+random.uniform(-jit,jit), cy+(H-1-cy)*i/n))
        s=f'M{pts[0][0]:.1f} {pts[0][1]:.1f}'
        for i in range(1,len(pts)-1):
            mx=(pts[i][0]+pts[i+1][0])/2; my=(pts[i][1]+pts[i+1][1])/2
            s+=f' Q{pts[i][0]:.1f} {pts[i][1]:.1f} {mx:.1f} {my:.1f}'
        s+=f' L{pts[-1][0]:.1f} {pts[-1][1]:.1f}'
        return s
    lines=[(3.5,0.5,2.2),(8,0.6,3.6),(11.5,0.7,1.4)]
    body=''.join(f'<path d="{path(d,j)}" stroke-width="{w}"/>' for d,j,w in lines)
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H:.0f}" fill="none" stroke="#c4a259" stroke-linecap="round" stroke-linejoin="round">{body}</svg>'
    open(f'site/images/{name}','w').write(svg); print(name, W, round(H))
frame_svg(5/4,'cadre-arche-45.svg')
frame_svg(4/3,'cadre-arche-34.svg')

# ---------- 2. Lianes à l'aquarelle ----------
S=2  # suréchantillonnage
W,H=2880,240
def wave(x, ph=0, amp=1):
    return 150 + amp*(16*math.sin(x/260+ph) + 7*math.sin(x/97+ph*1.7))

def watercolor_layer(draw_fn, color, alpha, blur, edge=0.35, seed=0):
    rng=np.random.default_rng(seed)
    m=Image.new('L',(W*S,H*S),0); d=ImageDraw.Draw(m); draw_fn(d)
    bb=m.getbbox()
    if not bb: return None
    pad=int(12*S); x0=max(0,bb[0]-pad); y0=max(0,bb[1]-pad); x1=min(W*S,bb[2]+pad); y1=min(H*S,bb[3]+pad)
    m=m.crop((x0,y0,x1,y1)).filter(ImageFilter.GaussianBlur(blur*S))
    a=np.asarray(m).astype(np.float32)/255
    # bord plus foncé (pigment accumulé) + granulation
    edge_map=np.clip(a-np.asarray(m.filter(ImageFilter.GaussianBlur(3*S))).astype(np.float32)/255,0,1)
    noise=rng.normal(0,0.08,a.shape).astype(np.float32)
    al=np.clip(a*alpha*(0.88+noise)+edge_map*edge,0,1)
    rgba=np.zeros(a.shape+(4,),np.float32)
    rgba[...,:3]=np.array(color,np.float32)/255; rgba[...,3]=al
    return (rgba,x0,y0)

def over(dst, src):
    if src is None: return
    if isinstance(src,tuple):
        r,x0,y0=src; h,w=r.shape[:2]; reg=dst[y0:y0+h,x0:x0+w]
    else:
        r=src; reg=dst
    a=r[...,3:4]; reg[...,:3]=r[...,:3]*a+reg[...,:3]*(1-a); reg[...,3:4]=a+reg[...,3:4]*(1-a)

def leaf_poly(x,y,ang,L,wid):
    pts=[]
    for i in range(21):
        t=i/20; w=math.sin(math.pi*t)**0.9*wid
        pts.append((t*L,-w))
    for i in range(20,-1,-1):
        t=i/20; w=math.sin(math.pi*t)**0.9*wid
        pts.append((t*L,w*0.85))
    ca,sa=math.cos(ang),math.sin(ang)
    return [((x+px*ca-py*sa)*S,(y+px*sa+py*ca)*S) for px,py in pts]

def make_vine(fill, out, seed):
    random.seed(seed)
    img=np.zeros((H*S,W*S,4),np.float32)
    if fill:
        def band(d):
            pts=[(x*S,(wave(x)+3)*S) for x in range(0,W+1,8)]
            d.polygon(pts+[(W*S,H*S),(0,H*S)],fill=255)
        b=Image.new('L',(W*S,H*S),0); band(ImageDraw.Draw(b)); b=b.filter(ImageFilter.GaussianBlur(1.2*S))
        lay=np.zeros_like(img); lay[...,:3]=np.array(fill,np.float32)/255; lay[...,3]=np.asarray(b)/255
        over(img,lay)
    # tiges entrelacées
    def stem(ph,amp,wbase):
        def f(d):
            pts=[(x,wave(x,ph,amp)) for x in range(-10,W+12,6)]
            for i in range(len(pts)-1):
                w=wbase*(0.75+0.35*math.sin(pts[i][0]/53+ph))
                d.line([(pts[i][0]*S,pts[i][1]*S),(pts[i+1][0]*S,pts[i+1][1]*S)],fill=255,width=max(1,int(w*S)))
        return f
    over(img,watercolor_layer(stem(0,1,9),(86,99,58),0.95,1.0,0.4,1))
    over(img,watercolor_layer(stem(2.2,0.8,5),(108,122,72),0.85,0.9,0.35,2))
    # vrilles
    def tendrils(d):
        for x in range(120,W,330):
            x+=random.randint(-60,60); y=wave(x)
            r=8; pts=[]
            for i in range(60):
                t=i/59; a=t*4.2*math.pi; rr=r*(1-t*0.8)
                pts.append(((x+t*18+rr*math.cos(a))*S,(y-6-t*26+rr*math.sin(a))*S))
            d.line(pts,fill=255,width=int(1.4*S))
    over(img,watercolor_layer(tendrils,(92,106,62),0.9,0.5,0.2,3))
    # feuilles en grappes
    pal=[(96,118,62),(122,141,78),(146,163,96),(78,98,52),(168,180,118)]
    k=0
    for x in range(30,W,62):
        x+=random.randint(-18,18); y=wave(x)
        side=-1 if k%3 else 1; k+=1
        for j in range(random.randint(2,4)):
            L=random.uniform(26,44); wid=L*random.uniform(0.28,0.38)
            ang=(-math.pi/2 if side<0 else math.pi/2)*random.uniform(0.35,0.95)+random.uniform(-0.5,0.5)
            if side<0: ang-=0.2
            bx=x+j*random.uniform(6,14); by=wave(bx)
            col=random.choice(pal)
            poly=leaf_poly(bx,by,ang,L,wid)
            over(img,watercolor_layer(lambda d,p=poly:d.polygon(p,fill=255),col,0.82,0.7,0.45,random.randint(0,9999)))
            # nervure
            ca,sa=math.cos(ang),math.sin(ang)
            vein=[(bx*S,by*S),((bx+ca*L*0.85)*S,(by+sa*L*0.85)*S)]
            over(img,watercolor_layer(lambda d,v=vein:d.line(v,fill=255,width=int(1.2*S)),(62,78,40),0.55,0.3,0.0,k))
    im=Image.fromarray((np.clip(img,0,1)*255).astype(np.uint8),'RGBA').resize((W,H),Image.LANCZOS)
    im.save(out); print(out)

make_vine((74,90,60),'site/images/liane-vert.png',11)
make_vine((59,71,48),'site/images/liane-fonce.png',12)
make_vine((233,230,219),'site/images/liane-beige.png',13)
