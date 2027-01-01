"""Three ideas for the American barracks as a walled training camp, 1.2 times the size of the original (106 x 132 units). The gate looks to -y; the
middle stays open from the yard to the gate, because that is where the soldiers walk out. In the game the camp is seen from the front left.
blender -b --factory-startup --python barracks.py -- <a|b|c> <out folder> <draft|final> [view...]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from hq import *; import real
from contextlib import contextmanager
M.update(wood=('metal',(150,118,78),(116,88,56),.85,0),woodd=('metal',(104,78,50),(80,60,38),.85,0),pit=('cloth',(176,146,102),(150,120,80),1,0),earth=('cloth',(150,116,76),(122,92,58),1,0),track=('slab',(150,84,62),(122,66,48),.95,0),rope=('cloth',(168,144,100),(140,118,80),1,0),navy=('metal',(40,66,112),(32,54,92),.5,.05),red=('metal',(150,44,34),(120,34,28),.6,.05)); kit.MATS[:]=list(M)
G=1.0; PI=math.pi; DMG=0
class Camp(P_):
    """g names the piece that the next shapes belong to; the game version is painted piece by piece (bargame.py)"""
    g=''
    def meshes(s): return [s.hi]
@contextmanager
def piece(P,g): k,P.g=P.g,g; yield; P.g=k
@contextmanager
def place(P,x,y,ang=0,z=0):
    """what is built inside around the origin is turned and moved to its place"""
    n,t={id(b):len(b.verts) for b in P.meshes()},len(real.TEXT); yield; c,s=math.cos(ang),math.sin(ang); f=lambda p:(x+p[0]*c-p[1]*s,y+p[0]*s+p[1]*c,z+p[2])
    for b in P.meshes():
        b.verts.ensure_lookup_table()
        for v in b.verts[n.get(id(b),0):]: v.co=f(v.co)
    for i in range(t,len(real.TEXT)): w,at,size,mat,r=real.TEXT[i]; real.TEXT[i]=(w,f(at),size,mat,(r[0],r[1],r[2]+ang))
# --- weapons: side views, 1 = the length of a rifle; drawn about a third larger than life so that they can be read from the game's camera
GUNS=dict(rifle=[(-.5,-.10),(-.5,.05),(-.30,.05),(-.26,.07),(-.05,.07),(-.05,.12),(.02,.12),(.02,.07),(.22,.06),(.22,.035),(.38,.035),(.38,.08),(.40,.08),(.40,.035),(.5,.035),(.5,.01),(.22,.01),(.22,-.02),(.02,-.02),(.05,-.17),(-.03,-.18),(-.06,-.02),(-.12,-.02),(-.17,-.14),(-.23,-.14),(-.20,-.02),(-.28,-.02)],
  mg=[(-.55,-.10),(-.55,.05),(-.32,.05),(-.28,.09),(0,.09),(.03,.13),(.10,.13),(.10,.07),(.30,.07),(.30,.04),(.62,.04),(.62,0),(.38,0),(.44,-.2),(.41,-.2),(.34,0),(.06,-.01),(.06,-.17),(-.10,-.17),(-.10,-.02),(-.16,-.02),(-.20,-.14),(-.26,-.14),(-.24,-.02),(-.34,-.02)],
  pistol=[(-.16,.0),(-.16,.07),(.16,.07),(.16,0),(0,0),(-.02,-.05),(-.06,-.05),(-.08,-.17),(-.17,-.17),(-.13,0)])
def gun(P,c,u,v,L=5,kind='rifle',mat='dsteel',t=.35):
    """u: the way the barrel points, v: up of the gun"""
    c,u,v=V(c),V(u).normalized(),V(v).normalized(); n=u.cross(v); Q=[c+(u*a+v*b)*L for a,b in GUNS[kind]]; P.loft([[p for p in Q],[p+n*t for p in Q]],mat=mat,bevel=0)
def crossed(P,c,r,up,L=10,mat='mark',t=.06):
    """badge of the infantry: two crossed rifles. r: to the right, up: up, both in the plane of the wall or roof"""
    c,r,up=V(c),V(r).normalized(),V(up).normalized(); n=r.cross(up); [gun(P,c+n*(.05+.02*(k>0)),r*k+up*.62,(up-r*k*.62)*1,L,'rifle',mat,t*(1 if k>0 else -1)) for k in (1,-1)]
def table(P,w=11,d=4,h=3.4,load='rifle',cover='tan'):
    bx(P,-w/2,w/2,-d/2,d/2,h-.3,h,cover); [bx(P,x-.2,x+.2,y-.2,y+.2,0,h-.3,'dsteel',0) for x in (-w/2+.5,w/2-.5) for y in (-d/2+.4,d/2-.4)]; n={'rifle':4,'mg':3,'pistol':5}[load]
    if load=='pistol': [gun(P,(-w/2+w*(i+.5)/5,y,h),(.3,1,0),(-1,.3,0),6.5,'pistol') for i in range(5) for y in (-1,1.1)]
    else: [gun(P,(-w/2+w*(i+.55)/n,0,h),(.25,1,0),(-1,.25,0),4.4 if load=='mg' else 4.8,load) for i in range(n)]
def rack(P,w=12,n=7,h=6.4,kind='rifle'):
    """rifles standing in a row, front to -y"""
    bx(P,-w/2,w/2,.5,.9,0,h,'wood'); bx(P,-w/2,w/2,-1,.9,0,.6,'woodd'); [bx(P,x-.25,x+.25,-1,1,0,h+.3,'woodd') for x in (-w/2,w/2)]; bx(P,-w/2,w/2,-.5,.5,h*.60,h*.60+.35,'woodd')
    [gun(P,(-w/2+w*(i+.5)/n+.17,-.35,.75+h*.42),(0,.06,1),(0,-1,0),h*.86,kind) for i in range(n)]
def wallboard(P,w=12,h=7):
    """board on a wall with pistols and machine pistols in rows, front to -y"""
    bx(P,-w/2,w/2,-.3,0,0,h,'pv'); [bx(P,-w/2-.2,w/2+.2,-.45,0,z,z+.3,'steel',0) for z in (-.15,h-.15)]; [gun(P,(-w/2+w*(i+.55)/4,-.3,h*.28),(1,0,0),(0,0,1),8,'pistol',t=.3) for i in range(4)]; [gun(P,(-w/2+w*(i+.5)/2,-.3,h*q),(1,0,0),(0,0,1),5,'rifle',t=.3) for i in range(2) for q in (.52,.80)]
def ammo(P,n=3,seed=1):
    r=random.Random(seed)
    for i in range(n):
        for k in range(2 if i%2==0 else 1): box_(P,i*4.4,0,k*2,4,2.6,1.9,'green',r.uniform(-.12,.12)); bx(P,i*4.4-.9,i*4.4+.9,-1.42,-1.34,k*2+.8,k*2+1.3,'marky',0)
# --- shooting range
def man(P,x,y,z,s=1.0,mat='green'):
    """shape of a man on a board, looks to -y"""
    q=[(-1.5,0),(-1.5,2.9),(-.9,3.5),(-.55,3.6),(-.75,4.1),(-.75,4.9),(-.4,5.4),(.4,5.4),(.75,4.9),(.75,4.1),(.55,3.6),(.9,3.5),(1.5,2.9),(1.5,0)]; P.side([(x+a*s,z+1.6*s+b*s) for a,b in q],y-.12,y+.12,mat=mat,bevel=0); bx(P,x-.2,x+.2,y,y+.4,z,z+3*s,'woodd',0); bx(P,x-1.2,x+1.2,y-.9,y+1.1,z,z+.3,'woodd',0)
    P.lathe((x,y-.13,z+3.6*s),(0,-1,0),[(0,1.05*s),(.05,1.05*s)],20,mat='mark'); P.lathe((x,y-.18,z+3.6*s),(0,-1,0),[(0,.45*s),(.06,.45*s)],14,mat='red')
def bull(P,x,y,z,r=2.2):
    """round target on a stand"""
    bx(P,x-r-.3,x+r+.3,y,y+.35,z+1.2,z+1.8+2*r,'wood'); [bar(P,(x+k*r*.8,y+.6,z),(x+k*r*.8,y+.4,z+1.6+2*r),.18,'woodd') for k in (1,-1)]; [P.lathe((x,y-.02*i,z+1.5+r),(0,-1,0),[(0,r*q),(.05+.02*i,r*q)],28,mat=m) for i,(q,m) in enumerate(((1,'mark'),(.76,'black'),(.55,'mark'),(.32,'red')))]
def berm(P,x0,x1,y0,y1,z,h,mat='earth'):
    """bank of earth that stops the bullets; steep to the front, with a wall of sleepers below"""
    rnd=random.Random(4); nx,ny=max(6,int((x1-x0)/1.8)),8; f=lambda v:h*min(1,(v/.62))**.75 if v<.72 else h*(1-(v-.72)*1.1); p=[(x0+(x1-x0)*i/nx,y0+(y1-y0)*j/ny,z+max(0,f(j/ny))+(rnd.uniform(-.45,.45) if 0<j else 0)) for j in range(ny+1) for i in range(nx+1)]
    P.add(p+[(x,y,z-.5) for x,y,_ in p],[[j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i] for j in range(ny) for i in range(nx)],mat=mat,smooth=True,bevel=0); [P.add([(x,y0+(y1-y0)*j/ny,z+max(0,f(j/ny))) for j in range(ny+1)]+[(x,y1,z),(x,y0,z)],[list(range(ny+3))],mat=mat,bevel=0) for x in (x0,x1)]; P.add([p[ny*(nx+1)+i] for i in range(nx+1)]+[(x1,y1,z),(x0,y1,z)],[list(range(nx+3))],mat=mat,bevel=0)
    [bx(P,x0,x1,y0-.9-.02*i,y0-.1,z+i*.95,z+i*.95+.9,'woodd') for i in range(3)]; [bx(P,x-.45,x+.45,y0-1.6,y0-.8,z,z+3.6,'wood') for x in (x0+.6+(x1-x0-1.2)*i/max(1,round((x1-x0)/8)) for i in range(round((x1-x0)/8)+1))]
def firing(P,x0,x1,y0,y1,z,n,roof='sheet',shed=True,bermh=10,dist=(.45,.70,.93)):
    """lanes from the firing line at y0 to the bank of earth at y1"""
    g=P.g; P.g='slab'
    w=(x1-x0)/n; bx(P,x0,x1,y0+10,y1,z-.4,z+.12,'pit',0); e=y1-10; P.g='berm'; berm(P,x0,x1,e,y1,z,bermh); P.g='slab'
    for i in range(n+1):
        x=x0+w*i; x=min(max(x,x0+.3),x1-.3); bx(P,x-.25,x+.25,y0+10,e-1.5,z,z+.9,'woodd',0); P.g='shed'; bx(P,x-.25,x+.25,y0+3,y0+10,z,z+5.4,'wood'); P.g='slab'
    for i in range(n):
        P.g='shed'; x=x0+w*(i+.5); bx(P,x-w/2+.5,x+w/2-.5,y0+8.2,y0+9.8,z+2.9,z+3.3,'wood'); [bx(P,x+k*(w/2-.9)-.2,x+k*(w/2-.9)+.2,y0+8.4,y0+9.6,z,z+2.9,'woodd',0) for k in (1,-1)]; gun(P,(x-.3,y0+8.6,z+3.35),(.12,1,0),(-1,.12,0),4.6,'mg' if i%3==1 else 'rifle'); P.g='slab'; bx(P,x-1.5,x+1.5,y0+2.4,y0+7.4,z,z+.25,'green',.1); text(str(i+1),(x,y0+12.6,z+.16),3.0,'mark')
        for j,t in enumerate(dist):
            y=y0+10+(e-y0-10)*t; P.g='cut'
            if (i+j)%3==2: bull(P,x,y,z+.1,min(2.2,w*.34))
            else: man(P,x+(.6 if j%2 else -.6),y,z+.1,1.0,'green' if (i+j)%2 else 'tan')
    P.g='slab'
    for t in (.33,.66): y=y0+10+(e-y0-10)*t; bx(P,x0+.3,x1-.3,y-.2,y+.2,z+.1,z+.2,'marky',0)
    if shed:
        P.g='shedroof'; [beam(P,(x,y,z),(x,y,z+h),.35,'steel',8) for x in (x0+.5,(x0+x1)/2,x1-.5) for y,h in ((y0+.8,11.4),(y0+10,9.6))]; P.front([(y0-.6,z+11.6),(y0+11,z+9.4),(y0+11,z+9.8),(y0-.6,z+12)],x0-.6,x1+.6,mat=roof,bevel=.05); bx(P,x0-.7,x1+.7,y0-.9,y0-.5,z+11.1,z+12.2,'team',.05); [bx(P,x0-.4,x1+.4,y-.25,y+.25,h,h+.5,'steel',0) for y,h in ((y0+.8,z+10.9),(y0+10,z+9.1))]
    P.g=g
# --- obstacles
def tyres(P,x,y,z,n=5,r=1.75):
    for i in range(n):
        for k in (1,-1): hoop(P,(x+k*r*1.03,y+i*r*1.55+(k>0)*r*.8,z),(0,0,1),[(0,r),(.5,r*1.08),(1.0,r),(1.0,r*.55),(0,r*.55)],22,'rubber')
def climb(P,w=12,h=11):
    """timber wall to climb over, with ropes; front to -y"""
    n=int(h/1.1); [bx(P,-w/2,w/2,-.35,.35,i*h/n+.03,(i+1)*h/n-.03,'wood' if i%3 else 'woodd',.06) for i in range(n)]; [(bx(P,x-.45,x+.45,.3,1.2,0,h+.3,'woodd'),bar(P,(x,1,h*.8),(x,5.5,0),.35,'woodd')) for x in (-w/2+.5,0,w/2-.5)]; bx(P,-w/2-.2,w/2+.2,-.6,.9,h,h+.5,'woodd')
    for x in (-w*.3,0,w*.3): beam(P,(x,-.55,h+.4),(x+.2,-.9,.3),.16,'rope',6); [P.lathe((x+.2*q,-.55-.35*q,h*(1-q)),(0,0,1),[(-.25,.1),(0,.34),(.25,.1)],8,mat='rope') for q in (.2,.4,.6,.8)]
def net(P,w=13,h=13,d=7):
    """frame with a climbing net on both sides; front to -y"""
    [(beam(P,(x,k*d/2,0),(x,0,h),.42,'woodd',8)) for x in (-w/2,w/2) for k in (1,-1)]; beam(P,(-w/2-.8,0,h),(w/2+.8,0,h),.45,'wood',10); at=lambda u,t,k:V((-w/2+w*u,k*(d/2)*(1-t),h*t-.35*math.sin(PI*t)*0)); n,m=10,9
    for k in (1,-1): [beam(P,at(i/n,.03,k),at(i/n,1,k),.11,'rope',5) for i in range(1,n)]; [beam(P,at(0,j/m,k),at(1,j/m,k),.11,'rope',5) for j in range(1,m)]
def monkey(P,L=18,w=4.4,h=8.6,mat='yel'):
    """bars to swing along, in y"""
    [beam(P,(x,y,0),(x,y,h),.26,mat,8) for x in (-w/2,w/2) for y in (-L/2,0,L/2)]; [beam(P,(x,-L/2,h),(x,L/2,h),.24,mat,8) for x in (-w/2,w/2)]; [beam(P,(-w/2,-L/2+L*i/12,h),(w/2,-L/2+L*i/12,h),.15,'steel',6) for i in range(13)]
def crawl(P,w=10,L=16,h=2.6):
    """low wire over sand, in y"""
    [beam(P,(x,y,0),(x,y,h),.18,'woodd',6) for x in (-w/2,0,w/2) for y in (-L/2+L*i/4 for i in range(5))]; [beam(P,(-w/2,y,h-.1),(w/2,y,h-.1),.06,'dsteel',4) for y in (-L/2+L*i/8 for i in range(9))]; [beam(P,(a,-L/2+L*i/4,h-.1),(b,-L/2+L*(i+1)/4,h-.1),.06,'dsteel',4) for i in range(4) for a,b in ((-w/2,0),(0,-w/2),(0,w/2),(w/2,0),(-w/2,-w/2),(w/2,w/2))]
def hurdles(P,w=8,n=3,step=5): [(beam(P,(-w/2,i*step,2.2+i*.9),(w/2,i*step,2.2+i*.9),.55,'wood',10),[beam(P,(x,i*step,0),(x,i*step,2.9+i*.9),.35,'woodd',8) for x in (-w/2+.6,w/2-.6)]) for i in range(n)]
def balance(P,L=18): beam(P,(0,-L/2,2.0),(0,L/2,2.0),.55,'wood',10); [(bar(P,(-1.3,y,0),(0,y,1.7),.25,'woodd'),bar(P,(1.3,y,0),(0,y,1.7),.25,'woodd')) for y in (-L/2+1,0,L/2-1)]
def pit(P,x0,x1,y0,y1,z):
    """sand between sleepers; closed from below, so that it is clear which side is up"""
    rnd=random.Random(int(x0*3+y0)); nx,ny=max(3,int((x1-x0)/2)),max(3,int((y1-y0)/2)); p=[(x0+(x1-x0)*i/nx,y0+(y1-y0)*j/ny,z+.15+rnd.uniform(-.12,.16)) for j in range(ny+1) for i in range(nx+1)]; R=[i for i in range(nx+1)]+[j*(nx+1)+nx for j in range(1,ny+1)]+[ny*(nx+1)+i for i in range(nx-1,-1,-1)]+[j*(nx+1) for j in range(ny-1,0,-1)]; k=len(p); P.add(p+[(*p[i][:2],z-.5) for i in R],[[j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i] for j in range(ny) for i in range(nx)]+[[R[i],R[(i+1)%len(R)],k+(i+1)%len(R),k+i] for i in range(len(R))]+[[k+i for i in range(len(R))]],mat='pit',smooth=True,bevel=0); [bx(P,a,b,c,d,z-.4,z+.65,'woodd') for a,b,c,d in ((x0-.5,x1+.5,y0-.5,y0+.3),(x0-.5,x1+.5,y1-.3,y1+.5),(x0-.5,x0+.3,y0,y1),(x1-.3,x1+.5,y0,y1))]
# --- buildings
def block(P,x0,x1,y0,y1,z0,z1,i,nx,ny,rows=2,mat='conc',skip=()):
    """sloping block with cast plates, as on the command center; gives back its walls (front, right, back, left)"""
    lo,hi=rect(x0,x1,y0,y1),rect(x0,x1,y0,y1,i); prism(P,lo,z0,hi,z1,'conc2',.3); W=[((*lo[k],z0),(*lo[(k+1)%4],z0),(*hi[(k+1)%4],z1),(*hi[k],z1)) for k in range(4)]
    for k,q in enumerate(W):
        n=nx if k%2==0 else ny; [plate(P,q,a/n+.004,(a+1)/n-.004,b/rows+.006,(b+1)/rows-.006,-.3,.6,mat,.16) for a in range(n) for b in range(rows) if (k,a,b) not in skip]
    return W
def slit(P,q,u0,u1,v0,v1): plate(P,q,u0,u1,v0,v1,.4,.75,'black',0); plate(P,q,u0+.004,u1-.004,v0+.01,v1-.015,.7,.8,'glass',0); plate(P,q,u0-.015,u1+.015,v1,v1+.07,.3,2.1,'steel',.1); plate(P,q,u0-.015,u1+.015,v0-.05,v0,.3,1.3,'conc',.1); [plate(P,q,u-.006,u+.006,v0,v1+.05,.3,1.8,'steel',.05) for u in (u0-.008,u1+.008)]
def eaves(P,x0,x1,y0,y1,z,r=7,mat='sheet'):
    """the curved metal roof edges of the original, along both long sides (y)"""
    for s in (-1,1):
        cx=x1-r if s>0 else x0+r; a,b=(0,PI/2) if s>0 else (PI,PI/2); P.side(arc(cx,z,r+.9,a,b,16)+arc(cx,z,r+.3,b,a,16),y0-.8,y1+.8,mat=mat,smooth=True); n=max(2,round((y1-y0)/8)); [P.side(arc(cx,z,r+1.2,a,b,16)+arc(cx,z,r+.5,b,a,16),max(y0-.9,y-.3),min(y1+.9,y+.3),mat='steel',smooth=True) for y in (y0-.6+(y1-y0+1.2)*i/n for i in range(n+1))]; [P.side([(cx,z)]+arc(cx,z,r+.3,a,b,12),y-.2,y+.2,mat='sheetd',bevel=0) for y in (y0+.4,y1-.4)]
def hut(P,w,L,h,roof=True,base='conc',wall='sheet',win=(1,1),storeys=1,mast=False):
    """hut of the original, grown up: ribbed walls on a concrete foot, blue band, curved metal roof edges. Long in y, around the origin"""
    x,y=w/2,L/2; bx(P,-x,x,-y,y,0,h,wall,.1); prism(P,rect(-x-1.3,x+1.3,-y-1.3,y+1.3),0,rect(-x-.3,x+.3,-y-.3,y+.3),4,base,.2); bx(P,-x-.5,x+.5,-y-.5,y+.5,h-1.3,h,'team',.1); bx(P,-x-.9,x+.9,-y-.9,y+.9,h,h+.6,'steel',.1); bx(P,-x+.5,x-.5,-y+.5,y-.5,h+.5,h+.9,'roof',0); eaves(P,-x,x,-y,y,h+.5,min(6,w*.24)) if roof else None
    for s in range(storeys):
        z=5.6+s*(h-3)/storeys; n=max(1,int(L/9))
        for k,on in zip((1,-1),win):
            if on: [window(P,(k*x,-y+L*(i+.5)/n-1.5*k),(k*x,-y+L*(i+.5)/n+1.5*k),z,z+3.6,(k,0),bars=1) for i in range(n)]
    [beam(P,(k*(x+.35),-y+.8,1),(k*(x+.35),-y+.8,h),.22,'steel',8) for k in (1,-1)]
def door(P,x,y,z,ang=0,mat='green',roof=True):
    """door with a small roof; looks to -y before it is turned"""
    with place(P,x,y,ang,z):
        bx(P,-2.6,2.6,-.2,.3,0,9.2,'dsteel',.05); bx(P,-2.1,2.1,-.45,.1,.1,8.6,mat,.06); bx(P,1.2,1.6,-.8,-.3,3.8,4.5,'steel',.05); bx(P,-1.1,1.1,-.5,-.4,5.4,7.6,'glass',0); walllamp(P,0,-.1,10.9)
        if roof: P.front([(0,10.4),(-5.2,9.2),(-5.2,9.5),(0,10.8)],-3.8,3.8,mat='sheetd',bevel=.05); [beam(P,(k*3.5,-4.9,0),(k*3.5,-4.9,9.3),.2,'steel',8) for k in (1,-1)]
def quonset(P,r,L,h0=3):
    """half round metal hut, front to -y, around the origin"""
    y=L/2; bx(P,-r-.8,r+.8,-y-.6,y+.6,0,h0,'conc',.2); cz=h0-.4; q=[(r*math.cos(t),cz+r*.92*math.sin(t)) for t in (PI*i/30 for i in range(31))]; s=lambda k,a,b,m:P.side([(x*k,cz+(z-cz)*k) for x,z in q]+[(x*(k-.05),cz+(z-cz)*(k-.05)) for x,z in q[::-1]],a,b,mat=m,smooth=True)
    s(1,-y-1.2,y+1.2,'sheet'); [s(1.025,a-.25,a+.25,'steel') for a in (-y+L*i/6 for i in range(7))]; s(1.05,-y-1.5,-y-.4,'team'); [P.side([(x*.96,cz+(z-cz)*.96) for x,z in q],a,a+.5,mat='sheett',bevel=0) for a in (-y,y-.5)]
    door(P,0,-y,1.0-1.0,0); [window(P,(k*r*.58-1.7,-y),(k*r*.58+1.7,-y),h0+1.6,h0+5.2,(0,-1),bars=1) for k in (1,-1)]; louver(P,-1.8,1.8,-y-.05,cz+r*.92-3.4,cz+r*.92-1.6)
    for a in (-y*.45,y*.45): cyl(P,0,a,cz+r*.90,1.25,1.4,'steel',seg=20); cyl(P,0,a,cz+r*.90+1.9,1.9,.5,'sheetd',r2=.5,seg=20); cyl(P,0,a,cz+r*.90+1.2,.6,.9,'dsteel',seg=10)
    for k in (1,-1):                                         # windows that stand out of the round roof
        for a in (-y*.5,0,y*.5): bx(P,min(k*(r*.72),k*(r+.2)),max(k*(r*.72),k*(r+.2)),a-2.2,a+2.2,h0+2,h0+7.0,'sheett',.1); bx(P,min(k*(r*.55),k*(r+1)),max(k*(r*.55),k*(r+1)),a-2.6,a+2.6,h0+7,h0+7.4,'sheetd',.05); window(P,(k*(r+.2),a-1.4*k),(k*(r+.2),a+1.4*k),h0+3,h0+6.2,(k,0),bars=1)
def sentry(P,x,y,h,look=(0,-1),w=4.2,kind='steel'):
    """watch tower: legs, cabin with sandbags, roof, lamp"""
    m='woodd' if kind=='wood' else 'steel'; lattice(P,x,y,G,h,w*1.15,w*.86,3,m,.42); z=G+h; bx(P,x-w-.9,x+w+.9,y-w-.9,y+w+.9,z,z+.6,'wood' if kind=='wood' else 'steel'); [bx(P,*q,z+.6,z+4.2,'wood' if kind=='wood' else 'sheett',.08) for q in ((x-w-.5,x+w+.5,y-w-.5,y-w-.1),(x-w-.5,x+w+.5,y+w+.1,y+w+.5),(x-w-.5,x-w-.1,y-w,y+w),(x+w+.1,x+w+.5,y-w,y+w))]; [bar(P,(x+i*w,y+j*w,z),(x+i*w,y+j*w,z+9.2),.32,m) for i in (1,-1) for j in (1,-1)]
    prism(P,rect(x-w-2,x+w+2,y-w-2,y+w+2),z+9.2,rect(x-1.2,x+1.2,y-1.2,y+1.2),z+12,'sheetd' if kind=='wood' else 'sheet',.1); bx(P,x-w-2.2,x+w+2.2,y-w-2.2,y+w+2.2,z+8.8,z+9.3,'team',.05); d=V((*look,0)).normalized(); c=V((x,y,z+5.4))+d*(w+.9); P.lathe(c,d*.9-V((0,0,.25)),[(-.9,.7),(0,1.25),(.9,1.3)],18,mat='dsteel'); P.lathe(c+(d*.9-V((0,0,.25))).normalized()*.9,d*.9-V((0,0,.25)),[(0,1.1),(.1,1.1)],18,mat='lamp'); ladder(P,x,y+w*1.15+.4,G,z+.6,1); gun(P,(x+d.x*w-.6,y+d.y*w,z+4.6),d,(0,0,1),5.5,'mg')
def ctower(P,x,y,h,look,w=6.2):
    """watch tower of cast concrete, as the command center"""
    block(P,x-w,x+w,y-w,y+w,G,G+h,1.5,2,2,2); z=G+h; c=w-.2; prism(P,rect(x-c,x+c,y-c,y+c),z,rect(x-c-.9,x+c+.9,y-c-.9,y+c+.9),z+1.6,'conc',.2); W=c+.3; bx(P,x-W+.5,x+W-.5,y-W+.5,y+W-.5,z+1.6,z+7.4,'dsteel',0); [bx(P,x+i*(W-.6)-.6,x+i*(W-.6)+.6,y+j*(W-.6)-.6,y+j*(W-.6)+.6,z+1.5,z+7.6,'conc',.12) for i in (1,-1) for j in (1,-1)]
    for o,a,b in (((0,-1),(x-W+1.3,y-W+.45),(x+W-1.3,y-W+.45)),((1,0),(x+W-.45,y-W+1.3),(x+W-.45,y+W-1.3)),((0,1),(x+W-1.3,y+W-.45),(x-W+1.3,y+W-.45)),((-1,0),(x-W+.45,y+W-1.3),(x-W+.45,y-W+1.3))): window(P,a,b,z+3.8,z+7.0,o,bars=2,sill=False); q=[(*a,z+1.6),(*b,z+1.6),(*b,z+3.5),(*a,z+3.5)]; plate(P,q,0,1,0,1,-.1,.4,'conc',.1)
    bx(P,x-W-1.2,x+W+1.2,y-W-1.2,y+W+1.2,z+7.4,z+8.5,'conc',.25); bx(P,x-W-1.35,x+W+1.35,y-W-1.35,y+W+1.35,z+7.5,z+8.0,'team',.05); flood(P,x+look[0]*W*.5,y+look[1]*W*.5,z+8.5,3.2,look,2)
def cwall(P,a,b,h=8.5,step=9):
    """wall of cast pieces with a foot and posts"""
    a,b=V((*a,0)),V((*b,0)); L=(b-a).length; n=max(1,round(L/step)); ang=math.atan2((b-a).y,(b-a).x); pr=[(-1.5,0),(1.5,0),(1.5,1),(.8,2),(.55,h),(-.55,h),(-.8,2),(-1.5,1)]
    with place(P,a.x,a.y,ang,G):
        for i in range(n): u,v=L*i/n,L*(i+1)/n; P.loft([[(t,y,z) for y,z in pr] for t in (u+.07,v-.07)],mat='conc',bevel=.12); bx(P,u+1.6,v-1.6,-.95,-.5,3.2,h-1.4,'conc2',.1); bx(P,u+1.6,v-1.6,.5,.95,3.2,h-1.4,'conc2',.1)
        [bx(P,L*i/n-.7,L*i/n+.7,-1.1,1.1,0,h+.7,'conc',.15) for i in range(n+1)]; bx(P,0,L,-.75,.75,h,h+.35,'steel',.05)
def coil(P,a,b,z,r=1.0):
    """rolled barbed wire on a wall"""
    a,b=V((*a,z+r)),V((*b,z+r)); n=int((b-a).length/.8); d=(b-a).normalized(); s=V((-d.y,d.x,0)); k=7; p=[a+(b-a)*(i/(n*k))+(s*math.cos(2*PI*i/k)+V((0,0,1))*math.sin(2*PI*i/k))*r for i in range(n*k+1)]; [bar(P,u,v,.05,'steel') for u,v in zip(p,p[1:])]
def shield(P,x,y,z,ang=0,s=1.0):
    """the unit's badge on a board between two posts, looks to -y"""
    with place(P,x,y,ang,z):
        q=[(-3.4,8),(3.4,8),(3.4,3.4),(2.3,1.3),(0,0),(-2.3,1.3),(-3.4,3.4)]; f=lambda k,a,b,m:P.side([(u*k*s,(4.4+(w-4.4)*k+2.2)*s) for u,w in q],a,b,mat=m,bevel=.04); f(1,-.3,.3,'mark'); f(.90,-.42,.2,'navy'); star(P,(0,-.45,8.3*s),(0,-1,0),(0,0,1),1.5*s); crossed(P,(0,-.47,5.3*s),(1,0,0),(0,0,1),4.6*s,'yel',.1); [(bx(P,k*4.6*s-.6,k*4.6*s+.6,-.6,.6,0,11.6*s,'woodd'),bx(P,k*4.6*s-.8,k*4.6*s+.8,-.8,.8,11.6*s,11.9*s,'steel')) for k in (1,-1)]; [bx(P,-4.6*s,4.6*s,-.2,.3,w*s,w*s+.6,'woodd') for w in (1.4,10.6)]; prism(P,rect(-6*s,6*s,-1.6,1.6),0,rect(-5.6*s,5.6*s,-1.2,1.2),1.1,'conc')
def formation(P,x,y,nx,ny,step,z=G): [bx(P,x+(i-(nx-1)/2)*step+k*.55-.3,x+(i-(nx-1)/2)*step+k*.55+.3,y+(j-(ny-1)/2)*step-.55,y+(j-(ny-1)/2)*step+.55,z,z+.1,'marky',0) for i in range(nx) for j in range(ny) for k in (1,-1)]
def frame(P,x0,x1,y0,y1,w=.5,mat='mark',z=G): [bx(P,*q,z,z+.1,mat,0) for q in ((x0,x1,y0,y0+w),(x0,x1,y1-w,y1),(x0,x0+w,y0,y1),(x1-w,x1,y0,y1))]
def armory(P,w,d,h,roof='conc',inset=2.0,deep=8):
    """weapon store: open to -y over its whole width; racks at the back, boards on the sides, tables in front. Around the origin, front edge at y=0"""
    bx(P,-w/2,w/2,deep,d,0,h,'conc2',.1); [bx(P,k*(w/2)-(2.4 if k>0 else 0),k*(w/2)+(0 if k>0 else 2.4),0,deep+.2,0,h,roof,.3) for k in (1,-1)]; bx(P,-w/2+2,w/2-2,0,deep,0,.3,'slab',0); bx(P,-w/2+2.5,w/2-2.5,-.2,2.0,h-3.4,h-.05,roof,.25); bx(P,-w/2+2.3,w/2-2.3,1.9,deep+.1,h-1,h-.3,'roof',0); I=w-4.8
    with place(P,0,deep-1.1,0,.3): [_at(P,-I/4+I/2*i,0,0,0,rack,I/2-.8,6,6.6,'mg' if i else 'rifle') for i in range(2)]
    _at(P,-w/2+2.4,deep*.5,PI/2,1.4,wallboard,deep-2.4,6.6); _at(P,w/2-2.4,deep*.5,-PI/2,1.4,wallboard,deep-2.4,6.6)
    bx(P,-w/2-.2,w/2+.2,-.5,-.1,h-2.9,h-1.7,'team',.05); text('ARMORY',(0,-.6,h-1.0),1.5,'white',(PI/2,0,0)); [walllamp(P,k*w*.3,-.3,h-3.8) for k in (1,-1)]; bx(P,-w/2+2.4,w/2-2.4,.3,1.5,h-4.6,h-3.4,'steel',.2)
def _at(P,x,y,ang,z,f,*a):
    with place(P,x,y,ang,z): f(P,*a)
def booth(P,x,y):
    bx(P,x-3,x+3,y-3,y+3,G,G+9.4,'pv',.15); bx(P,x-3.9,x+3.9,y-3.9,y+3.9,G+9.4,G+10.1,'steel',.15); bx(P,x-3.95,x+3.95,y-3.95,y+3.95,G+9.0,G+9.5,'team',.05); [window(P,a,b,G+4.4,G+8.2,o,sill=False) for a,b,o in (((x-2.2,y-3),(x+2.2,y-3),(0,-1)),((x+3,y-2.2),(x+3,y+2.2),(1,0)),((x-3,y+2.2),(x-3,y-2.2),(-1,0)))]
def barrier(P,x,y,L,up=1.15): cyl(P,x,y,G,.7,4.6,'yel',seg=14); d=V((math.cos(up)*(1 if L>0 else -1),0,math.sin(up)))*abs(L); a=V((x,y-.9,G+4)); beam(P,a,a+d,.28,'mark',8); [beam(P,a+d*(i/6+.02),a+d*((i+.5)/6),.31,'red',8) for i in range(6)]
# --- the three camps
CAM=dict(hero=((0,1,13),(-100,-204,130),49),game=((0,-1,12),(0,-214,198),53),back=((0,0,12),(104,200,138),49),right=((0,0,12),(190,-60,125),49))
WALLS=[((-51,-52),(-51,52)),((51,52),(51,-52)),((40,64),(-40,64)),((-40,-64),(-17,-64)),((17,-64),(40,-64))]; GAPS=[((-51,-6),(-51,12)),((51,-2),(51,-16))]      # GAPS: what is missing of the first two walls when the camp is destroyed
TOWERS=[(-46,-59,9,(-.5,-1)),(46,-59,9,(.5,-1)),(-46,59,9,(-1,.4)),(46,59,15,(.6,1))]
def a(P=None):
    """A: fortress camp, in the style of the command center: cast walls, sloping blocks, four towers. Dormitory north west, weapons south east"""
    P=P or Camp(); P.g='slab'; apron(P,[(-53,53,-66,66)],step=13); P.g='wall'
    for i,(p,q) in enumerate(WALLS): [cwall(P,*w) for w in (((p,GAPS[i][0]),(GAPS[i][1],q)) if DMG==2 and i<2 else ((p,q),))]
    for i,(x,y,h,l) in enumerate(TOWERS): P.g=f'tower{i}'; ctower(P,x,y,h,l,6)
    P.g='gate'
    for k in (1,-1): prism(P,rect(k*14-3.6,k*14+3.6,-65.5,-57.5),G,rect(k*14-2.8,k*14+2.8,-64.5,-58.5),17,'conc',.3); stripes(P,k*14-3,k*14+3,-65.55,1.4,3.0); walllamp(P,k*11,-63.8,13)
    P.g='lintel'; bx(P,-16.6,16.6,-64,-59,16.6,21,'conc',.3); bx(P,-16.9,16.9,-64.4,-58.6,17.2,18.3,'team',.08); text('INFANTRY CAMP',(0,-64.1,19.7),1.9,'white',(PI/2,0,0)); [flood(P,k*13,-61.5,21,3.4,(0,-1),2) for k in (1,-1)]
    # dormitory, two storeys; the soldiers come out of the door to the yard
    P.g='dorm'; Z=23; W=block(P,-48,-18,14,51,G,Z,4.2,4,5,2); bx(P,-48.8,-17.2,13.2,51.8,G-.2,G+1.4,'conc2',.3)
    [slit(P,W[1],u,u+.10,v,v+.15) for u,v in DW[1]]; [slit(P,W[3],u,u+.10,v,v+.15) for u,v in DW[3]]; [slit(P,W[0],u,u+.13,v,v+.15) for u,v in DW[0]]
    bx(P,-44.3,-21.7,17.7,47.3,Z-1.6,Z+.1,'team',.1); bx(P,-43.2,-22.8,18.8,46.2,Z,Z+.4,'roof',0); parapet(P,-43.9,-22.1,18.1,46.9,Z,1.4,.9); P.g='eaves'; eaves(P,-42.4,-23.6,19.6,45.6,Z+.4,5.4); P.g='roof'; [ac(P,-33,y,Z+.4,6,5,4,m,f) for y,m,f in ((24,'white',1),(38,'tan',1))]; duct(P,[(-33,28,Z+1.6),(-33,34,Z+1.6)],.9); P.g='porch'
    for x,y,t,n in ((-33,10.5,0,'1'),(-15,21,PI/2,'2')):
        with place(P,x,y,t): bx(P,-4,4,.1,7.5,G,12.4,'conc',.3); bx(P,-4.3,4.3,-.2,.7,10.2,11.3,'team',.05); door(P,0,0,G,0,'green',False); text(n,(0,-.3,11.95),1.0,'mark',(PI/2,0,0)); rail(P,[(-4,.3,12.4),(4,.3,12.4)],2.4)
    # class rooms in the middle of the back, flag and badge in front
    P.g='hall'
    with place(P,0,52,PI/2,G): hut(P,16,26,13,win=(0,1))
    door(P,-5,44,G); louver(P,4,9,43.9,G+5.5,G+9); P.g='roof'; _at(P,0,52,0,G+13.9,ac,0,0,0,6,5,3.6,'white',2)
    with piece(P,'cut'): shield(P,-1,33,G,0,1.0)
    with piece(P,'thin'): flagpole(P,10,32,G,34)
    # range north east
    firing(P,18,48.6,-16,52,G,4)
    # weapons south east, open to the yard
    P.g='arm'
    with place(P,24,-38,-PI/2,G): armory(P,30,24,14.5); parapet(P,-15,15,4,24,14.5,1.5,1,'conc'); bx(P,-14,14,5,23,14.3,14.6,'roof',0); crossed(P,(-4,14,14.62),(1,0,0),(0,1,0),14,'white'); P.g='roof'; ac(P,9,18,14.6,7,5,4,'tan')
    P.g='table'
    for y,l in TABLES: _at(P,17.6,y,-PI/2,G,table,8.4,4,3.2,l)
    P.g='yard'; _at(P,21,-20,0,G,ammo,3,2); [barrel(P,x,-21,G,m) for x,m in ((36,'green'),(39,'tan'))]; booth(P,-21.5,-58.2); generator(P,31,-59,G); crates(P,-32,-58.5,G,4)
    with piece(P,'thin'): barrier(P,-10.2,-57.4,16,1.42)
    # training ground south west
    P.g='slab'; pit(P,-48.5,-18.5,-50,6,G); P.g='climb'; _at(P,-41,-3,0,G,climb,13,11.5); P.g='tyre'; tyres(P,-33,-33,G+.2,6); P.g='wood'; _at(P,-40,-46,0,G,hurdles,9,2,5); _at(P,-25,-44,PI/2,G,balance,12); P.g='cut'; _at(P,-26,-6,0,G,net,12,12.5,8); _at(P,-42.5,-26,0,G,monkey,20); _at(P,-24,-28,0,G,crawl,9,17)
    P.g='slab'; frame(P,-15,15,-34,26); star(P,(0,-16,G+.05),(0,0,1),(0,1,0),6); ringmark(P,(0,-16,G+.05),7.6,.7); formation(P,2,10,5,4,4.6); [flood(P,x,y,G,20,l,2) for x,y,l in YLAMPS]
    return P,[],CAM
DW={0:[(.08,.20),(.79,.20),(.08,.64),(.28,.64),(.59,.64),(.79,.64)],1:[(u,v) for u in (.08,.26,.64,.82) for v in (.20,.64) if (u,v)!=(.08,.20)],3:[(u,v) for u in (.08,.26,.45,.64,.82) for v in (.20,.64)]}   # windows of the dormitory: wall -> places
TABLES=((-28,'rifle'),(-38,'mg'),(-48,'pistol')); YLAMPS=((16.4,-17,(1,.8)),(-16.6,36,(1,-.6)))
def b():
    """B: desert base: half round metal huts in a row, walls of earth baskets, wooden towers, camouflage net over the weapons"""
    P=Camp(); bx(P,-53,53,-66,66,-1,G-.12,'earth',0); apron(P,[(-14,14,-66,26),(-50,50,22,62)],step=12); pit(P,-49,-16,-16,20,G-.3)
    hesco(P,(-49.6,-62.5,G-.2),(-49.6,64,G-.2),8,5.6); hesco(P,(49.6,64,G-.2),(49.6,-62.5,G-.2),8,5.6); hesco(P,(46.5,62.8,G-.2),(-46.5,62.8,G-.2),8,5.6); hesco(P,(-46,-62.5,G-.2),(-16.5,-62.5,G-.2),7,5.6); hesco(P,(16.5,-62.5,G-.2),(46,-62.5,G-.2),7,5.6)
    for i,x in enumerate((-32.5,-3.5,25.5)): _at(P,x,42,0,G,quonset,12.2,34); text(str(i+1),(x+5.2,24.65,G+10.3),2.4,'team',(PI/2,0,0))
    [ac(P,x,28,G,4,4,4,'tan') for x in (-18,11)]; [duct(P,[(x,31,G+2),(x,38,G+2)],.8) for x in (-18,11)]
    sentry(P,43.5,45,19,(.6,-1),3.6,'wood'); sentry(P,42.5,-55.5,16,(.3,-1),3.4,'wood')
    for k in (1,-1): bags(P,[(k*15,-65,G),(k*15,-54,G),(k*19,-50,G)],6)
    [beam(P,(k*13.2,-62,G),(k*13.2,-62,17),.7,'woodd',12) for k in (1,-1)]; bx(P,-15,15,-62.5,-61.5,13.4,17,'wood',.15); bx(P,-15.2,15.2,-62.7,-61.3,16.9,17.5,'team',.05); text('FORT RANGER',(0,-62.55,15.2),2.3,'white',(PI/2,0,0)); barrier(P,-11.4,-57,16,1.5)
    firing(P,16.5,46.5,-46,21,G-.1,4,'sheett'); [flood(P,15.2,y,G,20,(1,0),2) for y in (-30,2)]
    # weapons under a net, on the left of the gate
    bx(P,-46,-17,-49,-22,G-.5,G,'slab',.1)
    with place(P,-36,-38,0,G): container(P,0,11,0,0,'sheett',22,9.6,10)
    with place(P,-36,-32.2,0,G): [_at(P,-5.4+10.6*i,0,0,0,rack,9.6,6,6.6,'mg' if i else 'rifle') for i in range(2)]
    for x,y,l in ((-42,-41,'rifle'),(-30.5,-41,'mg'),(-36,-47,'pistol')): _at(P,x,y,0,G,table,9.6,4,3.2,l)
    _at(P,-22.5,-27,0,G,ammo,2,3); [barrel(P,x,y,G,m) for x,y,m in ((-20,-33,'green'),(-20,-36.2,'rust'),(-22.8,-34.8,'green'))]
    camo(P,-47,-17.5,-37,-20,G+19.5,[(-45.5,-36),(-19,-36),(-45.5,-21.5),(-19,-21.5)],G)
    # obstacles on the left, in the order they are run
    _at(P,-41,15,0,G-.1,climb,13,11.5); _at(P,-24,12,0,G-.1,net,12,12.5,8); _at(P,-44,-3,0,G-.1,monkey,20); tyres(P,-35,-11,G,6); _at(P,-24,-5,0,G-.1,crawl,10,16)
    frame(P,-12.5,12.5,-38,18); formation(P,0,4,5,5,4.2); star(P,(0,-22,G+.05),(0,0,1),(0,1,0),6); ringmark(P,(0,-22,G+.05),7.6,.7); flagpole(P,-10.5,20,G,36); shield(P,4,21,G,0,.85)
    return P,[],CAM
def camo(P,x0,x1,y0,y1,z,poles,z0):
    nx,ny=34,22; rnd=random.Random(2); p=[]
    for j in range(ny+1):
        for i in range(nx+1):
            x,y=x0+(x1-x0)*i/nx,y0+(y1-y0)*j/ny; d=min(math.hypot(x-a,y-b) for a,b in poles); e=min(i,nx-i,j,ny-j); p.append((x+(rnd.uniform(-.7,.7) if e==0 else 0),y+(rnd.uniform(-.7,.7) if e==0 else 0),z-4.2*(1-math.exp(-(d/6.5)**2*.9))-(1.0 if e==0 else 0)+rnd.uniform(-.22,.22)))
    P.add(p,[[j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i] for j in range(ny) for i in range(nx) if rnd.random()>.10],mat='net',smooth=True,bevel=0); [beam(P,(a,b,z0),(a,b,z+.2),.3,'woodd',8) for a,b in poles]; [beam(P,(a,b,z),(a+k*5,b+m*4,z0),.07,'rope',4) for (a,b),k,m in zip(poles,(-.3,.9,-.3,.9),(-1,-1,1,1))]
def killhouse(P,x0,x1,y0,y1,z):
    """roofless house to practise storming rooms, seen from above, with a walkway over it"""
    w,d=x1-x0,y1-y0; h=7.6; X=lambda u:x0+w*u; Y=lambda v:y0+d*v; bx(P,x0,x1,y0,y1,z-.3,z+.1,'slab',0)
    def wall(a,b,gaps=()):
        """gaps: (from, to) in parts of the length"""
        (ax,ay),(bx_,by)=a,b; c=0
        for g0,g1 in [*gaps,(1,1)]:
            p,q=V((ax+(bx_-ax)*c,ay+(by-ay)*c,0)),V((ax+(bx_-ax)*g0,ay+(by-ay)*g0,0)); c=g1
            if (q-p).length>.5: e=.55; bx(P,min(p.x,q.x)-e,max(p.x,q.x)+e,min(p.y,q.y)-e,max(p.y,q.y)+e,z,z+h,'wood',.1); bx(P,min(p.x,q.x)-e-.1,max(p.x,q.x)+e+.1,min(p.y,q.y)-e-.1,max(p.y,q.y)+e+.1,z+h,z+h+.35,'conc',.05)
            if g1<1: r=V((ax+(bx_-ax)*g1,ay+(by-ay)*g1,0)); [bx(P,t.x-.7,t.x+.7,t.y-.7,t.y+.7,z,z+h+.2,'yel',.05) for t in (q,r)]
    wall((x0,y0),(x1,y0),[(.16,.32),(.62,.76)]); wall((x0,y1),(x1,y1),[(.45,.60)]); wall((x0,y0),(x0,y1),[(.68,.80)]); wall((x1,y0),(x1,y1),[(.14,.27),(.60,.72)]); wall((X(.47),y0),(X(.47),y1),[(.20,.32),(.70,.82)]); wall((x0,Y(.48)),(X(.47),Y(.48)),[(.30,.58)]); wall((X(.47),Y(.40)),(x1,Y(.40)),[(.55,.80)]); wall((X(.47),Y(.74)),(x1,Y(.74)),[(.2,.45)])
    [man(P,X(u),Y(v),z+.1,.95,m) for u,v,m in ((.12,.36,'green'),(.34,.80,'tan'),(.62,.28,'tan'),(.88,.60,'green'),(.66,.92,'green'))]; [box_(P,X(u),Y(v),z+.1,3.4,2.2,2.4,m,.2) for u,v,m in ((.10,.86,'tan'),(.74,.52,'green'),(.38,.12,'tan'))]; [barrel(P,X(u),Y(v),z+.1,m) for u,v,m in ((.90,.90,'rust'),(.09,.10,'green'))]
    zc=z+h+3.4; c=X(.47); bx(P,c-1.7,c+1.7,y0-1,y1+1,zc,zc+.35,'steel',.05); [rail(P,[(c+k*1.6,y0-1,zc+.3),(c+k*1.6,y1+1,zc+.3)],3.2,'yel') for k in (1,-1)]; [bar(P,(c+k*1.5,y,z),(c+k*1.5,y,zc),.28) for k in (1,-1) for y in (y0-1,y1+1)]; ladder(P,c,y1+1,z,zc+.3,1)
def rappel(P,x,y,w,d,h):
    """tower for roping down: timber face with windows, ropes, and the door frame of a helicopter on top"""
    z=G; W=w/2; D=d/2; bx(P,x-W-1.5,x+W+1.5,y-D-1.5,y+D+1.5,z-.3,z+.5,'conc',.15); [bar(P,(x+i*W,y+j*D,z),(x+i*W,y+j*D,z+h+(9 if j>0 else 0)),.6,'steel') for i in (1,-1) for j in (1,-1)]
    n=4
    for i in range(1,n+1): q=z+h*i/n; bx(P,x-W-.4,x+W+.4,y-D-.4,y+D+.4,q-.6,q,'steel',.05); i<n and rail(P,[(x-W,y+D,q),(x+W,y+D,q)],3)
    for k in (1,-1):
        for i in range(n): u,v=z+h*i/n,z+h*(i+1)/n; bar(P,(x+k*W,y-D,u),(x+k*W,y+D,v),.25); bar(P,(x+k*W,y+D,u),(x+k*W,y-D,v),.25)
    [bx(P,x-W-.3,x+W+.3,y-D-.7,y-D-.2,z+1.15*i,z+1.15*i+1.08,'wood' if i%4 else 'woodd',.05) for i in range(int(h/1.15))]; [(bx(P,x+u-2,x+u+2,y-D-.95,y-D-.6,z+v,z+v+5,'black',0),[bx(P,x+u-2.3,x+u+2.3,y-D-1.1,y-D-.6,z+e,z+e+.4,'woodd',.03) for e in (v-.3,v+4.9)]) for u,v in ((-W*.5,h*.34),(W*.5,h*.34),(-W*.5,h*.64),(W*.5,h*.64))]
    q=z+h; bx(P,x-W-.6,x+W+.6,y-D-1.3,y-D-.3,q-.2,q+1,'team',.08); [rail(P,a,3.4,'yel') for a in ([(x-W,y-D,q),(x-W,y+D,q)],[(x+W,y-D,q),(x+W,y+D,q)])]; bx(P,x-W-1,x+W+1,y-D*.2,y+D+1,q+9,q+9.6,'sheet',.08); [beam(P,(x+k*(W*.72),y-D-5.5,q+6),(x+k*(W*.72),y+D,q+6),.4,'dsteel',10) for k in (1,-1)]; [bar(P,(x+k*W*.72,y+D,z+h),(x+k*W*.72,y+D,q+6),.3) for k in (1,-1)]
    for k,g in ((1,.8),(.35,.5),(-.35,.35),(-1,.8)): a=V((x+k*W*.72,y-D-(5 if abs(k)==1 else 1.2),q+(6 if abs(k)==1 else .8))); beam(P,a,(a.x+.3,y-D-(5.4 if abs(k)==1 else 3.5),z+.3),.17,'rope',6); hoop(P,(a.x+.3,y-D-(5.4 if abs(k)==1 else 3.5),z+.3),(0,0,1),[(0,1.3),(.35,1.3),(.35,.8),(0,.8)],18,'rope')
    with place(P,x,y+D,PI,0): [stairs(P,-3+3.1*(i%2)-1.3,-3+3.1*(i%2)+1.3,-1.5-7*(i%2),z+h*i/n,-1.5-7*((i+1)%2),z+h*(i+1)/n) for i in range(n)]
    pit(P,x-W-1,x+W+1,y-D-8.5,y-D-1.8,G-.2)
def c():
    """C: assault school: two-storey building along the back, rope tower as a landmark, roofless house for storming rooms, covered range, running track"""
    P=Camp(); apron(P,[(-53,53,-66,66)],step=13)
    for p in ([(-52,-65,G+2),(-52,65,G+2),(52,65,G+2),(52,-65,G+2)],): fence(P,p,9,9)
    fence(P,[(-52,-65,G+2),(-15,-65,G+2)],9,9); fence(P,[(15,-65,G+2),(52,-65,G+2)],9,9); [bx(P,*q,G-.5,G+2.2,'conc',.2) for q in ((-52.9,-51.1,-65.9,65.9),(51.1,52.9,-65.9,65.9),(-51,51,64.1,65.9),(-51,-15,-65.9,-64.1),(15,51,-65.9,-64.1))]
    # gate: a steel arch between two cast posts
    for k in (1,-1): prism(P,rect(k*15-2.6,k*15+2.6,-66,-60),G,rect(k*15-2,k*15+2,-65.5,-60.5),17.5,'conc',.25); stripes(P,k*15-2.2,k*15+2.2,-66.05,1.4,3)
    P.side(arc(0,10.5,18.4,PI*.18,PI*.82,24)+arc(0,10.5,15.8,PI*.82,PI*.18,24),-64,-62,mat='team',smooth=True); text('ASSAULT SCHOOL',(0,-64.3,21.6),1.9,'white',(PI/2,0,0)); bx(P,-11.5,11.5,-64.2,-62.4,20.2,23.2,'dsteel',.15); booth(P,20.5,-58.5); barrier(P,11.5,-57,-16,1.5)
    # main building
    with place(P,-17,51,PI/2,G): hut(P,24,64,24,win=(0,0),storeys=2,wall='sheet')
    for s in range(2): z=G+5.8+s*10.4; [window(P,(x-2.4,39),(x+2.4,39),z,z+4.4,(0,-1),bars=2) for x in (-44,-36.5,-29,-5,2.5,10) if s or x not in (-36.5,2.5)]; [window(P,(x+2,63),(x-2,63),z,z+4,(0,1),bars=1) for x in (-42,-32,-22,-12,-2,8)]
    bx(P,-24,-10,34.5,40,G,27,'conc',.35); bx(P,-24.4,-9.6,34.2,35.4,23.4,24.9,'team',.08); bx(P,-21,-13,34.3,34.7,13,22.6,'glass',0); [bx(P,x-.2,x+.2,34.0,34.7,12.8,22.8,'steel',0) for x in (-21,-19,-17,-15,-13)]; [bx(P,-21.2,-12.8,34.0,34.7,z,z+.35,'steel',0) for z in (12.8,17.7,22.6)]; bx(P,-22.5,-11.5,28.5,34.6,11,12,'conc',.2); [beam(P,(x,29.5,G),(x,29.5,11),.5,'steel',12) for x in (-21.5,-12.5)]; [door(P,x,34.3,G,0,'green',False) for x in (-19.6,-14.4)]; crossed(P,(-17,31.5,12.02),(1,0,0),(0,1,0),7.5,'white')
    for x,m,f in ((-38,'white',2),(-27,'tan',1),(-4,'white',1),(6,'tan',2)): ac(P,x,51,G+24.9,7,5,4,m,f)
    duct(P,[(-34,51,G+26),(-30.8,51,G+26)],.9); whip(P,-17,55,G+24.9,20); dish(P,(13,52,G+31),3.6,(-.5,-.6,.6)); cyl(P,13,52.4,G+24.9,.6,4.6,'steel',seg=12)
    rappel(P,36,52,18,14,44)
    # covered range on the right: beams over the lanes stop bullets that fly too high
    firing(P,26,50,-52,33,G,3,'sheet',dist=(.35,.62,.92)); [(bx(P,25.2,50.6,y-.5,y+.5,G+11,G+14.5,'wood',.1),bx(P,25.1,50.7,y-.7,y+.7,G+14.5,G+15,'steel',.05),[bar(P,(x,y,G),(x,y,G+11.5),.45) for x in (25.4,50.3)]) for y in (-27,-10,7)]
    # weapons front left, open to the front, tables before it
    with place(P,-34.7,-41,0,G): armory(P,30,22,14,'conc',deep=8); eaves(P,-15,15,8.4,21.6,14,5); bx(P,-15.3,15.3,7.9,22.3,12.4,13.6,'team',.06); ac(P,0,15,14,7,5,3.6,'white')
    for x,l in ((-44,'pistol'),(-34.5,'mg'),(-25,'rifle')): _at(P,x,-49,0,G,table,8,4,3.2,l)
    _at(P,-47,-59,0,G,ammo,3,5); [barrel(P,x,-60,G,m) for x,m in ((-31,'green'),(-28,'tan'))]
    killhouse(P,-49.5,-20,-14,27,G)
    # yard with the running track around it
    x0,x1,y0,y1=-15.5,22,-44,26; [bx(P,*q,G-.1,G+.08,'track',0) for q in ((x0,x0+6,y0,y1),(x1-6,x1,y0,y1),(x0+6,x1-6,y0,y0+6),(x0+6,x1-6,y1-6,y1))]; [frame(P,x0+i,x1-i,y0+i,y1-i,.3) for i in (0,2.9,5.7)]; m=(x0+x1)/2; star(P,(m,-22,G+.05),(0,0,1),(0,1,0),6); ringmark(P,(m,-22,G+.05),7.6,.7); formation(P,m,5,5,5,4.2); flagpole(P,16,31,G,34); shield(P,4,31.5,G,0,.95); [flood(P,x,y,G,20,l,2) for x,y,l in ((23.6,-30,(1,.3)),(-17.4,-20,(-1,.5)))]
    return P,[],CAM
ALL=dict(a=a,b=b,c=c)
if __name__=='__main__':
    import time; n,out,q,*views=sys.argv[sys.argv.index('--')+1:]; t=time.time(); bpy.ops.wm.read_factory_settings(use_empty=True); final=q=='final'; S=studio(*((1400,880) if final else (900,565)),24 if final else 8); mats=look(); P,cars,cams=ALL[n](); finish(P,mats); ground(mats,lambda x,y:-55<x<55 and -68<y<68)
    print('BUILT',n,len(P.hi.faces),f'{time.time()-t:.0f}s',flush=True)
    if os.environ.get('CAM'): e=[float(q) for q in os.environ['CAM'].split(',')]; cams=dict(zoom=(e[:3],e[3:6],e[6]))
    for v in views or ([*cams] if 'zoom' in cams else ['hero','game','back']): shoot(S,*cams[v],os.path.join(out,f'{n}_{v}{"" if final else "_d"}.jpg')); print('SHOT',v,f'{time.time()-t:.0f}s',flush=True)
