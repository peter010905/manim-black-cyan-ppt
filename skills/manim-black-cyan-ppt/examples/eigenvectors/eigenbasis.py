"""An orthonormal eigenframe, a single input, and six static review poses."""
from dataclasses import dataclass
import numpy as np

# A symmetric matrix with a rotated eigenbasis in the xy-plane.
A=np.array([[1.82,.24,0.],[.24,1.68,0.],[0.,0.,.5]])
X=np.array([.4,2.8,2.])
l,Q=np.linalg.eigh(A)
l,Q=l[::-1],Q[:,::-1]
Q=Q*np.sign(np.diag(Q))
COEFF=Q.T@X
NEW=l*COEFF
AX=A@X
assert np.allclose(Q.T@Q,np.eye(3))
assert np.allclose(A@Q,Q*l)
assert np.allclose(Q@COEFF,X) and np.allclose(Q@NEW,AX)
assert np.allclose(COEFF,[2,2,2]) and np.allclose(NEW,[4,3,1])
assert np.allclose(Q@np.diag(l)@Q.T,A)

@dataclass(frozen=True)
class Pose:
    yaw:float
    elevation:float
    width:float
    origin:tuple
    distance:float=19
# Azimuth is relative to the eigenframe. All vectors are in world space in the renderer.
VIEWS={
    1: Pose(31,13,5.78,(-3.50,-2.32)),
    2: Pose(54,18,6.24,(-3.02,-1.50)),
    3: Pose(58,20,7.86,(-2.73,-1.22)),
    4: Pose(58,20,7.86,(-2.73,-.37)),
    5: Pose(54,22,8.94,(-4.13,-.25)),
    6: Pose(31,21,8.04,(-4.44,-.94)),
}
def unit(x):return x/np.linalg.norm(x,axis=-1,keepdims=True)
def world(p):return np.asarray(p)@Q.T
def norm(x):return np.linalg.norm(x,axis=-1)
class View:
    def __init__(self,i):
        self.pose=v=VIEWS[i]
        a,b=np.deg2rad([v.yaw,v.elevation])
        right=np.array([np.cos(a),np.sin(a),0.])
        eye=np.array([np.sin(a)*np.cos(b),-np.cos(a)*np.cos(b),np.sin(b)])
        self.camera=world(np.stack((right,np.cross(eye,right),eye)))
        self.origin=np.array(v.origin)
    def project(self,p):
        q=world(p)@self.camera.T
        w=1-q[...,2:3]/self.pose.distance
        return self.origin+q[...,:2]/w*(128/9)/self.pose.width

if __name__=='__main__':
    print(Q,COEFF,NEW,X,AX)
    import itertools
    for i in VIEWS:
        c=COEFF if i<4 else NEW
        v=View(i)
        p=v.project(np.array(list(itertools.product([0,1],repeat=3)))*c)
        print(i, 'box',p.min(0).round(2),p.max(0).round(2),'arrows',v.project(np.diag(c)).round(2).tolist(),'diags',v.project([COEFF,NEW]).round(2).tolist())
