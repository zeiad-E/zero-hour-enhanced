"""Three ideas for the American airfield in the style of the approved command center (hq.py, b): thick sloping walls of cast plates, blue bands, flat radar faces,
radome, blast doors, raised helipad; same colours and same light. Ground plan as in the game: +x is where the jets take off to, the camera looks from -y. A jet
needs 40 x 33; it drives straight ahead to its runway, along it to the start, and off. The original: 4 jets on 226 x 146 units.
blender -b --factory-startup --python airfield.py -- <a|b|c|family|orig> <out folder> <draft|final> [view...]"""
import sys, os, pickle; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import real; HQ=dict(real.M)
from warfactory import *; import hq
M.update(HQ); M.update(inner=('dish',(150,146,134),(128,124,113),.9,0),run=('new',(46,46,48),(40,40,42),.62,0),rune=('new',(64,65,68),(58,59,62),.8,0),paint=('new',(232,232,226),(224,224,218),.6,0),painty=('new',(240,176,28),(230,166,24),.6,0),floor=('new',(156,150,137),(144,138,125),.9,0),glassb=('glass',(42,72,94),(32,58,78),.05,0),cabin=('glass',(42,72,94),(32,58,78),.05,0),winlit=('emit',(255,158,62),(255,158,62),.5,0),redl=('emit',(255,40,24),(255,40,24),.5,0),cyan=('emit',(70,165,255),(70,165,255),.5,0),grn=('emit',(50,255,110),(50,255,110),.5,0)); kit.MATS[:]=list(M)      # the command center's own colours, not the soot of the factories
W=os.path.dirname(os.path.abspath(__file__))+'/../perf/work/air/'; AREA=[0,0,0,0]; JETS=[]; WARM=(1,.90,.74); WHITE=(1,.95,.86); SPOT=[]; LITW=random.Random(5); NIGHT=bool(os.environ.get('NIGHT'))
def jet(kind,x,y,ang=-PI/2,z=G,tilt=(0,0)): JETS.append((kind,(x,y,z),ang,tilt))
_place=place
@contextmanager
def place(P,x,y,ang=0,z=0):
    """as in barracks.py, and the lights go along"""
    n,m=len(LIGHT),len(SPOT); c,s=math.cos(ang),math.sin(ang); mv=lambda q:(x+q[0]*c-q[1]*s,y+q[0]*s+q[1]*c,z+q[2])
    with _place(P,x,y,ang,z): yield
    for k in range(n,len(LIGHT)): (a,b,h),*q=LIGHT[k]; LIGHT[k]=((x+a*c-b*s,y+a*s+b*c,z+h),*q)
    SPOT[m:]=[(mv(a),mv(b),*q) for a,b,*q in SPOT[m:]]
# --- pieces of the command center
def plates_(P,q,n,rows,mat='conc',skip=()):
    for a_ in range(n):
        for b_ in range(rows):
            if (a_,b_) in skip: continue
            plate(P,q,a_/n+.0025,(a_+1)/n-.0025,b_/rows+.006,(b_+1)/rows-.006,-.3,.75,mat,.16); [plate(P,q,(a_+u)/n-.10/n*.5,(a_+u)/n+.10/n*.5,(b_+v)/rows-.012,(b_+v)/rows+.012,.7,.79,'dsteel',0) for u in (.14,.86) for v in (.16,.84)]
def block(P,x0,x1,y0,y1,z0,z1,i,nx,ny,rows=2):
    """sloping block covered with thick cast plates; gives back its walls (front, right, back, left)"""
    lo,hi=rect(x0,x1,y0,y1),rect(x0,x1,y0,y1,i); prism(P,lo,z0,hi,z1,'conc2',.3); w=[((*lo[k],z0),(*lo[(k+1)%4],z0),(*hi[(k+1)%4],z1),(*hi[k],z1)) for k in range(4)]; [plates_(P,q,nx if k%2==0 else ny,rows) for k,q in enumerate(w)]; return w
def slit(P,q,u0,u1,v0,v1):
    L=(V(q[1])-V(q[0])).length; e=1.0/L; plate(P,q,u0,u1,v0,v1,.5,.9,'black',0); plate(P,q,u0+e*.2,u1-e*.2,v0+.01,v1-.01,.85,.95,'winlit' if LITW.random()<.28 and NIGHT else 'glassb',0); plate(P,q,u0-e,u1+e,v1,v1+.08,.4,2.6,'steel',.12); plate(P,q,u0-e,u1+e,v0-.07,v0,.4,1.5,'conc',.12); [plate(P,q,u-e*.4,u+e*.4,v0,v1+.05,.4,2.2,'steel',.05) for u in (u0-e*.5,u1+e*.5)]
def radarface(P,q,u0,u1,v0=.16,v1=.90,n=13,m=8):
    plate(P,q,u0,u1,v0,v1,.6,1.5,'steel',.2); e=(u1-u0)*.04; plate(P,q,u0+e,u1-e,v0+.04,v1-.04,1.4,1.7,'dsteel',0)
    for i in range(n):
        for j in range(m): a_=u0+1.5*e+(u1-u0-3*e)*i/n; c_=v0+.06+(v1-v0-.12)*j/m; plate(P,q,a_+.12*(u1-u0)/n,a_+(u1-u0-3*e)/n-.02*(u1-u0)/n,c_+.008,c_+(v1-v0-.12)/m-.008,1.65,1.85,'pv',0)
def top_(P,x0,x1,y0,y1,z,h=2.2): bx(P,x0,x1,y0,y1,z-.3,z+.3,'roof',0); parapet(P,x0-.6,x1+.6,y0-.6,y1+.6,z-.1,h,1.3); return z+.3
def leaf(P,x0,x1,y,z1):
    """leaf of a blast door"""
    bx(P,x0,x1,y,y+1.4,G+.2,z1,'steel',.2); [bx(P,x0+.5,x1-.5,y-.7,y+.1,z,z+1.4,'pv',.12) for z in (2,2+(z1-5)*.36,2+(z1-5)*.70,z1-2)]; [bx(P,x,x+1.1,y-.7,y+.1,1.6,z1-.4,'pv',.12) for x in (x0+.5,x1-1.6)]
    if x1-x0>9: m=(x0+x1)/2; z=z1*.53; hoop(P,(m,y,z),(0,-1,0),[(0,1.9),(.6,1.9),(.6,1.35),(0,1.35)],28,'dsteel'); [bar(P,(m,y-.5,z),(m+1.8*math.cos(t),y-.5,z+1.8*math.sin(t)),.15) for t in (.5,2.6,4.7)]
def hall(P,n,w,d,top,doors,num=1,h=15.5,deep=21,i=5.0):
    """row of n hangars in one fortified block, built along x from 0, front at y=0 looking to -y, d deep. doors: one letter each, o open, c closed. Gives back the height of the roof"""
    L=n*w; o=28.0; block(P,-4,L+4,deep,d,G,top,i,max(2,round(L/12)),max(1,round((d-deep)/11)),2)
    for k,x in ((-1,0),(1,L)):                                    # end walls of the front part, leaning in like the block
        a,b=x+k*4,x+k*(4-i); R=[[(a,-1,G),(a,deep+2,G),(x-k*2,deep+2,G),(x-k*2,-1,G)],[(b,-1,top),(b,deep+i,top),(x-k*2,deep+i,top),(x-k*2,-1,top)]]; P.loft(R,mat='conc2',bevel=.2); q=[(a,-1,G),(a,deep,G),(b,deep+i,top),(b,-1,top)]; plates_(P,q if k>0 else [q[1],q[0],q[3],q[2]],2,2)
    bx(P,1,L-1,0,deep+6,top-2.4,top,'conc2',.1); bx(P,0,L,0,deep+1,G-.1,G+.1,'slab',0)
    for j in range(n):
        c=w*(j+.5)
        if j: bx(P,w*j-1,w*j+1,1,deep+2,G,top-2,'conc2',0)
        bx(P,c-o/2,c+o/2,deep-1.2,deep+2,G,top-2,'inner',0); bx(P,c-o/2,c+o/2,deep-1.6,deep-1.1,6.5,7.6,'team',0); [bx(P,c+a*8-2,c+a*8+2,deep-1.7,deep-1.1,9,12.4,'lamp' if a else 'dsteel',0) for a in (-1,0,1)]
        for x0,x1 in ((c-w/2,c-o/2),(c+o/2,c+w/2)): P.loft([[(x0,-3.4,G),(x1,-3.4,G),(x1,4,G),(x0,4,G)],[(x0,-1.0,top-2),(x1,-1.0,top-2),(x1,4,top-2),(x0,4,top-2)]],mat='conc',bevel=.2)
        if doors[j]=='c': leaf(P,c-o/2+.1,c-.12,1,h); leaf(P,c+.12,c+o/2-.1,1,h)
        else: leaf(P,c-o/2+.1,c-o/2+2.6,1,h); leaf(P,c+o/2-2.6,c+o/2-.1,1,h); light(c,deep*.5,13,7500,WARM)
        stripes(P,c-o/2,c+o/2,-.98,h-.1,h+1.0); text(str(num+j),(c,-1.75,top-.9),2.6,'mark',(PI/2,0,0)); [walllamp(P,c+k*11.5,-1.5,top-3.9) for k in (1,-1)]
    P.front([(-1.0,h),(-1.6,top-2.2),(-1.6,top+1.6),(5,top+1.6),(5,h)],-.5,L+.5,mat='conc',bevel=.3); bx(P,-.8,L+.8,-2.1,-1.4,top-3.6,top-2.0,'team',.1)
    for j in range(n+1): x=min(max(w*j,2.3),L-2.3); P.loft([[(x-2.2,-5.6,G),(x+2.2,-5.6,G),(x+2.2,0,G),(x-2.2,0,G)],[(x-2.0,-4.9,7.5),(x+2.0,-4.9,7.5),(x+2.0,0,13.5),(x-2.0,0,13.5)]],mat='conc',bevel=.25); stripes(P,x-1.7,x+1.7,-5.75,1.6,6)
    Z=top_(P,1.5,L-1.5,4,d-i-1,top); [bx(P,x-.1,x+.1,4,d-i-1,Z-.02,Z+.05,'dsteel',0) for x in (w*j for j in range(1,n))]; return Z
def floor2(P,x0,x1,y0,y1,z,h=15,face=None,i=3.2,sides=True):
    """second storey on a roof: leaning plates, blue band, long band of windows under a visor, roof with machines; face: middle of a flat radar face. Gives back the roof"""
    L=x1-x0; w=block(P,x0,x1,y0,y1,z,z+h,i,max(2,round(L/11)),2,2); bx(P,x0-.6,x1+.6,y0-.6,y1+.6,z,z+1.4,'team',.15); n=round(L/11); f=L/n
    def band(q,L_,skip=None):
        n=max(1,round(L_/11)); 
        for k in range(n):
            u0,u1=(k+.14)/n,(k+.86)/n
            if skip and u1>skip[0] and u0<skip[1]: continue
            slit(P,q,u0,u1,.42,.74)
    u=(face-x0)/L if face is not None else None; s=(u-8.5/L,u+8.5/L) if u is not None else None; band(w[0],L,s)
    if s: radarface(P,w[0],s[0]+.5/L,s[1]-.5/L,.14,.90,10,6)
    sides and [band(w[k],y1-y0) for k in (1,3)]; Y=top_(P,x0+i+1.2,x1-i-1.2,y0+i+1.2,y1-i-1.2,z+h); rail(P,[(x0+i+.6,y0+i+.6,Y+1.8),(x1-i-.6,y0+i+.6,Y+1.8)],2.2); return Y
def ctower(P,x,y,z0,z1,s=8,dome=True):
    """control tower: leaning shaft of plates, flared concrete head, band of slanted windows under a thick visor"""
    w=block(P,x-s,x+s,y-s,y+s,z0,z1,s*.26,2,2,max(2,round((z1-z0)/10))); [slit(P,q,.30,.70,v,v+.09) for q in w[:2] for v in ((.30,.62) if z1-z0<60 else (.14,.34,.54,.74))]
    o=lambda r:[(x+r*math.cos(t),y+r*math.sin(t)) for t in (PI/4*(k+.5) for k in range(8))]; r=s*1.08; prism(P,o(r*.80),z1-1.5,o(r*1.32),z1+3.4,'conc',.3); prism(P,o(r*1.36),z1+1.9,o(r*1.40),z1+3.1,'team',.1); prism(P,o(r*1.62),z1+3.4,o(r*1.62),z1+4.2,'steel',.12); rail(P,[(*p,z1+4.2) for p in o(r*1.56)],2.8,closed=True)
    a,b=o(r*1.14),o(r*1.42); A,B=z1+6.4,z1+12.6; prism(P,o(r*1.16),z1+4.0,o(r*1.16),A,'conc',.2); prism(P,o(r*1.11),A,o(r*1.38),B,'cabin',0); [bar(P,(*a[k],A),(*b[k],B),.55,'steel') for k in range(8)]; m=lambda Q,k:tuple((Q[k][j]+Q[(k+1)%8][j])/2 for j in (0,1)); [bar(P,(*m(a,k),A),(*m(b,k),B),.26,'steel') for k in range(8)]
    prism(P,o(r*1.66),B,o(r*1.50),B+2.6,'conc',.3); prism(P,o(r*1.68),B+.4,o(r*1.66),B+1.2,'dsteel',.05); t=B+2.6; prism(P,o(r*1.30),t,o(r*1.30),t+.2,'roof',0)
    if dome: cyl(P,x,y,t,r*.62,1.8,'conc'); radome(P,(x,y,t+r*.62),r*.74)
    else: cyl(P,x,y,t,1.5,3,'steel',seg=16); bx(P,x-r,x+r,y-.8,y+.9,t+3,t+6.4,'white',.25); bx(P,x-r*.95,x+r*.95,y-1.0,y-.75,t+3.5,t+5.9,'dsteel',0)
    [whip(P,x+u*r,y+v*r,t,q) for u,v,q in ((1.05,.7,17),(-1.1,.5,21))]; cyl(P,x-r*.9,y-r*.9,t,.5,1.3,'redl',.3,10)
def pad(P,hx,hy,g,r=22):
    """the command center's raised helipad: eight-sided, net around"""
    o=lambda q:[(hx+q*math.cos(t),hy+q*math.sin(t)) for t in (PI/4*(k+.5) for k in range(8))]; prism(P,o(r-3),g-.2,o(r-.8),g+2.2,'conc',.3); prism(P,o(r),g+2.2,o(r),g+3.2,'steel',.15); prism(P,o(r-.8),g+3.2,o(r-.8),g+3.4,'run',0); H=g+3.4; ringmark(P,(hx,hy,H),r*.76,.9,'painty'); ringmark(P,(hx,hy,H),r*.46,.6,'paint'); [bx(P,hx+q[0],hx+q[1],hy+q[2],hy+q[3],H-.05,H+.05,'paint',0) for q in ((-5.2,-3.6,-6.5,6.5),(3.6,5.2,-6.5,6.5),(-3.6,3.6,-.8,.8))]
    q,e=o(r-.2),o(r+3.5); [cyl(P,*(q[k][j]+(q[(k+1)%8][j]-q[k][j])*u for j in (0,1)),H-.1,.4,.6,'lamp',seg=10) for k in range(8) for u in (.2,.8)]; [P.add([(*q[k],H-.6),(*q[(k+1)%8],H-.6),(*e[(k+1)%8],H+.7),(*e[k],H+.7)],[[0,1,2,3]],mat='mesh',bevel=0) for k in range(8)]; [beam(P,(*q[k],H-.6),(*e[k],H+.7),.16) for k in range(8)]; [beam(P,(*e[k],H+.7),(*e[(k+1)%8],H+.7),.14) for k in range(8)]; return H
def entry(P,c,y,h=15,name='AIR OPS'):
    """the command center's way in: blast door between two wing walls, front at y looking to -y"""
    [P.loft([[(c+k*9,y-20,G),(c+k*12.4,y-20,G),(c+k*12.4,y+4,G),(c+k*9,y+4,G)],[(c+k*9,y-19,6.6),(c+k*11.6,y-19,6.6),(c+k*11.6,y+4,h+3),(c+k*9,y+4,h+3)]],mat='conc',bevel=.3) for k in (1,-1)]; [stripes(P,c+k*10.7-1.5,c+k*10.7+1.5,y-20.1,1.8,5.6) for k in (1,-1)]; bx(P,c-9,c+9,y-3,y+9,h-1,h+5,'conc',.35); bx(P,c-9.3,c+9.3,y-3.6,y-2.6,h+1.2,h+2.8,'team',.1); bx(P,c-9,c+9,y,y+4,G,h,'black',0); leaf(P,c-8.6,c-.1,y-1,h-1.4); leaf(P,c+.1,c+8.6,y-1,h-1.4); stripes(P,c-8.6,c+8.6,y-3.05,h-1,h-.1); text(name,(c,y-3.1,h+3.9),1.9,'mark',(PI/2,0,0)); rail(P,[(c-9,y-3,h+5),(c+9,y-3,h+5)],3)
def strip(P,x0,x1,y,w=27,curb=True):
    """freshly laid runway: black asphalt in a light concrete frame, sharp white and yellow paint, blue edge lights"""
    h=w/2; z=G+.12; bx(P,x0-1.4,x1+.8,y-h-1.2,y+h+1.2,G-.3,z-.02,'rune',.05); bx(P,x0,x1,y-h,y+h,G-.2,z+.03,'run',0); z+=.03
    b=lambda a,c,d,e,m='paint': bx(P,a,c,d,e,z-.1,z+.05,m,0); [b(x0+.8,x1-.8,y+k*(h-1.2)-.38,y+k*(h-1.2)+.38) for k in (1,-1)]
    [b(x0+3,x0+15,y+k*(1.6+2.6*q)-.72,y+k*(1.6+2.6*q)+.72) for k in (1,-1) for q in range(4)]; b(x0+18,x0+19.2,y-h+2.4,y+h-2.4,'painty'); n=round((x1-x0-52)/15); e=(x1-x0-52)/n; [b(x0+26+e*k,x0+26+e*k+8.2,y-.5,y+.5) for k in range(n)]
    [P.loft([[(x1-8.5-a*6.5,y+k*(h-4),q),(x1-8.5-a*6.5+2.6,y+k*(h-4),q),(x1-2.5-a*6.5+2.6,y,q),(x1-2.5-a*6.5,y,q)][::k] for q in (z-.05,z+.05)],mat='painty',bevel=0) for a in (0,1,2) for k in (1,-1)]
    n=round((x1-x0)/14); [(cyl(P,x0+(x1-x0)*(k+.5)/n,y+s*(h+.6),z-.05,.75,.35,'dsteel',seg=12),cyl(P,x0+(x1-x0)*(k+.5)/n,y+s*(h+.6),z+.25,.48,.3,'cyan',seg=10)) for k in range(n) for s in (1,-1)]
def spot(P,x,y,ang,to):
    """parking place: yellow line for the nose wheel to the runway, white corners"""
    with place(P,x,y,ang+PI/2): bx(P,-.45,.45,-to,16,G,G+.1,'painty',0); bx(P,-5,5,-9.4,-8.6,G,G+.1,'painty',0); [(bx(P,*sorted((k*14.6,k*14.0)),s*17-3,s*17+3,G,G+.1,'paint',0),bx(P,*sorted((k*14.6,k*9.6)),s*20-.3,s*20+.3,G,G+.1,'paint',0)) for k in (1,-1) for s in (1,-1)]
def dot(P,x,y,mat,r=.62): cyl(P,x,y,G-.1,r*1.5,.28,'dsteel',seg=12); cyl(P,x,y,G+.1,r,.32,mat,r*.7,10)
def guide(P,pts,step=6.5,line=True):
    """way of the jets on the ground: yellow line in a dark edge with green lights set into it; rounded corners"""
    Q=[V((*pts[0],0))]
    for a,b,c in zip(pts,pts[1:],pts[2:]):
        a,b,c=(V((*q,0)) for q in (a,b,c)); u,w=(a-b).normalized(),(c-b).normalized(); R=min(11,(a-b).length/2,(c-b).length/2); Q+=[(b+u*R)*(1-t)**2+b*2*t*(1-t)+(b+w*R)*t*t for t in (k/8 for k in range(9))]
    Q.append(V((*pts[-1],0)))
    def rib(h,z,m):
        L=[]
        for k,q in enumerate(Q): d=(Q[min(k+1,len(Q)-1)]-Q[max(k-1,0)]).normalized(); n=V((-d.y,d.x,0)); L.append([q+n*h+V((0,0,G)),q-n*h+V((0,0,G)),q-n*h+V((0,0,G+z)),q+n*h+V((0,0,G+z))])
        P.loft(L,mat=m,bevel=0)
    line and (rib(.95,.09,'run'),rib(.42,.13,'painty')); s=step*.5; 
    for a,b in zip(Q,Q[1:]):
        L=(b-a).length
        while s<L: q=a.lerp(b,s/L); dot(P,q.x,q.y,'grn'); s+=step
        s-=L
def arrow(P,x,y,ang):
    with place(P,x,y,ang,0): P.loft([[(-3.2,-.45,z),(.6,-.45,z),(.6,-1.7,z),(3.6,0,z),(.6,1.7,z),(.6,.45,z),(-3.2,.45,z)] for z in (G,G+.14)],mat='paint',bevel=0)
def holdbar(P,x,y0,y1):
    """stop line before the runway: two yellow lines and a row of red lights"""
    [bx(P,x+k,x+k+.5,y0,y1,G,G+.13,'painty',0) for k in (0,1.1)]; n=6; [dot(P,x-1.4,y0+(y1-y0)*(k+.5)/n,'redl') for k in range(n)]
def papi(P,x,y): [(bx(P,x+k*4-1.1,x+k*4+1.1,y-.9,y+.9,G,G+1.5,'yel',.15),bx(P,x+k*4-.8,x+k*4+.8,y-1.05,y-.8,G+.45,G+1.2,'redl' if k<2 else 'lamp',0)) for k in range(4)]
def head(P,c,d,down=.75,w=1.5,h=1.05):
    """one floodlight: deep housing with cooling ribs, bright glass in a frame, bracket; c: middle, d: direction on the ground"""
    c=V(c); d=V((*d,0)).normalized(); f=(d-V((0,0,down))).normalized(); u=V((-d.y,d.x,0)); v=f.cross(u); R=lambda e,a,b:[c+f*e+u*i*a+v*j*b for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))]
    P.loft([R(-.9,w*.45,h*.5),R(-.2,w*.9,h*.9),R(.5,w,h)],mat='dsteel',bevel=.08); P.loft([R(.48,w*.88,h*.84),R(.58,w*.88,h*.84)],mat='lamp',bevel=0); [P.loft([[c+f*e+u*(k*w*.6+t)+v*q for t,q in ((-.07,-h*.95),(.07,-h*.95),(.07,h*.95),(-.07,h*.95))] for e in (-.75,.1)],mat='steel',bevel=0) for k in (-1,-.33,.33,1)]
    [beam(P,c+u*k*w*1.08,c+u*k*w*1.08-V((0,0,h*1.5)),.14,'steel',6) for k in (1,-1)]; beam(P,c+u*w*1.1-V((0,0,h*1.5)),c-u*w*1.1-V((0,0,h*1.5)),.16,'steel',6)
def mast(P,x,y,to,h=46,n=3):
    """apron mast: tapered pole on a concrete foot, platform with rail, two rows of floodlights, red light on top; to: the place it lights"""
    d=V((to[0]-x,to[1]-y,0)).normalized(); s=V((-d.y,d.x,0)); c=V((x,y,G+h)); cyl(P,x,y,G-.2,2.2,1.8,'conc',1.9,12); stripes(P,x-1.3,x+1.3,y-2.0,G+.2,G+1.4); cyl(P,x,y,G+1.5,.95,h-1.5,'steel',.5,12); cyl(P,x,y,G+h-3.2,2.5,.35,'dsteel',seg=12); rail(P,[(x+2.4*math.cos(t),y+2.4*math.sin(t),G+h-2.9) for t in (2*PI*k/8 for k in range(9))],2.0)
    for j,z in enumerate((-.2,2.9)): beam(P,c-s*n*1.9+V((0,0,z-1.4)),c+s*n*1.9+V((0,0,z-1.4)),.24,'steel',8); [head(P,c+s*(i-(n-1)/2)*3.7+d*.9+V((0,0,z+.3)),(d.x,d.y)) for i in range(n)]
    cyl(P,x,y,G+h,.35,5,'steel',.3,8); cyl(P,x,y,G+h+5,.55,1.1,'redl',.35,10); SPOT.append(((x+d.x*3,y+d.y*3,G+h+1),(to[0],to[1],0),1.0,1.9,WHITE))
def bank(P,x,y,z,reach=34):
    """two floodlights on the edge of a roof, looking to -y"""
    bx(P,x-3.3,x+3.3,y-.2,y+1.0,z-.1,z+.5,'dsteel',.08); [head(P,(x+k*1.75,y-.5,z+2.0),(0,-1),.95) for k in (1,-1)]; SPOT.append(((x,y-2.2,z+1.6),(x,y-reach,-z),.22,2.1,WHITE))
def wash(P,x,y,z,to,k=.16): cyl(P,x,y,z-.1,.9,.7,'dsteel',.8,10); cyl(P,x,y,z+.6,.66,.12,'lamp',seg=10); SPOT.append(((x,y,z+1.2),to,k,1.0,(1,.86,.66)))
def beacon(P,x,y,z): cyl(P,x,y,z,.4,.5,'dsteel',seg=10); cyl(P,x,y,z+.5,.62,1.1,'redl',.4,10)
def lights(S):
    """the floodlights as real light; by day only a hint, at night the moon and the lamps are all there is"""
    for at,to,k,ang,col_ in SPOT:
        l=bpy.data.objects.new('f',bpy.data.lights.new('f','SPOT')); S.collection.objects.link(l); l.location=at; l.rotation_euler=(V(to)-V(at)).to_track_quat('-Z','Y').to_euler(); l.data.energy=(150000 if NIGHT else 9000)*k*(1 if k>.3 or not NIGHT else .75 if k>.2 else 2.4); l.data.color=col_; l.data.spot_size=ang; l.data.spot_blend=.75; l.data.shadow_soft_size=1.2
    if NIGHT:
        for m in bpy.data.materials:
            if m.name=='cabin': e=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED').inputs; e['Emission Color'].default_value=(.35,.62,.80,1); e['Emission Strength'].default_value=.45
        q=S.objects['sun']; q.data.energy=.62; q.data.color=(.50,.66,1); b=S.world.node_tree.nodes['Background']; [S.world.node_tree.links.remove(k) for k in list(b.inputs[0].links)]; b.inputs[0].default_value=(.035,.06,.13,1); b.inputs[1].default_value=1.0; S.view_settings.exposure=.95
def setarea(P,x0,x1,y0,y1): AREA[:]=x0,x1,y0,y1; apron(P,[(x0,x1,y0,y1)],mat='floor',step=16)
def cams(c=(0,0),s=1.0,z=12): X,Y=c; return dict(hero=((X,Y,z),(X+150*s,Y-335*s,z+205*s),46),game=((X,Y,z),(X,Y-318*s,z+288*s),48),back=((X,Y,z),(X-150*s,Y+335*s,z+215*s),46),runway=((X+14,Y-54,2),(X+44,Y-194,110),50),offices=((X-2,Y+50,30),(X+45,Y-150,105),42))
def bowser(P,x,y,ang):
    """fuel truck"""
    with place(P,x,y,ang,G): bx(P,-9,8.5,-2.2,2.2,1.5,2.5,'dsteel',.1); [P.lathe((u,k*2.1-.55,1.35),(0,1,0),[(0,1.35),(1.1,1.35)],16,mat='rubber') for u in (-7,-4,5.6) for k in (1,-1)]; P.lathe((-9,0,4.6),(1,0,0),[(-.4,.6),(0,2.1),(11,2.1),(11.4,.6)],24,mat='white'); bx(P,-8.5,1.5,-.8,.8,6.5,7.0,'steel',.1); bx(P,-8.4,1.4,-2.16,2.16,4.3,4.9,'team',.02); P.side([(3.4,2.5),(8.6,2.5),(8.6,4.6),(7.4,7.0),(3.4,7.0)],-2.2,2.2,mat='white',bevel=.2); P.side([(7.5,4.9),(8.35,4.9),(7.35,6.7),(6.6,6.7)],-2.28,2.28,mat='glass',bevel=0); bx(P,8.2,8.75,-1.7,1.7,3.0,3.8,'lamp',0)
def tug(P,x,y,ang):
    with place(P,x,y,ang,G): bx(P,-3.4,3.4,-1.9,1.9,1,2.7,'yel',.2); bx(P,-1.0,1.0,-1.6,1.6,2.7,4.8,'dsteel',.15); bx(P,-.8,1.05,-1.65,1.65,3.2,4.4,'glass',0); [P.lathe((u,k*1.9-.4,1.0),(0,1,0),[(0,1.0),(.8,1.0)],14,mat='rubber') for u in (-2.2,2.2) for k in (1,-1)]
def bombs(P,x,y,ang,n=3):
    """trolley with missiles"""
    with place(P,x,y,ang,G): bx(P,-5,5,-2.4,2.4,1.1,1.6,'yel',.1); [P.lathe((u,k*2-.3,.8),(0,1,0),[(0,.8),(.6,.8)],12,mat='rubber') for u in (-3.6,3.6) for k in (1,-1)]; beam(P,(5,0,1.3),(8,0,.6),.2,'steel')
    with place(P,x,y,ang,G):
        for i in range(n): v=(i-(n-1)/2)*1.6; P.lathe((-4.6,v,2.3),(1,0,0),[(0,.3),(.2,.55),(7.4,.55),(8.6,.35),(9.3,.05)],12,mat='white'); hoop(P,(1.2,v,2.3),(1,0,0),[(0,.6),(.5,.6),(.5,.4),(0,.4)],12,'yel'); [bx(P,-4.4,-3.2,v-.05-1.0*c,v+.05+1.0*c,2.3-.05-1.0*s,2.3+.05+1.0*s,'dsteel',0) for c,s in ((1,0),(0,1))]
def a():
    """A, 8 jets: the original's plan as a fortress. Two hangars on the left look along the runways, six in the back row, between them the command center's own block with radar faces, radome and the control tower"""
    P=Camp(); setarea(P,-136,128,-92,92); R=(-70,-39); [strip(P,-28,127,y,27,y==R[0]) for y in R]
    P.g='left'
    with place(P,-100,-87,PI/2): Z=hall(P,2,33,36,22,'oc',1,deep=19,i=4); [bank(P,x,-1.0,Z+1.4,26) for x in (16.5,49.5)]; Y=floor2(P,3,63,7,33,Z,12.5,None,2.4); Y=floor2(P,7,59,10.5,31,Y,12.5,None,2.4); ac(P,16,20,Y,8,6,4.6,'white',2); ac(P,46,20,Y,7,6,4.6,'tan'); duct(P,[(21,20,Y+1.8),(41,20,Y+1.8)],1.2)
    P.g='back'
    with place(P,-76,42,0):
        Z=hall(P,6,33,48,22,'oocooc',3); rail(P,[(3,2.6,Z+1.8),(195,2.6,Z+1.8)],2.4); F=12.5; P.g='office'
        Y2=floor2(P,3,195,9,44,Z,F,None,2.4); Y3=floor2(P,7,143,13,42,Y2,F,38,2.4); Y4=floor2(P,11,100,16.5,40.5,Y3,F,None,2.2); Y5=floor2(P,15,92,19.5,39,Y4,F,None,2.0); P.g='pad'; H=pad(P,168,26.5,Y2,17.5)
        # stairs in a glass shaft that ties the storeys together, with the name above
        sx,T=114,Y5+5; P.g='stair'; bx(P,sx-7,sx+7,7.5,30,Z-.3,T-3,'conc',.3); bx(P,sx-5,sx+5,6.9,7.6,Z+3,T-5,'cabin',0); [bx(P,x-.25,x+.25,6.5,7.5,Z+2.6,T-4.6,'steel',.05) for x in (sx-5,sx-1.7,sx+1.7,sx+5)]; [bx(P,sx-5.2,sx+5.2,6.4,7.5,z,z+.7,'steel',.05) for z in (Z+2.6,Z+9,Z+15.4,Z+21.8,Z+28.2,Z+34.6,Z+41,T-5)]; bx(P,sx-7.6,sx+7.6,6.9,30.6,T-3,T,'conc',.35); bx(P,sx-7.8,sx+7.8,6.5,7.0,T-2.3,T-.8,'team',.05); bx(P,sx-6.4,sx+6.4,8,29.5,T,T+.2,'roof',0)
        P.g='thin'; [bank(P,33*j,-1.0,Z+1.4) for j in range(1,6)]; [beacon(P,sx+k*6.6,8,T) for k in (1,-1)]; beacon(P,16,21,Y5+2); wash(P,58,21,Y5,(70,27,Y5+16),.05)
        P.g='roofs'; ac(P,25,29,Y5,8,6,4.6,'white',2); ac(P,40,29,Y5,7,6,4.6,'tan'); duct(P,[(30,29,Y5+1.8),(36,29,Y5+1.8)],1.2); prism(P,[(70+6.5*math.cos(t),29+6.5*math.sin(t)) for t in (PI/4*(k+.5) for k in range(8))],Y5-.2,[(70+4.6*math.cos(t),29+4.6*math.sin(t)) for t in (PI/4*(k+.5) for k in range(8))],Y5+5,'conc',.25); P.g='dish'; cyl(P,70,29.5,Y5+5,2.0,8,'steel',seg=20); dish(P,(70,27.5,Y5+15),13,(.30,-.74,.60)); P.g='roofs'; [whip(P,x,36,Y5,h) for x,h in ((19,17),(50,24),(88,15))]; ac(P,132,28,Y3,8,6,4.6,'tan',2)
    jet('comanche',92,68.5,-.9,H)
    P.g='base'; w=block(P,-134,-84,-14,86,G,22,7,4,8,2); bx(P,-135,-83,-15,87,G-.2,G+1.5,'conc2',.3); [slit(P,w[0],u,u+.16,.56,.72) for u in (.10,.74)]; [slit(P,w[1],u,u+.07,.56,.72) for u in (.05,.17,.29,.41)]; [slit(P,w[3],u,u+.07,.56,.72) for u in (.1,.3,.5,.7)]; Z=top_(P,-125.5,-92.5,-5.5,77.5,22)
    P.g='radar'; w=block(P,-124,-92,24,80,Z,66,4.6,3,5,3); bx(P,-124.6,-91.4,23.4,80.6,Z,Z+1.4,'team',.15); radarface(P,w[0],.20,.80); radarface(P,w[1],.24,.70); Y=top_(P,-118.2,-97.8,29.8,74.2,66); cyl(P,-108,56,Y,12.5,4.5,'conc'); cyl(P,-108,56,Y+4.2,14.5,.9,'steel'); rail(P,[(-108+14.2*math.cos(t),56+14.2*math.sin(t),Y+5) for t in (2*PI*k/16 for k in range(17))],2.4); P.g='ball'; radome(P,(-108,56,Y+14.5),18.5); P.g='tower'; ctower(P,-108,7,Z,102,9.6,False)
    P.g='entry'; entry(P,-109,-14,15)
    P.g='slab'; [spot(P,-76,y,0,14) for y in R]; [spot(P,-59.5+33*k,18,-PI/2,26) for k in range(6)]; T,E_=-16.5,-42; guide(P,[(112,T),(E_,T),(E_,-70),(-31,-70)]); [guide(P,[(-59.5+33*k,-7),(-59.5+33*k,T)],5) for k in range(1,6)]; guide(P,[(-59.5,-7),(-59.5,T),(-46,T)],5); guide(P,[(-62,-39),(-31,-39)],4.5); guide(P,[(-62,-70),(E_,-70)],4.5)
    [arrow(P,x,T+4.2,PI) for x in (90,57,24,-9)]; [holdbar(P,-31.5,y-11,y+11) for y in R]; [text(str(k+3),(-59.5+33*k+9.5,1.5,G+.12),6,'painty') for k in range(6)]; [text(str(k+1),(-86,y+9,G+.12),6,'painty') for k,y in enumerate(R)]; papi(P,-10,-87.3); [dot(P,x,y,'cyan',.55) for x,y in [(x,-90.5) for x in range(-90,124,12)]+[(126.5,y) for y in range(-16,38,9)]]
    P.g='stuff'; [twall(P,x,88.5) for x in range(-130,-84,6)]; flagpole(P,-84,-19,G,34); P.g='thin'; [mast(P,x,y,to,h) for x,y,to,h in ((124,37,(72,-24),48),(-93,-24,(-52,-34),48),(-91,-89,(-18,-44),44))]; wash(P,-96,-4,22.4,(-108,7,90)); wash(P,-120,-4,22.4,(-108,7,90)); wash(P,-97,31,66.5,(-108,56,90),.1); wash(P,-119,31,66.5,(-108,56,90),.1); beacon(P,-108,56,98.6); P.g='stuff'; bowser(P,116,26,1.9); tug(P,22,24,.9); bombs(P,53,32,1.57); bombs(P,59,32,1.57); crates(P,118,4,G,3); [barrel(P,x,y,G,m) for x,y,m in ((125,10,'green'),(122.5,12,'rust'),(125.2,13.5,'green'))]; bags(P,[(112,-12,G),(124,-12,G),(126,-4,G)],5)
    for k,x,y,t in (('raptor',-76,R[0],0),('raptor',-59.5,18,-PI/2),('stealth',-26.5,18,-PI/2),('aurora',39.5,18,-PI/2),('raptor',72.5,18,-PI/2),('raptor',20,R[1],0)): jet(k,x,y,t)
    return P,cams((-4,6),1.17,33)
def vhangar(P,d=44,num='1',door='o',w=33):
    """hangar of the original grown up: curved metal roof on a foot of leaning plates, heavy concrete front with cut corners; front at y=0 looking to -y, around x=0"""
    o=14.0; arch=lambda r,e=0,n=22:[((15.0+e)*math.cos(t),9.5+(14.0+e)*math.sin(t)) for t in (PI*k/n for k in range(n+1))]; a=arch(0); P.side(a+arch(0,-1.2)[::-1],3,d-2,mat='white',smooth=True); [P.side(arch(0,.7)+arch(0,-.4)[::-1],y-.6,y+.6,mat='steel',smooth=True) for y in [5+(d-10)*k/4 for k in range(5)]]; P.side(arch(0,-.9),d-3.5,d-1.8,mat='conc',bevel=0)
    for k in (1,-1):
        q=[(k*17.4,2,G),(k*17.4,d-1,G),(k*15.2,d-1,11),(k*15.2,2,11)]; P.loft([[(k*17.4,2,G),(k*17.4,d-1,G),(k*13.6,d-1,G),(k*13.6,2,G)],[(k*15.2,2,11),(k*15.2,d-1,11),(k*13.6,d-1,11),(k*13.6,2,11)]],mat='conc2',bevel=.2); plates_(P,q if k>0 else [q[1],q[0],q[3],q[2]],4,1); bx(P,*sorted((k*15.6,k*13.4)),2,d-1,10.6,11.6,'team',.1)
    bx(P,-o,o,2,d-3,G-.1,G+.1,'slab',0); bx(P,-13.6,13.6,24,25,G,20,'inner',0); bx(P,-13.6,13.6,23.6,24.1,6.5,7.6,'team',0); [bx(P,a_*7-1.8,a_*7+1.8,23.5,24.1,9.4,12.6,'lamp' if a_ else 'dsteel',0) for a_ in (-1,0,1)]
    [P.loft([[(x0,-3.0,G),(x1,-3.0,G),(x1,5,G),(x0,5,G)],[(x0,-1.2,18),(x1,-1.2,18),(x1,5,18),(x0,5,18)]],mat='conc',bevel=.3) for x0,x1 in ((-17.2,-o),(o,17.2))]; P.side([(-17.2,15.4),(17.2,15.4),(17.2,20),(9.5,27),(-9.5,27),(-17.2,20)],-1.8,5,mat='conc',bevel=.35); bx(P,-15.5,15.5,-2.3,-1.6,17.2,18.9,'team',.1); stripes(P,-o,o,-1.85,15.5,16.6); text(num,(0,-1.95,22.6),4.2,'mark',(PI/2,0,0)); [walllamp(P,k*11.5,-1.7,20) for k in (1,-1)]
    [P.loft([[(k*13.6,-7,G),(k*17.4,-7,G),(k*17.4,0,G),(k*13.6,0,G)],[(k*13.9,-6.2,6.5),(k*17.1,-6.2,6.5),(k*17.1,0,13),(k*13.9,0,13)]],mat='conc',bevel=.25) for k in (1,-1)]; [stripes(P,k*15.5-1.5,k*15.5+1.5,-7.15,1.6,5.4) for k in (1,-1)]
    if door=='c': leaf(P,-o+.1,-.12,1,15.4); leaf(P,.12,o-.1,1,15.4)
    else: leaf(P,-o+.1,-o+2.6,1,15.4); leaf(P,o-2.6,o-.1,1,15.4); light(0,12,15,7500,WARM)
    bx(P,-1.9,1.9,5,d-3,23.3,24.1,'steel',.1); [rail(P,[(k*1.8,5,24.1),(k*1.8,d-3,24.1)],2.4) for k in (1,-1)]; [cyl(P,x,y,21.5,1.3,3.2,'steel',seg=14) for x,y in ((6.5,15),(-6.5,31))]
def b():
    """B, 6 jets: the original's curved metal hangars on the command center's leaning concrete, the command center's block with the radome in the middle of the back row"""
    P=Camp(); setarea(P,-128,126,-90,112); R=(-68,-37); [strip(P,-42,125,y,27,y==R[0]) for y in R]
    for k,y in enumerate(R):
        with place(P,-90,y+(0 if k else -1.5),PI/2): vhangar(P,37,str(k+1),'co'[k])
    X=(-62,-27,62,97)
    for k,x in enumerate(X):
        with place(P,x,43,0): vhangar(P,44,str(k+3),'ooco'[k])
    # operations block between the hangars
    w=block(P,-8,43,34,86,G,24,6,5,5,2); bx(P,-9,44,33,87,G-.2,G+1.5,'conc2',.3); [slit(P,w[0],u,u+.13,.58,.74) for u in (.06,.81)]; Z=top_(P,-.5,35.5,41.5,78.5,24); w=block(P,1,34,47,78,Z,50,4.4,4,4,2); bx(P,.4,34.6,46.4,78.6,Z,Z+1.4,'team',.15); radarface(P,w[0],.22,.78); radarface(P,w[1],.22,.78); radarface(P,w[3],.22,.78); Y=top_(P,6.5,28.5,52.5,72.5,50); cyl(P,17.5,62.5,Y,8,4,'conc'); radome(P,(17.5,62.5,Y+9),11.4); entry(P,17.5,34,15); whip(P,8,71,Y,26); [spot(P,x,15,-PI/2,26) for x in X]; [spot(P,-65,y,0,10) for y in R]
    # corner: control tower on a low block; right: helipad on the ground
    w=block(P,-126,-84,-8,84,G,20,6,4,8,2); bx(P,-127,-83,-9,85,G-.2,G+1.5,'conc2',.3); [slit(P,w[1],u,u+.07,.56,.72) for u in (.08,.2,.32)]; [slit(P,w[0],u,u+.18,.56,.72) for u in (.12,.70)]; Z=top_(P,-118.5,-91.5,-.5,76.5,20); ctower(P,-105,18,Z,60,8.4,False); ac(P,-104,48,Z,9,7,5,'tan',2); ac(P,-98,62,Z,7,6,4.6,'white'); duct(P,[(-104,52,Z+1.8),(-104,62,Z+1.8),(-101,62,Z+1.8)],1.3); dish(P,(-111,70,Z+8),6.4,(.3,-.72,.6)); cyl(P,-111,70.6,Z,1.1,6,'steel',seg=18); bx(P,-118,-110,36,42,Z,Z+1.2,'steel')
    for x0,x1,f in ((-84,-9,None),(44,118,96)): w=block(P,x0,x1,84,110,G,27,4,7,3,2); bx(P,x0-1,x1+1,83,111,G-.2,G+1.5,'conc2',.3); Z=top_(P,x0+5,x1-5,89,105,27); Y=floor2(P,x0+6,x1-6,88.5,106,Z,13,f,2.6); ac(P,(x0+x1)/2-14,97,Y,8,6,4.6,'white',2); ac(P,(x0+x1)/2+16,97,Y,7,6,4.6,'tan'); duct(P,[((x0+x1)/2-9,97,Y+1.8),((x0+x1)/2+11,97,Y+1.8)],1.2)
    H=pad(P,104,-6,G-.3,19); jet('comanche',104,-6,-.9,H)
    flagpole(P,-5,24,G,40); [flood(P,x,y,G,30,l,3) for x,y,l in ((80,30,(-.4,-1)),(-84,-14,(1,-.2)))]; bowser(P,46,14,1.45); tug(P,-8,-10,.2); bombs(P,-9,10,1.57); bombs(P,79.5,24,1.57); crates(P,44,28,G,3); bags(P,[(112,18,G),(122,18,G),(124,26,G)],5)
    for k,x,y,t in (('raptor',-64,R[1],0),('stealth',X[0],15,-PI/2),('raptor',X[1],15,-PI/2),('aurora',X[2],15,-PI/2),('raptor',30,R[0],0)): jet(k,x,y,t)
    return P,cams((-2,10),1.03,18)
def c():
    """C, 8 jets on the smallest ground: both runways in the middle; behind them the command center's block with four hangars, in front four open places between leaning blast walls"""
    P=Camp(); setarea(P,-116,114,-106,100); R=(-38,-9); X=[-43+33*k for k in range(4)]; [strip(P,-112,113,y,26,False) for y in R]
    with place(P,X[0]-16.5,54,0): Z=hall(P,4,33,44,22,'ooco',5); Y=floor2(P,3,129,12,39,Z,15.5,66); rail(P,[(3,2.6,Z+1.8),(129,2.6,Z+1.8)],2.4); V3=floor2(P,14,54,17,34.5,Y,12,None,2.6); ac(P,25,26,V3,8,6,4.6,'white',2); ac(P,43,26,V3,7,6,4.6,'tan'); dish(P,(88,25,Y+9),7.6,(.3,-.72,.6)); cyl(P,88,25.6,Y,1.2,7,'steel',seg=18); ac(P,68,25,Y,8,6,4.6,'tan',2); ac(P,110,25,Y,8,6,4.6,'white',2); duct(P,[(93,26,Y+1.8),(106,26,Y+1.8)],1.2)
    w=block(P,-114,-62,30,98,G,24,6.5,5,6,2); bx(P,-115,-61,29,99,G-.2,G+1.5,'conc2',.3); [slit(P,w[0],u,u+.13,.58,.74) for u in (.06,.81)]; [slit(P,w[3],u,u+.09,.58,.74) for u in (.1,.3,.6,.8)]; Z=top_(P,-106,-70,38,90,24); w=block(P,-106,-70,52,90,Z,52,4.6,4,4,2); bx(P,-106.6,-69.4,51.4,90.6,Z,Z+1.4,'team',.15); radarface(P,w[0],.22,.78); radarface(P,w[1],.22,.78); Y=top_(P,-100,-76,58,84,52); cyl(P,-88,72,Y,8.5,4,'conc'); radome(P,(-88,72,Y+9.6),12.4); whip(P,-98,82,Y,28); entry(P,-88,30,15)
    w=block(P,76,112,44,98,G,20,5,3,5,2); [slit(P,w[1],u,u+.09,.56,.72) for u in (.15,.35,.6)]; Z=top_(P,82,106,50,92,20); ctower(P,94,64,Z,60,8.2,False); ac(P,94,86,Z,9,6,4.6,'white',2)
    # front places: low walls between them, so that the camera sees the jets
    for k in range(5): x=X[0]-16.5+33*k; P.loft([[(x-2.6,-104,G),(x+2.6,-104,G),(x+2.6,-56,G),(x-2.6,-56,G)],[(x-1.3,-103,9.5),(x+1.3,-103,9.5),(x+1.3,-62,9.5),(x-1.3,-62,9.5)]],mat='conc2',bevel=.3); [plates_(P,[(x+s*2.6,-104 if s>0 else -56,G),(x+s*2.6,-56 if s>0 else -104,G),(x+s*1.3,-62 if s>0 else -103,9.5),(x+s*1.3,-103 if s>0 else -62,9.5)],4,1) for s in (1,-1)]; stripes(P,x-2,x+2,-55.9,1.2,4.4,d=1); bx(P,x-1.5,x+1.5,-103.2,-61.8,9.3,10.3,'conc',.15)
    for x in X: q=[(x-14,-105,G),(x+14,-105,G),(x+14,-102.6,6),(x-14,-102.6,6)]; P.loft([[q[0],q[1],(x+14,-99,G),(x-14,-99,G)],[q[3],q[2],(x+14,-101,6),(x-14,-101,6)]],mat='conc2',bevel=.2); plates_(P,q,3,1); spot(P,x,-78,PI/2,20); spot(P,x,28,-PI/2,24)
    H=pad(P,93,-79,G-.3,19); jet('comanche',93,-79,2.3,H)
    with place(P,-88,-84,0): w=block(P,-22,22,-16,14,G,15,4,4,3,1); bx(P,-22.6,22.6,-16.6,14.6,G,G+1.4,'team',.1); Z=top_(P,-17,17,-11,9,15); [(cyl(P,x,-1,Z,6.4,7,'white',seg=32),hoop(P,(x,-1,Z+3),(0,0,1),[(0,6.5),(1.2,6.5),(1.2,6.2),(0,6.2)],32,'team'),cyl(P,x,-1,Z+7,6.0,.6,'steel',5.4,32)) for x in (-9,8)]; text('FUEL',(0,-15.1,9.4),4.6,'white',(PI/2-.27,0,0))
    flagpole(P,-58,40,G,40); [flood(P,x,y,G,30,l,3) for x,y,l in ((-112,24,(1,-.5)),(110,-54,(-1,.3)))]; bowser(P,-98,-60,.1); tug(P,-60,10,.3); bombs(P,79,10,1.57); crates(P,84,34,G,3); bombs(P,100,12,.1)
    for k,x,y,t in (('raptor',X[0],28,-PI/2),('stealth',X[1],28,-PI/2),('aurora',X[3],28,-PI/2),('raptor',X[0],-78,PI/2),('raptor',X[1],-78,PI/2),('stealth',X[3],-78,PI/2),('raptor',-78,R[0],0)): jet(k,x,y,t)
    return P,cams((0,0),1.02,16)
def family():
    """design A beside the command center, to compare the style"""
    P,_=a(); n=AREA[:]
    with place(P,-236,-8,0): hq.b(P)
    AREA[:]=-322,n[1],n[2],n[3]; return P,dict(hero=((-88,4,10),(40,-520,330),45))
def asphalt(mats,rows):
    """new asphalt as it really looks: stone grain, lanes laid side by side, rubber where the jets touch down and brake, paint a little thinner where the wheels roll"""
    def tools(m):
        N,K=m.node_tree.nodes,m.node_tree.links; B=next(n for n in N if n.type=='BSDF_PRINCIPLED'); g=N.new('ShaderNodeNewGeometry'); x=N.new('ShaderNodeSeparateXYZ'); K.new(g.outputs['Position'],x.inputs[0])
        def ma(op,a,b=0.,cl=False):
            q=N.new('ShaderNodeMath'); q.operation=op; q.use_clamp=cl
            for i,v in zip(q.inputs,(a,b)):
                if isinstance(v,(int,float)): i.default_value=v
                else: K.new(v,i)
            return q.outputs[0]
        def noise(sx,sy,d=4,off=0): v=N.new('ShaderNodeVectorMath'); v.operation='MULTIPLY_ADD'; K.new(g.outputs['Position'],v.inputs[0]); v.inputs[1].default_value=(sx,sy,1); v.inputs[2].default_value=(off,off,off); t=N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=1; t.inputs['Detail'].default_value=d; K.new(v.outputs[0],t.inputs['Vector']); return t.outputs[0]
        def ramp(v,a,b,lo,hi): q=N.new('ShaderNodeMapRange'); q.interpolation_type='SMOOTHSTEP'; K.new(v,q.inputs[0]); [setattr(q.inputs[i+1],'default_value',e) for i,e in enumerate((a,b,lo,hi))]; return q.outputs[0]
        def scale(f): c=B.inputs['Base Color'].links[0].from_socket; v=N.new('ShaderNodeVectorMath'); v.operation='SCALE'; K.new(c,v.inputs[0]); K.new(f,v.inputs['Scale']); K.new(v.outputs[0],B.inputs['Base Color'])
        return N,K,B,x.outputs,ma,noise,ramp,scale
    N,K,B,(X,Y,Z),ma,noise,ramp,scale=tools(mats['run'])
    scale(ramp(noise(.035,.06,5),.34,.66,.82,1.30)); scale(ramp(noise(3.2,3.2,3,7),.30,.70,.62,1.50)); scale(ramp(noise(.02,.55,3,31),.35,.65,.90,1.12))      # patches, stones, the lanes of the paver
    near=None
    for y in rows: d=ma('ABSOLUTE',ma('SUBTRACT',ma('ABSOLUTE',ma('SUBTRACT',Y,y)),3.4)); near=d if near is None else ma('MINIMUM',near,d)
    lane=ramp(near,.6,3.4,1,0); skid=ma('MULTIPLY',ramp(noise(.016,1.7,4,55),.50,.64,0,1),lane); ends=ma('MAXIMUM',ramp(ma('ABSOLUTE',ma('SUBTRACT',X,0)),18,48,1,0),ramp(ma('ABSOLUTE',ma('SUBTRACT',X,88)),14,40,1,.0)); scale(ma('SUBTRACT',1,ma('MULTIPLY',ma('MULTIPLY',skid,ends),.88)))
    seam=ma('ABSOLUTE',ma('SUBTRACT',ma('FRACT',ma('DIVIDE',X,26.0)),.5)); scale(ramp(seam,.004,.010,.55,1)); K.new(ramp(noise(.05,.08,4,12),.3,.7,.50,.80),B.inputs['Roughness'])
    for k in ('paint','painty'): N,K,B,_,ma,noise,ramp,scale=tools(mats[k]); scale(ramp(noise(.9,1.4,7,3),.34,.52,.58,1)); scale(ramp(noise(.10,.12,4,9),.35,.65,.84,1.03))
ALL=dict(a=a,b=b,c=c,family=family)
# --- things of the original game: aircraft, and the airfield itself
_I={}
def pmat(n,cut,k=1.0):
    if (n,cut) in _I: return _I[n,cut]
    m=bpy.data.materials.new('o_'+n); m.use_nodes=True; N=m.node_tree.nodes; K=m.node_tree.links; B=next(x for x in N if x.type=='BSDF_PRINCIPLED'); B.inputs['Roughness'].default_value=.6; f=W+n+'.png'
    if n.startswith('housecolor'): B.inputs['Base Color'].default_value=(.02,.06,.25,1)
    if os.path.exists(f) and not n.startswith('housecolor'): t=N.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f); K.new(t.outputs[0],B.inputs['Base Color'])
    if cut and n[:2]!='av' and os.path.exists(f): q=N.new('ShaderNodeMath'); q.operation='GREATER_THAN'; q.inputs[1].default_value=.38; K.new(t.outputs[1],q.inputs[0]); K.new(q.outputs[0],B.inputs['Alpha'])
    _I[n,cut]=m; return m
def put(S,name,at=(0,0,0),ang=0,tilt=(0,0)):
    e=bpy.data.objects.new(name,None); S.collection.objects.link(e); R=pickle.load(open(W+name+'.pkl','rb')); low=min(p[2] for r in R for p in r[1]) if name!='airfield' else 0; e.location=(at[0],at[1],at[2]-low+(.15 if name!='airfield' else 0)); e.rotation_euler=(tilt[0],tilt[1],ang)
    for nm,v,t,uv,ids in R:
        me=bpy.data.meshes.new(nm); me.from_pydata(v,[],t); ul=me.uv_layers.new(); use=sorted({tuple(i) for i in ids}); [me.materials.append(pmat(*u)) for u in use]
        for p,i in zip(me.polygons,ids):
            p.material_index=use.index(tuple(i))
            for l in p.loop_indices: ul.data[l].uv=uv[me.loops[l].vertex_index]
        o=bpy.data.objects.new(nm,me); S.collection.objects.link(o); o.parent=e
if __name__=='__main__':
    import time; n,out,q,*views=sys.argv[sys.argv.index('--')+1:]; t=time.time(); bpy.ops.wm.read_factory_settings(use_empty=True); final=q=='final'; S=studio(*((1400,880) if final else (1000,625)),14 if final else 6); mats=look(); [setattr(mats[k].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'],'default_value',v) for k,v in (('redl',9 if NIGHT else 5),('cyan',8 if NIGHT else 4),('grn',7 if NIGHT else 4),('lamp',14 if NIGHT else 4),('winlit',1.5 if NIGHT else .42))]
    asphalt(mats,dict(c=(-38,-9),b=(-68,-37)).get(n,(-70,-39)))
    if n=='orig': AREA[:]=-113,113,-73,73; cs=cams((-4,6),1.17,33); put(S,'airfield'); [jet(k,x,y,a,.3) for k,x,y,a in (('raptor',-21,23,-PI/2),('stealth',10,23,-PI/2),('raptor',-56,-49,0),('aurora',-56,-13,0),('comanche',67,42,-.9))]
    else: P,cs=ALL[n](); finish(P,mats); print('BUILT',n,len(P.hi.faces),f'{time.time()-t:.0f}s',flush=True)
    ground(mats,lambda x,y:AREA[0]-2<x<AREA[1]+2 and AREA[2]-2<y<AREA[3]+2); [put(S,*j) for j in JETS]; volumes(S); S.view_settings.exposure=.72; S.world.node_tree.nodes['Background'].inputs[1].default_value=.145; lights(S)
    if os.environ.get('CAM'): e=[float(q) for q in os.environ['CAM'].split(',')]; cs=dict(zoom=(e[:3],e[3:6],e[6]))
    for v in views or [*cs]: shoot(S,*cs[v],os.path.join(out,f'{n}_{v}{"_night" if NIGHT else ""}{"" if final else "_d"}.jpg')); print('SHOT',v,f'{time.time()-t:.0f}s',flush=True)
