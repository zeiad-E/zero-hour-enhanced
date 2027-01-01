"""Shared body of the GLA's civilian cars"""
from army import *
def car(H,x0,nose,w,z0,zh,zr,xa,xb,xc,xd,c0=0,lights=True):
    """x0 back, nose front; z0 floor, zh bonnet/door line, zr roof; glasshouse from xa (back, below) xb (back, above) to xc (front, above) xd (front, below)"""
    H.loft([[(x0,c0-w+.2,z0),(nose-.3,c0-w+.6,z0),(nose-.3,c0+w-.6,z0),(x0,c0+w-.2,z0)],[(x0,c0-w,zh-1.0),(nose,c0-w+.5,zh-1.3),(nose,c0+w-.5,zh-1.3),(x0,c0+w,zh-1.0)],[(x0+.2,c0-w+.3,zh),(nose-.9,c0-w+1.1,zh-.55),(nose-.9,c0+w-1.1,zh-.55),(x0+.2,c0+w-.3,zh)]])
    q=w-.35; r=w-1.0; H.loft([[(xa,c0-q,zh-.2),(xd,c0-q,zh-.2),(xd,c0+q,zh-.2),(xa,c0+q,zh-.2)],[(xb,c0-r,zr),(xc,c0-r,zr),(xc,c0+r,zr),(xb,c0+r,zr)]]); f=lambda t:(zh+.2)*(1-t)+(zr-.25)*t
    win(H,[(xd-.12,c0-q+.5,zh+.2),(xd-.12,c0+q-.5,zh+.2),(xc+.1,c0+r-.25,zr-.25),(xc+.1,c0-r+.25,zr-.25)],(1,0,.8)); win(H,[(xa+.05,c0-q+.5,zh+.2),(xa+.05,c0+q-.5,zh+.2),(xb-.02,c0+r-.25,zr-.25),(xb-.02,c0-r+.25,zr-.25)],(-1,0,.3))
    L=(xd-.9)-(xa+.5); n=max(2,round(L/3.6)); m=(xa+.6,xd-1.6)
    for k in (1,-1): sidewin(H,m[0],min(m[1],xc+.5),zh+.25,zr-.3,q+.02,r+.03,k,c0,n=n); [door(H,m[0]+(m[1]-m[0])*i/n,m[0]+(m[1]-m[0])*(i+1)/n,z0+.5,zh-.1,w-.03,k,c0) for i in range(n)]; lamp(H,nose-.25,c0+k*(w-1.5),zh-1.7,(.5,1.3,.9),lo=False); mirror(H,xd-.9,w+.3,zh+.8,k,c0); H.box((x0-.05,c0+k*(w-.8),zh-1.6),(.2,.8,1.3),mat='red',lo=False)
    grille(H,nose-.05,c0-w+2.4,c0+w-2.4,zh-2.4,zh-1.4,7); H.box((nose+.2,c0,z0+.5),(.9,2*w-.4,1.1),mat='dark'); H.box((x0-.3,c0,z0+.5),(.7,2*w-.6,1.0),mat='dark')
def arch(H,x,r,z,w,c0=0):
    """dark wheel arch with a lip"""
    for k in (1,-1): H.lathe((x,c0+k*(w-.9),z),(0,k,0),[(0,r+.35),(.96,r+.35)],20,mat='dark',lo=False); [H.box((x+(r+.45)*math.cos(a),c0+k*(w+.02),z+(r+.45)*math.sin(a)),(.5,.25,.5),mat='dark',lo=False,bevel=.1) for a in (math.pi*(.06+.088*i) for i in range(11))]
