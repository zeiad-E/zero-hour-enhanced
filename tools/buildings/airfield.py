"""Three ideas for the American airfield with room for 6 or 8 jets (the original: 4 jets on 226 x 146 units). Ground plan as in the game: +x is where the jets take
off to, the long side with the runways (-y) looks at the camera. A jet needs 40 x 34; it drives straight ahead to its runway, along it to the start, and off.
blender -b --factory-startup --python airfield.py -- <a|b|c|orig> <out folder> <draft|final> [view...]"""
import sys, os, pickle; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from warfactory import *
M.update(asph=('dish',(62,63,64),(50,51,52),.95,0),tyre=('dish',(40,40,41),(34,34,35),.95,0),inner=('dish',(150,150,144),(128,128,122),.9,0),roof=('conc',(120,115,104),(98,93,83),.95,0),glass=('glass',(40,66,84),(30,50,64),.06,0),grn=('emit',(70,255,120),(70,255,120),.5,0),redl=('emit',(255,40,24),(255,40,24),.5,0),blu=('emit',(60,130,255),(60,130,255),.5,0),earth=('conc',(122,100,70),(92,76,54),.98,0)); kit.MATS[:]=list(M)
W=os.path.dirname(os.path.abspath(__file__))+'/../perf/work/air/'; AREA=[0,0,0,0]; JETS=[]; WARM=(1,.93,.82)
def jet(kind,x,y,ang=-PI/2,z=G,tilt=(0,0)): JETS.append((kind,(x,y,z),ang,tilt))
def dots(P,pts,mat,step=9,s=.55):
    for a,b in zip(pts,pts[1:]):
        a,b=V((*a,0)),V((*b,0)); n=max(1,round((b-a).length/step)); [(cyl(P,*a.lerp(b,i/n)[:2],G,s*1.5,.35,'dsteel',s*1.2,10),cyl(P,*a.lerp(b,i/n)[:2],G+.3,s,.45,mat,s*.5,8)) for i in range(n+1)]
def line(P,pts,w=.45,mat='marky'):
    for a,b in zip(pts,pts[1:]): P.loft([[(a[0]+k*o[0]*w,a[1]+k*o[1]*w,z) if e==0 else (b[0]+k*o[0]*w,b[1]+k*o[1]*w,z) for e,k in ((0,1),(0,-1),(1,-1),(1,1))] for o in [((a[1]-b[1])/max(1e-6,math.dist(a,b)),(b[0]-a[0])/max(1e-6,math.dist(a,b)))] for z in (G,G+.13)],mat=mat,bevel=0)
def runway(P,x0,x1,y,w=28,num='27',seed=1):
    """asphalt with a concrete edge, threshold bars, number, middle line, tyre marks, lights"""
    h=w/2; r=random.Random(seed); n=round((x1-x0)/18); bx(P,x0-1,x1+1,y-h-1,y+h+1,G-.3,G+.04,'conc2',0); [bx(P,x0+(x1-x0)*i/n+.06,x0+(x1-x0)*(i+1)/n-.06,y-h,y+h,G-.2,G+.10+r.uniform(-.02,.02),'asph',0) for i in range(n)]; z=G+.10
    b=lambda a,c,d,e,m='mark',t=.09: bx(P,a,c,d,e,z-.1,z+t,m,0)
    [b(x0+1,x1-1,y+k*(h-1.3)-.3,y+k*(h-1.3)+.3) for k in (1,-1)]; [b(u,u+15,y+k*(1.7+i*2.7)-.75,y+k*(1.7+i*2.7)+.75) for u in (x0+4,x1-19) for k in (1,-1) for i in range(4)]
    text(num,(x0+27,y,z+.06),10,'mark',(0,0,-PI/2)); text('%02d'%((int(num)+18-1)%36+1),(x1-27,y,z+.06),10,'mark',(0,0,PI/2)); m=int((x1-x0-76)/16); [b(x0+38+(x1-x0-76)*i/m,x0+38+(x1-x0-76)*(i+.58)/m,y-.45,y+.45) for i in range(m)]
    for _ in range(46): a=r.gauss(x0+(x1-x0)*r.choice((.24,.72)),16); c=y+r.choice((-3.1,3.1,-3.6,3.4))+r.uniform(-.8,.8); L=r.uniform(8,26); a=min(max(a,x0+3),x1-L-3); bx(P,a,a+L,c-.32,c+.32,z-.1,z+.05,'tyre',0)
    dots(P,[(x0+2,y-h-.4),(x1-2,y-h-.4)],'lamp',13); dots(P,[(x0+2,y+h+.4),(x1-2,y+h+.4)],'lamp',13); [(cyl(P,x1+.2,y+k*2.6,G,.75,.5,'redl',.5,8),cyl(P,x0-.2,y+k*2.6,G,.75,.5,'grn',.5,8)) for k in range(-4,5)]
def spot(P,x,y,ang,n,lead):
    """parking place: T line for the nose wheel, box, number, yellow lead line to the runway"""
    with place(P,x,y,ang+PI/2):
        line(P,[(0,16),(0,-21)]); line(P,[(-5,-9),(5,-9)]); [line(P,[(k*15,s*19),(k*15,s*13)],.3,'mark') for k in (1,-1) for s in (1,-1)]; [line(P,[(k*15,s*19),(k*10,s*19)],.3,'mark') for k in (1,-1) for s in (1,-1)]; text(n,(8.6,-16.4,G+.08),4.4,'marky')
    lead and line(P,lead); [cyl(P,*((lead[0][0]+(lead[1][0]-lead[0][0])*t),(lead[0][1]+(lead[1][1]-lead[0][1])*t)),G+.1,.5,.3,'grn',.3,8) for t in (.2,.5,.8)] if lead else None
def tower(P,x,y,h,s=7,z=G,mat='conc',n=8):
    """control tower: slim shaft with a glass stair strip, wide slanted glass cab, balcony, turning radar"""
    o=lambda r:[(x+r*math.cos(t),y+r*math.sin(t)) for t in (2*PI*(i+.5)/n for i in range(n))]; prism(P,o(s*1.28),z,o(s*1.16),z+5,'conc2',.25); prism(P,o(s),z+4,o(s*.78),z+h,mat,.25); [prism(P,o(s*(1.05-.24*q)),z+4+(h-4)*q,o(s*(1.05-.24*q)),z+4.8+(h-4)*q,'conc2',.1) for q in (.25,.5,.75)]
    with place(P,x,y,0): [bx(P,-1.6,1.6,-s*(.97-.2*q),-s*(.6),z+6+(h-9)*q,z+6+(h-9)*(q+.15),'glass',0) for q in (.02,.2,.38,.56,.74)]; [bx(P,k*1.8-.3,k*1.8+.3,-s*.99,-s*.6,z+5,z+h*.97,'steel',.05) for k in (1,-1)]
    a=z+h; prism(P,o(s*.80),a-.5,o(s*1.5),a+4.6,mat,.25); prism(P,o(s*1.52),a+3.0,o(s*1.58),a+4.2,'team',.1); prism(P,o(s*1.86),a+4.6,o(s*1.86),a+5.4,'steel',.12); rail(P,[(*p,a+5.4) for p in o(s*1.82)],3.2,'dsteel',True); prism(P,o(s*1.30),a+5.2,o(s*1.32),a+7.4,'panel',.12)
    A,B_=o(s*1.28),o(s*1.60); prism(P,o(s*1.25),a+7.4,o(s*1.57),a+15,'glass',0); [bar(P,(*A[i],a+7.4),(*B_[i],a+15),.36,'dsteel') for i in range(n)]; mid=lambda Q,i,t:tuple(Q[i][j]+(Q[(i+1)%n][j]-Q[i][j])*t for j in (0,1)); [bar(P,(*mid(A,i,t),a+7.4),(*mid(B_,i,t),a+15),.18,'dsteel') for i in range(n) for t in (.33,.67)]
    prism(P,o(s*1.86),a+15,o(s*1.80),a+16.6,'panel',.2); prism(P,o(s*1.90),a+15.3,o(s*1.90),a+15.9,'team',.05); t=a+16.6; cyl(P,x,y,t,s*.5,2.4,'steel',s*.42,20); cyl(P,x,y,t+2.4,.8,3,'white',seg=14)
    with place(P,x,y,.5): bx(P,-s*.95,s*.95,-.9,.9,t+5,t+8,'white',.3); bx(P,-s*.9,s*.9,-1.05,-.85,t+5.4,t+7.6,'dsteel',0)
    [whip(P,x+u*s,y+v*s,t,q) for u,v,q in ((1.2,.6,17),(-1.2,.7,22),(-1.0,-.9,12))]; radome(P,(x+s*.95,y-s*.8,t+1.6),1.9); bx(P,x-.4,x+.4,y+s*.7,y+s*.9,t,t+13,'steel',.05); cyl(P,x,y+s*.8,t+13,.6,1.0,'redl',.3,10)
def helipad(P,x,y,r=22,z=G):
    hoop(P,(x,y,z),(0,0,1),[(-.6,r),(.5,r),(.5,.02),(-.6,.02)],48,'asph'); ringmark(P,(x,y,z+.5),r-1.4,1.0,'marky',.08); ringmark(P,(x,y,z+.5),r*.60,.8,'mark',.08); [bx(P,x+k*r*.20-1,x+k*r*.20+1,y-r*.30,y+r*.30,z+.4,z+.62,'mark',0) for k in (1,-1)]; bx(P,x-r*.2,x+r*.2,y-1,y+1,z+.4,z+.62,'mark',0)
    for i in range(12): t=2*PI*i/12; cyl(P,x+(r+.2)*math.cos(t),y+(r+.2)*math.sin(t),z,.85,1.0,'grn' if i%3 else 'lamp',.5,10)
def sock(P,x,y,h=17): beam(P,(x,y,G),(x,y,G+h),.3,'white',8); hoop(P,(x,y,G+h-.8),(1,.25,-.12),[(0,1.3),(3,1.15),(3,1.0),(0,1.15)],14,'robot'); hoop(P,(x+2.9,y+.72,G+h-1.15),(1,.25,-.16),[(0,1.15),(3,.95),(3,.8),(0,1.0)],14,'white'); hoop(P,(x+5.8,y+1.45,G+h-1.6),(1,.25,-.2),[(0,.95),(3,.7),(3,.6),(0,.8)],14,'robot')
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
def blast(P,x,y,w=24,h=9):
    """blast wall behind the start of a runway: steel plates leaning back on struts; jets go to +x"""
    n=5
    for i in range(n): a,b=y-w/2+w*i/n+.2,y-w/2+w*(i+1)/n-.2; P.loft([[(x+e,a,G),(x+e,b,G),(x-4+e,b,G+h),(x-4+e,a,G+h)] for e in (0,-.8)],mat='steel',bevel=.08); [bar(P,(x-.3-4*t,a+.4,G+h*t+.1),(x-.3-4*t,b-.4,G+h*t+.1),.22,'dsteel') for t in (.25,.5,.75)]; [bar(P,(x-3.6,u,G+h*.8),(x-9,u,G),.4,'dsteel') for u in (a+.8,b-.8)]; bx(P,x-4.9,x-3.8,a,b,G+h-.7,G+h+.3,'yel' if i%2 else 'dsteel',.05)
def shelter(P,x,y,d,num,R=15.6,lit=True):
    """hardened aircraft shelter: thick cast arch, open to -y, steel blast doors pushed to the sides"""
    with place(P,x,y,0):
        vault(P,0,G+1.4,R,0,d,2.4,'conc'); [bx(P,k*(R-1.3)-1.3,k*(R-1.3)+1.3,0,d,G-.2,G+1.8,'conc',.1) for k in (1,-1)]; [vault(P,0,G+1.4,R+.7,t,t+1.5,1.4,'conc2') for t in (d*.30,d*.56,d*.82)]; vault(P,0,G+1.4,R+1.0,-2.2,1.8,3.6,'conc2'); vault(P,0,G+1.4,R+1.12,-1.3,-.1,.4,'team'); P.side(arc(0,G+1.4,R-1.5,0,PI),d-2,d-.4,mat='conc2',bevel=0); P.side(arc(0,G+1.4,R-2.5,0,PI),d-2.2,d-2,mat='inner',bevel=0); bx(P,-R+2.4,R-2.4,-1,d-2,G-.1,G+.12,'asph',0)
        [bx(P,a*2.6-.9,a*2.6+.9,d-2.4,d-2.1,G+5,G+9,'lit' if a else 'dsteel',0) for a in (-2,0,2)]; stripes(P,-R+2.6,R-2.6,-2.1,G-.02,G+.5); text(num,(0,-2.35,G+1.4+R-.8),2.6,'mark',(PI/2,0,0)); [walllamp(P,k*(R-5.2),-2.2,G+R-3.2) for k in (1,-1)]
        bx(P,-4,4,d-1,d+4,G,G+10,'conc2',.25); louver(P,-3,3,d+4,G+4,G+9,1); cyl(P,0,d*.68,G+R+1,1.2,2.6,'steel',seg=14); P.lathe((0,d*.68,G+R+3.2),(0,0,1),[(0,1.7),(.7,1.8),(1.5,.3)],16,mat='rust')
    lit and light(x,y+d*.55,G+10,11000,WARM)
def setarea(P,x0,x1,y0,y1,step=15): AREA[:]=x0,x1,y0,y1; apron(P,[(x0,x1,y0,y1)],step=step); r=random.Random(5); [(bx(P,x-1.4,x+1.4,y-1.4,y+1.4,G-.1,G+.07,'dsteel',0)) for x,y in ((r.uniform(x0+6,x1-6),r.uniform(y0+6,y1-6)) for _ in range(14))]
def floods(P,L): [(lattice(P,x,y,G,h,1.5,.6,6,'steel',.2),bx(P,x-3,x+3,y-.8,y+.8,G+h,G+h+2.2,'dsteel',.1),[bx(P,x-2.7+i*1.9,x-1.2+i*1.9,y+d*.8,y+d*1.1,G+h+.3,G+h+1.9,'lamp',0) for i in range(3)]) for x,y,h,d in L]
def cams(s=1.0,c=(0,0),z=14): X,Y=c; return dict(hero=((X+6,Y+2,z),(X+178*s,Y-312*s,z+205*s),44),game=((X,Y+2,z-4),(X,Y-318*s,z+282*s),49),back=((X,Y-2,z),(X+170*s,Y+312*s,z+205*s),44),line=((X-20,Y-10,z-6),(X-150*s,Y-200*s,z+72*s),40))
def a():
    """A, 6 jets: the grown-up original. Twin hangar on the left at the end of both runways, four hardened shelters behind, tower, radar hill, helipad on the right"""
    P=Camp(); setarea(P,-130,130,-86,86); R=(-62,-28); [runway(P,-62,128,y,28,'09',i+1) for i,y in enumerate(R)]
    # twin hangar, gates to +x
    with place(P,-88,-45,PI/2):
        for k in (1,-1): portal(P,k*17.5,29,20,-4,6,29,17.5,sign='HANGAR '+('2' if k>0 else '1')); bx(P,k*17.5-15,k*17.5+15,0,36,G-.1,G+.12,'asph',0); [bx(P,k*17.5+a*6-1.6,k*17.5+a*6+1.6,35.0,35.4,G+6,G+11,'lit',0) for a in (-1,1)]
        bx(P,-34.6,34.6,35.4,36.4,G,29,'inner',0); [bx(P,x-.4,x+.4,2,36,G,29,'inner',0) for x in (-33.8,0,33.8)]; facade(P,(-35,37),(-35,2),G,2,14,9,3,'conc',['clad','win']); facade(P,(35,2),(35,37),G,2,14,9,4,'conc',['clad','win']); facade(P,(35,37),(-35,37),G,2,14,9,5,'conc',['vent','win']); bx(P,-35,35,2,37,28.6,30,'roof',0)
        with place(P,0,19.5,PI/2): U=gameroof(P,-17.5,17.5,-35,35,30,9,4)
        bx(P,-35.6,35.6,-4.6,-3.8,27.2,28.8,'team',.05)
    [light(-104,y,18,12000,WARM) for y in (-62,-28)]; [spot(P,-58+2,y,0,n,None) for y,n in zip(R,('1','2'))]
    # shelters, tower, operations house
    X=[-70+33*i for i in range(4)]; [shelter(P,x,34,40,str(i+3)) for i,x in enumerate(X)]; [spot(P,x,12,-PI/2,str(i+3),[(x,-9),(x,R[i%2]+6)]) for i,x in enumerate(X)]; [bags(P,[(x-16.5,31,G),(x-16.5,22,G)],5) for x in X[1:]]
    H=bldg(P,-128,-92,8,44,2,10.5,9,17,'panel',['win','win'],n=5,keep=((-122,-100,14,38),)); bldg(P,-126,-94,50,78,1,11,8,18,'sheett','vent',n=4); tower(P,-110,26,40,7.2,H-.5,'panel'); [flagpole(P,-88,8,G,30)]
    # right: helipad, radar, fuel, weapons
    helipad(P,92,16,24); bldg(P,64,92,54,80,1,11,9,23,'panel','win',n=2,keep=((66,90,56,78),)); dish(P,(78,64,G+24),9,(.15,-.75,.62)); cyl(P,78,66,G+11,1.8,9,'steel'); [oiltank(P,x,68,7.6,13,m,False) for x,m in ((104,'white'),(121,'tan'))]; pipes(P,[(92,58,5),(124,58,5)],3,.6,mats=('pipe','piper','pipe'))
    bowser(P,58,24,.25); tug(P,50,8,2.0); bombs(P,60,42,.1); bombs(P,-87,0,1.4,3) ; [crates(P,x,y,G,s) for x,y,s in ((62,46,2),(-88,48,4))]; sock(P,126,-6); floods(P,[(-90,82,34,-1),(56,82,34,-1),(126,44,30,-1)]); [generator(P,x,79,G) for x in (-66,-40,-14)]; [jersey(P,x,84,0,10) for x in range(-82,56,12)]; fence(P,[(128.5,-6,G),(128.5,84,G),(-128.5,84,G),(-128.5,46,G)])
    for k,x,y,t in (('raptor',-58,R[0],0),('stealth',X[0],11,-PI/2),('raptor',X[1],11,-PI/2),('aurora',X[2],11,-PI/2),('raptor',X[3],50,-PI/2),('comanche',92,16,-.9)): jet(k,x,y,t)
    jet('raptor',142,R[0]+6,0,30,(.0,-.20)); return P,cams(1.06,(0,2))
def b():
    """B, 8 jets: two fronts. A drive-through hall with a curved white roof stands between two runways; four jets on each side; tall glass tower"""
    P=Camp(); setarea(P,-116,116,-98,98); R=(-82,82); [runway(P,-114,114,y,27,'09',i+1) for i,y in enumerate(R)]; X=[-58+34*i for i in range(4)]; x0,x1=X[0]-18,X[-1]+18
    bx(P,x0,x1,-22,22,G-.1,G+.12,'asph',0); z=lambda y:G+17+9.5*(1-(y/30)**2)+(.10*y)      # the roof: a wing, higher at the back
    Y=[-31+62*i/20 for i in range(21)]; prof=lambda o,t,ys=Y:[(y,z(y)+o) for y in ys]+[(y,z(y)+o-t) for y in reversed(ys)]
    for i in range(4):
        a,c=X[i]-17,X[i]+17; P.front(prof(0,1.0),a,c,mat='panel',bevel=0); [P.front(prof(.45,1.9),q-.7,q+.7,mat='steel',bevel=.08) for q in (a,a+11.4,c-11.4)]
        for u,v in ((3,8),(12,17)): P.front(prof(.30,.5,Y[u:v]),X[i]-4.6,X[i]+4.6,mat='glass',bevel=0); [P.front(prof(.50,.5,Y[u:v]),X[i]+q-.16,X[i]+q+.16,mat='dsteel',bevel=0) for q in (-4.6,-1.5,1.5,4.6)]; [bx(P,X[i]-4.7,X[i]+4.7,Y[w]-.2,Y[w]+.2,z(Y[w])+.2,z(Y[w])+.55,'dsteel',0) for w in range(u,v)]
        for s in (1,-1):                                        # open fronts: glass above, slanted pylons, rolled-up doors
            e=s*23; h=z(e)-1.0; lo=G+14.5; bx(P,a+1.5,c-1.5,e-.25,e+.25,lo,h,'glass',0); [bx(P,a+1.5+31*j/10-.15,a+1.5+31*j/10+.15,e-.4,e+.4,lo,h,'dsteel',0) for j in range(11)]; bx(P,a,c,e-1,e+1,lo-2.2,lo+.3,'panel',.15); bx(P,a+.5,c-.5,e+s*1.0-.12,e+s*1.0+.12,lo-1.9,lo-.7,'team',0); text(str(i+1 if s<0 else i+5),(X[i],e-1.25,lo-.95),1.9,'mark',(PI/2,0,0)) if s<0 else None
            [light(X[i],s*10,G+14,9000,WARM)]
    for q in [X[0]-17]+[x+17 for x in X]:
        for s in (1,-1): P.side([(q-1.5,G),(q+1.5,G),(q+1.0,G+1.2),(q-1.0,G+1.2)],s*23-2.2,s*23+2.2,mat='conc2',bevel=.1); bar(P,(q,s*29,G),(q,s*23,z(s*23)-.6),.95,'steel'); bar(P,(q,s*23,G),(q,s*23,z(s*23)-.6),.8,'steel'); stripes(P,q-1,q+1,s*23-2.25,G+1,G+5,n=2)
        truss(P,(q,-22,z(0)-3.4-6),(q,22,z(0)-3.4-6),3,8,.35)
    [bx(P,q-.5,q+.5,-22,22,G,G+13,'panel',.1) for q in (x0+1,x1-1)]
    for q in (x0+1,x1-1): P.front([(-22,G+13),(22,G+13)]+[(y,z(y)-1) for y in (22,11,0,-11,-22)],q-.3,q+.3,mat='glass',bevel=0); [bar(P,(q,y,G+13),(q,y,z(y)-.8),.3,'dsteel') for y in (-16,-8,0,8,16)]; [bx(P,q-.6,q+.6,-22,22,G+h,G+h+.5,'steel',0) for h in (6,13)]
    # left: operations house with terraces, tower; radar and drones behind
    H=bldg(P,-113,-79,-26,26,2,10,8.5,31,'panel',['win','win'],n=6,keep=((-106,-84,-20,12),)); K=bldg(P,-110,-83,-4,22,1,9,7,33,'panel','win',z0=H,n=2,keep=((-106,-88,0,18),),plinth=False); tower(P,-97,-13,46,7.0,H-.5,'panel'); radome(P,(-97,10,K+4.6),6.4); cyl(P,-97,10,K-.2,4.8,1.6,'steel'); bx(P,-113.8,-78.2,-27.5,-26.6,19.2,20.4,'team',.04)
    bowser(P,-90,-56,.1); tug(P,-84,38,1.2); oiltank(P,-104,46,7,12,'white',False); oiltank(P,-88,54,6,10,'tan',False); pipes(P,[(-104,36,5),(-84,36,5)],3,.55,mats=('pipe','piper','pipe'))
    # right: helipad and weapons
    helipad(P,96-1,-36,19.5); bldg(P,80,113,8,40,1,12,8,37,'panel','win',n=5); bldg(P,84,110,44,62,1,9,8,38,'sheett','vent',n=3); dish(P,(97,24,G+21),6.5,(.2,-.78,.55)); cyl(P,97,25.2,G+12,1.3,7,'steel'); bombs(P,82,0,0); bombs(P,98,1,.1); crates(P,108,-4,G,2)
    for i,x in enumerate(X): spot(P,x,-46,-PI/2,str(i+1),[(x,-67),(x,-76)]); spot(P,x,46,PI/2,str(i+5),[(x,67),(x,76)])
    floods(P,[(-114,64,30,-1),(114,66,30,-1),(-114,-64,28,1)]); sock(P,74,-64); tug(P,-24,-60,.2); bombs(P,10,-28,1.57); [barrel(P,x,y,G,m) for x,y,m in ((79,-12,'rust'),(82,-13,'green'),(80.5,-9.5,'tan'))]
    for k,x,y,t in (('raptor',X[0],-46,-PI/2),('stealth',X[1],-46,-PI/2),('raptor',X[2],-46,-PI/2),('aurora',X[3],-46,-PI/2),('raptor',X[0],46,PI/2),('stealth',X[2],46,PI/2),('raptor',-62,R[0],0),('comanche',95,-36,-.9)): jet(k,x,y,t)
    jet('raptor',146,R[0]+4,0,30,(0,-.20)); return P,cams(1.06,(0,0),16)
def c():
    """C, 8 jets in one line: the carrier on land. Jets come up out of a bunker; catapult tracks with steam, blast walls; on the bunker's roof the command island and a helipad"""
    P=Camp(); setarea(P,-134,134,-88,88); R=(-70,-37); X=[-112+32*i for i in range(8)]; [runway(P,-112,132,y,28,'09',i+1) for i,y in enumerate(R)]; [blast(P,-116,y,24,9) for y in R]
    for y in R: [bx(P,-98,10,y+k*.9-.16,y+k*.9+.16,G+.1,G+.24,'dsteel',0) for k in (1,-1)]; bx(P,-98,10,y-.5,y+.5,G+.1,G+.17,'black',0); bx(P,-99,-95,y-1.6,y+1.6,G+.1,G+.9,'yel',.1); [STEAM.append(('steam',(x,y,G+.3),1.5,11,(.92,.92,.92))) for x in (-84,-50,-20)]
    # the bunker: eight mouths with a ramp
    T=G+15; bx(P,-132,132,46,86,G,T-1,'conc',.3); bx(P,-130,130,33,47,T-3.4,T-1,'conc2',.2); P.front([(30.4,T-4),(33,T-.9),(47,T-.9),(47,T-4)],-131,131,mat='conc',bevel=.25); P.front([(30.2,T-3.1),(31.3,T-1.8),(31.6,T-1.8),(30.5,T-3.1)],-130,130,mat='team',bevel=0)
    for i in range(9): q=-128+32*i; q=min(max(q,-129.5),129.5); P.front([(27.5,G),(47,G),(47,T-3),(31.6,T-3)],q-2.3,q+2.3,mat='conc',bevel=.3); P.front([(26.4,G),(29,G),(29.6,G+4),(28.0,G+4)],q-2.7,q+2.7,mat='conc2',bevel=.15); walllamp(P,q,30.6,G+8.5); light(q+16,40,G+8,7000,WARM) if i<8 else None
    for i,x in enumerate(X): bx(P,x-13.7,x+13.7,29,46,G-.1,G+.1,'asph',0); bx(P,x-13.7,x+13.7,45,46.2,G,T-3,'inner',0); [bx(P,x+a*6-2.2,x+a*6+2.2,44.7,45.1,G+4,G+8.5,'lit' if (i+a)%3 else 'dsteel',0) for a in (-1,0,1)]; stripes(P,x-13.6,x+13.6,30.1,T-5.0,T-4.0); text(str(i+1),(x,30.0,T-2.5),1.9,'mark',(PI/2+.0,0,0)); rolldoor(P,x-13.6,x+13.6,33,T-6.5,T-3.2); spot(P,x,4,-PI/2,str(i+1),[(x,-17),(x,R[i%2]+6)])
    bx(P,-131.5,131.5,33.5,85.5,T-1.2,T,'roof',0); parapet(P,-132,132,33,86,T-.6,2.0,1.1); [bx(P,-131+262*i/24-.1,-131+262*i/24+.1,34,85,T,T+.06,'soot',0) for i in range(1,24)]
    # island on the roof
    def tier(x0,x1,y0,y1,z0,z1,i,m='conc'): prism(P,rect(x0,x1,y0,y1),z0,rect(x0,x1,y0,y1,i),z1,m,.3)
    tier(-64,8,50,82,T-.4,T+15,3.0); tier(-54,-8,54,80,T+15,T+27,2.4); bx(P,-60,4,51.4,52.2,T+9.6,T+10.8,'team',.03); tower(P,-31,66,13,8.6,T+26,'conc'); [(bx(P,x-3,x+3,51.0,52.5,T+5,T+8.2,'glass',0),bx(P,x-3.3,x+3.3,50.7,52.3,T+8.2,T+8.8,'steel',.05)) for x in range(-58,4,9)]; [(bx(P,x-2.6,x+2.6,55.0,56.2,T+19,T+22.4,'glass',0),bx(P,x-3,x+3,54.6,56.1,T+22.4,T+23,'steel',.05)) for x in range(-49,-10,8)]
    for x,k in ((-58,1),(-4.5,1)): prism(P,[(x+5*math.cos(t),60+5*math.sin(t)) for t in (PI/4*(i+.5) for i in range(8))],T+14,[(x+3.6*math.cos(t),60+3.6*math.sin(t)) for t in (PI/4*(i+.5) for i in range(8))],T+20,'conc2',.2); radome(P,(x,60,T+23),4.2)
    lattice(P,0,72,T+15,30,3,1,7,'steel',.32); dish(P,(0,68,T+30),5.4,(.3,-.8,.45)); [whip(P,x,78,T+15,h) for x,h in ((-60,26),(-52,32))]
    # flat radar faces at the left, helipad at the right, air shafts
    tier(-118,-84,54,80,T-.4,T+16,5); [P.loft([[(x0,55.2+e,T+3),(x1,55.2+e,T+3),(x1,58.3+e,T+13),(x0,58.3+e,T+13)] for e in (0,-.9)],mat='dsteel',bevel=.1) for x0,x1 in ((-114.5,-102.5),(-99.5,-87.5))]; whip(P,-101,68,T+16,16)
    helipad(P,102,60,21,T+.1); [rail(P,[(x,35,T+1.4),(x,84,T+1.4)],2.6,'dsteel') for x in (78,)]; [ac(P,x,y,T,8,6,5,m,2) for x,y,m in ((22,76,'white'),(34,76,'tan'),(22,62,'steel'))]; bx(P,44,70,62,80,T,T+9,'sheett',.2); bx(P,43.4,70.6,61.4,80.6,T+9,T+9.8,'steel',.1); louver(P,47,67,62,T+2,T+7.6); [(cyl(P,x,71,T+9.8,3.6,1.8,'steel',seg=24),cyl(P,x,71,T+11.5,3.1,.2,'black',seg=20)) for x in (50,64)]; container(P,40,46,T,0,'sheett'); container(P,14,42,T,.06,'sheetd'); crates(P,64,48,T,3)
    bowser(P,-122,-14,1.5); tug(P,-2,-15,.1); bombs(P,64,-16,0) ; bombs(P,32,22,1.57); sock(P,128,-14); floods(P,[(-130,24,30,-1),(130,30,30,-1)])
    for i,(k,x) in enumerate(zip(('raptor',None,'stealth','aurora',None,'raptor',None,'raptor'),X)): k and jet(k,x,4,-PI/2)
    jet('raptor',X[4],26,-PI/2); jet('raptor',-30,R[1],0); jet('comanche',102,60,-.9,T+.6); jet('raptor',148,R[0]+6,0,30,(0,-.20)); return P,cams(1.06,(0,0),14)
ALL=dict(a=a,b=b,c=c)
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
    import time; n,out,q,*views=sys.argv[sys.argv.index('--')+1:]; t=time.time(); bpy.ops.wm.read_factory_settings(use_empty=True); final=q=='final'; S=studio(*((1400,880) if final else (1000,625)),14 if final else 6); mats=look(); [setattr(mats[k].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'],'default_value',v) for k,v in (('spark',14),('lit',1.1),('grn',5),('redl',6),('blu',5))]
    if n=='orig': AREA[:]=-113,113,-73,73; cs=cams(1.06); put(S,'airfield'); [jet(k,x,y,a,.3) for k,x,y,a in (('raptor',-21,23,-PI/2),('stealth',10,23,-PI/2),('raptor',-56,-49,0),('aurora',-56,-13,0),('comanche',67,42,-.9))]
    else: P,cs=ALL[n](); finish(P,mats); print('BUILT',n,len(P.hi.faces),f'{time.time()-t:.0f}s',flush=True)
    ground(mats,lambda x,y:AREA[0]-2<x<AREA[1]+2 and AREA[2]-2<y<AREA[3]+2); [put(S,*j) for j in JETS]
    if n!='orig': mats['asph'].name='vol asphalt'      # worn() leaves it alone: its stains are too large for a runway
    worn(S); volumes(S); S.view_settings.exposure=.95
    if os.environ.get('CAM'): e=[float(q) for q in os.environ['CAM'].split(',')]; cs=dict(zoom=(e[:3],e[3:6],e[6]))
    for v in views or ([*cs] if 'zoom' in cs else ['hero','game','back','line']): shoot(S,*cs[v],os.path.join(out,f'{n}_{v}{"" if final else "_d"}.jpg')); print('SHOT',v,f'{time.time()-t:.0f}s',flush=True)
