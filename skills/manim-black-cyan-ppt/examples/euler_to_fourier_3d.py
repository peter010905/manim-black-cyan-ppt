"""Continuous Euler -> complex helix -> Fourier demodulation, ManimCE 0.22.

Example: x(t)=exp(-pi*t*t)*exp(i*2*pi*t), f0=1.
Exact transform: X(f)=exp(-pi*(f-1)**2).
The 3D display crops time to [-2,2]; spectra use the exact infinite integral.
"""
import numpy as np
from manim import *

FONT='Apple SD Gothic Neo'
INK='#ECECEC'; QUIET='#8C9398'; GRID='#4C565C'
CYAN='#39B5E6'; GOLD='#D6B746'; CORAL='#E98265'
T=2.0; TSCALE=1.62; R=1.35

def txt(s,size=26,color=INK):
    return Text(s,font=FONT,font_size=size,color=color)

def response(f): return np.exp(-np.pi*(f-1)**2)

class EulerFourier3D(ThreeDScene):
    def construct(self):
        self.camera.background_color=BLACK
        self.set_camera_orientation(phi=90*DEGREES,theta=0,zoom=1.0,focal_distance=40)
        phase=ValueTracker(0); head=ValueTracker(-T); envelope=ValueTracker(0)
        frequency=ValueTracker(0); extent=ValueTracker(0)
        size=ValueTracker(1); slide=ValueTracker(0)
        offset=np.zeros(3); state={'travel':False}
        def world(points): return size.get_value()*np.asarray(points)+slide.get_value()*offset
        def radius(t): return R*((1-envelope.get_value())+envelope.get_value()*np.exp(-np.pi*np.asarray(t)**2))
        def points(ts, residual=True, projection=False):
            ts=np.asarray(ts); a=TAU*(1-frequency.get_value() if residual else 1)*ts
            rr=radius(ts)
            z=np.full_like(ts,-R*1.18) if projection else rr*np.sin(a)
            return world(np.column_stack([TSCALE*ts,rr*np.cos(a),z]))
        def current():
            t=head.get_value()
            a=TAU*t if state['travel'] else phase.get_value()
            return world([TSCALE*t,radius(t)*np.cos(a),radius(t)*np.sin(a)])
        def origin(): return world([TSCALE*head.get_value(),0,0])
        def curve(ts, color=CYAN, width=3, opacity=1, projection=False):
            m=VMobject(color=color,stroke_width=width,stroke_opacity=opacity)
            m.set_points_as_corners(points(ts,projection=projection));return m
        def fixed(m):
            self.add_fixed_in_frame_mobjects(m);self.remove(m);return m
        def note(s): return fixed(txt(s,27).move_to([0,-3.40,0]))
        title=fixed(txt('회전에서 주파수를 읽는 법',32).move_to([0,3.45,0]))
        eq=fixed(MathTypst('e^(i theta) = cos theta + i sin theta',font_size=43,color=INK).move_to([0,2.45,0]))
        caption=note('한 점의 회전이 실수부와 허수부를 함께 만든다')
        self.play(FadeIn(title),FadeIn(eq),run_time=.7)
        ring=always_redraw(lambda:VMobject(color=QUIET,stroke_width=1.5).set_points_as_corners(
            world(np.column_stack([np.full(181,TSCALE*head.get_value()),
                radius(head.get_value())*np.cos(np.linspace(0,TAU,181)),
                radius(head.get_value())*np.sin(np.linspace(0,TAU,181))]))))
        cross=always_redraw(lambda:VGroup(
            Line(world([TSCALE*head.get_value(),-1.65,0]),world([TSCALE*head.get_value(),1.65,0]),color=GRID,stroke_width=1),
            Line(world([TSCALE*head.get_value(),0,-1.65]),world([TSCALE*head.get_value(),0,1.65]),color=GRID,stroke_width=1)))
        spoke=always_redraw(lambda:Line(origin(),current(),color=CYAN,stroke_width=3.5))
        real_leg=always_redraw(lambda:Line(origin(),world([TSCALE*head.get_value(),
                            (current()-slide.get_value()*offset)[1]/size.get_value(),0]),
                            color=CYAN,stroke_width=2,stroke_opacity=.65))
        imag_leg=always_redraw(lambda:Line(world([TSCALE*head.get_value(),
                            (current()-slide.get_value()*offset)[1]/size.get_value(),0]),current(),
                            color=CORAL,stroke_width=2.5))
        dot=Dot3D(radius=.065,color=CYAN,resolution=(6,12)).add_updater(lambda m:m.move_to(current()))
        real_label=txt('Re',23,CYAN).move_to(world([-TSCALE*T,1.88,-.18]))
        imag_label=txt('Im',23,CORAL).move_to(world([-TSCALE*T,-.22,1.82]))
        self.add_fixed_orientation_mobjects(real_label,imag_label)
        self.play(Create(ring),FadeIn(cross),FadeIn(spoke),FadeIn(real_leg),FadeIn(imag_leg),
                  FadeIn(real_label),FadeIn(imag_label),FadeIn(dot),FadeIn(caption),run_time=.8)
        self.play(phase.animate.set_value(TAU),run_time=2.5,rate_func=linear)
        self.wait(.3)

        # The same point gains a time coordinate as the view turns.
        state['travel']=True
        corners=[np.array([x,y,z]) for x in [-TSCALE*T,TSCALE*T] for y in [-R,R] for z in [-R,R]]
        pairs=[(a,b) for i,a in enumerate(corners) for b in corners[i+1:] if np.count_nonzero(a!=b)==1]
        cage=always_redraw(lambda:VGroup(*[Line(world(a),world(b),color=GRID,stroke_width=.9,stroke_opacity=.68) for a,b in pairs]))
        timeaxis=always_redraw(lambda:Line(world([-TSCALE*T-.3,0,0]),world([TSCALE*T+.65,0,0]),color=QUIET,stroke_width=1.2))
        self.play(FadeOut(caption),run_time=.2)
        caption=note('같은 회전을 시간축으로 펼치면, 복소 나선이 된다')
        self.move_camera(phi=65*DEGREES,theta=-55*DEGREES,zoom=.94,run_time=2.2,
                         added_anims=[FadeIn(cage),FadeIn(timeaxis),FadeIn(caption)])
        self.play(FadeOut(real_label),FadeOut(imag_label),run_time=.2)
        trace=always_redraw(lambda:curve(np.linspace(-T,max(-T+1e-5,head.get_value()),401)))
        self.add(trace)
        time_label=txt('t',25,QUIET).move_to(world([TSCALE*T+.8,0,0]))
        self.add_fixed_orientation_mobjects(time_label)
        time_label.add_updater(lambda m:m.move_to(world([TSCALE*T+.8,0,0])))
        self.play(head.animate.set_value(T),run_time=3.4,rate_func=linear)
        self.play(FadeOut(caption),run_time=.2)
        self.play(FadeOut(eq),run_time=.2)
        eq=fixed(MathTypst('x(t) = e^(-pi t^2) e^(i 2 pi f_0 t)',font_size=41,color=INK).move_to([0,2.45,0]))
        caption=note('가우시안으로 감싼 복소 신호 · f₀ = 1')
        self.play(FadeIn(eq),FadeIn(caption),envelope.animate.set_value(1),run_time=1.6)
        projection=always_redraw(lambda:curve(np.linspace(-T,T,401),width=2,opacity=.36,projection=True))
        guides=always_redraw(lambda:VGroup(*[Line(points(np.array([t]))[0],points(np.array([t]),projection=True)[0],
                         color=GRID,stroke_width=.8,stroke_opacity=.3) for t in np.linspace(-.9,.9,9)]))
        self.play(FadeOut(ring),FadeOut(cross),FadeOut(spoke),FadeOut(real_leg),FadeOut(imag_leg),FadeOut(dot),
                  FadeIn(projection),FadeIn(guides),run_time=.65)
        projection_label=txt('실수부 투영',22,QUIET).move_to(world([0,0,-R*1.55]))
        self.add_fixed_orientation_mobjects(projection_label)
        projection_label.add_updater(lambda m:m.move_to(world([0,0,-R*1.55])))
        self.wait(.4)

        # Retain the 3D signal as an anchor while an integration view opens beside it.
        offset[:]=self.camera.generate_rotation_matrix().T@np.array([-2.65,-.05,0])/self.camera.get_zoom()
        self.play(size.animate.set_value(.76),slide.animate.set_value(1),FadeOut(caption),run_time=1.5)
        self.play(FadeOut(eq),run_time=.2)
        eq=fixed(MathTypst('x(t)e^(-i 2 pi f t) = e^(-pi t^2)e^(i 2 pi (f_0-f)t)',font_size=36,color=INK).move_to([0,2.45,0]))
        self.play(FadeIn(eq),run_time=.35)
        caption=note('분석 주파수 f를 바꾸면, 남은 회전 속도 f₀ − f가 바뀐다')
        # A numerical cumulative integral shows head-to-tail addition in the complex plane.
        # Its endpoint agrees with the exact whole-line Gaussian response within 6e-7.
        c=np.array([3.0,.75,0]); unit=1.35
        sumaxes=VGroup(Line(c+[-.55,0,0],c+[1.8,0,0],color=GRID,stroke_width=1),
                       Line(c+[0,-.8,0],c+[0,.8,0],color=GRID,stroke_width=1))
        sumtitle=txt('시간 순서로 벡터를 더하면',25).move_to([3.65,1.83,0])
        sample_ts=np.linspace(-T,T,401)
        def cumulative():
            vals=np.exp(-np.pi*sample_ts**2)*np.exp(1j*TAU*(1-frequency.get_value())*sample_ts)
            sums=np.concatenate([[0j],np.cumsum((vals[1:]+vals[:-1])*.5*np.diff(sample_ts))])
            return c+unit*np.column_stack([sums.real,sums.imag,np.zeros_like(sums.real)])
        accumulated=always_redraw(lambda:VMobject(color=CYAN,stroke_width=2.5).set_points_as_corners(cumulative()))
        sample_times=[-.5,0,.5]; sample_colors=[CORAL,CYAN,'#B49AD5']
        sample_vectors=always_redraw(lambda:VGroup(*[Line(world([TSCALE*t,0,0]),points(np.array([t]))[0],
                         color=color,stroke_width=2.3) for t,color in zip(sample_times,sample_colors)]))
        sample_marks=always_redraw(lambda:VGroup(*[Dot(cumulative()[int((t+T)/(2*T)*400)],color=color,radius=.045)
                         for t,color in zip(sample_times,sample_colors)]))
        resultant=always_redraw(lambda:Arrow(c,c+np.array([unit*response(frequency.get_value()),0,0]),
                    buff=0,color=GOLD,stroke_width=4,max_tip_length_to_length_ratio=.25))
        ax=Axes(x_range=[0,2,.5],y_range=[0,1.1,.5],x_length=4.15,y_length=1.45,
                tips=False,axis_config={'color':GRID,'stroke_width':1}).move_to([3.65,-1.53,0])
        spectrum_title=txt('주파수 응답 X(f)',25,GOLD).next_to(ax,UP,buff=.16)
        ticks=VGroup(*[txt(str(i),22,QUIET).next_to(ax.c2p(i,0),DOWN,buff=.12) for i in (0,1,2)])
        flabel=txt('분석 주파수 f',22,QUIET).next_to(ax,DOWN,buff=.54)
        graph=always_redraw(lambda:VMobject(color=GOLD,stroke_width=3).set_points_as_corners([
            ax.c2p(f,response(f)) for f in np.linspace(0,max(.001,extent.get_value()),181)]))
        marker=always_redraw(lambda:Dot(ax.c2p(frequency.get_value(),response(frequency.get_value())),color=GOLD,radius=.055))
        cursor=always_redraw(lambda:Line(ax.c2p(frequency.get_value(),0),ax.c2p(frequency.get_value(),response(frequency.get_value())),
                                         color=GOLD,stroke_width=1,stroke_opacity=.45))
        for overlay in [sumaxes,sumtitle,accumulated,sample_marks,resultant,ax,spectrum_title,ticks,flabel,graph,marker,cursor]:
            fixed(overlay)
        example_note=fixed(txt('복소 가우시안 예시 · f₀ = 1',22,QUIET).move_to([-2.85,1.85,0]))
        range_note=fixed(txt('화면: −2 ≤ t ≤ 2',20,QUIET).move_to([-2.85,-2.65,0]))
        self.play(FadeIn(sample_vectors),FadeIn(example_note),FadeIn(range_note),run_time=.4)
        self.play(FadeIn(sumaxes),FadeIn(sumtitle),FadeIn(accumulated),FadeIn(sample_marks),FadeIn(resultant),FadeIn(ax),
                  FadeIn(spectrum_title),FadeIn(ticks),FadeIn(flabel),FadeIn(graph),FadeIn(marker),FadeIn(cursor),FadeIn(caption),run_time=.8)
        self.play(frequency.animate.set_value(1),extent.animate.set_value(1),run_time=3.3,rate_func=linear)
        self.play(FadeOut(caption),run_time=.2)
        caption=note('f = f₀이면 회전이 풀린다 · 같은 방향의 벡터가 가장 크게 더해진다')
        self.play(FadeIn(caption),run_time=.3);self.wait(.7)
        self.play(FadeOut(caption),run_time=.2)
        caption=note('주파수가 어긋나면 다시 감긴다 · 서로 다른 방향은 상쇄된다')
        self.play(FadeIn(caption),frequency.animate.set_value(2),extent.animate.set_value(2),run_time=2.6,rate_func=linear)
        self.play(FadeOut(caption),run_time=.2)
        caption=note('이 적분값을 주파수마다 기록한 것이 푸리에 변환이다')
        self.play(FadeOut(eq),run_time=.2)
        eq=fixed(MathTypst('X(f) = integral_(-infinity)^(infinity) x(t)e^(-i 2 pi f t) d t',font_size=41,color=INK).move_to([0,2.45,0]))
        self.play(FadeIn(eq),FadeIn(caption),frequency.animate.set_value(1),run_time=1.7)
        self.wait(1.8)
