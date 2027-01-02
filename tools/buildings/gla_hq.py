"""Three ideas for the GLA command center, 1.2 times the size of the original (136 x 128 units). Way out for the worker: the middle of the front, |x| < 9.
blender -b --factory-startup --python gla_hq.py -- <a|a2|b|c> <out folder> <draft|sheet|final> [view...]     views: hero game back side left"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from gla_kit import *; from gla_kit import _n
G=1.0; YARD=rect(-67,67,-67,59)
VIEWS=dict(hero=((-3,-3,49),(150,-356,232),51),game=((0,6,45),(0,-350,354),53),back=((0,1,47),(-172,318,230),51),side=((0,-2,46),(345,58,180),51),left=((0,-2,46),(-310,-180,196),51))
def slopeq(x0,x1,y0,y1,z0,z1,i): lo,hi=rect(x0,x1,y0,y1),rect(x0,x1,y0,y1,i); return [((*lo[k],z0),(*lo[(k+1)%4],z0),(*hi[(k+1)%4],z1),(*hi[k],z1)) for k in range(4)]
def clutter(P,x,y,seed=1,z=G):
    r=random.Random(seed); crate(P,x,y,z,4.6,3.6,3.2,r.uniform(-.2,.2)); crate(P,x+.3,y,z+3.3,3.4,2.8,2.4,r.uniform(-.3,.3)); crate(P,x+5,y-.8,z,3.6,3.6,3.4,r.uniform(-.3,.3)); crate(P,x-5,y+.4,z,3.8,2.8,2.2,r.uniform(-.3,.3),'green')
def drums(P,x,y,z=G,ms=('rust','tan','green','rust')): [barrel(P,x+a,y+b,z,m) for (a,b),m in zip(((0,0),(3,.4),(1.4,2.9),(4.6,3.0),(-1.6,2.7)),ms)]
def portal(P,y0=-25,Y0=-17):
    """high gate with a pointed arch, band of tiles and boarded doors"""
    archwall(P,0,y0,Y0+3,G,13,35,7.4,13.5,23,'mud'); adobe(P,(-13.4,13.4,y0-.4,Y0+3.4),34.2,37.2,.1,.8,.15,'mud',.6); [adobe(P,(k*14-2.6,k*14+2.6,y0-1.2,Y0+2),G,39.5,.7,.9,.2,'mud',1.1) for k in (1,-1)]; bx(P,-7.6,7.6,y0+4.6,y0+6.4,G,23.5,'woodd',0)
    for k in (1,-1): bx(P,min(k*9,k*11.3),max(k*9,k*11.3),y0-.45,y0+.5,4,26.6,'tile',.05); [bx(P,min(k*q,k*(q+.45)),max(k*q,k*(q+.45)),y0-.7,y0+.5,3.6,31.6,'mudd',.1) for q in (8.4,11.4)]
    bx(P,-11.3,11.3,y0-.45,y0+.5,26.6,31.2,'tile',.05); bx(P,-11.9,11.9,y0-.75,y0+.5,31.2,32,'mudd',.1); bx(P,-8.8,8.8,y0-.75,y0+.5,26.0,26.6,'mudd',.1)
    A=archpts(7.4,G,13.5,23); [bar(P,(p[0],y0-.1,p[1]),(q[0],y0-.1,q[1]),.42,'mudd') for p,q in zip(A,A[1:])]
    for k in (1,-1): [bx(P,min(k*(q+.06),k*(q+1.36)),max(k*(q+.06),k*(q+1.36)),y0+3.9,y0+4.7,G+.1,13.5+9*(1-((q+.7)/7.6)**1.7)-.2,'wood',.06) for q in (.1,1.5,2.9,4.3,5.7)]; [bx(P,min(k*.3,k*7),max(k*.3,k*7),y0+3.5,y0+4,z,z+.9,'rust',.05) for z in (3.2,8.2,13)]; [P.lathe((k*q,y0+3.55,z+.45),(0,-1,0),[(0,.34),(.25,.2)],8,mat='steel') for q in (1,2.8,4.6,6.4) for z in (3.2,8.2,13)]; hoop(P,(k*1.3,y0+3.3,7),(0,-1,0),[(0,.8),(.25,.8),(.25,.55),(0,.55)],16,'brass')
    bx(P,-10,10,y0-4,y0,G-.5,G+.45,'mudd',.15); bx(P,-7.4,7.4,y0,y0+5,G-.5,G+.45,'mudd',0)
def gateposts(P):
    for k in (1,-1):
        x=k*14.5; adobe(P,(x-4.2,x+4.2,-64.5,-56),G,25,1.1,.8,.2,top=.8); adobe(P,(x-4.9,x+4.9,-65.2,-55.3),G,4,.6,.9,.2,'mudd')
        for z0,z1,m in ((9,11.4,'team'),(15.5,18.1,'tile'),(21,22.6,'team')): i=1.1*(z0-1)/24-.5; prism(P,rect(x-4.2,x+4.2,-64.5,-56,i),z0,rect(x-4.2,x+4.2,-64.5,-56,i+.1),z1,m,.1)
        prism(P,rect(x-4.4,x+4.4,-64.7,-55.8),25,rect(x-4.4,x+4.4,-64.7,-55.8),26,'mudd',.2); prism(P,rect(x-3.6,x+3.6,-63.9,-56.6),26,rect(x-.3,x+.3,-60.5,-60),30,'mudd',.2)
        for j in range(3): sheetp(P,(k*(10.2+.1*j),-55+3.1*j),(k*(10.2+.1*j),-52+3.1*j),11.2+(j==1)*.6,G+.6,('scrap','scrapb','scrap')[j],.25)
        [bar(P,(k*10.7,-55.4,z),(k*10.7,-45.6,z),.25,'rust') for z in (3,7,11)]; [bar(P,(k*10.7,y,G),(k*10.7,y,12.4),.28,'rust') for y in (-55.4,-45.6)]
def a():
    """A: the same fortress, grown up: mud-brick palace with a beaten copper dome, four corner towers, walled yard"""
    P=P_(); base(P,YARD)
    # hall, with its roof terrace
    X0,X1,Y0,Y1=-33,33,-17,45; adobe(P,(X0,X1,Y0,Y1),G,25,1.4,1.6,.45,top=.4); adobe(P,(X0-1.2,X1+1.2,Y0-1.2,Y1+1.2),G,5,1.0,1.8,.4,'mudd'); a_,b_,c_,d_=X0+1.4,X1-1.4,Y0+1.4,Y1-1.4; bx(P,a_+1,b_-1,c_+1,d_-1,24.6,25.1,'mudroof',0)
    for q in ((a_,b_,c_,c_+1.8),(a_,b_,d_-1.8,d_),(a_,a_+1.8,c_,d_),(b_-1.8,b_,c_,d_)): adobe(P,q,23.8,28.6,.1,.6,.18,'mud',.6,.5)
    for x,y in ((a_,c_),(b_,c_),(b_,d_),(a_,d_)): sx,sy=(1 if x<0 else -1),(1 if y<10 else -1); adobe(P,(min(x-sx*.3,x+5*sx),max(x-sx*.3,x+5*sx),min(y-sy*.3,y+5*sy),max(y-sy*.3,y+5*sy)),22,33,.6,.8,.2,'mud',1.0)
    toron(P,X0,X1,Y0,Y1,G,25,1.4,(20.8,),'RBL',8); [beam(P,(x,Y0+2,20.8),(x,Y0-1.6,20.8),.42,'wood') for x in (-29,-24,-19,19,24,29)]
    [shutter(P,(x,Y0+.75,11),(0,-1,0),4.2,6) for x in (-23.5,23.5)]; [shutter(P,(k*(X1-.75),y,11),(k,0,0),4.2,6) for k in (1,-1) for y in (-5,8,21,34)]; [shutter(P,(x,Y1-.75,11),(0,1,0),4.2,6) for x in (-23,-8,8,23)]
    # portal
    portal(P)
    # drum and dome
    C=(0,14); R=25.5; o=lambda r,n=16:[(C[0]+r*math.cos(t),C[1]+r*math.sin(t)) for t in (2*math.pi*(i+.5)/n for i in range(n))]
    prism(P,o(R+.8),25,o(R+.5),27.2,'mudd',.25); prism(P,o(R),27,o(R-.3),35.2,'mud',.2); prism(P,o(R+.25),32.2,o(R+.2),35.2,'tile',.1); prism(P,o(R+1.3),35.2,o(R+1.5),36.2,'team',.15); prism(P,o(R+.9),36.2,o(R+.3),37,'mudd',.15)
    for i in range(16): t=2*math.pi*(i+1)/16; n=V((math.cos(t),math.sin(t),0)); q=R*math.cos(math.pi/16)-.1; shutter(P,V((*C,27.9))+n*q,n,2.6,3.4)
    S=dome(P,(*C,37),24.6,27,'brass',80,24,.17); zr=lambda z:next((r0+(r1-r0)*(z-z0)/(z1-z0) for (z0,r0),(z1,r1) in zip(S,S[1:]) if z0<=z<=z1),0)
    for z0 in (7.5,15,21.5): hoop(P,(*C,37+z0),(0,0,1),[(0,zr(z0)-.2),(0,zr(z0)+.1),(.3,zr(z0+.3)+.1),(.3,zr(z0+.3)-.2)],80,'brass')
    for t0,t1,z0,z1,m in ((math.pi/12*(k+.07),math.pi/12*(k+.93),z0,z1,'copper') for k,z0,z1 in ((-7,.4,7.3),(-10,8,14.8),(-3,8,14.8),(-2,8,14.8),(5,.4,7.3),(10,8,14.8))):
        g=[[(C[0]+(zr(z0+(z1-z0)*j/5)+e)*math.cos(t0+(t1-t0)*i/5),C[1]+(zr(z0+(z1-z0)*j/5)+e)*math.sin(t0+(t1-t0)*i/5),37+z0+(z1-z0)*j/5) for j in range(6) for i in range(6)] for e in (.05,.34)]; F=[[j*6+i,j*6+i+1,(j+1)*6+i+1,(j+1)*6+i] for j in range(5) for i in range(5)]; e=[0,1,2,3,4,5,11,17,23,29,35,34,33,32,31,30,24,18,12,6]; P.add(g[1]+g[0],F+[[e[i],e[(i+1)%20],e[(i+1)%20]+36,e[i]+36] for i in range(20)],mat=m,smooth=True,bevel=0)
    P.lathe((*C,63.4),(0,0,1),[(0,2.6),(.8,2.7),(1.2,1.2),(2.2,1.0),(3,2.0),(4,2.0),(5,.9),(5.6,.8),(6.2,1.3),(7,1.3),(7.6,.5),(15,.08)],28,mat='brass')
    # towers
    T={}
    for n,(x0,x1,y_0,y_1,z1) in dict(fl=(-66,-43,-64,-41,31),fr=(43,66,-64,-41,31),bl=(-66,-43,34,57,31),br=(41,66,32,57,37)).items():
        z,q=tower(P,x0,x1,y_0,y_1,G,z1,2.2); T[n]=(z,q); sd=('L' if n[1]=='l' else 'R')+('F' if n[0]=='f' else 'B'); toron(P,x0,x1,y_0,y_1,G,z1,2.2,(z1-4,),'FRBL',5); toron(P,x0,x1,y_0,y_1,G,z1,2.2,(z1-13.5,),sd,5); m=(x0+x1)/2; my=(y_0+y_1)/2; e=lambda h:2.2*(h-G)/(z1-G)-.3
        for h in (10.5,19.5 if z1<35 else 26): [shutter(P,(m+k*4.6,y_0+e(h+2),h),(0,-1,0),2.0,4.6) for k in ((1,-1) if h>12 else (0,))]; [shutter(P,(m+k*4.6,y_1-e(h+2),h),(0,1,0),2.0,4.6) for k in ((1,-1) if h>12 else (0,))]; [shutter(P,(x0+e(h+2),my+k*4.6,h),(-1,0,0),2.0,4.6) for k in ((1,-1) if h>12 else (0,))]; [shutter(P,(x1-e(h+2),my+k*4.6,h),(1,0,0),2.0,4.6) for k in ((1,-1) if h>12 else (0,))]
        adobe(P,(x0-.5,x1+.5,y_0-.5,y_1+.5),G,4.4,.8,1.6,.4,'mudd')
        if n!='br': a0,b0,c0,d0=q; Z=[z+10.5,z+10.5,z+8.2,z+8.2]; cs=[(a0+1.2,c0+1.2),(b0-1.2,c0+1.2),(b0-1.2,d0-1.2),(a0+1.2,d0-1.2)]; [pole(P,x,y,z-1,h+.6) for (x,y),h in zip(cs,Z)]; tarp(P,[(x+(.9 if x>m else -.9),y+(.9 if y>my else -.9),h) for (x,y),h in zip(cs,Z)],2.6,'tarp',seed=hash(n)%7*0+ord(n[1])); flagp(P,a0+.6 if n[1]=='l' else b0-.6,c0+.6,z+5,18,d=(-1 if n[1]=='l' else 1),seed=ord(n[0]))
        if n[0]=='f': a0,b0,c0,d0=q; bags(P,[(a0+4,c0+.8,z+2.9),(b0-4,c0+.8,z+2.9)],2); crate(P,m+3,my+3,z,4,3,2.6,.3,'green'); pole(P,m-2,c0+4,z,z+4,.25,'steel'); beam(P,(m-2,c0+6.5,z+4.6),(m-2,c0-3.5,z+5),.28,'dsteel'); bx(P,m-2.5,m-1.5,c0+3.4,c0+6.4,z+4,z+5.1,'dsteel')
    z,(x0,x1,y_0,y_1)=T['br']; mast(P,x1-5,y_1-5.5,z,26,3); bx(P,x0+3,x0+10,y_1-7,y_1-3,z,z+5,'green',.2); louver(P,x0+4,x0+9,y_1-7,z+1,z+4.2); cyl(P,x0+8,y_0+6.5,z,1.0,6.5,'steel',seg=18); gdish(P,(x0+7.6,y_0+5.4,z+10.2),7.6,(-.35,-.72,.60)); whip(P,x1-4,y_0+4,z,20)
    # yard walls, gate
    awall(P,(-42,-59),(-17.5,-60),13,4.2); awall(P,(42,-59),(17.5,-60),13,4.2); awall(P,(-61,-41.5),(-61,35),13,4.2); awall(P,(61,-41.5),(61,33),13,4.2); awall(P,(-43,52),(42,52),13,4.2)
    gateposts(P)
    [sheetp(P,(x,-61.6),(x+5.4,-61.8),8+j%2,G+1.5+j*.3,('scrap','scrapb','sheett')[j%3]) for j,x in enumerate((24,29.2))]; [sheetp(P,(-63.5,y+5.6),(-63.5,y),8.5,G+1.2,m) for y,m in ((-6,'scrapb'),(-.2,'scrap'))]; [sheetp(P,(63.5,y),(63.5,y+5.6),8.5,G+1.2,m) for y,m in ((6,'scrap'),)]; [sheetp(P,(x+5.5,54.5),(x,54.5),8.6,G+1.4,m) for x,m in ((-20,'scrap'),(-14.3,'scrapb'),(18,'scrap'))]
    bags(P,[(24,-66.5,G),(33,-66.5,G),(37,-63.5,G)],4); bags(P,[(-20,-66.5,G),(-29,-66.5,G)],4)
    # life in the yard
    p=[(-58,8),(-37,8),(-37,26),(-58,26)]; [pole(P,x,y,G,h) for (x,y),h in zip(p,(13,15,15,13))]; tarp(P,[(x,y,h) for (x,y),h in zip(p,(13,15,15,13))],2.4,'tarpt',seed=5); clutter(P,-49,16,3); crate(P,-46,22,G,5,4,3.6,.1); drums(P,-55,11)
    clutter(P,-24,-27,7); drums(P,24,-24,ms=('rust','green','tan')); generator(P,50,20,G); path(P,[(46,23,2),(41,26,2),(35.4,26,2),(35.4,26,14),(34,26,14)],.25,'dsteel'); tyres(P,54,6,G,4,1); tyres(P,49.5,5,G,2,2); watertank(P,-24,36,25.1,3.6,6.5); ac(P,23.5,-8,25.1,5,4,3.6,'tan'); crate(P,-25,-8,25.1,4,3.4,3,.2)
    return P,[('techtruck',(47.5,-17,G),-1.8)],VIEWS
def towerdress(P,x0,x1,y0,y1,z1,i,sides,tarpm='tarp',door=False):
    """timber ends, shutters, plinth of a square tower"""
    m,my=(x0+x1)/2,(y0+y1)/2; e=lambda h:i*(h-G)/(z1-G)-.3; toron(P,x0,x1,y0,y1,G,z1,i,(z1-4,),'FRBL',5); toron(P,x0,x1,y0,y1,G,z1,i,(z1-13.5,),sides,5); adobe(P,(x0-.5,x1+.5,y0-.5,y1+.5),G,4.4,.8,1.6,.4,'mudd')
    for h in (10.5,19.5):
        for k in ((1,-1) if h>12 else (0,)): shutter(P,(m+k*4.6,y0+e(h+2),h),(0,-1,0),2.0,4.6); shutter(P,(m+k*4.6,y1-e(h+2),h),(0,1,0),2.0,4.6); shutter(P,(x0+e(h+2),my+k*4.6,h),(-1,0,0),2.0,4.6); shutter(P,(x1-e(h+2),my+k*4.6,h),(1,0,0),2.0,4.6)
def canopy(P,x0,x1,y0,y1,z,h,mat,sag=2.6,seed=0,n=14):
    """cloth on four poles; h: heights at (front left, front right, back right, back left)"""
    q=[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]; m,my=(x0+x1)/2,(y0+y1)/2; [pole(P,x,y,z-.5,z+w+.6) for (x,y),w in zip(q,h)]; tarp(P,[(x+(.9 if x>m else -.9),y+(.9 if y>my else -.9),z+w) for (x,y),w in zip(q,h)],sag,mat,n,seed=seed)
def a2():
    """A2: design A taken further: the dome stands on its own hall at the side, a command keep beside it, and the yard is a working GLA camp"""
    P=P_(); base(P,YARD)
    # entrance hall with the gate of design A, roof terrace on the right, two mud domes on the left
    z,(a_,b_,c_,d_)=hall(P,-27,27,-17,12,22,1.2,teeth=5.2); portal(P); toron(P,-27,27,-17,12,G,22,1.2,(18.4,),'RL',5); [beam(P,(x,-15,18.4),(x,-18.4,18.4),.42,'wood') for x in (-24,-20,-16.6,16.6,20,24)]; [shutter(P,(k*21,-16.3,9),(0,-1,0),3.8,5.6) for k in (1,-1)]; [shutter(P,(k*26.3,y,9),(k,0,0),3.4,5.2) for k in (1,) for y in (-9,3)]
    muddome(P,-20,-7.5,z,5.0); muddome(P,-20,4,z,5.0); canopy(P,14,25,-12,8,z,(9.5,9.5,11,11),'tarpt',2.2,3); crate(P,18,4,z,4.4,3.6,3.2,.1,'green'); crate(P,22.5,3,z,3.4,3.2,2.6,-.2); barrel(P,17,-1,z,'rust'); bags(P,[(16,-14.8,z+2.5),(24,-14.8,z+2.5)],2); [banner(P,k*14-1.9,k*14+1.9,-26.1,19,33.5) for k in (1,-1)]
    # domed hall at the left: three square floors, two eight-sided ones, drum, dome
    X0,X1,Y0,Y1,H1,I=-46,3,7,53,54,2.5; z,(a_,b_,c_,d_)=hall(P,X0,X1,Y0,Y1,H1,I,horn=4.5,teeth=5.6); C=(-21.5,30); e=lambda h:I*(h+2-G)/(H1-G)-.15; toron(P,X0,X1,Y0,Y1,G,H1,I,(20.6,35.4,50.2),'FBL',9); toron(P,X0,X1,Y0,Y1,G,H1,I,(50.2,),'R',8)
    for h in (24,38.6): lg=I*(h-G)/(H1-G); adobe(P,(X0+lg-.9,X1-lg+.9,Y0+lg-.9,Y1-lg+.9),h-1,h+.8,.1,1.6,.12,'mudd',.5)      # ledges between the floors
    [shutter(P,(x,Y0+e(41.5),41.5),(0,-1,0),3.2,5.6) for x in (-39,-32,-10.5,-3.5)]; lookout(P,(-21.4,Y0+e(40.5)+.3,40),(0,-1,0),8,8.5); [shutter(P,(x,Y1-e(41.5),41.5),(0,1,0),3.2,5.6) for x in (-30,-21.5,-13)]; lookout(P,(-37.5,Y1-e(40.5)-.3,40),(0,1,0),7,8.5); lookout(P,(-5.5,Y1-e(40.5)-.3,40),(0,1,0),7,8.5)
    lookout(P,(X0+e(40.5)+.3,30,40),(-1,0,0),8.5,8.5); [shutter(P,(X0+e(41.5),y,41.5),(-1,0,0),3.2,5.6) for y in (13,20,40,47)]; [shutter(P,(X1-e(41.5),y,41.5),(1,0,0),3.0,5.0) for y in (11.5,)]; [shutter(P,(X1-e(45),y,44.6),(1,0,0),2.6,3.6) for y in (26,34,45)]
    [shutter(P,(x,Y0+e(12),12),(0,-1,0),3.8,5.6) for x in (-39.5,-31)]; [shutter(P,(x,Y1-e(11),11),(0,1,0),4,6) for x in (-39,-28,-4)]; [shutter(P,(X0+e(11),y,11),(-1,0,0),4,6) for y in (15,25)]
    [shutter(P,(x,Y0+e(28),28),(0,-1,0),3.2,5.6) for x in (-26,-17,-1.5)]; lookout(P,(-36,Y0+e(27)+.3,26.5),(0,-1,0),7.5,8.5); [shutter(P,(x,Y1-e(28),28),(0,1,0),3.2,5.6) for x in (-40,-31.5,-11.5,-3)]; lookout(P,(-21.5,Y1-e(27)-.3,26.5),(0,1,0),8.5,8.5); [shutter(P,(X0+e(28),y,28),(-1,0,0),3.2,5.6) for y in (12,20.5,29)]; [shutter(P,(X0+e(28)+.1,y,33.5),(-1,0,0),2.4,3.0) for y in (40,48)]
    shutter(P,(-9.5,Y0+e(26),24.9),(0,-1,0),4.4,8.2,'green'); stairs(P,-12.2,-6.8,-1.5,22.1,Y0+.6,24.9,'wood'); bx(P,-12.2,-6.8,Y0-.4,Y0+2,24.3,24.9,'wood',.05)      # door from the roof of the entrance hall
    [adobe(P,(x-2.2,x+2.2,Y1-2,Y1+2.6),G,19,1.0,.9,.25,'mudd',1.0) for x in (-45,-33.5,-21.5,-9.5,2)]; rugw(P,-18.6,-12.4,Y1-.9,7.5,20.0,1,'rug'); [banner(P,x-1.9,x+1.9,Y0+I-.3,40,56) for x in (-27.8,-15)]
    og=lambda r:[(C[0]+r*math.cos(t),C[1]+r*math.sin(t)) for t in (math.pi/4*(q+.5) for q in range(8))]; R8,z3=20.3,79.5; ap=math.cos(math.pi/8)
    adobe(P,og(R8+.9),z-.6,z+3.2,.5,1.0,.15,'mudd',.6); adobe(P,og(R8),z,z3,1.5,1.0,.25,'mud',.4); adobe(P,og(R8+.15),z+12.6,z+14.4,.1,1.0,.08,'mudd',.5); prism(P,og(R8+.05),z+10.4,og(R8-.05),z+12.6,'team',.1); prism(P,og(R8-.6),z3-3.4,og(R8-.7),z3-.9,'tile',.08); prism(P,og(R8-.1),z3-.9,og(R8+.1),z3+.3,'mudd',.2); prism(P,og(R8-.2),z3+.3,og(R8-.4),z3+1.2,'mudd',.15)
    for q in range(8):
        t=math.pi/4*(q+1); n=V((math.cos(t),math.sin(t),0)); w=V((-n.y,n.x,0)); [shutter(P,V((*C,z+3.4))+n*(R8*ap-.4)+w*u,n,2.8,4.6) for u in (-3.5,3.5)]; (lookout(P,V((*C,z+14.6))+n*(R8*ap-.7),n,7,8) if q%2 else [shutter(P,V((*C,z+15.9))+n*(R8*ap-1.1)+w*u,n,2.6,4.8) for u in (-3.3,3.3)])
    z=z3+.8; R=17.2; o=lambda r,n=16:[(C[0]+r*math.cos(t),C[1]+r*math.sin(t)) for t in (2*math.pi*(i+.5)/n for i in range(n))]; prism(P,o(R+.8),z-1,o(R+.4),z+1.4,'mudd',.25); prism(P,o(R),z+1.2,o(R-.3),z+8.4,'mud',.2); prism(P,o(R+1.0),z+8.0,o(R+1.1),z+9.0,'team',.15); prism(P,o(R+.6),z+9.0,o(R+.1),z+9.9,'mudd',.15)
    for i in range(16): t=2*math.pi*(i+1)/16; n=V((math.cos(t),math.sin(t),0)); shutter(P,V((*C,z+2.8))+n*(R*math.cos(math.pi/16)-.1),n,2.0,3.4)
    D=z+9.8; NR,BU=24,.030; rz=melon(P,(*C,D),16.5,24.5,NR,bulge=BU,sub=4); spire(P,(*C,D+25),.95)
    for k,u0,u1,m in ((16.5,.10,.24,'copper'),(17.5,.10,.24,'copper'),(19.5,.34,.50,'copper'),(22.5,.12,.27,'copper'),(7.5,.12,.27,'copper'),(4.5,.34,.50,'copper'),(11.5,.34,.50,'copper')):      # new sheets between two ribs
        w=2*math.pi/NR; k0=w*k; f=lambda a:1-BU*(1-abs(math.sin(a*NR/2)))**2*1.6; u_=lambda v:k0+(v-.5)*w*.84; at=lambda u,v,e:(C[0]+(rz(u)*f(u_(v))+e)*math.cos(u_(v)),C[1]+(rz(u)*f(u_(v))+e)*math.sin(u_(v)),D+24.5*u)
        g=[[at(u0+(u1-u0)*j/5,i/5,e) for j in range(6) for i in range(6)] for e in (.03,.24)]; F=[[j*6+i,j*6+i+1,(j+1)*6+i+1,(j+1)*6+i] for j in range(5) for i in range(5)]; e=[0,1,2,3,4,5,11,17,23,29,35,34,33,32,31,30,24,18,12,6]; P.add(g[1]+g[0],F+[[e[i],e[(i+1)%20],e[(i+1)%20]+36,e[i]+36] for i in range(20)],mat=m,smooth=True,bevel=0)
    [muddome(P,x,y,54.1,3.2) for x,y in ((-39,14),(-4,14),(-39,46),(-4,46))]
    # command keep at the right: two steps, wooden bay windows, the big dish
    hall(P,1,43,10,51,30,2.0,horn=3); z,(a_,b_,c_,d_)=hall(P,5,40,17,49,43,1.6,plinth=27,horn=4.5,teeth=5.5); toron(P,1,43,10,51,G,30,2.0,(25.6,),'FRB',8); toron(P,5,40,17,49,G,43,1.6,(38.6,),'FRBL',7)
    lookout(P,(34,11.0,13),(0,-1,0),7.5,8.5); lookout(P,(41.7,24,13),(1,0,0),8,8.5); lookout(P,(41.7,40,13),(1,0,0),8,8.5); lookout(P,(22.5,50.0,13),(0,1,0),8.5,8.5); [shutter(P,(x,49.9,11),(0,1,0),3.6,5.4) for x in (9.5,35.5)]; [shutter(P,(x,18.3,32.6),(0,-1,0),3.4,4.8) for x in (13,22.5,32)]; [shutter(P,(38.8,y,32.6),(1,0,0),3.4,4.8) for y in (26,40)]; [shutter(P,(x,47.8,32.6),(0,1,0),3.4,4.8) for x in (13,31)]; rugw(P,27.3,32.5,11.5,18,31.8,-1,'rug');
    bx(P,11,17,40,46,z,z+1.2,'conc',.1); cyl(P,30,32,z,3.4,2.0,'conc',2.9); cyl(P,30,32,z+2,1.5,6.5,'pv',seg=24); bx(P,27.6,32.4,30.6,34.6,z+7,z+11,'pv',.2); gdish(P,(30,28.4,z+14.5),11.5,(.16,-.74,.62)); canopy(P,8.5,19,20.5,33,z,(9.5,9.5,8,8),'tarpt',2.2,6); crate(P,13,28,z,4.4,3.4,3,.1,'green'); bx(P,10.5,17,23,26,z+2.3,z+2.8,'wood',.05); [pole(P,x,y,z,z+2.3,.22) for x in (11,16.5) for y in (23.4,25.6)]; watertank(P,13.8,43,z+1.0,2.9,5.6); ac(P,34,43,z,6,4.6,4,'tan'); ac(P,25,43.5,z,5,4.4,3.8,'white'); [whip(P,x,y,z,h) for x,y,h in ((37,46,22),(21.5,46,17),(8.5,37,20))];
    bags(P,[(4,12.2,32.6),(20,12.2,32.6)],2)
    # four corners, each one different
    x0,x1,y0,y1=-66,-43,-64,-41; z,q=tower(P,x0,x1,y0,y1,G,33,2.2); towerdress(P,x0,x1,y0,y1,33,2.2,'LF'); canopy(P,q[0]+1.2,q[1]-1.2,q[2]+1.2,q[3]-1.2,z,(10.5,10.5,8.4,8.4),'tarp',2.6,1); flagp(P,q[0]+.6,q[2]+.6,z+5,19,11,6.5,d=-1); bags(P,[(q[0]+4,q[2]+.8,z+2.9),(q[1]-4,q[2]+.8,z+2.9)],2); pole(P,-56,q[2]+4,z,z+4,.25,'steel'); beam(P,(-56,q[2]+6.5,z+4.6),(-56,q[2]-3.5,z+5),.28,'dsteel'); bx(P,-56.5,-55.5,q[2]+3.4,q[2]+6.4,z+4,z+5.1,'dsteel'); crate(P,-51,-50,z,4,3,2.6,.3,'green');
    bcx,bcy=54,-52; P.lathe((bcx,bcy,G),(0,0,1),[(0,13.9),(3.4,13.4),(3.6,13.0),(10,12.4),(21,11.6),(25.2,11.4),(25.9,10.8),(25.9,10.1),(25.2,9.7),(21.6,9.7),(21.5,9.6),(21.5,.05)],48,mat='mud'); prism(P,[(bcx+11.97*math.cos(t),bcy+11.97*math.sin(t)) for t in (2*math.pi*i/48 for i in range(48))],18.2,[(bcx+11.85*math.cos(t),bcy+11.85*math.sin(t)) for t in (2*math.pi*i/48 for i in range(48))],20.2,'team',.1)   # round bastion with the gun
    for i in range(14): t=2*math.pi*i/14; d=V((math.cos(t),math.sin(t),0)); beam(P,V((bcx,bcy,15.6))+d*11,V((bcx,bcy,15.6))+d*(14.2+nz(d,2)*.5),.42,'wood')
    [shutter(P,V((bcx,bcy,7))+V((math.cos(t),math.sin(t),0))*12.55,(math.cos(t),math.sin(t),0),2.0,4.4) for t in (-2.5,-1.75,-1.0,-.2,.6)]; aagun(P,bcx,bcy,22.6,-1.35,.62); [bags(P,[(bcx+10.6*math.cos(t),bcy+10.6*math.sin(t),26.7),(bcx+10.6*math.cos(t+.5),bcy+10.6*math.sin(t+.5),26.7)],2) for t in (2*math.pi*i/12 for i in range(12)) if not 1.3<t<2.9]; crate(P,bcx-5.5,bcy+5.2,22.5,3.4,2.4,2,.6,'green')
    x0,x1,y0,y1=-66,-44,34,57; z,q=tower(P,x0,x1,y0,y1,G,31,2.0); towerdress(P,x0,x1,y0,y1,31,2.0,'LB'); scaffold(P,-65,-45,58.6,62.6,0,30,(10,20,29)); watertank(P,-50.5,49,z,3.4,6.6); crate(P,-59,47,z,4,3.4,3,.2); [beam(P,(-62+2.2*i,50,z+.4),(-61.5+2.2*i,38,z+.4),.34,'wood') for i in range(3)]; gdish(P,(-52,39.5,z+5.6),3.2,(-.35,-.72,.6)); cyl(P,-52,40,z,.35,4.6,'steel',seg=12); wladder(P,(-62.5,33.0-5.5,G),(-62.5,35.0,31))
    x0,x1,y0,y1=43,66,34,57; z,q=tower(P,x0,x1,y0,y1,G,48,3.0); towerdress(P,x0,x1,y0,y1,48,3.0,'RB'); e=lambda h:3.0*(h-G)/47-.3; [(shutter(P,(54.5+k*4,y0+e(h+2),h),(0,-1,0),2.0,4.6),shutter(P,(x1-e(h+2),45.5+k*4,h),(1,0,0),2.0,4.6),shutter(P,(54.5+k*4,y1-e(h+2),h),(0,1,0),2.0,4.6)) for h in (28.5,) for k in (1,-1)]; prism(P,rect(x0,x1,y0,y1,3.0*37.5/47-.25),38.5,rect(x0,x1,y0,y1,3.0*40/47-.25),41,'tile',.1)
    mast(P,59.5,51,z,27,3); speakers(P,49,38.6,z+9.5,(-1.57,-2.9,.2)); beam(P,(49,38.6,z),(49,38.6,z+10),.25,'steel'); bx(P,48,54,49,53,z,z+4.6,'khaki',.2); louver(P,49,53,49,z+1,z+3.8); gdish(P,(60.5,39.6,z+5.6),3.6,(.3,-.72,.6)); cyl(P,60.5,40.2,z,.4,4.6,'steel',seg=12); cyl(P,50,44,z,.1,.1,'steel')
    # yard walls: gate, a breach at the left that was filled up, scrap iron
    awall(P,(-42,-59),(-17.5,-60),13,4.2); awall(P,(43,-59),(17.5,-60),13,4.2); gateposts(P); merlons(P,(-41,-59.1,0),(-20,-59.9,0),G+12.6,4,2.6); merlons(P,(20,-59.9,0),(41,-59.1,0),G+12.6,4,2.6); awall(P,(-61,-41.5),(-61,-20),13,4.2); awall(P,(-61,-3),(-61,35),13,4.2); awall(P,(-61,-21),(-61,-2),4.6,4.6,sag=2.4); [bags(P,[(x,-20,G+y),(x,-3.5,G+y)],n) for x,y,n in ((-62,4,6),(-60,4,6),(-64.3,0,4))]; sheetp(P,(-57.6,-14),(-57.6,-8),9,G+1,'scrap'); awall(P,(61,-40.5),(61,35),13,4.2)
    [sheetp(P,(x,-61.9),(x+5.4,-62.1),8+j%2,G+1.5+j*.3,('scrap','scrapb','sheett')[j%3]) for j,x in enumerate((22,27.3))]; sheetp(P,(-36,-61.5),(-30.4,-61.7),8.5,G+1.4,'scrapb'); [sheetp(P,(63.5,y),(63.5,y+5.6),8.5,G+1.2,m) for y,m in ((-6,'scrapb'),(-.2,'scrap'),(20,'scrap'))]; [hedgehog(P,x,y,.6,3.4,t) for x,y,t in ((-23,-66,.3),(-31,-66.5,1.1),(23,-66.3,.8),(31.5,-66,.1))];
    # yard, left: awning on the hall, tunnel mouth, fuel
    p=[(-44.5,8.6,15),(-28.5,8.6,15),(-29.5,-9,10.5),(-44,-9,10.5)]; tarp(P,p,2.4,'tarp',16,seed=4); [pole(P,x,y,G,h+.6) for x,y,h in p[2:]]; crate(P,-41,3,G,5,4,3.6,.05); crate(P,-35.5,4,G,4,3.6,3,-.1,'green'); crate(P,-40.6,3,G+3.7,3.6,3,2.4,.3); drums(P,-34,-3,ms=('rust','tan','green')); bx(P,-43,-38.6,-6,-3,G+2.6,G+3.1,'wood',.05); [pole(P,x,y,G,G+2.6,.22) for x in (-42.6,-39) for y in (-5.6,-3.4)]
    tunnel(P,-33,-37,G); fueltank(P,-53,20,G,18,3.2); drums(P,-49,7.5,ms=('rust','rust','tan','green')); generator(P,-51,-30,G); path(P,[(-46,-26.5,1.4),(-28.5,-14,1.4),(-28.5,-14,17)],.25,'dsteel')
    # yard, right: missile under a net, tools, tyres
    missile(P,52,7,G,37); p=[(44.5,13,15.5),(59.4,13,15.5),(59.4,32,14),(44.5,32,14)]; [pole(P,x,y,G,h+.6,.42) for x,y,h in p]; tarp(P,p,2.6,'tarpg',18,1.2,.45,2); tyres(P,45.5,-24,G,4,1); tyres(P,50.2,-25.5,G,2,2); crate(P,39.5,-2,G,4.6,3.8,3.4,.1,'green'); crate(P,39.3,-2,G+3.5,4,3,2.6,-.1,'green'); drums(P,31.5,-12,ms=('green','rust','tan')); clutter(P,35,5,8)
    # cables and pennants between the roofs
    T=(54.5,39,51); cable(P,(59.5,51,63),(37,46,60),2.5); cable(P,(-45.5,-43.5,38.5),(-20,-7.5,30.5),4); cable(P,(54,39,50),(34,20,46),2); bunting(P,(-44.5,-43,35),(-14,-22,38.5),4,11); bunting(P,(14,-22,38.5),(46,-44,29),4.5,11)
    return P,[('techtruck',(31,-40,G),3.30)],VIEWS
def b():
    """B: an unfinished concrete block that was taken over: open frame, brick and scrap iron in the gaps, tarpaulins, containers beside it"""
    P=P_(); base(P,YARD,'earth'); r=random.Random(4); XS=[-60,-47,-34,-21,-7,7,20]; YS=[-20,-4,12,28,44]; F=[G,14.5,28,41.5]; t=1.5
    def slab(x0,x1,y0,y1,z,band=None): bx(P,x0-1.8,x1+1.8,y0-1.8,y1+1.8,z-t,z,'conc',.18); band and bx(P,x0-1.95,x1+1.95,y0-1.95,y1+1.95,z-1.25,z-.25,band,.05)
    slab(-60,20,-20,44,F[1]); slab(-60,20,-20,44,F[2],'team'); slab(-60,-21,-20,44,F[3],'team'); bx(P,-61,21,-21,45,0,G+.9,'conc2',.2)
    for k,(z0,z1) in enumerate(zip(F,F[1:])):
        for x in XS:
            for y in YS:
                if (k<2 or x<=-21) and (x in (XS[0],XS[-1],-21) or y in (YS[0],YS[-1])): bx(P,x-1.3,x+1.3,y-1.3,y+1.3,z0,z1-t,'conc',.15)
    for x in XS:                                              # column stubs with bare reinforcement
        for y in YS:
            z=F[3] if x<=-21 else F[2]
            if x in (XS[0],XS[-1]) or y in (YS[0],YS[-1]) or x==-21:
                if x==-21 and z==F[3] or x!=-21: bx(P,x-1.2,x+1.2,y-1.2,y+1.2,z,z+2.2+.5*(nz((x,y,0),.3)),'conc',.25); [beam(P,(x+a*.75,y+b*.75,z+2),(x+a*.75+nz((x,y,a*3+b),.8)*.9,y+b*.75+nz((x,y,a+b*5),.8)*.9,z+5+nz((x,a,b),.9)*1.6),.1,'rust',5) for a in (1,-1) for b in (1,-1)]
    def bay(p,q,o,z0,z1,kind):
        """fills one opening between two columns. p,q: ends (x,y), o: outward"""
        p,q,o=V((*p,0)),V((*q,0)),V((*o,0)); d=(q-p).normalized(); p,q=p+d*1.3,q-d*1.3; L=(q-p).length; h=z1-t-z0; B=lambda a,b,c,e,i,j,m,v=.05:P.loft([[p+d*s+V((0,0,z0+u))+o*x for s,u in ((a,c),(b,c),(b,e),(a,e))] for x in (i,j)],mat=m,bevel=v)
        if kind in ('brick','block','mud'): B(0,L,0,h,-.8,.55,kind,0)
        if kind in ('wbrick','wblock','wmud'):                # the same with a boarded window
            m=kind[1:]; w=min(5,L*.45); B(0,L/2-w/2,0,h,-.8,.55,m,0); B(L/2+w/2,L,0,h,-.8,.55,m,0); B(L/2-w/2,L/2+w/2,0,3.8,-.8,.55,m,0); B(L/2-w/2,L/2+w/2,9,h,-.8,.55,m,0); B(L/2-w/2-.8,L/2+w/2+.8,9,9.9,-.6,.8,'conc',.1); B(L/2-w/2-.5,L/2+w/2+.5,3.3,3.9,-.6,.95,'conc',.1); n=5; [B(L/2-w/2+w*i/n+.05,L/2-w/2+w*(i+1)/n-.05,3.9,9,-.5,-.1+.1*(i%2),'wood',.03) for i in range(n)]; B(L/2-w/2,L/2+w/2,5,5.5,-.3,.15,'woodd',.03); B(L/2-w/2,L/2+w/2,7.5,8,-.3,.15,'woodd',.03)
        if kind=='scrap': n=max(2,round(L/4.2)); [B(L*i/n-.15,L*(i+1)/n+.15,-.1+.2*(i%2),h-(.0 if i%2 else .5),-.1+.25*(i%2),.15+.25*(i%2),('scrap','scrapb','sheett','scrap')[(i+int(abs(p.x)+abs(p.y)))%4],.03) for i in range(n)]; [B(-.1,L+.1,u,u+.5,.35,.75,'rust',.03) for u in (2.4,h-3)]
        if kind=='open':                                     # half-high wall, sandbags, cloth blind, a pale wall further in
            B(0,L,0,3.4,-.8,.55,'block',0); B(0,L,0,h,-9,-8.6,'mud',0); bags(P,[p+V((0,0,z0+3.3)),q+V((0,0,z0+3.3))],2); a,c=p+V((0,0,z0+h-.1))+o*.6,q+V((0,0,z0+h-.1))+o*.6; tarp(P,[a,c,c+o*5.5-V((0,0,3.2)),a+o*5.5-V((0,0,3.2))],.9,'tarp' if int(p.x+p.y)%2 else 'tarpg',8,.5,.2,int(p.x)); [beam(P,w+o*5.2-V((0,0,3.1)),V((w.x,w.y,z0+3.5)),.18,'wood',6) for w in (a+d*.4,c-d*.4)]
    front=[['wblock','brick','scrap','wmud',None,'wbrick'],['open','brick','brick','wbrick','open','scrap'],['wmud','open','scrap']]; back=[['brick','wblock','scrap','wbrick','block','wmud'],['wbrick','open','wblock','scrap','brick','wblock'],['scrap','wbrick','open']]
    for k in range(3):
        n=6 if k<2 else 3
        for i in range(n): front[k][i] and bay((XS[i],YS[0]),(XS[i+1],YS[0]),(0,-1),F[k]+(.9 if k==0 else 0),F[k+1],front[k][i]); bay((XS[i],YS[-1]),(XS[i+1],YS[-1]),(0,1),F[k]+(.9 if k==0 else 0),F[k+1],back[k][i])
        for j in range(4): bay((XS[0],YS[j+1]),(XS[0],YS[j]),(-1,0),F[k]+(.9 if k==0 else 0),F[k+1],(['scrap','wbrick','block','wmud'],['wblock','brick','open','wbrick'],['brick','wblock','scrap','open'])[k][j]); x=XS[n]; bay((x,YS[j]),(x,YS[j+1]),(1,0),F[k]+(.9 if k==0 else 0),F[k+1],(['brick','wblock','scrap','wbrick'],['open','scrap','wbrick','block'],['wbrick','open','brick','wblock'])[k][j])
    # way in: armoured doors out of ship plates, thick sandbag wings, concrete hood
    Y=-20; bx(P,-5.8,5.8,Y-.6,Y+.6,G,13,'steel',.1)
    for k in (1,-1):
        bx(P,min(k*.15,k*5.6),max(k*.15,k*5.6),Y-1.4,Y-.5,G+.4,12.2,'plate',.12); [bx(P,min(k*.5,k*5.3),max(k*.5,k*5.3),Y-1.9,Y-1.3,z,z+.8,'steel',.06) for z in (2.4,6.4,10.6)]; [P.lathe((k*q,Y-1.35,z),(0,-1,0),[(0,.3),(.25,.2)],8,mat='steel') for q in (1,2.9,4.8) for z in (4.6,8.8)]; bx(P,min(k*6.2,k*9.4),max(k*6.2,k*9.4),-34,Y-1,G,11.5,'conc',.4); bx(P,min(k*6.0,k*9.7),max(k*6.0,k*9.7),-34.4,-32.6,3.4,9.6,'team',.1); [bags(P,[(k*q,-35.5,G),(k*q,Y-2.5,G)],n_) for q,n_ in ((11,8),(13,7),(15,5))]
    bx(P,-10.4,10.4,-35,Y-1,11.5,13.1,'conc',.3); [bags(P,[(x0,y0,13.1),(x1,y1,13.1)],3) for x0,y0,x1,y1 in ((-9.6,-34,9.6,-34),(-9.4,-32.6,-9.4,-24),(9.4,-32.6,9.4,-24))]; [walllamp(P,x,-35,11.9) for x in (-3.5,3.5)]
    banner(P,-46,-35,-22.3,15.5,39.5);
    # roof: tank, mast, shade; terrace with the big dish
    Z=F[3]; watertank(P,-53,34,Z,4,7.5); watertank(P,-43.5,35.5,Z,3.3,6.5); mast(P,-27,36,Z,30,2); p=[(-57,-16),(-26,-16),(-26,6),(-57,6)]; h=(11.5,11.5,9,9); [pole(P,x,y,Z,Z+q) for (x,y),q in zip(p,h)]; tarp(P,[(x,y,Z+q) for (x,y),q in zip(p,h)],3.2,'tarpt',18,2.2,.4,3); bags(P,[(-58,-20,Z),(-23,-20,Z)],3); bags(P,[(-60,-18,Z),(-60,8,Z)],3); crate(P,-50,-6,Z,5,4,3.4,.2); crate(P,-44,-7,Z,4,4,3,-.2,'green'); bx(P,-37,-29,-8,-3,Z,Z+3.4,'wood',.1); ac(P,-36,20,Z,7,5,4.2,'tan'); adobe(P,(-50,-40,16,26),Z,Z+9,.3,.6,.15,'mud'); [shutter(P,(-45,16.1,Z+2.5),(0,-1,0),3,4)]; [whip(P,x,y,Z,h_) for x,y,h_ in ((-58,42,22),(-24,10,17))]
    Z=F[2]; cyl(P,2,22,Z,4.6,2.4,'conc',3.8); cyl(P,2,22,Z+2.4,1.9,6.5,'rust',seg=24); bx(P,-1,5,20.5,25,Z+8,Z+12.5,'rust',.2); gdish(P,(1.6,17.5,Z+15.5),14,(.16,-.74,.60)); bags(P,[(-18,-20.2,Z),(20,-20.2,Z)],3); bags(P,[(20.2,-18,Z),(20.2,6,Z)],3); ac(P,13,36,Z,7,6,4.6,'white'); ac(P,-12,37,Z,6,5,4.2,'tan'); clutter(P,11,-9,5,Z); path(P,[(2,26,Z+.5),(2,40,Z+.5),(-20,40,Z+.5)],.3,'dsteel'); stairs(P,-20,-16,2,Z,19,F[3]+.0,'rust')
    # containers with a gun post on top
    container(P,40,38,G,0,'scrapb',34,12,11.5);
    container(P,46,35,G+11.5,.10,'scrap',30,12,11); bx(P,23,57,31.5,44.5,G-.6,G+.05,'conc2'); z=G+22.5; W=[(46+math.cos(.10)*a_-math.sin(.10)*b_,35+math.sin(.10)*a_+math.cos(.10)*b_) for a_,b_ in ((-14,-5),(3,-5),(3,5),(-14,5))]; bags(P,[(*q,z) for q in W+W[:1]],4); q=[(x,y,z+11-(k>1)*1.5) for k,(x,y) in enumerate(W)]; [pole(P,x,y,z,h_) for x,y,h_ in q]; tarp(P,q,2.2,'tarpg',12,1.2,.3,8); ladder(P,58.5,30.0,G,z); pole(P,38,33,z,z+4.5,.3,'steel'); beam(P,(38,37,z+4.8),(38,24.5,z+5.6),.3,'dsteel'); bx(P,37.4,38.6,32,36,z+4.2,z+5.4,'dsteel')
    container(P,56,4,G,math.pi/2,'sheett',26,11,11); p=[(50.3,-7),(50.3,15),(31,13),(31,-6)]; [pole(P,x,y,G,10.5) for x,y in p[2:]]; tarp(P,[(*p[0],12.4),(*p[1],12.4),(*p[2],10.5),(*p[3],10.5)],2.2,'tarp',16,1.4,.35,4); crate(P,45,8,G,5,4,3.6,.1); drums(P,36,4); bx(P,39,47,-4,0,G+2.6,G+3.1,'wood',.05); [pole(P,x,y,G,G+2.6,.25) for x in (39.6,46.4) for y in (-3.5,-.5)]; tyres(P,34.5,11,G,3,6)
    # edges of the yard: scrap fence, walls of earth baskets, gate posts
    [(bx(P,x,x+12.4,54.3,55.9,G-.5,G+11+.0,'block',0),bx(P,x,x+12.4,54,56.2,G+11,G+11.9,'conc',.15)) for x in (-62+12.4*i for i in range(10))]; [bx(P,x-.9,x+.9,53.9,56.3,G-.5,G+12.6,'conc',.15) for x in (-62+12.4*i for i in range(11))]; [sheetp(P,(x+5.4,56.6),(x,56.6),9.5,G+.4,m) for x,m in ((-36,'scrap'),(-30.8,'scrapb'),(26,'scrap'))]
    def scrapfence(a_,b_,seed):
        rr=random.Random(seed); A,B_=V((*a_,0)),V((*b_,0)); n=round((B_-A).length/5); d=(B_-A)/n
        for i in range(n): p0,p1=A+d*i,A+d*(i+1.06); sheetp(P,(p0.x,p0.y),(p1.x,p1.y),rr.uniform(8.5,11.5),G,rr.choice(('scrap','scrapb','sheett','scrap','sheetd')),.25,0); pole(P,p0.x,p0.y,0,11,.35,'rust')
        s=d.cross(V((0,0,1))).normalized()*.5; [bar(P,A-s+V((0,0,z)),B_-s+V((0,0,z)),.25,'rust') for z in (3.5,8)]
    scrapfence((-65,-58),(-65,53),3); scrapfence((-62,-63),(-17,-63),5); scrapfence((66,53),(66,-58),9); twl=[(20,-62),(26,-62.4),(32,-62)]; [twall(P,x,y) for x,y in twl]; jersey(P,42,-63,0.06,10); jersey(P,54,-63,-.05,10)
    for k in (1,-1): bx(P,k*14-1.5,k*14+1.5,-64.5,-61.5,G,21,'rust',.15); bx(P,k*14-1.8,k*14+1.8,-64.8,-61.2,13,16.4,'team',.08); bx(P,k*14-2.4,k*14+2.4,-65.4,-60.6,G,3,'conc',.3); tyres(P,k*17.6,-65,G,4 if k<0 else 3,k+4); flood(P,k*14,-63,21,4,(0,-1))
    flagp(P,-62,-60,G,40,13,8,seed=2); generator(P,-46,-34,G); drums(P,-56,-31,ms=('rust','rust','tan','green','rust')); clutter(P,-31,-31,9); tyres(P,-22,-52,G,2,11); path(P,[(-46,-30.6,2),(-46,-22.2,2),(-46,-22.2,13)],.25,'dsteel'); flood(P,28,-22,G,26,(.3,-1),3)
    return P,[('techtruck',(44,-36,G),-1.75)],VIEWS
def c():
    """C: a bunker inside a sandstone hill: steel gate in the cliff, mud-brick rooms and a watch tower on the rock"""
    P=P_(); base(P,YARD,'earth'); sm=lambda a_,b_,v:(lambda q:q*q*(3-2*q))(min(max((v-a_)/(b_-a_),0),1)); fr=lambda x,y,s,o=3:_n.fractal(V((x*s,y*s,.37)),.9,2.1,o)
    def H(x,y):
        """height of the rock: ledges of hard stone with steep faces between them"""
        d=math.hypot((x+1)/76,(y-22)/46)+fr(x,y,.035,4)*.20; h=46*(1-sm(.34,1.0,d)); s=9.5; k=h/s+fr(x,y,.05)*.22; k=max(k,0); f=k-math.floor(k); h=(math.floor(k)+sm(.42,.80,f))*s*(1 if k>.25 else .2)+fr(x,y,.16,5)*1.5
        h=max(h,0) if h>.6 else h-.6
        h=h+(36-h)*sm(21,15,math.hypot((x+14),(y-30)*1.05)); h=h+(28-h)*sm(15,11,math.hypot((x-22),(y-28)))    # two levelled places on top
        h=min(h,32+fr(x,y,.16,5)*2.5+60*(1-sm(21,17,abs(x-25))*sm(27,23,y)))                # a low shoulder, so that the dish is seen whole
        if -6>y: h=min(h,0+60*sm(15.5,17,abs(x)))-(.8 if abs(x)<15.5 else 0)
        if y<4 and 27<x<62: h=-1.
        if y<8 and -60<x<-27: h=-1.
        return h*sm(66,60,abs(x))*sm(57,53,y)-(.8 if abs(x)>63 or y>55.5 else 0)
    st=1.15; nx,ny=int(132/st),int(88/st); pts=[(-66+st*i,-30+st*j) for j in range(ny+1) for i in range(nx+1)]; P.add([(x+fr(x,y,.3)*.45,y+fr(x+9,y,.3)*.45,H(x,y)) for x,y in pts],[[j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i] for j in range(ny) for i in range(nx)],mat='cliff',smooth=True,bevel=0)
    def boulder(x,y,z,r_,seed):
        import bmesh as bmx; t=bmx.new(); bmx.ops.create_icosphere(t,subdivisions=3,radius=1); V_=[]
        for v in t.verts: p=v.co.copy(); q=1+_n.noise(p*1.3+V((seed,0,0)))*.45+_n.noise(p*3+V((seed,5,0)))*.14; V_.append((x+p.x*q*r_*1.2,y+p.y*q*r_,z+p.z*q*r_*.8))
        P.add(V_,[[v.index for v in f.verts] for f in t.faces],mat='cliff',smooth=True,bevel=0); t.free()
    [boulder(*q,i) for i,q in enumerate(((-63,-12,1,3.6),(-61,-18,1,2.2),(63,8,1,3.4),(24.5,-12,1,2.8),(61,54,1,3),(-60,54,1,3.4),(-22,-14,1,2.4),(20,-16.5,1,1.6)))]
    # the gate in the cliff
    Y=-10; archwall(P,0,Y-3,Y+9,G,18,35,10.5,13,25,'mud'); adobe(P,(-18.6,18.6,Y-3.6,Y+9),34.3,37.6,.1,.9,.2,'mudd',.8); [adobe(P,(k*18.6-3.4,k*18.6+3.4,Y-5,Y+9),G,41,1.2,1.1,.3,'mud',1.3) for k in (1,-1)]; toron(P,-15.5,15.5,Y-3,Y+6,G,35,0,(32,),'F',8)
    A=archpts(10.5,G,13,25); [bar(P,(p[0],Y-3.1,p[1]),(q[0],Y-3.1,q[1]),.7,'mudd') for p,q in zip(A,A[1:])]; bx(P,-14,14,Y-3.5,Y-2.6,27.2,30.2,'tile',.08); [bx(P,-14.4,14.4,Y-3.8,Y-2.6,z,z+.6,'mudd',.1) for z in (26.6,30.2)]
    bx(P,-11,11,Y+1.5,Y+3,G,25.5,'steel',0)
    for k in (1,-1):
        for i,(q0,q1) in enumerate(((.15,3.5),(3.6,7),(7.1,10.3))):
            zt=lambda q:13+12*max(0,1-(q/10.6)**1.65)-.4
            for j in range(3): z0=G+.4+j*7.6; z1=min(z0+7.4,zt(q1)); z1>z0+.5 and bx(P,min(k*q0,k*q1),max(k*q0,k*q1),Y+.9+.2*((i+j)%2),Y+1.7,z0,z1,('plate','plateb','plate','plate')[(i*2+j+(k>0))%4],.1); z1>z0+2 and [P.lathe((k*q,Y+.95+.2*((i+j)%2),z),(0,-1,0),[(0,.24),(.22,.15)],8,mat='steel') for q in (q0+.5,q1-.5) for z in (z0+.7,z1-.7)]
        [bx(P,min(k*.4,k*10),max(k*.4,k*10),Y+.2,Y+1,z,z+1,'dsteel',.08) for z in (5,12)]; hoop(P,(k*2.2,Y+.3,8.8),(0,-1,0),[(0,1.3),(.4,1.3),(.4,.9),(0,.9)],20,'steel')
        # banners, and low walls that hold the slope back
        banner(P,k*18.6-2.3,k*18.6+2.3,Y-5.0+.5,16,33); adobe(P,(k*15.5-2,k*15.5+2,-46,Y-4),G,11,.5,.9,.3,'mud',1,1); adobe(P,(k*15.5-3.2,k*15.5+3.2,-51.5,-44.5),G,16,.9,.9,.25,'mud'); i=.35; prism(P,rect(k*15.5-3.2,k*15.5+3.2,-51.5,-44.5,i-.45),8.5,rect(k*15.5-3.2,k*15.5+3.2,-51.5,-44.5,i-.3),11,'team',.1); prism(P,rect(k*15.5-3.5,k*15.5+3.5,-51.8,-44.2),16,rect(k*15.5-3.5,k*15.5+3.5,-51.8,-44.2),16.9,'mudd',.2)
    # vehicle bay on the right, cut into the rock, under patched cloth
    bx(P,28,61,2,6,G,18,'mud',.3); rolldoor_(P,33,56,2,G,14.5); adobe(P,(27,62,1.4,7),17,20.5,.1,.8,.2,'mudd',.7); [adobe(P,(x-2.3,x+2.3,-1.5,7),G,22.5,.5,.9,.2,'mud') for x in (28.8,60)]; p=[(29,-1),(60,-1),(60,-25),(29,-25)]; h=(19,19,13.5,13.5); [pole(P,x,y,G,q,.45) for (x,y),q in zip(p[2:],h[2:])]; pole(P,44.5,-25.5,G,14,.45); tarp(P,[(x,y,q) for (x,y),q in zip(p,h)],2.6,'tarpg',20,1.8,.5,2)
    # mud-brick rooms on the left, in two steps
    def house(x0,x1,y0,y1,z0,z1,i=.9):
        adobe(P,(x0,x1,y0,y1),z0,z1,i,1.2,.35,top=.4); a_,b_,c_,d_=x0+i,x1-i,y0+i,y1-i; bx(P,a_+1,b_-1,c_+1,d_-1,z1-.4,z1+.1,'mudroof',0); [adobe(P,q,z1-.8,z1+2.6,.1,.5,.15,'mud',.5,.4) for q in ((a_,b_,c_,c_+1.5),(a_,b_,d_-1.5,d_),(a_,a_+1.5,c_,d_),(b_-1.5,b_,c_,d_))]; toron(P,x0,x1,y0,y1,z0,z1,i,(z1-2.6,),'FL',6)
    house(-60,-27,-14,14,G,17); house(-57,-36,4,26,15,31); adobe(P,(-60.6,-26.4,-14.6,14),G,4,.8,1.4,.3,'mudd'); [shutter(P,(x,-13.4,8),(0,-1,0),3.2,5) for x in (-54,-34)]; shutter(P,(-44,-13.6,G+.9),(0,-1,0),4.4,8.2,'green'); [shutter(P,(x,4.6,21.5),(0,-1,0),3,4.6) for x in (-51.5,-42)]; [shutter(P,(-59.5,y,8),(-1,0,0),3.2,5) for y in (-6,5)]; shutter(P,(-56.5,15,21.5),(-1,0,0),3,4.6); shutter(P,(-36.5,10,21.5),(1,0,0),3,4.6)
    p=[(-58,-12),(-41,-12),(-41,3),(-58,3)]; h=(26,26,27.5,27.5); [pole(P,x,y,17,q) for (x,y),q in zip(p,h)]; tarp(P,[(x,y,q) for (x,y),q in zip(p,h)],2.3,'tarpt',14,1.3,.35,6); crate(P,-49,-3,17.1,4.5,3.6,3.2,.2); crate(P,-54,-5,17.1,3.6,3.2,2.8,-.1,'green'); watertank(P,-46,18,31.1,3.4,6.4); bags(P,[(-37,-12.4,19.4),(-29,-12.4,19.4)],2)
    # watch tower and dish on top of the rock
    z,(x0,x1,y0,y1)=tower(P,-25,-3,20,42,30,54,2.2); toron(P,-25,-3,20,42,30,54,2.2,(50,42.5),'FRBL',5); [shutter(P,V((-14,31,45.2))+V((a_,b_,0))*9.4,(a_,b_,0),3,5) for a_,b_ in ((0,-1),(1,0),(0,1),(-1,0))]; adobe(P,(-26,-2,19,43),28,38,1.2,1.6,.5,'mudd');
    q=[(x0+1.2,y0+1.2),(x1-1.2,y0+1.2),(x1-1.2,y1-1.2),(x0+1.2,y1-1.2)]; h=(z+10.5,z+10.5,z+8.5,z+8.5); [pole(P,x,y,z-1,w+.5) for (x,y),w in zip(q,h)]; tarp(P,[(x+(1 if x>-14 else -1),y+(1 if y>31 else -1),w) for (x,y),w in zip(q,h)],2.4,'tarp',seed=3); bags(P,[(x0+4,y0+.8,z+2.9),(x1-4,y0+.8,z+2.9)],2); flagp(P,x1-.6,y0+.6,z+5,22,12,7,seed=4); pole(P,-14,y0+4,z,z+4,.25,'steel'); beam(P,(-14,y0+7,z+4.6),(-14,y0-3.5,z+5.1),.28,'dsteel'); bx(P,-14.5,-13.5,y0+3.4,y0+6.4,z+4,z+5.1,'dsteel')
    cyl(P,22,28,26,6.5,3.2,'conc',5.6); cyl(P,22,28,29,2.0,14,'pv',seg=24); bx(P,19,25,26.5,31,42.5,47,'pv',.2); gdish(P,(22,23.5,50),13,(.14,-.74,.62)); mast(P,34,38,H(34,38)-1,34,5); bx(P,28,35,28,33,27,32.6,'green',.2); louver(P,29,34,28,28.6,31.6); path(P,[(28,30,29.5),(25,29,29.5)],.3,'dsteel'); [(cyl(P,x,y,H(x,y)-2,1.3,6.5,'rust',seg=20),P.lathe((x,y,H(x,y)+4.3),(0,0,1),[(0,1.9),(.4,2.1),(1.5,.3)],20,mat='rust')) for x,y in ((6,10),(12,8),(44,22))]
    R_=ring(rect(-13.2,13.2,-56,-9),0,G+.05,2,3); P.add([p+V((nz(p,.2)*2.2,nz(p,.2,7)*2.2,0)) for p in R_],[list(range(len(R_)))],mat='pave',bevel=0)
    # yard
    bags(P,[(21,-50,G),(30,-50,G),(33.5,-45,G)],5); bags(P,[(-21,-50,G),(-30,-50,G),(-33.5,-45,G)],5); generator(P,-50,-22,G); clutter(P,-32,-22,2); drums(P,-58,-31); drums(P,56,-32,ms=('rust','tan','green')); tyres(P,26,-32,G,3,3); crate(P,55,-6,G,5,4,3.6,.1); [jersey(P,x,-62,a_,10) for x,a_ in ((-50,.05),(-37,-.04),(37,.03),(50,-.06))]; flood(P,-24,-40,G,24,(.4,-1),3); flood(P,62,-34,G,24,(-.6,-1),3)
    return P,[('techtruck',(44,-34,G),-1.7)],VIEWS
def rolldoor_(P,x0,x1,y,z0,z1,d=-1): bx(P,x0,x1,y-.3,y+d*.35,z0,z1,'scrapb',0); [bx(P,x-.6,x+.6,y-.2,y+d*.9,z0,z1+.6,'rust',.08) for x in (x0-.4,x1+.4,(x0+x1)/2)]; [bx(P,x0,x1,y+d*.3,y+d*.7,z,z+.7,'rust',.05) for z in (z0+.3,(z0+z1)/2,z1-.7)]; bx(P,x0-1.2,x1+1.2,y-.2,y+d*1.2,z1,z1+1.8,'woodd',.15)
ALL=dict(a=a,a2=a2,b=b,c=c)
if __name__=='__main__':
    import time; n,out,q,*views=sys.argv[sys.argv.index('--')+1:]; t=time.time(); bpy.ops.wm.read_factory_settings(use_empty=True); final=q=='final'; S=studio(*((1400,880) if final else (1010,635) if q=='sheet' else (760,478)),24 if final else 18 if q=='sheet' else 6); S.render.threads=min(int(os.environ.get('THREADS','2')),2); S.render.use_persistent_data=True; mats=look(); finish_look(mats); P,cars,cams=ALL[n](); finish(P,mats); ground(mats,lambda x,y:-73<x<73 and -73<y<66)
    for v in cars: list(park(vehicle(*v)))
    print('BUILT',n,len(P.hi.faces),f'{time.time()-t:.0f}s',flush=True)
    if os.environ.get('CAM'): e=[float(w) for w in os.environ['CAM'].split(',')]; cams=dict(zoom=(e[:3],e[3:6],e[6]))
    for v in (views or ('hero','game') if 'zoom' not in cams else cams): shoot(S,*cams[v],os.path.join(out,f'{n}_{v}{"" if final else "_s" if q=="sheet" else "_d"}.jpg')); print('SHOT',v,f'{time.time()-t:.0f}s',flush=True)
