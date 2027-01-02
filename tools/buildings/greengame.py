"""The game's version of the small power buildings (green3d.py, approved by the user): light shapes, all the detail painted into one picture each.
GREEN=<uswind|ussun|cnwind|cnsun> blender -b --factory-startup --python greengame.py -- <ok|hurt|dead> <out prefix> <size> [lo|hi|snow|shape], see lowkit.py and greengame.sh. The front looks to -y; the fan is a piece of its own, it turns in the game"""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import lowkit; from lowkit import *; import green3d as G3, china_hq as Q, airfield as A, barracks as B
WHAT=os.environ['GREEN']; PI=math.pi; ALL=(0,0,-999); cages={}; dens={}; TILE={}; TS=(512,2048); BROKEN=(0,.25,.6)[DMG]; G3.M is M or M.update(G3.M)
def look_():
    """what gives light has no painted colour of its own: the picture gets the colour of the light"""
    m=G3.look3()
    for k,q in m.items():
        if M[k][0]=='emit': N=q.node_tree.nodes; B=next(n for n in N if n.type=='BSDF_PRINCIPLED'); r=N.new('ShaderNodeRGB'); r.outputs[0].default_value=tuple((x/255)**2.2 for x in M[k][1])+(1,); q.node_tree.links.new(r.outputs[0],B.inputs['Base Color'])
    return m
lowkit.look=look_
for m_ in (G3,A,B): [setattr(m_,k,none) for k in ('rail','flagpole','whip','flood','bags','barrel') if hasattr(m_,k)]
real.text=G3.text=text
def roof_(g_,lo,z0,hi,z1,up):
    """tiled roof with lifted corners and a dark edge; its shadow body lies well inside"""
    c=(sum(p[0] for p in lo)/4,sum(p[1] for p in lo)/4,z0-40); F=[]; U=[]
    for i in range(4):
        a,b=V(lo[i]),V(lo[(i+1)%4]); e=[(*a,z0+up),(*a.lerp(b,.2),z0+up*.25),(*a.lerp(b,.8),z0+up*.25),(*b,z0+up)]; a2,b2=(*hi[i],z1),(*hi[(i+1)%4],z1); F+=[[e[0],e[1],a2],[e[1],e[2],b2,a2],[e[2],e[3],b2]]
        d=lambda p:(p[0]*.985+c[0]*.015,p[1]*.985+c[1]*.015,p[2]-1.5); poly(g_,[[p,q,d(q),d(p)] for p,q in zip(e,e[1:])],(c[0],c[1],z0)); U+=[d(p) for p in e[:3]]
    poly(g_,F,c); poly(g_,[U],(c[0],c[1],z0+40)); SH.append(([(c[0]+(p[0]-c[0])*.86,c[1]+(p[1]-c[1])*.86,z0) for p in lo],[(*p,z1-1.0) for p in hi]))
def rod(r,z,n,a=.5): return oc(0,0,r,n,z,a)
def quad(name,q): CUTS.append((name,q)); CUTS.append((name,[q[1],q[0],q[3],q[2]]))
def lantern_lo(x,y,z,r):
    """silk lantern: two joined cups; glows at night"""
    a,b,c=(oc(x,y,q,6,z-t) for q,t in ((r*.35,1.1),(r*1.05,1.2+r*.75),(r*.5,1.3+r*1.5))); [poly('lan',[[p[i],p[(i+1)%6],q[(i+1)%6],q[i]] for i in range(6)],(x,y,z-1.2-r*.75),smooth=True) for p,q in ((a,b),(b,c))]; spark('red',x,y,z-1.2-r*.75,2.3)
def spark(k,x,y,z,s):
    """a light at night, seen from the side players look from"""
    for u in ((.707,.707),(.707,-.707)): shine(k,[(x-u[0]*s,y-u[1]*s,z-s),(x+u[0]*s,y+u[1]*s,z-s),(x+u[0]*s,y+u[1]*s,z+s),(x-u[0]*s,y-u[1]*s,z+s)])
def fan_lo(z,R,turn=PI/2+.14,short=(1,1,1)):
    sec=lambda w,a,b:[(-w,a),(w,a),(w,b),(-w,b)]; S_=[[(x,y,z+k) for x,k in sec(w,a,b)] for y,w,a,b in ((-5.3,2.45,-2.45,2.45),(-3.4,2.98,-2.8,2.9),(5.6,2.95,-2.65,2.95),(8.7,2.3,-1.55,2.6))]
    for a,b in zip(S_,S_[1:]): poly('nac',[[a[i],a[(i+1)%4],b[(i+1)%4],b[i]] for i in range(4)],(0,(a[0][1]+b[0][1])/2,z))
    poly('nac',[S_[0],S_[-1]],(0,2,z)); cube('nac',-1.7,1.7,1.9,7.1,z+2.7,z+4.05); cages['nac']=1.1; SH.append(([V((x,-5,z+k)) for x,k in sec(2.2,-2.2,2.2)],[V((x,8,z+k)) for x,k in sec(2.0,-1.3,2.2)])); cube('nac',-.5,.5,7.5,8.4,z+2.2,z+4.0,tag='small'); spark('red',0,8,z+4,2.6)
    o=lambda y,r,n=6:[(r*math.cos(2*PI*(i+.5)/n),y,z+r*math.sin(2*PI*(i+.5)/n)) for i in range(n)]; a,b=o(-5.35,2.75),o(-8.5,2.35); poly('rotor',[[a[i],a[(i+1)%6],b[(i+1)%6],b[i]] for i in range(6)]+[[b[i],b[(i+1)%6],(0,-10.6,z)] for i in range(6)],(0,-5,z))
    for k in range(3):
        t=turn+2*PI*k/3; e=V((math.cos(t),0,math.sin(t))); g=V((-math.sin(t),0,math.cos(t))); d=V((0,-1,0)); L=R*short[k]; m=V((0,-7.2,z)); at=lambda s,u,w,tw:m+e*s+(g*math.cos(tw)+d*math.sin(tw))*u+(d*math.cos(tw)-g*math.sin(tw))*w
        pr=[(1.6,-1.05,1.05,.85,0),(.24*R,-1.3,2.6,.55,.30),(.80*R,-.75,1.15,.28,.12),(R,-.2,.3,.08,.06)]; pr=[q for q in pr if q[0]<L-.5]+([(L,-.8,1.1,.3,.1)] if L<R else [pr[-1]]); X=lambda s,f,b,h_,tw:[at(s,f-.12,0,tw),at(s,f+(b-f)*.35,h_+.12,tw),at(s,b+.15,0,tw),at(s,f+(b-f)*.35,-h_*.5-.12,tw)]
        for p,q in zip(pr,pr[1:]): a,b=X(*p),X(*q); poly('rotor',[[a[i],a[(i+1)%4],b[(i+1)%4],b[i]] for i in range(4)],tuple(m+e*(p[0]+q[0])/2+(g*(p[1]+p[2]+q[1]+q[2])/4)))
        poly('rotor',[X(*pr[-1])],tuple(m))
    cages['rotor']=.9; dens['rotor']=1.3
SHORT=((1,1,1),(1,1,.72),(1,.42,.72))[DMG]
def uswind(h=90):
    G3.uswind(P,h,short=SHORT); f=lambda z:3.6-1.9*(max(z,0)/h)**.8; n=10; zz=(-.5,h*.33,h*.66,h-9.3)
    for a,b in zip(zz,zz[1:]): body('mast',rod(f(a)+.2,a,n),rod(f(b)+.2,b,n),top=False,smooth=True)
    body('mast',rod(f(h-9)+.2,h-9,8),rod(f(h)+.55,h-2.3,8),top=False,smooth=True); body(None,rod(f(0)-.1,-.5,8),rod(f(h)-.1,h-2,8),shadow=True); z=h-9; r=f(z)
    a,b,c=rod(r+.1,z-1.6,10),rod(r+2.75,z-.25,10),rod(r+2.75,z+.3,10); poly('mast',[[a[i],a[(i+1)%10],b[(i+1)%10],b[i]] for i in range(10)],(0,0,z+6)); poly('mast',[c],ALL); TEAM.extend([[b[i],b[(i+1)%10],c[(i+1)%10],c[i]] for i in range(10)])
    cube('mast',-1.5,1.5,-4.45,-3.0,-.4,6.9); cube('mast',2.3,4.45,-2.05,.8,1.3,5.1,tag='small'); cages['mast']=1.0; spark('spot',0,-5,6.2,3); [TEAM.append([(k*3.03,a_,z_) for a_,z_ in (((.6,h-1.05),(5.1,h-1.05),(5.1,h-.35),(.6,h-.35)) if k>0 else ((5.1,h-1.05),(.6,h-1.05),(.6,h-.35),(5.1,h-.35)))]) for k in (1,-1)]
    fan_lo(h,31,short=SHORT)
def net(q,h=86,n=6):
    f=lambda z:8.2-5.9*(z/h)**.8; Z=[h*(1-(1-k/n)**1.18) for k in range(n+1)]
    for z0,z1 in zip(Z,Z[1:]):
        a,b=f(z0),f(z1); [bar(q,(s*a,0,z0),(-s*b,0,z1),.36,'lacqd') for s in (1,-1)]; z1<h-1 and (bar(q,(-b,0,z1),(b,0,z1),.52,'lacq'),bar(q,(-b,0,z1-1.5),(b,0,z1-1.5),.24,'lacqd')); q.lathe((0,-.5,z0+(z1-z0)*a/(a+b)),(0,1,0),[(0,.85),(.9,.85)],16,mat='goldn')
def cnwind(h=86,n=6):
    G3.cnwind(P,h,n,short=SHORT); f=lambda z:8.2-5.9*(max(z,0)/h)**.8; Z=[h*(1-(1-k/n)**1.18) for k in range(n+1)]; I=((-1,-1),(1,-1),(1,1),(-1,1)); C=lambda z:[V((f(z)*i,f(z)*j,z)) for i,j in I]; sq=lambda p,w:[p+V((u*w,v*w,0)) for u,v in I]; ZL=(0,Z[2],Z[4],h)
    for p in C(0): cube('base',p.x-2.05,p.x+2.05,p.y-2.05,p.y+2.05,-.6,.75); body('base',[(*q,.7) for q in rect(p.x-1.6,p.x+1.6,p.y-1.6,p.y+1.6)],[(*q,2.7) for q in rect(p.x-1.25,p.x+1.25,p.y-1.25,p.y+1.25)])
    for i in range(4):
        L=[C(z)[i] for z in ZL]; [body('legs',sq(a,.84),sq(b,.84),top=False) for a,b in zip(L,L[1:])]; [body('legs',sq(C(z)[i]-V((0,0,1.0)),1.38),sq(C(z)[i]+V((0,0,1.0)),1.38)) for z in Z[1:-1]]; SH.extend((sq(a,.6),sq(b,.6)) for a,b in zip(L,L[1:]))
    TILE['net']=((0,0,512,2048),(-9,0,9,h),False,net)
    for i in range(4):
        L=[(C(z)[i],C(z)[(i+1)%4]) for z in ZL]
        for (a,b),(c,d) in zip(L,L[1:]): quad('net',[a,b,d,c])
    # gallery: a closed railing with the crosses painted on
    zg=h-11; w=f(zg)+2.6; P.g='gal'; [bx(P,*q,zg+.3,zg+2.9,'lacqd',0) for q in ((-w+.35,w-.35,-w+.35,-w+.45),(-w+.35,w-.35,w-.45,w-.35),(-w+.35,-w+.45,-w+.4,w-.4),(w-.45,w-.35,-w+.4,w-.4))]; a=rect(-w-.28,w+.28,-w-.28,w+.28); body('gal',[(*p,zg-.75) for p in rect(-w-.05,w+.05,-w-.05,w+.05)],[(*p,zg+.4) for p in a],bot=True); b=rect(-w+.05,w-.05,-w+.05,w-.05); poly('gal',[[(*b[k],zg+.4),(*b[(k+1)%4],zg+.4),(*b[(k+1)%4],zg+3.1),(*b[k],zg+3.1)] for k in range(4)],(0,0,zg+1)); b=rect(-w+.5,w-.5,-w+.5,w-.5); poly('gal',[[(*b[k],zg+.4),(*b[(k+1)%4],zg+.4),(*b[(k+1)%4],zg+3.1),(*b[k],zg+3.1)] for k in range(4)],(0,0,zg+1),inside=True); cages['gal']=.6; SH.append(([(*p,zg-.6) for p in rect(-w+.1,w-.1,-w+.1,w-.1)],[(*p,zg+.2) for p in rect(-w+.1,w-.1,-w+.1,w-.1)]))
    w=f(h)+1.3; e=w+3.5; E_=rect(-e,e,-e,e); body('roof',[(*p,h-1.1) for p in rect(-w-.25,w+.25,-w-.25,w+.25)],[(*p,h+1.9) for p in rect(-w-1.2,w+1.2,-w-1.2,w+1.2)],top=False,bot=True); roof_('roof',E_,h+2.0,rect(-1.9,1.9,-1.9,1.9),h+6.4,1.9); cages['roof']=2.3; body('roof',rod(2.3,h+5.4,8),rod(2.3,h+7.3,8),top=False)
    [lantern_lo(i*(w+3.2),j*(w+3.2),h+3.0,1.15) for i,j in I]
    for i in range(4):                                            # silk banners in the owner's colour
        t=i*PI/2; c,s=math.cos(t),math.sin(t); y=-(f(Z[3])+1.45); R=lambda x,z,dy=0:(x*c-(y-dy)*s,x*s+(y-dy)*c,z); z0,z1=Z[2]+2.2,Z[3]-1.2; q=[R(-2.3,z0,.3),R(2.3,z0,.3),R(2.3,z1),R(-2.3,z1)]; TEAM.extend([q,q[::-1]])
    fan_lo(h+8.9,31,short=SHORT)
def panel_lo(x,y,z,w,h,tilt,ground):
    v,n=V((0,math.cos(tilt),math.sin(tilt))),V((0,-math.sin(tilt),math.cos(tilt))); o=V((x,y,z)); at=lambda a,b,k=0:o+V((a,0,0))+v*b+n*k; R=lambda i,k:[at(a,b,k) for a,b in ((-w/2+i,i),(w/2-i,i),(w/2-i,h-i),(-w/2+i,h-i))]
    body('sun',R(-.06,-.55),R(-.06,.24),bot=True); SH.append((R(.2,-.45),R(.2,.0))); m=at(0,h*.5,-1)
    for a in (-w*.33,w*.33): pole('legs',(x+a,m.y,ground),(x+a,m.y,m.z+.4),.5,None,4)
def fence(q):
    """a piece of wire fence, 9.4 long and 4.8 high"""
    for i in range(5): x=-4.65+i*2.325; bar(q,(x,0,0),(x,0,4.75),.42,'steel')
    [bar(q,(-4.7,0,z),(4.7,0,z),.3,'steel') for z in (.3,4.45)]
    for i in range(-5,12): [bar(q,(-4.7+i*.95+(0 if s>0 else 4.2),.1,.3),(-4.7+i*.95+(4.2 if s>0 else 0),.1,4.5),.13,'steel') for s in (1,-1)]
def ussun():
    X0,X1,Y0,Y1=-24,24,-17,17; Gr=.8; G3.ussun(P,BROKEN); poly('slab',[[(*p,Gr+.04) for p in rect(X0,X1,Y0,Y1)]],ALL); r=rect(X0,X1,Y0,Y1); poly('slab',[[(*r[k],-1),(*r[(k+1)%4],-1),(*r[(k+1)%4],Gr+.04),(*r[k],Gr+.04)] for k in range(4)],(0,0,-5),tag='small')
    for y in (-.9,10.1): cube('slab',-21.5,21.5,y-.7,y+.7,Gr,Gr+.6,tag='small')
    def wall_(x0,x1,y0,y1): a,b=rect(x0-.1,x1+.1,y0-.1,y1+.1),rect(x0+.05,x1-.05,y0+.05,y1-.05); body('wall',[(*p,-.4) for p in a],[(*p,4.65) for p in b],shadow=True)
    wall_(X0+1,X1-1,Y1-2.2,Y1+.1); wall_(X0-.15,X0+2.15,6.1,Y1-2); wall_(X1-2.15,X1+.15,6.1,Y1-2); TILE['net']=((0,0,512,256),(-4.7,0,4.7,4.8),False,fence)
    for x in (X0+1,X1-1): cube('wall',x-.65,x+.65,Y0+2,6.3,-.5,1.75); quad('net',[(x,Y0+3.0,1.6),(x,6.2,1.6),(x,6.2,6.4),(x,Y0+3.0,6.4)])
    for x,y,t in ((X0+1.3,Y0+1.6,6.6),(X1-1.3,Y0+1.6,6.6),(X0+1.3,Y1-1.3,8.0),(X1-1.3,Y1-1.3,8.0)):
        sq=lambda s,z:[(*p,z) for p in rect(x-s,x+s,y-s,y+s)]; body('wall',sq(2.15,-.5),sq(1.8,t),top=False,shadow=True); body('wall',sq(2.0,t-.1),sq(2.0,t+.6)); body('wall',oc(x,y,.72,6,t+.55),oc(x,y,.5,6,t+1.85),tag='small'); spark('spot',x,y,t+1.4,3.2); c,d=sq(1.98,t-1.5),sq(1.98,t-.85); TEAM.extend([[c[k],c[(k+1)%4],d[(k+1)%4],d[k]] for k in range(4)])
    for a,b in (((X1-1.5,Y1+.18),(X0+1.5,Y1+.18)),((X0-.2,Y1-3),(X0-.2,6.3)),((X1+.2,6.3),(X1+.2,Y1-3))): TEAM.append([(*a,3.1),(*b,3.1),(*b,3.7),(*a,3.7)])
    [panel_lo(x,y,2.5,13.4,10.2,.5,Gr) for y in (-13.4,.2) for x in (-14.7,0,14.7)]
    x0,x1,y0,y1=-21.4,-8.2,11.2,15.2; cube('cab',x0-.15,x1+.15,y0-.3,y1+.2,Gr,9.35,shadow=True); [cube('cab',x-2.4,x+2.4,11.5,14.9,9.3,11.5) for x in (-18,-12)]; q=[(x0,y0-.42,7.5),(x1,y0-.42,7.5),(x1,y0-.42,8.3),(x0,y0-.42,8.3)]; TEAM.append(q); [shine('win',[(a+.1,y0-.5,6.0),(a+2.1,y0-.5,6.0),(a+2.1,y0-.5,7.0),(a+.1,y0-.5,7.0)]) for a in [x0+2.2*i for i in range(6)]]
    x0,x1=-1.2,6.0; cube('cab',x0+.45,x1-.45,11.25,14.85,Gr,6.85,shadow=True); [body('cab',oc(x0+1.8+1.8*i,13.3,.55,5,6.8),oc(x0+1.8+1.8*i,13.3,.5,5,9.5),tag='small') for i in range(3)]; lamp(16.5,13.2,Gr,14,(-.6,-1),2); cages.update(wall=.9,cab=1.0,slab=.8)
def balus(q):
    """balustrade of a terrace, 37 long and 2.9 high"""
    xs=[-18+36*i/8 for i in range(9)]; [(bx(q,x-.4,x+.4,-.4,.4,0,1.7,'lime2',.06),q.lathe((x,0,1.7),(0,0,1),[(0,.44),(.2,.54),(.55,.44),(1,.05)],12,mat='goldn')) for x in xs]; bar(q,(-18,0,1.15),(18,0,1.15),.36,'lacq')
def cnsun():
    YS=((-17,-6),(-6,5),(5,17)); X0,X1=-21,21; G3.cnsun(P,BROKEN); T=15.5; TILE['net']=((0,0,512,128),(-18.5,0,18.5,2.9),False,balus)
    for k,(y0,y1) in enumerate(YS):
        z=1.5+k*5; zb=-1 if k==0 else z-5; poly('base',[[(X0-.1,y0-.15,zb),(X1+.2,y0-.15,zb),(X1+.2,y0-.15,z+.12),(X0-.1,y0-.15,z+.12)]],(0,y1+4,-5)); poly('base',[[(X1+.15,y0-.15,-1),(X1+.15,y1-.15 if k<2 else 17.1,-1),(X1+.15,y1-.15 if k<2 else 17.1,z+.12),(X1+.15,y0-.15,z+.12)]],(-50,0,0)); poly('base',[[(*p,z+.12) for p in rect(X0,X1+.15,y0-.15,y1-.15 if k<2 else 17)]],ALL); SH.append(([(*p,-1) for p in rect(X0+.3,X1-.3,y0+.3,y1)],[(*p,z-.2) for p in rect(X0+.3,X1-.3,y0+.3,y1)])); quad('net',[(-16.25,y0+.42,z),(20.75,y0+.42,z),(20.75,y0+.42,z+2.9),(-16.25,y0+.42,z+2.9)])
    cube('gw',-21.45,-16.35,-17.45,17.35,-1,T+.12,shadow=True); cube('gw',-16.5,21.4,14.4,17.4,-1,T+.12,shadow=True)
    def teeth(a,b,w=1.9,gap=1.5):
        a,b=V((*a,0)),V((*b,0)); L=(b-a).length; n=int((L+gap)/(w+gap)); p=(L-w)/max(n-1,1); d=(b-a).normalized(); o=V((d.y,-d.x,0)); c=(a+b)/2; R=lambda c,u,t:[c+d*i*u+o*j*t for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))]; X=lambda c,u,t,z0,z1,**k:body('gw',[q+V((0,0,z0)) for q in R(c,u,t)],[q+V((0,0,z1)) for q in R(c,u,t)],**k); X(c,L/2+.05,.68,T+.1,T+.95)
        for i in range(n): X(a+d*(p*i+w/2),w/2+.1,.78,T+.9,T+2.9,tag='small')
    teeth((-20.5,-17),(-20.5,9.6)); teeth((-17.3,-17),(-17.3,9.6)); teeth((-14.2,16.5),(21,16.5)); cages['gw']=.9
    for y,z in ((-14.6,3.4),(-3.6,8.4)): cube('gw',-16.9,-15.45,y-1.35,y+1.35,z-.05,z+3.35,tag='small'); shine('win',[(-15.3,y-1,z+1.5),(-15.3,y+1,z+1.5),(-15.3,y+1,z+2.6),(-15.3,y-1,z+2.6)])
    X,Y=(-22.6,-15.0),(10.2,17.8); xm,ym=sum(X)/2,sum(Y)/2; c=rect(X[0]-.1,X[1]+.1,Y[0]-.1,Y[1]+.1); body('tow',[(*p,T-5) for p in c],[(*p,T+6) for p in c],top=False,shadow=True); e=rect(X[0]-2.6,X[1]+2.6,Y[0]-2.6,Y[1]+2.6); body('tow',[(*p,T+5.6) for p in c],[(*p,T+8.1) for p in rect(X[0]-1.6,X[1]+1.6,Y[0]-1.6,Y[1]+1.6)],top=False); roof_('tow',e,T+8.0,rect(xm-2.1,xm+2.1,ym-.5,ym+.5),T+14.1,2.0); cages['tow']=2.2; body('tow',oc(xm,ym,.75,5,T+14.1),oc(xm,ym,.3,5,T+16.5),tag='small')
    c=rect(X[0]-.28,X[1]+.28,Y[0]-.28,Y[1]+.28); TEAM.extend([[(*c[k],T+5.55),(*c[(k+1)%4],T+5.55),(*c[(k+1)%4],T+6.35),(*c[k],T+6.35)] for k in range(4)]); [shine('win',q) for q in ([(xm-1.3,Y[0]-.6,T+1.6),(xm+1.3,Y[0]-.6,T+1.6),(xm+1.3,Y[0]-.6,T+5),(xm-1.3,Y[0]-.6,T+5)],[(X[1]+.6,ym-1.3,T+1.6),(X[1]+.6,ym+1.3,T+1.6),(X[1]+.6,ym+1.3,T+5),(X[1]+.6,ym-1.3,T+5)])]
    [lantern_lo(x,y,T+8.6,1.05) for x in (X[0]-2.2,X[1]+2.2) for y in (Y[0]-2.2,Y[1]+2.2)]
    for k,(x,y) in enumerate(((X1-.9,-15.3),(X1-.9,-4.1),(X1-.9,6.9))): z=1.5+5*k; pole('lan',(x,y,z),(x,y,z+7),.34,None,3,tag=''); lantern_lo(x-1.9,y,z+6.6,.95)
    [panel_lo(x,YS[k][0]+2.0,2.9+k*5,16.0,9.0,.47,1.5+k*5) for k in range(3) for x in (-7.3,10.5)]
globals()[WHAT](); [cages.setdefault(g_,1.0) for g_ in LO]
CAM=((0,0,62),(150,-290,190),64) if 'wind' in WHAT else ((0,0,5),(75,-120,100),62); kw=dict(tiles=tiler(TS if WHAT=='cnwind' else {'ussun':(512,256),'cnsun':(512,128)}[WHAT],TILE,P_)) if TILE else {}
run(CAM,pair=dict(legs=('legs','mid') if 'wind' in WHAT else ('legs','sun','cab'),lan=('lan','thin')) if 'wind' not in WHAT or WHAT=='cnwind' else {},cage=cages,dens=dens,**kw)
