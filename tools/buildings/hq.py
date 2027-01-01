"""Three ideas for the American command center, 1.2 times the size of the original (168 x 144 units).
blender -b --factory-startup --python hq.py -- <a|b|c> <out folder> <draft|final> [view...]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from real import *
def apron(P,pts,z=1.0,mat='slab',step=14,marks=True):
    """concrete floor of big plates with open joints; pts: list of (x0,x1,y0,y1)"""
    for x0,x1,y0,y1 in pts:
        bx(P,x0+.15,x1-.15,y0+.15,y1-.15,-1,z-.14,'conc2',0); nx,ny=max(1,round((x1-x0)/step)),max(1,round((y1-y0)/step)); r=random.Random(int(x0*7+y0))
        for i in range(nx):
            for j in range(ny): a,b=x0+(x1-x0)*i/nx,x0+(x1-x0)*(i+1)/nx; c,d=y0+(y1-y0)*j/ny,y0+(y1-y0)*(j+1)/ny; t=r.uniform(-.05,.05); bx(P,a+.07,b-.07,c+.07,d-.07,-.5,z+t,mat,.1)
def parapet(P,x0,x1,y0,y1,z,h=2.2,t=1.0,mat='conc',cap='steel'):
    for q in ((x0,x1,y0,y0+t),(x0,x1,y1-t,y1),(x0,x0+t,y0+t,y1-t),(x1-t,x1,y0+t,y1-t)): bx(P,*q,z,z+h,mat); bx(P,q[0]-.2,q[1]+.2,q[2]-.2,q[3]+.2,z+h,z+h+.25,cap,.05)
def stripes(P,x0,x1,y,z0,z1,d=-1,n=None):
    """yellow and black warning edge"""
    n=n or round((x1-x0)/1.4); w=(x1-x0)/n
    for i in range(n): P.loft([[(x0+w*i,y+e,z0),(x0+w*(i+1),y+e,z0),(x0+w*(i+1),y+e,z1),(x0+w*i,y+e,z1)] for e in (0,d*.06)],mat='yel' if i%2 else 'dsteel',bevel=0)
def rolldoor(P,x0,x1,y,z0,z1,d=-1):
    bx(P,x0,x1,y-.1,y+d*.25,z0,z1,'door',0); [bx(P,x-.7,x+.7,y-.2,y+d*.8,z0,z1+.8,'dsteel',.08) for x in (x0-.4,x1+.4)]; bx(P,x0-1.2,x1+1.2,y-.2,y+d*1.8,z1,z1+2.4,'steel',.25); bx(P,x0+.3,x1-.3,y+d*.2,y+d*.55,z0,z0+.7,'dsteel',.05); stripes(P,x0,x1,y+d*.56,z0+.05,z0+.65,d)
def crates(P,x,y,z,seed=1):
    r=random.Random(seed); box_(P,x,y,z,5,3.6,3.2,'green',r.uniform(-.2,.2)); box_(P,x+.4,y+.2,z+3.2,4.2,3,2.4,'tan',r.uniform(-.3,.3)); box_(P,x+6,y-.6,z,4.4,4.4,4,'tan',r.uniform(-.2,.2)); box_(P,x-5.4,y+.6,z,3.6,3,2.2,'green',r.uniform(-.4,.4))
def cabinets(P,x,y,z,n,d=-1): [(bx(P,x+2.3*i,x+2.3*i+2.1,y,y+d*1.5,z+.3,z+5,'tan' if i%3 else 'steel',.08),bx(P,x+2.3*i+1.6,x+2.3*i+1.8,y+d*1.5,y+d*1.7,z+2.4,z+3.1,'dsteel',0)) for i in range(n)]
def a():
    """A: the same plan as the original, grown up: long hall with a curved metal roof, big dish on a tower, hangar"""
    P=P_(); apron(P,[(-84,84,-46,72),(-36,30,-72,-46)]); G=1.0
    # main hall
    X0,X1,Y0,Y1=-36,24,-34,62; bx(P,X0,X1,Y0,Y1,G,21,'conc'); bx(P,X0-.7,X1+.7,Y0-.7,Y1+.7,G,4.2,'conc2',.4)
    for y in [Y0+6+14*i for i in range(7)]: [prism(P,rect(x-1.5*(k<0)-.6,x+1.5*(k>0)+.6,y-1.5,y+1.5),G,rect(x-.6,x+.6,y-1.3,y+1.3),20.6,'conc') for x,k in ((X0,-1),(X1,1))]
    for i in range(6): y=Y0+9.2+14*i; [(window(P,(X0,y+7.6),(X0,y),11.5,16,(-1,0),bars=2) if k<0 else window(P,(X1,y),(X1,y+7.6),11.5,16,(1,0),bars=2)) for k in (-1,1) if not (k>0 and 0<i<5)]
    bx(P,X0-1.6,X1+1.6,Y0-1.6,Y1+1.6,20.2,21.6,'team',.2); bx(P,X0-2.2,X1+2.2,Y0-2.2,Y1+2.2,21.6,22.6,'steel',.15)
    for s in (-1,1):                                          # curved roof over both long sides, open truss at the front end
        cx=-6+s*13; c=(cx,21.8); q=arc(cx,21.8,16.4,0 if s>0 else math.pi,math.pi/2,20); o=arc(cx,21.8,15.7,math.pi/2,0 if s>0 else math.pi,20); P.side(q+o,Y0-1,Y1+1,mat='sheet',smooth=True)
        for y in [Y0-1+14*i for i in range(8)]: q=arc(cx,21.8,16.75,0 if s>0 else math.pi,math.pi/2,20); o=arc(cx,21.8,16.3,math.pi/2,0 if s>0 else math.pi,20); P.side(q+o,max(y-.35,Y0-1.2),min(y+.35,Y1+1.2),mat='steel',smooth=True)
        for y in (Y0+.4,Y1-.4):
            A=[V((p[0],y,p[1])) for p in arc(cx,21.8,15.2,0 if s>0 else math.pi,math.pi/2,6)]; [bar(P,a,b,.34) for a,b in zip(A,A[1:])]; f=V((cx,y,22.4)); [bar(P,f,p,.26) for p in A[1:-1]]; bar(P,A[0],(cx,y,22.4),.3); bar(P,A[-1],(cx,y,22.4),.3); P.side(arc(cx,21.8,15.5,0 if s>0 else math.pi,math.pi/2,14)+[(cx,21.8)],y+(1.2 if y<0 else -1.5),y+(1.5 if y<0 else -1.2),mat='conc2',bevel=0)
    bx(P,-19.5,7.5,Y0,Y1,21,34.5,'conc'); bx(P,-18.4,6.4,Y0+1,Y1-1,34.5,34.9,'roof',0); parapet(P,-20,8,Y0-.6,Y1+.6,34.5,3.2,1.1)
    Z=34.9; [ac(P,0,y,Z,8,8,5,'white') for y in (34,22)]; ac(P,-13.5,-20,Z,7,5,4.2,'tan'); duct(P,[(-13.5,-17,Z+2.2),(-13.5,44,Z+2.2)],1.5); duct(P,[(-13.5,44,Z+2.2),(-4,44,Z+2.2),(-4,34,Z+2.2)],1.4); duct(P,[(-13.5,10,Z+1.6),(-4,10,Z+1.6)],1.1)
    bx(P,-3,5,-8,4,Z,Z+6,'conc'); bx(P,-3.5,5.5,-8.5,4.5,Z+6,Z+6.5,'steel'); mandoor(P,1,-8,Z); [bx(P,-9,-5,y,y+3.2,Z,Z+.9,'steel') for y in (-26,-20,50,55)]; [cyl(P,x,y,Z,.55,2.6,'steel',seg=14) for x,y in ((-6.5,16),(-6.5,19),(3,12),(4.8,12))]; [P.lathe((x,y,Z+2.6),(0,0,1),[(0,.9),(.3,1.0),(.8,.1)],14,mat='steel') for x,y in ((-6.5,16),(-6.5,19),(3,12),(4.8,12))]
    path(P,[(6.3,-30,Z+.5),(6.3,56,Z+.5)],.28,'steel'); path(P,[(5.6,-30,Z+.4),(5.6,15,Z+.4),(3,15,Z+.4)],.2,'rust')
    bx(P,-16,-4,50,59,Z,Z+5,'sheetd'); [whip(P,x,y,Z+5,h) for x,y,h in ((-14,52,24),(-6,57,17),(-14,58,20))]; beam(P,(-10,54,Z+5),(-10,54,Z+15),.3); [beam(P,(-10-w,54,Z+8+1.5*i),(-10+w,54,Z+8+1.5*i),.1,'dsteel',6) for i,w in enumerate((3.4,3,2.6,2.2,1.8))]
    # gatehouse
    bx(P,-22,-16,-50,Y0,G,17,'conc',0); bx(P,4,10,-50,Y0,G,17,'conc',0); bx(P,-22,10,-50,Y0,17,25,'conc',0); bx(P,-16,4,-47,Y0,G,17,'conc2',0); [bx(P,*q,-50.8,Y0,G,4.6,'conc2',.35) for q in ((-22.8,-15.9),(3.9,10.8))]; parapet(P,-22.4,10.4,-50.4,Y0-2.2,25,2.4); [prism(P,rect(x-2.6,x+2.6,-54.5,-49.5),G,rect(x-2,x+2,-51.6,-49.5),26.5,'conc',.3) for x in (-19.5,7.5)]
    
    for x0,x1 in ((-15.6,-6.15),(-5.85,3.6)):
        bx(P,x0,x1,-49.4,-48.4,G+.1,16.6,'steel',.15); [bx(P,x0+.5,x1-.5,-49.8,-49.3,z,z+1.0,'dsteel',.1) for z in (1.8,5.6,9.4,15)]; [bx(P,x,x+.8,-49.8,-49.3,1.5,16.2,'dsteel',.1) for x in (x0+.5,x1-1.3)]; bx(P,(x0+x1)/2-2.2,(x0+x1)/2+2.2,-49.75,-49.3,10.9,13.6,'glass',0); m=(x0+x1)/2; [P.lathe((m+q,-49.3,z),(0,-1,0),[(0,.45),(.9,.4)],14,mat='steel') for q in (-3,3) for z in (4.2,8.2)]
    stripes(P,-16,4,-50.05,17.05,18); bx(P,-17,5,-56,-49,19.6,20.2,'steel',.1); [bar(P,(x,-50,24),(x,-55.6,20.3),.16) for x in (-15.4,3.4)]; [walllamp(P,x,-50.1,18.9) for x in (-12,0)]; [louver(P,x-1.6,x+1.6,-51.8,15,20) for x in (-19.5,7.5)]; text('HQ 01',(-6,-50.55,23),3.0,'mark',(math.pi/2,0,0)); [flood(P,x,-49.8,27.4,4,(0,-1)) for x in (-20,8)]
    [bx(P,x-3,x+3,-60,-52,G,G+1.8,'conc',.3) for x in (-24.5,12.5)]; [bags(P,[(x,-62.5,G),(x+s*9,-62.5,G),(x+s*11,-58,G)],5) for x,s in ((12,1),(-24,-1))]
    # dish tower and the building under it
    bx(P,-74,X0,0,54,G,16,'conc',.25); bx(P,-74.5,X0,-.5,54.5,G,3.6,'conc2',.3); bx(P,-73,X0,1,53,16,16.3,'roof',0); parapet(P,-74.4,X0+1,-.4,54.4,16,2.2); [window(P,(x,0),(x+6.5,0),8,12.4,(0,-1),bars=1) for x in (-70,-60)]; mandoor(P,-45,0,G); louver(P,-53,-49.4,0,8,12.6); [window(P,(-74,y+6.5),(-74,y),8,12.4,(-1,0),bars=1) for y in (6,18,30,42)]
    ac(P,-64,40,16.3,9,6,4.4,'tan',2); ac(P,-50,42,16.3,6,5,4,'white'); duct(P,[(-58,40,17.8),(-40,40,17.8)],1.0); bx(P,-60,-52,18,26,16.3,18,'steel'); path(P,[(-70,4,17),(-70,48,17)],.3); whip(P,-71,50,18,26); whip(P,-40,50,18,16)
    bx(P,-76,-50,-34,-8,G,8,'conc',.4); parapet(P,-76.3,-49.7,-34.3,-7.7,8,1.4); lattice(P,-63,-21,8.2,26,6.6,4.4,4,'steel',.5); bx(P,-69,-57,-27,-15,34,35,'steel'); rail(P,[(-69,-27,35),(-57,-27,35),(-57,-15,35),(-69,-15,35)],3.6,closed=True); cyl(P,-63,-21,35,3.4,4,'white',2.8); bx(P,-65.4,-60.6,-23,-19,38,43,'steel',.3); dish(P,(-62,-25,45),17,(.10,-.80,.55)); ladder(P,-63,-27.4,8,34); mandoor(P,-56,-34,G); cabinets(P,-73,-34,G,5)
    # hangar
    cx,r=55,20; vault(P,cx,7,r,-10,56,.9,'sheetd',-.16,math.pi+.16,36); [vault(P,cx,7,r+.7,y-.5,y+.5,1.4,'steel',-.16,math.pi+.16,36) for y in (4,18,32,44)]; [vault(P,cx,7,r+1.5,y0,y1,3.2,'conc',-.2,math.pi+.2,36) for y0,y1 in ((-12,-8.6),(54.6,58))]; [bx(P,cx+k*(r+1)-2.2,cx+k*(r+1)+2.2,-13,-7.6,G,12,'conc',.3) for k in (1,-1)]; [bx(P,cx+k*(r+.4)-1.4,cx+k*(r+.4)+1.4,-8,56,G,4.4,'conc2',.3) for k in (1,-1)]
    P.side(arc(cx,7,r-1,.02,math.pi-.02,30)+[(cx-r+1,G),(cx+r-1,G)],-7.4,-7,mat='sheetd',bevel=0); rolldoor(P,cx-13,cx+13,-7.5,G,19); text('07',(cx,-12.15,26.9),2.6,'mark',(math.pi/2,0,0)); [walllamp(P,cx+k*9,-9.4,21.6) for k in (1,-1)]; P.side(arc(cx,7,r-1,0,math.pi,30),56,56.4,mat='sheetd',bevel=0)
    W=27.9; bx(P,cx-2.2,cx+2.2,-9,55,W,W+.25,'mesh',0); [bar(P,(cx+k*2.2,-9,W),(cx+k*2.2,55,W),.2) for k in (1,-1)]; [rail(P,[(cx+k*2.2,-9,W),(cx+k*2.2,55,W)],3.4) for k in (1,-1)]; [bar(P,(cx-2.2,y,W),(cx+2.2,y,W),.16) for y in range(-9,56,4)]; [(cyl(P,cx+k*11,y,21.5,1.5,3.6,'steel',seg=18),P.lathe((cx+k*11,y,25),(0,0,1),[(0,2.2),(.5,2.3),(1.4,.3)],18,mat='steel')) for k in (1,-1) for y in (10,38)]
    bx(P,X1,cx-r,16,30,9,17,'sheetd',.15); bx(P,X1,cx-r+2,15.4,30.6,17,17.7,'steel'); [bar(P,(x,y,G),(x,y,9),.5) for x in (29,34) for y in (17,29)]; window(P,(25.5,16),(33.5,16),11,15,(0,-1),bars=2); ac(P,29,34,G,6,5,4.6,'tan')
    # floor marks, cars, clutter
    [bx(P,x-.35,x+.35,-44,-14,G,G+.09,'marky',0) for x in (40,70)]; bx(P,40,70,-44.4,-43.7,G,G+.09,'marky',0); ringmark(P,(-6,-62,G+.06),6.4,.7,'mark'); star(P,(-6,-62,G+.06),(0,0,1),(0,1,0),5.2); [bx(P,x,x+5,-71.5,-71,G,G+.09,'marky',0) for x in range(-34,28,8)]; text('HQ',(55,-36,G+.1),7,'mark')
    fence(P,[(30,70,G),(82,70,G),(82,-20,G)]); fence(P,[(-38,70,G),(-82,70,G),(-82,-44,G),(-52,-44,G)]); flagpole(P,33,-52,0,42); [jersey(P,x,-49,0,10) for x in (-46,-57)]; [jersey(P,x,-49,0,10) for x in (76,)]; generator(P,73,6,G); [barrel(P,x,y,G,m) for x,y,m in ((29,-4,'green'),(32,-3,'green'),(30,-1,'rust'),(33,0,'tan'),(29.5,2,'green'))]; crates(P,33,-18,G,2); crates(P,-44,-12,G,4); [flood(P,x,y,G,26,a,3) for x,y,a in ((79,-22,(-1,-.6)),(-79,-40,(1,-.4)))]
    path(P,[(24.6,40,3),(24.6,40,18),(24.6,56,18)],.35,'steel'); path(P,[(-36.6,58,2),(-36.6,58,19)],.35,'rust')
    return P,[('humvee',(57,-30,G),-1.35)],dict(hero=((-3,-2,15),(112,-262,150),52),game=((0,-2,12),(0,-262,236),56))
BOLTS=True                                                   # the game version leaves them out: from far they are only dots
def b(P=None):
    """B: a hardened command bunker: thick sloping walls, flat radar faces, radome, blast door, helipad.
    P.g names the piece that the next shapes belong to; the game version is painted piece by piece (gameb.py)"""
    P=P or P_(); P.g='slab'; apron(P,[(-84,84,-66,72)],mat='slab'); G=1.0
    def block(x0,x1,y0,y1,z0,z1,i,nx,ny,rows=2,mat='conc',skip=()):
        """sloping block covered with thick cast plates; gives back its four walls (front, right, back, left)"""
        lo,hi=rect(x0,x1,y0,y1),rect(x0,x1,y0,y1,i); prism(P,lo,z0,hi,z1,'conc2',.3); W=[((*lo[k],z0),(*lo[(k+1)%4],z0),(*hi[(k+1)%4],z1),(*hi[k],z1)) for k in range(4)]
        for k,q in enumerate(W):
            n=nx if k%2==0 else ny
            for a_ in range(n):
                for b_ in range(rows):
                    if (k,a_,b_) not in skip: plate(P,q,a_/n+.0025,(a_+1)/n-.0025,b_/rows+.006,(b_+1)/rows-.006,-.3,.75,mat,.16); BOLTS and [plate(P,q,(a_+u)/n-.25/(50),(a_+u)/n+.25/(50),(b_+v)/rows-.012,(b_+v)/rows+.012,.7,.79,'dsteel',0) for u in (.16,.84) for v in (.16,.84)]
        return W
    def slit(q,u0,u1,v0,v1): plate(P,q,u0,u1,v0,v1,.5,.9,'black',0); plate(P,q,u0+.002,u1-.002,v0+.008,v1-.012,.85,.95,'glass',0); plate(P,q,u0-.01,u1+.01,v1,v1+.07,.4,2.6,'steel',.12); plate(P,q,u0-.01,u1+.01,v0-.06,v0,.4,1.5,'conc',.12); [plate(P,q,u-.004,u+.004,v0,v1+.05,.4,2.2,'steel',.05) for u in (u0-.006,u1+.006)]
    P.g='main'; W=block(-62,32,-34,58,G,21,8,8,8); bx(P,-63,33,-35,59,G-.2,G+1.6,'conc2',.3)
    [slit(W[0],u,u+.085,.56,.72) for u in (.04,.165,.75,.875)]; [slit(W[1],u,u+.085,.56,.72) for u in (.06,.20)]; [slit(W[3],u,u+.085,.56,.72) for u in (.08,.24,.40,.60,.76)]
    bx(P,-53.6,23.6,-25.6,49.6,20.9,21.4,'roof',0); parapet(P,-54.4,24.4,-26.4,50.4,21,2.3,1.3); Z=21.4; rail(P,[(-53,-25,23.5),(23,-25,23.5)],2.6)
    P.g='tower'; T=block(-44,6,-8,44,Z,39,6,4,4,2); bx(P,-44.6,6.6,-8.6,44.6,Z,Z+1.4,'team',.15); bx(P,-37.6,-.4,-1.6,37.6,39,39.4,'roof',0); parapet(P,-38.4,.4,-2.4,38.4,39,2.2,1.2); Y_=39.4
    for q,(u0,u1) in ((T[0],(.27,.73)),(T[1],(.27,.73))):           # flat radar faces
        plate(P,q,u0,u1,.16,.90,.6,1.5,'steel',.2); plate(P,q,u0+.02,u1-.02,.20,.86,1.4,1.7,'dsteel',0); n=15
        for i in range(n):
            for j in range(9): a_=u0+.03+(u1-u0-.06)*i/n; c_=.22+.62*j/9; plate(P,q,a_+.002,a_+(u1-u0-.06)/n-.002,c_+.008,c_+.61/9-.008,1.65,1.85,'pv',0)
    [slit(T[0],u,u+.14,.50,.72) for u in (.06,.80)]; P.g='radome'; radome(P,(-20,24,Y_+10.5),12.5); cyl(P,-20,24,Y_,8.5,5.5,'conc'); cyl(P,-20,24,Y_+5.2,10.2,.8,'steel'); rail(P,[(-20+10*math.cos(t),24+10*math.sin(t),Y_+6) for t in (2*math.pi*i/14 for i in range(15))],3)
    P.g='roof'; ac(P,-32,4,Y_,7,6,4.6,'tan'); ac(P,-7,8,Y_,8,6,4.6,'white',2); bx(P,-22,-14,0,7,Y_,Y_+6,'conc'); mandoor(P,-18,0,Y_); duct(P,[(-32,8,Y_+1.8),(-32,16,Y_+1.8)],1.1); [whip(P,x,y,Y_,h) for x,y,h in ((-35,35,26),(-4,35,30),(-3,30,20))]; P.g='thin'; lattice(P,-33,30,Y_,24,2.0,1.0,5,'steel',.22); [beam(P,(-33-w,30,Y_+z),(-33+w,30,Y_+z),.12,'dsteel',6) for w,z in ((3,23),(2.4,20.5),(3,18))]
    P.g='roof'; ac(P,14,40,Z,9,7,5,'tan',2); ac(P,14,28,Z,7,6,4.6,'white'); duct(P,[(14,24,Z+1.8),(14,8,Z+1.8),(7,8,Z+1.8)],1.4); ac(P,-49,8,Z,5,9,4.6,'tan'); P.g='dish'; dish(P,(15,-13,Z+10),7.5,(.35,-.70,.62)); P.g='roof'; cyl(P,15,-12.4,Z,1.3,7.5,'steel',seg=20); bx(P,12,18,-15,-9,Z,Z+1.2,'conc'); dish(P,(-49,-14,Z+6),4.6,(-.3,-.75,.58)); cyl(P,-49,-13.6,Z,.8,4.6,'steel',seg=16); path(P,[(-51.5,20,Z+.6),(-51.5,46,Z+.6),(10,46,Z+.6)],.35,'steel'); [bx(P,x,x+4,y,y+4,Z,Z+1,'steel') for x,y in ((-49,30),(-49,38),(18,0))]
    # blast door between two wing walls
    c=-15; P.g='entry'
    for k in (1,-1): P.loft([[(c+k*13,-62,G),(c+k*17,-62,G),(c+k*17,-24,G),(c+k*13,-24,G)],[(c+k*13,-61,8),(c+k*16,-61,8),(c+k*16,-24,24),(c+k*13,-24,24)]],mat='conc',bevel=.3); stripes(P,c+k*15-1.9,c+k*15+1.9,-62.1,2,6.6)
    bx(P,c-13,c+13,-36,-22,18.6,26,'conc',.35); bx(P,c-13.3,c+13.3,-36.6,-35.6,21.4,23.2,'team',.1); bx(P,c-13,c+13,-32,-26,G,18.6,'conc2',0); bx(P,c-12.2,c+12.2,-33.4,-32,G,18.4,'dsteel',.1)
    for x0,x1 in ((c-11.8,c-.15),(c+.15,c+11.8)):
        bx(P,x0,x1,-34.6,-33.2,G+.2,18,'steel',.25); [bx(P,x0+.6,x1-.6,-35.3,-34.5,z,z+1.5,'pv',.15) for z in (2,6.8,11.6,16)]; [bx(P,x,x+1.2,-35.3,-34.5,1.6,17.6,'pv',.15) for x in (x0+.6,x1-1.8)]; m=(x0+x1)/2; hoop(P,(m,-34.6,9.6),(0,-1,0),[(0,2.1),(.6,2.1),(.6,1.5),(0,1.5)],28,'dsteel'); [bar(P,(m,-35.1,9.6),(m+2*math.cos(t),-35.1,9.6+2*math.sin(t)),.16) for t in (.5,2.6,4.7)]
    stripes(P,c-12,c+12,-36.05,18.6,19.6); [walllamp(P,c+k*9,-36,20.6) for k in (1,-1)]; text('COMMAND',(c,-36.1,24.5),2.2,'mark',(math.pi/2,0,0)); rail(P,[(c-13,-36,26),(c+13,-36,26)],3.2); [flood(P,c+k*12,-34,26,4) for k in (1,-1)]
    # garage; on its roof the helipad, so the way out of the door stays open. The door is high enough for the game's bulldozer
    P.g='garage'; g=23.5; block(38,82,10,64,G,g,5,4,4,2,skip=[(0,a_,b_) for a_ in range(4) for b_ in range(2)]); bx(P,38.5,81.5,9.2,16,20,g+.6,'conc',.35); [bx(P,x0,x1,8.8,16,G,21.6,'conc',.35) for x0,x1 in ((38.5,45.5),(74.5,81.5))]; bx(P,45.5,74.5,13,15,G,20,'black',0); [bx(P,x-.7,x+.7,11.4,12.4,G,18.4,'dsteel',.08) for x in (46.1,73.9)]; bx(P,45.3,74.7,9.8,11.8,17.6,20,'steel',.25); bx(P,43.5,76.5,15.5,58.5,g,g+.4,'roof',0); parapet(P,42.6,77.4,14.6,59.4,g,1.8,1.2); text('07',(60,9.1,22.2),2.4,'mark',(math.pi/2,0,0))
    P.g='door'; bx(P,46.5,73.5,11.35,11.7,G,17.6,'door',0); stripes(P,46.5,73.5,11.34,G+.05,G+.7)
    P.g='pad'; hx,hy=60,37; o=lambda r_:[(hx+r_*math.cos(t),hy+r_*math.sin(t)) for t in (math.pi/4*(i+.5) for i in range(8))]; prism(P,o(19),g+.2,o(21.5),g+2.4,'conc',.3); prism(P,o(23),g+2.4,o(23),g+3.4,'steel',.15); prism(P,o(22.2),g+3.4,o(22.2),g+3.6,'tarmac',0); H=g+3.6; ringmark(P,(hx,hy,H),17.5,.9,'marky'); ringmark(P,(hx,hy,H),10.5,.6,'mark')
    for q in ((-5.2,-3.6,-6.5,6.5),(3.6,5.2,-6.5,6.5),(-3.6,3.6,-.8,.8)): bx(P,hx+q[0],hx+q[1],hy+q[2],hy+q[3],H-.05,H+.05,'mark',0)
    Q=o(22.8); [(cyl(P,*(Q[i][j]+(Q[(i+1)%8][j]-Q[i][j])*u for j in (0,1)),H-.1,.4,.6,'lamp',seg=10)) for i in range(8) for u in (.2,.8)]; E_=o(26.5); P.g='net'; [P.add([(*Q[i],H-.6),(*Q[(i+1)%8],H-.6),(*E_[(i+1)%8],H+.7),(*E_[i],H+.7)],[[0,1,2,3]],mat='mesh',bevel=0) for i in range(8) if i!=3]; [beam(P,(*Q[i],H-.6),(*E_[i],H+.7),.16) for i in range(8)]; [beam(P,(*E_[i],H+.7),(*E_[(i+1)%8],H+.7),.14) for i in range(8) if i!=3]
    P.g='bridge'; bx(P,18,39.5,34,38,H-.8,H-.2,'steel',.1); [rail(P,[(18.5,y,H-.2),(38.5,y,H-.2)],3.6) for y in (34,38)]; [bar(P,(31,y,G),(31,y,H-.8),.4) for y in (34.5,37.5)]; stairs(P,18.4,22.4,26,Z,34,H-.2)
    P.g='slab'; [bx(P,x-.35,x+.35,-58,-8,G,G+.1,'marky',0) for x in (46,74)]; star(P,(60,-44,G+.05),(0,0,1),(0,1,0),5); ringmark(P,(60,-44,G+.05),6.2,.7); P.g='yard'; jersey(P,36,-63.5,0,10); whip(P,76,58,g+.4,22); ac(P,34.5,20,G,6,8,5,'tan')
    P.g='hesco'; hesco(P,(-80,-44,G),(-80,68,G),9,7); hesco(P,(-76,68,G),(34,68,G),9,7); P.g='twall'; [twall(P,x,-61) for x in range(-80,-49,6)]; P.g='yard'; bags(P,[(8,-64,G),(18,-64,G),(22,-58,G),(22,-50,G)],5); generator(P,-70,30,G); generator(P,-70,14,G); container(P,-71,-22,G,math.pi/2,'sheett'); crates(P,14,-42,G,3); [barrel(P,x,y,G,m) for x,y,m in ((24,-40,'green'),(27,-39,'rust'),(25,-37,'green'))]; flagpole(P,26,-44,G,44); [flood(P,x,y,G,27,a_,3) for x,y,a_ in ((-76,-52,(1,-.3)),(35,-8,(.6,-1)))]; P.g='main'; path(P,[(-63.2,-20,2.4),(-63.2,50,2.4)],.4,'rust'); P.g='slab'; [bx(P,x,x+5,-65.6,-65.1,G,G+.09,'marky',0) for x in range(-48,30,8)]
    return P,[('humvee',(60,-18,G),-1.57)],dict(hero=((-2,-2,12),(112,-262,150),52),game=((0,-2,12),(0,-262,236),56))
def c():
    """C: a present-day base: three floors of panels and glass, control tower, wide hangar, solar panels"""
    P=P_(); apron(P,[(-84,84,-66,72)]); G=1.0; X0,X1,Y0,Y1=-60,16,-16,56
    bx(P,X0,X1,Y0,Y1,G,13,'conc',.25); bx(P,X0-.5,X1+.5,Y0-.5,Y1+.5,G,3.4,'conc2',.25); bx(P,X0-1.6,X1+1.6,Y0-1.6,Y1+1.6,13,14.2,'steel',.12)
    for z0 in (14.2,25):
        bx(P,X0+.4,X1-.4,Y0+.4,Y1-.4,z0,z0+10.2,'dsteel',0)
        for a_,b_,o in (((X0,Y0),(X1,Y0),(0,-1)),((X1,Y0),(X1,Y1),(1,0)),((X0,Y1),(X0,Y0),(-1,0)),((X1,Y1),(X0,Y1),(0,1))):   # panels below and above, a band of windows between
            A,B_=V((*a_,0)),V((*b_,0)); d=(B_-A).normalized(); L=(B_-A).length; O_=V((*o,0)); W_=lambda t0,t1,h0,h1,e0,e1,m,bv=.05:P.loft([[A+d*t+O_*e+V((0,0,h)) for t,h in ((t0,h0),(t1,h0),(t1,h1),(t0,h1))] for e in (e0,e1)],mat=m,bevel=bv); n=round(L/9)
            for i in range(n): u,v=L*i/n,L*(i+1)/n; W_(u+.08,v-.08,z0+.05,z0+3.3,-.3,.5,'pv'); W_(u+.08,v-.08,z0+7.7,z0+10.1,-.3,.5,'pv'); W_(u+.35,v-.35,z0+3.5,z0+7.5,-.3,.0,'glass',0); W_(u-.18,u+.18,z0+3.3,z0+7.7,-.3,.9,'steel'); W_((u+v)/2-.1,(u+v)/2+.1,z0+3.5,z0+7.5,-.3,.15,'dsteel',0)
            W_(-.9,L+.9,z0+7.6,z0+7.95,.3,2.3,'steel'); W_(-.6,L+.6,z0+10.1,z0+10.8,-.3,1.0,'team' if z0>20 else 'steel')
    [bx(P,x-.9,x+.9,y-.9,y+.9,G,35.8,'steel',.15) for x in (X0,X1) for y in (Y0,Y1)]; [window(P,(x,Y0),(x+7,Y0),6,10.8,(0,-1),bars=1) for x in (-34,-22)]; [window(P,(X1,y),(X1,y+7),6,10.8,(1,0),bars=1) for y in (-10,4,18)]; louver(P,8,13,Y0,5,11); mandoor(P,3,Y0,G)
    Z=35.9; bx(P,X0+.5,X1-.5,Y0+.5,Y1-.5,35.2,Z,'roof',0); parapet(P,X0-.3,X1+.3,Y0-.3,Y1+.3,35.4,2.6,1)
    for j in range(3):
        for i in range(3): x,y=-34+13*i,-4+11*j; P.loft([[(x+a_,y-3.2,Z+1.0+h),(x+a_,y+3.2,Z+4.0+h)]+[(x+a_,y+3.2,Z+4.25+h),(x+a_,y-3.2,Z+1.25+h)] for a_,h in ((0,0),(11.6,0))],mat='solar',bevel=0); [bar(P,(x+a_,y+2.6,Z),(x+a_,y+2.6,Z+3.7),.16) for a_ in (1,10.6)]; [bar(P,(x+a_,y-3.0,Z),(x+a_,y-3.0,Z+1.1),.16) for a_ in (1,10.6)]; [bar(P,(x-.1,y-3.25,Z+1.1),(x+11.7,y-3.25,Z+1.1),.14),bar(P,(x-.1,y+3.25,Z+4.1),(x+11.7,y+3.25,Z+4.1),.14)]
    [ac(P,x,48,Z,9,7,5.2,m,2) for x,m in ((-46,'white'),(-34,'tan'))]; ac(P,-14,47,Z,8,8,5,'white'); duct(P,[(-46,43,Z+1.8),(-46,36,Z+1.8),(-52,36,Z+1.8)],1.3); duct(P,[(-29,48,Z+2),(-18,48,Z+2)],1.2); bx(P,-4,8,36,50,Z,Z+8,'sheett',.15); bx(P,-4.5,8.5,35.5,50.5,Z+8,Z+8.5,'steel'); mandoor(P,1,36,Z); dish(P,(9,24,Z+9.5),7,(.3,-.72,.62)); cyl(P,9,24.6,Z,1.1,7,'steel',seg=18); [whip(P,x,y,Z+8.5,h) for x,y,h in ((-2,48,22),(6,48,27))]; [cyl(P,x,y,Z,.55,2.4,'steel',seg=12) for x,y in ((-52,20),(-52,24),(10,2))]; path(P,[(-56,4,Z+.5),(-56,50,Z+.5)],.3)
    # tower
    tx,ty,s_=-66,-22,8; bx(P,tx-s_,tx+s_,ty-s_,ty+s_,G,50,'conc',.35); bx(P,tx-s_-.6,tx+s_+.6,ty-s_-.6,ty+s_+.6,G,4,'conc2',.3); [bx(P,tx-s_-.3,tx+s_+.3,ty-s_-.3,ty+s_+.3,z,z+.7,'conc2',.12) for z in (17,33)]; [window(P,(tx-2,ty-s_),(tx+2,ty-s_),z,z+6,(0,-1),bars=0) for z in (20,36)]; [window(P,(tx+s_,ty-2),(tx+s_,ty+2),z,z+6,(1,0),bars=0) for z in (24,40)]; mandoor(P,tx,ty-s_,G); text('TWR',(tx+4.6,ty-s_-.05,46),2.6,'mark',(math.pi/2,0,0)); ladder(P,tx-5.5,ty-s_,G,49)
    o=lambda r_:[(tx+r_*math.cos(t),ty+r_*math.sin(t)) for t in (math.pi/4*(i+.5) for i in range(8))]; prism(P,o(9.5),47.5,o(13.5),51,'conc',.25); prism(P,o(14.4),51,o(14.4),51.6,'steel',.1); q=o(14.2); rail(P,[(*p,51.6) for p in q],3.6,closed=True); prism(P,o(10.2),51.6,o(10.3),54.4,'pv',.15); prism(P,o(10.0),54.4,o(12.0),61.4,'glass',0); A,B_=o(10.15),o(12.15); [bar(P,(*A[i],54.4),(*B_[i],61.4),.34) for i in range(8)]; [bar(P,tuple((A[i][j]+A[(i+1)%8][j])/2 for j in (0,1))+(54.4,),tuple((B_[i][j]+B_[(i+1)%8][j])/2 for j in (0,1))+(61.4,),.16,'dsteel') for i in range(8)]; prism(P,o(13.6),61.4,o(13.6),62.8,'team',.2); prism(P,o(13.2),62.8,o(11),64.2,'roof',.15)
    cyl(P,tx,ty,64,1.4,3.4,'white',seg=18); bx(P,tx-7,tx+7,ty-1,ty+1.2,67.4,69.8,'white',.2); bx(P,tx-6.8,tx+6.8,ty-1.15,ty-.95,67.7,69.5,'dsteel',0); [whip(P,tx+a_,ty+b_,64,h) for a_,b_,h in ((6,5,18),(-6,5,24),(-7,-3,13))]; radome(P,(tx+6.6,ty-3.2,66.2),2.3)
    # entrance
    bx(P,-48,-36,-22,Y0,G,11.6,'dsteel',0); [bx(P,-47.6+3*i,-44.9+3*i,-22.3,-21.9,G+.3,11.2,'glass',0) for i in range(4)]; [bx(P,x-.2,x+.2,-22.6,-21.8,G,11.6,'steel') for x in (-48,-45,-42,-39,-36)]; bx(P,-51,-33,-31,Y0,11.6,12.8,'steel',.2); bx(P,-51.1,-32.9,-31.2,-30.9,11.7,12.7,'team',0); [cyl(P,x,-29.5,G,.55,10.6,'steel',seg=16) for x in (-49.5,-34.5)]; text('OPERATIONS',(-42,-31.25,14.2),2.3,'mark',(math.pi/2,0,0)); [bx(P,-52,-32,-36+1.2*i,-22,G+.0,G+.35*(i+1),'conc') for i in range(3)]; [walllamp(P,x,-31,11.6) for x in (-48,-36)]
    stairs(P,18.6,22.6,2,G,20,14.2); bx(P,16,23,20,26,13.8,14.2,'steel'); stairs(P,18.6,22.6,26,14.2,42,25); bx(P,16,23,42,48,24.6,25,'steel'); rail(P,[(23,20,14.2),(23,26,14.2)],3.8); rail(P,[(23,42,25),(23,48,25),(16.5,48,25)],3.8); [bar(P,(22.6,y,G),(22.6,y,z),.3) for y,z in ((20,14),(26,14),(42,25),(48,25))]
    # hangar with a low roof
    hx0,hx1,hy0,hy1=29,82,2,62; m=(hx0+hx1)/2; [bx(P,x-.5,x+.5,hy0,hy1,G,19,'sheett',0) for x in (hx0+.5,hx1-.5)]; bx(P,hx0,hx1,hy1-1,hy1,G,19,'sheett',0); P.side([(hx0,19),(m,26.5),(hx1,19)],hy0+.3,hy0+1,mat='sheett',bevel=0); P.side([(hx0,19),(m,26.5),(hx1,19)],hy1-1,hy1,mat='sheett',bevel=0); [bx(P,x0,x1,hy0-.2,hy0+1,G,19,'sheett',0) for x0,x1 in ((hx0,hx0+5),(hx1-5,hx1))]; [bx(P,x-.6,x+.6,hy0-.5,hy1+.5,G,4,'conc2',.2) for x in (hx0,hx1)]
    for x0,x1,h0,h1 in ((hx0-2,m,18.6,27),(m,hx1+2,27,18.6)):
        P.side([(x0,h0),(x1,h1),(x1,h1+.6),(x0,h0+.6)],hy0-4,hy1+2,mat='sheet',bevel=0); [P.side([(x0,h0+.55),(x1,h1+.55),(x1,h1+.95),(x0,h0+.95)],y,y+.5,mat='steel',bevel=0) for y in range(-2,65,11)]; [P.side([(x0+(x1-x0)*u,h0+(h1-h0)*u+.62),(x0+(x1-x0)*(u+.3),h0+(h1-h0)*(u+.3)+.62),(x0+(x1-x0)*(u+.3),h0+(h1-h0)*(u+.3)+.85),(x0+(x1-x0)*u,h0+(h1-h0)*u+.85)],y,y+6,mat='dishw',bevel=0) for y in (12,34) for u in (.35,)]
    bx(P,m-1.3,m+1.3,hy0-4,hy1+2,27.3,28.3,'steel',.2); [(bx(P,m-2,m+2,y-3,y+3,28,30.4,'steel',.2),louver(P,m-1.6,m+1.6,y-3,28.5,30)) for y in (18,44)]; [bar(P,(x0,hy0-3.6,18.9),(m,hy0-3.6,26.9),.4) for x0 in (hx0-2,hx1+2)]; bar(P,(hx0-2,hy0-3.6,18.9),(hx1+2,hy0-3.6,18.9),.4); [bar(P,(m+k*w,hy0-3.6,18.9),(m+k*w,hy0-3.6,26.9-8*w/28.5),.22) for k in (1,-1) for w in (0,7,14,21)]; [bar(P,(x,hy0-3.6,G),(x,hy0-3.6,18.9),.5) for x in (hx0+1,hx1-1)]
    D=[(hx0+5+(hx1-hx0-10)*i/6,hx0+5+(hx1-hx0-10)*(i+1)/6) for i in range(6)]; [(bx(P,u+.1,v-.1,hy0+(.1 if i%2 else -.5),hy0+(.5 if i%2 else -.1),G+.2,18.6,'door',0),bx(P,u+1.2,v-1.2,hy0+(.05 if i%2 else -.6),hy0+.4,13,16.4,'glass',0),[bx(P,x-.25,x+.25,hy0+(0 if i%2 else -.62),hy0+.4,G+.2,18.6,'steel',0) for x in (u+.3,v-.3)]) for i,(u,v) in enumerate(D)]; stripes(P,hx0+5,hx1-5,hy0-.63,G+.3,G+1.3); text('07',(m,hy0-.1,22),3.4,'mark',(math.pi/2,0,0)); [walllamp(P,x,hy0-4,18.2) for x in (38,55.5,73)]
    container(P,-71,46,G,math.pi/2,'sheett'); container(P,-71,46,G+10.2,math.pi/2,'sheetd'); container(P,-71,18,G,math.pi/2,'sheetd'); ac(P,-71,12,G+10.2,6,5,4,'tan'); dish(P,(-71,25,G+17),5.5,(-.35,-.68,.62)); cyl(P,-71,25.4,G+10.2,.8,5,'steel',seg=14)
    fence(P,[(28,70,G),(-82,70,G),(-82,-36,G)]); fence(P,[(82,70,G),(26,70,G)]); [jersey(P,x,-63,0,10) for x in (-76,-64,-52,76)]; generator(P,10,-25,G) ; crates(P,24,-38,G,6); [barrel(P,x,y,G,m_) for x,y,m_ in ((24,-8,'green'),(26.6,-7,'tan'),(25,-4.5,'rust'))]; flagpole(P,-18,-40,G,46); [flood(P,x,y,G,27,a_,3) for x,y,a_ in ((79,-30,(-1,-.5)),(24,-20,(1,-.6)))]; bags(P,[(-16,-64,G),(-6,-64,G),(-3,-58,G)],5)
    bx(P,2,9,-60,-53,G,G+9,'pv',.15); bx(P,1,10,-61,-52,G+9,G+9.8,'steel',.15); window(P,(3,-60),(8,-60),G+4,G+8,(0,-1),sill=False); window(P,(9,-59),(9,-54),G+4,G+8,(1,0),sill=False); cyl(P,12,-62,G,.6,4.4,'yel',seg=14); beam(P,(11,-62,G+3.8),(34,-62,G+3.8),.28,'white',8); [beam(P,(11+23*i/8+.6,-62,G+3.8),(11+23*(i+.5)/8+.6,-62,G+3.8),.31,'rust',8) for i in range(8)]
    [bx(P,x-.35,x+.35,-46,-4,G,G+.1,'marky',0) for x in (39,72)]; bx(P,39,72,-46.4,-45.7,G,G+.1,'marky',0); [bx(P,x-.25,x+.25,-52,-38,G,G+.1,'mark',0) for x in (-78,-66,-54,-42,-30)]; star(P,(55.5,-38,G+.05),(0,0,1),(0,1,0),4.5); ringmark(P,(55.5,-38,G+.05),5.6,.6)
    return P,[('humvee',(-60,-45,G),-1.57),('crusader',(56,-18,G),-1.57)],dict(hero=((-2,-2,20),(112,-272,160),52),game=((0,-2,16),(0,-272,246),55))
ALL=dict(a=a,b=b,c=c)
if __name__=='__main__':
    import time; n,out,q,*views=sys.argv[sys.argv.index('--')+1:]; t=time.time(); bpy.ops.wm.read_factory_settings(use_empty=True); final=q=='final'; S=studio(*((1400,880) if final else (900,565)),24 if final else 10); mats=look(); P,cars,cams=ALL[n](); finish(P,mats); ground(mats,lambda x,y:-86<x<86 and -74<y<74)
    for v in cars: list(park(vehicle(*v)))
    print('BUILT',n,len(P.hi.faces),f'{time.time()-t:.0f}s',flush=True)
    if os.environ.get('CAM'): e=[float(q) for q in os.environ['CAM'].split(',')]; cams=dict(zoom=(e[:3],e[3:6],e[6]))
    for v in views or cams: shoot(S,*cams[v],os.path.join(out,f'{n}_{v}{"" if final else "_d"}.jpg')); print('SHOT',v,f'{time.time()-t:.0f}s',flush=True)
