"""Three ideas for the Chinese command center, 1.2 times the size of the original (151 x 144 units, garage on the right as in the original).
blender -b --factory-startup --python china_hq.py -- <a|a2|b|c> <out folder> <draft|final> [view...]"""
import sys, os; os.environ['THREADS']=str(min(2,int(os.environ.get('THREADS','2')))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from real import *; from hq import apron, parapet, stripes, rolldoor, crates, cabinets
M.update(stone=('stone',(150,138,118),(126,115,97),.9,0),stone2=('stone',(136,125,107),(113,103,87),.9,0),stone3=('stone',(164,151,129),(140,128,108),.9,0),lime=('stone',(186,176,155),(164,154,134),.85,0),lime2=('stone',(160,151,132),(140,131,114),.85,0),
  tile=('stone',(98,70,50),(78,57,42),.75,0),tile2=('stone',(118,85,61),(92,67,49),.7,0),tile3=('stone',(106,72,52),(84,60,45),.7,0),jade=('stone',(84,93,82),(68,77,69),.6,0),jade2=('stone',(100,109,95),(82,91,80),.55,0),jade3=('stone',(92,100,84),(74,83,71),.6,0),
  slate=('stone',(96,95,90),(78,77,73),.7,0),slate2=('stone',(114,113,107),(94,92,87),.65,0),slate3=('stone',(104,101,94),(86,83,77),.7,0),roof=('conc',(122,116,105),(96,91,82),.95,0),
  red=('metal',(122,30,23),(98,25,19),.55,.05),gold=('metal',(206,158,58),(176,132,46),.4,.35),redc=('cloth',(132,27,21),(110,22,17),.9,0),hedge=('cloth',(66,84,38),(50,66,30),1,0))
M.update(tyre=('mark',(84,76,63),(74,66,55),.9,0),mortar=('stone',(72,60,45),(54,45,34),1,0),board=('metal',(34,27,22),(24,19,16),.6,.05),wood=('stone',(74,48,33),(50,33,23),.85,0),armour=('metal',(86,92,90),(62,66,64),.55,.3))
WORN=dict(stone=('stone',(140,116,82),(100,82,57),.95,0),stone2=('stone',(116,97,70),(84,70,50),.95,0),stone3=('stone',(160,136,99),(120,101,72),.95,0),lime=('conc',(186,171,136),(146,130,99),.92,0),lime2=('conc',(146,136,114),(110,100,82),.92,0),conc=('conc',(140,133,116),(104,97,83),.92,0),conc2=('conc',(98,91,78),(70,64,54),.95,0),slab=('slab',(128,116,94),(94,84,67),.95,0),roof=('conc',(98,90,76),(70,63,52),.95,0),
  tile=('stone',(80,54,39),(54,38,28),.85,0),tile2=('stone',(108,74,52),(72,50,36),.8,0),tile3=('stone',(92,65,47),(62,44,32),.85,0),red=('metal',(92,27,19),(60,19,14),.7,.05),gold=('metal',(150,112,48),(104,77,34),.5,.4),team=('metal',(34,54,98),(24,38,70),.65,.1),green=('metal',(62,70,42),(42,48,30),.7,.15),door=('ribz',(66,74,52),(46,52,37),.65,.3),white=('metal',(158,154,138),(122,117,102),.6,.05),tan=('metal',(118,104,76),(88,77,56),.7,.05),hedge=('cloth',(56,66,32),(40,46,24),1,0))   # the worn look of the game's own China buildings
FINE=1
kit.MATS[:]=list(M); C=-24; GX=48                            # middle of the main building, middle of the way out of the garage
def octa(cx,cy,ap): r=ap/math.cos(math.pi/8); return [(cx+r*math.cos(t),cy+r*math.sin(t)) for t in (-5*math.pi/8+i*math.pi/4 for i in range(8))]   # side 0 looks to the front
def sides(r): return [(r[i],r[(i+1)%len(r)]) for i in range(len(r))]
def walls(lo,z0,hi,z1): n=len(lo); return [((*lo[k],z0),(*lo[(k+1)%n],z0),(*hi[(k+1)%n],z1),(*hi[k],z1)) for k in range(n)]
def size(q): a,b,c,d=map(V,q); return (b-a).length,(d-a).length
def on(P,s,t0,t1,e0,e1,z0,z1,mat,b=.08):
    """box along an upright wall: t along the wall, e out of the wall"""
    a,c=V((*s[0],0)),V((*s[1],0)); d=(c-a).normalized(); o=V((d.y,-d.x,0)); P.loft([[a+d*t+o*e+V((0,0,z)) for t,e in ((t0,e0),(t1,e0),(t1,e1),(t0,e1))] for z in (z0,z1)],mat=mat,bevel=b)
def length(s): return math.dist(*s)
def band(P,ring,e0,e1,z0,z1,mat,b=.1):
    """a belt around a ring; the corners meet"""
    n=len(ring); R=[]
    for e in (e0,e1):
        q=[]
        for i in range(n):
            a,p,c=V(ring[i-1]),V(ring[i]),V(ring[(i+1)%n]); d0,d1=(p-a).normalized(),(c-p).normalized(); o=V((d0.y,-d0.x))+V((d1.y,-d1.x)); q.append(p+o*(e/(o.length_squared/2)))
        R.append(q)
    for i in range(n): j=(i+1)%n; P.loft([[(*R[k][m],z) for k,m in ((0,i),(0,j),(1,j),(1,i))] for z in (z0,z1)],mat=mat,bevel=0 if b<.05 else b)
def grow(ring,e):
    n=len(ring); q=[]
    for i in range(n): a,p,c=V(ring[i-1]),V(ring[i]),V(ring[(i+1)%n]); d0,d1=(p-a).normalized(),(c-p).normalized(); o=V((d0.y,-d0.x))+V((d1.y,-d1.x)); q.append(tuple(p+o*(e/(o.length_squared/2))))
    return q
def stones(P,q,course=3.0,L=6.5,hole=None,seed=1,mats=('stone','stone2','stone3','stone'),e=.5):
    """wall of cut blocks; hole(h0,h1) gives the part (from,to) along the wall that stays open in this course"""
    r=random.Random(seed); w,h=size(q); m=max(1,round(h/course)); n=max(1,round(w/L))
    for j in range(m):
        v0,v1=j/m,(j+1)/m; cut=[i*w/n for i in range(n+1)] if j%2==0 else [0]+[(i+.5)*w/n for i in range(n)]+[w]; o=hole and hole(v0*h,v1*h)
        for a,b in zip(cut,cut[1:]):
            for s,t in ([(a,b)] if not o else [(a,min(b,o[0])),(max(a,o[1]),b)]):
                if t-s>.5: plate(P,q,(s+.07)/w,(t-.07)/w,v0+.07/h,v1-.07/h,-.3,e+r.uniform(0,.22),r.choice(mats),.16)
def slope(P,a,b,a2,b2,z0,z1,up=1.3,pw=1.3,mats=('tile','tile2','tile3'),step=1.9):
    """one side of a tiled roof, slightly hollow, with rows of round tiles; gives back a function for points on it"""
    step*=FINE; A,B,A2,B2=map(V,(a,b,a2,b2)); m=(A+B)/2; d=(B-A).normalized(); inn=V((-d.y,d.x)); w0=(B-A).length/2; w1=(B2-A2).length/2; D=(A2-A).dot(inn); hw=lambda t:w0+(w1-w0)*t
    def pt(x,t,o=0): p=m+d*x+inn*D*t; u=min(1,abs(x)/max(hw(t),.01)); return V((p.x,p.y,z0+(z1-z0)*max(t,0)**pw+up*u**5*(1-t)**2+o))
    nx,nt=20,8; G=[pt(hw(j/nt)*(2*i/nx-1),j/nt,o) for o in (0,-.6*FINE) for j in range(nt+1) for i in range(nx+1)]; k=nx+1; N=k*(nt+1); F=[[j*k+i,j*k+i+1,(j+1)*k+i+1,(j+1)*k+i] for j in range(nt) for i in range(nx)]
    e=list(range(k))+[j*k+nx for j in range(1,nt+1)]+[nt*k+i for i in range(nx-1,-1,-1)]+[j*k for j in range(nt-1,0,-1)]; P.add(G,F+[[x+N for x in f] for f in F]+[[e[i],e[(i+1)%len(e)],e[(i+1)%len(e)]+N,e[i]+N] for i in range(len(e))],mat=mats[0],smooth=True,bevel=0)
    rnd=random.Random(int(A.x*3+A.y*7+z0))
    for q in range(-int(w0/step),int(w0/step)+1):
        x=q*step; T=1 if abs(x)<=w1 else (w0-abs(x))/(w0-w1)
        if T*D<1.2: continue
        g=max(2,round(T*D/2.5/FINE)); P.loft([[pt(x+w*FINE*math.cos(s),t,w*FINE*math.sin(s)-.06)+(V((*-inn,0))*.25 if i==0 and w>.5 else V((0,0,0))) for s in (math.pi*c/5 for c in range(6))] for i in range(g) for t,w in ((T*i/g,.58),(T*(i+.97)/g,.44))],mat=rnd.choice(mats[1:]),bevel=0,smooth=True)   # every tile lies over the next one
    return lambda t,k_,o=0:pt(hw(t)*k_,t,o)
def tube(P,pts,w,h,mat):
    """ridge: a beam with a rounded back along a line of points"""
    R=[]
    for i,p in enumerate(pts): d=pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]; s=V((-d.y,d.x,0)).normalized()*w; R.append([p-s-V((0,0,.5)),p+s-V((0,0,.5)),p+s+V((0,0,h*.6)),p+s*.5+V((0,0,h)),p-s*.5+V((0,0,h)),p-s+V((0,0,h*.6))])
    P.loft(R,mat=mat,bevel=.1)
def tiled(P,lo,z0,hi,z1,mats=('tile','tile2','tile3'),up=1.3,soffit='red',pw=1.3,**k):
    """hipped roof on any ring of sides, with ridges on the corners and a painted beam under the edge"""
    n=len(lo)
    for i in range(n):
        j=(i+1)%n; f=slope(P,lo[i],lo[j],hi[i],hi[j],z0,z1,up,pw,mats,**k); q=[f(t/8,-1) for t in range(9)]; tube(P,q,.75*FINE,1.0*FINE,mats[1]); d=(q[0]-q[1]).normalized(); tube(P,[q[0]-d*.5,q[0]+d*.9*FINE+V((0,0,.25))],.95*FINE,1.5*FINE,mats[0])
    g=grow(lo,-1.1); prism(P,g,z0-1.7,g,z0-.35,soffit,.12); g=grow(lo,-2.4); prism(P,g,z0-2.5,g,z0-1.6,'lime2',.1)
def brackets(P,ring,z,out,gap=5.2,h=2.2,mat='lime2'):
    for s in sides(ring):
        L=length(s); n=max(2,round(L/gap)); [(on(P,s,L*(i+.5)/n-.55,L*(i+.5)/n+.55,-.3,out,z-h*.5,z,mat),on(P,s,L*(i+.5)/n-.45,L*(i+.5)/n+.45,-.3,out*.55,z-h,z-h*.5,mat)) for i in range(n)]
def merlons(P,ring,z,w=4.4,gap=2.0,h=4.2,t=1.5,mat='stone3',low=1.7):
    """battlements"""
    band(P,ring,-t,0,z-.2,z+low,mat); band(P,ring,-t-.15,.25,z-.1,z+.5,'lime2')
    for k,s in enumerate(sides(ring)):                        # the corner pieces of two sides overlap; f keeps their faces apart
        L=length(s); n=max(1,round((L-w)/(w+gap))); p=(L-w)/n; f=.06*(k%2)
        for i in range(n+1): a_,b_=p*i+(f if i==0 else 0),p*i+w-(f if i==n else 0); on(P,s,a_,b_,-t+f,-f,z+low-.1,z+h-f,mat); on(P,s,a_-.2,b_+.2,-t-.2+f,.2-f,z+h-f,z+h+.55-f,'lime2')
def emblem(P,c,n,r):
    c=V(c); n=V(n).normalized(); P.lathe(c-n*.2,n,[(0,r*1.14),(.55,r*1.14),(.75,r*1.05),(.75,r*.95)],48,mat='gold'); P.lathe(c,n,[(0,r),(.62,r)],48,mat='red'); star(P,c+n*.62,n,V((0,0,1))-n*n.z,r*.80,'gold',.22)
def banner(P,s,t,z0,z1,w=4.2,e=.9,mat='team',words=None):
    """hanging cloth with a gold star, on a bar"""
    a,c=V((*s[0],0)),V((*s[1],0)); d=(c-a).normalized(); o=V((d.y,-d.x,0)); m=a+d*t; on(P,s,t-w/2,t+w/2,e,e+.16,z0,z1,mat,0); on(P,s,t-w/2,t+w/2,e-.03,e+.2,z0,z0+.5,'gold',0); beam(P,m-d*(w/2+.6)+o*(e+.1)+V((0,0,z1)),m+d*(w/2+.6)+o*(e+.1)+V((0,0,z1)),.22,'dsteel'); [text(x,tuple(m+o*(e+.2)+V((0,0,z1-(i+.65)*(z1-z0)/len(words)))),w*.62,'gold',(math.pi/2,0,0)) for i,x in enumerate(words)] if words else star(P,m+o*(e+.17)+V((0,0,z1-w*.62)),o,(0,0,1),w*.34,'gold',.05)
def embrasure(P,q,s,h,w=2.6,t=2.6,frame='lime2'):
    """small deep window in a sloping wall, place in units from the lower left"""
    W,H=size(q); u=lambda x:x/W; v=lambda y:y/H; plate(P,q,u(s-w/2-.45),u(s+w/2+.45),v(h-.45),v(h+t+.45),.3,1.0,frame,.1); plate(P,q,u(s-w/2),u(s+w/2),v(h),v(h+t),.9,1.06,'glass',0); plate(P,q,u(s-.12),u(s+.12),v(h),v(h+t),1.0,1.2,'dsteel',0); plate(P,q,u(s-w/2-.8),u(s+w/2+.8),v(h+t+.35),v(h+t+.95),.3,1.9,frame,.1)
def radar(P,x,y,z,a=.35,w=17,h=9.5):
    """modern flat search radar on a turntable"""
    cyl(P,x,y,z,3.2,1.2,'conc',seg=32); cyl(P,x,y,z+1.2,1.7,4.4,'steel',seg=24); cyl(P,x,y,z+5.2,2.5,.9,'dsteel',seg=24); c,s=math.cos(a),math.sin(a); tl=.20; f=lambda X,Y,Z:(x+X*c-(Y+Z*tl)*s,y+X*s+(Y+Z*tl)*c,z+6.1+Z); B=lambda x0,x1,y0,y1,z0,z1,m,b=.08:P.loft([[f(X,Y,Z) for X,Y in ((x0,y0),(x1,y0),(x1,y1),(x0,y1))] for Z in (z0,z1)],mat=m,bevel=b)
    B(-w/2,w/2,-1.2,0,0,h,'white',.2); [B(-w/2+.5,w/2-.5,-1.42,-1.1,.6+i*(h-1)/7,.6+i*(h-1)/7+(h-1)/7-.22,'pv',.05) for i in range(7)]; [B(X-.25,X+.25,0,1.3,.3,h-.3,'steel') for X in (-w*.38,-w*.13,w*.13,w*.38)]; [B(-w/2+.3,w/2-.3,0,.8,Z,Z+.5,'steel') for Z in (1,h*.5,h-1.5)]; B(-2.4,2.4,-.8,2.6,-.6,1.2,'white',.15); B(-w/2,w/2,-1.3,.1,h,h+.9,'white',.12)
def gate(P,x0,x1,y,z0,z1,mat='red',out=-1):
    """two steel doors, painted red, with gold rings"""
    m=(x0+x1)/2
    for a,b in ((x0,m-.1),(m+.1,x1)):
        w=b-a; bx(P,a,b,y,y-.7,z0,z1,mat,.1); [bx(P,a+.4,b-.4,y-.6,y-1.05,z,z+.8,mat,.08) for z in (z0+.5,z0+(z1-z0)*.36,z0+(z1-z0)*.68,z1-1.4)]; [bx(P,x,x+.7,y-.6,y-1.05,z0+.5,z1-.6,mat,.08) for x in (a+.4,b-1.1)]; X=b-1.9 if b<m else a+1.9; hoop(P,(X,y-1.2,z0+(z1-z0)*.5),(0,-1,0),[(0,.85),(.3,.85),(.3,.5),(0,.5)],20,'gold' if mat=='red' else 'rust')
def garage(P,x0,x1,y0,y1,h,o0,o1,oh,wall,G=1.0):
    """box with a real opening in front and the door of the bulldozer in it"""
    bx(P,x0,o0,y0,y1,G,h,wall); bx(P,o1,x1,y0,y1,G,h,wall); bx(P,o0,o1,y0,y1,oh,h,wall,0); bx(P,o0,o1,y0+2.2,y1,G,oh,'conc2',0); bx(P,o0,o1,y0+1.7,y0+2.3,G,oh,'door',0); stripes(P,o0,o1,y0+1.69,G+.05,G+.8); [bx(P,a,b,y0-.35,y0+2.2,G,oh,'steel',.08) for a,b in ((o0-.1,o0+.7),(o1-.7,o1+.1))]; stripes(P,o0,o1,y0-.06,oh+.1,oh+1.1); bx(P,o0-.5,o1+.5,y0+.4,y0+2,oh-1.2,oh,'steel',.1)
def lane(P,G=1.0,y1=-8):
    [bx(P,x-.35,x+.35,-70,y1,G,G+.09,'marky',0) for x in (GX-16,GX+16)]; ringmark(P,(GX,-56,G+.05),7.2,.8); star(P,(GX,-56,G+.05),(0,0,1),(0,1,0),6.0); [bx(P,x,x+5,-71.6,-71.1,G,G+.09,'marky',0) for x in range(-70,26,8)]
def wallcap(P,pts,h=9,G=1.0,mats=('tile','tile2','tile3'),wall='lime2',base=True):
    """garden wall with a small tiled top"""
    for a,b in zip(pts,pts[1:]):
        s=(a,b); L=length(s); on(P,s,0,L,-.9,.9,G,G+h,wall); base and on(P,s,-.1,L+.1,-1.2,1.2,G,G+2.4,'stone2'); n=max(1,round(L/15)); [on(P,s,L*i/n-1.1,L*i/n+1.1,-1.35,1.35,G,G+h+.4,'stone',.15) for i in range(n+(b==pts[-1]))]
        A,B=V((*a,0)),V((*b,0)); d=(B-A).normalized(); o=V((d.y,-d.x,0)); z=G+h; P.loft([[p+o*e+V((0,0,z+q)) for e,q in ((-2.1,-.1),(2.1,-.1),(2.1,.35),(.35,1.9),(-.35,1.9),(-2.1,.35))] for p in (A-d*.6,B+d*.6)],mat=mats[0],bevel=.08); m=round(L/2.2); [beam(P,A+d*L*(i+.5)/m+o*k*2.15+V((0,0,z+.4)),A+d*L*(i+.5)/m+o*k*.3+V((0,0,z+1.95)),.33,mats[1],8) for i in range(m) for k in (1,-1)]; beam(P,A-d*.7+V((0,0,z+2.1)),B+d*.7+V((0,0,z+2.1)),.5,mats[1],10)
def screen(P,x,y,w=24,G=1.0,mats=('tile','tile2','tile3')):
    """free standing stone wall with the emblem, as in front of Chinese army compounds"""
    bx(P,x-w/2-1,x+w/2+1,y-2.4,y+2.4,G,G+2,'stone2',.25); bx(P,x-w/2,x+w/2,y-1.3,y+1.3,G+2,G+14,'lime',.15); [bx(P,x+k*(w/2-.9)-1.4,x+k*(w/2-.9)+1.4,y-1.8,y+1.8,G+2,G+14.4,'stone',.2) for k in (1,-1)]; R=rect(x-w/2-2.2,x+w/2+2.2,y-3.6,y+3.6); H=[(x-w/2+.6,y-.02),(x+w/2-.6,y-.02),(x+w/2-.6,y+.02),(x-w/2+.6,y+.02)]; tiled(P,R,G+16.4,H,G+19.6,mats,up=.7); beam(P,(x-w/2+.2,y,G+19.9),(x+w/2-.2,y,G+19.9),.7,mats[1],10); emblem(P,(x,y-1.35,G+8),(0,-1,0),4.4); emblem(P,(x,y+1.35,G+8),(0,1,0),4.4); [text('保家卫国'[2*(k>0)+e],(x+k*7.5,y-1.42,G+9.9-3.6*e),2.7,'gold',(math.pi/2,0,0)) for k in (-1,1) for e in (0,1)]
def a():
    """A: the original grown up: stone octagon in two storeys under tiled roofs, gate pavilion, garage with a gable roof"""
    P=P_(); G=1.0; cy=18; apron(P,[(-75.5,75.5,-36,72),(-75.5,70,-72,-36)])
    # lower storey: sloping cut stone, a belt of windows, roof
    lo,hi=octa(C,cy,45),octa(C,cy,42.6); prism(P,lo,G,hi,15,'conc2',0); [stones(P,q,2.8,7,seed=k) for k,q in enumerate(walls(lo,G,hi,15))]; [embrasure(P,q,size(q)[0]*u,7.4,4.2,2.6) for k,q in enumerate(walls(lo,G,hi,15)) if k!=0 for u in (.3,.7)]; band(P,lo,0,1.1,G,G+2,'stone2',.25); R=octa(C,cy,42); prism(P,R,14.6,R,23,'lime',.1); band(P,R,0,1.5,14.8,16,'lime2')
    for k,s in enumerate(sides(R)):
        L=length(s); [on(P,s,t-.9,t+.9,-.2,.9,15.8,22.4,'red') for t in (1.2,L/2,L-1.2)]; a_,b_=V(s[0]),V(s[1]); d=(b_-a_)/L
        for t in (L*.16,L*.66): p,q=a_+d*(t-.3),a_+d*(t+L*.18+.3); window(P,tuple(p),tuple(q),17,21,tuple(V((d.y,-d.x))),bars=2)
    brackets(P,R,22.6,4.2); tiled(P,octa(C,cy,47),23.5,octa(C,cy,34.5),30)
    # terrace and upper storey
    T=octa(C,cy,35.5); prism(P,T,26,T,31.2,'lime2',.1); prism(P,octa(C,cy,34.5),31,octa(C,cy,34.5),31.5,'roof',0); band(P,T,-1.2,.3,31,33.4,'lime'); band(P,T,-1.4,.5,33.4,33.9,'lime2'); U=octa(C,cy,24); prism(P,octa(C,cy,24.8),31.4,U,34.5,'stone',.2); prism(P,U,34.4,U,45,'lime',.1)
    for k,s in enumerate(sides(U)):
        L=length(s); [on(P,s,t-.8,t+.8,-.2,.8,34.4,44.6,'red') for t in (.9,L-.9)]; a_,b_=V(s[0]),V(s[1]); d=(b_-a_)/L; o=tuple(V((d.y,-d.x)))
        if k==0: on(P,s,3,L-3,0,.5,36,43.4,'lime2')
        if k in (0,): emblem(P,(*(a_+d*L/2+V(o)*.5),39.7),(*o,0),3.4); [window(P,tuple(a_+d*t),tuple(a_+d*(t+2.2)),37.2,42,o,bars=0) for t in (3.3,L-5.5)]
        elif k==4: m=a_+d*L/2; on(P,s,L/2-2.3,L/2+2.3,-.1,.4,31.6,40.2,'dsteel'); on(P,s,L/2-1.9,L/2+1.9,.2,.6,31.6,39.8,'green'); [window(P,tuple(a_+d*t),tuple(a_+d*(t+3)),37.2,42,o,bars=0) for t in (3.2,L-6.2)]
        else: window(P,tuple(a_+d*3.4),tuple(a_+d*(L-3.4)),37.2,42,o,bars=3)
    band(P,U,0,1.3,43.2,45,'team'); brackets(P,U,47.2,3.8,h=1.9); tiled(P,octa(C,cy,29),48,octa(C,cy,15.5),54.6)
    D=octa(C,cy,16); prism(P,D,51,D,56.6,'lime2',.1); prism(P,octa(C,cy,15),56.5,octa(C,cy,15),56.9,'roof',0); band(P,D,-.9,.2,56.5,58.2,'lime'); z=56.9; rail(P,[(*p,58.2) for p in octa(C,cy,15.5)],2.6,closed=True); radar(P,C,cy-1,z); [whip(P,C+x,cy+y,z,h) for x,y,h in ((-10.5,5,26),(10.5,6,20),(-8,9,16))]; ac(P,C+6.5,cy+8.5,z,5,4,3.4,'white')
    [ac(P,C+k*29.4,cy+y,31.5,5,7,4.4,m) for k,y,m in ((-1,5,'tan'),(-1,-4,'white'),(1,5,'tan'),(1,-4,'white'))]; [ac(P,C+k*9,cy+29.6,31.5,7,5,4.4,'tan') for k in (1,-1)]; [whip(P,C+k*21,cy-21,31.5,20) for k in (1,-1)]; [flood(P,C+k*13,cy-34,33.9,3.4,(0,-1)) for k in (1,-1)]
    # gate pavilion
    py=-38; lo,hi=octa(C,py,19),octa(C,py,17.6); prism(P,lo,G,hi,14,'conc2',0); W=walls(lo,G,hi,14); L=size(W[0])[0]; prism(P,rect(C-10,C+10,-30,-14),G,rect(C-10,C+10,-30,-14),17,'lime2',0); [stones(P,q,2.8,6,seed=30+k,hole=(lambda a_,b_:(1.3,L-1.3)) if k==0 else None) for k,q in enumerate(W) if k!=4]
    bx(P,C-6.9,C+6.9,py-19.9,py-14,G,15.2,'lime',.2); [bx(P,C+k*6.9-1.5,C+k*6.9+1.5,py-21,py-14,G,16,'lime2',.2) for k in (1,-1)]; gate(P,C-5.3,C+5.3,py-19.9,G+.1,12); bx(P,C-5.4,C+5.4,py-20.9,py-19.8,12,15.6,'red',.12); text('指挥中心',(C,py-20.95,13.9),2.2,'gold',(math.pi/2,0,0)); band(P,lo,0,1.0,G,G+1.8,'stone2',.2)
    R=octa(C,py,17); prism(P,R,13.8,R,19.4,'lime',.1); band(P,R,0,.9,17.4,19,'team'); brackets(P,R,20.4,3.4,h=1.5); tiled(P,octa(C,py,22.5),21.2,octa(C,py,2.6),31,up=1.2); prism(P,octa(C,py,3),30,octa(C,py,2.6),32.2,'lime2',.15); cyl(P,C,py,32.1,1.5,1.2,'steel',seg=24); whip(P,C,py,33,15)
    for k,i in ((1,1),(-1,7)): s=sides(octa(C,py,18.6))[i]; banner(P,s,length(s)/2,3.6,14.6,5.4,1.1)
    [bx(P,C-9-1.4*i,C+9+1.4*i,py-23-1.4*i,py-19,G,G+.7*(3-i)*.5,'lime',.1) for i in (0,1,2)]
    # garage under a gable roof
    x0,x1,y0,y1=GX-20,GX+20,-4,54; garage(P,x0+1,x1-1,y0,y1,23,GX-14.5,GX+14.5,18.6,'lime')
    for s,hole in ((((x0,y1),(x0,y0)),None),(((x1,y0),(x1,y1)),None),(((x1,y1),(x0,y1)),None)): L=length(s); stones(P,((*s[0],G),(*s[1],G),(*s[1],10),(*s[0],10)),3,7,seed=int(L)); on(P,s,-.2,L+.2,-.4,1.1,10,11,'lime2')
    for a_,b_ in ((x0,GX-14.5),(GX+14.5,x1)): stones(P,((a_,y0,G),(b_,y0,G),(b_,y0,10),(a_,y0,10)),3,5.5,seed=9); bx(P,a_-.1,b_+.1,y0-1.1,y0+.5,10,11,'lime2')
    for s in (((x0+1,y1),(x0+1,y0)),((x1-1,y0),(x1-1,y1))): a_,b_=V(s[0]),V(s[1]); L=length(s); d=(b_-a_)/L; [window(P,tuple(a_+d*t),tuple(a_+d*(t+7)),13.4,18.4,tuple(V((d.y,-d.x))),bars=2) for t in (5,18.5,32.5,46)]; [on(P,s,t-.8,t+.8,-.2,.8,11,22.6,'red') for t in (1,15.2,29,43,57)]
    [window(P,(GX+t+6,y1),(GX+t,y1),13.4,18.4,(0,1),bars=2) for t in (-13,7)]; mandoor(P,GX,y1,G,1); bx(P,x0,x1,y0-1,y1+1,22.6,24,'red',.12)
    X0,X1,Y0,Y1,ze,zr=x0-3.4,x1+3.4,y0-4,y1+4,24,35; [slope(P,a_,b_,a2,b2,ze,zr,up=.9) for a_,b_,a2,b2 in (((X0,Y1),(X0,Y0),(GX,Y1),(GX,Y0)),((X1,Y0),(X1,Y1),(GX,Y0),(GX,Y1)))]; [P.side([(x0+1,23),(x1-1,23),(GX,33.6)],y,y+1,mat='lime',bevel=0) for y in (y0+.4,y1-1.4)]
    pf=lambda t,k:V((GX+k*(X1-GX)*(1-t),0,ze+(zr-ze)*t**1.3+.9*(1-t)**2)); [tube(P,[pf(t/8,k)+V((0,y,0)) for t in range(9)],.8,1.1,'tile2') for y in (Y0+.5,Y1-.5) for k in (1,-1)]; [P.loft([[pf(t/8,k)+V((0,y+e,q)) for e,q in ((-.3,-.2),(.3,-.2),(.3,-1.9),(-.3,-1.9))] for t in range(9)],mat='red',bevel=0) for y in (Y0+.3,Y1-.3) for k in (1,-1)]
    bx(P,GX-1.5,GX+1.5,Y0-.6,Y1+.6,34.4,37,'team',.3); [bx(P,GX-1.9,GX+1.9,y-1,y+1,34.2,38.6,'tile2',.4) for y in (Y0,Y1)]; emblem(P,(GX,y0+.35,27.6),(0,-1,0),2.8); emblem(P,(GX,y1-.3,27.6),(0,1,0),2.8); [walllamp(P,GX+k*9,y0-1,21.4) for k in (1,-1)]
    lane(P); wallcap(P,[(-74,-22),(-74,70.5),(74,70.5),(74,24)]); screen(P,-59,-62); flagpole(P,72,-12,G,44); generator(P,-62,62,G); ac(P,18,64,G,9,6,5,'tan',2); crates(P,0,64,G,3)
    [flood(P,x,y,G,25,a_,3) for x,y,a_ in ((-71,-40,(1,-.3)),(72,-34,(-1,-.5)))]; cabinets(P,20,-20.4,G,0); [(bx(P,x-1.4,x+1.4,-70.4,-67.6,G,G+3.2,'stone',.25),bx(P,x-1.1,x+1.1,-70.1,-67.9,G+3.2,G+4.2,'lime2',.25)) for x in (-40,-8,12)]
    return P,[('type99',(GX,-32,G),-1.57)],dict(hero=((-1,-1,17),(112,-262,150),53),game=((0,-3,13),(0,-262,236),55),back=((0,2,15),(-130,250,165),53))
def rubble(P,q,seed=1,h=2.3,L=(2.0,5.4),e=.6):
    """wall of rough stones of all sizes, as on the game's own buildings; q: four corners"""
    rnd=random.Random(seed); W,H=size(q); v=0; plate(P,q,0,1,0,1,-.4,.12,'mortar',0)
    while v<H-.6:
        d=h*rnd.uniform(.75,1.3); d=H-v if H-v-d<1.2 else d; u=-rnd.uniform(0,2)
        while u<W:
            w=rnd.uniform(*L); a_,b_=max(u,0),min(u+w,W); u+=w
            if b_-a_<.7: continue
            g=rnd.uniform(.03,.09); t=e*rnd.uniform(.45,1.15); J=lambda:rnd.uniform(-.09,.09); c=[(a_+g,v+g),(b_-g,v+g),(b_-g,v+d-g),(a_+g,v+d-g)]; c=[(x+J(),y+J()) for x,y in c]; m=(sum(x for x,_ in c)/4,sum(y for _,y in c)/4)
            P.loft([[onq(q,x/W,y/H,0) for x,y in c],[onq(q,x/W,y/H,t*.7) for x,y in c],[onq(q,(m[0]+(x-m[0])*.86)/W,(m[1]+(y-m[1])*.8)/H,t+J()) for x,y in c]],mat=rnd.choice(('stone','stone','stone2','stone3')),bevel=.1)
        v+=d
def storey(P,ring,z0,z1,bay=5.2,sill=3.0,head=1.6,deep=1.9,mat='lime',skip=()):
    """a floor with real wall thickness: the glass sits deep between the piers"""
    core=grow(ring,-deep); prism(P,core,z0,core,z1,'mortar',0)
    for k,s in enumerate(sides(ring)):
        f=.07*(k%2); L=length(s); n=max(1,round((L-2)/bay)); w=(L-2)/n; on(P,s,f+.03,L-f-.03,-deep+f,-.03-f,z0+f*.3,z0+sill-f*.3,mat,.05); on(P,s,f+.03,L-f-.03,-deep+f,-.03-f,z1-head+f*.3,z1-f*.3,mat,.05)
        if k in skip: on(P,s,f+.05,L-f-.05,-deep+f,-.05-f,z0+sill-.1,z1-head+.1,mat,0); continue
        for i in range(n+1): on(P,s,w*i+(f if i==0 else 1-w*.17),w*i+(2-f if i==n else 1+w*.17),-deep+f,-f,z0+sill-.05,z1-head+.05,mat,.05)
        for i in range(n): a_,b_=1+w*(i+.17),1+w*(i+.83); m=(a_+b_)/2; on(P,s,a_,b_,-deep-.1,-deep+.35,z0+sill,z1-head,'glass',0); [on(P,s,t-.09,t+.09,-deep,-deep+.55,z0+sill,z1-head,'wood',0) for t in (a_+.1,m,b_-.1)]; h=(z0+sill+z1-head)/2; on(P,s,a_,b_,-deep,-deep+.5,h-.09,h+.09,'wood',0); on(P,s,a_-.25,b_+.25,-.3,.45,z0+sill-.45,z0+sill,'lime2',.05); on(P,s,a_-.2,b_+.2,-.3,.3,z1-head,z1-head+.4,'wood',.03)
def xrail(P,ring,z,h=3.0,mat='wood',closed=True):
    """railing with crosses, as around the original's balcony"""
    for s in (sides(ring) if closed else list(zip(ring,ring[1:]))):
        a_,b_=V((*s[0],z)),V((*s[1],z)); L=(b_-a_).length; n=max(1,round(L/4.6)); u=V((0,0,1)); [bar(P,a_+u*q,b_+u*q,.15,mat) for q in (.35,h)]
        for i in range(n): p,q=a_.lerp(b_,i/n),a_.lerp(b_,(i+1)/n); bar(P,p,p+u*(h+.4),.2,mat); bar(P,p+u*.35,q+u*h,.09,mat); bar(P,p+u*h,q+u*.35,.09,mat)
def gallery(P,ring,z0,z1,n=4,mat='red'):
    """posts of a balcony with a beam on top"""
    for s in sides(ring):
        a_,b_=V(s[0]),V(s[1]); [cyl(P,*a_.lerp(b_,i/n),z0,.5,z1-z0,mat,seg=10) for i in range(n)]; [cyl(P,*a_.lerp(b_,i/n),z0,.75,.6,'lime2',seg=10) for i in range(n)]; on(P,s,0,length(s),-.4,.4,z1-1.1,z1-.1,'wood',.05)
def cloth(P,s,t,z0,z1,w=4.6,e=1.2,mat='team'):
    """hanging cloth with folds and a small star"""
    a_,c_=V((*s[0],0)),V((*s[1],0)); d=(c_-a_).normalized(); o=V((d.y,-d.x,0)); m=a_+d*t; nx,nz=12,14; f=lambda i,j:m+d*w*(i/nx-.5)*(1-.05*math.sin(j/nz*3))+o*(e+.28*math.sin(i*1.35+j*.25)*(j/nz)**.6)+V((0,0,z1-(z1-z0)*j/nz+.35*math.sin(i*.9)*(j/nz)**3)); P.add([f(i,j) for j in range(nz+1) for i in range(nx+1)],[[j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i] for j in range(nz) for i in range(nx)],mat=mat,smooth=True,bevel=0); beam(P,m-d*(w/2+.5)+o*e+V((0,0,z1)),m+d*(w/2+.5)+o*e+V((0,0,z1)),.16,'dsteel',6); star(P,m+o*(e+.42)+V((0,0,z1-w*.75)),o,(0,0,1),w*.27,'gold',.03)
def clutter(P,pts,z,seed=3):
    """small machines on a roof"""
    rnd=random.Random(seed)
    for x,y in pts:
        k=rnd.randrange(5)
        if k==0: ac(P,x,y,z,4.4,3.8,3.2,rnd.choice(('tan','armour')))
        elif k==1: bx(P,x-1.6,x+1.6,y-1.1,y+1.1,z,z+2.4,'armour',.08); bx(P,x-1.9,x+1.9,y-1.4,y+1.4,z+2.4,z+2.6,'rust',0)
        elif k==2: [(cyl(P,x+q,y,z,.42,2.6,'rust',seg=10),cyl(P,x+q,y,z+2.7,.75,.3,'steel',seg=10)) for q in (-.9,.9)]
        elif k==3: cyl(P,x,y,z,1.5,2.9,'rust',seg=18); cyl(P,x,y,z+2.9,1.7,.3,'steel',.9,seg=18)
        else: box_(P,x,y,z,3.2,2.2,1.8,'green',rnd.uniform(-.4,.4))
def cowl(P,x,y,z): cyl(P,x,y,z,1.1,1.6,'rust',seg=16); P.lathe((x,y,z+1.6),(0,0,1),[(0,1.7),(.9,1.9),(1.7,1.2),(2.1,.15)],16,mat='rust')
def dormer(P,c,o,z,w=4.6,d=6,h=3.4):
    """small window house on a tiled roof; c: middle of its front, o: outward direction"""
    c=V(c); o=V(o).normalized(); t=V((-o.y,o.x)); q=[c-t*w/2,c+t*w/2,c+t*w/2-o*d,c-t*w/2-o*d]; prism(P,[tuple(x) for x in q],z-2.5,[tuple(x) for x in q],z+h,'lime',.05); f=(tuple(q[0]),tuple(q[1])); on(P,f,.7,w-.7,-.05,.12,z+.7,z+h-.5,'glass',0); [on(P,f,a_-.14,a_+.14,0,.35,z+.5,z+h-.3,'wood',0) for a_ in (.7,w/2,w-.7)]; [on(P,f,.5,w-.5,0,.45,a_-.15,a_+.15,'wood',0) for a_ in (z+.6,z+h-.4)]
    P.loft([[(*(c+t*k+o*e),z+h+q_) for k,q_ in ((-w/2,-.1),(w/2,-.1),(0,1.7))] for e in (-.05,-d)],mat='lime',bevel=0); m0,m1=c+o*.9,c-o*(d+.5); [slope(P,tuple(m0+t*k*(w/2+.9)),tuple(m1+t*k*(w/2+.9)),tuple(m0+t*k*.05),tuple(m1+t*k*.05),z+h-.35,z+h+2.1,up=.1) if k>0 else slope(P,tuple(m1+t*k*(w/2+.9)),tuple(m0+t*k*(w/2+.9)),tuple(m1+t*k*.05),tuple(m0+t*k*.05),z+h-.35,z+h+2.1,up=.1) for k in (1,-1)]; tube(P,[V((*m0,z+h+2.1)),V((*m1,z+h+2.1))],.35,.55,'tile2')
def wires(P,pts,z,inward=1):
    """three strands on slanted posts along a wall"""
    for a_,b_ in zip(pts,pts[1:]):
        a_,b_=V((*a_,z)),V((*b_,z)); L=(b_-a_).length; n=round(L/7.5); d=(b_-a_)/L; o=V((d.y,-d.x,0))*inward; [bar(P,a_+d*L*i/n,a_+d*L*i/n+V((0,0,2.6))+o*1.2,.13,'rust') for i in range(n+1)]; [beam(P,a_+o*1.2*q+V((0,0,2.6*q)),b_+o*1.2*q+V((0,0,2.6*q)),.06,'dsteel',4) for q in (.4,.7,1)]
def camera(P,x,y,z,a=(0,-1)): d=V((*a,0)).normalized(); c=V((x,y,z)); beam(P,c,c+d*1.2,.12,'dsteel',6); e=c+d*1.3; P.loft([[e+V((-d.y,d.x,0))*i*.32+V((0,0,j*.3))+d*q-V((0,0,.25*q)) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))] for q in (-.2,1.7)],mat='white',bevel=.04)
def speakers(P,x,y,z,h=15): beam(P,(x,y,z),(x,y,z+h),.25,'rust',8); [P.lathe((x,y,z+h-q),a_,[(0,.25),(.9,.45),(1.7,1.15),(1.75,1.0),(1.0,.3)],14,mat='armour') for q,a_ in ((.5,(-.6,-1,-.15)),(.5,(.9,-.5,-.15)),(2.8,(.1,-1,-.15)))]
def tyres(P,x,y,z,n=4): [hoop(P,(x+.15*math.sin(i*2.1),y+.15*math.cos(i*3),z+.05+i*.95),(0,0,1),[(0,1.1),(0,1.75),(.2,1.95),(.7,1.95),(.9,1.75),(.9,1.1)],20,'rubber') for i in range(n)]
def cable(P,a_,b_,sag=3,r_=.09): a_,b_=V(a_),V(b_); q=[a_.lerp(b_,i/12)-V((0,0,sag*(1-(i/6-1)**2))) for i in range(13)]; [beam(P,x,y,r_,'dsteel',4) for x,y in zip(q,q[1:])]
def watch(P,X,Y,h,look,seed,w=6.2,G=1.0):
    """guard tower of rough stone with a roofed platform"""
    q,u=rect(X-w,X+w,Y-w,Y+w),rect(X-w,X+w,Y-w,Y+w,1.6); prism(P,q,G,u,h,'mortar',0); [rubble(P,w_,seed=seed+i) for i,w_ in enumerate(walls(q,G,u,h))]; [embrasure(P,w_,size(w_)[0]/2,a_,1.6,3) for w_ in walls(q,G,u,h) for a_ in (h*.38,h*.7)]; band(P,grow(u,1.3),-3,0,h-.2,h+.9,'lime2',.08); prism(P,u,h-1,u,h+1.2,'roof',0); xrail(P,grow(u,1.1),h+.9,2.8); v=rect(X-w+2.2,X+w-2.2,Y-w+2.2,Y+w-2.2); [bx(P,x-.35,x+.35,y-.35,y+.35,h+.9,h+9.4,'red',.05) for x,y in v]; tiled(P,rect(X-w-1.2,X+w+1.2,Y-w-1.2,Y+w+1.2),h+9.6,rect(X-.05,X+.05,Y-.05,Y+.05),h+15,soffit='wood',up=1.0); flood(P,X+look[0]*w*.68,Y+look[1]*w*.84,h+1,5,look); camera(P,X-look[0]*4,Y+look[1]*(w-.3),h+.2,(0,look[1]))
def a2():
    """A developed: 168 x 156 units, five storeys, in the worn materials of the game. Stone foot, balconies with posts, tiled roofs between the
    storeys, an armoured floor with flat radars, glass command deck with a search radar; fortified gate, signals house, watch tower, garage"""
    global FINE; FINE=.62; P=P_(); G=1.0; cx,cy,g=-26,23,54; apron(P,[(-84,84,-78,78)],step=9); O=lambda ap:octa(cx,cy,ap); rnd=random.Random(4)
    rim=lambda ap,n,o=0:[(cx+ap*math.cos(t),cy+ap*math.sin(t)) for t in (2*math.pi*(i+.5)/n+o for i in range(n))]
    def wallpts(s): a_,b_=V(s[0]),V(s[1]); L=length(s); d=(b_-a_)/L; return a_,d,tuple(V((d.y,-d.x))),L
    def top(ap,z,t=.7,h=1.3): prism(P,O(ap-.4),z-1.2,O(ap-.4),z,'roof',0); band(P,O(ap),-t,0,z-1.2,z+h,'lime2',.06); xrail(P,O(ap-.4),z+h-.1,2.3)
    # 1: foot of rough stone with buttresses and gun slits
    lo,hi=O(49),O(46); prism(P,lo,G,hi,13.5,'mortar',0); W=walls(lo,G,hi,13.5); [rubble(P,q,seed=k) for k,q in enumerate(W)]; band(P,lo,0,1.5,G,G+1.8,'lime2',.2); [embrasure(P,q,size(q)[0]*u,7.0,3.4,2.0) for k,q in enumerate(W) if k for u in (.2,.4,.6,.8)]
    for k,(p,q) in enumerate(zip(lo,hi)):
        u=(V(p)-V((cx,cy))).normalized(); v=V((-u.y,u.x)); f=lambda c_,a_,w_:[tuple(c_+u*i+v*j) for i,j in ((-3,-w_),(a_,-w_),(a_,w_),(-3,w_))]; A,B_=f(V(p),3.6,2.3),f(V(q),1.5,1.7); prism(P,A,G,B_,14.4,'mortar',0); [rubble(P,w_,seed=20+k*3+i,h=2.0,L=(1.8,3.6),e=.5) for i,w_ in enumerate(walls(A,G,B_,14.4)) if i<3]; prism(P,f(V(q),1.9,2.1),14.3,f(V(q),1.9,2.1),15,'lime2',.12)
    # 2: plaster storey behind a balcony
    band(P,hi,-1,1.0,13.3,14.4,'lime2',.1); prism(P,O(46),14,O(46),14.5,'wood',0); storey(P,O(42.3),14.4,24,4.3,3.2,2.0); gallery(P,O(45.3),14.4,24,6); xrail(P,O(45.6),14.4,2.8); brackets(P,O(43),24.2,4.2,gap=3.1,h=1.5,mat='wood'); tiled(P,O(49.2),25.2,O(37.6),31.3,soffit='wood')
    for k,s in enumerate(sides(O(45.6))):
        a_,d,o,L=wallpts(s); [dormer(P,a_+d*L*q,o,27.6) for q in ((.28,.72) if k else ())]
    # 3: concrete storey with flat radar faces
    top(38.6,32); z=32; lo,hi=O(31),O(29.2); prism(P,lo,31.5,hi,43,'conc2',.1); W=walls(lo,31.5,hi,43); band(P,lo,-.2,.7,31.6,32.8,'lime2',.08)
    for k,q in enumerate(W):
        w,h=size(q); [plate(P,q,i/5+.003,(i+1)/5-.003,j/3+.006,(j+1)/3-.006,-.3,.45+rnd.uniform(0,.12),'conc',.06) for i in range(5) for j in range(3)]
        if k%2: plate(P,q,.14,.86,.12,.86,.4,1.5,'armour',.12); plate(P,q,.17,.83,.16,.82,1.4,1.6,'mortar',0); [plate(P,q,.18+.64*i/18+.002,.18+.64*(i+1)/18-.002,.175+.63*j/9+.006,.175+.63*(j+1)/9-.006,1.5,1.75,'tan',0) for i in range(18) for j in range(9)]; plate(P,q,.12,.88,.87,.93,.4,2.4,'armour',.08)
        elif k==0: [embrasure(P,q,w*u,4.6,2.8,2.6) for u in (.1,.24,.76,.9)]; emblem(P,onq(q,.5,.52,.6),(0,-1,.15),3.7)
        else: [embrasure(P,q,w*u,4.6,2.8,2.6) for u in ((.1,.26,.42,.58,.74,.9) if k!=4 else (.1,.26,.74,.9))]
    mandoor(P,cx,cy+30.2,z-1,1,'green'); band(P,hi,-1,.9,42.4,44,'lime2',.08); brackets(P,O(29),44.6,3.0,gap=3,h=1.5,mat='wood'); tiled(P,O(33),45.4,O(25.6),50,soffit='wood',up=1.1); band(P,hi,0,.5,40.6,42.3,'team',.05)
    clutter(P,[(cx+35*math.cos(t),cy+35*math.sin(t)) for t in (.0,.32,.62,.95,1.3,1.9,2.25,2.6,2.95,3.3,3.6,5.9)],z,5); [ac(P,cx+k*34.6,cy-7,z,4.4,6,3.6,'tan') for k in (1,-1)]; [flood(P,cx+k*12,cy-37.4,z+1,2.8,(0,-1),3) for k in (1,-1)]; [path(P,[(*p,z+q) for p in O(33.2)[i:i+4]],w,m) for i,q,w,m in ((1,.5,.28,'rust'),(4,.9,.2,'steel'),(3,.35,.16,'dsteel'))]; [whip(P,*p,z,h) for p,h in ((rim(36.6,8)[5],17),(rim(36.6,8)[6],14))]
    # 4: second balcony
    top(25.8,50.4,h=.6); storey(P,O(21.8),50.3,59.6,3.7,2.9,1.9); gallery(P,O(24.6),50.3,59.8,4); brackets(P,O(22.4),60,3.6,gap=2.8,h=1.4,mat='wood'); tiled(P,O(27.8),60.8,O(20.2),65.2,soffit='wood',up=1.1)
    # 5: armoured floor, then the glass deck
    D=O(20.6); top(20.8,66,h=1); U=O(17.4); prism(P,U,65.5,U,72.4,'mortar',0)
    for k,q in enumerate(walls(U,65.8,U,72.4)): [plate(P,q,i/3+.006,(i+1)/3-.006,j/2+.012,(j+1)/2-.012,-.2,.35+rnd.uniform(0,.15),'armour',.05) for i in range(3) for j in range(2)]; [embrasure(P,q,size(q)[0]*u,2.6,2.2,1.3,'armour') for u in (.25,.5,.75)]
    band(P,U,-.5,1.6,72,73.1,'lime2',.08); A,B_=O(16.6),O(18.8); prism(P,A,73,B_,79,'glass',0)
    for i in range(8):
        j=(i+1)%8; bar(P,(*A[i],73),(*B_[i],79),.36,'armour'); [bar(P,(*(V(A[i]).lerp(V(A[j]),u)),73),(*(V(B_[i]).lerp(V(B_[j]),u)),79),.15,'dsteel') for u in (1/6,2/6,3/6,4/6,5/6)]; m=[V((*p,0)) for p in (A[i],A[j],B_[i],B_[j])]; bar(P,m[0].lerp(m[2],.35)+V((0,0,75.1)),m[1].lerp(m[3],.35)+V((0,0,75.1)),.12,'dsteel')
    E=O(21); prism(P,O(19.2),78.9,E,79.8,'lime2',.1); prism(P,E,79.8,E,80.7,'armour',.08); band(P,E,-.3,.25,80.6,81.7,'team',.06); prism(P,O(20.6),80.6,O(20.6),81,'roof',0); xrail(P,O(20.3),81,2.2,'dsteel'); z=81
    cyl(P,cx+2,cy+2,z,4,1.2,'conc',seg=36); radar(P,cx+2,cy+2,z+1.1,.3,18,9); cyl(P,cx-10,cy-11.5,z,2.6,1.2,'conc',seg=28); radome(P,(cx-10,cy-11.5,z+4.8),4.2); lattice(P,cx+10,cy+9,z,17,1.8,.8,7,'rust',.17); [beam(P,(cx+10-w,cy+9,z+h),(cx+10+w,cy+9,z+h),.1,'dsteel',6) for w,h in ((2.6,16.6),(2.2,15),(2.6,13))]; clutter(P,[(cx+2,cy+14),(cx-3,cy+14.5),(cx+14,cy),(cx-14,cy+5),(cx+11,cy-10)],z,9); [whip(P,cx+x,cy+y,z,h) for x,y,h in ((17,4,17),(-17,-5,13),(15,-9,11),(-16,8,9))]
    # drain pipes and a ladder on the outside
    for i in (1,2,3,4,5,6,7,0): u=(V(O(42.6)[i])-V((cx,cy))).normalized(); p,q=V(O(29.9)[i])+u*.5,V(O(21.9)[i])+u*.4; path(P,[(*p,32.5),(*p,44)],.24,'rust'); path(P,[(*q,51),(*q,59.5)],.2,'rust')
    ladder(P,cx+6,cy+17.4,66,72,1)
    # gate: two towers of rough stone, an armoured door, low roof
    y0,y1=-64,-22; r=rect(cx-18.6,cx+18.6,y0+3.4,y1); prism(P,r,G,r,13.4,'mortar',0); Q=walls(r,G,r,13.4); [rubble(P,Q[k],seed=60+k) for k in (1,3)]; band(P,r,0,1.0,13.2,14.2,'lime2',.08); storey(P,r,14.2,21.6,4.4,2.5,1.6,1.5,skip=(0,2))
    for k in (1,-1):
        X=cx+k*15; a_,b_=rect(X-5.8,X+5.8,y0-4,y0+8),rect(X-5.8,X+5.8,y0-4,y0+8,1.5); prism(P,a_,G,b_,19,'mortar',0); Q=walls(a_,G,b_,19); [rubble(P,q,seed=70+i+4*k,h=2.2,L=(2,4.6)) for i,q in enumerate(Q) if i!=2]; band(P,a_,0,1.1,G,G+1.6,'lime2',.15); band(P,b_,-1,1.0,18.8,19.8,'lime2',.08); u=grow(b_,-.6); storey(P,u,19.7,26,3.2,2.0,1.3,1.1); [cyl(P,*p,19.7,.45,6.4,'red',seg=10) for p in grow(b_,.5)]; brackets(P,u,26.2,2.6,gap=2.4,h=1.2,mat='wood'); tiled(P,grow(b_,3.0),26.8,rect(X-.05,X+.05,y0+1,y0+3),32,soffit='wood',up=.9); cloth(P,(a_[0],a_[1]),5.8,5.5,17.4,4.6,1.2); walllamp(P,X,y0-3.4,18)
    bx(P,cx-9.6,cx+9.6,y0-.4,y0+5,15.2,22.4,'lime',.1); bx(P,cx-9.8,cx+9.8,y0-.9,y0+5,14.6,15.5,'wood',.06); bx(P,cx-8,cx+8,y0-.9,y0-.3,16.9,21.1,'board',.06); [bx(P,cx-8.2,cx+8.2,y0-1.05,y0-.3,q,q+.25,'gold',0) for q in (16.7,21)]; text('指挥中心',(cx,y0-.95,19),2.9,'gold',(math.pi/2,0,0)); bx(P,cx-9.4,cx+9.4,y0+2.6,y0+3.6,G,15,'mortar',0); gate(P,cx-8.2,cx+8.2,y0+2.6,G+.1,13.4,'green'); bx(P,cx-8.6,cx+8.6,y0+1.6,y0+2.8,13.3,14.8,'rust',.08); [bx(P,cx+k*8.8-.6,cx+k*8.8+.6,y0+.4,y0+2.8,G,14.8,'armour',.08) for k in (1,-1)]; [walllamp(P,cx+k*5,y0-.5,15.9) for k in (1,-1)]
    tiled(P,rect(cx-22,cx+22,y0+1,-23.5),22.8,rect(cx-11,cx+11,y0+12,-34),28.2,soffit='wood',up=1.0); r=rect(cx-11.6,cx+11.6,y0+11.4,-33.4); prism(P,r,26,r,28.9,'lime2',.06); prism(P,grow(r,-.6),28.8,grow(r,-.6),29.1,'roof',0); band(P,r,-.6,.1,28.8,29.9,'lime2',.06); xrail(P,grow(r,-.3),29.8,2.0); q=rect(cx-7.6,cx+7.6,-49,-37); storey(P,q,29.1,36,3.4,2.2,1.5,1.0,'armour'); E=grow(q,1.5); prism(P,E,36,E,36.9,'lime2',.08); band(P,E,-.1,.25,36.2,37.3,'team',.05); prism(P,grow(E,-.5),36.8,grow(E,-.5),37.1,'roof',0); xrail(P,grow(E,-.3),37,2.0,'dsteel'); clutter(P,[(cx-5,-40),(cx+1,-40),(cx+5.5,-46)],37.1,12); flood(P,cx-5,-47.5,37.1,4,(-.4,-1),2); whip(P,cx+6,-39.5,37.1,13); [camera(P,cx+k*7,-50.6,35.6,(k*.5,-1)) for k in (1,-1)]; mandoor(P,cx,-37.1,28.2,1); clutter(P,[(cx-9.4,-36),(cx+9.4,-36),(cx+9.4,-51)],29.1,7)
    [bx(P,cx-9.3-1.3*i,cx+9.3+1.3*i,y0-3-1.5*i,y0+1,G,G+.33*(3-i),'lime2',.06) for i in (0,1,2)]; bags(P,[(cx-19,-76,G),(cx-12,-76,G),(cx-10,-72,G)],4); bags(P,[(cx+10,-72,G),(cx+12,-76,G),(cx+19,-76,G)],4)
    # signals house with the big dish
    a0,a1,b0,b1=-81,-56,-60,-32; h=16; r=rect(a0,a1,b0,b1); prism(P,grow(r,-.2),G,grow(r,-.2),h,'mortar',0); [rubble(P,(q[0],q[1],(*q[1][:2],6.6),(*q[0][:2],6.6)),seed=100+i) for i,q in enumerate(walls(r,G,r,h))]; band(P,r,0,1.0,6.4,7.2,'lime2',.08); storey(P,r,7.1,h,4.6,2.4,1.8,1.6); band(P,r,-1,1.5,h-.2,h+.7,'lime2',.08); band(P,r,-.8,.8,h+.7,h+2.3,'lime',.08); band(P,r,0,1.05,h+1.0,h+1.9,'team',.04); prism(P,grow(r,-.6),h-.1,grow(r,-.6),h+.4,'roof',0); xrail(P,grow(r,0),h+2.2,2.0,'dsteel'); t=h+.4; mandoor(P,-69,b0-.8,G)
    bx(P,-73,-64,-46.5,-37.5,t,t+2.2,'conc',.15); lattice(P,-68.5,-42,t+2.1,5.4,2.6,1.8,2,'armour',.3); bx(P,-71,-66,-44,-40,t+7.4,t+11.4,'armour',.15); dish(P,(-68.5,-45.2,t+13.2),11,(-.12,-.76,.62)); clutter(P,[(-78,-36),(-78,-42),(-59,-36),(-59,-42),(-78,-56),(-60,-56)],t,21); whip(P,-58,-50,t,22); whip(P,-79,-49,t,16); path(P,[(-78,-52,t+.5),(-74,-52,t+.5),(-74,-44,t+.5)],.22,'rust')
    # garage
    x0,x1,y0,y1=g-23,g+23,-8,62; garage(P,x0+1.2,x1-1.2,y0,y1,25,g-14.5,g+14.5,18.8,'lime'); r=rect(x0+1,x1-1,y0+.6,y1)
    for s in (sides(r)[1],sides(r)[2],sides(r)[3]): L=length(s); rubble(P,((*s[0],G),(*s[1],G),(*s[1],10),(*s[0],10)),seed=int(L)+int(s[0][0])); on(P,s,-.2,L+.2,-.4,1.1,10,10.9,'lime2',.06); a_,d,o,L=wallpts(s); n=round(L/6.4); w=L/n; [window(P,tuple(a_+d*(w*i+1.5)),tuple(a_+d*(w*(i+1)-1.5)),13,19.4,o,'wood',bars=1) for i in range(n)]; [on(P,s,w*i-.45 if i else .1,w*i+.45 if i<n else L-.1,-.2,1.2,10.9,24.4,'wood',.05) for i in range(n+1)]; on(P,s,0,L,-.2,.9,20.6,21.4,'wood',.05)
    for k in (1,-1):
        u0,u1=sorted((g+k*14.6,g+k*23.4)); A,B_=rect(u0,u1,y0-4,y0+5),[(u0,y0-2.6),(u1,y0-2.6),(u1,y0+5),(u0,y0+5)]; prism(P,A,G,B_,21,'mortar',0); [rubble(P,q,seed=120+k*5+i,h=2.2,L=(2,4.4)) for i,q in enumerate(walls(A,G,B_,21)) if i!=2]; bx(P,u0-.5,u1+.5,y0-3.9,y0+5,21,22.1,'lime2',.1); walllamp(P,(u0+u1)/2,y0-4.0,18.4); bx(P,u0-.2,u1+.2,y0-5,y0-3.6,G,G+1.6,'lime2',.12)
    bx(P,g-14.5,g+14.5,y0-2.2,y0+1,19.9,24.6,'lime',.1); bx(P,g-14.6,g+14.6,y0-2.7,y0+1,19.4,20.3,'rust',.06); bx(P,g-10,g+10,y0-2.6,y0-2.1,21,23.6,'board',.05); text('第一机械化部队',(g,y0-2.65,22.3),1.9,'gold',(math.pi/2,0,0)); star(P,(g,y0+1.6,10.4),(0,-1,0),(0,0,1),4.2,'mark',.35)
    bx(P,x0+.2,x1-.2,y0-.6,y1+.8,24.6,25.5,'wood',.08); X0,X1,Y0,Y1,ze,zr=x0-3.4,x1+3.4,y0-5,y1+4,25.6,34.6; w=3.4
    [slope(P,a_,b_,a3,b3,ze,zr,up=.9) for a_,b_,a3,b3 in (((X0,Y1),(X0,Y0),(g-w,Y1),(g-w,Y0)),((X1,Y0),(X1,Y1),(g+w,Y0),(g+w,Y1)))]; pf=lambda t,k:V((g+k*(w+(X1-g-w)*(1-t)),0,ze+(zr-ze)*t**1.3+.9*(1-t)**2)); [tube(P,[pf(t/8,k)+V((0,y,0)) for t in range(9)],.5,.75,'tile2') for y in (Y0+.4,Y0+12,Y0+36,Y1-12,Y1-.4) for k in (1,-1)]; [P.loft([[pf(t/8,k)+V((0,y+e,q)) for e,q in ((-.25,-.2),(.25,-.2),(.25,-1.5),(-.25,-1.5))] for t in range(9)],mat='wood',bevel=0) for y in (Y0+.3,Y1-.3) for k in (1,-1)]
    gb=[(x0+1,25),(x1-1,25),(g+w+4,32.3),(g+w,34),(g-w,34),(g-w-4,32.3)]; [P.side(gb,y,y+1,mat='lime',bevel=0) for y in (y0-.6,y1-1)]; [(bar(P,(g-14,y,25.6),(g+14,y,25.6),.35,'wood'),[bar(P,(g+k*q,y,25.6),(g+k*q,y,a_),.28,'wood') for k in (1,-1) for q,a_ in ((4.2,33),(10.5,30))]) for y in (y0-.8,y1+.2)]; [louver(P,g-3,g+3,y0-.6 if k<0 else y1,27,31.4,k) for k in (1,-1)]
    l=rect(g-w,g+w,Y0+1,Y1-1); prism(P,l,33.4,l,35.2,'wood',.06); prism(P,grow(l,-.5),35.1,grow(l,-.5),37.4,'mortar',0); [on(P,s,L_*(i+.12)/n,L_*(i+.88)/n,-.6,-.25,35.3,37.3,'glass',0) for s in sides(l) for L_ in (length(s),) for n in (max(2,round(L_/3.4)),) for i in range(n)]; [on(P,s,L_*i/n-.2,L_*i/n+.2,-.6,0,35.1,37.5,'wood',0) for s in sides(l) for L_ in (length(s),) for n in (max(2,round(L_/3.4)),) for i in range(n+1)]
    [slope(P,a_,b_,a3,b3,37.3,39.9,up=.2) for a_,b_,a3,b3 in (((g-5,Y1),(g-5,Y0),(g-.1,Y1),(g-.1,Y0)),((g+5,Y0),(g+5,Y1),(g+.1,Y0),(g+.1,Y1)))]; bx(P,g-.9,g+.9,Y0-.3,Y1+.3,39.5,40.9,'team',.15); [P.side([(g-4.6,37.3),(g+4.6,37.3),(g,39.6)],y,y+.4,mat='wood',bevel=0) for y in (Y0+.6,Y1-1)]; [cowl(P,g+k*12,y,29.4) for y in (4,26,48) for k in (1,-1)]; [dormer(P,(g+k*19,y),(k,0),27.6,6,8,3.0) for y in (15,37) for k in (1,-1)]
    # passage, lean-to with tanks
    bx(P,19,x0+1,34,48,G,17,'lime',.1); bx(P,18.5,x0+.5,33,49,17,17.9,'lime2',.08); window(P,(23.5,34),(29,34),8,13,(0,-1),'wood',bars=1); clutter(P,[(24,37),(28,44)],17.9,2)
    [(P.lathe((80.3,y,6.2),(0,1,0),[(0,.3),(.5,1.7),(1.2,2.4),(12.8,2.4),(13.5,1.7),(14,.3)],28,mat=m),[hoop(P,(80.3,y+t,6.2),(0,1,0),[(0,2.56),(.4,2.56),(.4,2.3),(0,2.3)],28,'rust') for t in (3,7,11)],[bx(P,77.9,82.7,y+t,y+t+.9,G,5.2,'conc',.1) for t in (2.8,10.6)]) for y,m in ((8,'tan'),(26,'green'))]; path(P,[(80.3,22,6.4),(80.3,26,6.4)],.35,'rust'); path(P,[(80.3,40,6.4),(80.3,44,6.4),(77,44,6.4)],.35,'rust'); ac(P,80,52,G,4.6,6,4,'tan')
    # wall, watch tower, yard
    wallcap(P,[(-82.3,-28),(-82.3,76.3),(82.3,76.3),(82.3,4)],8.5,wall='lime'); watch(P,-73.5,67.5,33,(.5,-1),130); watch(P,75.6,69.6,27,(-.4,1),140,5.4); wires(P,[(-82.3,-28),(-82.3,60)],11.2); wires(P,[(-66,76.3),(69,76.3)],11.2); wires(P,[(82.3,62),(82.3,4)],11.2)
    generator(P,6,70,G); generator(P,24,70,G); [barrel(P,x,y,G,m) for x,y,m in ((16,58,'green'),(19,57.4,'green'),(17.6,60.6,'rust'),(20.6,60.4,'rust'))]; container(P,-76,-10,G,math.pi/2,'sheetd',L=20); crates(P,24,20,G,5); crates(P,25,4,G,8); [barrel(P,x,y,G,m) for x,y,m in ((28,-4,'rust'),(27,-7.4,'green'),(24.6,-5.4,'green'))]
    # forecourt
    [bx(P,g+k*16.5-.3,g+k*16.5+.3,-76,-14,G,G+.09,'marky',0) for k in (1,-1)]; ringmark(P,(g,-62,G+.05),6.6,.6); star(P,(g,-62,G+.05),(0,0,1),(0,1,0),5.2); bx(P,g-14,g+14,-20,-13.2,G-.1,G+.06,'tarmac',0); [P.loft([[(g-14+3*i+.4,-19.8,z_),(g-12.6+3*i+.4,-19.8,z_),(g-10.6+3*i+.4,-13.4,z_),(g-12+3*i+.4,-13.4,z_)] for z_ in (G,G+.12)],mat='marky',bevel=0) for i in range(8)]; [bx(P,x-1.6,x+1.6,y-1.6,y+1.6,G-.1,G+.1,'rust',.05) for x,y in ((4,-20),(30,-40))]; bx(P,2,30,-31,-30,G-.1,G+.08,'dsteel',0); [bx(P,x-.8,x+.8,-77.5,-20.5,G,G+.065,'tyre',0) for x in (g-7,g-4.6,g+4.6,g+7)]
    # security house: rough stone with a small garage, balcony floor, glass watch room on the roof, covered bridge to the main building
    a0,a1,b0,b1=6,33,-66,-38; d0,d1=17.5,30.5; prism(P,rect(a0,a1,b0+1.6,b1),G,rect(a0,a1,b0+1.6,b1),12.4,'mortar',0); [bx(P,u0,u1,b0,b0+1.7,G,12.4,'mortar',0) for u0,u1 in ((a0,d0),(d1,a1))]; bx(P,d0,d1,b0,b0+1.7,10.6,12.4,'mortar',0)
    for i,q in enumerate((((a0,b0,G),(d0,b0,G),(d0,b0,12.4),(a0,b0,12.4)),((d1,b0,G),(a1,b0,G),(a1,b0,12.4),(d1,b0,12.4)),((a1,b0,G),(a1,b1,G),(a1,b1,12.4),(a1,b0,12.4)),((a1,b1,G),(a0,b1,G),(a0,b1,12.4),(a1,b1,12.4)),((a0,b1,G),(a0,b0,G),(a0,b0,12.4),(a0,b1,12.4)))): rubble(P,q,seed=150+i,h=2.1,L=(1.8,4.4),e=.5); i in (2,3,4) and [embrasure(P,q,size(q)[0]*u,6.4,2.8,2.0) for u in (.25,.5,.75)]
    bx(P,d0,d1,b0+1.2,b0+1.7,G,10.6,'door',0); stripes(P,d0,d1,b0+1.19,G+.05,G+.7); [bx(P,x-.4,x+.4,b0-.7,b0+1.6,G,10.8,'armour',.06) for x in (d0,d1)]; bx(P,d0-.8,d1+.8,b0-.9,b0+1,10.4,11.9,'rust',.06); text('02',((d0+d1)/2,b0+1.1,6.6),3.6,'mark',(math.pi/2,0,0)); mandoor(P,10.6,b0-.6,G); text('警卫',(15.2,b0-.85,6.6),1.6,'mark',(math.pi/2,0,0)); [walllamp(P,x,b0-.9,12) for x in (20,28)]
    r=rect(a0,a1,b0,b1); band(P,r,-1,2.6,12.2,13.1,'lime2',.08); gallery(P,grow(r,2.1),13.1,21.6,5); xrail(P,grow(r,2.3),13.1,2.7); storey(P,rect(a0+.6,a1-.6,b0+.6,b1-.6),13,21.8,4.0,2.8,1.8); brackets(P,grow(r,-.6),22,2.6,gap=2.8,h=1.2,mat='wood'); tiled(P,grow(r,3.6),22.6,rect(a0+6.5,a1-6.5,b0+7,b1-7),27.4,soffit='wood',up=1.0)
    u=rect(a0+6.1,a1-6.1,b0+6.6,b1-6.6); prism(P,u,25,u,28.2,'lime2',.06); prism(P,grow(u,-.5),28,grow(u,-.5),28.4,'roof',0); band(P,u,-.5,.1,28.1,29.2,'lime2',.05); xrail(P,grow(u,-.3),29.1,1.9,'dsteel'); X,Y=(a0+a1)/2,(b0+b1)/2-1; A,B_=rect(X-4.4,X+4.4,Y-3.8,Y+3.8),rect(X-5.1,X+5.1,Y-4.5,Y+4.5); prism(P,A,28.3,A,31,'armour',.08); prism(P,A,31,B_,34.6,'glass',0)
    for i in range(4): j=(i+1)%4; bar(P,(*A[i],31),(*B_[i],34.6),.28,'armour'); [bar(P,(*V(A[i]).lerp(V(A[j]),u_),31),(*V(B_[i]).lerp(V(B_[j]),u_),34.6),.13,'dsteel') for u_ in (.25,.5,.75)]
    E=grow(B_,1); prism(P,E,34.5,E,35.5,'armour',.08); band(P,E,-.2,.2,35.3,36.1,'team',.05); prism(P,grow(E,-.2),35.4,grow(E,-.2),35.7,'roof',0); flood(P,X-3,Y-3,35.7,3.4,(-.3,-1),2); whip(P,X+4,Y+2,35.7,15); ac(P,X+1,Y+1.8,35.7,3.6,3,2.4,'tan'); cyl(P,X+3.6,Y-3,35.7,.7,1.2,'redc',seg=14); [camera(P,x,b0-2.6,20.6,(k,-1)) for x,k in ((a0-1.6,-.7),(a1+1.6,.7))]; cloth(P,((a0+.6,b0+.6),(a1-.6,b0+.6)),13,13.8,20.9,3.2,2.9); path(P,[(a1+.5,-44,2),(a1+.5,-44,12)],.2,'rust')
    for X in (16.5,): bx(P,X-2.8,X+2.8,b1-1,-4,13.4,14.3,'wood',.06); xrail(P,[(X+2.6,b1),(X+2.6,-5)],14.2,2.8,closed=False); xrail(P,[(X-2.6,b1),(X-2.6,-9)],14.2,2.8,closed=False); [[bar(P,(X+k*2.6,y,14.2),(X+k*2.6,y,21),.24,'red') for k in (1,-1)] for y in (-36,-30,-24,-18,-12)]; [[bx(P,X+k*2.2-.6,X+k*2.2+.6,y-.6,y+.6,G,13.5,'lime2',.08) for k in (1,-1)] for y in (-28,-15)]; [bar(P,(X-2.2,y,12),(X+2.2,y,12),.3,'wood') for y in (-28,-15)]; [slope(P,*q,20.9,23.1,up=.2) for q in (((X-4,-7),(X-4,-35.4),(X-.05,-7),(X-.05,-35.4)),((X+4,-35.4),(X+4,-7),(X+.05,-35.4),(X+.05,-7)))]; tube(P,[V((X,-35.4,23.1)),V((X,-7,23.1))],.4,.6,'tile2')
    # workshop things, loudspeakers, cables
    [tyres(P,x,y,G,n_) for x,y,n_ in ((34.2,-4.6,4),(34.2,-8.6,3),(28.2,-9.6,2))]; speakers(P,36,-32,G,17); speakers(P,-51.5,-62,G,16); camera(P,-51.5,-62.3,11,(.3,-1)); [barrel(P,x,y,G,m) for x,y,m in ((35,-60,'rust'),(35,-57,'green'),(3.4,-41,'green'),(3.2,-44.2,'rust'))]; box_(P,35.2,-52,G,2.4,4.4,2.6,'green'); box_(P,35.2,-46.4,G,2.4,4,3.4,'tan'); box_(P,2.8,-49,G,2.4,4.6,2.4,'green',.1)
    for q in (0,1.4,2.8): cable(P,(-73.5+q,61,31),(cx-33,cy+18+q,41),2.5); cable(P,(-58,-50+q,30),(cx-14,-44+q,36),1.6); cable(P,(33+q*.4,-40,27),(38,-9,24+q*.3),2)
    [bx(P,x-.45,x+.45,-76.2,-75.3,G,G+3.2,'yel' if i%2 else 'dsteel',.08) for i,x in enumerate((34.6,73.4,76.4,79.4))]; path(P,[(-56,-74,G+.3),(-46,-74,G+.3)],.2,'rust')
    screen(P,-68.5,-71,20); flagpole(P,79.5,-12,G,44); [flood(P,x,y,G,25,a_,3) for x,y,a_ in ((37,-22,(.4,-1)),(80.5,-46,(-1,-.3)),(-51,-71,(.5,1)))]; bags(P,[(-1,-76,G),(6,-76,G),(8,-72,G)],4)
    return P,[('type99',(g,-46,G),-1.57)],dict(hero=((-1,-1,30),(126,-288,172),48),game=((0,2,26),(0,-292,262),51),back=((0,2,26),(-148,278,186),49),left=((0,0,28),(-250,-190,150),49))
def worn(mats,S):
    """darker and more used: stains, soot under edges and in corners, lower sun, less light from the sky"""
    for n,m in [*mats.items(),('ground',bpy.data.materials['ground'])]:
        if n in ('lamp','mesh','glass','flag','solar'): continue
        N=m.node_tree.nodes; K=m.node_tree.links; B=next(x for x in N if x.type=='BSDF_PRINCIPLED'); c=B.inputs['Base Color'].links[0].from_socket; g=N.new('ShaderNodeNewGeometry')
        def ramp(v,a,b,lo,hi): q=N.new('ShaderNodeMapRange'); K.new(v,q.inputs[0]); [setattr(q.inputs[i+1],'default_value',x) for i,x in enumerate((a,b,lo,hi))]; return q.outputs[0]
        def noise(s,d,off): q=N.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=s; q.inputs['Detail'].default_value=d; q.inputs['Roughness'].default_value=.66; v=N.new('ShaderNodeVectorMath'); v.operation='ADD'; v.inputs[1].default_value=(off,off*2,off*.5); K.new(g.outputs['Position'],v.inputs[0]); K.new(v.outputs[0],q.inputs['Vector']); return q.outputs[0]
        L=[ramp(noise(.09,9,40),.40,.62,.70,1.06),ramp(noise(.8,7,90),.36,.66,.74,1.10)]
        if n!='ground': a=N.new('ShaderNodeAmbientOcclusion'); a.samples=4; a.inputs['Distance'].default_value=9; L.append(ramp(a.outputs['AO'],.10,.80,.56,1.05))
        else: L.append(ramp(noise(.02,6,10),.35,.65,.72,.95))
        for f in L: v=N.new('ShaderNodeVectorMath'); v.operation='SCALE'; K.new(c,v.inputs[0]); K.new(f,v.inputs['Scale']); c=v.outputs[0]
        K.new(c,B.inputs['Base Color'])
    u=bpy.data.objects['sun']; u.data.energy=4.5; u.data.color=(1,.87,.68); u.rotation_euler=V((.70,.50,-.56)).to_track_quat('-Z','Y').to_euler(); S.world.node_tree.nodes['Background'].inputs[1].default_value=.105; S.view_settings.exposure=.84
def camo(m):
    """square army pattern, as on the game's Chinese vehicles"""
    N=m.node_tree.nodes; K=m.node_tree.links; r=next(x for x in N if x.type=='VALTORGB'); t=next(x for x in N if x.type=='TEX_NOISE'); g=next(x for x in N if x.type=='NEW_GEOMETRY'); q=N.new('ShaderNodeVectorMath'); q.operation='SNAP'; q.inputs[1].default_value=(.8,.8,.8); K.new(g.outputs['Position'],q.inputs[0]); K.new(q.outputs[0],t.inputs['Vector']); t.inputs['Scale'].default_value=.2; t.inputs['Detail'].default_value=2.5; c=r.color_ramp; c.interpolation='CONSTANT'; e=c.elements; e[0].position,e[0].color=0,(.020,.024,.012,1); e[1].position,e[1].color=.46,(.055,.060,.026,1); x=e.new(.56); x.color=(.125,.115,.055,1)
def b():
    """B: a stronghold after the old city gates: battlements, arrow-slit keep in concrete, white radar ball, arched gate"""
    P=P_(); G=1.0; apron(P,[(-75.5,75.5,-72,72)]); x0,x1,y0,y1=C-49.5,C+49.5,-28,62
    lo,hi=rect(x0,x1,y0,y1),rect(x0,x1,y0,y1,4.2); z1=21; prism(P,lo,G,hi,z1,'conc2',0); W=walls(lo,G,hi,z1); [stones(P,q,3.35,8,seed=k) for k,q in enumerate(W)]; band(P,lo,0,1.3,G,G+2.4,'stone2',.3); band(P,hi,-1,1.3,z1-1.4,z1+.3,'lime2',.2); prism(P,grow(hi,-1),z1-.2,grow(hi,-1),z1+.4,'roof',0); merlons(P,grow(hi,.8),z1+.3); Z=z1+.4
    for k in (1,3): w,h=size(W[k]); [embrasure(P,W[k],s,9.2,5.4,3.2) for s in (26,41,56,71)]
    w,h=size(W[2]); [embrasure(P,W[2],s,9.2,5.4,3.2) for s in (26,40,w-40,w-26)]; w,h=size(W[0]); [embrasure(P,W[0],s,9.2,4.6,3.2) for s in (26.5,w-26.5)]
    # corner towers
    for X in (x0+10.5,x1-10.5):
        for Y in (y0+10.5,y1-10.5):
            a_,b_=rect(X-12,X+12,Y-12,Y+12),rect(X-12,X+12,Y-12,Y+12,2.8); prism(P,a_,G,b_,30,'conc',.3); Q=walls(a_,G,b_,30); [stones(P,tuple(onq(q,u,v) for u,v in ((0,0),(1,0),(1,.36),(0,.36))),3.35,7,seed=50+i) for i,q in enumerate(Q)]; band(P,[tuple(V(p)*.64+V(r)*.36) for p,r in zip(a_,b_)],-.3,1.0,11,12.1,'lime2',.1)
            [embrasure(P,q,size(q)[0]/2+t,19.5,2.6,3.4) for q in Q for t in (-4.2,4.2)]; band(P,b_,-.5,1.1,28.4,30.2,'team',.15); brackets(P,grow(b_,-.1),32.2,1.9,gap=4.6,h=1.9); prism(P,grow(b_,1.9),32.1,grow(b_,1.9),33,'lime2',.15); prism(P,b_,30,b_,32.2,'conc',0); band(P,grow(b_,1.5),-1,0,33,35,'lime',.12); q=rect(X-6.2,X+6.2,Y-6.2,Y+6.2); prism(P,grow(b_,.6),32.9,grow(b_,.6),33.2,'roof',0); prism(P,q,33,q,40.4,'lime',.1)
            for s in sides(q): a2,b2=V(s[0]),V(s[1]); d=(b2-a2).normalized(); window(P,tuple(a2+d*3),tuple(a2+d*9.4),35.4,39.2,tuple(V((d.y,-d.x))),bars=1); [on(P,s,t-.6,t+.6,-.3,.7,33,40.2,'red') for t in (.7,11.7)]
            R=rect(X-10.4,X+10.4,Y-10.4,Y+10.4); tiled(P,R,42.4,rect(X-4,X+4,Y-.05,Y+.05),49,('slate','slate2','slate3'),up=1.3); tube(P,[V((X-4.4,Y,49)),V((X,Y,48.8)),V((X+4.4,Y,49))],.9,1.4,'slate2')
            if Y<0: flood(P,X,Y-8.6,33.2,2.4,(0,-1),2)
    # keep with rows of small windows
    k0,k1,l0,l1=C-32,C+32,2,48; lo,hi=rect(k0,k1,l0,l1),rect(k0,k1,l0,l1,4.5); z2=47; prism(P,lo,Z,hi,z2,'conc',.3); W=walls(lo,Z,hi,z2); band(P,lo,-.3,.9,Z,Z+2,'stone2',.2)
    for k,q in enumerate(W):
        w,h=size(q); n=9 if k%2==0 else 6
        for j in range(3): [embrasure(P,q,w*(.5+(i-(n-1)/2)*(.098 if n==9 else .136)),4.6+j*6.4,2.9,2.9) for i in range(n) if not (k==0 and j==0 and i in (3,4,5)) and not (k==2 and j==0 and i==4)]
    band(P,grow(hi,.35),-1,1.0,z2-2.3,z2-.1,'team',.15); brackets(P,hi,z2+2.3,3.0,gap=5,h=2.4); prism(P,hi,z2-.1,hi,z2+2.4,'conc',0); E=grow(hi,3.2); prism(P,E,z2+2.2,E,z2+3.3,'lime2',.2); band(P,grow(hi,2.7),-1.3,0,z2+3.2,z2+5.8,'lime',.12); band(P,grow(hi,2.7),-1.6,.3,z2+5.8,z2+6.4,'lime2',.1); z=z2+3.3; prism(P,grow(hi,1.2),z-.1,grow(hi,1.2),z+.2,'roof',0)
    bx(P,C-7,C+7,l0-3.5,l0+4,Z,Z+10.4,'lime',.25); bx(P,C-7.8,C+7.8,l0-4.3,l0+3,Z+10.4,Z+11.6,'lime2',.2); gate(P,C-3.6,C+3.6,l0-3.5,Z+.1,Z+8); mandoor(P,C,l1-.2,Z,1)
    cyl(P,C,24,z,9.5,3.4,'conc',seg=48); cyl(P,C,24,z+3.2,11,.8,'steel',seg=48); radome(P,(C,24,z+9.6),13); rail(P,[(C+10.8*math.cos(t),24+10.8*math.sin(t),z+4) for t in (2*math.pi*i/16 for i in range(17))],2.8)
    [ac(P,C+k*20,y,z,7,6,4.4,m) for k,y,m in ((-1,14,'tan'),(1,14,'white'),(-1,33,'white'),(1,33,'tan'))]; [whip(P,C+k*23,24,z,24) for k in (1,-1)]
    for x in (C-38.5,C+38.5): ac(P,x,30,Z,5,8,4.4,'tan'); ac(P,x,14,Z,5,8,4.4,'white'); path(P,[(x,35,Z+1),(x,42,Z+1)],.4)
    # arched gate house
    a_,b_,f=C-18,C+18,-48; r,sp=8.2,8; A=arc(C,sp,r,0,math.pi,24); P.side([(a_,G),(C-r,G)]+A[::-1]+[(C+r,G),(b_,G),(b_,25),(a_,25)],f,-20,mat='conc2',bevel=0); hole=lambda h0,h1:(18-math.sqrt(max((r+2)**2-max(h0+G-sp,0)**2,0)),18+math.sqrt(max((r+2)**2-max(h0+G-sp,0)**2,0))) if h0+G-sp<r+2 else None
    stones(P,((a_,f,G),(b_,f,G),(b_,f,25),(a_,f,25)),3.4,7,hole,77); [stones(P,q,3.4,7,seed=80) for q in (((b_,f,G),(b_,y0+2,G),(b_,y0+2,25),(b_,f,25)),((a_,y0+2,G),(a_,f,G),(a_,f,25),(a_,y0+2,25)))]
    N=11; [P.side([(C+q*math.cos(t),sp+q*math.sin(t)) for q,t in ((r-.1,t0),(r+2.3,t0),(r+2.3,t1),(r-.1,t1))],f-1.1,f+4,mat='lime',bevel=.12) for t0,t1 in ((math.pi*i/N+.008,math.pi*(i+1)/N-.008) for i in range(N))]; [bx(P,C+k*(r+1.1)-1.25,C+k*(r+1.1)+1.25,f-1.1,f+4,G,sp-.1,'lime',.15) for k in (1,-1)]
    P.side([(C-r,G)]+A[::-1]+[(C+r,G)],f+4.2,f+4.8,mat='red',bevel=0); gate(P,C-7.3,C+7.3,f+4.2,G+.1,sp+2.6); bx(P,C-r,C+r,f+3,f+4.4,sp+2.6,sp+3.7,'gold',.1)
    band(P,rect(a_,b_,f,-20),-.5,1.0,18.9,20.6,'team',.1); bx(P,C-10.5,C+10.5,f-1.3,f+.5,21.2,25.4,'red',.15); text('指挥中心',(C,f-1.35,23.3),3.3,'gold',(math.pi/2,0,0)); [bx(P,C-10.9,C+10.9,f-1.6,f+.5,q,q+.5,'gold',.08) for q in (20.9,25.2)]
    q=rect(a_,b_,f,-22); bx(P,C-6,C+2,-34,-28,26.6,31.5,'lime',.15); bx(P,C-6.5,C+2.5,-34.5,-27.5,31.5,32.1,'steel'); mandoor(P,C-2,-34,26.7-3.8) if False else None; ac(P,C+9,-32,26.7,7,5,4.2,'tan'); ac(P,C-12,-32,26.7,5,5,4.2,'white'); band(P,q,-1,1.3,25.3,26.6,'lime2',.2); prism(P,q,24.8,q,26.7,'roof',0); merlons(P,grow(q,.8),26.6,4.0,1.9,4.0,1.4); [flood(P,C+k*13.5,f+4,26.7,5.4,(0,-1)) for k in (1,-1)]
    # garage in the same wall, a dish on its roof
    g0,g1,h0,h1,gh=GX-20.5,GX+20.5,-2,58,23; garage(P,g0+.6,g1-.6,h0,h1,gh,GX-14.5,GX+14.5,18.6,'conc2')
    for q,hl,sd in ((((g0,h0,G),(g1,h0,G),(g1,h0,gh),(g0,h0,gh)),lambda a_,b_:(6.0,35.0) if a_+G<18.6 else None,1),(((g1,h0,G),(g1,h1,G),(g1-1.5,h1-1,gh),(g1-1.5,h0+1,gh)),None,2),(((g1,h1,G),(g0,h1,G),(g0+1.5,h1-1,gh),(g1-1.5,h1-1,gh)),None,3),(((g0,h1,G),(g0,h0,G),(g0+1.5,h0+1,gh),(g0+1.5,h1-1,gh)),None,4)): stones(P,q,3.15,7,hl,90+sd,e=.45); sd>1 and [embrasure(P,q,s,11,4.6,3) for s in ((12,24,36,48) if sd!=3 else (10,31))]
    [bx(P,GX+k*16.4-1.9,GX+k*16.4+1.9,h0-1.5,h0+2,G,19,'lime',.25) for k in (1,-1)]; bx(P,GX-18.6,GX+18.6,h0-1.5,h0+2,18.7,21.2,'lime',.25); bx(P,GX-14.5,GX+14.5,h0-1.56,h0-1.4,18.9,20.9,'team',0); q=rect(g0+1,g1-1,h0+.4,h1-1); band(P,q,-1,1.3,gh-.4,gh+.9,'lime2',.2); prism(P,q,gh-.3,q,gh+1,'roof',0); merlons(P,grow(q,.8),gh+.9,4.2,2.0,3.8); t=gh+1
    bx(P,GX-5,GX+5,24,34,t,t+2.2,'conc',.25); cyl(P,GX,29.5,t+2,1.6,6.4,'steel',seg=24); bx(P,GX-2.2,GX+2.2,27.4,31,t+7.4,t+11,'white',.3); dish(P,(GX,26.8,t+12),10.5,(.12,-.78,.60)); ac(P,GX-11,48,t,8,6,4.6,'tan',2); ac(P,GX+11,48,t,6,6,4.6,'white'); bx(P,GX-13,GX-7,8,14,t,t+.9,'steel'); bx(P,GX+7,GX+13,8,14,t,t+.9,'steel')
    lane(P,y1=-6); [twall(P,x,-64,h=11) for x in (-71,-65,-59)]; bags(P,[(-2,-66,G),(8,-66,G),(12,-60,G)],4); flagpole(P,72,-12,G,44); generator(P,-62,-44,G); crates(P,17,-37,G,3); [flood(P,x,y,G,26,a_,3) for x,y,a_ in ((-73,-54,(1,-.3)),(72,-30,(-1,-.5)))]; wallcap(P,[(-74,70.5),(74,70.5)],8,mats=('stone','stone3'),wall='stone'); ac(P,GX-24,40,G,5,8,5,'tan')
    return P,[('type99',(GX,-31,G),-1.57)],dict(hero=((-1,-1,16),(112,-262,150),52),game=((0,-3,13),(0,-262,236),55),back=((0,2,15),(-130,250,165),52))
def c():
    """C: a present-day ministry of defence: light stone, tall pillars and glass, one wide low roof in the middle"""
    P=P_(); G=1.0; apron(P,[(-75.5,75.5,-72,72)],mat='slab'); F=5
    def facade(r,z0,z1,step=7.2,floors=3,skip=(),glass='glass'):
        """pillars of stone with windows between them"""
        prism(P,r,z0,r,z1,'dsteel',0); fh=(z1-z0)/floors
        for k,s in enumerate(sides(r)):
            if k in skip: continue
            L=length(s); n=max(2,round(L/step)); w=L/n
            for i in range(n):
                on(P,s,w*i+1,w*(i+1)-1,0,.35,z0,z1,glass,0); on(P,s,w*(i+.5)-.14,w*(i+.5)+.14,.2,.7,z0,z1,'steel',0)
                for j in range(floors+1): q=z0+fh*j; on(P,s,w*i+.9,w*(i+1)-.9,0,.95,max(z0,q-1.1),min(z1,q+1.1),'lime2',.06)
            [on(P,s,w*i-1.15 if i else -1.6,w*i+1.15 if i<n else L+1.6,-.4,1.75,z0,z1,'lime',.12) for i in range(n+1)]
    m=rect(C-50,C+50,2,60); prism(P,rect(C-51.4,C+51.4,-1,62.4),G,rect(C-51.4,C+51.4,-1,62.4),F,'stone2',.2); [stones(P,q,2.0,6,seed=k,e=.25) for k,q in enumerate(walls(rect(C-51.4,C+51.4,-1,62.4),G,rect(C-51.4,C+51.4,-1,62.4),F))]; band(P,rect(C-51.4,C+51.4,-1,62.4),-.5,.9,F-.2,F+.8,'lime',.12)
    facade(m,F+.8,28); band(P,m,-1,2.4,28,29.4,'lime',.15); band(P,m,-1,1.9,29.4,31.4,'team',.1); band(P,m,-1,3.2,31.4,32.8,'lime',.15); prism(P,grow(m,-1),28,grow(m,-1),31.2,'roof',0); parapet(P,C-51.5,C+51.5,.5,61.5,32.4,2.0,1.5,'lime','team'); prism(P,grow(m,-.3),31,grow(m,-.3),32.6,'roof',0); Z=32.6
    # raised middle with the roof
    k=rect(C-27,C+27,-5,55); prism(P,rect(C-28.4,C+28.4,-7,0),G,rect(C-28.4,C+28.4,-7,0),F+.8,'stone2',.1); facade(k,F+.8,35,7.7,3); K=grow(k,.6); prism(P,K,35,K,45,'lime',.15); band(P,K,-.4,1.3,34.6,36.2,'lime2',.15); band(P,K,-.3,.8,43,44.6,'red',.1)
    for s in sides(K):
        L=length(s); n=round(L/7.7)
        for i in range(n):
            if s is not None and abs(s[0][1]-s[1][1])<.1 and s[0][1]<0 and abs(L*(i+.5)/n-L/2)<8: continue
            on(P,s,L*(i+.5)/n-1.9,L*(i+.5)/n+1.9,0,.3,37.6,41.6,'glass',0); [on(P,s,L*(i+.5)/n+a_,L*(i+.5)/n+a_+.35,0,.7,37.3,41.9,'lime2',.04) for a_ in (-2.2,-.17,1.85)]; [on(P,s,L*(i+.5)/n-2.2,L*(i+.5)/n+2.2,0,.7,q,q+.4,'lime2',.04) for q in (37.2,41.6)]
    emblem(P,(C,-5.9,39.9),(0,-1,0),5.0); emblem(P,(C,55.9,39.9),(0,1,0),5.0) if False else None; brackets(P,K,46.4,4.4,gap=4.4,h=1.9); tiled(P,grow(K,5.5),47.6,rect(C-15,C+15,11,39),56,('jade','jade2','jade3'),up=1.5,soffit='lime2',step=2.1)
    t=rect(C-15.4,C+15.4,10.6,39.4); prism(P,t,52,t,57,'lime2',.1); prism(P,grow(t,-1),56.9,grow(t,-1),57.2,'roof',0); band(P,t,-1,.5,55.4,58.8,'team',.12); z=57.2; lattice(P,C,30,z,22,2.6,1.1,5,'steel',.26); [beam(P,(C-w,30,z+h),(C+w,30,z+h),.14,'dsteel',6) for w,h in ((3.2,21),(2.6,18))]; whip(P,C,30,z+22,10); [ac(P,C+a_*10,32,z,6,7,4.4,'white') for a_ in (1,-1)]; [whip(P,C+a_*12,16,z,17) for a_ in (1,-1)]; cyl(P,C,18,z,3.4,2,'conc',seg=32); radome(P,(C,18,z+5.4),5)
    # columns, steps, doors
    pf,ph=-20,27; bx(P,C-25,C+25,pf-2,0,G,F+.8,'stone2',.1)
    for i in range(6): x=C-20+8*i; bx(P,x-1.5,x+1.5,pf-1.5,pf+1.5,F+.8,ph,'lime',.3); bx(P,x-2,x+2,pf-2,pf+2,F+.8,F+2.4,'lime2',.2); bx(P,x-2,x+2,pf-2,pf+2,ph-1.4,ph,'lime2',.2)
    bx(P,C-24.5,C+24.5,pf-3,-4,ph,ph+4.6,'lime',.25); bx(P,C-25.3,C+25.3,pf-3.8,-4,ph+4.6,ph+6,'lime2',.2); bx(P,C-23.6,C+23.6,pf-3.2,pf-2.8,ph+.5,ph+4.1,'red',.05); bx(P,C-24,C+24,pf-2.4,-5,ph+6,ph+6.3,'roof',0); text('国防指挥中心',(C,pf-3.25,ph+2.3),3.0,'gold',(math.pi/2,0,0)); parapet(P,C-25,C+25,pf-3.5,-4,ph+6,1.5,1.0,'lime','lime2')
    for x in (C-12,C,C+12): bx(P,x-4.2,x+4.2,-7.6,-6.4,F+.8,20,'lime',.15); gate(P,x-3.1,x+3.1,-7.6,F+.9,17); bx(P,x-3.1,x+3.1,-7.8,-7.5,17.3,19.2,'gold',.05)
    n=8; [bx(P,C-22-.0*i,C+22,pf-2-1.5*(n-i),pf,G,G+(F+.8-G)*(i+.5)/n,'lime' if i%2 else 'lime2',.08) for i in range(n)]; [(bx(P,C+a_*23.6-1.6,C+a_*23.6+1.6,pf-14.6,pf-1,G,F+1.2,'stone',.2),bx(P,C+a_*23.6-2,C+a_*23.6+2,pf-15,pf-1,F+1.2,F+1.9,'lime',.12),bx(P,C+a_*23.6-1.3,C+a_*23.6+1.3,pf-13.8,pf-11.2,F+1.9,F+5,'lime2',.3)) for a_ in (1,-1)]
    for s in (1,-1):                                          # the two wings: a dish each, hanging cloth, machines
        x=C+s*42; bx(P,x-3.4,x+3.4,15,22,Z,Z+1.8,'conc',.2); cyl(P,x,19,Z+1.6,1.2,4.6,'steel',seg=20); dish(P,(x,17.4,Z+8.0),7.0,(s*.12,-.74,.64)); ac(P,x,50,Z,8,7,4.6,'white',2); ac(P,x,40,Z,7,7,4.6,'tan'); duct(P,[(x,36,Z+1.6),(x,29,Z+1.6)],1.2); bx(P,x-4,x+4,5,8,Z,Z+.9,'steel'); S_=((C-50,2),(C+50,2)); banner(P,S_,50+s*39.2,8.4,27,4.8,2.0,'redc','保家卫国' if s<0 else '忠诚使命')
    [window(P,(C+a_,62.4),(C+a_-4,62.4),2.2,4.4,(0,1),bars=1,sill=False) for a_ in (-30,-16,20,34)]; mandoor(P,C+2,62.2,G,1)
    # garage
    g0,g1,h0,h1,gh=GX-20,GX+20,0,58,24; garage(P,g0+1,g1-1,h0,h1,gh,GX-14.5,GX+14.5,18.6,'lime2'); r=rect(g0+1,g1-1,h0,h1)
    for k_ in (1,2,3):
        s=sides(r)[k_]; L=length(s); n=round(L/9.6); w=L/n
        for i in range(n+1): on(P,s,w*i-1.2 if i else -.9,w*i+1.2 if i<n else L+.9,-.3,1.6,G,gh,'lime',.12)
        for i in range(n): a_,b_=V(s[0]),V(s[1]); d=(b_-a_)/L; window(P,tuple(a_+d*(w*i+1.9)),tuple(a_+d*(w*(i+1)-1.9)),11.5,19.5,tuple(V((d.y,-d.x))),bars=2)
        on(P,s,0,L,0,1.1,G,4.6,'stone2',.15)
    [bx(P,GX+a_*17-2.4,GX+a_*17+2.4,h0-1.8,h0+1,G,gh,'lime',.2) for a_ in (1,-1)]; bx(P,GX-19.3,GX+19.3,h0-1.7,h0+1.1,19.4,gh-.05,'lime',.2); bx(P,GX-12,GX+12,h0-2,h0-1.5,20.2,23,'red',.05); text('八一',(GX,h0-2.05,21.6),2.5,'gold',(math.pi/2,0,0))
    band(P,r,-1,2.2,gh,gh+1.2,'lime',.15); band(P,r,-1,1.7,gh+1.2,gh+2.9,'team',.1); band(P,r,-1,2.8,gh+2.9,gh+4,'lime',.15); prism(P,grow(r,-.8),gh-.2,grow(r,-.8),gh+2.6,'roof',0); t=gh+2.6; [(P.loft([[(GX-13+q,y-3.4,t+1.0+h),(GX-13+q,y+3.4,t+4.2+h),(GX-13+q,y+3.4,t+4.5+h),(GX-13+q,y-3.4,t+1.3+h)] for q,h in ((0,0),(26,0))],mat='solar',bevel=0),[bar(P,(GX-13+26*i/4,y-3.5,t+1.15),(GX-13+26*i/4,y+3.5,t+4.4),.24,'white') for i in range(5)],[bar(P,(GX-13,y+e*3.45,t+2.75+e*1.62),(GX+13,y+e*3.45,t+2.75+e*1.62),.2,'white') for e in (1,-1)],[bar(P,(GX-12+12*i,y+2.8,t),(GX-12+12*i,y+2.8,t+4),.2) for i in range(3)],[bar(P,(GX-12+12*i,y-2.8,t),(GX-12+12*i,y-2.8,t+1.3),.2) for i in range(3)]) for y in (10,21,32)]; ac(P,GX-8,48,t,8,7,4.8,'tan',2); ac(P,GX+8,48,t,7,7,4.8,'white')
    # garden strips, fence, flag
    for a_,b_ in ((C-50,C-28),(C+28,C+50)): bx(P,a_,b_,-9,-3,G,G+1.2,'lime2',.15); bx(P,a_+.7,b_-.7,-8.3,-3.7,G+1,G+4,'hedge',.5)
    lane(P); flagpole(P,C,-54,G,40); prism(P,rect(C-5,C+5,-59,-49),G,rect(C-5,C+5,-59,-49),G+1.0,'lime',.15); [(bx(P,x-9,x+9,-66,-58,G,G+1.2,'lime2',.15),bx(P,x-8.2,x+8.2,-65.2,-58.8,G+1,G+3.4,'hedge',.5)) for x in (C-22,C+22)]
    Q=[(-74,-44),(-74,70.5),(74,70.5),(74,0)]
    for a_,b_ in zip(Q,Q[1:]):
        L=length((a_,b_)); n=round(L/14); d=(V(b_)-V(a_))/n; on(P,(a_,b_),0,L,-.8,.8,G,G+2.2,'stone2',.15); [(bx(P,p.x-1.3,p.x+1.3,p.y-1.3,p.y+1.3,G,G+9,'lime',.15),bx(P,p.x-1.7,p.x+1.7,p.y-1.7,p.y+1.7,G+9,G+10,'lime2',.2)) for p in (V(a_)+d*i for i in range(n+(b_==Q[-1])))]; [beam(P,(*a_,G+q),(*b_,G+q),.2,'dsteel',6) for q in (3.2,7.6)]; w=round(L/1.5); [beam(P,(*(V(a_)+(V(b_)-V(a_))*i/w),G+2),(*(V(a_)+(V(b_)-V(a_))*i/w),G+8.4),.12,'dsteel',5) for i in range(w)]
    bx(P,10,18,-66,-58,G,G+9,'lime',.15); bx(P,9,19,-67,-57,G+9,G+10.2,'team',.15); window(P,(11.5,-66),(16.5,-66),G+4,G+8,(0,-1),sill=False); window(P,(18,-64.5),(18,-59.5),G+4,G+8,(1,0),sill=False); window(P,(10,-59.5),(10,-64.5),G+4,G+8,(-1,0),sill=False); mandoor(P,14,-58,G,1); [flood(P,x,y,G,24,a_,3) for x,y,a_ in ((-72,-52,(1,-.3)),(72,-26,(-1,-.5)))]
    return P,[('type99',(GX,-31,G),-1.57)],dict(hero=((-1,-1,17),(112,-262,150),52),game=((0,-3,13),(0,-262,236),55),back=((0,2,15),(-130,250,165),52))
ALL=dict(a=a,a2=a2,b=b,c=c)
if __name__=='__main__':
    import time; n,out,q,*views=sys.argv[sys.argv.index('--')+1:]; t=time.time(); n=='a2' and M.update(WORN); bpy.ops.wm.read_factory_settings(use_empty=True); final=q=='final'; S=studio(*((1400,880) if final else (840,528)),16 if final else 6); mats=look(); P,cars,cams=ALL[n](); finish(P,mats); ground(mats,lambda x,y:-86<x<86 and -80<y<80)
    for v in cars: list(park(vehicle(*v)))
    for m in bpy.data.materials:                              # the tank in Chinese army green
        if m.name.startswith('v_paint'): e=next(x for x in m.node_tree.nodes if x.type=='VALTORGB').color_ramp.elements; e[0].color=(.050,.060,.028,1); e[1].color=(.105,.118,.058,1); n=='a2' and camo(m)
    n=='a2' and worn(mats,S)
    print('BUILT',n,len(P.hi.faces),f'{time.time()-t:.0f}s',flush=True)
    if os.environ.get('CAM'): e=[float(q) for q in os.environ['CAM'].split(',')]; cams=dict(zoom=(e[:3],e[3:6],e[6]))
    for v in views or cams: shoot(S,*cams[v],os.path.join(out,f'{n}_{v}{"" if final else "_d"}.jpg')); print('SHOT',v,f'{time.time()-t:.0f}s',flush=True)
