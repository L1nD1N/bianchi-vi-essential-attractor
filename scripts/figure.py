"""Plot exact shear chords of x^2+xz+z^2=3. No orbit sampling."""
from pathlib import Path
from math import sin, cos, pi, sqrt, hypot
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor

from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import reportlab
fonts=Path(reportlab.__file__).resolve().parent/'fonts'
pdfmetrics.registerFont(TTFont('VeraBold',str(fonts/'VeraBd.ttf')))
pdfmetrics.registerFont(TTFont('VeraItalic',str(fonts/'VeraIt.ttf')))
target=Path(__file__).resolve().parents[1]/"paper/chords.pdf"
c=canvas.Canvas(str(target),pagesize=(525,184),invariant=True, pageCompression=1, initialFontName="VeraBold")
c.setTitle('Single-transition chords in the shear plane')
c.setAuthor('L1nD1N and OpenAI Codex (AI co-author)')
ink,sea,sand,faint=map(HexColor,('#183448','#158085','#AF491D','#B9CFD4'))
U=31.0
def hit(x,z,dx,dz):
    a=dx*dx+dx*dz+dz*dz
    b=(2*x+z)*dx+(x+2*z)*dz
    d=b*b-4*a*(x*x+x*z+z*z-3)
    assert d>0
    return [(x+dx*t,z+dz*t) for t in ((-b-sqrt(d))/(2*a),(-b+sqrt(d))/(2*a))]
def poly(points,col,stroke=1,fill=0):
    p=c.beginPath()
    p.moveTo(*points[0])
    for xy in points[1:]: p.lineTo(*xy)
    p.close()
    c.setFillColor(col)
    c.setStrokeColor(col)
    c.drawPath(p,stroke=stroke,fill=fill)
for i,(title,lab) in enumerate([('Frame 1','x constant'),('Frame 3','z constant'),
                               ('Curvature','(z - 2) / (x + 4) constant')]):
    cx,cy=86+175*i,88
    def at(x,z): return cx+x*U,cy+z*U
    c.setFont('VeraBold',10.7)
    c.setFillColor(ink)
    c.drawCentredString(cx,170,title)
    c.setFont('VeraItalic',10.2)
    c.drawCentredString(cx,5,lab)
    curve=[at(-2*sin(t),sqrt(3)*cos(t)+sin(t)) for t in (2*pi*k/360 for k in range(360))]
    poly(curve,HexColor('#F4F9F9'),stroke=0,fill=1)
    c.setStrokeColor(faint)
    c.setLineWidth(.55)
    for a,b in [((-2.24,0),(2.24,0)),((0,-2.14),(0,2.14))]: c.line(*at(*a),*at(*b))
    c.setFillColor(ink)
    c.setFont('VeraItalic',10.3)
    c.drawString(cx+71,cy-3,'x')
    c.drawString(cx+3,cy+64,'z')
    for j in range(-4,5):
        h=.434*j
        if i==0: pts=hit(h,0,0,1)
        elif i==1: pts=hit(0,h,-1,0)
        else: pts=hit(-4,2,4,0.412*j-2)
        (x,z),(v,w)=pts
        assert abs(x*x+x*z+z*z-3)<1e-10 and abs(v*v+v*w+w*w-3)<1e-10
        a,b=at(x,z),at(v,w)
        col=sand if j==1 else sea
        c.setStrokeColor(col)
        c.setLineWidth(1.7 if j==1 else .79)
        c.line(*a,*b)
        if j==1:
            dx,dz=b[0]-a[0],b[1]-a[1]
            px,pz=a[0]+.62*dx,a[1]+.62*dz
            dx,dz=dx/hypot(dx,dz),dz/hypot(dx,dz)
            poly([(px+3*dx,pz+3*dz),(px-4*dx-2.7*dz,pz-4*dz+2.7*dx),
                  (px-4*dx+2.7*dz,pz-4*dz-2.7*dx)],sand,stroke=0,fill=1)
    c.setLineWidth(1.1)
    poly(curve,ink)
c.showPage()
c.save()
