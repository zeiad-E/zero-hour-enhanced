"""Realistic materials, small parts and the picture studio for new buildings. Runs inside Blender. Front of a building looks to -y; 1 unit = about 25 cm"""
import sys, os; H_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H_+'/../vehicles/new'); import kit; from kit import *
import random
# name: (kind, colour, second colour, roughness, metallic)
M=dict(conc=('conc',(142,136,124),(112,106,95),.9,0),conc2=('conc',(112,108,100),(86,82,76),.9,0),slab=('slab',(150,143,129),(118,111,99),.92,0),tarmac=('slab',(74,73,71),(56,55,53),.95,0),roof=('conc',(92,88,80),(66,63,58),.95,0),
  sheet=('rib',(176,172,160),(146,141,130),.5,.35),sheetd=('rib',(116,116,110),(92,92,88),.5,.4),sheett=('rib',(146,130,102),(122,108,84),.55,.35),door=('ribz',(88,92,92),(70,74,74),.5,.55),
  steel=('metal',(96,98,98),(74,74,72),.45,.8),dsteel=('metal',(52,54,55),(40,41,42),.5,.7),white=('metal',(196,194,184),(168,164,152),.5,.05),tan=('metal',(150,134,104),(126,112,86),.6,.05),green=('metal',(78,84,62),(62,68,50),.6,.05),team=('metal',(40,66,112),(32,54,92),.5,.05),yel=('metal',(196,150,34),(164,122,26),.55,.05),rust=('metal',(104,68,44),(74,50,36),.8,.3),
  glass=('glass',(20,30,36),(14,20,24),.06,0),black=('flat',(22,22,22),(14,14,14),.7,0),rubber=('flat',(34,33,32),(26,25,24),.9,0),bag=('cloth',(150,132,98),(122,106,78),.95,0),net=('cloth',(96,98,66),(120,104,72),.95,0),sand=('cloth',(150,126,90),(128,106,74),1,0),
  dishw=('dish',(214,210,196),(194,189,174),.55,0),pv=('metal',(128,118,96),(106,97,78),.6,.05),
  mesh=('mesh',(120,124,124),(96,98,98),.5,.6),mark=('mark',(206,200,182),(190,184,168),.8,0),marky=('mark',(206,156,40),(186,138,32),.8,0),lamp=('emit',(255,232,190),(255,232,190),.5,0),solar=('solar',(14,24,50),(20,32,64),.15,.2),flag=('cloth',(42,70,122),(34,58,102),.9,0),rock=('cloth',(138,112,80),(104,84,62),1,0),grass=('cloth',(122,112,58),(84,90,42),1,0))
kit.MATS[:]=list(M)
class P_(Part):
    """a part that only exists in the detailed version"""
    def add(s,*a,**k): k['lo']=False; k.setdefault('bevel',.12); super().add(*a,**k)
def bx(P,x0,x1,y0,y1,z0,z1,mat,b=.12): P.box(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),(abs(x1-x0),abs(y1-y0),abs(z1-z0)),mat=mat,bevel=b)
def beam(P,a,b,r=.3,mat='steel',seg=8): a,b=V(a),V(b); P.lathe(a,b-a,[(0,r),((b-a).length,r)],seg,mat=mat)
def bar(P,a,b,w=.3,mat='steel'):
    a,b=V(a),V(b); d=(b-a).normalized(); u=d.cross(V((0,0,1))); u=(u if u.length>.01 else V((1,0,0))).normalized()*w; v=d.cross(u).normalized()*w; P.loft([[p+u+v,p+u-v,p-u-v,p-u+v] for p in (a,b)],mat=mat,bevel=0)
def path(P,pts,r,mat='steel',seg=8): [beam(P,a,b,r,mat,seg) for a,b in zip(pts,pts[1:])]; [P.lathe(V(p)-V((0,0,r)),(0,0,1),[(r*(1-math.cos(t)),max(r*math.sin(t),.01)) for t in (math.pi*i/6 for i in range(7))],seg,mat=mat) for p in pts[1:-1]]
def cyl(P,x,y,z,r,h,mat,r2=None,seg=40): P.lathe((x,y,z),(0,0,1),[(0,r),(h,r if r2 is None else r2)],seg,mat=mat)
def prism(P,lo,z0,hi,z1,mat,b=.15): P.loft([[(x,y,z0) for x,y in lo],[(x,y,z1) for x,y in hi]],mat=mat,bevel=b)
def rect(x0,x1,y0,y1,i=0): return [(x0+i,y0+i),(x1-i,y0+i),(x1-i,y1-i),(x0+i,y1-i)]
def arc(cx,cz,r,a0,a1,n=28): return [(cx+r*math.cos(t),cz+r*math.sin(t)) for t in (a0+(a1-a0)*i/n for i in range(n+1))]
def vault(P,cx,cz,r,y0,y1,t,mat,a0=0,a1=math.pi,n=28): P.side(arc(cx,cz,r,a0,a1,n)+arc(cx,cz,r-t,a1,a0,n),y0,y1,mat=mat,smooth=True)
def star(P,c,n,up,r,mat='mark',h=.04): c,n,up=V(c),V(n).normalized(),V(up).normalized(); s=up.cross(n); Q=[c+(up*math.cos(i*math.pi/5)+s*math.sin(i*math.pi/5))*(r if i%2==0 else r*.39) for i in range(10)]; P.loft([[p-n*.05 for p in Q],[p+n*h for p in Q]],mat=mat,bevel=0)
def hoop(P,c,axis,prof,seg,mat):
    """open ring: the outline prof (height, radius) goes around the axis"""
    c=V(c); a=V(axis).normalized(); u=a.orthogonal().normalized(); w=a.cross(u); m=len(prof); P.add([tuple(c+a*t+(u*math.cos(q)+w*math.sin(q))*r) for q in (2*math.pi*i/seg for i in range(seg)) for t,r in prof],[[i*m+j,i*m+(j+1)%m,((i+1)%seg)*m+(j+1)%m,((i+1)%seg)*m+j] for i in range(seg) for j in range(m)],mat=mat,smooth=True)
def ringmark(P,c,r,w,mat='mark',h=.05,seg=64): hoop(P,c,(0,0,1),[(-.05,r),(h,r),(h,r-w),(-.05,r-w)],seg,mat)
TEXT=[]
def text(s,at,size,mat='mark',rot=(0,0,0)): TEXT.append((s,at,size,mat,rot))
# --- things that stand around and make a place believable
def rail(P,pts,h=4.2,mat='steel',closed=False):
    pts=[V(p) for p in pts]+([V(pts[0])] if closed else []); up=V((0,0,1))
    for a,b in zip(pts,pts[1:]):
        n=max(1,round((b-a).length/6)); [beam(P,a.lerp(b,i/n),a.lerp(b,i/n)+up*h,.13,mat,6) for i in range(n+1)]; [beam(P,a+up*q,b+up*q,.11,mat,6) for q in (h*.52,h)]
def fence(P,pts,h=10,post=9):
    pts=[V(p) for p in pts]; up=V((0,0,1))
    for a,b in zip(pts,pts[1:]):
        n=max(1,round((b-a).length/post)); d=(b-a).normalized(); o=d.cross(up)
        for i in range(n+1): p=a.lerp(b,i/n); beam(P,p,p+up*h,.22,'steel',8); beam(P,p+up*h,p+up*(h+1.6)+o*1.5,.14,'steel',6)
        P.add([a+up*.2,b+up*.2,b+up*h,a+up*h],[[0,1,2,3]],mat='mesh',bevel=0); beam(P,a+up*h,b+up*h,.15,'steel',6); [beam(P,a+up*(h+q)+o*q*.94,b+up*(h+q)+o*q*.94,.05,'dsteel',4) for q in (.5,1.0,1.6)]
def lattice(P,x,y,z,h,w0,w1,n,mat='steel',r=.34):
    at=lambda i,t:V((x+[-1,1,1,-1][i%4]*(w0+(w1-w0)*t),y+[-1,-1,1,1][i%4]*(w0+(w1-w0)*t),z+h*t))
    for i in range(4):
        bar(P,at(i,0),at(i,1),r,mat); bx(P,*(q for c in (at(i,0).x,at(i,0).y) for q in (c-r*3,c+r*3)),z-.1,z+.5,'conc')
        for j in range(n): a,b=j/n,(j+1)/n; bar(P,at(i,a),at(i+1,b),r*.5,mat); bar(P,at(i+1,a),at(i,b),r*.5,mat); bar(P,at(i,b),at(i+1,b),r*.55,mat)
def dish(P,c,r,a,mat='white',ribs=True):
    c=V(c); a=V(a).normalized(); f=lambda q:r*.34*(q/r)**2; u=a.orthogonal().normalized(); w=a.cross(u)
    n=20 if r>9 else 12
    for j in range(n):                                        # petals with open joints
        for i0,i1 in ((.12,.56),(.57,1)):
            T=[2*math.pi*(j+q)/n for q in (.02,.26,.5,.74,.98)]; R_=[r*(i0+(i1-i0)*q/4) for q in range(5)]; at=lambda q,t,o:tuple(c+(u*math.cos(t)+w*math.sin(t))*q+a*(f(q)+o)); g=[at(q,t,0) for q in R_ for t in T]; b=[at(q,t,-.3) for q in R_ for t in T]
            F=[[i*5+k,i*5+k+1,i*5+k+6,i*5+k+5] for i in range(4) for k in range(4)]; e=[0,1,2,3,4,9,14,19,24,23,22,21,20,15,10,5]; P.add(g+b,F+[[q+25 for q in x] for x in F]+[[e[i],e[(i+1)%16],e[(i+1)%16]+25,e[i]+25] for i in range(16)],mat='dishw',smooth=True)
    P.lathe(c,a,[(f(r*i/12)-.42,max(r*i/12,.02)) for i in range(13)]+[(f(r*i/12)-.60,max(r*i/12,.02)) for i in range(12,-1,-1)],48,mat='steel'); hoop(P,c+a*f(r),a,[(-.3,r-.1),(-.3,r+.25),(.2,r+.25),(.2,r-.1)],64,'steel')
    for i in range(12 if ribs else 0):
        t=2*math.pi*i/12; e=u*math.cos(t)+w*math.sin(t); path(P,[c+e*r*.15-a*r*.16,c+e*r*.6+a*(f(r*.6)-r*.07),c+e*r*.97+a*(f(r)-.3)],.13,'steel',6); beam(P,c+e*r*.6+a*(f(r*.6)-.2),c+e*r*.45-a*r*.12,.1,'steel',5)
    P.lathe(c-a*.3,a,[(0,r*.11),(1.0,r*.11),(1.3,r*.07)],20,mat='white'); P.lathe(c-a*r*.24,a,[(0,r*.17),(r*.22,r*.17)],20,mat='steel'); F=c+a*r*.86
    for i in range(3): t=2*math.pi*i/3+.5; e=u*math.cos(t)+w*math.sin(t); beam(P,c+e*r*.72+a*f(r*.72),F,.13,'steel',6)
    P.lathe(F-a*.2,a,[(-1.2,.45),(0,.9),(.9,.9),(1.3,.4)],16,mat='white')
def whip(P,x,y,z,h,mat='dsteel'): cyl(P,x,y,z,.5,1.1,mat,seg=12); beam(P,(x,y,z+1),(x,y,z+h*.55),.14,mat,6); beam(P,(x,y,z+h*.5),(x+.1,y,z+h),.07,mat,5)
def ac(P,x,y,z,w=7,d=5,h=4.4,mat='white',fans=1,rot=0):
    bx(P,x-w/2,x+w/2,y-d/2,y+d/2,z+.5,z+h,mat,.15); [bx(P,x+k*w*.38-.3,x+k*w*.38+.3,y-d/2,y+d/2,z,z+.6,'dsteel',0) for k in (1,-1)]; n=int(h/.55)-2; [bx(P,x-w*.42,x+w*.42,y-d/2-.10,y-d/2+.05,z+1.1+.55*i,z+1.1+.55*i+.28,'dsteel',0) for i in range(n)]
    for i in range(fans):
        cx=x-w/2+w*(i+.5)/fans; r=min(w/fans,d)*.40; hoop(P,(cx,y,z+h-.1),(0,0,1),[(0,r+.25),(.7,r+.25),(.7,r),(.1,r)],28,'steel'); cyl(P,cx,y,z+h-.06,r,.08,'black',seg=24); cyl(P,cx,y,z+h+.05,r*.25,.4,'dsteel',seg=12)
        for j in range(5): t=j*2*math.pi/5; a=V((cx,y,z+h+.25)); e=V((math.cos(t),math.sin(t),0)); s=V((-e.y,e.x,0)); P.add([a+e*r*.2+s*.2-V((0,0,.1)),a+e*r*.92+s*r*.28-V((0,0,.14)),a+e*r*.92-s*r*.2+V((0,0,.14)),a+e*r*.2-s*.2+V((0,0,.1))],[[0,1,2,3]],mat='steel',bevel=0)
        [hoop(P,(cx,y,z+h+.62),(0,0,1),[(0,r*q),(.07,r*q),(.07,r*q-.07),(0,r*q-.07)],24,'steel') for q in (.35,.65,.95)]
def duct(P,pts,w=1.5,mat='sheet'):
    for a,b in zip(pts,pts[1:]):
        a,b=V(a),V(b); lo=[min(a[i],b[i])-(w) for i in range(3)]; hi=[max(a[i],b[i])+w for i in range(3)]; bx(P,lo[0],hi[0],lo[1],hi[1],lo[2],hi[2],mat,.12)
        L=(b-a).length; n=int(L/6); d=(b-a).normalized()
        for i in range(1,n+1): p=a+d*L*i/(n+1); q=[(w+.18) if abs(d[j])<.5 else .18 for j in range(3)]; bx(P,p[0]-q[0],p[0]+q[0],p[1]-q[1],p[1]+q[1],p[2]-q[2],p[2]+q[2],'steel',0)
def box_(P,x,y,z,w,d,h,mat='tan',ang=0):
    c,s=math.cos(ang),math.sin(ang); f=lambda X,Y:(x+X*c-Y*s,y+X*s+Y*c); R=lambda x0,x1,y0,y1,z0,z1,m,b=.1:P.loft([[(*f(X,Y),Z) for X,Y in ((x0,y0),(x1,y0),(x1,y1),(x0,y1))] for Z in (z0,z1)],mat=m,bevel=b)
    R(-w/2,w/2,-d/2,d/2,z,z+h,mat); [R(k*w*.32-.18,k*w*.32+.18,-d/2-.1,d/2+.1,z+.05,z+h+.08,'dsteel' if mat!='dsteel' else 'steel',0) for k in (1,-1)]; R(-w/2-.08,w/2+.08,-d/2-.08,d/2+.08,z+h*.72,z+h*.78,mat,0); return R
def barrel(P,x,y,z,mat='green',h=4.2,r=1.35): P.lathe((x,y,z),(0,0,1),[(0,r*.92),(0,r),(.15,r),(h*.33,r),(h*.33,r+.09),(h*.36,r+.09),(h*.36,r),(h*.66,r),(h*.66,r+.09),(h*.69,r+.09),(h*.69,r),(h,r),(h,r*.9),(h-.14,r*.88)],24,mat=mat)
def bags(P,pts,rows=4,L=3.0):
    rnd=random.Random(5); pts=[V(p) for p in pts]
    for a,b in zip(pts,pts[1:]):
        d=(b-a); n=max(1,round(d.length/L)); d=d.normalized(); s=V((-d.y,d.x,0))
        for j in range(rows):
            for i in range(n-(j%2)):
                c=a+d*(d.length*0+(i+.5+.5*(j%2))*(b-a).length/n)+V((0,0,.55+j*.98)); w,e,h=L*.53,1.0,.62; j_=lambda:rnd.uniform(-.13,.13); t=rnd.uniform(-.08,.08); D=d+s*t; S_=s-d*t
                P.loft([[c+D*w*k*x+S_*e*q*y+V((0,0,h*z+j_()*.4)) for q,z in ((-1,-.45),(-.55,-1),(.55,-1),(1,-.45),(1,.35),(.5,.85),(-.5,.85),(-1,.35))] for k,x,y in ((-1,1,.55),(-1,.8,.95),(-1,.3,1.02),(1,.3,1.02),(1,.8,.95),(1,1,.55))],mat='bag',smooth=True)
def hesco(P,a,b,h=8,w=6):
    a,b=V(a),V(b); L=(b-a).length; n=max(1,round(L/6)); d=(b-a).normalized(); s=V((-d.y,d.x,0))*w/2; rnd=random.Random(3)
    for i in range(n):
        p,q=a+d*(L*i/n+.08),a+d*(L*(i+1)/n-.08); z=a.z; g=rnd.uniform(-.3,.2); m=(p+q)/2; P.loft([[p-s+V((0,0,0)),q-s,q+s,p+s],[p-s*1.05+V((0,0,h*.5)),q-s*1.05+V((0,0,h*.5)),q+s*1.05+V((0,0,h*.5)),p+s*1.05+V((0,0,h*.5))],[p-s+V((0,0,h)),q-s+V((0,0,h)),q+s+V((0,0,h)),p+s+V((0,0,h))]],mat='bag',bevel=.3)
        P.loft([[p-s*.9+V((0,0,h-.1)),q-s*.9+V((0,0,h-.1)),q+s*.9+V((0,0,h-.1)),p+s*.9+V((0,0,h-.1))],[m+(x-m)*.35+V((0,0,h+1.0+g)) for x in (p-s,q-s,q+s,p+s)]],mat='sand',bevel=.5)
        for k in (1,-1): F=[p+s*k*1.06,q+s*k*1.06]; P.add([F[0]+V((0,0,.1)),F[1]+V((0,0,.1)),F[1]+V((0,0,h)),F[0]+V((0,0,h))],[[0,1,2,3]],mat='mesh',bevel=0); [beam(P,f,f+V((0,0,h)),.09,'steel',5) for f in F]
def jersey(P,x,y,ang=0,L=10,mat='conc'): c,s=math.cos(ang),math.sin(ang); pr=[(-1.5,0),(1.5,0),(1.5,.6),(.75,1.9),(.5,4),(-.5,4),(-.75,1.9),(-1.5,.6)]; P.loft([[(x+t*c-a*s,y+t*s+a*c,z+1) for a,z in pr] for t in (-L/2,L/2)],mat=mat,bevel=.12)
def twall(P,x,y,ang=0,w=5.6,h=15): c,s=math.cos(ang),math.sin(ang); pr=[(-2.6,0),(2.6,0),(2.6,.8),(.9,2.2),(.65,h),(-.65,h),(-.9,2.2),(-2.6,.8)]; P.loft([[(x+t*c-a*s,y+t*s+a*c,z+1) for a,z in pr] for t in (-w/2+.06,w/2-.06)],mat='conc',bevel=.15); [beam(P,(x+t*c,y+t*s,h+.8),(x+t*c,y+t*s,h+1.6),.18,'dsteel',6) for t in (-1.4,1.4)]
def flood(P,x,y,z,h,a=(0,-1),n=2):
    beam(P,(x,y,z),(x,y,z+h),.3,'steel',10); bx(P,x-.9,x+.9,y-.9,y+.9,z,z+.9,'conc'); d=V((a[0],a[1],0)).normalized(); s=V((-d.y,d.x,0)); beam(P,V((x,y,z+h))-s*n*1.1,V((x,y,z+h))+s*n*1.1,.18)
    for i in range(n): c=V((x,y,z+h))+s*(i-(n-1)/2)*2.1+d*.5; f=(d*.8-V((0,0,.6))).normalized(); u=s; v=f.cross(u); P.loft([[c+u*k*q+v*j*q*.75 for k,j in ((-1,-1),(1,-1),(1,1),(-1,1))] for c,q in ((c,.55),(c+f*.9,.9))],mat='dsteel'); P.loft([[c+f*e+u*k*.78+v*j*.58 for k,j in ((-1,-1),(1,-1),(1,1),(-1,1))] for e in (.9,.95)],mat='lamp',bevel=0)
def onq(q,u,v,e=0): a,b,c,d=map(V,q); n=(b-a).cross(d-a).normalized(); return (a*(1-u)+b*u)*(1-v)+(d*(1-u)+c*u)*v+n*e
def plate(P,q,u0,u1,v0,v1,e0,e1,mat,b=.06): P.loft([[onq(q,u,v,e) for u,v in ((u0,v0),(u1,v0),(u1,v1),(u0,v1))] for e in (e0,e1)],mat=mat,bevel=b)   # a box lying on a sloping wall
def walllamp(P,x,y,z,d=-1): bx(P,x-.7,x+.7,y,y+d*.9,z,z+.7,'dsteel',.08); bx(P,x-.5,x+.5,y+d*.15,y+d*.8,z-.12,z+.02,'lamp',0)
def window(P,a,b,z0,z1,out,frame='dsteel',bars=1,sill=True,blind=.0):
    """a,b: ends on the wall (x,y); out: outward direction"""
    a,b=V((*a,0)),V((*b,0)); d=(b-a).normalized(); o=V((*out,0)).normalized(); L=(b-a).length; q=lambda t,h,e:a+d*t+V((0,0,h))+o*e; B=lambda t0,t1,h0,h1,e0,e1,m:P.loft([[q(t,h,e) for t,h in ((t0,h0),(t1,h0),(t1,h1),(t0,h1))] for e in (e0,e1)],mat=m,bevel=.04)
    B(0,L,z0,z1,-.1,.06,'glass'); f=.28; B(-f,0,z0-f,z1+f,-.1,.5,frame); B(L,L+f,z0-f,z1+f,-.1,.5,frame); B(0,L,z1,z1+f,-.1,.5,frame); B(0,L,z0-f,z0,-.1,.5,frame); [B(L*i/(bars+1)-.1,L*i/(bars+1)+.1,z0,z1,-.05,.28,frame) for i in range(1,bars+1)]
    if sill: B(-.6,L+.6,z0-.75,z0-f,-.1,.85,'conc')
def louver(P,x0,x1,y,z0,z1,d=-1,mat='dsteel'): bx(P,x0,x1,y-.05,y+d*.1,z0,z1,'black',0); [bx(P,x0-.25,x1+.25,y,y+d*.45,z,z+.25,'steel',0) for z in (z0-.25,z1)]; n=int((z1-z0)/.6); [P.loft([[(x,y+d*.05,z0+.6*i+.35),(x,y+d*.4,z0+.6*i),(x,y+d*.4,z0+.6*i+.09),(x,y+d*.05,z0+.6*i+.45)] for x in (x0,x1)],mat=mat,bevel=0) for i in range(n)]
def mandoor(P,x,y,z,d=-1,mat='green'): bx(P,x-2.1,x+2.1,y-.1,y+d*.35,z,z+8.3,'dsteel',.05); bx(P,x-1.7,x+1.7,y,y+d*.5,z+.1,z+7.9,mat,.06); bx(P,x+1.0,x+1.35,y,y+d*.75,z+3.6,z+4.3,'steel',.05); bx(P,x-2.8,x+2.8,y,y+d*2.4,z+8.8,z+9.15,'steel',.05); walllamp(P,x,y,z+10.2,d)
def stairs(P,x0,x1,y0,z0,y1,z1,mat='steel'):
    n=max(2,round(abs(z1-z0)/.85)); [bx(P,x0,x1,y0+(y1-y0)*i/n,y0+(y1-y0)*(i+.95)/n,z0+(z1-z0)*(i+1)/n-.15,z0+(z1-z0)*(i+1)/n,mat,0) for i in range(n)]; [bar(P,(x,y0,z0),(x,y1,z1),.28,mat) for x in (x0,x1)]; [(beam(P,(x,y0,z0+3.8),(x,y1,z1+3.8),.12,mat,6),[beam(P,(x,y0+(y1-y0)*t,z0+(z1-z0)*t),(x,y0+(y1-y0)*t,z0+(z1-z0)*t+3.8),.1,mat,5) for t in (0,.33,.66,1)]) for x in (x0,x1)]
def ladder(P,x,y,z0,z1,d=-1): [beam(P,(x+k*.9,y+d*.8,z0),(x+k*.9,y+d*.8,z1+2.5),.12,'steel',6) for k in (1,-1)]; [beam(P,(x-.9,y+d*.8,z),(x+.9,y+d*.8,z),.08,'steel',5) for z in [z0+1.1*i for i in range(1,int((z1-z0)/1.1)+1)]]; [hoop(P,(x,y+d*1.9,z),(0,0,1),[(0,1.5),(.2,1.5),(.2,1.4),(0,1.4)],14,'steel') for z in [z0+8+4*i for i in range(max(0,int((z1-z0-7)/4)+1))]]
def container(P,x,y,z,ang=0,mat='sheett',L=24,w=9.6,h=10.2):
    c,s=math.cos(ang),math.sin(ang); R=lambda x0,x1,y0,y1,z0,z1,m,b=.08:P.loft([[(x+X*c-Y*s,y+X*s+Y*c,Z) for X,Y in ((x0,y0),(x1,y0),(x1,y1),(x0,y1))] for Z in (z0+z,z1+z)],mat=m,bevel=b)
    R(-L/2+.2,L/2-.2,-w/2+.2,w/2-.2,.3,h-.2,mat,0); [R(i*(L/2-.35)-.35,i*(L/2-.35)+.35,j*(w/2-.35)-.35,j*(w/2-.35)+.35,0,h,'tan' if mat=='sheett' else 'dsteel') for i in (1,-1) for j in (1,-1)]; [R(-L/2,L/2,j*(w/2-.25)-.25,j*(w/2-.25)+.25,a,a+.6,'tan' if mat=='sheett' else 'dsteel') for j in (1,-1) for a in (0,h-.6)]; [R(i*(L/2-.25)-.25,i*(L/2-.25)+.25,-w/2,w/2,a,a+.6,'tan' if mat=='sheett' else 'dsteel') for i in (1,-1) for a in (0,h-.6)]
    [R(-L/2-.15,-L/2+.1,j-.1,j+.1,.6,h-.6,'steel',0) for j in (-3,-1.2,1.2,3)]; return R
def generator(P,x,y,z): bx(P,x-7,x+7,y-3.2,y+3.2,z+.6,z+6.6,'tan',.25); bx(P,x-7.3,x+7.3,y-3,y+3,z,z+.8,'dsteel'); louver(P,x-6,x-1,y-3.2,z+1.6,z+5.6); [bx(P,x+.4+2.9*i,x+2.9+2.9*i,y-3.35,y-3.1,z+1.2,z+5.9,'tan',.05) for i in range(2)]; path(P,[(x+4,y,z+6.4),(x+4,y,z+9.4),(x+5.2,y,z+10)],.42,'rust',12); cyl(P,x-3.5,y,z+6.5,1.9,.35,'dsteel',seg=24); text('GEN 1',(x+1,y-3.42,z+4.6),1.0,'black',(math.pi/2,0,0))
def flagpole(P,x,y,z,h):
    prism(P,rect(x-2.2,x+2.2,y-2.2,y+2.2),z,rect(x-1.3,x+1.3,y-1.3,y+1.3),z+2.4,'conc'); P.lathe((x,y,z+2),(0,0,1),[(0,.32),(h,.16),(h,.34),(h+.5,.3),(h+.7,.02)],12,mat='white'); n=16; W,H=11,6.2
    f=lambda u,v:(x+.2+W*u*.93,y+1.1*math.sin(u*7+v*.8)*u**.6,z+h+1.4-H*v-1.5*u*u); P.add([f(i/n,j/6) for j in range(7) for i in range(n+1)],[[j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i] for j in range(6) for i in range(n)],mat='flag',smooth=True,bevel=0)
def radome(P,c,r,z_cut=-.35):
    """ball of flat panels with seams"""
    import bmesh as bmx; t=bmx.new(); bmx.ops.create_icosphere(t,subdivisions=3,radius=r); c=V(c); P.lathe(c,(0,0,1),[(r*.955*math.sin(a),max(r*.955*math.cos(a),.02)) for a in (math.asin(z_cut)+(math.pi/2-math.asin(z_cut))*i/16 for i in range(17))],56,mat='dsteel')
    for f in t.faces:
        m=f.calc_center_median()
        if max(v.co.z for v in f.verts)<z_cut*r: continue
        q=[m+(v.co-m)*.965 for v in f.verts]; q=[V((p.x,p.y,max(p.z,z_cut*r))) for p in q]; P.loft([[c+p*.97 for p in q],[c+p for p in q]],mat='white',bevel=0,smooth=False)
    t.free()
def vehicle(mod,at,ang):
    """one of our own redrawn vehicles, for the scale"""
    import importlib; keep=list(kit.MATS); kit.MATS[:]=['paint','rubber','steel','glass','dark','canvas','red','yellow','bare','lamp','hazard']; m=importlib.import_module(mod); parts=m.build()[0]; names=list(kit.MATS); kit.MATS[:]=keep; return parts,names,at,ang
# --- materials
def look():
    out={}
    for name,(kind,c1,c2,rough,metal) in M.items():
        m=bpy.data.materials.new(name); m.use_nodes=True; N=m.node_tree.nodes; K=m.node_tree.links; B=next(n for n in N if n.type=='BSDF_PRINCIPLED'); O=next(n for n in N if n.type=='OUTPUT_MATERIAL'); col=lambda c:tuple((x/255)**2.2 for x in c)+(1,); out[name]=m
        def nd(t,**k): n=N.new(t); [setattr(n,a,b) for a,b in k.items()]; return n
        def put(s,v):
            if isinstance(v,(int,float)): s.default_value=v
            elif isinstance(v,tuple): s.default_value=v if len(v)==len(s.default_value) else v[:3]
            else: K.new(v,s)
        def ma(op,a,b=None,c=None,clamp=False): n=nd('ShaderNodeMath',operation=op,use_clamp=clamp); [put(n.inputs[i],v) for i,v in enumerate((a,b,c)) if v is not None]; return n.outputs[0]
        def mix(f,a,b,mode='MIX'): n=nd('ShaderNodeMix',data_type='RGBA',blend_type=mode); q=[i for i in n.inputs if i.enabled]; [put(s,v) for s,v in zip(q,(f,a,b))]; return [o for o in n.outputs if o.enabled][0]
        g=nd('ShaderNodeNewGeometry'); pos=g.outputs['Position']; px=nd('ShaderNodeSeparateXYZ'); K.new(pos,px.inputs[0]); X,Y,Z=px.outputs; nn=nd('ShaderNodeSeparateXYZ'); K.new(g.outputs['Normal'],nn.inputs[0]); up=nn.outputs[2]; flat=ma('ABSOLUTE',up); wall=ma('SUBTRACT',1,flat)
        def vec(sx,sy,sz,off=0): n=nd('ShaderNodeVectorMath',operation='MULTIPLY_ADD'); K.new(pos,n.inputs[0]); n.inputs[1].default_value=(sx,sy,sz); n.inputs[2].default_value=(off,off*.7,off*1.3); return n.outputs[0]
        def noise(s,d=4,sz=None,off=0,r=.55): n=nd('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1; n.inputs['Detail'].default_value=d; n.inputs['Roughness'].default_value=r; K.new(vec(s,s,s if sz is None else sz,off),n.inputs['Vector']); return n.outputs[0]
        def step(v,a,b): n=nd('ShaderNodeMapRange',interpolation_type='SMOOTHSTEP'); put(n.inputs[0],v); n.inputs[1].default_value=a; n.inputs[2].default_value=b; return n.outputs[0]
        def ao(d): n=nd('ShaderNodeAmbientOcclusion',samples=3); n.inputs['Distance'].default_value=d; return n.outputs['AO']
        b=nd('ShaderNodeBevel',samples=3); b.inputs['Radius'].default_value=.22; dt=nd('ShaderNodeVectorMath',operation='DOT_PRODUCT'); K.new(b.outputs[0],dt.inputs[0]); K.new(g.outputs['Normal'],dt.inputs[1]); edge=ma('MULTIPLY',ma('SUBTRACT',1,dt.outputs['Value']),7,clamp=True)
        if kind=='emit': B.inputs['Emission Color'].default_value=col(c1); B.inputs['Emission Strength'].default_value=2.0; continue
        big,mid,fine=noise(.045,5),noise(.33,6,off=9),noise(2.6,5,off=17); c=mix(step(big,.36,.64),col(c1),col(c2)); c=mix(1.0,c,mix(step(mid,.25,.75),(.82,.82,.82,1),(1.12,1.12,1.12,1)),'MULTIPLY'); c=mix(1.0,c,mix(fine,(.80,.80,.80,1),(1.18,1.18,1.18,1)),'MULTIPLY'); h=ma('MULTIPLY',fine,.05); R=rough; A=None
        if kind in ('conc','slab'):
            por=nd('ShaderNodeTexVoronoi'); por.inputs['Scale'].default_value=1; K.new(vec(1.7,1.7,1.7),por.inputs['Vector']); hole=ma('MULTIPLY',step(ma('SUBTRACT',.22,por.outputs['Distance']),0,.12),step(mid,.5,.62)); c=mix(ma('MULTIPLY',hole,.6),c,(.05,.045,.04,1)); h=ma('SUBTRACT',h,ma('MULTIPLY',hole,.12))
            w=nd('ShaderNodeVectorMath',operation='ADD'); K.new(vec(.07,.07,.07),w.inputs[0]); nc=nd('ShaderNodeTexNoise'); nc.inputs['Scale'].default_value=.5; nc.inputs['Detail'].default_value=5; K.new(pos,nc.inputs['Vector']); sc=nd('ShaderNodeVectorMath',operation='SCALE'); K.new(nc.outputs[1],sc.inputs[0]); sc.inputs['Scale'].default_value=.22; K.new(sc.outputs[0],w.inputs[1])
            cr=nd('ShaderNodeTexVoronoi',feature='DISTANCE_TO_EDGE'); K.new(w.outputs[0],cr.inputs['Vector']); cr.inputs['Scale'].default_value=1; crack=ma('MULTIPLY',step(ma('SUBTRACT',.012,cr.outputs[0]),0,.010),step(noise(.05,3,off=55),.50,.58)); c=mix(ma('MULTIPLY',crack,.8),c,(.035,.03,.026,1)); h=ma('SUBTRACT',h,ma('MULTIPLY',crack,.25))
            if kind=='conc' : zz=ma('FRACT',ma('DIVIDE',Z,6.0)); j=ma('MULTIPLY',ma('ADD',step(ma('SUBTRACT',.022,zz),0,.01),0),wall); c=mix(ma('MULTIPLY',j,.45),c,(.06,.055,.05,1)); h=ma('SUBTRACT',h,ma('MULTIPLY',j,.15))
            else: s=noise(.11,4,off=77); oil=ma('MULTIPLY',step(s,.58,.80),flat); c=mix(ma('MULTIPLY',oil,.45),c,(.045,.04,.034,1))
        if kind in ('rib','ribz'):
            t=Z if kind=='ribz' else ma('ADD',Y,ma('MULTIPLY',X,step(ma('ABSOLUTE',nn.outputs[1]),.6,.8))); w=ma('SINE',ma('MULTIPLY',t,5.2 if kind=='rib' else 4.2)); h=ma('ADD',h,ma('MULTIPLY',w,.16)); c=mix(ma('MULTIPLY',step(w,-.2,-.95),.42),c,(.03,.03,.03,1))
            seam=ma('FRACT',ma('DIVIDE',t,7.2)); c=mix(ma('MULTIPLY',step(ma('SUBTRACT',.018,seam),0,.01),.6),c,(.04,.04,.04,1))
        if kind in ('rib','ribz','metal'):
            rs=ma('MULTIPLY',step(noise(.22,8,off=33,r=.68),.60,.70),.75); rc=mix(noise(1.3,4),(.10,.040,.016,1),(.22,.10,.045,1)); c=mix(ma('MULTIPLY',rs,.55 if kind!='metal' else .4),c,rc); c=mix(ma('MULTIPLY',ma('MULTIPLY',edge,step(noise(.9,4,off=3),.42,.6)),.7),c,rc if kind=='metal' else (.34,.34,.33,1)); R=ma('ADD',rough,ma('MULTIPLY',rs,.35)); R=ma('ADD',R,ma('MULTIPLY',mid,.15))
        if kind=='conc' or kind=='slab': c=mix(ma('MULTIPLY',ma('MULTIPLY',edge,step(mid,.40,.62)),.55),c,(.46,.42,.35,1))
        if kind=='solar': u=ma('FRACT',ma('DIVIDE',X,1.3)); v=ma('FRACT',ma('DIVIDE',Y,1.3)); l=ma('MAXIMUM',step(ma('SUBTRACT',.07,u),0,.03),step(ma('SUBTRACT',.07,v),0,.03)); c=mix(ma('MULTIPLY',l,.5),c,(.32,.34,.36,1))
        if kind=='mesh':
            u=ma('ADD',X,Y); t=ma('MAXIMUM',step(ma('SUBTRACT',ma('ABSOLUTE',ma('SUBTRACT',ma('FRACT',ma('MULTIPLY',ma('ADD',u,Z),.95)),.5)),.40),0,.03),step(ma('SUBTRACT',ma('ABSOLUTE',ma('SUBTRACT',ma('FRACT',ma('MULTIPLY',ma('SUBTRACT',u,Z),.95)),.5)),.40),0,.03)); A=t
        if kind=='mark': A=ma('SUBTRACT',.92,ma('MULTIPLY',step(noise(.7,7,off=12,r=.7),.44,.60),.72)); A=ma('MULTIPLY',A,ma('SUBTRACT',1,ma('MULTIPLY',step(mid,.55,.68),.5)))
        if kind=='cloth': c=mix(ma('MULTIPLY',step(noise(7,2),.3,.7),.35),c,(.05,.045,.035,1)); h=ma('MULTIPLY',noise(5,3),.12)
        # weather: streaks down the walls, dirt in corners, dust on everything that lies flat and near the ground
        if kind=='new': c=mix(1.0,mix(.35,col(c1),col(c2)),mix(fine,(.90,.90,.90,1),(1.08,1.08,1.08,1)),'MULTIPLY')      # freshly laid or painted: no cracks, stains or dust
        elif kind=='dish': c=mix(ma('MULTIPLY',step(noise(.25,7,off=4),.55,.75),.28),c,(.20,.16,.11,1))
        elif kind not in ('glass','mesh','flag'):
            st=ma('MULTIPLY',ma('MULTIPLY',step(noise(1.15,3,.035,21),.52,.70),step(noise(.10,3,off=5),.38,.60)),wall); c=mix(ma('MULTIPLY',st,.62 if kind in ('conc','rib') else .35),c,(.055,.046,.036,1))
            a4=ao(5.0); gr=ma('MULTIPLY',ma('SUBTRACT',1,a4),ma('ADD',ma('MULTIPLY',mid,1.3),.25),clamp=True); c=mix(ma('MULTIPLY',gr,.80),c,(.050,.041,.031,1)); a1=ao(.7); c=mix(ma('MULTIPLY',ma('SUBTRACT',1,a1),.5),c,(.03,.026,.02,1))
            du=ma('MULTIPLY',step(up,.6,.95) if kind!='solar' else .35,step(ma('ADD',mid,ma('MULTIPLY',big,.5)),.55,1.15)); lo=ma('MULTIPLY',step(ma('SUBTRACT',7.5,Z),0,9),step(mid,.28,.68)); dust=ma('MAXIMUM',ma('MULTIPLY',du,.30),ma('MULTIPLY',lo,.52 if kind!='mark' else .2)); c=mix(dust,c,(.37,.27,.165,1)); R=ma('ADD',R,ma('MULTIPLY',dust,.3)) if kind in ('rib','ribz','metal') else R
        if kind=='glass': du=ma('MULTIPLY',step(mid,.45,.8),.35); c=mix(du,c,(.22,.18,.13,1)); R=ma('ADD',.05,ma('MULTIPLY',du,.8)); h=ma('MULTIPLY',noise(.3,2),.05)
        K.new(c,B.inputs['Base Color']); put(B.inputs['Roughness'],R); B.inputs['Metallic'].default_value=metal
        bp=nd('ShaderNodeBump'); bp.inputs['Strength'].default_value=.75; bp.inputs['Distance'].default_value=1.0; K.new(h,bp.inputs['Height']); K.new(bp.outputs[0],B.inputs['Normal'])
        if A is not None: K.new(A,B.inputs['Alpha'])
    return out
def studio(w,h,samples):
    S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.samples=samples; S.cycles.use_denoising=True; S.cycles.use_adaptive_sampling=True; S.cycles.max_bounces=5; S.cycles.transparent_max_bounces=10; S.render.threads_mode='FIXED'; S.render.threads=int(os.environ.get('THREADS','6')); S.view_settings.view_transform='AgX'
    for l in ('AgX - Medium High Contrast','Medium High Contrast'):
        try: S.view_settings.look=l; break
        except TypeError: pass
    S.view_settings.exposure=.50; S.render.resolution_x,S.render.resolution_y=w,h; S.world=bpy.data.worlds.new('w'); S.world.use_nodes=True; N=S.world.node_tree; bg=N.nodes['Background']; sky=N.nodes.new('ShaderNodeTexSky'); kinds=[e.identifier for e in sky.bl_rna.properties['sky_type'].enum_items]; sky.sky_type=next(k for k in ('MULTIPLE_SCATTERING','NISHITA','SINGLE_SCATTERING') if k in kinds)
    sky.sun_disc=False; sky.sun_elevation=math.radians(42); sky.sun_rotation=math.radians(230); hs=N.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=.42; N.links.new(sky.outputs[0],hs.inputs['Color']); N.links.new(hs.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.095
    l=bpy.data.objects.new('sun',bpy.data.lights.new('sun','SUN')); S.collection.objects.link(l); l.data.energy=4.4; l.data.color=(1,.90,.76); l.data.angle=.009; l.rotation_euler=V((.62,.55,-.62)).to_track_quat('-Z','Y').to_euler(); return S
def ground(mats,hole=None):
    """desert floor with pebbles, stones and dry grass"""
    bpy.ops.mesh.primitive_plane_add(size=6000); o=bpy.context.object; m=bpy.data.materials.new('ground'); m.use_nodes=True; N=m.node_tree.nodes; K=m.node_tree.links; B=next(n for n in N if n.type=='BSDF_PRINCIPLED'); g=N.new('ShaderNodeNewGeometry')
    def noise(s,d,r=.6): n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=s; n.inputs['Detail'].default_value=d; n.inputs['Roughness'].default_value=r; K.new(g.outputs['Position'],n.inputs['Vector']); return n.outputs[0]
    def ramp(v,*st): r=N.new('ShaderNodeValToRGB'); K.new(v,r.inputs[0]); e=r.color_ramp.elements; e[0].position,e[0].color=st[0]; e[1].position,e[1].color=st[-1]; [setattr(e.new(p),'color',c) for p,c in st[1:-1]]; return r.outputs[0]
    def mix(f,a,b,mode='MIX'): n=N.new('ShaderNodeMix'); n.data_type='RGBA'; n.blend_type=mode; q=[i for i in n.inputs if i.enabled]; [K.new(v,s) if not isinstance(v,(int,float,tuple)) else setattr(s,'default_value',v) for s,v in zip(q,(f,a,b))]; return [x for x in n.outputs if x.enabled][0]
    c=ramp(noise(.02,7),(.32,(.30,.190,.100,1)),(.5,(.42,.285,.160,1)),(.68,(.50,.36,.215,1))); c=mix(1.0,c,ramp(noise(.5,8,.72),(.3,(.62,.60,.58,1)),(.7,(1.2,1.2,1.2,1))),'MULTIPLY'); vo=N.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=.75; K.new(g.outputs['Position'],vo.inputs['Vector']); peb=ramp(vo.outputs['Distance'],(.16,(1,1,1,1)),(.30,(0,0,0,1))); sel=ramp(noise(.16,4),(.50,(0,0,0,1)),(.62,(1,1,1,1))); pm=mix(1.0,peb,sel,'MULTIPLY'); c=mix(pm,c,mix(.6,(.34,.27,.20,1),vo.outputs['Color'],'MULTIPLY')); c=mix(ramp(noise(.035,6),(.58,(0,0,0,1)),(.72,(.5,.5,.5,1))),c,(.20,.17,.07,1))
    c=mix(ramp(noise(.011,5,.5),(.40,(.0,.0,.0,1)),(.66,(.55,.55,.55,1))),c,(.235,.150,.080,1))
    bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=1.0; bp.inputs['Distance'].default_value=.9; h=N.new('ShaderNodeMath'); h.operation='MULTIPLY_ADD'; K.new(pm,h.inputs[0]); h.inputs[1].default_value=.5; K.new(noise(.4,9,.68),h.inputs[2]); K.new(h.outputs[0],bp.inputs['Height']); K.new(bp.outputs[0],B.inputs['Normal']); K.new(c,B.inputs['Base Color']); B.inputs['Roughness'].default_value=.97; o.data.materials.append(m)
    rnd=random.Random(8); G=P_()
    for _ in range(1500):
        x,y=rnd.uniform(-190,190),rnd.uniform(-190,190)
        if hole and hole(x,y): continue
        if rnd.random()<.45: r=rnd.uniform(.25,1.0)**1.6+.2; n=rnd.randint(5,7); G.loft([[(x+r*q*math.cos(a)*rnd.uniform(.8,1.2),y+r*q*math.sin(a)*rnd.uniform(.8,1.2),z*r) for a in (2*math.pi*i/n for i in range(n))] for q,z in ((1,-.3),(.95,.35),(.45,.8))],mat='rock',bevel=.05)
        else:
            for _ in range(rnd.randint(9,20)): a=rnd.uniform(0,6.28); d=V((math.cos(a),math.sin(a),0)); p=V((x,y,0))+d*rnd.uniform(0,.9); t=rnd.uniform(1.0,2.6); s=V((-d.y,d.x,0))*.10; G.add([p-s,p+s,p+d*t*.55+V((0,0,t))],[[0,1,2]],mat='grass',bevel=0)
    obj(G.hi,'stones',list(mats.values()))
def finish(P,mats,name='building'):
    o=obj(P.hi,name,list(mats.values()),38)
    for s,at,size,mat,rot in TEXT:
        c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=size; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=.03; t=bpy.data.objects.new('t',c); bpy.context.scene.collection.objects.link(t); t.location=at; t.rotation_euler=rot; c.materials.append(mats[mat])
    TEXT.clear(); return o
def park(v):
    parts,names,at,ang=v; L=kit.MATS[:]; kit.MATS[:]=names; ms=[]
    for n in names:
        m=bpy.data.materials.new('v_'+n); m.use_nodes=True; B=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'); c=dict(paint=(138,122,94),rubber=(36,35,34),steel=(70,68,64),glass=(16,26,32),dark=(26,26,25),canvas=(84,88,62),red=(28,62,128),yellow=(190,150,40),bare=(130,128,120),lamp=(230,225,205),hazard=(180,138,30))[n]; N=m.node_tree.nodes; K=m.node_tree.links; t=N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=.5; t.inputs['Detail'].default_value=8; g=N.new('ShaderNodeNewGeometry'); K.new(g.outputs['Position'],t.inputs['Vector']); r=N.new('ShaderNodeValToRGB'); K.new(t.outputs[0],r.inputs[0]); k=[(x/255)**2.2 for x in c]; r.color_ramp.elements[0].position=.3; r.color_ramp.elements[1].position=.72; r.color_ramp.elements[0].color=(*[x*.72 for x in k],1); r.color_ramp.elements[1].color=(*[min(1,x*1.12+.012) for x in k],1); K.new(r.outputs[0],B.inputs['Base Color']); B.inputs['Roughness'].default_value=.1 if n=='glass' else .75; ms.append(m)
    kit.MATS[:]=L; e=bpy.data.objects.new('v',None); bpy.context.scene.collection.objects.link(e); e.location=at; e.rotation_euler=(0,0,ang)
    for n,p in parts.items(): o=obj(p.hi,'v_'+n,ms); o.parent=e; yield n,o
def shoot(S,at,eye,lens,path):
    c=bpy.data.objects.new('c',bpy.data.cameras.new('c')); S.collection.objects.link(c); c.location=eye; c.data.lens=lens; c.data.clip_end=9000; c.rotation_euler=(V(at)-V(eye)).to_track_quat('-Z','Y').to_euler(); S.camera=c; S.render.filepath=path; S.render.image_settings.file_format='JPEG'; S.render.image_settings.quality=93; bpy.ops.render.render(write_still=True)
