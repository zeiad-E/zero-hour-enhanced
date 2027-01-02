"""Three ideas for the American power plant. Each keeps the parts of the game's own one (pale hall, curved vents on both sides, two green towers with the turbine between
them, cable bridge on red and white pylons, pipe line with the hut, chimney at the back) and adds one modern idea: a steam, b grid and batteries, c reactor dome;
d, the chosen one, is the original itself redrawn.
1.42 times the original (46 x 62 units). In the game it is seen from the front right (+x,-y).
blender -b --factory-startup --python powerplant.py -- <a|b|c|d|orig> <out folder> <draft|final> [view...]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import airfield as AF; from airfield import *
M.update(teal=('metal',(74,92,80),(92,70,48),.75,.1),tealp=('metal',(86,104,90),(66,80,66),.7,.08),block=('conc',(118,116,110),(96,94,88),.92,0),orange=('metal',(186,78,40),(150,60,32),.7,.05),cream=('metal',(198,188,162),(176,165,138),.7,.03),shell=('metal',(186,182,168),(160,155,141),.55,.05),core=('emit',(60,255,190),(60,255,190),.5,0),pad=('slab',(140,134,121),(112,106,94),.93,0),tower=('conc',(150,145,133),(122,117,105),.92,0),tray=('metal',(50,53,58),(36,38,42),.5,.4)); kit.MATS[:]=list(M)
X0,X1,Y0,Y1=-33,33,-44,44; CX=-13
def yard_(P):
    AREA[:]=X0,X1,Y0,Y1; apron(P,[(X0,X1,Y0,Y1)],mat='pad',step=11); bx(P,X0-.8,X1+.8,Y0-.8,Y1+.8,-1,G-.35,'conc2',.3)
def dashes(P,x0,x1,y0,y1,s=2.6):
    """orange warning border on the ground, as on the original"""
    for a,b,f in ((x0,x1,lambda p,q:[(p,q,y0,y0+.7),(p,q,y1-.7,y1)]),(y0,y1,lambda p,q:[(x0,x0+.7,p,q),(x1-.7,x1,p,q)])): n=max(1,round((b-a)/s)); [bx(P,*r,G,G+.1,'orange',0) for i in range(n) for r in f(a+(b-a)*(i+.2)/n,a+(b-a)*(i+.8)/n)]
def pipebay(P,L,h,seed=1,n=3):
    """wall along x from 0 to L, front at y=0: open bays full of pipes"""
    r=random.Random(seed); bx(P,0,L,4,5,0,h,'black',0); bx(P,-.3,L+.3,-.3,4.5,h-2.2,h,'conc',.2); bx(P,-.3,L+.3,-.6,4.5,0,2,'conc2',.2); w=L/n; [bx(P,max(-.3,w*i-1),min(L+.3,w*i+1),-.4,4.5,0,h,'conc',.2) for i in range(n+1)]
    for i in range(n):
        a,b=w*i+1,w*(i+1)-1
        for _ in range(7): z=r.uniform(2.8,h-3); beam(P,(a,r.uniform(1.4,3.6),z),(b,r.uniform(1.4,3.6),z),r.uniform(.25,.6),r.choice(('pipe','piper','steel','shell','rust')),8)
        for _ in range(7): x=r.uniform(a+.5,b-.5); y=r.uniform(.9,3); q=r.uniform(.2,.55); beam(P,(x,y,2),(x,y,h-2),q,r.choice(('pipe','piper','tealp','shell','steel')),8); z=r.uniform(4,h-4); cyl(P,x,y,z,q*1.6,.5,'dsteel',seg=10)
        x=r.uniform(a+1.5,b-1.5); z=r.uniform(4.5,h-5); hoop(P,(x,.5,z),(0,-1,0),[(0,1.1),(.25,1.1),(.25,.8),(0,.8)],16,'redw'); bar(P,(x-1,.4,z),(x+1,.4,z),.1,'redw'); beam(P,(x,.4,z),(x,3,z),.2,'steel',6)
        light((a+b)/2,1.2,h-3,900,(1,.66,.36),.5)
def curvevent(P,x,k,y0,y1,z,R=9,n=8):
    """quarter-round vent along the side of the hall: white ribs with dark slots. x: outer edge, k: side"""
    c=x-k*R; A=lambda r,t0=0,t1=PI/2,m=14:[(c+k*r*math.cos(t0+(t1-t0)*i/m),z+r*math.sin(t0+(t1-t0)*i/m)) for i in range(m+1)]; ring=lambda r0,r1,t0,t1:A(r1,t0,t1)+A(r0,t0,t1)[::-1]
    P.side(A(R-1.1)+[(c,z)],y0+.3,y1-.3,mat='black',bevel=0); [P.side(A(R)+[(c,z)],a,b,mat='shell',smooth=True) for a,b in ((y0-.2,y0+1),(y1-1,y1+.2))]; P.side(ring(R-1.2,R,0,.28),y0,y1,mat='shell',smooth=True); P.side(ring(R-1.2,R,1.30,PI/2),y0,y1,mat='shell',smooth=True); w=(y1-y0)/n
    [P.side(ring(R-.8,R+.45,.0,PI/2),y0+w*i-.75,y0+w*i+.75,mat='shell',smooth=True) for i in range(1,n)]; [beam(P,(c+k*(R-.75)*math.cos(t),y0+.5,z+(R-.75)*math.sin(t)),(c+k*(R-.75)*math.cos(t),y1-.5,z+(R-.75)*math.sin(t)),.2,'steel',6) for t in (.42,.58,.74,.9,1.06,1.2)]
    bx(P,*sorted((c,x+k*.5)),y0-.5,y1+.5,z-.5,z+.3,'steel',.1)
def gtower(P,x,y,w=10.5,d=10,h=26):
    """green tower with pale bands and a curved cap"""
    a,b,c,e=x-w/2,x+w/2,y-d/2,y+d/2; bx(P,a-.6,b+.6,c-.6,e+.6,G-.2,G+4,'steel',.25); [bx(P,a-.7+1.25*i,a-.3+1.25*i,c-.85,c-.5,G+.3,G+3.7,'dsteel',0) for i in range(int(w/1.25)+1)]; bx(P,a,b,c,e,G+4,h,'teal',.15); n=3
    for i in range(1,n+1): z=G+4+(h-G-4)*i/n; bx(P,a-.3,b+.3,c-.3,e+.3,z-1.0,z-.1,'tealp',.1); bx(P,a-.35,b+.35,c-.35,e+.35,z-.45,z-.1,'shell',.05)
    for i in range(n):
        z=G+4+(h-G-4)*i/n; q=(h-G-4)/n; [bx(P,x+j*w*.25-w*.19,x+j*w*.25+w*.19,c-.3,c,z+.6,z+q-1.6,'tealp',.1) for j in (1,-1)]; [bx(P,b,b+.3,y+j*d*.25-d*.19,y+j*d*.25+d*.19,z+.6,z+q-1.6,'tealp',.1) for j in (1,-1)]
        if i==1: louver(P,x-w*.34,x+w*.34,c-.3,z+1,z+q-2)
        if i==2: louver(P,x-w*.30,x+w*.30,c-.3,z+1.6,z+q-2)
    f=lambda r:[(x+r*math.cos(t)*w/2/r*(r/(w/2)),h+r*.42*math.sin(t)) for t in (PI*i/16 for i in range(17))]; P.side(f(w/2+.7),c-.7,e+.7,mat='shell',smooth=True); [P.side(f(w/2+1.0),q-.25,q+.25,mat='steel',smooth=True) for q in (c-.5,y-d/6,y+d/6,e+.5)]; beam(P,(b+.5,c+1.2,G+1),(b+.5,c+1.2,h),.3,'rust',8)
def turbine(P,x,y,z,r=6):
    """turbine mouth between the towers: steel ring with bolts, blades, glowing core"""
    hoop(P,(x,y,z),(0,-1,0),[(-3,r+1),(.6,r+1),(1.5,r+.2),(1.5,r-.6),(-3,r-1)],48,'steel'); hoop(P,(x,y,z),(0,-1,0),[(1.3,r+.1),(1.75,r+.1),(1.75,r-.5),(1.3,r-.5)],48,'tealp'); [cyl_y(P,x+(r+.55)*math.cos(t),y-1.0,z+(r+.55)*math.sin(t),.28,.5,'dsteel') for t in (2*PI*i/24 for i in range(24))]; P.lathe((x,y+2,z),(0,-1,0),[(0,r-.8),(.3,r-.8)],40,mat='black')
    for i in range(18): t=2*PI*i/18; u=V((math.cos(t),0,math.sin(t))); v=V((-u.z,0,u.x)); c=V((x,y+.6,z)); P.add([c+u*1.6-v*.25,c+u*(r-.9)-v*.5+V((0,.9,0)),c+u*(r-.9)+v*.55-V((0,.5,0)),c+u*1.6+v*.3-V((0,.3,0))],[[0,1,2,3]],mat='pipe',bevel=0)
    P.lathe((x,y+.8,z),(0,-1,0),[(0,2.3),(1,2.2),(1.9,1.5)],24,mat='steel'); P.lathe((x,y-1.0,z),(0,-1,0),[(0,1.45),(.35,1.2),(.5,.1)],20,mat='core'); hoop(P,(x,y,z),(0,-1,0),[(.1,r-.9),(.4,r-.9),(.4,r-1.25),(.1,r-1.25)],40,'core'); light(x,y-4,z,2600,(.25,1,.72),1.2)
def cyl_y(P,x,y,z,r,h,mat): P.lathe((x,y,z),(0,-1,0),[(0,r),(h,r)],8,mat=mat)
def pylon(P,x,y,h,w=1.5):
    bx(P,x-w-.9,x+w+.9,y-w-.9,y+w+.9,G-.1,G+1.5,'conc2',.15); n=4; [lattice(P,x,y,G+1.2+(h-1.2)*i/n,(h-1.2)/n,w,w,2,('orange','shell')[i%2],.24) for i in range(n)]
def insul(P,x,y,z,h=2.4,r=.55): [cyl(P,x,y,z+h*j/6,r if j%2==0 else r*.6,h/6,'rust',seg=12) for j in range(6)]
def bridge(P,pts,y,w=2.5):
    """cable bridge: a wide dark tray with yellow edges and the cables in it. pts: (x,z)"""
    for (xa,za),(xb,zb) in zip(pts,pts[1:]):
        a,b=V((xa,y,za)),V((xb,y,zb)); d=(b-a).normalized(); u=V((-d.z,0,d.x)); u=u if u.z>0 else -u; s=V((0,1,0)); B=lambda v0,v1,h0,h1,m,t0=0,t1=1,bv=.06:P.loft([[a.lerp(b,t)+s*v+u*h for v,h in ((v0,h0),(v1,h0),(v1,h1),(v0,h1))] for t in (t0,t1)],mat=m,bevel=bv)
        B(-w,w,-.6,0,'tray'); [B(k*w-.3,k*w+.3,-.8,1.1,'tray') for k in (1,-1)]; [B(k*w-.12,k*w+.12,1.1,1.3,'yel') for k in (1,-1)]; n=max(2,round((b-a).length/3)); [B(-w-.35,w+.35,-.95,-.5,'steel',(i+.4)/n,(i+.6)/n,0) for i in range(n)]
        [beam(P,a+s*v+u*.45,b+s*v+u*.45,.42,m,8) for v,m in ((-1.6,'black'),(-.55,'black'),(.55,'piper'),(1.6,'black'))]
def stack_(P,x,y,h,r=3.4): chimney(P,x,y,G,h,r,'redw',False); hoop(P,(x,y,h+G-2),(0,0,1),[(-3.2,r*.66+.9),(2.6,r*.66+.7),(2.6,r*.66-.4),(-3.2,r*.66-.4)],28,'shell'); STEAM.append(('steam',(x,y,h+G+.5),r*.55,18,(.86,.86,.86))); [cyl(P,x+j*(r*.66+1.1),y,h+G-.5,.5,1,'redl',seg=8) for j in (1,-1)]
def crest(P,x,y,w,z1):
    """concrete slab with the American shield, at the back of the hall"""
    block(P,x-w/2,x+w/2,y-3.5,y+3.5,G,z1,.8,2,1,3); bx(P,x-w/2+.2,x+w/2-.2,y-3.4,y+3.4,z1-.1,z1+1,'steel',.2); bx(P,x-w/2+.5,x+w/2-.5,y-3.9,y-2.6,z1-3.2,z1-1.8,'team',.05)
    with place(P,x,y+3.4,PI): shield(P,0,0,z1-10)
def hall_(P,top=42,box=True,units=7,plain=False):
    """the original's building, 1.42 times as large: lower walls with pipes, green strip, curved vents, pale upper hall, towers, turbine"""
    x0,x1,y0,y1=CX-17,CX+17,-9,26; bx(P,x0+4,x1-4,y0+.5,y1-.5,G,21,'soot',0); P.g='side'
    with place(P,x1,y0,PI/2,G): pipebay(P,y1-y0,15,3)
    with place(P,x0,y1,-PI/2,G): pipebay(P,y1-y0,15,4)
    for k,x in ((1,x1),(-1,x0)):
        a,b=sorted((x,x-k*9)); bx(P,a,b,y0,y1,16,21.2,'tealp',.15); m=6; [bx(P,*sorted((x,x+k*.35)),y0+.7+(y1-y0)*i/m,y0-.7+(y1-y0)*(i+1)/m,16.8,20.4,'teal',.12) for i in range(m)]; [bx(P,*sorted((x,x+k*.6)),y0+(y1-y0)*(i+.5)/m-.7,y0+(y1-y0)*(i+.5)/m+.7,17.8,19.4,'lamp' if i%3==1 else 'dsteel',.05) for i in range(m)]; bx(P,a-.3,b+.3,y0-.3,y1+.3,20.6,21.3,'shell',.08); curvevent(P,x,k,y0+2,y1-2,21.3)
        path(P,[(x+k*1.4,y0+1.5,G+2),(x+k*1.4,y0+1.5,18),(x+k*1.4,y0+1.5,24),(x-k*5,y0+1.5,24)],1.1,'shell',12); path(P,[(x+k*1.4,y0-1.4,G+2),(x+k*1.4,y0-1.4,22),(x-k*5,y0-1.4,26)],.8,'pipe',12)
    bx(P,x0,x1,y0-.2,y0+1.5,G,21,'conc',.2); bx(P,x0,x1,y1-1.5,y1+.2,G,21,'conc',.2)
    if box:
        P.g='box'; a,b=CX-9.5,CX+9.5; bx(P,a,b,y0+1,y1-1,20,top,'cream' if plain else 'shell',.3); [bx(P,*sorted((x,x+k*.5)),y-.45,y+.45,21,top-1,'cream' if plain else 'shell',.12) for k,x in ((1,b),(-1,a)) for y in [y0+2+(y1-y0-4)*i/9 for i in range(10)]]; [bx(P,a-.35,b+.35,y0+.65,y1-.65,z,z+.9,m,.12) for z,m in ((top-9.6,'steel'),(top-1.1,'steel'),(top-3.2,'team'))]; n=6
        for k,x in ((1,b),(-1,a)) if not plain else ():
            with place(P,x,y0+1 if k>0 else y1-1,PI/2*k): [louver(P,2.6+i*(y1-y0-2)/3.0,8.8+i*(y1-y0-2)/3.0,-.45,top-8.2,top-4.2) for i in range(3)]
        if plain: bx(P,a+.2,b-.2,y0+1.2,y1-1.2,top,top+.7,'cream',.2); [bx(P,a+.1,b-.1,y-.25,y+.25,top+.6,top+1.0,'cream',.08) for y in [y0+4+(y1-y0-8)*i/6 for i in range(7)]]; rail(P,[(b-.5,y1-1.5,top+.7),(b-.5,y0+1.5,top+.7),(a+.5,y0+1.5,top+.7),(a+.5,y1-1.5,top+.7)],2.2,'steel'); ac(P,CX-4,19,top+.7,6,5,3,'pipe',1); cyl(P,CX+4,8,top+.7,1.1,2,'steel',seg=16); cyl(P,CX+4,8,top+2.5,1.8,.5,'steel',1.2,16)
        else: deck(P,a+.7,b-.7,y0+1.7,y1-1.7,top,7,units)
        louver(P,CX-5.2,CX+5.2,y0+1,top-11.8,top-4.6); bx(P,CX-6.2,CX+6.2,y0-1.4,y0+1,top-4,top-3.2,'steel',.1)
    P.g='front'; [gtower(P,CX+k*13,-15) for k in (1,-1)]; bx(P,CX-7.4,CX+7.4,-16,-8,G,17.5,'conc',.3); bx(P,CX-7.8,CX+7.8,-16.5,-8,17,18.4,'steel',.15); bx(P,CX-7.2,CX+7.2,-17.2,-15.8,G,G+2.4,'dsteel',.15); turbine(P,CX,-16.6,9.6,5.9); stripes(P,CX-7.2,CX+7.2,-17.25,G+.2,G+1.2)
    beam(P,(CX-8.5,-14,25.5),(CX+8.5,-14,25.5),2.2,'steel',20); [hoop(P,(CX+e,-14,25.5),(1,0,0),[(-.35,2.6),(.35,2.6),(.35,2.0),(-.35,2.0)],20,'dsteel') for e in (-7,-3.5,0,3.5,7)]; [path(P,[(CX+k*3.2,-13,18),(CX+k*3.2,-13,21.5),(CX+k*3.2,-10.5,24.5),(CX+k*3.2,-7.5,26.5)],1.35,'shell',14) for k in (1,-1)]
def grid(P,end=(19,-31,8)):
    """pylons and cable bridge in front, ending at the transformer"""
    P.g='grid'; dashes(P,CX-19,CX+15,-42.5,-24); y=-34.5; [pylon(P,CX+k*6.5,y+j*2.6,15.5,1.0) for k in (1,-1) for j in (1,-1)]; [bx(P,CX+k*6.5-.5,CX+k*6.5+.5,y-3.7,y+3.7,15.6,16.6,'shell',.1) for k in (1,-1)]
    x=CX-17; [(bx(P,x-.7,x+.7,y+j*5-.7,y+j*5+.7,G,31,'steel',.12),bx(P,x-1.6,x+1.6,y+j*5-1.6,y+j*5+1.6,G-.1,G+1.6,'conc2',.2)) for j in (1,-1)]; truss(P,(x,y-6.4,27),(x,y+6.4,27),3.2,5,.34,'shell'); [insul(P,x,y+q,30.4,2.6) for q in (-4,0,4)]; cyl(P,x,y+5,31,.5,.9,'redl',seg=8); cyl(P,x,y-5,31,.5,.9,'redl',seg=8)
    bridge(P,[(CX-16.4,27.4),(CX-7.5,17),(CX+7.5,17),(end[0]-3.5,end[2]+.5)],y)
def transline(P,x=20,y0=-31,y1=6):
    """transformer and pipe line along the right side"""
    P.g='line'; transformer(P,x,y0,1.15); [path(P,[(x+q,y0+4,G+2.4),(x+q,y1,G+2.4)],.75,m,12) for q,m in ((-2.2,'shell'),(0,'piper'),(2.2,'shell'))]; [bx(P,x-3.6,x+3.6,y-.4,y+.4,G,G+1.5,'steel',.06) for y in [y0+8+7*i for i in range(int((y1-y0-8)/7)+1)]]
def box2(P,x,y,w=10,d=9,h=10):
    """ribbed steel cabinet house on its own base, as on the original"""
    bx(P,x-w/2-1.2,x+w/2+1.2,y-d/2-1.2,y+d/2+1.2,G-.1,G+.9,'conc2',.15); bx(P,x-w/2,x+w/2,y-d/2,y+d/2,G+.8,h,'pipe',.15); n=int(w/1.25); [bx(P,x-w/2+w*(i+.5)/n-.22,x-w/2+w*(i+.5)/n+.22,y-d/2-.35,y+d/2+.35,G+.9,h+.3,'steel',.05) for i in range(n)]; bx(P,x-1.6,x+1.6,y-d/2-1.6,y-d/2+.2,G+1.2,h*.7,'dsteel',.15); bx(P,x+w/2,x+w/2+.5,y-1.5,y+1.5,G+2,h-2,'marky',.05); [bx(P,x+w/2+.45,x+w/2+.55,y-.9,y+.9,G+3+1.3*i,G+3.5+1.3*i,'black',0) for i in range(3)]
def life(P):
    [worker(P,x,y,G,t) for x,y,t in ((2,-40.8,1.0),(8.5,-24,2.4),(28,-12,-1.2))]; [barrel(P,x,y,G,m,3.2,1.05) for x,y,m in ((9,-41,'redw'),(11.4,-41.4,'redw'),(10,-38.8,'tealp'))]; flood(P,30,-41,G,17,(-.7,.7),3); flood(P,-31,-23.6,G,22,(.5,-.9),2)
def office(P,x0,x1,y0,y1,floors,h=9,seed=5,roof=True,keep=()):
    """control building in the command center's style: cast concrete with rows of blue windows"""
    H=G+floors*h; bx(P,x0+.6,x1-.6,y0+.6,y1-.6,G,H,'conc2',0); bx(P,x0-.5,x1+.5,y0-.5,y1+.5,G-.2,G+2,'conc2',.25); c=rect(x0,x1,y0,y1); r=random.Random(seed)
    for k in range(4):
        a,b=V((*c[k],0)),V((*c[(k+1)%4],0)); L=(b-a).length; n=max(2,round(L/6.4)); w=L/n
        with place(P,a.x,a.y,math.atan2((b-a).y,(b-a).x),G):
            [bx(P,w*i-.8,w*i+.8,-.6,.8,0,floors*h+.3,'conc',.18) for i in range(n+1)]
            for f in range(floors):
                z=h*f; bx(P,0,L,-.2,.8,z,z+h*.36,'conc',.1); bx(P,-.4,L+.4,-.9,.8,z+h-1.5,z+h,'conc',.15)
                for i in range(n): u,v=w*i+.8,w*(i+1)-.8; bx(P,u,v,.1,.6,z+h*.36,z+h-1.5,'winlit' if r.random()<.16 else 'glassb',0); m=(u+v)/2; bx(P,m-.12,m+.12,-.1,.3,z+h*.36,z+h-1.5,'dsteel',0); bx(P,u,v,-.5,.2,z+h*.36-.2,z+h*.36+.2,'steel',.05)
    bx(P,x0-.75,x1+.75,y0-.75,y1+.75,H-1.0,H-.1,'team',.06); roof and deck(P,x0+.4,x1-.4,y0+.4,y1-.4,H,seed,3,keep=keep); return H+.3
def solar(P,x,y,z,w,d,a=.42): c,s=math.cos(a),math.sin(a); q=[(x-w/2,y-d/2*c,z+.7),(x+w/2,y-d/2*c,z+.7),(x+w/2,y+d/2*c,z+.7+d*s),(x-w/2,y+d/2*c,z+.7+d*s)]; plate(P,q,0,1,0,1,0,.3,'steel',.05); plate(P,q,.02,.98,.03,.97,.28,.36,'solar',0); [plate(P,q,i/4-.006,i/4+.006,0,1,.3,.42,'shell',0) for i in range(1,4)]; [bar(P,(x+k*w*.4,y+d/2*c-.2,z),(x+k*w*.4,y+d/2*c-.2,z+.7+d*s),.14,'steel') for k in (1,-1)]
def battery(P,x,y,ang=0,n='1'):
    """storage battery in a container: pale box, cooling units, blue status light"""
    with place(P,x,y,ang,0):
        bx(P,-9.4,9.4,-4.2,4.2,G-.1,G+.9,'conc2',.15); bx(P,-8.8,8.8,-3.6,3.6,G+.9,G+9,'shell',.2); [bx(P,-8.8+2.2*i-.1,-8.8+2.2*i+.1,-3.72,3.72,G+1.1,G+8.8,'steel',0) for i in range(1,8)]; [bx(P,-8.4+4.4*i+.4,-8.4+4.4*i+3.6,-3.85,-3.5,G+1.8,G+5.4,'dsteel',.05) for i in range(4)]; bx(P,-8.9,8.9,-3.75,-3.5,G+7.2,G+8.1,'team',0); [bx(P,-8.4+4.4*i+.6,-8.4+4.4*i+3.4,-3.92,-3.7,G+6.1,G+6.5,'cyan',0) for i in range(4)]
        [ac(P,q,0,G+8.9,5.4,5,1.9,'pipe',1) for q in (-5.4,0.6)]; bx(P,8.8,9.3,-2.6,2.6,G+1.5,G+8,'tealp',.1); louver(P,-1,7,3.6,G+2,G+7,1)
def cool_(P,x,y,r,h):
    """cooling tower for this size: smooth cast shell with slim ribs on slanting legs, steam"""
    f=lambda t:r*(.62+.38*((t-.76)/.76)**2); z=G+6; n=24; cyl(P,x,y,G-.3,r*1.08,1.8,'conc2',seg=56); cyl(P,x,y,G+1.2,r,.4,'black',seg=56); K=[(h*i/n,f(i/n)) for i in range(n+1)]; P.lathe((x,y,z),(0,0,1),K+[(a,b-.7) for a,b in K[::-1]],64,mat='tower'); At=lambda q,s_,w:(x+s_*math.cos(q),y+s_*math.sin(q),w)
    for i in range(18):
        a,b=2*PI*i/18,2*PI*(i+.5)/18; [bar(P,At(p,r*1.03,G+1),At(q,f(0)-.3,z+.3),.5,'tower') for p,q in ((a,b),(a+PI/9,b))]
    [[bar(P,At(a,f(j/9)+.02,z+h*j/9),At(a,f((j+1)/9)+.02,z+h*(j+1)/9),.13,'tower') for j in range(9)] for a in (2*PI*i/32 for i in range(32))]
    for t,e in ((0,.55),(.33,.25),(.66,.25),(1,.55)): q=f(t); hoop(P,(x,y,z+h*t),(0,0,1),[(-e,q+e),(e,q+e),(e,q-.7),(-e,q-.7)],64,'conc2')
    q=f(1); hoop(P,(x,y,z+h-2.6),(0,0,1),[(-.5,f(.94)+.12),(.5,f(.95)+.12),(.5,q-.5),(-.5,q-.5)],64,'team'); rail(P,[(x+(q+.4)*math.cos(a),y+(q+.4)*math.sin(a),z+h+.5) for a in (2*PI*i/24 for i in range(25))],2.2,'dsteel'); cyl(P,x,y,z+h*.82,f(.82)-.8,.2,'soot',seg=48); [cyl(P,*At(a,q+.3,0)[:2],z+h+.5,.4,.9,'redl',seg=8) for a in (-1.2,1.0,3.1)]
    a=-1.0; [[beam(P,At(a+k*.05,f(j/12)+.6,z+h*j/12),At(a+k*.05,f((j+1)/12)+.6,z+h*(j+1)/12),.11,'dsteel',5) for j in range(12)] for k in (1,-1)]; [beam(P,At(a-.05,f(j/30)+.6,z+h*j/30),At(a+.05,f(j/30)+.6,z+h*j/30),.07,'dsteel',4) for j in range(31)]; STEAM.append(('steam',(x,y,z+h-4),q-1,40,(.93,.93,.93)))
V_=lambda s=1.0,c=(0,0,15):dict(hero=(c,(c[0]+112*s,c[1]-170*s,c[2]+104*s),50),game=(c,(c[0]+104*s,c[1]-104*s,c[2]+150*s),50),back=(c,(c[0]-118*s,c[1]+160*s,c[2]+112*s),50),close=((6,-18,14),(70,-112,56),50))
def a():
    """A, steam: the original with a concrete cooling tower, a control building and fan cells"""
    P=Camp(); P.g='slab'; yard_(P); hall_(P,40); P.g='chim'; stack_(P,-27,36.5,62); P.g='crest'; crest(P,CX,31,15,46); duct(P,[(CX,26,34),(CX,29,34)],2.4,'shell'); P.g='cool'; cool_(P,19.5,29.5,12.4,42)
    grid(P,(19,-34,8)); transline(P,20,-34,-5); P.g='ctrl'; H=office(P,9,31,-4,14,2,8.6,5); bx(P,12,28,1,11,H,H+6.5,'conc',.25); bx(P,11.7,28.3,.7,11.3,H+1.6,H+5,'glassb',0); [bx(P,x-.25,x+.25,.5,11.5,H+1.4,H+5.2,'steel',.05) for x in (11.8,15.1,18.4,21.7,25,28.2)]; [bx(P,11.5,28.5,y-.25,y+.25,H+1.4,H+5.2,'steel',.05) for y in (.7,4.2,7.8,11.3)]; bx(P,10.8,29.2,-.2,12.2,H+5.2,H+6.6,'conc2',.25); dish(P,(24,8,H+11),3.3,(.5,-.6,.6)); cyl(P,24,8.6,H+6.5,.5,4,'steel'); whip(P,14,9,H+6.6,15); mandoor(P,20,-4.5,G,-1,'tealp')
    P.g='steam'; pipes(P,[(4.5,8,12),(7,8,12),(7,19,12),(12,19,12)],2,1.2,mats=('shell','piper'),legs=False); [STEAM.append(('steam',(x,y,z),.7,11,(.92,.92,.92))) for x,y,z in ((CX-4,18,44),)]
    P.g='cab2'; box2(P,26,-17,9,8,10); P.g='life'; life(P); return P,V_(1.10,(0,2,25))
def b():
    """B, electricity: the original with a large switchyard, storage batteries, solar panels and a grid control tower"""
    P=Camp(); P.g='slab'; yard_(P); hall_(P,38,True,0); P.g='chim'; stack_(P,-27,36.5,54); P.g='crest'; crest(P,CX,31,15,44); duct(P,[(CX,26,32),(CX,29,32)],2.4,'shell'); grid(P,(19,-34,8)); transline(P,20,-34,-16)
    P.g='ctrl'; H=office(P,9,31,21,42,3,8.8,9); bx(P,13,27,25,39,H,H+3,'conc',.25); c=[(12,24),(28,24),(28,40),(12,40)]; d=[(10.6,22.6),(29.4,22.6),(29.4,41.4),(10.6,41.4)]; prism(P,c,H+3,d,H+9,'glassb',0); [bar(P,(*V(c[k]).lerp(V(c[(k+1)%4]),t),H+3),(*V(d[k]).lerp(V(d[(k+1)%4]),t),H+9),.28,'steel') for k in range(4) for t in (0,.25,.5,.75)]; bx(P,11.4,28.6,23.4,40.6,H+2.2,H+3.3,'conc2',.2); bx(P,9.8,30.2,21.8,42.2,H+9,H+10.6,'conc2',.3); bx(P,9.6,30.4,21.6,42.4,H+9.9,H+10.5,'team',.05)
    lattice(P,20,34,H+10.6,20,2.0,.5,6,'steel',.2); [dish(P,(20+q[0]*2.6,34+q[1]*2.6,H+z),2.0,(*q,.15)) for q,z in (((.7,-.7),19),((-.9,-.3),15))]; cyl(P,20,34,H+30.6,.5,1.1,'redl',seg=8)
    P.g='batt'; [battery(P,20.5,y,0,str(i)) for i,y in enumerate((-13.5,-3.2,7.1))]; [path(P,[(9.6,y,G+3),(7.4,y,G+3)],.6,'piper',10) for y in (-13.5,-3.2,7.1)]; path(P,[(7.4,-31,G+3),(7.4,14,G+3)],.8,'piper',12)
    P.g='solar'; z=38.6; [bx(P,CX+k*8.6-.2,CX+k*8.6+.2,-6.5,23,z,z+1.2,'steel',0) for k in (1,-1)]; [solar(P,CX,-3.6+6.4*i,z+1.6,17,5.6,.5) for i in range(5)]
    P.g='poles'; x=CX-17; [[beam(P,u,v,.13,'black',5) for u,v in zip(q,q[1:])] for j in (-4,0,4) for q in [[V((x,-34.5+j,33)).lerp(V((CX+j*.5,31+0,45.5)),t/10)-V((0,0,3.4*math.sin(PI*t/10))) for t in range(11)]]]; [insul(P,CX+j*.5*2,31,45,1.6,.45) for j in (-4,0,4)]
    P.g='life'; life(P); return P,V_(1.04,(0,2,22))
def c():
    """C, reactor: the original with a modern containment dome in place of the pale hall, blue light in its ring, and a turbine hall"""
    P=Camp(); P.g='slab'; yard_(P); hall_(P,30,False); P.g='dome'; x,y,r,h=CX,8.5,13.2,33; cyl(P,x,y,20,r+1.6,2.2,'conc2',r+1,64); cyl(P,x,y,21,r,h-21,'shell',seg=64)
    bx(P,x-9,x+9,-8,-3,20,26,'conc',.25); louver(P,x-5,x+5,-8,21.4,25)
    for i in range(16): t=2*PI*(i+.5)/16; u=V((-math.sin(t),math.cos(t),0)); o=V((math.cos(t),math.sin(t),0)); m=V((x,y,0)); P.loft([[m+o*(r-.5)-u*w+V((0,0,z)),m+o*e-u*w+V((0,0,z)),m+o*e+u*w+V((0,0,z)),m+o*(r-.5)+u*w+V((0,0,z))] for z,e,w in ((21,r+1.9,.95),(h-4,r+1.1,.8),(h+1.2,r+1.0,.8))],mat='conc',bevel=.15)
    hoop(P,(x,y,h-4.4),(0,0,1),[(-1.3,r+.3),(1.3,r+.3),(1.3,r-.3),(-1.3,r-.3)],64,'cyan'); hoop(P,(x,y,h),(0,0,1),[(-1,r+1.6),(1.6,r+1.6),(1.6,r-.5),(-1,r-.5)],64,'conc2'); hoop(P,(x,y,h+.4),(0,0,1),[(-.4,r+1.75),(.6,r+1.75),(.6,r+1.5),(-.4,r+1.5)],64,'team'); rail(P,[(x+(r+1.3)*math.cos(t),y+(r+1.3)*math.sin(t),h+1.6) for t in (2*PI*i/28 for i in range(29))],2.3,'dsteel')
    k=r-.6; D=lambda t:(k*.80*math.sin(t),max(k*math.cos(t),.05)); P.lathe((x,y,h+1),(0,0,1),[D(PI/2*i/18) for i in range(19)],64,mat='shell'); [[bar(P,u,v,.3,'conc2') for u,v in zip(q,q[1:])] for q in [[(x+(D(t)[1]+.08)*math.cos(w),y+(D(t)[1]+.08)*math.sin(w),h+1.03+D(t)[0]) for t in (PI/2*j/12*.90 for j in range(13))] for w in (2*PI*i/16 for i in range(16))]]; [hoop(P,(x,y,h+1+D(t)[0]),(0,0,1),[(-.2,D(t)[1]+.3),(.25,D(t)[1]+.2),(.25,D(t)[1]-.4),(-.2,D(t)[1]-.4)],56,'conc2') for t in (.45,.9)]
    T=h+1+k*.8; cyl(P,x,y,T-1,3.4,2.4,'steel',seg=28); hoop(P,(x,y,T+1.4),(0,0,1),[(-.5,3.55),(.1,3.55),(.1,3.2),(-.5,3.2)],28,'cyan'); cyl(P,x,y,T+1.4,1.4,3,'pipe',seg=18); STEAM.append(('steam',(x,y,T+4.3),1.0,13,(.93,.95,.97))); [light(x+(r+5)*math.cos(t),y+(r+5)*math.sin(t),h-4.4,1100,(.30,.66,1),1) for t in (-1.9,-1.1,-.3,.5)]
    [path(P,[(x+q*8,26.5,21),(x+q*8,26.5,30),(x+q*8,20,31.5)],1.3,'shell',14) for q in (1,-1)]; P.g='chim'; stack_(P,-27,36.5,58); P.g='crest'; crest(P,CX,31,15,42); grid(P,(19,-34,8)); transline(P,20,-34,-8)
    P.g='turb'
    with place(P,20,17,PI/2): turbines(P,-22.5,22.5,-10.6,10.6,12.5,3)
    P.g='cab2'; box2(P,26,-15.5,9,8,10); P.g='pip'; [path(P,[(4,y,13),(6.8,y,13),(9.6,y,13)],1.3,m,14) for y,m in ((0,'shell'),(4,'piper'),(14,'shell'),(18,'piper'))]; P.g='life'; life(P); return P,V_(1.04,(0,2,22))
def hut(P,x0,x1,y0,y1,h=14):
    """switch house of concrete blocks with a curved white roof and the CAUTION door, as on the original"""
    bx(P,x0,x1,y0,y1,G,h,'block',.12); [bx(P,x0-.06,x1+.06,y0-.06,y1+.06,z-.07,z+.07,'conc2',0) for z in [G+1.8*i for i in range(1,int(h/1.8))]]; bx(P,x0-.4,x1+.4,y0-.4,y1+.4,G-.2,G+1.2,'conc2',.15); my,q=(y0+y1)/2,(y1-y0)/2+.9; f=lambda e:[(my-(q+e)*math.cos(t),h+(q+e)*.40*math.sin(t)) for t in (PI*i/18 for i in range(19))]
    P.front(f(0),x0-.9,x1+.9,mat='shell',smooth=True); n=max(2,round((x1-x0)/3.4)); [P.front(f(.3),x0-.9+(x1-x0+1.8)*i/n-.2,x0-.9+(x1-x0+1.8)*i/n+.2,mat='steel',smooth=True) for i in range(n+1)]; [louver(P,x0+1.4+i*(x1-x0-2)/3,x0+.6+(i+1)*(x1-x0-2)/3+.4,y0,G+2.5,h-2.5,-1,'shell') for i in range(3)]
    with place(P,x1,y0,PI/2): L=y1-y0; mandoor(P,L*.55,0,G,-1,'tealp'); bx(P,L*.55-4.8,L*.55+4.8,-.6,-.2,h-3.6,h+.2,'marky',.05); louver(P,1.2,L*.24,0,G+3,G+8); bx(P,L*.82,L*.82+1.9,-.9,0,G+3,G+6.5,'tealp',.1)
    text('CAUTION',(x1+.7,y0+(y1-y0)*.55,h-1.7),1.9,'black',(PI/2,0,PI/2)); [ac(P,x0+4.5,my,h+q*.40-.3,4.2,4,2.2,'pipe',1)]
def whitestack(P,x,y,h,r=4.6):
    """the original's pale chimney: eight sides, lighter head, ladder in its groove"""
    R=lambda t:r*(1-.30*t); cyl(P,x,y,G-.2,r*1.35,3,'conc2',r*1.2,8); n=9; [cyl(P,x,y,G+(h-9)*i/n,R(i/n),(h-9)/n-.14,'shell',R((i+1)/n),8) for i in range(n)]; [cyl(P,x,y,G+(h-9)*i/n-.2,R(i/n)-.1,.3,'steel',seg=8) for i in range(1,n)]; cyl(P,x,y,G+h-9,R(1)+.7,8.4,'white',R(1)+.5,8); hoop(P,(x,y,G+h-.6),(0,0,1),[(-.3,R(1)+.8),(.7,R(1)+.8),(.7,R(1)-.7),(-.3,R(1)-.7)],8,'steel'); cyl(P,x,y,G+h,R(1)-.7,.1,'black',seg=8); cyl(P,x,y,G+h-10,R(1)+2.3,.3,'dsteel',seg=16); rail(P,[(x+(R(1)+2.2)*math.cos(a),y+(R(1)+2.2)*math.sin(a),G+h-9.7) for a in (2*PI*i/14 for i in range(15))],2.3,'dsteel')
    a=-.75; A=lambda t,k,z:(x+(R(t)+.45)*math.cos(a+k),y+(R(t)+.45)*math.sin(a+k),z); [beam(P,A(0,k,G+3),A(1,k,G+h-10),.16,'dsteel',6) for k in (-.22,.22)]; [beam(P,A(i/34,-.22,G+3+(h-13)*i/34),A(i/34,.22,G+3+(h-13)*i/34),.1,'dsteel',5) for i in range(35)]; [cyl(P,x+(R(1)+1.0)*math.cos(b),y+(R(1)+1.0)*math.sin(b),G+h-1.2,.5,1,'redl',seg=8) for b in (-1.2,1.9)]; STEAM.append(('steam',(x,y,h+G+.5),R(1)*.6,16,(.88,.88,.88)))
def d():
    """D, the one the user chose: the original itself, same buildings in the same places and the same light colours, redrawn with real parts"""
    P=Camp(); P.g='slab'; yard_(P); hall_(P,43,True,0,True); P.g='chim'; whitestack(P,-27.5,37.5,64)
    P.g='crest'; bx(P,CX-10.5,CX+10.5,27,41,G,15,'block',.15); f=lambda e:[(34-(8+e)*math.cos(t),15+(8+e)*.38*math.sin(t)) for t in (PI*i/16 for i in range(17))]; P.front(f(0),CX-11.4,CX+11.4,mat='shell',smooth=True); [P.front(f(.3),CX+k*5.6-.2,CX+k*5.6+.2,mat='steel',smooth=True) for k in (-2,-1,0,1,2)]; [louver(P,CX+1+k*5-2.2,CX+1+k*5+2.2,41,G+3,12,1,'shell') for k in (-1,0,1)]; bx(P,CX-5,CX+5,30,35,15,37,'tan',.3); bx(P,CX-5.3,CX+5.3,29.7,35.3,36,37.3,'steel',.15); beam(P,(CX,25,31),(CX,31,31),2.3,'shell',20); [bx(P,CX+k*7.2-2.2,CX+k*7.2+2.2,29.5,35.5,17,22,'tealp',.15) for k in (1,-1)]
    with place(P,CX,35,PI): shield(P,0,0,26)
    grid(P,(19,-34,8)); transline(P,20,-34,-9); P.g='cab2'; box2(P,20,-3.5,12,11,12.5); P.g='duct'; duct(P,[(20,4,6),(20,11,6)],2.6,'steel'); bx(P,15.5,24.5,9,20,G,9.5,'dsteel',.25); [bx(P,15.2,24.8,9.6+1.7*i,10.3+1.7*i,G+1,9.8,'steel',.05) for i in range(6)]; path(P,[(15.5,14,6),(4.5,14,6)],1.0,'shell',12); P.g='hut'; hut(P,10.5,30.5,22.5,40.5,17); P.g='life'; life(P); return P,V_(1.04,(0,2,22))
def wear():
    """used, not new: soft stains over everything and darker corners; the light stays as on the command center"""
    for m in list(bpy.data.materials):
        k=m.name.split('.')[0]
        if k not in M or M[k][0] in ('emit','glass','mesh','flat','solar'): continue
        N=m.node_tree.nodes; K=m.node_tree.links; B=next(x for x in N if x.type=='BSDF_PRINCIPLED')
        if not B.inputs['Base Color'].links: continue
        c=B.inputs['Base Color'].links[0].from_socket; g=N.new('ShaderNodeNewGeometry')
        def ramp(v,a,b,lo,hi): q=N.new('ShaderNodeMapRange'); K.new(v,q.inputs[0]); [setattr(q.inputs[i+1],'default_value',x) for i,x in enumerate((a,b,lo,hi))]; return q.outputs[0]
        def noise(s,d): q=N.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=s; q.inputs['Detail'].default_value=d; q.inputs['Roughness'].default_value=.68; K.new(g.outputs['Position'],q.inputs['Vector']); return q.outputs[0]
        a=N.new('ShaderNodeAmbientOcclusion'); a.samples=4; a.inputs['Distance'].default_value=6
        for f in (ramp(noise(.14,9),.38,.62,LO,1.05),ramp(noise(1.1,6),.36,.64,.90,1.07),ramp(a.outputs['AO'],.10,.80,.62,1.04)): v=N.new('ShaderNodeVectorMath'); v.operation='SCALE'; K.new(c,v.inputs[0]); K.new(f,v.inputs['Scale']); c=v.outputs[0]
        K.new(c,B.inputs['Base Color'])
ALL=dict(a=a,b=b,c=c,d=d)
if __name__=='__main__':
    import time; n,out,q,*views=sys.argv[sys.argv.index('--')+1:]; t=time.time(); bpy.ops.wm.read_factory_settings(use_empty=True); final=q=='final'; S=studio(*((1400,960) if final else (1000,686)),16 if final else 6); LO=.90 if n=='d' else .74; n=='d' and M.update(pad=('slab',(184,177,157),(160,152,133),.93,0),teal=('metal',(74,98,94),(122,84,48),.75,.1),tealp=('metal',(92,112,104),(78,92,70),.7,.08),pipe=('metal',(168,166,158),(138,135,126),.55,.2)); mats=look(); [setattr(mats[k].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'],'default_value',v) for k,v in (('redl',5),('cyan',5),('core',5),('lamp',4),('winlit',.55),('lit',.8))]; [setattr(mats[k].node_tree.nodes['Principled BSDF'].inputs['Base Color'],'default_value',(.03,.016,.006,1)) for k in ('winlit','lit','redl','cyan','core')]
    if n=='orig': AREA[:]=-23,23,-31,32; AF.W=AF.W.replace('/air/','/pow/'); cs=V_(1.0,(0,0,15)); put(S,'orig')
    else: P,cs=ALL[n](); finish(P,mats); print('BUILT',n,len(P.hi.faces),f'{time.time()-t:.0f}s',flush=True)
    ground(mats,lambda x,y:AREA[0]-2<x<AREA[1]+2 and AREA[2]-2<y<AREA[3]+2); n!='orig' and wear(); volumes(S); S.view_settings.exposure=.72; S.world.node_tree.nodes['Background'].inputs[1].default_value=.145
    if os.environ.get('CAM'): e=[float(q) for q in os.environ['CAM'].split(',')]; cs=dict(zoom=(e[:3],e[3:6],e[6]))
    for v in views or ['hero']: shoot(S,*cs[v],os.path.join(out,f'{n}_{v}{"" if final else "_d"}.jpg')); print('SHOT',v,f'{time.time()-t:.0f}s',flush=True)
