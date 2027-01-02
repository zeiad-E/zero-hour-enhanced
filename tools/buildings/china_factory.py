"""Three ideas for the Chinese war factory, about 1.3 times the ground of the original (168 x 138 units). Stone foot, plaster storeys and tiled roofs of the
original, grown up; each shows its tanks being built and has its own power. The tanks drive out to -y at x = -27, as in the original.
blender -b --factory-startup --python china_factory.py -- <a|b|c> <out folder> <draft|final> [view...]"""
import sys, os; os.environ['THREADS']=str(min(2,int(os.environ.get('THREADS','2')))); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from industry import *; import industry; I_=dict(M)
import china_hq as H; from china_hq import *; from warfactory import robot,belt,crane,worker,repair,plates,barrels_
worn,light=industry.worn,industry.light; M.update(WORN); M.update({k:I_[k] for k in ('sheet','sheetd','sheett','steel','dsteel','rust','yel','soot','redw','pipe','piper','panel','belt','lit','spark','robot','copper')}); M['coal']=('cloth',(34,31,28),(20,19,18),1,0); kit.MATS[:]=list(M); H.FINE=.72
X0,X1,Y0,Y1=-84,84,-72,66; GX_=-27; _T={}; HOT=[]
def tank(mod,at,ang=-PI/2,parts=('CHASSIS','TURRET01','BARREL01'),look='paint'):
    """our own Chinese tanks, whole or in parts; look: paint, canvas (primer), bare (steel)"""
    if mod not in _T: _T[mod]=vehicle(mod,(0,0,0),0)
    p,names=_T[mod][:2]; return {k:p[k] for k in parts},[look if n=='paint' or (look!='paint' and n in ('red','canvas')) else n for n in names],at,ang
def ring8(x0,x1,y0,y1,c): return [(x0+c,y0),(x1-c,y0),(x1,y0+c),(x1,y1-c),(x1-c,y1),(x0+c,y1),(x0,y1-c),(x0,y0+c)]
def rim(x,y,r,n): return [(x+r*math.cos(t),y+r*math.sin(t)) for t in (2*PI*(i-.5)/n-PI/2 for i in range(n))]     # side 0 looks to the front
def quad(s,z0,z1): return ((*s[0],z0),(*s[1],z0),(*s[1],z1),(*s[0],z1))
def part(s,t0,t1): a_,b_=V(s[0]),V(s[1]); d=(b_-a_).normalized(); return tuple(a_+d*t0),tuple(a_+d*t1)
def side(P,s,foot,floors,seed=1,bay=6,slits=True):
    """one wall of a hollow hall: rough stone below, plaster storeys with deep windows above"""
    L=length(s); a_,b_=V(s[0]),V(s[1]); d=(b_-a_)/L; o=V((d.y,-d.x)); on(P,s,0,L,-2.4,-.2,G,foot,'mortar',0); rubble(P,quad(s,G,foot),seed); on(P,s,-.2,L+.2,-.4,1.3,G,G+1.6,'lime2',.12); on(P,s,-.1,L+.1,-2.4,.9,foot-.1,foot+.9,'lime2',.06)
    if slits: [embrasure(P,quad(s,G,foot),L*(i+.5)/n,foot*.46,3.2,2.2) for n in (max(1,round(L/11)),) for i in range(n)]
    for z0,z1 in zip(floors,floors[1:]): R=[tuple(v) for v in (a_,b_,b_-o*2.6,a_-o*2.6)]; storey(P,R,z0+.9,z1,bay,(z1-z0)*.24,(z1-z0)*.14,1.1,skip=(1,2,3)); on(P,s,-.1,L+.1,-.3,.9,z1-.5,z1+.9,'wood',.05)
def post(P,p,z1,r=1.5): cyl(P,*p,G,r+.5,2.2,'lime2',seg=8); cyl(P,*p,G+2,r,z1-G-2,'stone2',seg=8)
def pillar(P,x0,x1,y0,y1,h,seed,b=1.4):
    """heavy pillar of rough stone, slightly leaning inwards"""
    A,B_=rect(x0,x1,y0,y1),rect(x0,x1,y0,y1,b); prism(P,A,G,B_,h,'mortar',0); [rubble(P,q,seed=seed+i,h=2.2,L=(2,4.6)) for i,q in enumerate(walls(A,G,B_,h))]; band(P,A,0,1.1,G,G+1.6,'lime2',.15); band(P,B_,-1,1.0,h-.2,h+.9,'lime2',.08)
def flat(P,r,z,h=1.4): prism(P,grow(r,-.4),z-1.2,grow(r,-.4),z,'roof',0); band(P,r,-.7,0,z-1.2,z+h,'lime2',.06); xrail(P,grow(r,-.4),z+h-.1,2.3)
def teamband(P,r,z): band(P,r,-.1,.45,z,z+1.5,'team',.05)
def sign(P,x,y,z,w,h,words,size): bx(P,x-w/2,x+w/2,y-.6,y,z,z+h,'board',.06); [bx(P,x-w/2-.2,x+w/2+.2,y-.8,y,q,q+.3,'gold',0) for q in (z-.2,z+h-.1)]; text(words,(x,y-.66,z+h/2),size,'gold',(PI/2,0,0))
def poster(P,x0,x1,y,z0,z1,words,size): bx(P,x0,x1,y-.3,y,z0,z1,'redc',0); [bx(P,x0-.2,x1+.2,y-.45,y+.05,q,q+.3,'wood',0) for q in (z0-.15,z1-.15)]; text(words,((x0+x1)/2,y-.34,(z0+z1)/2),size,'gold',(PI/2,0,0))
def horns(P,x,y,z,h=18): beam(P,(x,y,z),(x,y,z+h),.45,'rust',8); [P.lathe((x,y,z+h-q),a_,[(0,.5),(1.4,.8),(2.8,2.0),(2.9,1.8),(1.6,.5)],16,mat='armour') for q,a_ in ((.5,(-.7,-1,-.12)),(.5,(.8,-.8,-.12)),(4.0,(.1,-1,-.12)),(4.0,(1,.5,-.12)))]
def glow_(P,x0,x1,y,z0,z1,w=20000): bx(P,x0,x1,y,y+.4,z0,z1,'lit',0); light((x0+x1)/2,y-4,(z0+z1)/2,w,(1,.42,.10),2)
def hut8(P,x,y,ap,foot,z1,z2,seed,gap=None):
    """furnace house of the original, grown up: eight sides, two roofs; gives back the height of the upper roof's top"""
    O=lambda r:octa(x,y,r); S_=sides(O(ap))
    for i,s in enumerate(S_):
        if gap and i==0:
            L=length(s); m=L/2; side(P,part(s,0,m-gap/2),foot,(foot,),seed,slits=False); side(P,part(s,m+gap/2,L),foot,(foot,),seed+9,slits=False); continue
        side(P,s,foot,(foot,),seed+i)
    [post(P,p,foot,1.2) for p in O(ap)]; tiled(P,O(ap+4),foot+1.6,O(ap-7),foot+9,soffit='wood'); storey(P,O(ap-6),foot+6,z1,4.6,3.6,1.8); [cloth(P,s,length(s)/2,foot+10.5,z1-.5,3.0,.9) for s in sides(O(ap-6))[1::4]]; tiled(P,O(ap-2.5),z1+1,O(ap-13),z2,soffit='wood',up=1.0); teamband(P,O(ap-6),z1-1.6); return z2
def coalheap(P,x,y,r,h,seed=3):
    rnd=random.Random(seed); n=30; R=[[(x+r*q*math.cos(2*PI*i/n)*(1+.14*math.sin(i*1.7+k)),y+r*q*.8*math.sin(2*PI*i/n)*(1+.12*math.sin(i*2.3)),G+h*z+rnd.uniform(-.3,.3)*(z>0)) for i in range(n)] for k,(q,z) in enumerate(((1,0),(.8,.3),(.52,.68),(.22,.95),(.03,1)))]; P.loft(R,mat='coal',bevel=0)
    for _ in range(90): t,q=rnd.uniform(0,6.28),rnd.uniform(.5,1.15); e=rnd.uniform(.3,.9); bx(P,x+r*q*math.cos(t)-e,x+r*q*math.cos(t)+e,y+r*.8*q*math.sin(t)-e,y+r*.8*q*math.sin(t)+e,G+max(0,h*(1-q))-.2,G+max(0,h*(1-q))+e,'coal',.1)
def conveyor(P,a_,b_,w=2.2):
    """covered slanting conveyor on trestles"""
    a_,b_=V(a_),V(b_); d=(b_-a_); s=V((-d.y,d.x,0)).normalized()*w; u=V((0,0,1)); P.loft([[p-s-u*.6,p+s-u*.6,p+s+u*3.2,p+s*.2+u*4.2,p-s*.2+u*4.2,p-s+u*3.2] for p in (a_,b_)],mat='sheetd',bevel=.1); n=max(2,round(d.length/12))
    for i in range(1,n): p=a_.lerp(b_,i/n); [bar(P,p+s*k-u*.6,V((p.x,p.y,G))+s*k*1.5,.35,'rust') for k in (1,-1)]
def gantry(P,x0,x1,y0,y1,z,xs,leg='rust'):
    """crane way in the open: posts, beams with the army's colour, lamps"""
    for x in xs:
        for y in (y0,y1): bx(P,x-1.1,x+1.1,y-1.1,y+1.1,G,z,leg,.1); bx(P,x-2,x+2,y-2,y+2,G,G+2.2,'stone2',.2)
        truss(P,(x,y0,z-2.6),(x,y1,z-2.6),2.2,6,.34)
    for y,o in ((y0,-1),(y1,1)): bx(P,x0,x1,y-.9,y+.9,z-.4,z+1.5,'steel',.1); bx(P,x0,x1,*sorted((y+o*.9,y+o*1.2)),z-.1,z+1.1,'team',0)
def welders(P,x,y,ang=0):
    with place(P,x,y,ang): [robot(P,i,j,G,(i+d,j*.52,8)) for i,j,d in ((-5,-14,2),(6,-14,-2),(-5,14,2),(6,14,-2))]
def base(P,seed=1):
    """plates of the yard, way out of the tanks, wall behind, small things"""
    apron(P,[(X0,X1,Y0,Y1)],step=11); c=GX_; [bx(P,c+k*15-.35,c+k*15+.35,Y0+1,-46,G,G+.09,'marky',0) for k in (1,-1)]; [bx(P,c+k*6-1.4,c+k*6+1.4,Y0+1.6+i*1.5,Y0+2.3+i*1.5,G,G+.06,'tyre',0) for k in (1,-1) for i in range(20)]; ringmark(P,(c,-58,G+.05),7.4,.7); star(P,(c,-58,G+.05),(0,0,1),(0,1,0),6)
    wallcap(P,[(-82.3,-20),(-82.3,64.3),(82.3,64.3),(82.3,-4)],8.5,wall='lime'); wires(P,[(-82.3,-20),(-82.3,62)],11.2); wires(P,[(-80,64.3),(80,64.3)],11.2)
def front(P):
    repair(P,39,-51,15,12); horns(P,62,-67,G,20); flagpole(P,-76,-56,G,40); [flood(P,x,y,G,25,d,3) for x,y,d in ((-58,-69,(.7,.6)),(6,-69,(-.5,.8)),(80,-26,(-1,-.3)))]; bags(P,[(-66,-69,G),(-58,-69,G),(-56,-65,G)],4); bags(P,[(2,-65,G),(4,-69,G),(12,-69,G)],4)
CAM=dict(line_a=((44,-4,12),(70,-120,75),48),line_b=((40,0,12),(70,-130,88),46),line_c=((48,-8,20),(84,-130,85),42),hero=((-1,-2,37),(-142,-292,190),54),game=((0,0,26),(0,-300,272),52),right=((3,-6,33),(150,-286,188),51),back=((0,0,36),(150,276,190),54))
def a():
    """A: the grown-up original. Great eight-sided hall with three tiled roofs, and the furnace house with its glowing mouth; the steel goes from the furnace along an open line into the hall"""
    P=Camp(); base(P); O=lambda e:ring8(-69+e,15-e,-28+e,54-e,20-e*.42); S_=sides(O(0)); c=GX_
    for i,s in enumerate(S_):
        L=length(s)
        if i==0: [side(P,part(s,*t),13,(13,26),5+k,slits=False) for k,t in enumerate(((0,5),(L-5,L)))]
        elif i==2: side(P,part(s,27,L),13,(13,26),7); on(P,s,0,27,-2.4,0,24,27,'wood',.1); light(12,-4,18,7000)           # the line comes in here
        else: side(P,s,13,(13,26),10+i)
    [post(P,p,26.6) for p in O(0)]; bx(P,-66,12,-25,51,G-.1,G+.12,'tarmac',0); [light(c,y,20,12000) for y in (-22,2,26)]; bx(P,-68,14,8,9,G,26,'soot',0)
    tiled(P,O(-5),28,O(14),37.5,soffit='wood'); brackets(P,O(0),27.4,4,gap=4,h=1.5,mat='wood'); flat(P,O(12.6),38.2); storey(P,O(17),38.2,49.6,5,3.4,2.0); gallery(P,O(14),38.2,49.8,6); brackets(P,O(16.6),50,3.4,gap=3.4,h=1.4,mat='wood'); tiled(P,O(11.5),51,O(25),58,soffit='wood',up=1.1)
    flat(P,O(23.6),58.6,1); U=O(27.5); prism(P,grow(U,-1),58,grow(U,-1),66,'mortar',0); W=walls(U,58.4,U,66); [[plate(P,q,i/n+.004,(i+1)/n-.004,j/2+.01,(j+1)/2-.01,-.9,.3,'armour',.05) for n in (max(2,round(size(q)[0]/5)),) for i in range(n) for j in range(2)] for q in W]; [[embrasure(P,q,size(q)[0]*(i+.5)/n,3,2.4,1.6,'armour') for n in (max(1,round(size(q)[0]/6)),) for i in range(n)] for q in W]; teamband(P,grow(U,.3),65); tiled(P,grow(U,4),67.2,grow(U,-6.5),71.6,soffit='wood',up=.8); u=grow(U,-6.2); prism(P,u,70,u,73,'lime2',.08); prism(P,grow(u,-.5),72.6,grow(u,-.5),73.3,'roof',0); xrail(P,u,73,2.2)
    [(cyl(P,x,y,73.2,3.4,2.6,'steel',seg=20),cyl(P,x,y,75.8,2.9,.12,'black',seg=20),[bar(P,(x-2.8*math.cos(t),y-2.8*math.sin(t),76),(x+2.8*math.cos(t),y+2.8*math.sin(t),76),.4,'rust') for t in (.3,1.35,2.4)]) for x,y in ((-35,8),(-35,18),(-19,18))]; ac(P,-20,7,73.2,7,5,4,'tan'); whip(P,-27,20,73,16); horns(P,-27,4.5,73,11)
    for k,s in enumerate(sides(O(2))):
        if k in (1,3,4,5,6,7): a_,b_=V(s[0]),V(s[1]); d=(b_-a_).normalized(); [dormer(P,a_.lerp(b_,t),(d.y,-d.x),31,5.4,8) for t in ((.3,.7) if length(s)>30 else (.5,))]
    clutter(P,[(x,y) for x,y in ((-54,10),(-54,24),(-40,39.6),(-22,39.6),(0,24),(0,8),(-8,38))],38.2,6)
    # gatehouse on stone pillars
    for k in (1,-1): x0,x1=sorted((c+k*17.5,c+k*29)); pillar(P,x0,x1,-46,-28,25,60+5*k); cloth(P,((x0,-46),(x1,-46)),5.75,7,22.5,5.2,1.3); walllamp(P,(x0+x1)/2,-44.4,24)
    bx(P,c-29,c+29,-44,-27,25.6,33,'lime',.1); bx(P,c-29.6,c+29.6,-44.8,-27,25,26.4,'wood',.06); stripes(P,c-17,c+17,-44.9,25.1,26.3); sign(P,c,-44,27.4,34,4.8,'第一坦克制造厂',3.5); emblem(P,(c,-44.9,41.5),(0,-1,.1),4.6); r=rect(c-28,c+28,-43,-26); storey(P,r,33,40.6,4.6,2.4,1.5,1.4); teamband(P,r,39.2); brackets(P,r,41,2.8,gap=2.8,h=1.3,mat='wood'); tiled(P,grow(r,4.4),41.8,rect(c-17,c+17,-35,-34),49.5,soffit='wood',up=1.1); tube(P,[V((c-17.5,-34.5,49.8)),V((c+17.5,-34.5,49.8))],.9,1.5,'tile2')
    bx(P,c-7.2,c+7.2,-45.4,-42,36.6,47,'lime2',.15); tiled(P,rect(c-9,c+9,-48,-38),47.2,rect(c-4,c+4,-43.1,-42.9),51,soffit='wood',up=.7)
    # open line from the furnace into the hall
    L=-4.5; belt(P,-6,80,L,19,'x'); bx(P,16,81,-20,11,G-.1,G+.1,'tarmac',0); gantry(P,17,81,-20,11,29,(18,39,60,80)); [light(x,L-9,25,9000) for x in (28,46)]
    for x,at,dr in ((46,0,20.5),(70,5,25)):
        with place(P,x,L,PI/2): crane(P,-15,15,0,30.5,at,dr)
    welders(P,46,L); [worker(P,x,y,G,t) for x,y,t in ((26,-23,.3),(58,-24,2.9),(61,-22.5,1.4),(-8,-58,2.0))]
    # furnace house, chimneys, boiler house
    hut8(P,58,40,19.5,17,34,41,200,13); glow_(P,49,67,27,G,14,42000); [bx(P,58+k*7-.8,58+k*7+.8,20,22,G,15,'rust',.1) for k in (1,-1)]; bx(P,50,66,19.8,21.6,13.4,16,'rust',.1); cyl(P,58,17,8,3.6,5,'soot',4.3,24); cyl(P,58,17,12.9,3.9,.15,'lit',seg=24); [beam(P,(58+k*4.3,17,11.6),(58+k*4.3,17,27),.3,'dsteel') for k in (1,-1)]; light(58,15,18,9000,(1,.42,.1),1.5); bx(P,56.6,59.4,6,21,G,G+.5,'lit',0); [bx(P,58+k*2-.6,58+k*2+.6,6,21,G,G+1.3,'stone2',.1) for k in (1,-1)]
    chimney(P,58,41,38,52,4.4); B=bldg(P,19,35,20,60,3,10.4,7.6,31,'lime',['vent','win','win'],n=3,keep=((19,35,38,60),)); [chimney(P,27,y,B,40,3.1) for y in (42,54)]; duct(P,[(40,40,26),(34,40,26)],2.2,'rust'); pipes(P,[(41,48,23),(36,48,23)],3,.8,legs=False)
    path(P,[(46,30,30),(30,18,32),(10,14,31)],.9,'panel',12); [cable(P,(46,34+q,36),(8,18+q,49),3) for q in (0,1.5)]
    coalheap(P,76,52,7,7); conveyor(P,(77,46,4),(69,40,24)); oiltank(P,75,27,5.4,11,'tan',False); front(P); switchyard(P,61,81,-56,-34,2)
    plates(P,8,-38,G,6); barrels_(P,10,-50,G,4,16,PI/2); crates(P,-66,-38,G,2); crates(P,-72,-30,G,7); [barrel(P,x,y,G,m) for x,y,m in ((15,-31,'rust'),(18,-31,'green'),(16.5,-34,'rust'),(-58,-33,'green'))]; watch(P,-74,56,31,(.5,-1),130,5.6)
    return P,[tank('type99',(c,-50,G)),tank('type99',(c,-12,G)),tank('type99',(19,L,G+.9),PI,('CHASSIS','TURRET01'),'canvas'),tank('type99',(46,L,G+.9),PI,('CHASSIS',),'canvas'),tank('type99',(46,L,G+10.5),PI,('TURRET01','BARREL01'),'canvas'),('hot',tank('type99',(71,L,G+.9),PI,('CHASSIS',),'bare'))],CAM
def b():
    """B: the arsenal behind a city gate. Tanks leave through an arched gate under a great gate tower; behind it the long hall; on the right two open lines side by side for mass production, before a coal power station with three chimneys"""
    P=Camp(); base(P); c=GX_; x0,x1,y0,y1=c-37,c+37,-44,-16; h=30; A,B_=rect(x0,x1,y0,y1),rect(x0+3,x1-3,y0+3,y1-1); W=walls(A,G,B_,h); ar=lambda z:16 if z<12 else 16*math.sqrt(max(0,1-((z-12)/10)**2))
    arcp=[(c+16*math.cos(t),12+10*math.sin(t)) for t in (PI*i/24 for i in range(25))]
    for k in (1,-1): u=sorted((c+k*16,c+k*34)); bx(P,*u,y0+3.2,y1-1.2,G,h-.2,'mortar',0)
    P.side([(c+16,h-.2),(c-16,h-.2)]+arcp[::-1],y0+3.2,y1-1.2,mat='mortar',bevel=0)
    for i,q in enumerate(W):
        w=size(q)[0]; stones(P,q,2.9,5.6,(lambda h0,h1:(w/2-ar((h0+h1)/2+1),w/2+ar((h0+h1)/2+1)) if h0<21 else None) if i in (0,2) else None,seed=40+i,mats=('stone','stone2','stone3','stone'),e=.5)
    P.side([(c+18.4*math.cos(t),12+12.4*math.sin(t)) for t in (PI*i/24 for i in range(25))]+arcp[::-1],y0+.6,y0+5,mat='lime2',bevel=.1); [bx(P,*sorted((c+k*16,c+k*18.4)),y0-.7,y0+5,G,12,'lime2',.12) for k in (1,-1)]; [stripes(P,*sorted((c+k*16,c+k*18.4)),y0-.75,G+.4,8,n=2) for k in (1,-1)]; band(P,A,0,1.3,G,G+2,'lime2',.2); prism(P,grow(B_,-.5),h-1,grow(B_,-.5),h+.3,'roof',0); band(P,grow(B_,.2),-.5,1.2,h-1.4,h,'lime2',.1); merlons(P,grow(B_,.6),h,w=3.8,gap=1.9,h=3.8); sign(P,c,y0+1.3,24.9,36,4.9,'中国兵工总厂',4.0)
    for k in (1,-1): cloth(P,((c+k*26-4,y0),(c+k*26+4,y0)),4,7,26,6.4,1.0); [walllamp(P,c+k*q,y0+1.6,22) for q in (21,)]; bx(P,*sorted((c+k*16,c+k*17)),y1-6,y1-1,G,23,'rust',.1)
    r=rect(c-27,c+27,-37,-20); storey(P,grow(r,-2.4),h+.2,42,4.6,3,1.8); gallery(P,r,h+.2,42.4,8); brackets(P,r,43.2,3.2,gap=2.7,h=1.5,mat='wood'); tiled(P,grow(r,5),43.6,grow(r,-5),49.6,soffit='wood',up=1.5); flat(P,grow(r,-4.4),50,.5); r2=grow(r,-5.4); storey(P,grow(r2,-1.2),50,59,4.4,2.6,1.6); gallery(P,r2,50,59.4,7); teamband(P,grow(r2,.2),58); brackets(P,r2,60,3,gap=2.7,h=1.4,mat='wood'); tiled(P,grow(r2,5),60.6,rect(c-17,c+17,-28.6,-28.4),71,soffit='wood',up=1.8); tube(P,[V((c-18,-28.5,71.3)),V((c+18,-28.5,71.3))],1.1,1.8,'tile2'); [P.side([(c+k*17,72),(c+k*20.5,72.6),(c+k*21.5,76.4),(c+k*19,75),(c+k*17,74)],-29.2,-27.8,mat='tile2',bevel=.15) for k in (1,-1)]; emblem(P,(c,-39.9,55),(0,-1,.05),4.2); [horns(P,c+k*29,-38,h,9) for k in (1,-1)]; radar(P,c+27,-22,h+.2,.4,11,6)
    # long hall behind the gate
    u0,u1,v0,v1=-62,8,-15,58; R=rect(u0,u1,v0,v1)
    for i,s in enumerate(sides(R)): i and side(P,s,12,(12,23,33),70+i,6.4)
    [post(P,p,33,1.4) for p in R[2:]]; xm=(u0+u1)/2; f=6; [slope(P,a_,b_,a3,b3,34,47,up=.9) for a_,b_,a3,b3 in (((u0-4,v1+3),(u0-4,v0),(xm-f,v1+3),(xm-f,v0)),((u1+4,v0),(u1+4,v1+3),(xm+f,v0),(xm+f,v1+3)))]; P.side([(u0,33),(u1,33),(xm+f,46.4),(xm-f,46.4)],v1-1,v1,mat='lime',bevel=0); louver(P,xm-8,xm+8,v1,36,43,1); brackets(P,R,33.8,3.4,gap=3.6,h=1.4,mat='wood'); [light(c,y,20,11000) for y in (-26,-6,20,44)]; bx(P,u0+2,u1-2,v0,v1-2,G-.1,G+.1,'tarmac',0); bx(P,u0+2,u1-2,12,13,G,33,'soot',0)
    l=rect(xm-f,xm+f,v0+2,v1+1); prism(P,l,45,l,47.4,'wood',.06); prism(P,grow(l,-.6),47,grow(l,-.6),51,'mortar',0); [[(on(P,s,L_*(i+.1)/n,L_*(i+.9)/n,-.7,-.3,47.6,50.6,'lit' if (i*7+k)%5==0 else 'glass',0),on(P,s,L_*i/n-.25,L_*i/n+.25,-.6,0,47.4,51,'wood',0)) for n in (round(L_/4),) for i in range(n)] for k,s in enumerate(sides(l)) for L_ in (length(s),)]; [slope(P,a_,b_,a3,b3,51,55,up=.3) for a_,b_,a3,b3 in (((xm-f-2.4,v1+3),(xm-f-2.4,v0+1),(xm-.1,v1+3),(xm-.1,v0+1)),((xm+f+2.4,v0+1),(xm+f+2.4,v1+3),(xm+.1,v0+1),(xm+.1,v1+3)))]; bx(P,xm-.9,xm+.9,v0+1,v1+3,54.4,56,'team',.15); P.side([(xm-f-2,51),(xm+f+2,51),(xm,54.8)],v1+2,v1+2.5,mat='wood',bevel=0)
    [cowl(P,xm+k*20,y,41.5) for y in (0,18,36,50) for k in (1,-1)]; [dormer(P,(xm+k*33,y),(k,0),36.5,6,9,3.2) for y in (8,26,44) for k in (1,-1)]
    # two open lines
    z=30; [belt(P,-27,33,x,18) for x in (27,54)]; bx(P,13,69,-28,33,G-.1,G+.1,'tarmac',0)
    for x in (13.5,40.5,68):
        for y in (-27,-7,13,32): bx(P,x-1.1,x+1.1,y-1.1,y+1.1,G,z,'rust',.1); bx(P,x-2,x+2,y-2,y+2,G,G+2.2,'stone2',.2)
        bx(P,x-.9,x+.9,-28,33,z-.4,z+1.5,'steel',.1); bx(P,x-1.2,x+1.2,-28.3,-28,z-.1,z+1.2,'team',0); bx(P,*sorted((x+.9,x+1.2)),-28,33,z-.1,z+1.1,'team',0)
    [truss(P,(13.5,y,z-2.6),(68,y,z-2.6),2.2,14,.34) for y in (-27,32)]; crane(P,14,40,-6,z+1.5,27,21); crane(P,41,67.5,12,z+1.5,54,23); [light(x+7,y,25,8000) for x in (27,54) for y in (-14,14)]; welders(P,54,-10,PI/2); welders(P,27,17,PI/2); [worker(P,x,y,G,t) for x,y,t in ((41,-14,1.5),(39.5,2,-1.5),(13,-34,.2),(66,-32,3),(17,-60,2.2))]
    # coal power station
    B=bldg(P,14,70,38,62,3,11,8,31,'lime',['win','win','vent'],n=5,keep=((14,70,46,62),)); tiled(P,rect(11,73,35,65),B-.6,rect(17,67,41,59),B+5,soffit='wood',up=.9); [chimney(P,x,51,B-1,47,3.9) for x in (25,42,59)]; poster(P,20,64,36.6,24.5,29.5,'安全生产　质量第一',3.4)
    bx(P,17,67,41,59,B+3.6,B+4.6,'roof',0); coalheap(P,77,50,5.6,8); coalheap(P,77,37,5,6,5); conveyor(P,(77,44,4),(69,44,32)); oiltank(P,76.4,20,4.8,12,'tan',False); oiltank(P,76.4,7,4.8,12,'rust',False); pipes(P,[(10,40,24),(15,40,24)],3,.9,legs=False); pipes(P,[(76,25,9),(76,31,9),(69,31,9),(69,38,9)],2,.7)
    front(P); switchyard(P,62,82,-60,-38,2); plates(P,2,-50,G,6); plates(P,12,-46,G,4); barrels_(P,4,-60,G,4,16); crates(P,-70,-40,G,2); [barrel(P,x,y,G,m) for x,y,m in ((74,-10,'rust'),(77,-10,'green'),(75.5,-13,'rust'))]; watch(P,-74,56,33,(.5,-1),130,5.6)
    return P,[tank('type99',(c,-54,G)),tank('type99',(c,-24,G)),tank('type99',(27,-17,G+.9),look='canvas'),tank('type99',(27,15,G+.9),parts=('CHASSIS',),look='canvas'),tank('type99',(54,-14,G+.9),parts=('CHASSIS',),look='canvas'),tank('type99',(54,16,G+.9),parts=('CHASSIS',),look='bare')],CAM
def c():
    """C: atomic works for the Overlord. Under a giant crane an Overlord gets its turret; behind it a round reactor house with tiled roofs, a cooling tower and a turbine hall"""
    P=Camp(); base(P); c=GX_; u0,u1,v0,v1=-69,15,-30,16; R=rect(u0,u1,v0,v1); S_=sides(R)
    for i,s in enumerate(S_):
        if i==0: side(P,part(s,0,16),13,(13,26),5); side(P,part(s,68,84),13,(13,26),6)
        else: side(P,s,13,(13,26),10+i)
    [post(P,p,26.6) for p in R]; bx(P,u0+2,u1-2,v0,v1-2,G-.1,G+.1,'tarmac',0); [light(c,y,20,12000) for y in (-26,-8)]; bx(P,u0+2,u1-2,6,7,G,26,'soot',0)
    tiled(P,grow(R,5),28,grow(R,-8),36,soffit='wood'); brackets(P,R,27.4,4,gap=4,h=1.5,mat='wood'); flat(P,grow(R,-7),36.6); Q=grow(R,-10); lo,hi=Q,grow(Q,-1.4); prism(P,lo,36,hi,48,'conc2',.1)
    for k,q in enumerate(walls(lo,36.4,hi,48)):
        w,h_=size(q); n=round(w/6); [plate(P,q,i/n+.003,(i+1)/n-.003,j/3+.006,(j+1)/3-.006,-.3,.5,'conc',.06) for i in range(n) for j in range(3)]; [embrasure(P,q,w*(i+.5)/n,5,3.2,2.8) for i in range(n) if k or not n*.3<i+.5<n*.7]
    teamband(P,hi,45.6); brackets(P,hi,49.2,3,gap=3,h=1.4,mat='wood'); tiled(P,grow(hi,4.4),50,grow(hi,-5),55.4,soffit='wood',up=1.1); t=grow(hi,-4.6); flat(P,t,56,.8); [(cyl(P,x,-7,56,4,2.8,'steel',seg=20),cyl(P,x,-7,58.8,3.5,.12,'black',seg=20),[bar(P,(x-3.3*math.cos(q),-7-3.3*math.sin(q),59),(x+3.3*math.cos(q),-7+3.3*math.sin(q),59),.45,'rust') for q in (.3,1.35,2.4)]) for x in (-22,-11)]; radar(P,-57,-7,56,.3,14,7.5); [whip(P,x,-1,56,h_) for x,h_ in ((-34,18),(-40,13))]; clutter(P,[(-60,-16),(-60,2),(-40,8.6),(-14,8.6),(6.4,4),(6.4,-14)],36.6,6)
    # gate with stepped stone towers
    for k in (1,-1): x0,x1=sorted((c+k*17.5,c+k*31)); pillar(P,x0,x1,-46,-28,32,60+5*k,2); m=(x0+x1)/2; cloth(P,((x0,-45),(x1,-45)),6.75,8,28,6,1.2); u=rect(x0+2.6,x1-2.6,-43,-31); storey(P,u,32.8,39.4,3.4,2,1.3,1.1); brackets(P,u,39.8,2.4,gap=2.4,h=1.1,mat='wood'); tiled(P,grow(u,3.4),40.4,rect(m-.05,m+.05,-37.5,-36.5),47,soffit='wood',up=1.0); walllamp(P,m,-44,30)
    bx(P,c-18.5,c+18.5,-43,-28,25.6,34.5,'conc',.15); bx(P,c-18.5,c+18.5,-43.8,-28,25,26.4,'rust',.06); stripes(P,c-17,c+17,-43.9,25.1,26.3); sign(P,c,-43,27.6,28,4.8,'霸王坦克厂',3.8); flat(P,rect(c-18,c+18,-43,-29),35.4,.8); emblem(P,(c,-43.4,39.2),(0,-1,.1),3.8)
    # giant crane over the open yard with the Overlord
    g0,g1,yy=21,80,-8; z=47; bx(P,20,81,-28,12,G-.1,G+.1,'tarmac',0)
    for y in (-26,10): bx(P,19,82,y-1.4,y+1.4,G,G+.5,'steel',.05); 
    for x in (24,77):
        for y in (-26,10): bar(P,(x,y,G+1.5),(x,yy+(y-yy)*.42,z),1.1,'yel'); bx(P,x-3.4,x+3.4,y-1.8,y+1.8,G+.4,G+3,'dsteel',.2)
        for q in (.3,.62): w=18*(1-.58*q); bar(P,(x,yy-w,G+(z-G)*q),(x,yy+w,G+(z-G)*q),.7,'yel')
    for k in (1,-1): truss(P,(g0-2,yy+k*5,z),(g1+2,yy+k*5,z),6,14,.55,'yel'); bx(P,g0-2,g1+2,*sorted((yy+k*5.6,yy+k*5.9)),z+1.6,z+4.4,'team',0)
    text('120 t',(50,yy-5.95,z+3),2.4,'mark',(PI/2,0,0)); [bar(P,(x,yy-5,z+6),(x,yy+5,z+6),.45,'yel') for x in range(20,83,6)]; rail(P,[(g0-2,yy-5.4,z+6.4),(g1+2,yy-5.4,z+6.4)],2.6,'dsteel'); X=50; bx(P,X-5,X+5,yy-6.4,yy+6.4,z+6.3,z+9,'dsteel',.2); bx(P,X-4,X+2,yy-3.4,yy+3.4,z+9,z+13,'tan',.2); bx(P,X+7,X+12,yy-9.5,yy-5.6,z-5.5,z-.2,'armour',.15); bx(P,X+7.4,X+11.6,yy-9.7,yy-9.5,z-3.6,z-1,'glass',0); [beam(P,(X+i*1.6,yy+j*2,z+6.4),(X+i*1.6,yy+j*2,33),.2,'dsteel',6) for i in (1,-1) for j in (1,-1)]; bx(P,X-2.6,X+2.6,yy-2.6,yy+2.6,30.5,33.4,'yel',.25); [beam(P,(X,yy,31),(X+i*5.6,yy+j*4.4,25.4),.22,'dsteel',6) for i in (1,-1) for j in (1,-1)]
    for x in (34,66): [(lattice(P,x,y,G,15,1.6,1.3,3,'rust',.24),bx(P,x-5,x+5,y-1.8,y+1.8,16,16.5,'belt',0)) for y in (-25,9)]; 
    [robot(P,x,y,G,(x+d,yy+(8.5 if y>yy else -8.5),9),15) for x,y,d in ((41,-23,3),(59,-23,-3),(41,7,3),(59,7,-3))]; [light(x,yy-14,26,14000) for x in (36,66)]; [worker(P,x,y,G,t) for x,y,t in ((34,-31,.3),(62,-31,2.9),(70,-22,1.4),(10,-58,2))]; plates(P,72,2,G,7)
    # reactor house: round, with two tiled roofs and the dome
    x,y,r=13,42,18; N=16; A,B_=rim(x,y,r+1.5,N),rim(x,y,r,N); prism(P,A,G,B_,16,'mortar',0); [rubble(P,q,seed=300+i) for i,q in enumerate(walls(A,G,B_,16))]; band(P,A,0,1.3,G,G+1.8,'lime2',.15); band(P,B_,-.5,1.4,15.8,17,'lime2',.08); q=rim(x,y,r-1.8,N); storey(P,q,17,29,4.4,3.4,2.2); gallery(P,rim(x,y,r+.6,N),17,29.2,1); teamband(P,q,27.4); brackets(P,q,29.8,3.4,gap=2.6,h=1.5,mat='wood'); tiled(P,rim(x,y,r+4.6,N),30.6,rim(x,y,r-4.4,N),37,soffit='wood',up=.7); q=rim(x,y,r-4.4,N); prism(P,q,36,q,44,'conc',.08); [bar(P,(*p,36.5),(*p,44),.55,'conc2') for p in q]; band(P,q,0,.9,43,44.4,'red',.08); tiled(P,rim(x,y,r-.2,N),45,rim(x,y,r-8,N),50,soffit='wood',up=.6)
    k_=r-7.6; P.lathe((x,y,49.5),(0,0,1),[(k_*.9*math.sin(t),max(k_*math.cos(t),.05)) for t in (PI/2*i/14 for i in range(15))],48,mat='conc'); [[bar(P,(x+(k_*math.cos(t)+.1)*math.cos(a_),y+(k_*math.cos(t)+.1)*math.sin(a_),49.5+k_*.9*math.sin(t)),(x+(k_*math.cos(t+.19)+.1)*math.cos(a_),y+(k_*math.cos(t+.19)+.1)*math.sin(a_),49.5+k_*.9*math.sin(t+.19)),.3,'conc2') for t in [.19*j for j in range(7)]] for a_ in [2*PI*i/12 for i in range(12)]]; cyl(P,x,y,49.5+k_*.9-.6,2.4,2.4,'steel',seg=20); cyl(P,x,y,51.5+k_*.9,1,5,'pipe',seg=14); STEAM.append(('steam',(x,y,56.5+k_*.9),.9,20,(.9,.9,.9)))
    cooling(P,58,40,18.5,58); turbines(P,-74,-12,24,58,14,41); pipes(P,[(-14,42,25),(-4,42,25)],4,1.0,legs=False); pipes(P,[(30,36,12),(40,36,12)],3,1.3,mats=('piper','pipe','piper')); emblem(P,(x,y-r-5,0),(0,-1,0),.01) if 0 else None
    front(P); switchyard(P,61,81,-60,-38,2); crates(P,-66,-40,G,2); crates(P,7,-36,G,5); [barrel(P,x_,y_,G,m) for x_,y_,m in ((16,-34,'yel'),(19,-34,'yel'),(17.5,-37,'yel'),(-62,-34,'green'))]; watch(P,-75,57,31,(.5,-1),130,5.2); container(P,76,24,G,PI/2,'sheetd',18)
    return P,[tank('overlord',(c,-52,G)),tank('type99',(c,-16,G)),tank('overlord',(X,yy,G+.3),PI,('CHASSIS',),'canvas'),tank('overlord',(X,yy,G+13),PI,('TURRET01','BARREL01'),'canvas')],CAM
ALL=dict(a=a,b=b,c=c)
if __name__=='__main__':
    import time; n,out,q,*views=sys.argv[sys.argv.index('--')+1:]; t=time.time(); bpy.ops.wm.read_factory_settings(use_empty=True); final=q=='final'; S=studio(*((1400,880) if final else (840,528)),16 if final else 6); mats=look(); [setattr(mats[k].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'],'default_value',v) for k,v in (('spark',14),('lit',2.2))]; P,cars,cams=ALL[n](); finish(P,mats); ground(mats,lambda x,y:X0-2<x<X1+2 and Y0-2<y<Y1+2)
    for v in cars:
        hot=v[0]=='hot'; o=list(park(v[1] if hot else v))
        for m in {m for _,x in o for m in x.data.materials if m} if hot else ():      # fresh from the furnace
            B=next((x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'),None)
            if B:
                N=m.node_tree.nodes; K=m.node_tree.links; g=N.new('ShaderNodeNewGeometry'); x=N.new('ShaderNodeTexNoise'); x.inputs['Scale'].default_value=.22; x.inputs['Detail'].default_value=5; K.new(g.outputs['Position'],x.inputs['Vector']); e=N.new('ShaderNodeValToRGB'); K.new(x.outputs[0],e.inputs[0]); w=e.color_ramp.elements; w[0].position,w[0].color=.38,(.07,.006,.001,1); w[1].position,w[1].color=.66,(1,.30,.03,1); w.new(.5).color=(.55,.07,.004,1); K.new(e.outputs[0],B.inputs['Emission Color']); B.inputs['Emission Strength'].default_value=.42
    for m in bpy.data.materials:
        if m.name.startswith('v_paint'): e=next(x for x in m.node_tree.nodes if x.type=='VALTORGB').color_ramp.elements; e[0].color=(.050,.060,.028,1); e[1].color=(.105,.118,.058,1); camo(m)
        elif m.name.split('.')[0] in ('v_canvas','v_bare'): [setattr(e,'color',(*(x*.7 for x in e.color[:3]),1)) for e in next(x for x in m.node_tree.nodes if x.type=='VALTORGB').color_ramp.elements]
    worn(S); volumes(S); print('BUILT',n,len(P.hi.faces),f'{time.time()-t:.0f}s',flush=True)
    if os.environ.get('CAM'): e=[float(q) for q in os.environ['CAM'].split(',')]; cams=dict(zoom=(e[:3],e[3:6],e[6]))
    for v in views or ([*cams] if 'zoom' in cams else ['hero']): shoot(S,*cams[v],os.path.join(out,f'{n}_{v}{"" if final else "_d"}.jpg')); print('SHOT',v,f'{time.time()-t:.0f}s',flush=True)
