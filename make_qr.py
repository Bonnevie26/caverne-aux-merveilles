import ast, qrcode
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
from PIL import Image
B='/home/claude/caverne/'
for n,f in [('Alice','alice-latin-400-normal'),('Amatic','amatic-sc-latin-700-normal'),('Josefin','josefin-slab-latin-600-normal')]:
    pdfmetrics.registerFont(TTFont(n,B+'qr/'+f+'.ttf'))
s=open(B+'build.py').read(); i=s.find('CREATEURS = {'); j=s.find('\n}',i)
C=ast.literal_eval(s[i+12:j+2])
SITE='la-caverne-aux-merveilles-embrun.fr'
VERT=HexColor('#3b4730'); MARRON=HexColor('#6e4f36'); OCRE=HexColor('#b98f3e'); CREME=HexColor('#f8f5ec'); KAKI=HexColor('#9e9165')
logo=ImageReader(B+'site/images/logo.png'); lw,lh=Image.open(B+'site/images/logo.png').size
W,H=210*mm,297*mm; T=90*mm; G=4*mm
cols,rows=2,3; x0=(W-cols*T-(cols-1)*G)/2; y0=(H-rows*T-(rows-1)*G)/2
def fit(c,txt,font,size,maxw):
    while c.stringWidth(txt,font,size)>maxw and size>6: size-=0.5
    return size
c=canvas.Canvas(B+'qr/QR-createurs-Caverne.pdf',pagesize=(W,H)); c.setTitle('QR codes des créateurs – La Caverne aux Merveilles')
items=list(C.items())
for n,(slug,(nom,metier,th,lieu)) in enumerate(items):
    k=n%6
    if k==0 and n: c.showPage()
    col,row=k%2,k//2; x=x0+col*(T+G); y=H-y0-(row+1)*T-row*G
    # trait de coupe
    c.setStrokeColor(HexColor('#c9c4b4')); c.setDash(2,2); c.setLineWidth(.4); c.rect(x,y,T,T); c.setDash()
    # carte
    m=3*mm; c.setFillColor(CREME); c.setStrokeColor(OCRE); c.setLineWidth(1.1); c.roundRect(x+m,y+m,T-2*m,T-2*m,4*mm,fill=1,stroke=1)
    c.setLineWidth(.4); c.roundRect(x+m+1.6*mm,y+m+1.6*mm,T-2*m-3.2*mm,T-2*m-3.2*mm,3*mm,fill=0,stroke=1)
    cx=x+T/2
    # logo
    LW=46*mm; LH=LW*lh/lw; c.drawImage(logo,cx-LW/2,y+T-m-3.5*mm-LH,LW,LH,mask='auto')
    top=y+T-m-3.5*mm-LH+0.5*mm
    # noms
    sz=fit(c,nom,'Amatic',26,T-16*mm); c.setFillColor(VERT); c.setFont('Amatic',sz); c.drawCentredString(cx,top-9*mm,nom)
    sub=metier.split(',')[0] if (',' in metier and metier.split(',')[0]!=nom) else metier
    sz2=fit(c,sub,'Alice',9.5,T-16*mm); c.setFillColor(MARRON); c.setFont('Alice',sz2); c.drawCentredString(cx,top-13.8*mm,sub)
    # QR
    url=f'https://{SITE}/galerie/{slug}/'
    q=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M,box_size=20,border=1); q.add_data(url); q.make(fit=True)
    img=q.make_image(fill_color='#3b4730',back_color='#ffffff').convert('RGB')
    Q=30*mm; qy=y+m+16.5*mm
    c.drawImage(ImageReader(img),cx-Q/2,qy,Q,Q)
    # bas
    c.setFillColor(KAKI); c.setFont('Josefin',8); c.drawCentredString(cx,y+m+9.5*mm,'Scannez pour découvrir son univers')
    c.setFillColor(VERT); c.setFont('Alice',8); c.drawCentredString(cx,y+m+5.5*mm,SITE)
c.save(); print(len(items),'cartes')
