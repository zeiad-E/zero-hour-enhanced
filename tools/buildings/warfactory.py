"""Three ideas for the American war factory that show how a tank is made, about 1.25 times the size of the original (148 x 142 units). The tanks drive
out to -y, left of the middle. In the game the factory is seen from the front left.
blender -b --factory-startup --python warfactory.py -- <a|b|c> <out folder> <draft|final> [view...]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from barracks import *; import real
M.update(spark=('emit',(150,205,255),(150,205,255),.5,0),robot=('metal',(206,112,26),(176,92,20),.45,.1),belt=('metal',(58,60,62),(44,46,48),.6,.3)); kit.MATS[:]=list(M)
X0,X1,Y0,Y1=-74,74,-82,60; TANK=('CHASSIS','TURRET','BARREL01'); _T={}
def tank(at,ang=-PI/2,parts=TANK,look='paint'):
    """our own Crusader, whole or in parts; look: paint, bare (steel) or canvas (green primer)"""
    if not _T: _T['v']=vehicle('crusader',(0,0,0),0)
    p,names=_T['v'][:2]; return {k:p[k] for k in parts},[look if n=='paint' or (look!='paint' and n=='red') else n for n in names],at,ang
# --- machines of the line
def robot(P,x,y,z,to,h=9,spark=True):
    """welding robot: turning base, two arms, the tool ends at `to`"""
    a,b=V((x,y,z)),V(to); cyl(P,x,y,z,2.0,1.4,'dsteel',seg=20); cyl(P,x,y,z+1.4,1.5,2.0,'robot',1.2,seg=20); s=a+V((0,0,3.6)); e=s.lerp(b,.42); e.z=z+h+1.5; d=(b-e).normalized(); t=b-d*1.6
    bar(P,s,e,1.5,'robot'); bar(P,e,t,1.0,'robot'); [P.lathe(q-V((0,1.1,0)),(0,1,0),[(0,r),(2.2,r)],16,mat='dsteel') for q,r in ((s,1.15),(e,1.0))]; beam(P,t,b,.28,'steel',8); path(P,[s+V((-.6,.7,.6)),e+V((-.9,.5,1.0)),t+V((0,.4,.7))],.17,'black')
    if spark: [P.add([b,b+V((math.cos(q)*r,math.sin(q)*r*.7,r*.9-.3)),b+V((math.cos(q+.12)*r,math.sin(q+.12)*r*.7,r*.9-.2))],[[0,1,2]],mat='spark',bevel=0) for q,r in ((i*1.05,1.0+.9*(i%3)) for i in range(6))]; P.lathe(b-V((0,0,.35)),(0,0,1),[(0,.05),(.35,.5),(.7,.05)],10,mat='spark')
def belt(P,a,b,c,w=21,axis='x',z=G):
    """floor conveyor from a to b around c: side rails, moving plates, warning edges"""
    f=(lambda u0,u1,v0,v1,z0,z1,m,bv=.05:bx(P,u0,u1,c+v0,c+v1,z0,z1,m,bv)) if axis=='x' else (lambda u0,u1,v0,v1,z0,z1,m,bv=.05:bx(P,c+v0,c+v1,u0,u1,z0,z1,m,bv)); h=w/2; n=round((b-a)/3.2)
    f(a,b,-h,h,z-.3,z+.5,'black',0); [f(a+(b-a)*i/n+.12,a+(b-a)*(i+1)/n-.12,-h+1.2,h-1.2,z+.3,z+.9,'belt') for i in range(n)]; [f(a,b,k*h-.6,k*h+.6,z-.2,z+1.3,'steel',.15) for k in (1,-1)]; m=round((b-a)/2.4); [f(a+(b-a)*i/m,a+(b-a)*(i+.5)/m,k*(h+1.3)-.5,k*(h+1.3)+.5,z,z+.1,'yel',0) for i in range(m) for k in (1,-1)]
def truss(P,a,b,h=3,n=8,w=.45,mat='steel'):
    a,b=V(a),V(b); u=V((0,0,h)); q=[a.lerp(b,i/n) for i in range(n+1)]; bar(P,a,b,w,mat); bar(P,a+u,b+u,w,mat); [bar(P,p,p+u,w*.6,mat) for p in q]; [bar(P,q[i]+(u if i%2 else u*0),q[i+1]+(u*0 if i%2 else u),w*.6,mat) for i in range(n)]
def crane(P,x,y0,y1,z,at,drop,load=3.2):
    """overhead crane on rails that run along x: double girder, trolley, hook with four chains down to z=drop"""
    for k in (1,-1): bx(P,x+k*2.2-.6,x+k*2.2+.6,y0,y1,z,z+2.4,'yel',.12); bx(P,x+k*2.2-.75,x+k*2.2+.75,y0,y1,z+2.4,z+2.7,'dsteel',0)
    [bx(P,x-4.4,x+4.4,y-.9,y+.9,z-1.2,z+.2,'dsteel',.15) for y in (y0,y1)]; stripes(P,x-2.8,x+2.8,y0-.05,z+.2,z+2.2); bx(P,x-3.4,x+3.4,at-2.4,at+2.4,z+2.7,z+5.2,'steel',.25); cyl(P,x-1.2,at-1.0,z+5.2,.9,1,'dsteel',seg=14)
    [beam(P,(x+i*.7,at+j*.7,z+2.5),(x+i*.7,at+j*.7,drop+7),.12,'dsteel',6) for i in (1,-1) for j in (1,-1)]; bx(P,x-1.3,x+1.3,at-1.3,at+1.3,drop+5.4,drop+7.2,'yel',.2); [beam(P,(x,at,drop+5.5),(x+i*load,at+j*load,drop),.16,'dsteel',6) for i in (1,-1) for j in (1,-1)]
def stack(P,x,y,z,h,r=2.2):
    """chimney with bands, platform and a dark mouth; the smoke of the original comes out here"""
    cyl(P,x,y,z,r*1.5,3,'conc',seg=28); cyl(P,x,y,z+3,r,h-3,'sheett',r*.86,seg=28); [cyl(P,x,y,z+h*q,r*1.06,.6,'steel',seg=28) for q in (.3,.55,.8)]; cyl(P,x,y,z+h-3.6,r*.97,2.2,'yel',seg=28); hoop(P,(x,y,z+h),(0,0,1),[(-.4,r*1.02),(.5,r*1.02),(.5,r*.72),(-.4,r*.72)],28,'dsteel'); cyl(P,x,y,z+h,r*.74,.1,'black',seg=20)
def sawtooth(P,x0,x1,y0,y1,z,n,h=6):
    """factory roof: steep glass to -x, sheet metal falling to +x"""
    w=(x1-x0)/n
    for i in range(n):
        a,b=x0+w*i,x0+w*(i+1); P.side([(a+1.2,z+h),(b,z+.2),(b,z-.4),(a+1.2,z+h-.6)],y0-1,y1+1,mat='sheet',bevel=0); P.side([(a,z),(a+1.2,z+h-.5),(a+1.5,z+h-.5),(a+.3,z)],y0,y1,mat='glass',bevel=0); m=round((y1-y0)/5); [bar(P,(a-.05,y0+(y1-y0)*j/m,z),(a+1.15,y0+(y1-y0)*j/m,z+h-.4),.26,'dsteel') for j in range(m+1)]; bar(P,(a+.5,y0,z+h*.5),(a+.5,y1,z+h*.5),.22,'dsteel'); bx(P,a+.7,a+2.0,y0-1.1,y1+1.1,z+h-.3,z+h+.3,'steel',.05)
        P.side([(a,z),(a+1.2,z+h-.6),(b,z-.1)],y0,y0+.5,mat='sheetd',bevel=0); P.side([(a,z),(a+1.2,z+h-.6),(b,z-.1)],y1-.5,y1,mat='sheetd',bevel=0); bx(P,a-.5,a+.5,y0-1,y1+1,z-.5,z+.2,'steel',.05)
def column(P,x,y,z0,z1,w=1.3,mat='steel'): [bx(P,x-w,x+w,y+k*w*.8-.2,y+k*w*.8+.2,z0,z1,mat,.05) for k in (1,-1)]; bx(P,x-.25,x+.25,y-w*.7,y+w*.7,z0,z1,mat,0); bx(P,x-w*1.5,x+w*1.5,y-w*1.5,y+w*1.5,z0,z0+.9,'conc',.1); stripes(P,x-w,x+w,y-w*.8-.22,z0+1,z0+5,n=3)
def plates(P,x,y,z,n=5,w=12,d=8): r=random.Random(int(x+y)); [bx(P,x-w/2+r.uniform(-.5,.5),x+w/2+r.uniform(-.5,.5),y-d/2+r.uniform(-.4,.4),y+d/2+r.uniform(-.4,.4),z+.4+.75*i,z+.95+.75*i,'rust' if i%3==1 else 'steel',.04) for i in range(n)]; [bx(P,x+k*w*.3-.4,x+k*w*.3+.4,y-d/2,y+d/2,z,z+.4,'woodd',0) for k in (1,-1)]
def barrels_(P,x,y,z,n=4,L=20,ang=0):
    """gun barrels waiting on a rack"""
    with place(P,x,y,ang,z): [bx(P,i-.3,i+.3,-n*.9,n*.9,0,2.6,'yel',.06) for i in (-L*.3,L*.3)]; [beam(P,(-L/2,(j-(n-1)/2)*1.6,3.1),(L/2,(j-(n-1)/2)*1.6,3.1),.48,'steel',12) for j in range(n)]; [beam(P,(L*.12,(j-(n-1)/2)*1.6,3.1),(L*.26,(j-(n-1)/2)*1.6,3.1),.75,'dsteel',12) for j in range(n)]
def engine(P,x,y,z,s=1.0): bx(P,x-3*s,x+3*s,y-2.2*s,y+2.2*s,z,z+3*s,'dsteel',.2); [cyl(P,x+i*s*1.5,y+k*s*1.1,z+3*s,.5*s,.7*s,'steel',seg=10) for i in (-1,0,1) for k in (1,-1)]; P.lathe((x+3*s,y,z+1.6*s),(1,0,0),[(0,1.4*s),(1.0*s,1.4*s)],18,mat='steel'); bx(P,x-3.3*s,x+3.3*s,y-1*s,y+1*s,z-.4,z+.2,'yel',.05)
def wheels(P,x,y,z,n=6): [P.lathe((x+3.1*(i%3),y+1.3*(i//3),z+1.5),(0,1,0),[(0,1.5),(1.0,1.5)],18,mat='rubber') for i in range(n)]; [P.lathe((x+3.1*(i%3),y-.06,z+1.5),(0,-1,0),[(0,.8),(.1,.7)],14,mat='tan') for i in range(3)]
def worker(P,x,y,z,ang=0,vest='marky'):
    with place(P,x,y,ang,z): [cyl(P,k*.42,0,0,.36,2.6,'navy',seg=8) for k in (1,-1)]; P.lathe((0,0,2.5),(0,0,1),[(0,.75),(1.8,.85),(2.2,.4)],10,mat=vest); [beam(P,(k*.9,0,4.4),(k*1.1,-1.0,3.2),.24,vest,6) for k in (1,-1)]; P.lathe((0,0,4.7),(0,0,1),[(0,.3),(.3,.5),(.9,.5),(1.2,.05)],10,mat='tan'); P.lathe((0,0,5.4),(0,0,1),[(0,.68),(.4,.55),(.65,.05)],10,mat='white')
def repair(P,x,y):
    """repair pad, where the original has it: to the right, behind the way out"""
    bx(P,x-17,x+17,y-15,y+15,G-.2,G+.5,'dsteel',.1); bx(P,x-15.5,x+15.5,y-13.5,y+13.5,G+.4,G+.8,'belt',.05); [bx(P,x-15,x+15,y+k*6-2.6,y+k*6+2.6,G+.8,G+1.1,'steel',.05) for k in (1,-1)]; n=14
    for k in (1,-1): [bx(P,x-17+34*i/n,x-17+34*(i+.5)/n,y+k*14.5-.5,y+k*14.5+.5,G+.5,G+.62,'yel',0) for i in range(n)]
    [(cyl(P,x+i*15.5,y+j*13,G+.5,.8,5,'yel',seg=12),cyl(P,x+i*15.5,y+j*13,G+5.5,.55,.9,'lamp',seg=10)) for i in (1,-1) for j in (1,-1)]; bx(P,x-1.1,x+1.1,y-3.2,y+3.2,G+1.1,G+1.2,'mark',0); bx(P,x-3.2,x+3.2,y-1.1,y+1.1,G+1.1,G+1.2,'mark',0)
def rollup(P,x0,x1,y,z0,z1,open_=.8,mat='door'):
    """big door in a wall to -y, rolled up so that the inside can be seen"""
    w=x1-x0; bx(P,x0,x1,y+.3,y+.6,z0,z1,'black',0); [bx(P,x-.9,x+.9,y-1.3,y+.4,z0,z1+1,'dsteel',.1) for x in (x0-.5,x1+.5)]; bx(P,x0-1.6,x1+1.6,y-2.2,y+.4,z1,z1+3,'steel',.25); z=z1-(z1-z0)*(1-open_); bx(P,x0,x1,y-.5,y-.1,z,z1,mat,0); stripes(P,x0,x1,y-.52,z,z+1)
CAM=dict(hero=((0,-8,14),(-128,-262,166),50),game=((0,-8,12),(0,-284,262),55),back=((0,0,14),(140,250,172),50))
def a(P=None):
    """A: the open line. Four places side by side under an open steel hall: welding, engine, turret, and the closed painting hall at the end, where the tank turns to the door"""
    P=P or Camp(); apron(P,[(X0,X1,Y0,Y1)],step=14.5); L=-8; yb,yf=18,-24; H=27
    # open hall: columns, crane rails, saw roof over the back half only, so that the line can be seen from above
    belt(P,-18,72,L); cols=[-16,13,42,71]; [column(P,x,y,G,H) for x in cols for y in (yf,yb)]; [truss(P,(x,yf,H),(x,yb,H),3.4,9,.5) for x in cols]; [bx(P,-19,73,y-.7,y+.7,H-2.6,H-.6,'yel' if y==yf else 'steel',.1) for y in (yf,yb)]; bx(P,-19.2,73.2,yf-.95,yf-.7,H-2.3,H-.9,'team',0); truss(P,(-17,yf,H),(72,yf,H),3.4,18,.5)
    bx(P,-18,73,yb+.8,yb+2.4,G,H,'sheett',0); bx(P,-18.3,73.3,yb+.6,yb+2.8,G,G+6,'conc2',.2); sawtooth(P,-18,73,yb-13,yb+2.4,H+3.6,5,6.2); [window(P,(x,yb+.8),(x+12,yb+.8),G+13,G+20,(0,-1),bars=3) for x in (-12,17,46)]
    # the four places
    for i,x in enumerate((55,27,-1)): text(str(i+1),(x+10.5,-26.5,G+.1),5,'marky'); frame(P,x-13.4,x+13.4,-29.5,-20.5,.4,'marky')
    for x,y,t in ((49,-20.6,(51,-15.6,7.4)),(61,-20.6,(59,-15.8,7.2)),(50,5,(52,-.4,7.6)),(62,5,(60,-.2,7.4))): robot(P,x,y,G,t)
    crane(P,18.4,yf,yb,H-.4,L,G+14.2,2.3); engine(P,18.4,L,G+10.6,1.15); crane(P,-1,yf,yb,H-.4,L,G+18.6,4); robot(P,36,-20.6,G,(33,-15.4,5.6),8,False)
    wheels(P,26,-28.5,G); engine(P,31,10.5,G,.9); engine(P,23,10.5,G,.9); cabinets(P,40,yb+.4,G,4); cabinets(P,10,yb+.4,G,4); barrels_(P,-2,10.5,G,4,20); [worker(P,x,y,G,t) for x,y,t in ((43,-21,2.6),(21.5,-21,3.1),(6,-20.4,2.8),(-7,4.2,0),(-10,-21,3.4))]
    # painting hall with the door; the way out is where the original has it
    hx0,hx1,hy0,hy1=-66,-19,-38,26; Z=27; W=block(P,hx0,hx1,hy0,hy1,G,Z,2.2,5,6,2,skip=[(0,i,j) for i in range(1,4) for j in range(2)]+[(1,2,0),(1,2,1),(1,3,0),(1,3,1)]); bx(P,hx0-.8,hx1+.8,hy0-.8,hy1+.8,G-.2,G+1.4,'conc2',.3); c=-42.5
    bx(P,c-15.5,c+15.5,hy0-1.2,hy0+4,G,Z-.5,'conc',.3); rollup(P,c-11.5,c+11.5,hy0-1.2,G,19,.14); bx(P,c-15.8,c+15.8,hy0-1.5,hy0-1,23.4,25,'team',.05); text('WAR FACTORY',(c,hy0-3.6,20.5),2.0,'white',(PI/2,0,0)); [walllamp(P,c+k*13.5,hy0-1.3,18) for k in (1,-1)]
    bx(P,hx1-1.4,hx1+1.0,L-12.5,L+12.5,G,19.5,'dsteel',.2); [bx(P,hx1+.9,hx1+1.2,L-11+2.2*i,L-9.1+2.2*i,G+1,18.4,'yel' if i%5==0 else 'glass',0) for i in range(10)]; bx(P,hx1-1,hx1+1.6,L-13,L+13,19.5,21,'yel',.1)
    [slit(P,W[3],u,u+.10,.6,.76) for u in (.08,.30,.52,.74)]; bx(P,hx0+3,hx1-3,hy0+3,hy1-3,Z,Z+.5,'roof',0); parapet(P,hx0+2.2,hx1-2.2,hy0+2.2,hy1-2.2,Z,1.6,1.0); sawtooth(P,hx0+6,hx1-5,-4,20,Z+.6,3,5); [ac(P,x,-22,Z+.5,9,8,4.6,m,1) for x,m in ((-54,'white'),(-32,'tan'))]; duct(P,[(-49,-22,Z+2.4),(-37,-22,Z+2.4)],1.3); duct(P,[(-43,-20,Z+2.4),(-43,-9,Z+2.4)],1.3); [flood(P,c+k*15,hy0+1,Z+1.5,3.4,(0,-1),2) for k in (1,-1)]; text('07',(-43,-30,Z+.6),5,'mark')
    # offices and power at the back
    bx(P,-62,-22,31,55,G,17,'conc',.3); bx(P,-62.4,-21.6,30.6,55.4,G,4,'conc2',.3); bx(P,-61,-23,32,54,17,17.4,'roof',0); parapet(P,-62.3,-21.7,30.7,55.3,17,1.8); [window(P,(-62,y+6),(-62,y),8,13,(-1,0),bars=1) for y in (34,45)]; [window(P,(x+6,55),(x,55),8,13,(0,1),bars=1) for x in (-58,-47,-36)]; ac(P,-52,43,17.4,8,7,4.6,'white'); ac(P,-38,43,17.4,8,7,4.6,'tan'); duct(P,[(-48,43,19),(-42,43,19)],1)
    bx(P,-16,26,26,54,G,20,'sheetd',.2); bx(P,-16.5,26.5,25.5,54.5,G,5,'conc2',.3); bx(P,-17,27,25,55,20,21,'steel',.15); [stack(P,x,46,21,27) for x in (-6,8)]; duct(P,[(-6,32,22.6),(8,32,22.6),(8,42,22.6)],1.5); ac(P,20,34,21,7,7,4,'tan'); [louver(P,x,x+7,25.4,9,16) for x in (-12,0,12)]
    # yard for steel, right
    bx(P,34,72,26,56,G-.1,G+.15,'tarmac',0); plates(P,44,48,G,7); plates(P,60,48,G,4); barrels_(P,54,34,G,5,24); container(P,40,35,G,PI/2,'sheett'); [barrel(P,x,y,G,m) for x,y,m in ((68,30,'green'),(70,33,'rust'),(67,34,'tan'))]
    # apron
    [bx(P,c+k*12-.35,c+k*12+.35,-81,-42,G,G+.1,'marky',0) for k in (1,-1)]; [bx(P,c-.3,c+.3,y,y+4,G,G+.1,'mark',0) for y in (-80,-48)]; repair(P,40,-56); star(P,(-2,-58,G+.05),(0,0,1),(0,1,0),7); ringmark(P,(-2,-58,G+.05),8.6,.7); flagpole(P,-14,-76,G,40); generator(P,64,-36,G); crates(P,8,-38,G,2); [jersey(P,x,-80,0,10) for x in (-68,10,22,34,46,58)]; [jersey(P,72.4,y,PI/2,10) for y in (-74,-62,-50)]; fence(P,[(-72.5,-40,G),(-72.5,58.5,G),(72.5,58.5,G),(72.5,24,G)]); [flood(P,x,y,G,27,d,3) for x,y,d in ((-70,-42,(1,-.6)),(70,-30,(-.7,-1)))]
    return P,[tank((55,L,G+.9),PI,('CHASSIS',),'bare'),tank((27,L,G+.9),PI,('CHASSIS',),'canvas'),tank((-1,L,G+.9),PI,('CHASSIS',),'canvas'),tank((-1,L,G+10.6),PI,('TURRET','BARREL01')),tank((c,-58,G))],CAM
def b(P=None):
    """B: two halls, one for hulls and one for turrets; a big crane over the yard between them puts the turret on the hull"""
    P=P or Camp(); apron(P,[(X0,X1,Y0,Y1)],step=14.5); w=23; y0,y1=-38,46; Z=22
    for s,name in ((-1,'TURRETS'),(1,'HULLS')):
        x0,x1=(-70,-w) if s<0 else (w,70); m=(x0+x1)/2; W=block(P,x0,x1,y0,y1,G,Z,2.4,5,8,2,skip=[(1 if s<0 else 3,i,j) for i in ((3,4) if s<0 else (3,4)) for j in range(2)]); bx(P,x0-.8,x1+.8,y0-.8,y1+.8,G-.2,G+1.4,'conc2',.3); k=x1 if s<0 else x0
        [slit(P,W[0],u,u+.16,.58,.76) for u in ((.06,.78) if s<0 else (.06,.78))]; [slit(P,W[3 if s<0 else 1],u,u+.08,.58,.76) for u in (.06,.24,.42,.60,.78)]
        bx(P,m-9,m+9,y0-1,y0+3,G,18,'conc',.3); rolldoor(P,m-6.5,m+6.5,y0-1,G,13); text(name,(m,y0-1.2,16.9),1.9,'white',(PI/2,0,0)); bx(P,x0+2.2,x1-2.2,y0+2.2,y1-2.2,Z-1.7,Z+.1,'team',.1); bx(P,x0+3,x1-3,y0+3,y1-3,Z,Z+.5,'roof',0); eaves(P,x0+3.4,x1-3.4,y0+4,y1-4,Z+.5,8); q0,q1=x0+12,x1-12; bx(P,q0,q1,y0+5,y1-5,Z+.5,Z+6.4,'conc',.2)
        n=6; [(bx(P,q0+1.5,q1-1.5,y0+7+(y1-y0-14)*i/n+.5,y0+7+(y1-y0-14)*(i+1)/n-.5,Z+6.4,Z+6.9,'steel',.06),[P.loft([[(a_,y0+7+(y1-y0-14)*i/n+1,Z+6.9),(a_,y0+7+(y1-y0-14)*(i+1)/n-1,Z+6.9),(a_,y0+7+(y1-y0-14)*(i+.5)/n,Z+9)] for a_ in (q0+2.2,q1-2.2)],mat='glass',bevel=0)]) if i in (1,2,4) else ac(P,m,y0+7+(y1-y0-14)*(i+.5)/n,Z+6.4,10,7,4.4,'tan' if i%2 else 'white',2) for i in range(n)]
        # opening to the yard, with a rail cart
        o=-1 if s>0 else 1; c=y0+(y1-y0)*.5; bx(P,k-2.6,k+.9 if s<0 else k+2.6,c-12,c+12,G,19.5,'conc',.25) if s<0 else bx(P,k-.9,k+2.6,c-12,c+12,G,19.5,'conc',.25); e=k+o*.95; bx(P,min(e,e+o*.1),max(e,e+o*.1),c-9.5,c+9.5,G,16.5,'black',0); [bx(P,min(e,e+o*1),max(e,e+o*1),c+j*10.1-.8,c+j*10.1+.8,G,17.2,'yel',.1) for j in (1,-1)]; bx(P,min(e,e+o*2),max(e,e+o*2),c-11.5,c+11.5,16.5,19,'steel',.2); [bx(P,min(k-o*1,o*-11),max(k-o*1,o*-11),c+j*5-.3,c+j*5+.3,G,G+.35,'steel',0) for j in (1,-1)]
    c=4
    # the line through the yard, from the back to the front
    belt(P,-46,52,0,20,'y'); bx(P,-w+1,w-1,y1-1,y1+12,G,20,'conc',.3); rollup(P,-11,11,y1-1,G,15,.1); bx(P,-w+1.5,w-1.5,y1,y1+11.5,20,20.4,'roof',0); parapet(P,-w+.7,w-.7,y1-1.3,y1+12.3,20,1.6); [stack(P,x,y1+6,20.4,26) for x in (-15,15)]; ac(P,0,y1+6,20.4,10,7,4.4,'white',2)
    # crane on two rows of legs over the yard and the edges of both halls
    H=40
    for x in (-w-2,w+2):
        bx(P,x-1.1,x+1.1,y0-4,y1+2,H-5.6,H-3.2,'steel',.12); bx(P,x-.5,x+.5,y0-4,y1+2,H-3.2,H-2.7,'dsteel',0)
        for y in (y0-2,y0+26,y1-28,y1): z=G if y<y0 else Z; bx(P,x-1.3,x+1.3,y-1.3,y+1.3,z,H-5.6,'steel',.15); bx(P,x-2.2,x+2.2,y-2.2,y+2.2,z,z+1.4,'conc',.15)
        [bar(P,(x,a_,Z+1),(x,b_,H-5.6),.5) for a_,b_ in ((y0+26,y1-28),(y1-28,y0+26))]; stripes(P,x-1.3,x+1.3,y0-3.35,G+1.5,G+7,n=3)
    for yy in (c-4.6,c+4.6): bx(P,-w-4,w+4,yy-1.1,yy+1.1,H-1.6,H+2.6,'yel',.2); stripes(P,-w-4,-w+2,yy-1.12,H-1.4,H+2.4,n=5); stripes(P,w-2,w+4,yy-1.12,H-1.4,H+2.4,n=5)
    [bx(P,x-1.8,x+1.8,c-7.5,c+7.5,H-2.9,H-1.2,'dsteel',.2) for x in (-w-2,w+2)]; text('40 T',(0,c-5.8,H+.5),2.4,'black',(PI/2,0,0)); bx(P,-5,5,c-6.2,c+6.2,H+2.6,H+4,'steel',.2); bx(P,-3.5,3.5,c-3,c+3,H+4,H+7.4,'tan',.3); cyl(P,-4.3,c-3,H+4,1.1,1.6,'dsteel',seg=14); d=G+18.4; [beam(P,(i*1.1,c+j*1.1,H+2.6),(i*1.1,c+j*1.1,d+7),.15,'dsteel',6) for i in (1,-1) for j in (1,-1)]; bx(P,-1.8,1.8,c-1.8,c+1.8,d+5,d+7.2,'yel',.25); [beam(P,(0,c,d+5.2),(i*3.8,c+j*3.8,d),.18,'dsteel',6) for i in (1,-1) for j in (1,-1)]
    bx(P,w-7,w-1,c-10.6,c-5.8,H-8,H-2.2,'pv',.15); window(P,(w-6.3,c-10.6),(w-1.7,c-10.6),H-6.6,H-3,(0,-1),sill=False); window(P,(w-7,c-6.4),(w-7,c-10),H-6.6,H-3,(-1,0),sill=False)
    for x,y,t in ((-14.5,-25,(-8,-22,7)),(14.5,-25,(8,-22,7))): robot(P,x,y,G,t)
    for x,y,t in ((-14.5,31,(-8.6,33,6.4)),(14.5,31,(8.6,33,6.4))): robot(P,x,y,G,t)
    [worker(P,x,y,G,t) for x,y,t in ((-14,13,1.6),(14,-4,-1.6),(-14,-10,1.9),(13.6,16,-1.4))]
    # apron
    [bx(P,k*12-.35,k*12+.35,-81,-48,G,G+.1,'marky',0) for k in (1,-1)]; [bx(P,-.3,.3,y,y+4,G,G+.1,'mark',0) for y in (-80,-50)]; repair(P,47,-60); star(P,(-46,-60,G+.05),(0,0,1),(0,1,0),8); ringmark(P,(-46,-60,G+.05),9.8,.8); plates(P,-64,-46,G,5,10,8); barrels_(P,-26,-60,G,4,20,PI/2); flagpole(P,-17,-76,G,40); crates(P,24,-44,G,2); [jersey(P,x,-80,0,10) for x in (-68,-56,-44,-32,24,36,48,60)]; fence(P,[(-72.5,-40,G),(-72.5,58.5,G),(-24,58.5,G)]); fence(P,[(24,58.5,G),(72.5,58.5,G),(72.5,-40,G)]); [flood(P,x,y,G,27,d_,3) for x,y,d_ in ((-70,-74,(1,.4)),(70,-76,(-1,.5)))]; generator(P,-46,53,G); container(P,50,53,G,0,'sheett'); [flood(P,k*(w+6),y0+3,Z+.5,3.4,(-k*.5,-1),2) for k in (1,-1)]
    return P,[tank((0,32,G+.9),-PI/2,('CHASSIS',),'bare'),tank((0,c,G+.9),-PI/2,('CHASSIS',),'canvas'),tank((0,c,G+10.4),-PI/2,('TURRET','BARREL01')),tank((0,-26,G+.9)),tank((0,-66,G)),tank((-34,c,G+1.2),0,('TURRET','BARREL01'))],CAM
def c(P=None):
    """C: fortress. The line runs on the roof behind armour; an open lift brings the finished tank down to the ground"""
    P=P or Camp(); apron(P,[(X0,X1,Y0,Y1)],step=14.5); x0,x1,y0,y1=-70,70,-16,54; Z=20; c=-42; L=10
    W=block(P,x0,x1,y0,y1,G,Z,2.6,12,6,2); bx(P,x0-.8,x1+.8,y0-.8,y1+.8,G-.2,G+1.4,'conc2',.3); [slit(P,W[3],u,u+.10,.56,.74) for u in (.08,.30,.52,.74)]; [slit(P,W[1],u,u+.10,.56,.74) for u in (.08,.30,.52,.74)]; [slit(P,W[0],u,u+.05,.56,.74) for u in (.43,.52,.89)]; bx(P,x0+2.4,x1-2.4,y0+2.4,y1-2.4,Z-1.8,Z+.1,'team',.1)
    bx(P,x0+3.2,x1-3.2,y0+3.2,y1-3.2,Z,Z+.5,'tarmac',0); D=Z+.5; [parapet(P,*q,Z,3.2,1.5) for q in ((c+15,x1-2.6,y0+2.6,y1-2.6),)]; [bx(P,*q,Z,Z+3.2,'conc',.15) for q in ((x0+2.6,x0+4.1,y0+2.6,y1-2.6),(x0+2.6,c+15,y1-4.1,y1-2.6),(x0+2.6,c-13.5,y0+2.6,y0+4.1))]; bx(P,c+14.8,c+16.7,y0+4,y1-4,D,Z+3.4,'tarmac',0) if False else None
    # armoured roof over the back half of the line, on thick posts
    belt(P,c-13,66,L,21,'x',D); R=Z+22; [bx(P,x-1.7,x+1.7,y-1.7,y+1.7,D,R,'conc',.3) for x in (-62,-20,22,64) for y in (26,48)]; prism(P,rect(x0+4,x1-4,17,52),R,rect(x0+4,x1-4,17,52,2.4),R+3.4,'conc',.35); bx(P,x0+4.2,x1-4.2,16.8,17.2,R+.4,R+1.7,'team',.05); bx(P,x0+6.6,x1-6.6,20,49.4,R+3.4,R+3.7,'roof',0); [bx(P,x-.6,x+.6,-4,24,R-2.4,R-.2,'yel',.12) for x in (-28,3,34)]; [beam(P,(x,-3.6,R-2),(x,17,R+3),.3,'dsteel',8) for x in (-28,3,34)]
    bx(P,-64,66,38,39,D,R,'sheett',0); [window(P,(x,38),(x+14,38),D+9,D+15,(0,-1),bars=3) for x in (-50,-8,34)]; cabinets(P,-14,37.8,D,6); cabinets(P,40,37.8,D,5)
    for x in (34,3): bx(P,x-2.2,x+2.2,L-2.2,L+2.2,R-3.6,R-2.2,'steel',.2)
    for (x,d,l) in ((3,D+18.4-6.2,3.6),): [beam(P,(x+i*.7,L+j*.7,R-3.4),(x+i*.7,L+j*.7,R-4.6),.14,'dsteel',6) for i in (1,-1) for j in (1,-1)]; [beam(P,(x,L,R-4.4),(x+i*l,L+j*l,d+1.6),.17,'dsteel',6) for i in (1,-1) for j in (1,-1)]
    for x,y,t in ((29,-3.6,(31,2.6,D+6.6)),(41,-3.6,(39,2.4,D+6.4)),(30,23,(32,17.4,D+6.8)),(42,23,(40,17.6,D+6.6))): robot(P,x,y,D,t)
    engine(P,14,26,D,1); barrels_(P,-8,28,D,4,20); wheels(P,52,27,D); [worker(P,x,y,D,t) for x,y,t in ((-9,-4,3),(14,-4,2.9),(48,-4,3.3),(-24,-5,2.8))]
    [stack(P,x,46,R+3.7,18,2.1) for x in (44,55)]; [ac(P,x,34,R+3.7,10,8,4.6,m,2) for x,m in ((-48,'white'),(-4,'tan'))]; duct(P,[(-42,34,R+5.4),(-10,34,R+5.4)],1.3); radome(P,(22,36,R+8.8),5.6); cyl(P,22,36,R+3.7,4.2,2.8,'conc',seg=30); [whip(P,x,47,R+3.7,16) for x in (-60,-54)]
    # lift: four posts, winch house on top, platform half way with the finished tank
    l0,l1,f0,f1=c-14,c+14,-48,y0+2; T=52; h=11.5
    for x in (l0,l1):
        for y in (f0,f1-1): bx(P,x-1.6,x+1.6,y-1.6,y+1.6,G,T,'steel',.2); [bx(P,x-1.9,x+1.9,y-1.9,y+1.9,z,z+1,'dsteel',.1) for z in (12,24,36,48)]; bx(P,x-3,x+3,y-3,y+3,G,G+2.4,'conc',.3); stripes(P,x-1.6,x+1.6,y-1.65,G+2.6,G+9,n=3)
        [(bar(P,(x,f0,z),(x,f1-1,z+12),.6),bar(P,(x,f1-1,z),(x,f0,z+12),.6),bar(P,(x,f0,z),(x,f1-1,z),.7)) for z in (24.6,36.6)]
    bx(P,l0-2.4,l1+2.4,f0-2.4,f1+1.4,T,T+2,'steel',.25); bx(P,l0-2.6,l1+2.6,f0-2.6,f0-2.2,T+.2,T+1.8,'team',0); bx(P,c-9,c+9,f0+6,f1-8,T+2,T+9,'sheetd',.2); bx(P,c-9.8,c+9.8,f0+5.2,f1-7.2,T+9,T+9.8,'steel',.15); louver(P,c-6,c+6,f0+6,T+4,T+7.6); [P.lathe((c+k*11.6,f0+9,T+4.4),(1,0,0),[(-.5,2.3),(.5,2.3)],24,mat='yel') for k in (1,-1)]; rail(P,[(l0-2,f0-2,T+2),(l1+2,f0-2,T+2)],3.4); [flood(P,c+k*12,f0,T+2,3.4,(0,-1),2) for k in (1,-1)]
    bx(P,l0+2,l1-2,f0+1,f1-1.2,h,h+2.2,'dsteel',.2); bx(P,l0+2.2,l1-2.2,f0+1.2,f1-1.4,h+2.2,h+2.5,'belt',0); stripes(P,l0+2,l1-2,f0+.95,h+.1,h+2.1); [bx(P,c+k*12-.6,c+k*12+.6,f0+1,f1-1.4,h-1.6,h,'yel',.1) for k in (1,-1)]; [beam(P,(c+i*11.2,y,h+2.4),(c+i*11.2,y,T),.22,'dsteel',6) for i in (1,-1) for y in (f0+3,f1-4)]; [bx(P,c+k*6.5-2,c+k*6.5+2,f0+2,f1-2,G,G+.5,'steel',.05) for k in (1,-1)]; bx(P,l0+2,l1-2,f0,f1,G-.1,G+.12,'tarmac',0); stripes(P,l0+2,l1-2,f0-.1,G-.5,G+.14); [bar(P,(c+k*8,f0+4,G+.6),(c-k*0,(f0+f1)/2,h-.2),.8,'steel') for k in (1,-1)]
    bx(P,c-12,c+12,f1-.4,f1+3,D-.4,D+.2,'yel',.05)
    # doors of the ground floor, right, repair pad in front
    for m,t in ((12,'STORE'),(44,'REPAIR')): bx(P,m-13,m+13,y0-4,y0+3,G,17.4,'conc',.35); rolldoor(P,m-9,m+9,y0-4,G,12.6); text(t,(m,y0-4.15,16.2),1.7,'white',(PI/2,0,0)); bx(P,m-13.2,m+13.2,y0-4.2,y0-3.6,17.4,18.4,'steel',.1)
    repair(P,44,-46); ctower(P,-64,-70,13,(-.4,-1),6); ctower(P,64,-72,13,(.4,-1),6); [cwall(P,*q,9) for q in (((-64,-62),(-71,-18)),((70,-64),(71,-18)),((12,-79),(56,-79)))]; text('WAR FACTORY',(c,f0-2.7,T+1),1.8,'white',(PI/2,0,0))
    [bx(P,c+k*12-.35,c+k*12+.35,-81,-50,G,G+.1,'marky',0) for k in (1,-1)]; star(P,(0,-50,G+.05),(0,0,1),(0,1,0),8); ringmark(P,(0,-50,G+.05),9.8,.8); flagpole(P,-16,-74,G,40); crates(P,24,-72,G,2); plates(P,2,-72,G,5); stairs(P,64.5,68.5,-40,G,-16,Z); [flood(P,x,y,G,24,d,3) for x,y,d in ((20,-26,(-.3,-1)),(-20,-50,(-1,-.4)))]
    return P,[tank((36,L,D+.9),PI,('CHASSIS',),'bare'),tank((3,L,D+.9),PI,('CHASSIS',),'canvas'),tank((3,L,D+5.2),PI,('TURRET','BARREL01')),tank((-28,L,D+.9),PI),tank((c,(f0+f1)/2+6.5,h+2.5)),tank((c,-68,G))],CAM
ALL=dict(a=a,b=b,c=c)
if __name__=='__main__':
    import time; n,out,q,*views=sys.argv[sys.argv.index('--')+1:]; t=time.time(); bpy.ops.wm.read_factory_settings(use_empty=True); final=q=='final'; S=studio(*((1400,880) if final else (900,565)),24 if final else 8); mats=look(); mats['spark'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=14; P,cars,cams=ALL[n](); finish(P,mats); ground(mats,lambda x,y:X0-2<x<X1+2 and Y0-2<y<Y1+2)
    for v in cars: list(park(v))
    print('BUILT',n,len(P.hi.faces),f'{time.time()-t:.0f}s',flush=True)
    if os.environ.get('CAM'): e=[float(q) for q in os.environ['CAM'].split(',')]; cams=dict(zoom=(e[:3],e[3:6],e[6]))
    for v in views or ([*cams] if 'zoom' in cams else ['hero','game','back']): shoot(S,*cams[v],os.path.join(out,f'{n}_{v}{"" if final else "_d"}.jpg')); print('SHOT',v,f'{time.time()-t:.0f}s',flush=True)
