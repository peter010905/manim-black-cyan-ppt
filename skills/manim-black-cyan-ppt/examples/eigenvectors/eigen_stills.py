"""Six static ManimCE poses in one perspective-projected 3D eigenframe."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from manim import Scene, Line, DashedLine, Dot, MathTypst, Polygon, VGroup
import numpy as np
from eigenbasis import View, COEFF, NEW

ICE='#44C8EA'
GOLD='#F7C260'
HUES=['#66D8AC','#A9A1EB','#EE8491']
INK='#E0E8EF'
GUIDE='#6F8597'
Z=np.zeros(3)
B=np.eye(3)

def tag(code,xy,col=INK,size=48):
    return MathTypst(code,font_size=size,color=col).move_to([*xy,0])

class Drawing(View):
    def point(self,v):
        return np.r_[self.project(v),0.]
    def arrow(self,a,b,col,width=.052,head=.24):
        # A flat silhouette keeps line weight constant across depths.
        p,q=self.point(a),self.point(b)
        delta=q-p
        u=delta/np.linalg.norm(delta)
        v=np.array([-u[1],u[0],0])
        h=min(head,np.linalg.norm(delta)*.244)
        t=q-u*h
        r=.405*h
        w=.50*width
        return Polygon(p-w*v,t-w*v,t-r*v,q,t+r*v,t+w*v,p+w*v,
                       color=col,stroke_width=0,fill_opacity=1)
    def guide(self,a,b,opacity=.75):
        return DashedLine(self.point(a),self.point(b),color=GUIDE,
                          stroke_width=1.72,dash_length=.078,dashed_ratio=.55,
                          stroke_opacity=opacity)
    def plane(self,labels):
        marks=VGroup()
        boxes=[(m.get_x(),m.get_y(),m.width*.5,m.height*.5) for m in labels]
        for j in [0,1]:
            for k in range(-4,8):
                x=np.linspace(-4,8,129)
                pts=x[:,None]*B[j]+k*B[1-j]
                xy=self.project(pts)
                for idx,(a,b) in enumerate(zip(xy,xy[1:])):
                    v=(a+b)*.5
                    g=np.exp(-((v[0]/4.2)**2+((v[1]+1.2)/2.3)**2))
                    g*=np.clip((3.9-abs(v[1]))/.7,0,1)*np.clip((7.-abs(v[0]))/1.2,0,1)
                    for cx,cy,w,h in boxes:
                        dist=max(abs(v[0]-cx)-w,abs(v[1]-cy)-h)
                        g*=min(1.,max(0.,(dist-.10)/.25))
                    if g<.04:continue
                    marks.add(Line([*a,0],[*b,0],stroke_width=1.14,
                              stroke_opacity=(.49 if k==0 else .27)*g,color='#536F85'))
        return marks

def layout(s,i):
    d=Drawing(i)
    guides=VGroup()
    arrows=VGroup()
    labels=VGroup()
    def anchor(v,offset,src,c=INK,size=48):
        labels.add(tag(src,d.project(v)+np.asarray(offset),c,size))
    if i in (1,3,6):
        anchor(COEFF,(.38,.085),'bold(x)',ICE,54 if i!=6 else 49)
    if i==1:
        arrows.add(d.arrow(Z,COEFF,ICE,.070,.31))
    elif i==2:
        # Expose the vertical component and the remaining in-plane projection.
        z=B[2]*COEFF[2]
        foot=COEFF-z
        guides.add(d.guide(z,COEFF),d.guide(foot,COEFF))
        arrows.add(d.arrow(Z,foot,'#9EB2C0'),d.arrow(Z,z,HUES[2]),d.arrow(Z,COEFF,ICE,.064,.27))
    elif i==3:
        a,b,c=np.diag(COEFF)
        for start,end in [(a,a+b),(b,a+b),(a+b,COEFF),(c,COEFF)]:
            guides.add(d.guide(start,end))
        for k,v in enumerate([a,b,c]):
            arrows.add(d.arrow(Z,v,HUES[k]))
            anchor(v,[(.0,-.47),(.82,.11),(-.73,.01)][k],'2 bold(v)_'+str(k+1),HUES[k],46)
        arrows.add(d.arrow(Z,COEFF,ICE,.055))
    elif i==4:
        for k,v in enumerate(np.diag(NEW)):
            arrows.add(d.arrow(Z,v,HUES[k],.055))
            anchor(v,[(.73,.06),(.91,.08),(-.91,.0)][k],
                   ['times 2','times 1.5','times 0.5'][k],HUES[k],47)
        labels.add(tag('A bold(v)_i = lambda_i bold(v)_i',(1.58,2.58),INK,51))
    elif i==5:
        p=Z.copy()
        for k,v in enumerate(np.diag(NEW)):
            arrows.add(d.arrow(p,p+v,HUES[k],.053))
            p=p+v
        assert np.allclose(p,NEW)
        arrows.add(d.arrow(Z,NEW,GOLD,.061,.26))
        eq=MathTypst('{{ A bold(x) : result }} = {{ 4 bold(v)_1 : first }} + {{ 3 bold(v)_2 : second }} + {{ bold(v)_3 : third }}',font_size=51,color=INK)
        for key,c in zip(['result','first','second','third'],[GOLD,*HUES]):
            part=eq.select(key)
            assert len(part)>0
            part.set_color(c)
        labels.add(eq.move_to([0,2.85,0]))
    elif i==6:
        arrows.add(d.arrow(Z,COEFF,ICE,.044,.225),d.arrow(Z,NEW,GOLD,.066,.28))
        anchor(NEW,(.7,.05),'A bold(x)',GOLD,54)
    for k,t in enumerate(labels):
        assert abs(t.get_x())+t.width*.5<6.75 and abs(t.get_y())+t.height*.5<3.76
        for m in labels[:k]:
            assert abs(m.get_x()-t.get_x())>(m.width+t.width)*.5 or abs(m.get_y()-t.get_y())>(m.height+t.height)*.5
    s.add(d.plane(labels),guides,arrows,Dot(d.point(Z),radius=.054,color=INK),labels)

class Eigen01(Scene):
    def construct(self): layout(self,1)
class Eigen02(Scene):
    def construct(self): layout(self,2)
class Eigen03(Scene):
    def construct(self): layout(self,3)
class Eigen04(Scene):
    def construct(self): layout(self,4)
class Eigen05(Scene):
    def construct(self): layout(self,5)
class Eigen06(Scene):
    def construct(self): layout(self,6)
