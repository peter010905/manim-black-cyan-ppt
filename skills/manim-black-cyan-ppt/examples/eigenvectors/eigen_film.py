"""An eigenvector decomposition, presented in a single continuous Manim scene."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import numpy as np
import cairo
from manim import (Camera, Scene, Dot, MathTypst, VGroup, VMobject,
                   ValueTracker, linear, ManimColor, interpolate_color)
from eigenbasis import View, Pose, VIEWS, world, COEFF, NEW

DURATION = 25.
ICE='#44C8EA'
GOLD='#F7C260'
HUES=['#66D8AC','#A9A1EB','#EE8491']
INK='#E0E8EF'
GRAY='#9EB2C0'
Z=np.zeros(3)
a,b,c=np.diag(COEFF)
foot=a+b
A1,A2,A3=np.diag(NEW)
B=np.eye(3)
gridpoints=np.array([[k*B[1-j]+u*B[j] for u in np.linspace(-6.,9.,101)] for j in range(2) for k in range(-5,10)])
gridweight=np.array([.49 if k==0 else .27 for j in range(2) for k in range(-5,10)])[:,None]

def mix(p,q,s):return (1-s)*p+s*q
def step(t,lo,hi):
    x=min(max(0.,(t-lo)/(hi-lo)),1.)
    return x**3*(10.-15.*x+6.*x*x)
def window(t,a,b,c,d):
    return step(t,a,b)*(1.-step(t,c,d))
def col(x,y,m):
    return interpolate_color(ManimColor(x),ManimColor(y),m)
def xy(p):return np.array([p[0],p[1],0.])

class Lens(View):
    """Keep a single world basis. Ease the camera through the reviewed key poses."""
    def __init__(self,t):
        v=VIEWS[1]
        state=np.array([v.yaw,v.elevation,v.width,*v.origin])
        for i,lo,hi in [(2,1.60,5.33),(3,5.61,8.74),(4,10.10,11.94),(5,15.48,18.97),(6,21.57,24.01)]:
            v=VIEWS[i]
            state=mix(state,np.array([v.yaw,v.elevation,v.width,*v.origin]),step(t,lo,hi))
        self.pose=Pose(*state[:3],tuple(state[3:]))
        az,el=np.deg2rad(state[:2])
        right=np.array([np.cos(az),np.sin(az),0.])
        eye=np.array([np.sin(az)*np.cos(el),-np.cos(az)*np.cos(el),np.sin(el)])
        self.camera=world(np.stack([right,np.cross(eye,right),eye]))
        self.origin=state[3:]

class Geometry:
    """Compute all arrow heads and tails in the same eigenframe before projection."""
    def __init__(self,t):
        self.t=t
        self.lens=Lens(t)
        self.parts=[]
        self.guides=[]
        self.labels=[]
        def arrow(key,p,q,tint,width=.052,head=.24,opacity=1.):
            if opacity>.0001 and np.linalg.norm(q-p)>.00001:
                self.parts.append((key,p,q,tint,width,head,opacity))
        def mark(key,center,opacity):
            if opacity>.0001:
                self.labels.append((key,np.asarray(center),opacity))
        def guide(p,q,opacity):
            if opacity>.0001 and np.linalg.norm(q-p)>.005:
                self.guides.append((p,q,opacity))
        # A first right triangle with x as the diagonal. Projection copies leave the same tip.
        s=step(t,2.38,5.30)
        u=step(t,5.87,8.19)
        old=1.-step(t,10.02,10.81)
        fold=step(t,21.68,22.98)
        v=1.-step(t,22.72,23.03)
        if t<=10.91:
            vis=step(t,2.20,2.89)
            plane_pt=COEFF-s*c
            z_pt=COEFF-s*foot
            guide(plane_pt,COEFF,vis*old)
            guide(z_pt,COEFF,vis*old)
            if t<5.87:
                arrow('plane',Z,plane_pt,col(ICE,GRAY,s**.5),opacity=vis)
            if t>=5.87:
                one=foot-u*b
                two=foot-u*a
                guide(one,foot,step(t,5.98,6.65)*old)
                guide(two,foot,step(t,5.98,6.65)*old)
            else:
                one=two=foot
        else:
            z_pt=c; one=a; two=b
        # Equal coefficients first. Scale along invariant eigenlines, moving labels with their tips.
        factors=[step(t,11.72,13.43),step(t,12.30,13.86),step(t,12.83,14.32)]
        dirs=[mix(one,A1,factors[0]),mix(two,A2,factors[1]),mix(z_pt,A3,factors[2])]
        # First lift the red vector to the end of the violet one. Translate the pair as a unit.
        join_b=step(t,15.75,17.39)
        join_a=step(t,17.39,19.05)
        tails=[Z,join_a*A1,join_b*A2+join_a*A1]
        self.dirs=dirs
        self.tails=tails
        for j,(start,vec) in enumerate(zip(tails,dirs)):
            end=start+vec
            f=(float(t>=5.87) if j==0 else step(t,5.87,6.40)) if j<2 else step(t,2.20,2.89)
            tint=col(GRAY,HUES[j],step(t,5.92,7.20)) if j<2 else col(ICE,HUES[j],step(t,2.30,3.88))
            # Once the exact sum is shown, the auxiliary path settles into its diagonal.
            def flatten(point):
                return mix(point, NEW*np.dot(point,NEW)/np.dot(NEW,NEW),fold)
            arrow('component'+str(j),flatten(start),flatten(end),col(tint,GOLD,fold),
                  mix(.052,.055,factors[j]),.24*(1-step(t,22.00,22.66)),f*v)
            lbl=window(t,8.16+j*.095,8.71+j*.095,10.05,10.59)
            mark('part'+str(j),self.lens.project(end)+[(.0,-.47),(.82,.11),(-.73,.01)][j],lbl)
            val=window(t,11.32+j*.57,11.82+j*.57,15.35,15.78)
            mark('scale'+str(j),self.lens.project(end)+[(.73,.06),(.91,.08),(-.91,.0)][j],val)
        if t<11:
            span=.30+.70*step(t,-.02,1.38)
            arrow('x',Z,span*COEFF,ICE,mix(.070,.055,u),mix(.31,.24,u),old)
            mark('x',self.lens.project(span*COEFF)+(.38,.085),
                 window(t,1.07,1.46,2.15,2.61)+window(t,8.22,8.74,9.98,10.53))
        mark('rule',(1.58,2.58),window(t,10.91,11.64,15.28,15.86))
        mark('sum',(0.,2.85),window(t,19.35,19.98,21.52,22.03))
        reach=step(t,18.97,20.30)
        if reach>0:
            arrow('sum',Z,reach*NEW,GOLD,mix(.061,.066,fold),mix(.26,.28,fold),step(t,19.,19.33))
        if t>=22.68:
            restore=step(t,22.68,23.80)
            arrow('reference',Z,COEFF,ICE,.044,.225,restore)
            mark('ref',self.lens.project(COEFF)+(.38,.085),restore)
            mark('out',self.lens.project(NEW)+(.70,.05),step(t,22.75,23.50))

class Floor(VMobject):
    """A single Cairo pass for the thin receding grid and anchored dashes."""
    def __init__(self):
        super().__init__(stroke_width=0,fill_opacity=0.)
        self.set_points_as_corners([[-1,0,0],[1,0,0]])
    def update_floor(self,geometry,masks):
        lens=geometry.lens
        pts=lens.project(gridpoints)
        c=(pts[:,:-1]+pts[:,1:])*.5
        x,y=c[:,:,0],c[:,:,1]
        g=np.exp(-((x/4.2)**2+((y+1.2)/2.3)**2))*gridweight
        g*=np.clip((3.9-np.abs(y))/.7,0,1)*np.clip((7-np.abs(x))/1.2,0,1)
        for cx,cy,w,h,opacity in masks:
            dist=np.maximum(abs(x-cx)-w,abs(y-cy)-h)
            g*=1.-opacity*np.clip((.35-dist)/.25,0,1)
        self.marks=[]
        for row,gr in zip(pts,g):
            # A continuous ramp avoids dots between adjacent segments while orbiting.
            t=row[-1]-row[0]
            stops=(row-row[0])@t/(t@t)
            self.marks.append((row[0],row[-1],(stops[:-1]+stops[1:])*.5,gr))
        self.dashes=[(lens.project(p),lens.project(q),v) for p,q,v in geometry.guides]
    def paint(self,ctx):
        ctx.save()
        ctx.new_path()
        ctx.set_line_width(.0114)
        for p,q,frac,weights in self.marks:
            if weights.max()<.002:continue
            ramp=cairo.LinearGradient(*p,*q)
            for step,alpha in zip(frac,weights):
                ramp.add_color_stop_rgba(step,133/255,111/255,83/255,alpha)
            ctx.set_source(ramp)
            ctx.move_to(*p);ctx.line_to(*q);ctx.stroke()
        ctx.set_line_width(.0172)
        ctx.set_dash([.078,.064])
        for p,q,g in self.dashes:
            ctx.set_source_rgba(151/255,133/255,111/255,.75*g)
            ctx.move_to(*p);ctx.line_to(*q);ctx.stroke()
        ctx.restore()

class DiagramCamera(Camera):
    def display_vectorized(self,obj,ctx):
        if isinstance(obj,Floor):
            obj.paint(ctx)
            return self
        return super().display_vectorized(obj,ctx)

class ArrowGlyph(VMobject):
    def draw(self,p,q,col,width,head,alpha):
        delta=q-p
        L=np.linalg.norm(delta)
        u=delta/L
        v=np.array([-u[1],u[0]])
        h=min(head,L*.244)
        t=q-u*h
        w=min(width*.5,L*.063)
        r=max(.405*h,w)
        verts=[p-w*v,t-w*v,t-r*v,q,t+r*v,t+w*v,p+w*v,p-w*v]
        self.set_points_as_corners(np.column_stack([verts,np.zeros(8)]))
        self.set_fill(col,opacity=alpha).set_stroke(width=0.)

def symbols():
    def label(code,color,size):return MathTypst(code,font_size=size,color=color)
    m={'x':label('bold(x)',ICE,54),'ref':label('bold(x)',ICE,49),'out':label('A bold(x)',GOLD,54),
       'rule':label('A bold(v)_i = lambda_i bold(v)_i',INK,51)}
    for j in range(3):
        m['part'+str(j)]=label('2 bold(v)_'+str(j+1),HUES[j],46)
        m['scale'+str(j)]=label(['times 2','times 1.5','times 0.5'][j],HUES[j],47)
    eq=label('{{ A bold(x) : result }} = {{ 4 bold(v)_1 : first }} + {{ 3 bold(v)_2 : second }} + {{ bold(v)_3 : third }}',INK,51)
    for key,tint in zip(['result','first','second','third'],[GOLD,*HUES]):
        eq.select(key).set_color(tint)
    m['sum']=eq
    return m

class EigenFilm(Scene):
    def __init__(self,**kw):
        super().__init__(camera_class=DiagramCamera,**kw)
    def construct(self):
        clock=ValueTracker(0.)
        ground=Floor()
        origin=Dot(radius=.054,color=INK)
        tags=symbols()
        glyphs={k:ArrowGlyph() for k in ['plane','component0','component1','component2','x','sum','reference']}
        scene=VGroup(ground,*glyphs.values(),origin,*tags.values())
        prev=set()
        for m in tags.values():m.set_opacity(0)
        def draw(group):
            g=Geometry(clock.get_value())
            masks=[]
            now={k for k,p,alpha in g.labels}
            for name in prev-now:tags[name].set_opacity(0.)
            for name,pt,alpha in g.labels:
                m=tags[name]
                m.move_to(xy(pt)).set_opacity(alpha)
                masks.append([*pt,m.width/2,m.height/2,alpha])
            prev.clear()
            prev.update(now)
            ground.update_floor(g,masks)
            active=set()
            for key,p,q,tint,width,head,alpha in g.parts:
                glyphs[key].draw(g.lens.project(p),g.lens.project(q),tint,width,head,alpha)
                active.add(key)
            for key in glyphs.keys()-active:glyphs[key].clear_points()
            origin.move_to(xy(g.lens.origin))
        draw(scene)
        scene.add_updater(draw)
        self.add(scene)
        self.play(clock.animate.set_value(DURATION),run_time=DURATION,rate_func=linear)
        scene.clear_updaters()
