"""Three ideas for the GLA arms dealer (their tank factory), about 1.25 times the size of the original with its own power included (142 x 106 units; original 110 x 80).
Front looks to -y (game +x). Tanks appear at x=-15 and leave through the gate to -y, as in the original. The game's camera sees the front right.
blender -b --factory-startup --python gla_arms.py -- <a|b|c> <out folder> <draft|sheet|final> [view...]     views: hero game back left right"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import real; import gla_kit; _own=dict(real.M)
import barracks; _own={**real.M,**_own}; import industry as I; real.M.update(_own)          # the GLA look stays as it is in the other GLA buildings; industry only adds its own new materials
from gla_kit import *; import gla_barracks as B; from gla_barracks import put, at; import gla_hq as H; from gla_hq import canopy, drums
M.update(soot=('mud',(92,76,58),(70,57,43),1,0),brickd=('brick',(150,98,72),(120,76,55),.95,0),sheetm=('rib',(158,146,126),(118,104,84),.65,.3),hot=('emit',(255,120,30),(255,120,30),.5,0),oil=('slab',(78,62,46),(58,46,34),.9,0),pale=('mud',(222,204,170),(200,178,142),.95,0)); kit.MATS[:]=list(M)
PI=math.pi; C=-15; X0,X1,Y0,Y1=-70,72,-50,56
VIEWS=dict(hero=((1,0,33),(176,-286,223),55),game=((1,2,28),(0,-292,278),55),back=((1,0,33),(-172,290,223),55),left=((1,0,33),(-310,-120,205),55),right=((1,0,33),(312,-40,205),55))
light,STEAM=I.light,I.STEAM
# --- walls
def face(x0,x1,y0,y1,z1,i,z0=G):
    """gives points on the sloping sides of a mud block: side, place along it, height"""
    def f(s,u,z): q=i*(z-z0)/(z1-z0)+.15; return dict(F=((u,y0+q,z),(0,-1,0)),B=((u,y1-q,z),(0,1,0)),L=((x0+q,u,z),(-1,0,0)),R=((x1-q,u,z),(1,0,0)))[s]
    return f
def wins(P,f,s,us,zs,w=2.8,h=4.6,mat='wood',frame='mudd'): [shutter(P,*f(s,u,z),w,h,('green' if (i*3+j)%5==2 else mat),frame) for j,z in enumerate(zs) for i,u in enumerate(us)]
def bays(P,f,s,us,z,w=7,h=8): [lookout(P,*f(s,u,z),w,h) for u in us]
def openarch(P,x,y0,y1,w,zs,za,hw,zt,mat='mud',z0=G):
    """thick wall with a wide pointed gate and a raised edge round it"""
    archwall(P,x,y0,y1,z0,hw,zt,w,zs,za,mat); A=archpts(w,z0,zs,za); [bar(P,(x+p[0],y0-.1,p[1]),(x+q[0],y0-.1,q[1]),.6,'mudd') for p,q in zip(A,A[1:])]
def post(P,x,y,h=17,w=3.4):
    """corner post with painted bands, as round the original"""
    adobe(P,(x-w,x+w,y-w,y+w),G,h,.9,.8,.2,top=.8); adobe(P,(x-w-.6,x+w+.6,y-w-.6,y+w+.6),G,G+3,.5,.9,.2,'mudd')
    for a,b,m in ((.42,.54,'team'),(.64,.80,'tile'),(.88,.95,'team')): i=.9*a-.45; prism(P,rect(x-w,x+w,y-w,y+w,i),G+(h-G)*a,rect(x-w,x+w,y-w,y+w,i+.1),G+(h-G)*b,m,.1)
    prism(P,rect(x-w-.2,x+w+.2,y-w-.2,y+w+.2),h,rect(x-w-.2,x+w+.2,y-w-.2,y+w+.2),h+.9,'mudd',.2); prism(P,rect(x-w+.5,x+w-.5,y-w+.5,y+w-.5),h+.9,rect(x-.3,x+.3,y-.3,y+.3),h+4,'mudd',.2)
SCORP=[[(0,-.30,.16),(0,-.10,.18),(0,.08,.14)],[(0,.08,.12),(0,.34,.10),(.05,.58,.09),(.22,.74,.085),(.42,.70,.075),(.52,.54,.06),(.46,.40,.02)]]+[L for k in (1,-1) for L in
  ([(k*.08,-.40,.055),(k*.34,-.42,.055),(k*.50,-.58,.07),(k*.55,-.78,.11)],[(k*.50,-.84,.06),(k*.42,-1.0,.05),(k*.47,-1.12,.012)],[(k*.62,-.84,.06),(k*.72,-.98,.05),(k*.66,-1.12,.012)],*([(k*.12,y,.035),(k*.38,y+.13,.035),(k*.56,y-.05,.018)] for y in (-.26,-.08,.10)))]
def scorpion(P,c,r,u,s=5,mat='mark',t=.14):
    """the sign of the GLA, painted with a round brush. r, u: right and up in the plane; about 2 x s high"""
    c,r,u=V(c),V(r).normalized(),V(u).normalized(); n=r.cross(u)
    for L in SCORP:
        for (a,b,q0),(d,e,q1) in zip(L,L[1:]):
            k=V((d-a,e-b,0)); m=V((-k.y,k.x,0)).normalized(); W=[(x+m.x*q*f,y+m.y*q*f) for x,y,q,f in ((a,b,q0,1),(a,b,q0,-1),(d,e,q1,-1),(d,e,q1,1))]
            for o in (W,[(a+q0*math.cos(w),b+q0*math.sin(w)) for w in (2*PI*i/14 for i in range(14))]): P.loft([[c+(r*x+u*(y+.19))*s+n*(t+h) for x,y in o] for h in (0,.06)],mat=mat,bevel=0)
def sign(P,x,y,z,w=18,h=6.4):
    """board over the gate: old iron sheet with the scorpion"""
    bx(P,x-w/2,x+w/2,y-.35,y+.1,z,z+h,'plate',.08); [bx(P,x-w/2-.3,x+w/2+.3,y-.55,y+.1,q,q+.45,'woodd',.05) for q in (z-.2,z+h-.25)]; [bx(P,x+k*w/2-.3,x+k*w/2+.3,y-.55,y+.1,z,z+h,'woodd',.05) for k in (1,-1)]; scorpion(P,(x,y-.4,z+h*.5),(1,0,0),(0,0,1),h*.45)
# --- roofs of old iron
def vroof(P,x0,x1,y0,y1,z,k=.55,seed=1,ends='sheetm',vents=3,sides=True):
    """curved roof along x, sheet beside sheet, none like the other; patches, ribs, turning vents"""
    r=random.Random(seed); cy=(y0+y1)/2; R=(y1-y0)/2; Q=lambda e,n=22,a=0,b=PI:[(cy-(R+e)*math.cos(t),z+(R+e)*k*math.sin(t)) for t in (a+(b-a)*i/n for i in range(n+1))]; n=round((x1-x0)/5.2)
    for i in range(n): a,b=x0+(x1-x0)*i/n,x0+(x1-x0)*(i+1)/n; e=.16*(i%2); P.front(Q(e+.35)+Q(e)[::-1],a-.12,b+.12,mat=r.choice(('scrap','sheetm','sheetm','scrapb','scrap')),smooth=True)
    for _ in range(round((x1-x0)/9)): x=r.uniform(x0+1,x1-5); a=r.uniform(.35,2.3); P.front(Q(.72,6,a,a+.42)+Q(.5,6,a,a+.42)[::-1],x,x+r.uniform(3,4.6),mat=r.choice(('plate','scrapb','scrap')),smooth=True)
    for x in (x0-.5,x1+.5): P.front(Q(.9)+Q(-.5)[::-1],x-.35,x+.35,mat='rust',smooth=True)
    if sides: [P.front(Q(.05),x-.2,x+.2,mat=ends,bevel=0) for x in (x0+.3,x1-.3)]
    T=z+R*k
    for i in range(vents): x=x0+(x1-x0)*(i+.5)/vents; cyl(P,x,cy,T-.3,1.5,1.8,'rust',1.3,18); P.lathe((x,cy,T+1.5),(0,0,1),[(0,1.2),(.5,2.0),(1.5,2.1),(2.3,1.3),(2.6,.1)],18,mat='scrapb'); [bar(P,(x+1.95*math.cos(t),cy+1.95*math.sin(t),T+1.9),(x+1.6*math.cos(t+.3),cy+1.6*math.sin(t+.3),T+3.6),.16,'rust') for t in (2*PI*j/10 for j in range(10))]
    return T
def leanto(P,x0,x1,y0,y1,z0,z1,seed=1,posts=True):
    """roof of loose iron sheets on poles, from y0 (height z0, open side) to y1 (z1)"""
    r=random.Random(seed); n=round((x1-x0)/4.4)
    for i in range(n): a,b=x0+(x1-x0)*i/n-.15,x0+(x1-x0)*(i+1)/n+.15; e=.14*(i%2); y=y0-r.uniform(0,1.1); z=z0-(y0-y)*(z1-z0)/(y1-y0); P.loft([[(x,y,z+e),(x,y1,z1+e),(x,y1,z1+e+.25),(x,y,z+e+.25)] for x in (a,b)],mat=r.choice(('scrap','sheetm','scrapb','scrap','plate')),bevel=0)
    m=max(2,round((x1-x0)/10)); [beam(P,(x0+(x1-x0)*i/m,y0,z0-.35),(x0+(x1-x0)*i/m,y1,z1-.35),.3,'wood') for i in range(m+1)]; beam(P,(x0-.6,y0+.6,z0-.75),(x1+.6,y0+.6,z0-.75),.38,'woodd'); posts and [pole(P,x0+(x1-x0)*i/m,y0+.6,G,z0-.6,.42) for i in range(m+1)]
# --- power
def stack(P,x,y,z,h,r=3.4,smoke=True,mat='brickd'):
    """tall brick chimney held together with iron bands"""
    R=lambda t:r*(1-.36*t); adobe(P,(x-r*1.5,x+r*1.5,y-r*1.5,y+r*1.5),z,z+5,.5,.6,.15,mat,.5); n=9; [cyl(P,x,y,z+4.5+(h-4.5)*i/n,R(i/n),(h-4.5)/n+.02,'soot' if i==n-1 else mat,R((i+1)/n),28) for i in range(n)]; [hoop(P,(x,y,z+4.5+(h-4.5)*i/n),(0,0,1),[(-.3,R(i/n)+.18),(.3,R(i/n)+.18),(.3,R(i/n)-.2),(-.3,R(i/n)-.2)],28,'rust') for i in range(1,n)]
    for e,q in ((0,.5),(.9,.8),(1.8,.35)): hoop(P,(x,y,z+h+e-.9),(0,0,1),[(0,R(1)+q),(.9,R(1)+q),(.9,R(1)-.6),(0,R(1)-.6)],28,'soot' if e>1 else mat)
    cyl(P,x,y,z+h+1,R(1)-.5,.1,'black',seg=20); [beam(P,(x+k*.7,y-R(0)-.35,z+5),(x+k*.7,y-R(1)-.35,z+h-.4),.13,'rust',5) for k in (1,-1)]; [beam(P,(x-.7,y-R(q/h)-.35,z+q),(x+.7,y-R(q/h)-.35,z+q),.1,'rust',4) for q in (6+1.7*j for j in range(int((h-7)/1.7)))]; smoke and STEAM.append(('smoke',(x,y,z+h+2),R(1)*.8,30,(.42,.40,.38)))
def boiler(P,x,y,z,L=16,r=4):
    """old ship's boiler on brick feet, fire door to the front (-y)"""
    a=V((0,-1,0)); c=V((x,y+L/2,z+r+1.6)); P.lathe(c,a,[(-1,.1),(-.7,r*.6),(0,r),(L,r),(L+.5,r*.9),(L+.55,.1)],32,mat='rust'); [hoop(P,c+a*q,a,[(-.3,r-.1),(-.3,r+.22),(.3,r+.22),(.3,r-.1)],32,'steel') for q in (.5,L*.34,L*.67,L-.5)]; [bx(P,x-r*.8,x+r*.8,y+q-1,y+q+1,z,z+3.2,'brickd',.1) for q in (-L*.3,L*.3)]
    P.lathe(c+a*(L+.5)-V((0,0,r*.3)),a,[(0,r*.42),(.35,r*.42),(.4,r*.3),(.3,r*.28)],20,mat='dsteel'); P.lathe(c+a*(L+.72)-V((0,0,r*.3)),a,[(0,r*.27),(.05,r*.27)],16,mat='hot'); cyl(P,x,y,z+2*r+1.2,1.3,2.6,'steel',seg=16); cyl(P,x,y+L*.3,z+2*r+1.2,.8,1.8,'copper',seg=14); [cyl(P,x+k*r*.5,y-L/2-.62,z+r*1.9,.01,.01,'steel') for k in (1,)]
def pylon(P,x,y,h=34,seed=0):
    """lattice mast with cross arms and insulators; gives back the ends of the arms"""
    lattice(P,x,y,G,h,3.0,.9,7,'rust',.26); E=[]
    for z,w in ((h*.78,6.2),(h*.93,4.6)): bar(P,(x-w,y,z),(x+w,y,z),.32,'rust'); [bar(P,(x+k*w,y,z),(x,y,z+2.4),.18,'rust') for k in (1,-1)]; [cyl(P,x+k*w*.95,y,z-.5*j-.6,.5 if j%2 else .3,.5,'brickd',seg=10) for k in (1,-1) for j in range(4)]; E+=[(x+k*w*.95,y,z-2.2) for k in (-1,1)]
    return E
def tank_(P,x,y,r,h,mat='tan',seed=0):
    """dented oil tank of riveted plates, rust running down, ladder"""
    n=max(2,int(h/4)); [cyl(P,x,y,G+h*i/n,r,h/n-.08,mat if (i+seed)%3 else 'plateb',seg=40) for i in range(n)]; [hoop(P,(x,y,G+h*i/n),(0,0,1),[(-.2,r),(-.2,r+.16),(.2,r+.16),(.2,r)],40,'rust') for i in range(n+1)]; P.lathe((x,y,G+h),(0,0,1),[(0,r+.2),(.3,r+.2),(1.9,1.2),(2.2,.05)],40,mat=mat); cyl(P,x+r*.3,y,G+h+1,1,1.4,'rust',seg=14); ladder(P,x,y-r,G,G+h); bags(P,[(x+(r+2.2)*math.cos(a),y+(r+2.2)*math.sin(a),G) for a in (PI*1.02+PI*.96*i/6 for i in range(7))],2)
# --- work on the tanks
_V={}
def vpart(mod,pick,at_,ang=-PI/2,look='paint'):
    """parts of one of our own vehicles; look: paint (finished, sand), canvas (captured, green), bare (stripped steel)"""
    if mod not in _V: _V[mod]=vehicle(mod,(0,0,0),0)[:2]
    p,n=_V[mod]; return {k:q for k,q in p.items() if pick(k) and len(q.hi.verts)},[look if x in ('paint','red') and look!='paint' else x for x in n],at_,ang
HULL=lambda k:k.startswith(('CHASSIS','TREAD')); TOP=lambda k:k in ('TURRET01','BARREL01'); ALL_=lambda k:HULL(k) or TOP(k); ANY=lambda k:True
def rails(P,a,b,c,axis='x',z=G):
    """worn floor with two rails on sleepers, on which the hulls are pushed from place to place"""
    f=(lambda u0,u1,v0,v1,z0,z1,m,bv=0:bx(P,u0,u1,c+v0,c+v1,z0,z1,m,bv)) if axis=='x' else (lambda u0,u1,v0,v1,z0,z1,m,bv=0:bx(P,c+v0,c+v1,u0,u1,z0,z1,m,bv)); f(a,b,-9.5,9.5,z-.1,z+.1,'oil'); n=round((b-a)/2.6); [f(a+(b-a)*(i+.3)/n,a+(b-a)*(i+.7)/n,-7.6,7.6,z,z+.32,'woodd',.05) for i in range(n)]; [f(a,b,k*5.6-.3,k*5.6+.3,z+.3,z+.9,'steel',.06) for k in (1,-1)]
def trolley(P,x,y,ang=0):
    with put(P,x,y,ang,G+.9): [bx(P,i*6-.7,i*6+.7,-6.6,6.6,.5,1.5,'rust',.08) for i in (1,-1)]; [bx(P,-9,9,k*3.4-.5,k*3.4+.5,.6,1.4,'rust',.08) for k in (1,-1)]; [P.lathe((i*6,k*5.6-.35,.7),(0,1,0),[(0,.95),(.7,.95)],16,mat='dsteel') for i in (1,-1) for k in (1,-1)]
def gantry(P,y0,y1,x,z,at_,drop,w=3.0,e=9.0):
    """home-made crane across y: two A-frames of old rails, lattice beam, trolley with a chain hoist; `drop`: height of what hangs on it"""
    for y in (y0,y1):
        [bar(P,(x+k*e,y,G),(x+k*w*.5,y,z),.8,'rust') for k in (1,-1)]; bar(P,(x-e*.3-1,y,z*.8),(x+e*.3+1,y,z*.8),.5,'rust'); [bx(P,x+k*e-1.3,x+k*e+1.3,y-1.3,y+1.3,G-.1,G+1,'block',.15) for k in (1,-1)]
        bar(P,(x-w*.5-1,y,z),(x+w*.5+1,y,z),.9,'rust')
    [I.truss(P,(x+k*w*.5,y0-1.5,z+.4),(x+k*w*.5,y1+1.5,z+.4),2.6,round((y1-y0)/3.4),.42,'rust') for k in (1,-1)]; n=5; [bar(P,(x-w*.5,y0+(y1-y0)*i/n,z+3),(x+w*.5,y0+(y1-y0)*i/n,z+3),.28,'rust') for i in range(n+1)]
    bx(P,x-w*.5-.6,x+w*.5+.6,at_-1.8,at_+1.8,z+3.2,z+4,'steel',.1); P.lathe((x-1.6,at_,z+5),(1,0,0),[(0,1.3),(.2,1.3),(.2,.9),(3.0,.9),(3.0,1.3),(3.2,1.3)],18,mat='rust'); bx(P,x+1.7,x+3.2,at_-1,at_+1,z+4,z+6,'green',.1); chain(P,(x,at_,z+4.2),drop)
def chain(P,top,drop):
    x,y,z=top; [beam(P,(x+i*.35,y,z),(x+i*.35,y,drop+4.2),.13,'dsteel',6) for i in (1,-1)]; bx(P,x-.8,x+.8,y-.5,y+.5,drop+3.4,drop+5,'yellow' if 'yellow' in M else 'rust',.15); [beam(P,(x,y,drop+3.6),(x+i*2.6,y+j*2.6,drop),.14,'dsteel',6) for i in (1,-1) for j in (1,-1)]
def man(P,x,y,z=G,ang=0,c='khaki',h='mark',bend=0):
    """workman with a wrapped head"""
    with put(P,x,y,ang,z): [cyl(P,k*.42,0,0,.38,2.5,'tarpg',seg=8) for k in (1,-1)]; P.lathe((0,0,2.3),(0,-bend,1),[(0,.78),(1.7,.88),(2.3,.4)],10,mat=c); [beam(P,(k*.9,-bend*1.8,4.3),(k*.7,-1.3-bend*1.6,3.3),.25,c,6) for k in (1,-1)]; P.lathe((0,-bend*2.3,4.6),(0,0,1),[(0,.3),(.3,.5),(.8,.5)],10,mat='wood'); P.lathe((0,-bend*2.3,5.2),(0,0,1),[(-.1,.55),(.25,.72),(.7,.6),(.95,.1)],10,mat=h)
def welder(P,x,y,z,to,w=5200):
    """man at work with the torch: bright point, blue light"""
    a=math.atan2(to[1]-y,to[0]-x)+PI/2; man(P,x,y,z,a,'woodd','dsteel',.25); d=(V(to)-V((x,y,z+3.3))).normalized(); beam(P,V((x,y,z+3.4))+d*1.2,V(to),.15,'dsteel',6); P.lathe(V(to)-V((0,0,.35)),(0,0,1),[(0,.05),(.35,.38),(.7,.05)],10,mat='spark'); light(*(V(to)+V((0,0,1.2))),w,(.55,.75,1),.6); [cyl(P,x+1.6+1.1*i,y+1.2,z,.5,3.6,m,seg=12) for i,m in enumerate(('red','scrapb'))]
def heap(P,x,y,rx,ry,h,seed=1,n=26):
    """scrap: a low mound with plates, beams, wheels, gun barrels sticking out"""
    r=random.Random(seed); R=[[V((x+rx*q*math.cos(t)*(1+.14*math.sin(3*t+seed)),y+ry*q*math.sin(t)*(1+.14*math.sin(3*t+seed)),G+h*e)) for t in (2*PI*i/26 for i in range(26))] for q,e in ((1,-.03),(.8,.24),(.5,.56),(.12,.72))]; P.loft(R,mat='plate',smooth=True,bevel=0)
    for i in range(n):
        t=r.uniform(0,2*PI); q=math.sqrt(r.random())*.86; c=V((x+rx*q*math.cos(t),y+ry*q*math.sin(t),G+h*.72*(1-q)+.5)); e=lambda s:V((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-s,s))).normalized(); k=i%5
        if k in (0,1): u=e(.25); v=u.cross(V((r.uniform(-.3,.3),r.uniform(-.3,.3),1))).normalized(); w_=u.cross(v)*.18; a,b=r.uniform(1.8,3.2),r.uniform(1.3,2.2); P.loft([[c+u*i_*a+v*j*b+w_*s for i_,j in ((-1,-1),(1,-1),(1,1),(-1,1))] for s in (-1,1)],mat=('rust','scrapb','green','scrap','steel')[i%5 if k else (i//5)%5],bevel=.05)
        elif k==2: u=e(.5); bar(P,c-u*3.4,c+u*3.4,.5,'rust')
        elif k==3: u=e(.5); P.lathe(c,u,[(0,.5),(0,1.7),(.8,1.7),(.8,.5),(1,.1)],16,mat='dsteel')
        else: u=e(.35); beam(P,c-u*3.2,c+u*3.2,r.uniform(.35,.6),('steel','rust')[i%2],10)
def plates(P,x,y,n=5,w=8,d=5.4,ang=0,z=G):
    r=random.Random(int(x*7+y))
    with put(P,x,y,ang,z): [bx(P,k*w*.3-.4,k*w*.3+.4,-d/2,d/2,0,.5,'woodd',0) for k in (1,-1)]; [bx(P,-w/2+r.uniform(-.4,.4),w/2+r.uniform(-.4,.4),-d/2+r.uniform(-.3,.3),d/2+r.uniform(-.3,.3),.5+.6*i,1.0+.6*i,('rust','steel','plate')[i%3],.04) for i in range(n)]
def barrels(P,x,y,n=4,L=15,ang=0,z=G):
    with put(P,x,y,ang,z): [bx(P,i-.3,i+.3,-n*.8,n*.8,0,2.4,'woodd',.05) for i in (-L*.3,L*.3)]; [(beam(P,(-L/2,(j-(n-1)/2)*1.5,2.9),(L/2,(j-(n-1)/2)*1.5,2.9),.42,'steel',12),beam(P,(L*.12,(j-(n-1)/2)*1.5,2.9),(L*.26,(j-(n-1)/2)*1.5,2.9),.66,'khaki',12)) for j in range(n)]
def bench(P,w=8):
    """work bench with vice, tools and a tool wall, front to -y"""
    bx(P,-w/2,w/2,-1.6,1.4,2.9,3.3,'wood',.05); [bx(P,i*(w/2-.5)-.25,i*(w/2-.5)+.25,j*1.1-.25,j*1.1+.25,0,2.9,'woodd',0) for i in (1,-1) for j in (1,-1)]; bx(P,-w/2,w/2,1.4,1.7,3.3,7.6,'woodd',.05); r=random.Random(5); [bx(P,-w/2+.6+i*(w-1.2)/7-.14,-w/2+.6+i*(w-1.2)/7+.14,1.2,1.4,4.2,4.2+r.uniform(1,2.6),('steel','red','rust')[i%3],0) for i in range(8)]; bx(P,-w*.3,-w*.3+1.4,-1,0,3.3,4.5,'steel',.1); bx(P,w*.1,w*.1+2.2,-.9,.4,3.3,4.3,'green',.1); cyl(P,w*.4,-.4,3.3,.5,1.2,'rust',seg=12)
def shop(P,w=32,d=11,h=12):
    """the dealer's stall, as in front of the original: iron roof with the scorpion on poles; rockets, crates, guns below. Front to -y"""
    U=B.U; n=round(w/4)
    for i in range(n): a,b=-w/2+w*i/n-.1,-w/2+w*(i+1)/n+.1; e=.12*(i%2); m=('scrapb','scrapb','scrap','scrapb','scrapb')[i%5]; P.loft([[(x,-d/2-.8,h-2.6+e),(x,0,h+1.6+e),(x,d/2+.8,h-2.6+e),(x,d/2+.8,h-2.35+e),(x,0,h+1.9+e),(x,-d/2-.8,h-2.35+e)] for x in (a,b)],mat=m,bevel=0)
    s=V((0,d/2+.8,4.2)).normalized(); [scorpion(P,(k*w*.25,-d/4-.4,h-.35),(1,0,0),s,3.3,'mark',.45) for k in (1,-1)]; [pole(P,x,y,0,h-2.2,.4) for x in (-w/2+.8,0,w/2-.8) for y in (-d/2,d/2)]; [beam(P,(-w/2,y,h-2.7),(w/2,y,h-2.7),.34,'woodd') for y in (-d/2,d/2)]; beam(P,(-w/2,0,h+1.3),(w/2,0,h+1.3),.34,'woodd')
    at(P,-w*.38,d/2-1.5,0,0,U.rack,6.4,5,6.0,'rifle'); at(P,-w*.15,d/2-1.5,0,0,U.rack,5.6,4,6.0,'mg'); [B.rpg(P,(w*(.02+.045*i),d/2-1.6,2.9),(.03,.15,1)) for i in range(5)]; at(P,w*.34,d/2-2.2,0,0,crate,0,0,0,7,3.4,3.2,0,'green'); at(P,w*.34,d/2-2.2,0,3.3,crate,0,0,0,5.4,3,2.4,0,'green'); at(P,-w*.3,-d*.2,0,0,U.table,8,3.4,3.1,'rifle','rug'); at(P,w*.28,-d*.24,.06,0,crate,0,0,0,7.4,2.8,2.2); [B.rpg(P,(w*.28,-d*.24-.8+.8*i,2.5),(1,.06,0),5) for i in range(3)]; man(P,0,-d*.05,0,0,'tarpt'); man(P,-w*.12,-d/2-1.2,0,PI,'tan','rug')
def wreck(P,x,y,ang=0,s=1): at(P,x,y,ang,G,B.hulk,s=s)
def worklamp(P,x,y,z=G,h=11): beam(P,(x,y,z),(x,y,z+h),.25,'rust',8); bar(P,(x-1.6,y,z+h),(x+1.6,y,z+h),.25,'rust'); [(bx(P,x+k*1.2-.7,x+k*1.2+.7,y-.9,y-.1,z+h-1.1,z+h-.1,'dsteel',.08),bx(P,x+k*1.2-.5,x+k*1.2+.5,y-.98,y-.9,z+h-.95,z+h-.25,'lamp',0)) for k in (1,-1)]
def refinery(P,cs,fl=None):
    """small home-made refinery: columns, pipes between them, flare"""
    [I.column_(P,x,y,h,r,m) for x,y,h,r,m in cs]; [path(P,[(a[0],a[1],G+min(a[2],b[2])*q),(b[0],b[1],G+min(a[2],b[2])*q)],.5,m,10) for a,b in zip(cs,cs[1:]) for q,m in ((.45,'rust'),(.72,'copper'))]; fl and I.flare(P,*fl)
def yardwall(P,front=(),h=9.5):
    awall(P,(X0+2,Y1-2),(X1-2,Y1-2),h+3,3.6); awall(P,(X0+2,Y0+4),(X0+2,Y1-4),h+2,3.6); awall(P,(X1-2,Y1-4),(X1-2,Y0+5),h-1,3.4,sag=1.5); merlons(P,(X1-2,Y0+8,0),(X1-2,Y1-10,0),G+h-1.3,11,2.2,2.4); merlons(P,(X0+2,Y1-8,0),(X0+2,Y0+10,0),G+h+1.7,11,2.2,2.4); merlons(P,(X0+10,Y1-2,0),(X1-10,Y1-2,0),G+h+2.7,19,2.3,2.5); [adobe(P,(x-1.6,x+1.6,Y1-3,Y1+1.4),G,G+h+1.5,.8,.7,.2,'mud',.8) for x in (-44,-20,4,28,50)]; [post(P,x,Y1-3,15,3) for x in (X0+3,X1-3)]; [awall(P,(a,Y0+2),(b,Y0+2),z,3.2,sag=1.0) for a,b,z in front]
def start(): P=P_(); base(P,rect(X0,X1,Y0,Y1),skirt=4); return P
def gatetower(P,x0,x1,y0,y1,top,w=12,zs=13,za=25):
    """gate block: wide pointed gate between two sloping towers, lit way in, tiles, wooden bays, the sign"""
    a,b=C-w-1,C+w+1; T=top+7
    for u,v in ((x0,a),(b,x1)): adobe(P,(u,v,y0,y1),G,T,1.2,1.2,.35,top=.8); adobe(P,(u-1,v+1,y0-1,y0+6),G,G+4.5,1,1.2,.3,'mudd')
    openarch(P,C,y0+3,y0+6,w,zs,za,w+2.5,top); bx(P,a,b,y0+6,y1-1,za+2.5,top-.2,'mudroof',0); bx(P,a-1,b+1,y1-4,y1-1,G,top,'soot',0); adobe(P,(a-.5,b+.5,y1-5,y1+.2),G,top,.3,1,.3); wins(P,face(a-.5,b+.5,y1-5,y1+.2,top,.3),'B',(C-8,C,C+8),(8,18,28),2.8,5); adobe(P,(a-.6,b+.6,y0+2.6,y0+5),top-1,top+2.6,.1,.6,.15,'mud',.6); [merlons(P,(a+1,y,0),(b-1,y,0),top+2.6,6) for y in (y0+3.8,)]; adobe(P,(a-.6,b+.6,y1-3,y1),top-1,top+2.6,.1,.6,.15,'mud',.6)
    bx(P,C-w,C+w,y0+2.6,y0+3.2,za+1.8,za+5.6,'tile',.05); [bx(P,C-w-.4,C+w+.4,y0+2.4,y0+3.2,z,z+.7,'mudd',.08) for z in (za+1.1,za+5.6)]; bx(P,C-w,C+w,y0+2.5,y0+3.2,top-2.2,top-.6,'team',.06); [light(C,y0+12+k*12,20,26000,(1,.72,.42),3) for k in (0,1)]
    for u,v in ((x0,a),(b,x1)):
        bx(P,u+2.4,v-2.4,y0+2.4,y1-2.4,T-.4,T+.1,'mudroof',0); [adobe(P,e,T-1,T+2.9,.1,.6,.18,'mud',.6,.5) for e in ((u+1.2,v-1.2,y0+1.2,y0+3),(u+1.2,v-1.2,y1-3,y1-1.2),(u+1.2,u+3,y0+1.2,y1-1.2),(v-3,v-1.2,y0+1.2,y1-1.2))]; [adobe(P,(min(a_,a_+p*3.6),max(a_,a_+p*3.6),min(b_,b_+e*3.6),max(b_,b_+e*3.6)),T-1,T+6.4,.5,.6,.15,'mud',.9) for a_,p in ((u+1.2,1),(v-1.2,-1)) for b_,e in ((y0+1.2,1),(y1-1.2,-1))]
        q=1.2*(T-9-G)/(T-G); prism(P,rect(u,v,y0,y1,q-.25),T-9,rect(u,v,y0,y1,q-.15),T-6.6,'team',.1); m=(u+v)/2; merlons(P,(u+2,y0+6,0),(u+2,y1-6,0),T+2.9,6,2.4,2.4); merlons(P,(v-2,y0+6,0),(v-2,y1-6,0),T+2.9,6,2.4,2.4)
        for s in 'FB': wins(P,face(u,v,y0,y1,T,1.2),s,(m,),(9,19,29),2.6,4.6)
    bx(P,C-w-.5,C+w+.5,y0-3,y0+4,G-.5,G+.35,'oil',0)
    return top
def domehouse(P,x,y,z,R,hd,m=16):
    """drum with windows, tiles and the beaten copper dome that the other GLA buildings have"""
    o=lambda r,n=16:[(x+r*math.cos(t),y+r*math.sin(t)) for t in (2*PI*(i+.5)/n for i in range(n))]; prism(P,o(R+.7),z-.3,o(R+.4),z+1.2,'mudd',.2); prism(P,o(R),z+1,o(R-.2),z+7,'mud',.15); prism(P,o(R+.12),z+5,o(R+.1),z+7,'tile',.08); prism(P,o(R+.9),z+7,o(R+1),z+7.9,'team',.12); prism(P,o(R+.5),z+7.9,o(R+.1),z+8.5,'mudd',.12); [shutter(P,V((x,y,z+1.8))+V((math.cos(t),math.sin(t),0))*(R*math.cos(PI/16)-.15),(math.cos(t),math.sin(t),0),1.9,2.6) for t in (2*PI*(i+1)/16 for i in range(0,16,2))]; melon(P,(x,y,z+8.4),R*.95,hd,20,bulge=.03,sub=5); spire(P,(x,y,z+8.4+hd*1.02),R*.055)
# ---------------------------------------------------------------- the three designs
def a():
    """A: the fortress works. Gate tower with the dome, the line runs open along the front beside it, two-storey workshop under a curved iron roof, brick chimneys and refinery behind"""
    P=start(); yardwall(P,((-50,-36,8),(6,26,6.4))); cars=[]
    x0,x1,y0,y1=-40,10,-24,20; top=gatetower(P,x0,x1,y0,y1,38)
    f=face(x0,x1,y0,y1,45,1.2); wins(P,f,'L',(-16,-5,7),(9,19,29)); bays(P,f,'L',(1,),30,8,8); wins(P,f,'R',(-16,-6,6),(31,),2.6,4.2); [lookout(P,(C+k*8.6,y0+3,31.4),(0,-1,0),6.4,6.6,2.6) for k in (1,-1)]; sign(P,C,y0+2.9,31.2,8.6,5.6); toron(P,x0,x1,y0,y1,G,45,1.2,(41,),'LRB',9); [banner(P,u-1.9,u+1.9,y0+.75,17,33) for u in (-34.4,4.2)]
    domehouse(P,C,2,top+.2,11,14.6); [muddome(P,x,y,top+.2,2.6) for x,y in ((-36,14),(6,14))]; canopy(P,-37.4,-31,-20,-9,45,(9.4,9.4,8,8),'tarp',2.0,1); speakers(P,-34,0,52,(-1.3,-.2)); beam(P,(-34,0,45),(-34,0,52),.25,'steel'); flagp(P,4.4,16,45,20,11,6.6); gdish(P,(4.4,-13,50),3.4,(.4,-.7,.6)); cyl(P,4.4,-12.4,45,.35,4.6,'steel',seg=10); watertank(P,4.4,4,45,2.3,4.6); [at(P,-34.4,y,.1,45,crate,0,0,0,3.6,3,2.4,0,m) for y,m in ((8,'green'),(12,'wood'))]
    cars+=[vpart('glatank',ALL_,(C,-31,G))]
    # the line: captured tank, stripped hull, new turret on the crane
    rails(P,11,70,-10); leanto(P,46,69.5,-12,3,23,27,3,False); [pole(P,x,-12,G,22.6,.5) for x in (46.5,57.5,69)]; gantry(P,-22,1.5,25,28,-10,21.4); [trolley(P,x,-10) for x in (25,54)]; cars+=[vpart('glatank',HULL,(25,-10,G+2.3),PI,'bare'),vpart('glatank',TOP,(25,-10,G+13.4),PI),vpart('crusader',HULL,(54.5,-10,G+2.3),PI,'canvas')]
    welder(P,17,-20.5,G,(18.6,-18.6,6)); welder(P,33,1.6,G,(31.6,-.8,7)); welder(P,47,-21.4,G,(48.4,-19.6,6)); man(P,38.5,-20,G,.5); man(P,20,-24,G,2.6,'tan','rug'); man(P,62,-22.6,G,-.6,'tarpg')
    canopy(P,12.5,22,-30,-17.6,G,(12,12,12,12),'tarp',2.0,2)
    # workshop, two storeys: open arches below, windows and bays above, curved iron roof
    wx0,wx1,wy0,wy1=10,69,3.5,31; W=34; [openarch(P,20+16.6*i,wy0,wy0+3,5.6,9,16,8.3,20) for i in range(3)]; bx(P,wx0,wx1,wy0+9,wy0+9.5,G,20,'soot',0); [light(20+16.6*i,wy0+5.5,9,9000,(1,.62,.3),2) for i in range(3)]; [at(P,20+16.6*i,wy0+7.4,0,G,bench,8.4) for i in range(3)]; adobe(P,(wx0,wx1,wy0+9,wy1),G,20.4,.2,1.2,.4); adobe(P,(wx0+.3,wx1-.2,wy0+.4,wy1-.2),19.6,W,.8,1.2,.4); adobe(P,(wx0,wx1+.3,wy0-.6,wy1+.3),19.4,21.4,.2,.8,.2,'mudd'); bx(P,60.5,wx1,wy0,wy1-1,G,20,'mud',.3)
    f=face(wx0+.3,wx1-.2,wy0+.4,wy1-.2,W,.8,19.6); wins(P,f,'F',(15,24,45,54),(23.6,),3.2,5.6); bays(P,f,'F',(34.5,63),22.6,8,8.6); wins(P,f,'R',(10,24),(23.6,),3.2,5.6); wins(P,f,'B',(16,27,38,49,60),(23.6,),3.2,5.6); wins(P,face(wx0,wx1,wy0,wy1,20.4,.2),'B',(20,42,62),(7,),3.2,5.6); wins(P,((lambda s,u,z:((69.0,u,z),(1,0,0)))),'R',(9,24),(7,),3.2,5.6); prism(P,rect(wx0,wx1,wy0,wy1,.9),W-2.2,rect(wx0,wx1,wy0,wy1,.95),W-.6,'team',.1)
    T=vroof(P,wx0+1.4,wx1-1.4,wy0+1.6,wy1-1.4,W,.62,5,'sheetm',4); [adobe(P,(u-2.3,u+2.3,v-2.3,v+2.3),W-3,W+5.6,.5,.8,.2,'mud',1) for u in (wx0+2.4,wx1-2.4) for v in (wy0+2.4,wy1-2.4)]
    # power: boiler house, three chimneys, refinery, flare
    hall(P,8,56,34,53,15,.7,horn=2.4,teeth=6); [stack(P,x,44,14.5,46-3*k,3.5) for k,x in enumerate((16,32,48))]; [I.duct(P,[(x+6,44,16.4),(x+6,39,16.4)],1.6,'rust') for x in (16,32)]; refinery(P,((62,46,46,2.9,'rust'),(62,37,36,2.4,'copper')),(-61,44,74)); I.pipes(P,[(58,33,10),(58,50,10)],3,.6,mats=('rust','copper','rust'))
    tank_(P,-52,26,9.5,15,'tan',1); tank_(P,-36,40,8,12,'plateb',2); [at(P,x,40,PI/2,G,generator,0,0,0) for x in (-18,-7)]; E=pylon(P,-26,29,38); [cable(P,e,(-14,40,9),3) for e in E]; drums(P,-22,48); drums(P,0,26); watertank(P,1,30,G,3.2,6)
    # scrap yard at the left, watch tower at its corner
    heap(P,-54,-8,10.5,9,8.5,3,34); wreck(P,-54,-26,.5,.95); tyres(P,-44,-30,G,4); tyres(P,-47.6,-33,G,3,2); plates(P,-46,8,6); zt,q=tower(P,-69,-53,-49,-34,G,26,1.6); toron(P,-69,-53,-49,-34,G,26,1.6,(22,),'FRBL',4); f=face(-69,-53,-49,-34,26,1.6); [wins(P,f,s,(u,),(8,15),2.3,4) for s,u in (('F',-61),('R',-41.5),('L',-41.5),('B',-61))]; canopy(P,q[0]+1,q[1]-1,q[2]+1,q[3]-1,zt,(8.6,8.6,7,7),'tarp',2.2,1); prism(P,rect(-69,-53,-49,-34,.95),17.8,rect(-69,-53,-49,-34,1.05),19.6,'team',.1)
    # the dealer's stall, small things
    at(P,49,-41,0,G,shop,36,11.5,12.5); post(P,67.5,-46.5); post(P,-31,-46.5); post(P,3,-46.5,9.5,2.8); [plates(P,x,y,n,a_) for x,y,n,a_ in ((12.5,-41,6,.1),)]; barrels(P,24,-33.5,4,15,.06); drums(P,67,-28); worklamp(P,40,-28); bunting(P,(-31,-46.5,19),(-35,-23,30),2,9); [hedgehog(P,x,-53,.6,3,t) for x,t in ((12,.3),(20,1.2))]
    return P,cars
def b():
    """B: the foundry. Scrap goes up the hoist into a brick furnace and comes out as armour; the line runs from the back to the gate under three mud-brick vaults"""
    P=start(); yardwall(P,((-50,-34,8),(8,22,6.4))); cars=[]
    # three vaulted halls, open at the front; the first one is the line
    def nubian(x0,x1,y0,y1,zs,k,seed,rings=True):
        cx=(x0+x1)/2; R=(x1-x0)/2; Q=lambda e,a=0,b_=PI,n=24:[(cx+(R+e)*math.cos(t),zs+(R+e)*k*math.sin(t)) for t in (a+(b_-a)*i/n for i in range(n+1))]; [adobe(P,(min(u,u+s*3.4),max(u,u+s*3.4),y0,y1),G,zs+1,.3,.8,.25) for u,s in ((x0,1),(x1,-1))]; n=round((y1-y0)/6)
        for i in range(n): u,v=y0+(y1-y0)*i/n,y0+(y1-y0)*(i+1)/n; P.side(Q(0)+Q(-2)[::-1],u,v+.02,mat='mud',smooth=True); i and P.side(Q(.55)+Q(-.2)[::-1],u-.8,u+.8,mat='mudd',smooth=True)
        for u in (y0-.5,y1-1): P.side(Q(1.1)+Q(-2.2)[::-1],u,u+1.6,mat='mudd',smooth=True)
        return zs+R*k
    L0,L1=-37,7; z1=nubian(L0,L1,-14,50,17,.92,1); z2=nubian(10,39,8,50,13,.9,2); z3=nubian(42,69,8,50,13,.9,3)
    bx(P,L0+2,L1-2,48,49.5,G,18,'mud',0); P.side([(C+20*math.cos(t),17+18*math.sin(t)) for t in (PI*i/20 for i in range(21))],48,49.4,mat='mud',bevel=0); [shutter(P,(x,49.4,z),(0,1,0),3.4,5) for x in (-28,C,-2) for z in (8,)]; [shutter(P,(x,49.4,21),(0,1,0),3.4,5) for x in (-22,-8)]
    for a_,b_ in ((10,39),(42,69)):
        m=(a_+b_)/2; R=(b_-a_)/2-2
        for y,d in ((12,-1),(47.6,1)): P.side([(m+R*math.cos(t),13+R*.9*math.sin(t)) for t in (PI*i/20 for i in range(21))],y,y+1,mat='brick',bevel=0)
        bx(P,a_+3,m-6,12,13,G,13.2,'brick',0); bx(P,m+6,b_-3,12,13,G,13.2,'brick',0); bx(P,a_+3,b_-3,47.4,48.6,G,13.2,'brick',0); bx(P,m-6.4,m+6.4,18,19,G,14,'soot',0); bar(P,(m-6.4,12,13.2),(m+6.4,12,13.2),.9,'woodd'); [shutter(P,(m+k*6,12.1,15.6),(0,-1,0),2.6,4) for k in (1,-1)]; light(m,15,9,11000,(1,.6,.28),2); at(P,m-2,16,0,G,bench,7); [shutter(P,(m+k*6,48.5,8),(0,1,0),3,5) for k in (1,-1)]
    # gate arch of the first vault
    openarch(P,C,-15.5,-12,13,15,27,22.5,17.5); P.side([(C+22.4*math.cos(t),17.4+20.6*math.sin(t)) for t in (PI*i/24 for i in range(25))]+[(C+p,z) for p,z in archpts(13,17.4,17.4,27.4)[1:-1]],-15.5,-12,mat='mud',bevel=.1); [light(C,y,22,30000,(1,.74,.45),3) for y in (0,26)]
    for s in (1,-1): x=C+s*25; adobe(P,(x-5,x+5,-20,-6),G,42,1.2,1.0,.3,top=.9); adobe(P,(x-6,x+6,-21,-5),G,5,.9,1.1,.3,'mudd'); f=face(x-5,x+5,-20,-6,42,1.2); wins(P,f,'F',(x,),(8,18),2.4,4.4); wins(P,f,'R' if s>0 else 'L',(-13,),(8,18,28),2.4,4.4); banner(P,x-1.9,x+1.9,-19.2,23.5,33.5); [prism(P,rect(x-5,x+5,-20,-6,q-.25),u,rect(x-5,x+5,-20,-6,q-.15),v,m,.1) for q,u,v,m in ((.98,34.4,36,'team'),(1.05,36.4,39,'tile'))]; melon(P,(x,-13,42.2),4.2,6.4,16,bulge=.04,sub=5); cyl(P,x,-13,41.4,4.3,1,'mudd',seg=28); spire(P,(x,-13,48.6),.3)
    sign(P,C,-15.8,30.2,15,6.2); rails(P,-46,46,C,'y')
    with put(P,C,-26,PI/2,0): gantry(P,-17,17,0,31,0,22.4)
    cars+=[vpart('glatank',ALL_,(C,-56,G)),vpart('glatank',HULL,(C,-24,G+2.3),-PI/2,'bare'),vpart('glatank',TOP,(C,-26,G+14.6),-PI/2),vpart('glatank',HULL,(C,4,G+2.3),-PI/2,'bare')]; [trolley(P,C,y,PI/2) for y in (-24,4)]; welder(P,-4.6,-21,G,(-6.6,-22.4,6)); welder(P,-26,-29,G,(-23.6,-28,6)); man(P,-3,-34,G,2.2); man(P,-28,-40,G,.6,'tan','rug')
    # furnace tower with hoist, hot iron running out, two bottle kilns
    fx,fy=33,-7; adobe(P,(fx-9,fx+9,fy-9,fy+9),G,24,1.6,1.0,.3,'brickd',.5); adobe(P,(fx-7,fx+7,fy-7,fy+7),23.6,42,1.6,.9,.25,'brickd',.5); [prism(P,rect(fx-9.1+e,fx+9.1-e,fy-9.1+e,fy+9.1-e),z,rect(fx-9.1+e,fx+9.1-e,fy-9.1+e,fy+9.1-e),z+.9,'rust',.08) for z,e in ((6,.3),(13,.8),(20,1.35),(29,2.5),(35,3.1))]; adobe(P,(fx-7.4,fx+7.4,fy-7.4,fy+7.4),41,44,.2,.7,.2,'mudd'); cyl(P,fx,fy,43.8,4.2,7,'brickd',3.4,28); hoop(P,(fx,fy,50.6),(0,0,1),[(0,3.9),(1.2,3.9),(1.2,2.7),(0,2.7)],28,'soot'); cyl(P,fx,fy,50.4,2.7,.5,'hot',seg=20); light(fx,fy,55,16000,(1,.5,.16),2); STEAM.append(('smoke',(fx,fy,52.5),3.2,34,(.40,.36,.32)))
    A=archpts(3.2,G,6,9.6); bx(P,fx-4.6,fx+4.6,fy-10.2,fy-8,G,11.6,'brickd',.2); P.loft([[(fx+p,y,z) for p,z in A] for y in (fy-10.5,fy-10.2)],mat='soot',bevel=0); P.loft([[(fx+p*.7,y,1+(z-1)*.62) for p,z in A] for y in (fy-10.7,fy-10.4)],mat='hot',bevel=0); light(fx,fy-14,6,15000,(1,.45,.12),2)
    bx(P,fx-1.7,fx+1.7,fy-24,fy-10,G,G+1.5,'brick',.1); bx(P,fx-.9,fx+.9,fy-24,fy-10,G+1.4,G+1.62,'hot',0); [(bx(P,fx+k*7-4.2,fx+k*7+4.2,fy-24.5+j*6.2,fy-19.6+j*6.2,G,G+1.3,'brick',.1),bx(P,fx+k*7-3.5,fx+k*7+3.5,fy-23.8+j*6.2,fy-20.3+j*6.2,G+1.2,G+1.42,'hot' if (k,j) in ((1,0),(-1,0)) else 'steel',0)) for k in (1,-1) for j in (0,1)]; light(fx,fy-20,8,9000,(1,.45,.12),3); man(P,fx+13.4,fy-19,G,-1.4,'woodd','tan'); man(P,fx-13,fy-15,G,1.6,'woodd','tan')
    h0,h1=V((66,-9,G+3)),V((fx+7,-9+1,44)); [bar(P,h0+V((0,k*2,0)),h1+V((0,k*2,0)),.6,'rust') for k in (1,-1)]; n=12; [bar(P,h0.lerp(h1,i/n)+V((0,-2,0)),h0.lerp(h1,i/n)+V((0,2,0)),.3,'rust') for i in range(n+1)]; [(bar(P,(h0.lerp(h1,t)+V((0,k*2,0))),(h0.lerp(h1,t).x,h0.y+k*2.6,G),.5,'rust')) for t in (.3,.58,.82) for k in (1,-1)]; [bar(P,(h0.lerp(h1,t).x,h0.y-2.6,G),h0.lerp(h1,t)+V((0,2,0)),.25,'rust') for t in (.3,.58,.82)]; q=h0.lerp(h1,.46); P.loft([[q+V((-2.6,k*1.8,.4)),q+V((2.6,k*1.8,-2.6)),q+V((3.4,k*1.8,0)),q+V((-1.6,k*1.8,3.2))] for k in (1,-1)],mat='plate',bevel=.1); bx(P,fx+2,fx+8,-11.4,-4.6,44,49.5,'scrap',.1); heap(P,62,-9,8,10,7.5,5,30)
    x,y,s=54,-25,.86; P.lathe((x,y,G),(0,0,1),[(z*s,w*s) for z,w in ((0,8.4),(2,8.6),(8,8.5),(14,7.6),(20,5.8),(26,4.1),(32,3.3),(36,3.2),(36,2.2),(35,2.1))],40,mat='brickd'); [hoop(P,(x,y,G+z*s),(0,0,1),[(0,w*s-.2),(0,w*s+.2),(.5,w*s+.2),(.5,w*s-.2)],40,'rust') for z,w in ((6,8.55),(12,8.0),(18,6.45),(24,4.7),(30,3.55))]; bx(P,x-3,x+3,y-8.9*s,y-6*s,G,8.4,'brickd',.2); P.loft([[(x+p*.62,yy,z*.72+.3) for p,z in archpts(3.2,G,6,9.6)] for yy in (y-9.3*s,y-8.8*s)],mat='soot',bevel=0); P.loft([[(x+p*.4,yy,z*.42+.6) for p,z in archpts(3.2,G,6,9.6)] for yy in (y-9.5*s,y-9.2*s)],mat='hot',bevel=0); STEAM.append(('smoke',(x,y,G+36*s),2.2,24,(.42,.38,.34)))
    # power on the left: engine house with the great chimney, boilers; oil
    hall(P,-68,-41,22,50,18,.9,horn=3,teeth=6); f=face(-68,-41,22,50,18,.9); wins(P,f,'F',(-61,-48),(8,),3,5); wins(P,f,'L',(29,36,43),(8,),3,5); wins(P,f,'B',(-61,-48),(8,),3,5); stack(P,-55,38,17,58,4.6); [boiler(P,x,10,G,16,3.6) for x in (-62,-52)]; I.pipes(P,[(-62,15,13),(-62,26,13)],1,.9,legs=False,mats=('rust',)); I.pipes(P,[(-52,15,13),(-52,26,13)],1,.9,legs=False,mats=('copper',)); leanto(P,-68,-45,1,20,14,17,8)
    tank_(P,-58,-16,8.6,13,'tan',1); tank_(P,-58,-36,7.4,11,'plateb',2); drums(P,-45,-28); E=pylon(P,-46,-42,32)
    watertank(P,24,42,z2-1,3,5.6); gdish(P,(55,36,z3+5),3.6,(.4,-.7,.6)); cyl(P,55,36.6,z3-1,.35,5,'steel',seg=10); [(cyl(P,x,y,z-1.2,1.7,2.8,'mudd',1.4,18),cyl(P,x,y,z+1.6,1.9,.5,'mudd',seg=18)) for x,y,z in ((C,10,z1),(C,24,z1),(C,38,z1),(24.5,20,z2),(24.5,31,z2),(55.5,20,z3))]
    at(P,54,-42.5,0,G,shop,30,10.5,11.5); post(P,67.5,-46.5); post(P,-32,-46.5); post(P,4,-46.5,9.5,2.8); plates(P,14,-26,7,0); barrels(P,13.5,-37,4,14,0); plates(P,14,-17,4,.1); I.flare(P,66,44,70); I.column_(P,-44,-6,38,2.6,'rust'); man(P,20,-31,G,1.2,'tarpg'); flagp(P,8,-9,44,22,10,6); worklamp(P,23,-39)
    return P,cars
def c():
    """C: the bazaar of war. Two tall mud-brick tower houses over an open yard; a great ship's crane in the middle lifts turrets from deck to deck of a works built of scrap, containers and cloth"""
    P=start(); yardwall(P,((-52,-34,8),(4,20,6.4))); cars=[]
    def house(x0,x1,y0,y1,z1,floors,i,sides,seed=1,white=True):
        """tower house: floors with whitewashed windows, bands of bricks, crown"""
        adobe(P,(x0,x1,y0,y1),G,z1,i,1.3,.35,top=.6); adobe(P,(x0-.8,x1+.8,y0-.8,y1+.8),G,5,.8,1.4,.3,'block'); f=face(x0,x1,y0,y1,z1,i); h=(z1-G)/floors
        for k in range(floors):
            z=G+h*k; k and [prism(P,rect(x0,x1,y0,y1,i*(z-G)/(z1-G)-.3),z-.5,rect(x0,x1,y0,y1,i*(z-G)/(z1-G)-.2),z+.5,'pale',.08)]
            for s in sides: a_,b_=(x0,x1) if s in 'FB' else (y0,y1); n=max(2,round((b_-a_-3)/5.6)); wins(P,f,s,[a_+2+(b_-a_-4)*(j+.5)/n for j in range(n)],(z+h*.34,),2.5,h*.42,'wood','pale' if k else 'mudd')
        a_,b_,c_,d_=x0+i,x1-i,y0+i,y1-i; [adobe(P,q,z1-1,z1+2.4,.1,.5,.14,'pale',.5,.4) for q in ((a_,b_,c_,c_+1.6),(a_,b_,d_-1.6,d_),(a_,a_+1.6,c_,d_),(b_-1.6,b_,c_,d_))]; [adobe(P,(min(u,u+p*3.4),max(u,u+p*3.4),min(v,v+q*3.4),max(v,v+q*3.4)),z1-1,z1+6,.4,.6,.15,'pale',.9) for u,p in ((a_,1),(b_,-1)) for v,q in ((c_,1),(d_,-1))]; bx(P,a_+1,b_-1,c_+1,d_-1,z1-.2,z1+.2,'mudroof',0); return z1+.2,f
    # gate house at the left: two towers, bridge of wood between them, tank drives out below
    zl,f1=house(-46,-28.5,-22,8,48,5,2.0,'FLB'); zr,f2=house(-1.5,16,-22,8,40,4,1.8,'FRB'); openarch(P,C,-17,-13.5,12,13,24,14.6,28); bx(P,-29,-1,-13.5,7,26,28,'mudroof',0); openarch(P,C,4,7,12,13,24,14.6,28); [merlons(P,(-28,y,0),(-2,y,0),28,6) for y in (-15.4,5.6)]; [light(C,y,21,26000,(1,.72,.42),3) for y in (-9,1)]; sign(P,C,-17.3,26.4,13,6); bx(P,-29,-1,-17.5,-17,24.8,25.8,'team',.05)
    leanto(P,-28,-2,-12,4,35,37,4,False); [pole(P,x,-11.4,28,34.5,.4) for x in (-27,C,-3)]; bags(P,[(-26,-13.4,30.6),(-4,-13.4,30.6)],1); bays(P,f1,'F',(-37.2,),33,8,8); bays(P,f1,'L',(-7,),33,8,8); bays(P,f2,'F',(7.2,),23.4,8,7.4); bays(P,f2,'R',(-7,),23.4,8,7.4); [banner(P,x-1.9,x+1.9,y,z-13,z) for x,y,z in ((-37.2,-21.2,24),(7.2,-21.2,20))]; domehouse(P,-37.2,-7,zl,6.4,8.6); [prism(P,rect(u0,u1,-22,8,i-.3),z,rect(u0,u1,-22,8,i-.2),z+2,'team',.1) for u0,u1,z,i in ((-46,-28.5,44.6,1.85),(-1.5,16,36.6,1.65))]
    watertank(P,9.6,2,zr,2.6,5); gdish(P,(5,-10,zr+5),3.6,(.4,-.7,.6)); cyl(P,5,-9.4,zr,.35,5,'steel',seg=10); mast(P,11,-12,zr,20,3); cars+=[vpart('glatank',ALL_,(C,-36,G))]; bx(P,C-10,C+10,-48,-13,G-.1,G+.12,'oil',0)
    # works: two decks of containers and steel, iron roofs, cloth; tanks on both sides of the crane
    for x,y,z,an,m in ((27,34,G,0,'sheetm'),(52,34,G,0,'tarpt'),(27,34,G+10.3,0,'scrap'),(53,34,G+10.3,0,'scrapb'),(64,14,G,PI/2,'scrap'),(64,14,G+10.3,PI/2,'sheetm')): container(P,x,y,z,an,m)
    for x in (20,36,52,69): bx(P,x-.7,x+.7,22.6,24,G,26,'rust',.08)
    bx(P,14.5,70,22,29.4,20.9,21.5,'wood',.05); bx(P,14.5,70,22.4,23.4,20,20.9,'rust',.06); rail(P,[(14.5,22.2,21.5),(70,22.2,21.5)],3.4,'rust'); leanto(P,14,70.5,20.5,42,31,36,7,False); [pole(P,x,21.6,21.5,30.6,.45) for x in (15,28,42,56,69.6)]; [pole(P,x,40.5,21,35,.45) for x in (15,42,69.6)]; I.steps(P,16,21.5,G,20.4,-1); [at(P,x,28.2,0,21.5,bench,8) for x in (22,62)]; [light(x,26,29,9000,(1,.66,.34),2) for x in (24,48,64)]; at(P,44,27,0,21.5,crate,0,0,0,6,3.4,3.2,0,'green'); [man(P,x,24.6,21.5,a_,c_) for x,a_,c_ in ((30,.2,'tan'),(50,-.3,'tarpt'))]
    rails(P,18,50,-9); trolley(P,33,-9); trolley(P,60.5,-15,PI/2); cars+=[vpart('glatank',HULL,(33,-9,G+2.3),PI,'bare'),vpart('crusader',HULL,(60.5,-15,G+2.3),-PI/2,'canvas')]; welder(P,24.5,-19,G,(26.6,-17.4,6)); welder(P,49.6,-22,G,(51.6,-21,6)); man(P,42,-21,G,.3); man(P,20,-27,G,2,'tan','rug'); tarp(P,[(51,-20,17),(70,-19,16),(70,1,19),(51,1,20)],2.2,'tarp',14,1,.3,3); [pole(P,x,y,G,z,.4) for x,y,z in ((51,-20,17.3),(70,-19,16.3),(70,1,19.3),(51,1,20.3))]
    # the ship's crane: round base, turning cabin, lattice jib, turret on the hook
    kx,ky=49,11; cyl(P,kx,ky,G,6,3,'block',5.6,36); lattice(P,kx,ky,G+3,26,7.4,6,5,'rust',.6); cyl(P,kx,ky,G+29,5.6,1.4,'dsteel',seg=30); jd=V((-.63,-.78,0)).normalized(); an=math.atan2(jd.y,jd.x)
    with put(P,kx,ky,an,G+30.4): bx(P,-9,3.6,-4,4,0,.8,'rust',.1); bx(P,-3.6,2.6,-3.4,3.4,.8,8,'scrapb',.15); bx(P,-4,3,-3.8,3.8,8,8.7,'rust',.1); bx(P,2.6,2.75,-2.6,2.6,3.6,7.2,'glass',0); bx(P,-9,-5,-3.8,3.8,.8,5.4,'block',.2); [bar(P,(-1,k*3,8.4),(-4,0,19),.5,'rust') for k in (1,-1)]; [bar(P,(-8.6,k*3,.8),(-4,0,19),.4,'rust') for k in (1,-1)]; [shutter(P,(-.6,k*3.4,3),(0,k,0),2.4,3.4,'green','rust') for k in (1,-1)]
    tip=V((kx,ky,0))+jd*25.5+V((0,0,G+51)); foot=V((kx,ky,0))+jd*3+V((0,0,G+32)); sd=V((-jd.y,jd.x,0)); top_=V((kx,ky,0))-jd*4+V((0,0,G+49.4)); n=11; J=[[foot.lerp(tip,i/n)+sd*k*(2.2*(1-i/n)+.5*i/n)+V((0,0,e*(1.5*math.sin(PI*min(1,i/n+.12))+.3))) for k,e in ((-1,-1),(1,-1),(1,1),(-1,1))] for i in range(n+1)]
    [bar(P,a_[j],b_[j],.42,'rust') for a_,b_ in zip(J,J[1:]) for j in range(4)]; [bar(P,a_[j],b_[(j+1)%4],.22,'rust') for a_,b_ in zip(J,J[1:]) for j in range(4)]; [beam(P,top_+sd*k*.6,tip+sd*k*.4,.16,'dsteel',6) for k in (1,-1)]; P.lathe(tip-sd*.6,sd,[(0,1.3),(1.2,1.3)],18,mat='dsteel'); hk=(tip.x,tip.y,tip.z-1); chain(P,hk,19.6); cars+=[vpart('glatank',TOP,(tip.x,tip.y,G+11.6),PI+.15)]
    # power: generators, oil, flare; three iron chimneys
    hall(P,-44,8,30,52,15,.8,horn=2.6,teeth=6); f=face(-44,8,30,52,15,.8); wins(P,f,'B',(-38,-28,-18,-8,2),(6,),3,5); wins(P,f,'F',(-34,-24,-2),(6,),3,5); [stack(P,x,42,14.6,h,3.0) for x,h in ((-36,44),(-24,40),(-12,36))]; [at(P,x,24,0,G,generator,0,0,0) for x in (-34,-16)]; [fueltank(P,x,20,G,17,3.2) for x in (-62,-53)]; I.flare(P,-62,44,72); refinery(P,((-54,40,40,2.6,'rust'),(-60,33,30,2.2,'copper'))); E=pylon(P,2,22,34); [cable(P,e,(-16,24,8),3) for e in E]
    heap(P,-58,-6,9,10,8,4,30); wreck(P,-57,-27,.9,.95); tyres(P,-50,-38,G,4); tyres(P,-54,-39,G,3,3); plates(P,-50.5,-16,5,8,5,1.5)
    at(P,50,-41,0,G,shop,34,11.5,12.5); post(P,67.5,-46.5); post(P,-32,-46.5); post(P,4,-46.5,9.5,2.8); missile(P,14.5,-34,G,26,1.5); barrels(P,26,-31.5,4,14,.05); drums(P,67.5,-28.5); worklamp(P,42,-30); bunting(P,(-28.5,-20,42),(-1.5,-20,36),4,12); bunting(P,(15,-20,34),(36,10,31),4,12); wash(P,(-28,-3,40),(-1.5,-3,37),9)
    return P,cars
wash=B.wash; ALL=dict(a=a,b=b,c=c)
def render(n,out,q,views):
    import time; t=time.time(); bpy.ops.wm.read_factory_settings(use_empty=True); S=studio(*dict(final=(1400,880,24),sheet=(1010,635,18),draft=(900,566,6))[q]); S.render.threads=2; S.render.use_persistent_data=True; mats=look(); finish_look(mats); [setattr(mats[k].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'],'default_value',v) for k,v in (('spark',14),('hot',5))]; P,cars=ALL[n](); finish(P,mats); ground(mats,lambda x,y:X0-4<x<X1+4 and Y0-4<y<Y1+4)
    for v in cars: list(park(v))
    for m in bpy.data.materials:
        if m.name.split('.')[0]=='v_bare': [setattr(e,'color',(e.color[0]*.98,e.color[1]*.74,e.color[2]*.58,1)) for e in next(x for x in m.node_tree.nodes if x.type=='VALTORGB').color_ramp.elements]
    I.volumes(S); print('BUILT',n,len(P.hi.faces),f'{time.time()-t:.0f}s',flush=True); cams=VIEWS
    if os.environ.get('CAM'): e=[float(w) for w in os.environ['CAM'].split(',')]; cams=dict(zoom=(e[:3],e[3:6],e[6])); views=['zoom']
    for v in views or ('hero',): shoot(S,*cams[v],os.path.join(out,f'{n}_{v}{dict(final="",sheet="_s",draft="_d")[q]}.jpg')); print('SHOT',v,f'{time.time()-t:.0f}s',flush=True)
if __name__=='__main__': n,out,q,*views=sys.argv[sys.argv.index('--')+1:]; render(n,out,q,views)
