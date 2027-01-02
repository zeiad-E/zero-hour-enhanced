"""Light twins of the GLA shapes: while a design of gla_hq.py is built, every wall, tower, tarpaulin, crate... also puts a few plain faces into
the light model of the game version (lowkit.py). The detail stays in the detailed model and is painted into the picture. Runs inside Blender, see gla_gameb.py"""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import lowkit as L; import gla_kit as K, gla_hq as H; from gla_kit import *; from lowkit import P, DMG, LO, SH, TEAM, GLOW, poly, body, cube, oc, shine; from mathutils import Matrix
PI=math.pi; DOWN=(0,0,-999); G=1.0; rr=random.Random(5); FLAGS=[]; MODS=[K,H]
type(P).hi=property(lambda s:s.parts.setdefault(s.g,Part()).hi)                          # shapes that write straight into the mesh
def look_(): m=real.look(); finish_look(m); return m
L.look=look_
stack=[]; DRAW=[]
def twin(name,light,hi=True,allow=()):
    """light(P,...) runs beside the shape `name`; shapes used inside it get no twin of their own unless they are in allow. hi: also build the detailed one"""
    old=next(getattr(m,name) for m in MODS if hasattr(m,name))
    def f(P_,*a,**k):
        if DRAW: return old(P_,*a,**k)                                       # the see-through pictures show the detailed shape
        if all(name in s for s in stack) and light and light(P_,*a,**k) is False: return None      # False: gone (damage)
        stack.append(allow); g=P_.g
        if not hi: P_.g='_drop'
        try: return old(P_,*a,**k)
        finally: stack.pop(); P_.g=g
    for m in MODS:
        if hasattr(m,name): setattr(m,name,f)
    return old
def off(pts,i):
    """outline moved in by i"""
    q=[V((*p[:2],0)) for p in pts]; n=len(q); o=[]
    for k in range(n): d,e=(q[k]-q[k-1]).normalized(),(q[(k+1)%n]-q[k]).normalized(); m=V((-d.y-e.y,d.x+e.x,0)); o.append(q[k]+m/max(1+d.dot(e),.2)*i)
    return [(p.x,p.y) for p in o]
def cham(x0,x1,y0,y1,c=1.1): return [(x0+c,y0),(x1-c,y0),(x1,y0+c),(x1,y1-c),(x1-c,y1),(x0+c,y1),(x0,y1-c),(x0,y0+c)]
at=lambda o,z:[(*p,z) for p in o]
def solid(g,o,z0,z1,i=0,**k): body(g,at(o,z0),at(off(o,i),z1),**k)
def turned(x,y,w,d,ang): c,s=math.cos(ang),math.sin(ang); return [(x+a*c-b*s,y+a*s+b*c) for a,b in rect(-w/2,w/2,-d/2,d/2)]
def stick(g,a,b,r,tag='wood',n=3): L.pole(g,a,b,r,None,n,tag)
def both(g,q,**k): poly(g,[q,q[::-1]],**k)
def thing(x,y,z,w,d,h,ang=0,i=0): solid(P.g,turned(x,y,w,d,ang),z-.05,z+h,i)
# --- walls
def adobe_(P,pts,z0,z1,i=0,r=1.0,wob=.35,mat='mud',top=.7,sag=0):
    if z1-z0<3.5: return                                                 # ledges are painted
    if not isinstance(pts[0],(tuple,list,V)): pts=rect(*pts)
    solid(P.g,pts,z0,z1,i)
def crown(P,x0,x1,y0,y1,z1,i,t,ph,hw,hh,low=False):
    """walls up to the parapet, rim, roof floor, raised corners; and the body that throws the shadow. low: a step that another storey stands on"""
    a,b,c,d=x0+i,x1-i,y0+i,y1-i; o=rect(x0,x1,y0,y1); u=rect(a,b,c,d); n=rect(a,b,c,d,t); cen=((a+b)/2,(c+d)/2,z1+50); body(P.g,at(o,G-.1),at(u,z1+ph),top=False)
    poly(P.g,[[(*u[k],z1+ph),(*u[(k+1)%4],z1+ph),(*n[(k+1)%4],z1+ph),(*n[k],z1+ph)] for k in range(4)],DOWN); poly(P.g,[[(*n[k],z1+ph),(*n[(k+1)%4],z1+ph),(*n[(k+1)%4],z1+.15),(*n[k],z1+.15)] for k in range(4)],cen,inside=True); poly(P.g,[at(n,z1+.15)],DOWN)
    s=L.INS+.05; e=rect(x0,x1,y0,y1,s+.3); f=rect(a,b,c,d,s+.3); h=rect(a,b,c,d,t+.1); SH.append((at(e,G),at(f,z1-.25)) if low else (at(e,G),at(f,z1+ph-.15),at(h,z1+ph-.15),at(h,z1-.25)))
    if hw:
        for x,y in ((a,c),(b,c),(b,d),(a,d))[:2 if low else 4]:
            if DMG and rr.random()<.3*DMG: continue
            sx,sy=(1 if x==a else -1),(1 if y==c else -1); solid(P.g,rect(min(x-sx*.15,x+hw*sx),max(x-sx*.15,x+hw*sx),min(y-sy*.15,y+hw*sy),max(y-sy*.15,y+hw*sy)),z1+ph-.3,z1+hh,.5)
def hall_(P,x0,x1,y0,y1,z1,i=1.3,plinth=5,horn=4,teeth=0,wob=.45): crown(P,x0,x1,y0,y1,z1,i,1.8,2.8,4.6 if horn else 0,3+horn,low=horn and not teeth)
def tower_(P,x0,x1,y0,y1,z0,z1,i=2.0,horns=True,floor=True,mat='mud',gap=True,tp=1.7): crown(P,x0,x1,y0,y1,z1,i,tp,3.0,4 if horns else 0,6.4)
def awall_(P,a,b,h,t=4.0,z=1.0,i=.6,mat='mud',sag=1.2,**k): a,b=V((*a,0)),V((*b,0)); d=(b-a).normalized(); s=V((-d.y,d.x,0))*t/2; solid(P.g,[tuple(p)[:2] for p in (a-s,b-s,b+s,a+s)],z-.1,z+h,i,shadow=True)
old_adobe=K.adobe
def cut(k,q): q=[V(p) for p in q]; f='#'*(P.g=='fort'); L.CUTS.append((k+f,[tuple(p) for p in q])); L.CUTS.append((k+"<"+f,[tuple(q[i]) for i in (1,0,3,2)]))       # flat see-through picture, both sides; "<": mirrored, "#": only with the upgrade
def cross(k,c,w,h,t): [cut(k,[V(c)-d,V(c)+d,V(c)+d+V((0,0,h)),V(c)-d+V((0,0,h))]) for a in (t,t+PI/2) for d in (V((math.cos(a)*w/2,math.sin(a)*w/2,0)),)]
def merlons(P,a,b,z,n,h=3.0,w=2.6,t=1.7,mat='mud'):
    """a row of teeth: two see-through pictures that lean together"""
    a,b=V(a),V(b); d=(b-a).normalized(); s=V((-d.y,d.x,0)); a,b=V((*a[:2],z-.5)),V((*b[:2],z-.5)); u=V((0,0,4.7))
    for e in (-1,1): p,q=s*e*t/2,s*e*(t/2-.55)+u; cut(f'teeth{"d" if DMG else ""}{n}',[a+p,b+p,b+q,a+q])
def banner_(P,x0,x1,y,z0,z1,d=-1,mat='tarpt',axis='x'):
    if mat!='tarpt': return
    y+=d*1.0; q=[(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)]; TEAM.append(q if d<0 else q[::-1])
def toron_(P,*a,**k): pass                                   # beam ends are painted on the wall
def shutter_(P,p,o,w,h,mat='wood',frame='mudd'):
    if h<6.5 and rr.random()<.45: p,o=V(p),V(o).normalized(); s=V((-o.y,o.x,0)); shine('win',[p+o*.85+s*a+V((0,0,z)) for a,z in ((-w/2,.2),(w/2,.2),(w/2,h-.2),(-w/2,h-.2))])
def lookout_(P,p,o,w=7,h=8,d=3.4):
    if DMG==2 and rr.random()<.45: return False
    p,o=V(p),V(o).normalized(); s=V((-o.y,o.x,0)); k=w/2+.1; f=lambda q,x,z:p+s*q+o*x+V((0,0,z)); cen=f(0,d/2,h/2); d+=.05
    poly(P.g,[[f(-k,d,0),f(k,d,0),f(k,d,h),f(-k,d,h)]]+[[f(e,-.3,0),f(e,d,0),f(e,d,h),f(e,-.3,h+1.8)] for e in (-k,k)],cen); poly(P.g,[[f(-k-.8,-.6,h+2.35),f(k+.8,-.6,h+2.35),f(k+.8,d+1.1,h+.3),f(-k-.8,d+1.1,h+.3)]],cen)
    rr.random()<.6 and shine('win',[f(a,d+.15,z) for a,z in ((-k+.6,h*.42),(k-.6,h*.42),(k-.6,h-.7),(-k+.6,h-.7))])
# --- cloth: one piece for all
def tarp_(P,c,sag=2.5,mat='tarp',n=14,pull=1.3,wave=.35,seed=0,ropes=0):
    if DMG and rr.random()<(0,.35,1)[DMG]: return False
    a,b,c_,d=map(V,c); N=3 if n>=16 else 2; T=[]
    for j in range(N+1):
        for i in range(N+1): u,v=i/N,j/N; p=(a*(1-u)+b*u)*(1-v)+(d*(1-u)+c_*u)*v; f=4*u*(1-u); g=4*v*(1-v); p=p+((b-a).normalized()*(.5-u)*2*g+(d-a).normalized()*(.5-v)*2*f)*pull*(1 if max(abs(u-.5),abs(v-.5))>.01 else 0); p.z-=sag*(f*g*.75+(f+g)*.22); p.z+=wave*(f+g)*math.sin(u*9+v*5+seed)*.6+nz(p,.3,seed)*wave; T.append(p)
    w=N+1; F=[[T[j*w+i],T[j*w+i+1],T[(j+1)*w+i+1],T[(j+1)*w+i]] for j in range(N) for i in range(N)]; TEAM.extend(F) if mat=='tarpt' else poly('cloth',F,DOWN,smooth=True)      # blue cloth takes the player's colour
def tarp(P,*a,**k):
    g=P.g; P.g='cloth'
    try: return old_tarp(P,*a,**k)
    finally: P.g=g
# --- loose things
BN=[]
def crate_(P,x,y,z,w=4,d=3.4,h=3,ang=0,mat='wood'):
    if w<3.7 or h<2.7: return False
    thing(x,y,z,w+.2,d+.2,h,ang)
def barrel_(P,x,y,z,mat='green',h=4.2,r=1.35):
    if len(BN)%2: BN.append(0); return False
    BN.append(1); body(P.g,oc(x,y,r+.15,5,z-.05),oc(x,y,r+.15,5,z+h))
def bags_(P,pts,rows=4,L=3.0):
    if P.g=='bast': return
    for a,b in zip(pts,pts[1:]): a,b=V(a),V(b); d=(b-a).normalized()*.3; s=V((-d.y,d.x,0)).normalized(); a=a-d; b=b+d; z=V((0,0,.98*rows+.25)); body(P.g,[a-s*1.05,b-s*1.05,b+s*1.05,a+s*1.05],[q+z for q in (a-s*.8,b-s*.8,b+s*.8,a+s*.8)])
def sheetp_(P,a,b,h,z,mat='scrap',e=.25,tilt=0): a,b=V((*a,z)),V((*b,z+tilt)); s=(b-a).cross(V((0,0,1))).normalized(); u=V((0,0,h)); q=[a,b,b+u,a+u]; c=(a+b+u)/2; poly(P.g,[q],c+s*99); poly(P.g,[[p+s*e for p in q]],c-s*99)
def hedgehog_(P,x,y,z,r=3.4,t=0): cross('hedge',(x,y,z-.3),7,5.4,t)
def tyres_(P,x,y,z,n,seed=0): body(P.g,oc(x,y,2.35,6,z-.05),oc(x,y,2.35,6,z+1.15*n))
def ac_(P,x,y,z,w=7,d=5,h=4.4,mat='white',fans=1,rot=0): thing(x,y,z,w,d,h,rot)
def generator_(P,x,y,z): thing(x,y,z,14.4,6.6,6.6); stick(P.g,(x+4,y,z+6),(x+4,y,z+10),.45,'lampface')
def watertank_(P,x,y,z,r=3,h=6,mat='scrapb'): body(P.g,oc(x,y,r+.15,6,z+2.2),oc(x,y,r+.15,6,z+2.4+h),top=False,bot=False,smooth=False); R=oc(x,y,r+.15,6,z+2.4+h); poly(P.g,[[R[i],R[(i+1)%6],(x,y,z+h+3.6)] for i in range(6)],DOWN); cube(P.g,x-r*.6,x+r*.6,y-r*.6,y+r*.6,z,z+2.3,top=False,tag='lampface')
def gdish_(P,c,r,a,back='white',**k):
    c=V(c); n=12 if r>6 else 7; a=V(a).normalized(); u=a.orthogonal().normalized(); w=a.cross(u); B=[c+(u*math.cos(2*PI*i/n)+w*math.sin(2*PI*i/n))*(r+.1)+a*r*.34 for i in range(n)]; ok=[i for i in range(n) if not (DMG==2 and r>6 and 2<=i<=5)]
    poly(P.g,[[c,B[i],B[(i+1)%n]] for i in ok],c-a*99,smooth=True); poly(P.g,[[c-a*r*.2,B[i],B[(i+1)%n]] for i in ok],c+a*99,smooth=True,tag='small')
    if r>6: stick(P.g,c+w*r*.72+a*r*.18,c+a*r*.86,.2,'pole')
def pole_(P,x,y,z0,z1,r=.38,mat='wood'): stick(P.g,(x,y,z0),(x+nz((x,y,0),.7)*.8,y+nz((x,y,5),.7)*.8,z1),max(r,.34)*1.1,'wood' if mat.startswith('wood') else 'pole')
def whip_(P,x,y,z,h,mat='dsteel'): stick(P.g,(x,y,z),(x,y,z+h),.2,'pole')
def mast_(P,x,y,z,h,seed=1):
    if DMG==2: stick(P.g,(x,y,z),(x-9,y-5,z+h*.45),.5,'pole'); return
    cross('mast',(x,y,z),12,40,.4); shine('red',[(x-1.2,y-1.2,z+h+11),(x+1.2,y+1.2,z+h+11),(x+1.2,y+1.2,z+h+13.4),(x-1.2,y-1.2,z+h+13.4)])
def speakers_(P,x,y,z,dirs,r=1.5):
    for a in dirs: d=V((math.cos(a),math.sin(a),0)); s=V((-d.y,d.x,0)); c=V((x,y,z))+d*.4; R=[c+d*3.1+s*r*.9*i+V((0,0,r*.9*j)) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))]; poly(P.g,[R]+[[R[i],R[(i+1)%4],c] for i in range(4)],c+d*1.5,tag='white')
def flagp_(P,x,y,z,h,w=10,H=6,mat='flag',d=1,seed=0): stick(P.g,(x,y,z-4),(x,y,z+h),.3); FLAGS.append((x,y,z+h))
def scaffold_(P,x0,x1,y0,y1,z0,z1,levels):
    if DMG==2: [stick(P.g,(x,y1,z0),(x+2,y1+1,z0+h),.38) for x,h in ((x0,12),((x0+x1)/2,7),(x1,17))]; return
    [cut('scaf',[(x0-1.5,y,z0),(x1+1.5,y,z0),(x1+1.5,y,z0+32),(x0-1.5,y,z0+32)]) for y in (y0,y1)]; poly(P.g,[[(*p,z+.9) for p in rect(x0-.8,x1+.8,y0,y1)] for z in levels],DOWN,tag='wood')
def stairs_(P,x0,x1,y0,z0,y1,z1,mat='steel'): body(P.g,[(x0,y0,z0-.3),(x1,y0,z0-.3),(x1,y1,z0-.3),(x0,y1,z0-.3)],[(x0,y0,z0+.5),(x1,y0,z0+.5),(x1,y1,z1),(x0,y1,z1)])
def muddome_(P,x,y,z,r):
    n=8; R=[oc(x,y,q,n,z+h) for h,q in (((0,r*1.1),(1.5+r*.42,r*.92),(1.5+r*.8,r*.5)) if r>4 else ((0,r*1.1),(1.5+r*.55,r*.84)))]; c=(x,y,z); E=R[-1]
    poly(P.g,[[A[i],A[(i+1)%n],B[(i+1)%n],B[i]] for A,B in zip(R,R[1:]) for i in range(n)]+[[E[i],E[(i+1)%n],(x,y,z+1.5+r*1.0)] for i in range(n)],c,smooth=True); r>4 and stick(P.g,(x,y,z+1+r*.92),(x,y,z+3.2+r*.92),.6,'')
def prism_(P,lo,z0,hi,z1,mat,b=.15):
    n=len(lo); k=4 if n==48 else 1; lo,hi=off(lo[::k],-.14*(1 if n<20 else 3.5)),off(hi[::k],-.14*(1 if n<20 else 3.5)); m=len(lo)
    if mat=='team': TEAM.extend([[(*lo[i],z0),(*lo[(i+1)%m],z0),(*hi[(i+1)%m],z1),(*hi[i],z1)] for i in range(m)])
    elif mat=='mud' or mat=='mudd' and z1-z0>3: body(P.g,at(off(lo,.14),z0),at(off(hi,.14),z1),top=len(lo)<16)
def gateposts_(P):
    for k in (1,-1):
        x=k*14.5; o=rect(x-4.2,x+4.2,-64.5,-56); solid(P.g,o,G-.1,25,1.1,top=False,shadow=True); solid(P.g,rect(x-4.4,x+4.4,-64.7,-55.8),25,26,0); q=at(rect(x-3.6,x+3.6,-63.9,-56.6),26); poly(P.g,[[q[j],q[(j+1)%4],(x,-60.25,30.2)] for j in range(4)],(x,-60.25,26)); cube(P.g,min(k*10.1,k*10.7),max(k*10.1,k*10.7),-55.3,-45.7,G,12.4)
        for z0,z1 in ((9,11.4),(21,22.6)): i=1.1*(z0-1)/24-.68; p,q=rect(x-4.2,x+4.2,-64.5,-56,i),rect(x-4.2,x+4.2,-64.5,-56,i+.1); TEAM.extend([[(*p[j],z0),(*p[(j+1)%4],z0),(*q[(j+1)%4],z1),(*q[j],z1)] for j in range(4)])
def portal_(P,y0=-25,Y0=-17):
    A=K.archpts(7.4,G,13.5,23,3); c=(0,Y0,15); f=lambda x,z,y:(x,y,z)
    for k in (1,-1): cube(P.g,k*14-2.6,k*14+2.6,y0-1.2,Y0+2,G-.1,39.3); poly(P.g,[[(k*7.4,y0,G),(k*11.4,y0,G),(k*11.4,y0,35),(k*7.4,y0,35)]],c)
    poly(P.g,[[(a,y0,b),(d,y0,e),(d,y0,35),(a,y0,35)] for (a,b),(d,e) in zip(A[1:-2],A[2:-1]) if d-a>.001],c); poly(P.g,[[(a,y0,b),(d,y0,e),(d,y0+4,e),(a,y0+4,b)] for (a,b),(d,e) in zip(A,A[1:])],(0,y0+2,12),inside=True); poly(P.g,[[(-7.4,y0+4,G),(7.4,y0+4,G),(7.4,y0+4,13.5),(-7.4,y0+4,13.5)],[(p[0],y0+4,p[1]) for p in A[1:-1]]],(0,Y0+9,12))
    cube(P.g,-11.5,11.5,y0-.5,Y0+3.4,35,37); SH.append((at(rect(-16.4,16.4,y0-1,Y0+2),G),at(rect(-16.4,16.4,y0-1,Y0+2),36.8)))
def melonlo(P,c,r,h,n=16,mat='brass',bulge=.055,sub=6): return None
def spire_(P,c,s=1,mat='brass'):
    if DMG==2: return False
    R=[oc(c[0],c[1],q*s,5,c[2]+z*s) for z,q in ((0,2.6),(1.2,1.5),(3.6,2.1),(7.6,.5),(15,.1))]; poly(P.g,[[A[i],A[(i+1)%5],B[(i+1)%5],B[i]] for A,B in zip(R,R[1:]) for i in range(5)],c[:2]+(c[2]+6*s,),smooth=True)
def aagun_(P,x,y,z,ang=-1.57,el=.55):
    c,s=math.cos(ang),math.sin(ang); W=lambda a,b,h:V((x+a*c-b*s,y+a*s+b*c,z+h)); B=lambda a0,a1,b0,b1,h0,h1:body(P.g,[W(a,b,h0) for a,b in rect(a0,a1,b0,b1)],[W(a,b,h1) for a,b in rect(a0,a1,b0,b1)]); D=V((c*math.cos(el),s*math.cos(el),math.sin(el)*(1 if DMG<2 else -.3)))
    B(-2.2,1.6,-1.7,1.7,0,2.6); B(-1.1,1,-2.2,2.2,2.6,5); B(-.9,.9,2.3,3.9,3,5); B(-.9,.9,-3.9,-2.3,3,5)
    for e in (1,-1): p=W(0,e*.75,4.3); stick(P.g,p-D*2.2,p+D*10.8,.42,'pole')
def missile_(P,x,y,z,L=38,r=1.9):
    n=6; c=V((x,y+L/2,z+5.2)); R=[[c+V((math.cos(t)*q,-e,math.sin(t)*q)) for t in (2*PI*i/n for i in range(n))] for e,q in ((0,r*.95),(L*.70,r*1.03),(L*.88,r*.66),(L,.06))]; poly(P.g,[[A[i],A[(i+1)%n],B[(i+1)%n],B[i]] for A,B in zip(R,R[1:]) for i in range(n)]+[R[0]],c-V((0,L/2,0)),smooth=True); a=V((0,-1,0))
    for t in (PI/4,-PI/4): d=V((math.cos(t),0,math.sin(t)))*(r+2.5); both(P.g,[c+d,c+d*.4+a*6,c-d*.4+a*6,c-d],tag='small')
    cube(P.g,x-2.3,x+2.3,y-L*.30,y+L*.42,z+2.0,z+2.9); [cube(P.g,x-3.5,x+3.5,y+q*L-3.2,y+q*L+3.2,z,z+2.9,tag='pole') for q in (-.175,.315)]
def fueltank_(P,x,y,z,L=18,r=3.2):
    n=8; c=V((x,y+L/2,z+r+2.6)); R=[[c+V((math.cos(t)*r*1.03,-e,math.sin(t)*r*1.03)) for t in (2*PI*i/n for i in range(n))] for e in (.3,L-.3)]; poly(P.g,[[R[0][i],R[0][(i+1)%n],R[1][(i+1)%n],R[1][i]] for i in range(n)]+R,c-V((0,L/2,0))); [cube(P.g,x-2.6,x+2.6,y+q-.4,y+q+.4,z,z+3,top=False) for q in (-L*.28,L*.3)]
def tunnel_(P,x,y,z):
    R=[[(x+q*1.15*math.cos(t),y+q*math.sin(t),z+h) for t in (2*PI*i/8 for i in range(8))] for q,h in ((10.6,-.25),(5.8,3.3))]; poly(P.g,[[A[i],A[(i+1)%8],B[(i+1)%8],B[i]] for A,B in zip(R,R[1:]) for i in range(8)],DOWN,smooth=True); body(P.g,[(x-4.3,y-8.2,z),(x+4.3,y-8.2,z),(x+4.3,y+3.7,z),(x-4.3,y+3.7,z)],[(x-4.3,y-8.2,z+2.9),(x+4.3,y-8.2,z+2.9),(x+4.3,y+3.7,z+5.9),(x-4.3,y+3.7,z+5.9)])
def beam_(P,a,b,r=.3,mat='steel',seg=8): (V(b)-V(a)).length>5 and r>.2 and stick(P.g,a,b,r*1.15,'wood' if mat.startswith('wood') else 'pole')
# the order matters: what is allowed inside what
old_hedge=K.hedgehog; twin('adobe',adobe_); twin('hall',hall_,allow=('merlons',)); twin('tower',tower_)
for m in MODS: m.merlons=merlons
for n,f,a in (('awall',awall_,()),('toron',toron_,()),('banner',banner_,()),('shutter',shutter_,()),('lookout',lookout_,()),('crate',crate_,()),('barrel',barrel_,()),('bags',bags_,()),('sheetp',sheetp_,()),('hedgehog',hedgehog_,()),('tyres',tyres_,()),('ac',ac_,()),('generator',generator_,()),('watertank',watertank_,()),('gdish',gdish_,()),('speakers',speakers_,()),('stairs',stairs_,()),('muddome',muddome_,()),('prism',prism_,()),('spire',spire_,()),('aagun',aagun_,()),('missile',missile_,()),('fueltank',fueltank_,()),('tunnel',tunnel_,('bags',)),('gateposts',gateposts_,()),('portal',portal_,())): twin(n,f,allow=a)
twin('tarp',tarp_); old_tarp=K.tarp
for m in MODS: m.tarp=tarp
ALL_=('pole','tarp','tarp_')
REAL={n:twin(n,f,hi=False) for n,f in (('pole',pole_),('whip',whip_),('mast',mast_),('flagp',flagp_),('scaffold',scaffold_))}; REAL['hedge']=old_hedge
for n in ('cable','bunting','wladder'):
    for m in MODS: setattr(m,n,lambda *a,**k:[])
def beam_end(old):
    def f(P_,a,b,r=.3,mat='steel',seg=8):
        a,b=V(a),V(b); stack or beam_(P_,a,b,r,mat); return old(P_,a,b-(b-a).normalized()*1.3 if mat=='wood' and r>.4 and (b-a).length<5 else b,r,mat,seg)
    return f
H.beam=beam_end(H.beam); H.toron=(lambda old:lambda *a,**k:old(*a,**{**k,'out':.35}))(H.toron)
# --- the see-through picture, 1024 x 1024: name -> place (x,y,w,h), frame (x0,z0,x1,z1), what to draw
def teeth_(Q,gone=()): [old_adobe(Q,rect(5.5*(i-3.5)-1.3,5.5*(i-3.5)+1.3,-.85,.85),-.6,3+.45*math.sin(i*2.3),.12,.35,.06,'mud',.4) for i in range(8) if i not in gone]
TILE=dict(teeth=((0,0,1024,110),(-22,-.5,22,4.2),teeth_),teethd=((0,112,1024,110),(-22,-.5,22,4.2),lambda Q:teeth_(Q,(1,4,6))),mast=((0,226,180,600),(-6,0,6,40),lambda Q:REAL['mast'](Q,0,0,0,27,3)),scaf=((184,226,384,534),(-11.5,0,11.5,32),lambda Q:REAL['scaffold'](Q,-10,10,-2,2,0,30,(10,20,29))),hedge=((572,226,224,173),(-3.5,-.3,3.5,5.1),lambda Q:REAL['hedge'](Q,0,0,0,3.4,.25)))
def tiles(S,ml,snow):
    A=np.zeros((1024,1024,4),'f4'); keep=(S.render.resolution_x,S.render.resolution_y,S.cycles.samples); S.render.film_transparent=True; S.cycles.samples=12; r=S.render.image_settings; r.file_format='PNG'; r.color_mode='RGBA'; r.color_depth='16'; U={}; S.view_settings.view_transform='Raw'
    c=bpy.data.objects.new('tc',bpy.data.cameras.new('tc')); S.collection.objects.link(c); c.data.type='ORTHO'; S.camera=c
    for k,((x,y,w,h),(x0,z0,x1,z1),f) in TILE.items():
        Q=real.P_(); DRAW.append(1); stack.append(()); f(Q); stack.pop(); DRAW.pop(); o=L.obj(Q.hi,'tile',ml,38); S.render.resolution_x,S.render.resolution_y=w,h; c.data.ortho_scale=max(x1-x0,z1-z0); c.location=((x0+x1)/2,-60,(z0+z1)/2); c.rotation_euler=(PI/2,0,0); p=f'{L.out}_tile.png'; S.render.filepath=p; bpy.ops.render.render(write_still=True)
        im=bpy.data.images.load(p); im.colorspace_settings.name='Non-Color'; im.alpha_mode='CHANNEL_PACKED'; a=np.empty(w*h*4,'f4'); im.pixels.foreach_get(a); A[y:y+h,x:x+w]=a.reshape(h,w,4)[::-1]; bpy.data.images.remove(im); bpy.data.objects.remove(o); u=U[k]=(x/1024,1-(y+h)/1024,(x+w)/1024,1-y/1024)
        if k[:5]=='teeth': U.update({f'{k}{n}':(u[0],u[1],u[0]+(u[2]-u[0])*n/8,u[3]) for n in range(1,9)})
    os.remove(p); S.render.film_transparent=False; S.render.resolution_x,S.render.resolution_y,S.cycles.samples=keep; return {f'cut{snow}':A,'tilek':np.array([*U]),'tileu':np.array([*U.values()],'f4')}
# --- damage
def hole(g,q,u,v,r):
    """shell hole in a mud wall: broken plaster, bare brick, dark inside, a few torn beams"""
    rn=L.rnd; P.g=g; A=(V(q[1])-V(q[0])).length; B=(V(q[3])-V(q[0])).length; n=13; R=[r*rn.uniform(.65,1.25) for _ in range(n)]; p=lambda f,e:[onq(q,u+R[i]*f*math.cos(2*PI*i/n)/A,v+R[i]*f*math.sin(2*PI*i/n)/B,e) for i in range(n)]
    P.loft([p(1.5,.25),p(1.4,.62)],mat='brick',bevel=.08); P.loft([p(1.16,.5),p(1.1,.9)],mat='mudd',bevel=.1); P.loft([p(1,.7),p(.95,1.05)],mat='black',bevel=0)
    for i in range(0,n,4): a=onq(q,u+R[i]*.95*math.cos(2*PI*i/n)/A,v+R[i]*.95*math.sin(2*PI*i/n)/B,1.1); b=onq(q,u+R[i]*.25*math.cos(2*PI*i/n+.4)/A,v+R[i]*.25*math.sin(2*PI*i/n+.4)/B,1.15); beam(P,a,b,.26,'woodd',6)
def rubble(spots,seed=21):
    q=random.Random(seed); P.g='rubble'
    for x,y,z,k in spots:
        for _ in range(k): X,Y,r_=x+q.uniform(-7,7),y+q.uniform(-5,4),q.uniform(1,3.2); A=[(X+r_*q.uniform(.7,1.2)*math.cos(a),Y+r_*q.uniform(.7,1.2)*math.sin(a),z) for a in (2*PI*i/5+q.uniform(-.3,.3) for i in range(5))]; B=[(X+(p[0]-X)*.55+q.uniform(-.3,.3),Y+(p[1]-Y)*.55,z+r_*q.uniform(.4,.8)) for p in A]; body('rubble',A,B); P.loft([A,B],mat='mudd',bevel=.1)
# --- a big dome: whole, with holes, or broken off along a jagged line that is open to `face`
def domed(old,D0,N=20,U=(0,.22,.48,.72,.90,1.0),face=-.85,name='dome'):
    edge=lambda a:.44-.24*math.cos(a-face)+.06*math.sin(5*a)+.035*math.sin(11*a); gone=lambda a,u:DMG==2 and u>edge(a) or DMG==1 and any(((math.remainder(a-b,2*PI))*.9)**2+((u-w)*1.3)**2<(k*(1+.25*math.sin(5*a+9*u)))**2 for b,w,k in ((face+.1,.33,.24),(face+2.85,.45,.20),(face-1.75,.2,.15)))
    def melon(P,c,r,h,n=16,mat='brass',bulge=.055,sub=6):
        b=P.hi; k=len(b.faces); rz=old(P,c,r,h,n,mat,bulge,sub); D0.update(c=c,r=r,h=h,rz=rz,edge=edge)
        if DMG:
            b.faces.ensure_lookup_table(); bmesh.ops.delete(b,geom=[f for f in list(b.faces)[k:] for m in [f.calc_center_median()] if gone(math.atan2(m.y-c[1],m.x-c[0]),(m.z-c[2])/h)],context='FACES')
            g=P.g; P.g=name if DMG==1 else name+'_in'; S=[(h*u,max(rz(u)*.955,.02)) for u in (i/16 for i in range(17))]; S=S if DMG==1 else [s for s in S if s[0]<h*.8]; P.lathe(c,(0,0,1),S,48,mat='black'); P.g=g
        at_=lambda i,u,q=1:(c[0]+rz(u)*q*math.cos(2*PI*i/N),c[1]+rz(u)*q*math.sin(2*PI*i/N),c[2]+h*u); cen=(*c[:2],c[2]+h*.3); top=lambda i:min(1,edge(2*PI*i/N)) if DMG==2 else 1
        R=[[at_(i,min(u,1)*top(i)) for i in range(N)] for u in U]; poly(name,[[A[i],A[(i+1)%N],B[(i+1)%N],B[i]] for A,B in zip(R,R[1:]) for i in range(N)],cen,smooth=True)
        if DMG==2: R=[[at_(i,u*top(i),.95) for i in range(N)] for u in U[::2]]; poly(name+'_in',[[A[i],A[(i+1)%N],B[(i+1)%N],B[i]] for A,B in zip(R,R[1:]) for i in range(N)],cen,inside=True,smooth=True)
        D0['sh']=[oc(c[0],c[1],rz(u)*.93,8,c[2]+h*u) for u in ((0,.45,.85) if DMG<2 else (0,.2))]; return rz
    return melon
