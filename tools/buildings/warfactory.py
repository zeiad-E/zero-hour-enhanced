"""Second round for the American war factory: three large works, each with its own power plant, about 1.5 x 1.3 times the ground of the original
(188 x 148 units). The tanks drive out to -y on the left, as in the original. In the game the factory is seen from the front left.
blender -b --factory-startup --python warfactory.py -- <a|b|c> <out folder> <draft|final> [view...]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from industry import *; import industry
X0,X1,Y0,Y1=-94,94,-84,64; TANK=('CHASSIS','TURRET','BARREL01'); _T={}
def tank(at,ang=-PI/2,parts=TANK,look='paint'):
    """our own Crusader, whole or in parts; look: paint, bare (steel) or canvas (green primer)"""
    if not _T: _T['v']=vehicle('crusader',(0,0,0),0)
    p,names=_T['v'][:2]; return {k:p[k] for k in parts},[look if n=='paint' or (look!='paint' and n=='red') else n for n in names],at,ang
def robot(P,x,y,z,to,h=12):
    """welding robot: turning base, two arms, the tool ends at `to`"""
    a,b=V((x,y,z)),V(to); cyl(P,x,y,z,1.8,1.4,'dsteel',seg=20); cyl(P,x,y,z+1.4,1.3,2.0,'robot',1.1,seg=20); s=a+V((0,0,3.6)); e=s.lerp(b,.42); e.z=z+h+1; d=(b-e).normalized(); t=b-d*1.6; bar(P,s,e,1.0,'robot'); bar(P,e,t,.7,'robot'); [P.lathe(q-V((0,1,0)),(0,1,0),[(0,r),(2,r)],16,mat='dsteel') for q,r in ((s,1.0),(e,.85))]; beam(P,t,b,.25,'steel',8); path(P,[s+V((-.6,.7,.6)),e+V((-.9,.5,1.0)),t+V((0,.4,.7))],.17,'black'); P.lathe(b-V((0,0,.3)),(0,0,1),[(0,.05),(.3,.35),(.6,.05)],10,mat='spark'); light(b.x,b.y,b.z+1.2,5000,(.55,.78,1),.4)
def belt(P,a,b,c,w=21,axis='y',z=G):
    """floor conveyor from a to b around c"""
    f=(lambda u0,u1,v0,v1,z0,z1,m,bv=.05:bx(P,u0,u1,c+v0,c+v1,z0,z1,m,bv)) if axis=='x' else (lambda u0,u1,v0,v1,z0,z1,m,bv=.05:bx(P,c+v0,c+v1,u0,u1,z0,z1,m,bv)); h=w/2; n=round((b-a)/3.2)
    f(a,b,-h,h,z-.3,z+.5,'black',0); [f(a+(b-a)*i/n+.12,a+(b-a)*(i+1)/n-.12,-h+1.2,h-1.2,z+.3,z+.9,'belt') for i in range(n)]; [f(a,b,k*h-.5,k*h+.5,z-.2,z+1.2,'steel',.1) for k in (1,-1)]; m=round((b-a)/2.4); [f(a+(b-a)*i/m,a+(b-a)*(i+.5)/m,k*(h+1.1)-.35,k*(h+1.1)+.35,z,z+.1,'yel',0) for i in range(m) for k in (1,-1)]
def crane(P,x0,x1,y,z,at,drop,w=2.6):
    """overhead crane across x: two girders, trolley, hook"""
    for k in (1,-1): bx(P,x0,x1,y+k*w-.7,y+k*w+.7,z,z+2.8,'yel',.12); [bx(P,x0+(x1-x0)*i/9-.1,x0+(x1-x0)*i/9+.1,y+k*w-.85,y+k*w+.85,z,z+2.8,'dsteel',0) for i in range(1,9)]; rail(P,[(x0,y+k*(w+.6),z+2.8),(x1,y+k*(w+.6),z+2.8)],2,'dsteel')
    [bx(P,x-1,x+1,y-w-2.4,y+w+2.4,z-1.4,z+.2,'dsteel',.15) for x in (x0,x1)]; bx(P,at-3,at+3,y-w-.9,y+w+.9,z+2.8,z+5.2,'steel',.2); bx(P,at-1.8,at+1.8,y-1.6,y+1.6,z+5.2,z+7,'tan',.15); [beam(P,(at+i*.8,y+j*.8,z+2.8),(at+i*.8,y+j*.8,drop+7),.13,'dsteel',6) for i in (1,-1) for j in (1,-1)]; bx(P,at-1.3,at+1.3,y-1.3,y+1.3,drop+5.4,drop+7.2,'yel',.2); [beam(P,(at,y,drop+5.5),(at+i*3.8,y+j*3.8,drop),.17,'dsteel',6) for i in (1,-1) for j in (1,-1)]
def worker(P,x,y,z,ang=0,vest='yel'):
    with place(P,x,y,ang,z): [cyl(P,k*.42,0,0,.36,2.6,'navy',seg=8) for k in (1,-1)]; P.lathe((0,0,2.5),(0,0,1),[(0,.75),(1.8,.85),(2.2,.4)],10,mat=vest); [beam(P,(k*.9,0,4.4),(k*1.1,-1.0,3.2),.24,vest,6) for k in (1,-1)]; P.lathe((0,0,4.7),(0,0,1),[(0,.3),(.3,.5),(.9,.5),(1.2,.05)],10,mat='tan'); P.lathe((0,0,5.4),(0,0,1),[(0,.68),(.4,.55),(.65,.05)],10,mat='white')
def repair(P,x,y,w=17,d=15,rails=False):
    bx(P,x-w,x+w,y-d,y+d,G-.2,G+.5,'dsteel',.1); bx(P,x-w+1.5,x+w-1.5,y-d+1.5,y+d-1.5,G+.4,G+.8,'belt',.05); [bx(P,x-w+2,x+w-2,y+k*6-2.6,y+k*6+2.6,G+.8,G+1.1,'steel',.05) for k in (1,-1)]; n=14; [bx(P,x-w+2*w*i/n,x-w+2*w*(i+(1 if rails else .5))/n,y+k*(d-.5)-.5,y+k*(d-.5)+.5,G+.5,G+(1.9 if rails else .62),('redw' if i%2 else 'white') if rails else 'yel',0) for i in range(n) for k in (1,-1)]; [(cyl(P,x+i*(w-1.5),y+j*(d-2),G+.5,.7,4.6,'yel',seg=12),cyl(P,x+i*(w-1.5),y+j*(d-2),G+5.1,.5,.8,'lamp',seg=10)) for i in (1,-1) for j in (1,-1)]
def plates(P,x,y,z,n=5,w=12,d=8): r=random.Random(int(x+y)); [bx(P,x-w/2+r.uniform(-.5,.5),x+w/2+r.uniform(-.5,.5),y-d/2+r.uniform(-.4,.4),y+d/2+r.uniform(-.4,.4),z+.4+.75*i,z+.95+.75*i,'rust' if i%3==1 else 'steel',.04) for i in range(n)]; [bx(P,x+k*w*.3-.4,x+k*w*.3+.4,y-d/2,y+d/2,z,z+.4,'woodd',0) for k in (1,-1)]
def barrels_(P,x,y,z,n=4,L=20,ang=0):
    with place(P,x,y,ang,z): [bx(P,i-.3,i+.3,-n*.9,n*.9,0,2.6,'rust',.06) for i in (-L*.3,L*.3)]; [beam(P,(-L/2,(j-(n-1)/2)*1.6,3.1),(L/2,(j-(n-1)/2)*1.6,3.1),.48,'steel',12) for j in range(n)]; [beam(P,(L*.12,(j-(n-1)/2)*1.6,3.1),(L*.26,(j-(n-1)/2)*1.6,3.1),.75,'dsteel',12) for j in range(n)]
def gameroof(P,x0,x1,y0,y1,z,R=11,seed=1,monitor=True):
    """roof of the game's own factory: white curved panels along both long sides, a raised middle with slanting white panels full of vents, fans on top"""
    eaves(P,x0,x1,y0,y1,z,R,'panel'); a,b=x0+R,x1-R; T=z+R+1; bx(P,a-.4,b+.4,y0,y1,z-.3,T,'conc',.1)
    for y,d in ((y0,-1),(y1,1)): louver(P,a+1.5,b-1.5,y,z+1.5,T-2.5,d)
    if not monitor: bx(P,a-.9,b+.9,y0-.6,y1+.6,T-.2,T+.9,'conc2',.15); return T+.9
    U=T+6.5; q=[(a-1.2,T),(a-1.2,T+1.6),(a+3.4,U),(b-3.4,U),(b+1.2,T+1.6),(b+1.2,T)]; P.side(q,y0+2,y1-2,mat='conc2',bevel=.15); n=round((y1-y0-4)/5.6)
    for k in range(n):
        u,v=y0+2+(y1-y0-4)*k/n,y0+2+(y1-y0-4)*(k+1)/n
        for s_ in (-1,1):
            A,B_=(((a-1.2,T+1.6),(a+3.4,U)) if s_<0 else ((b+1.2,T+1.6),(b-3.4,U))); Q_=[(A[0],v,A[1]),(A[0],u,A[1]),(B_[0],u,B_[1]),(B_[0],v,B_[1])] if s_<0 else [(A[0],u,A[1]),(A[0],v,A[1]),(B_[0],v,B_[1]),(B_[0],u,B_[1])]; plate(P,Q_,.02,.98,.02,.98,.02,.45,'panel',.06); plate(P,Q_,.22,.78,.22,.78,.4,.6,'steel',.04); plate(P,Q_,.28,.72,.28,.72,.55,.68,'black',0); [plate(P,Q_,.28,.72,t,t+.05,.6,.8,'steel',0) for t in (.36,.50,.64)]
    bx(P,a+3,b-3,y0+2.6,y1-2.6,U-.2,U+.3,'roof',0); [bx(P,x-.5,x+.5,y0+1.8,y1-1.8,U-.3,U+1.1,'panel',.1) for x in (a+3.2,b-3.2)]; m=(a+b)/2; w=min(7,b-a-8); n=max(2,round((y1-y0)/13))
    for k in range(n):
        y=y0+(y1-y0)*(k+.5)/n
        if k%3==1: bx(P,m-w/2,m+w/2,y-4,y+4,U+.3,U+1.5,'steel',.1); [bx(P,m-w/2+.4,m+w/2-.4,y-3.5+i,y-3.1+i,U+1.5,U+1.7,'black',0) for i in range(8)]
        else: prism(P,[(m+w*.62*math.cos(t),y+w*.62*math.sin(t)) for t in (PI/4*(i+.5) for i in range(8))],U+.2,[(m+w*.52*math.cos(t),y+w*.52*math.sin(t)) for t in (PI/4*(i+.5) for i in range(8))],U+2.6,'panel',.12); cyl(P,m,y,U+2.6,w*.40,.1,'black',seg=24); hoop(P,(m,y,U+2.6),(0,0,1),[(0,w*.46),(.5,w*.46),(.5,w*.39),(0,w*.39)],24,'steel'); [bar(P,(m-w*.38*math.cos(t),y-w*.38*math.sin(t),U+2.9),(m+w*.38*math.cos(t),y+w*.38*math.sin(t),U+2.9),.55,'steel') for t in (.3,1.35,2.4)]
    return U
def diamond(P,x,y,z,s=1.7): [P.loft([[(x+r_*dx,y-e,z+r_*dz) for dx,dz in ((0,-1),(1,0),(0,1),(-1,0))] for e in (e0,e1)],mat=m,bevel=0) for r_,e0,e1,m in ((s,0,.2,'black'),(s*.82,.2,.28,'marky'))]
def yard(P,c,seed=1):
    """ground with plates, oil and track marks, way out of the tanks, street things along the edge"""
    apron(P,[(X0,X1,Y0,Y1)],step=12); r=random.Random(seed); [bx(P,c+k*13-.35,c+k*13+.35,Y0+1,-44,G,G+.1,'marky',0) for k in (1,-1)]; [bx(P,c+k*6.6-1.5,c+k*6.6+1.5,Y0+1.6+i*1.5,Y0+2.3+i*1.5,G,G+.05,'black',0) for k in (1,-1) for i in range(28)]
    for _ in range(9): x,y=r.uniform(X0+8,X1-8),r.uniform(Y0+4,-46); bx(P,x-1.6,x+1.6,y-1.6,y+1.6,G-.1,G+.07,'dsteel',0); [bx(P,x-1.3+.45*i,x-1.15+.45*i,y-1.3,y+1.3,G,G+.1,'black',0) for i in range(7)]
def hall(P,x0,x1,y0,y1,c,w,hg,top,floors,seed,sign,roof='open',bay=9):
    """assembly hall: gate with cut corners, side walls with many windows, curved metal roof edges, raised middle; the middle is open over the line"""
    bx(P,x0+1,x0+2.4,y0+3,y1-1,G,top,'soot',0); bx(P,x1-2.4,x1-1,y0+3,y1-1,G,top,'soot',0); bx(P,x0+1,x1-1,y1-2,y1-1,G,top,'soot',0); facade(P,(x0,y1),(x0,y0+4),G,floors,(top-G)/floors,bay,seed); facade(P,(x1,y1),(x0,y1),G,floors,(top-G)/floors,bay,seed+1); facade(P,(x1,y0+4),(x1,y1),G,floors,(top-G)/floors,bay,seed+2)
    m=(x0+x1)/2; h2=(x1-x0)/2; portal(P,c,w,hg,y0,5,top,h2,sign=sign); z=top+1.4; R=13; eaves(P,x0+.4,x1-.4,y0+3,y1-.4,z,R,'sheet'); a,b=x0+R,x1-R; T=z+R+1.5
    for s,xx in ((-1,a),(1,b)):                               # walls of the raised middle
        n=round((y1-y0-4)/8); bx(P,xx-.6,xx+.6,y0+3.4,y1-.6,z-1,T,'conc2',.1)
        for i in range(n): u,v=y0+3.4+(y1-y0-4)*i/n,y0+3.4+(y1-y0-4)*(i+1)/n; bx(P,xx+s*.5,xx+s*.9,u+.7,v-.7,T-5.6,T-1,'glass',0); [bx(P,xx+s*.5,xx+s*1.05,u+.7+(v-u-1.4)*j/5-.08,u+.7+(v-u-1.4)*j/5+.08,T-5.6,T-1,'dsteel',0) for j in range(6)]; bx(P,xx-.9,xx+.9,u-.5,u+.5,z,T+.2,'steel',.06)
        bx(P,xx-1.5,xx+1.5,y0+2.8,y1,T,T+1.2,'steel',.1)
    oy0,oy1=y0+14,y0+14+(y1-y0)*.52
    for u,v in ((y0+3,oy0),(oy1,y1-.4)): bx(P,a,b,u,v,T-.4,T+.5,'roof',0); bx(P,a-.5,b+.5,u-.4,u+.4,T,T+2.2,'conc2',.1); bx(P,a-.5,b+.5,v-.4,v+.4,T,T+2.2,'conc2',.1)
    with place(P,0,0,0,0): deck(P,a+1.2,b-1.2,oy1+.8,y1-1.2,T+.4,seed+4,5,False)
    bx(P,a+2,b-2,y0+4,oy0-1,T+.5,T+4.6,'sheett',.12); louver(P,a+4,b-4,y0+4,T+1.3,T+4); n=max(3,round((oy1-oy0)/8)); [truss(P,(a,oy0+(oy1-oy0)*i/n,T-1.6),(b,oy0+(oy1-oy0)*i/n,T-1.6),2.6,6,.34) for i in range(1,n)]
    for i in range(0,n): u,v=oy0+(oy1-oy0)*i/n,oy0+(oy1-oy0)*(i+1)/n; (i in (0,n-1)) and [P.loft([[(q,u+.3,T+1),(q,v-.3,T+1),(q,(u+v)/2,T+3)] for q in (a+.5,b-.5)],mat='glass',bevel=0),[bar(P,(a+(b-a)*j/8,k,T+1),(a+(b-a)*j/8,(u+v)/2,T+3.1),.2,'dsteel') for j in range(9) for k in (u+.3,v-.3)]]
    bx(P,x0+2.4,x1-2.4,y0+5,y1-2,G-.1,G+.1,'tarmac',0); [(bx(P,x-1.1,x+1.1,y-1.1,y+1.1,G,T-2,'steel',.1),stripes(P,x-1.1,x+1.1,y-1.12,G+1,G+6,n=3)) for x in (a+1,b-1) for y in [y0+13+(y1-y0-18)*i/4 for i in range(5)]]; return T,a,b
CAM=dict(hero=((-1,-5,35),(-184,-352,236),49),game=((0,2,32),(0,-380,345),56),back=((0,0,34),(205,338,236),52))
def a():
    """A: the grown-up original. A great hall with a cut-corner gate, curved roof and an open middle over the line; five storeys for turrets and offices; boiler house, two chimneys, turbine hall and a cooling tower"""
    P=Camp(); c=-56; yard(P,c); x0,x1,y0,y1=-92,-20,-38,60; T,u,v=hall(P,x0,x1,y0,y1,c,34,27,35,3,3,'WAR FACTORY 07')
    belt(P,y0+2,y1-4,c,20); crane(P,u+1,v-1,-2,38,c,21); [crane(P,u+1,v-1,y,38,c+4,30) for y in (24,)]; [light(c+k*10,y,29,11000) for k in (1,-1) for y in (-26,0,26,48)]; [robot(P,c+k*13,y,G,(c+k*7.8,y+2,7)) for k in (1,-1) for y in (24,40)]; [worker(P,x,y,G,t) for x,y,t in ((c-13,-30,0),(c+13.5,-22,1.2),(c+14,-50,2.6),(c-15,-58,.6))]
    # five storeys between the hall and the power plant
    H=bldg(P,-18,20,8,60,5,10.4,8.6,11,'conc',['clad','win','win','vent','win'],n=7,keep=((-10,12,18,40),),skip=({},{},{},{})); bldg(P,-9,11,20,38,1,8.5,6.6,15,'conc2','win',z0=H,n=2,plinth=False); [whip(P,x,36,H+10,h) for x,h in ((-6,20),(8,26))]; lattice(P,1,30,H+9,20,2.4,1,5,'steel',.24); dish(P,(5,23,H+14),4.4,(-.3,-.75,.55)); cyl(P,5,23.6,H+8.5,.7,4.5,'steel')
    bx(P,-22,-16,28,38,24,33,'sheett',.15); steps(P,4,8,G,H-6,-1)
    L=bldg(P,-18,24,-30,7,2,10.2,8.4,21,'conc','win',n=8,skip=({(i,0) for i in range(5)},{},{},{})); [(bx(P,m-8.4,m+8.4,-32,-29,G,13,'conc2',.25),rolldoor(P,m-6.2,m+6.2,-32,G,10),text(t,(m,-34.1,11.5),1.4,'mark',(PI/2,0,0))) for m,t in ((-7,'PARTS'),(13,'REPAIR'))]
    # power plant
    B=bldg(P,26,62,18,60,4,11,9,31,'sheett',['vent','win','clad','win'],n=5,keep=((28,62,42,60),)); chimney(P,34,51,B,62,3.5); chimney(P,50,51,B,54,3.3); [(duct(P,[(x,40,B+3),(x,48,B+3)],2.4,'rust'),bx(P,x-4,x+4,30,40,B,B+9,'sheetd',.15),louver(P,x-3,x+3,30,B+2,B+7)) for x in (34,50)]; steps(P,40,18,G,B-4,-1)
    cooling(P,77,46,15.5,64) ; turbines(P,30,90,-24,8,13,41); switchyard(P,58,92,-62,-34,3); repair(P,13,-56,15,14); [oiltank(P,78,18,6.6,13,'white',False)]
    pipes(P,[(62,30,20),(72,30,20),(72,20,20)],3,.8); pipes(P,[(26,26,30),(20,26,30)],4,.9,legs=False); pipes(P,[(27,-10,19),(27,14,19)],4,.8); pipes(P,[(40,18,16),(40,8,16)],3,1.1,legs=False,mats=('piper','pipe','piper'))
    plates(P,-86,-50,G,6); barrels_(P,-84,-64,G,4,18); crates(P,-6,-42,G,2); container(P,44,-46,G,.04,'sheett',20); container(P,43,-59,G,-.05,'sheetd',20); [barrel(P,x,y,G,m) for x,y,m in ((-28,-44,'rust'),(-25,-45,'green'),(-26,-41.5,'tan'))]; [jersey(P,x,Y0+2,0,10) for x in (-88,-36,-24,-12,0,12,24,36,48,60,72,84)]; flagpole(P,48,-77,G,24); [flood(P,x,y,G,26,d,3) for x,y,d in ((-91,-60,(1,.1)),(-32,-78,(-.5,1)),(54,-70,(-.3,1)))]; fence(P,[(93,-80,G),(93,62.5,G),(-93,62.5,G),(-93,-46,G)])
    return P,[tank((c,-64,G)),tank((c,-22,G+.9)),tank((c,-2,G+13),parts=('TURRET','BARREL01')),tank((c,18,G+.9),parts=('CHASSIS',),look='canvas'),tank((c,46,G+.9),parts=('CHASSIS',),look='bare')],CAM
def b():
    """B: the fortress works. Stepped cast concrete as on the command center, three gates side by side, each with a step of the work; steam comes from a round reactor-like building"""
    P=Camp(); c=-44; yard(P,c); x0,x1,y0,y1=-92,20,-34,60; Z=29; W=block(P,x0,x1,y0,y1,G,Z,3.0,12,10,3,skip=[(0,i,j) for i in range(12) for j in range(3)]); bx(P,x0-.8,x1+.8,y0+5,y1+.8,G-.2,G+1.6,'conc2',.3)
    for k in (1,3): [(slit(P,W[k],s,s+.065,.60,.74),slit(P,W[k],s,s+.065,.26,.40)) for s in (.10,.22,.34,.46,.58,.70,.82)]
    for i,(m,s) in enumerate(((-74.5,'1  HULL'),(c,'3  OUT'),(-5,'2  TURRET'))):
        w=(25,29,25)[i]; portal(P,m,w,21 if i!=1 else 23.5,y0-4 if i!=1 else y0-9,10 if i!=1 else 15,Z+.5 if i!=1 else Z+4,19 if i==1 else (17.5 if i==0 else 20),sign=s,ch=5); bx(P,m-w/2,m+w/2,-29,2,G-.1,G+.1,'tarmac',0); belt(P,-32 if i==1 else -54,6,m,20); bx(P,m-w/2-1,m+w/2+1,5,6,G,24,'soot',0); [bx(P,m+k*(w/2+.6)-.6,m+k*(w/2+.6)+.6,-28,6,G,24,'soot',0) for k in (1,-1)]; [light(m+k*6,y,19,11000) for k in (1,-1) for y in (-26,-8)]; [bx(P,m-.9+k*7,m+.9+k*7,4,5,5,18,'lit',0) for k in (1,-1)]
    bx(P,x0+4,x1-4,y0+6,y1-4,24.5,Z,'conc2',0); deck(P,x0+4,x1-4,y0+5,y1-4,Z+.2,5,13,keep=((x0+10,x1-12,-10,54),(c-20,c+20,-34,-16)))
    # second and third step
    X0_,X1_=x0+12,x1-14; H=bldg(P,X0_,X1_,-10,52,2,11,8.8,51,'conc',['win','win'],z0=Z,n=14,keep=((-76,-26,4,46),),plinth=True); [bx(P,X0_-1.4,X1_+1.4,-11.6,-10.6,Z+20.4,Z+21.6,'team',.04)]; K=bldg(P,-74,-28,6,44,1,12,7.6,61,'conc2','win',z0=H,n=4,keep=((-62,-40,14,36),),plinth=False)
    o=lambda r_,z_:[(-51+r_*math.cos(t),25+r_*math.sin(t)) for t in (PI/4*(i+.5) for i in range(8))]; prism(P,o(10,0),K,o(11,0),K+5,'conc',.2); prism(P,o(11.4,0),K+5,o(13.4,0),K+12,'glass',0); A,B_=o(11.5,0),o(13.5,0); [bar(P,(*A[i],K+5),(*B_[i],K+12),.5,'dsteel') for i in range(8)]; [bar(P,tuple(A[i][j]+(A[(i+1)%8][j]-A[i][j])*t for j in (0,1))+(K+5,),tuple(B_[i][j]+(B_[(i+1)%8][j]-B_[i][j])*t for j in (0,1))+(K+12,),.22,'dsteel') for i in range(8) for t in (.25,.5,.75)]; prism(P,o(15,0),K+12,o(14.6,0),K+13.6,'conc2',.15); prism(P,o(15.1,0),K+12.4,o(15.1,0),K+13,'team',0); radome(P,(-51,25,K+17.4),5); cyl(P,-51,25,K+13.5,4.4,2.4,'steel',seg=24); [whip(P,-51+i*9,25+j*8,K+13.6,h) for i,j,h in ((1,1,20),(-1,1,26),(1,-1,13))]
    lattice(P,-20,40,H+.5,30,3.4,1.2,7,'steel',.34); dish(P,(-20,32,H+9),6.4,(.15,-.8,.5)); cyl(P,-20,33,H,1.1,8,'steel'); steps(P,X1_-14,-10,Z,H-4,-1)
    # turret waiting on a rail crane in front of gate 2, cranes on brackets
    for m in (-5,): [bx(P,m+k*7-.6,m+k*7+.6,-56,-36,24.5,26.5,'yel',.1) for k in (1,-1)]; [bar(P,(m+k*7,-54,26.4),(m+k*7,-38,Z+3),.5,'dsteel') for k in (1,-1)]; bx(P,m-8.6,m+8.6,-51,-45,26.5,28.6,'steel',.15)
    [beam(P,(-5+i*.8,-48+j*.8,26.4),(-5+i*3.6,-48+j*3.6,19.4),.17,'dsteel',6) for i in (1,-1) for j in (1,-1)]; [robot(P,-74.5+k*12.4,-44,G,(-74.5+k*7.6,-42,7)) for k in (1,-1)]
    # power: round building, turbine hall, fans, chimney
    reactor(P,62,26,24,36); turbines(P,30,90,-34,-6,14,71); chimney(P,31,50,G,98,4.4); pipes(P,[(20,10,24),(36,10,24)],4,1.0,mats=('pipe','piper','pipe','pipe')); pipes(P,[(52,2,20),(52,-8,20)],3,1.2,legs=False); pipes(P,[(72,2,26),(72,-8,26)],3,1.0,legs=False,mats=('piper','pipe','piper'))
    for i in range(3): y=-70+0*i; x=38+13*i; bx(P,x-6,x+6,-46,-36.5,G,G+9,'sheett',.15); louver(P,x-5,x+5,-46,G+1,G+7.6); cyl(P,x,-41,G+9,4.4,2.6,'steel',4.0,28); cyl(P,x,-41,G+10.6,3.9,.2,'black',seg=24); [bar(P,(x-3.8*math.cos(t),-41-3.8*math.sin(t),G+11),(x+3.8*math.cos(t),-41+3.8*math.sin(t),G+11),.6,'dsteel') for t in (.4,1.45,2.5)]; STEAM.append(('steam',(x,-41,G+11.4),3.2,20,(.9,.9,.9)))
    switchyard(P,58,92,-80,-54,3); oiltank(P,84,-44,5.6,12,'white',False); repair(P,38,-65); plates(P,-86,-66,G,6); barrels_(P,-20,-66,G,4,20); crates(P,12,-60,G,2); container(P,-82,-77,G,0,'sheett',20); [worker(P,x,y,G,t) for x,y,t in ((c-16,-52,.5),(c+17,-60,2.2),(-60,-52,1),(-18,-50,0),(8,-48,2.7))]; [jersey(P,x,Y0+2,0,10) for x in (-64,-24,-12,0,12,24,36,48)]; [flood(P,x,y,G,26,d,3) for x,y,d in ((-92,-58,(1,.2)),(-26,-78,(-.5,1)),(18,-78,(.2,1)))]; flagpole(P,X0_+5,-6,H,15); fence(P,[(93,-50,G),(93,62.5,G),(-93,62.5,G)])
    return P,[tank((c,-66,G)),tank((c,-26,G+.9)),tank((-74.5,-38,G+.9),parts=('CHASSIS',),look='bare'),tank((-5,-38,G+.9),parts=('CHASSIS',),look='canvas'),tank((-5,-44,G+10),parts=('TURRET','BARREL01'))],CAM
def c(P=None):
    """C: oil and steel. The line runs open along the front under a two-storey workshop, to the gate tower on the left; behind it an open steel boiler house; an oil and gas plant with a burning flare feeds it"""
    P=P or Camp(); m=-68; P.g='slab'; yard(P,m); L=-24
    # gate tower, five storeys
    x0,x1,y0,y1=-92,-44,-38,22; P.g='gate'; portal(P,m,31,25,y0,6,34,24,sign='WAR FACTORY'); bx(P,m-15.5,m+15.5,-4,-3,G,25,'soot',0); bx(P,x0+.6,x1-.6,y0+5,y1-.6,30,35.2,'roof',0); facade(P,(x0,y1),(x0,y0+5),G,3,11,9,7); facade(P,(x1,y1),(x0,y1),G,3,11,9,8); facade(P,(x1,-6),(x1,y1),G,3,11,9,9); bx(P,x1-1.4,x1,y0+5,-34,G,34,'conc',.2); bx(P,x1-1.4,x1,-34,-5,25,34,'conc',.2); bx(P,x0+1,x1-1,-3,y1-1,G,34,'soot',0); [light(m+k*8,y,21,11000) for k in (1,-1) for y in (-30,-14)]; bx(P,x0+1,x1-1,y0+5,y1,G-.1,G+.1,'tarmac',0)
    P.g='tower'; H=bldg(P,x0+5,x1-4,-28,18,2,10.4,7.8,17,'conc',['win','win'],z0=35.5,n=0,plinth=False); P.g='gate'; deck(P,x0+.8,x1-.8,y0+1,-29,34.4,18,2); M_=(x0+x1+1)/2; P.g='towroof'
    with place(P,M_,-5,0): J=gameroof(P,-19.5,19.5,-23,23,H,9,8,False)
    P.g='cab'; K=bldg(P,M_-8,M_+8,-16,8,1,9,6,19,'conc2','win',z0=J-.3,n=2,plinth=False); [whip(P,M_+k*6,5,K,h) for k,h in ((1,22),(-1,16))]; P.g='dish'; dish(P,(M_+2,-7,K+6),4.4,(-.3,-.8,.5)); cyl(P,M_+2,-6.4,K,.7,5,'steel'); P.g='tower'; bx(P,x0+4.6,x1-3.6,-29.6,-28.6,H-1.6,H-.3,'team',.04)
    # the open line under a crane way, workshop behind it
    a_,b_=-44,26; P.g='belt'; belt(P,-58,25,L,20,'x'); P.g='slab'; bx(P,a_,b_,-38,-12,G-.1,G+.1,'tarmac',0); R=26; P.g='way'; [(bx(P,x-1.2,x+1.2,-38.2,-35.8,G,R,'steel',.1),bx(P,x-2,x+2,-39,-35,G,G+2,'conc2',.2),stripes(P,x-1.2,x+1.2,-38.22,G+2,G+7,n=3),truss(P,(x,-37,R-2.6),(x,-12,R-2.6),2.2,6,.36)) for x in (-42,-19,3,25)]; bx(P,a_,b_+.5,-37.8,-36.2,R-.4,R+1.4,'steel',.1); bx(P,a_,b_+.5,-13.4,-12.2,R-.4,R+1.4,'steel',.1); bx(P,a_,b_+.5,-38,-37.7,R-.1,R+1,'team',0); [light(x,-14,21,4500) for x in (-32,-8,14)]
    P.g='crane'
    for x,at,dr in ((-9,-1,19.6),(17,8,24)):
        with place(P,x,-25,PI/2): crane(P,-12,12,0,R+2.4,at,dr)
    P.g='shop'; Q=bldg(P,a_,b_,-12,30,4,11.2,8.8,27,'conc',['vent','win','win','win'],n=0)
    P.g='shoproof'
    with place(P,(a_+b_)/2,9,PI/2): gameroof(P,-21,21,-35,35,Q,11,5)
    P.g='robots'; [robot(P,x,y,G,(x+d,L+(7.6 if y>L else -7.6),7)) for x,y,d in ((9,-37,2),(20,-37,-2),(9,-12.8,2),(20,-12.8,-2))]
    # steel boiler house with three chimneys behind
    P.g='frame'; F=frame_(P,-38,14,36,60,5,12.4,5); P.g='chim'; [chimney(P,x,55,F,40,3.3,None) for x in (-30,-12,6)]; P.g='ducts'; [duct(P,[(x,48,F+3),(x,54,F+3)],2.2,'rust') for x in (-30,-12,6)]; P.g='annex'; bldg(P,-90,-44,26,60,2,10.5,8.6,37,'sheett',['vent','clad'],n=6)
    # oil and gas
    P.g='oil0'; oiltank(P,74,-34,14,19,'white'); P.g='oil1'; oiltank(P,74,2,13,17,'tan'); P.g='ball'; gasball(P,44,-32,9.4); P.g='cols'; [column_(P,x,y,h,r,mt) for x,y,h,r,mt in ((34,44,64,3.6,'pipe'),(47,50,50,3.0,'white'),(58,42,40,3.4,'pipe'),(36,26,30,2.6,'rust'))]; P.g='flare'; flare(P,82,50,90); P.g='plant'; bldg(P,44,64,20,34,1,12,7,47,'conc2','vent',n=3); P.g='frame2'; frame_(P,62,76,24,36,2,11,9)
    P.g='pipes'; pipes(P,[(30,-12,14),(30,20,14),(70,20,14)],5,.8,mats=('pipe','piper','pipe','rust','pipe')); pipes(P,[(26,14,26),(52,14,26),(52,40,26)],4,.7); pipes(P,[(58,-16,9),(44,-16,9),(30,-16,9)],3,.9,mats=('piper','pipe','piper')); pipes(P,[(20,44,18),(32,44,18)],4,.9,legs=False); pipes(P,[(76,44,10),(80,44,10),(80,48,10)],2,.8)
    P.g='slab'; repair(P,6,-62,17,14,True); P.g='gate'; [diamond(P,m+k*19.6,y0-.95,26) for k in (1,-1)]; P.g='slab'; star(P,(m+27,-62,G+.05),(0,0,1),(0,1,0),6.5); ringmark(P,(m+27,-62,G+.05),8,.7); P.g='yards'; switchyard(P,58,92,-82,-58,3); P.g='stuff'; plates(P,-34,-52,G,6); barrels_(P,-22,-50,G,4,16); plates(P,34,-52,G,4); crates(P,30,-66,G,2); [barrel(P,x,y,G,q) for x,y,q in ((54,-20,'rust'),(57,-20,'rust'),(55,-17,'green'),(33,-44,'tan'))]; [worker(P,x,y,G,t) for x,y,t in ((-26,-40,2.8),(0,-41,3.2),(-48,-56,1.5),(20,-40,2.9))]; [jersey(P,x,Y0+2,0,10) for x in (-46,-34,-22,-10,2,14,26,38)]; P.g='thin'; [flood(P,x,y,G,26,d,3) for x,y,d in ((-92,-62,(1,.1)),(-20,-78,(-.3,1)),(50,-50,(-.6,.8)))]; flagpole(P,51,-50,G,27); fence(P,[(93,-52,G),(93,62.5,G),(-93,62.5,G)])
    return P,[tank((m,-64,G)),tank((m,L-4,G+.9)),tank((-32,L,G+.9),PI,look='canvas'),tank((-9,L,G+.9),PI,('CHASSIS',),'canvas'),tank((-9,L,G+10.2),PI,('TURRET','BARREL01')),tank((14,L,G+.9),PI,('CHASSIS',),'bare')],CAM
ALL=dict(a=a,b=b,c=c)
if __name__=='__main__':
    import time; n,out,q,*views=sys.argv[sys.argv.index('--')+1:]; t=time.time(); bpy.ops.wm.read_factory_settings(use_empty=True); final=q=='final'; S=studio(*((1400,880) if final else (1000,625)),16 if final else 8); mats=look(); [setattr(mats[k].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'],'default_value',v) for k,v in (('spark',14),('lit',1.1))]; mats['lit'].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.02,.012,.006,1); P,cars,cams=ALL[n](); finish(P,mats); ground(mats,lambda x,y:X0-2<x<X1+2 and Y0-2<y<Y1+2)
    for v in cars: list(park(v))
    for m in bpy.data.materials:                              # the tanks as used as the building
        if m.name.split('.')[0] in ('v_paint','v_canvas','v_bare'): [setattr(e,'color',(*(x*.58 for x in e.color[:3]),1)) for e in next(x for x in m.node_tree.nodes if x.type=='VALTORGB').color_ramp.elements]
    worn(S); volumes(S); print('BUILT',n,len(P.hi.faces),f'{time.time()-t:.0f}s',flush=True)
    if os.environ.get('CAM'): e=[float(q) for q in os.environ['CAM'].split(',')]; cams=dict(zoom=(e[:3],e[3:6],e[6]))
    for v in views or ([*cams] if 'zoom' in cams else ['hero','game','back']): shoot(S,*cams[v],os.path.join(out,f'{n}_{v}{"" if final else "_d"}.jpg')); print('SHOT',v,f'{time.time()-t:.0f}s',flush=True)
