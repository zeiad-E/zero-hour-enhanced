"""blender -b --factory-startup --python concept.py -- <out folder> <name>...: first ideas for new buildings, weapons and aircraft (pictures for the plan, not game files)"""
import sys, os; H_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H_+'/../vehicles/new'); import kit
COL=dict(concrete=(158,152,140),wall=(186,176,154),pale=(206,202,190),roof=(92,98,104),metal=(128,134,138),sand=(190,164,120),mud=(164,134,94),brick=(140,90,66),tile=(112,58,42),olive=(84,92,62),dkgreen=(58,70,50),asphalt=(66,66,66),gold=(196,142,48),navy=(86,98,112),jet=(118,126,134),jet2=(98,106,114),blue=(70,110,150),tan=(160,142,108),
    paint=(140,125,97),rubber=(40,39,38),steel=(88,86,82),glass=(28,62,84),dark=(30,31,30),canvas=(92,98,70),red=(190,24,18),yellow=(232,186,44),bare=(150,148,138),lamp=(250,246,225),hazard=(226,172,30))
kit.MATS[:]=list(COL)
from army import *
def beam(P,a,b,r=.5,mat='steel',seg=6): a,b=V(a),V(b); P.lathe(a,b-a,[(0,r),((b-a).length,r)],seg,mat=mat,lo=False)
def dome(P,c,r,mat,h=1,seg=40,ribs=0): P.lathe(c,(0,0,1),[(r*h*math.sin(t),max(r*math.cos(t),.02)) for t in (math.pi/2*i/14 for i in range(15))],seg,mat=mat,lo=False)
def cyl(P,x,y,z,r,h,mat,seg=36,r2=None): P.lathe((x,y,z),(0,0,1),[(0,r),(h,r if r2 is None else r2)],seg,mat=mat,lo=False)
def bx(P,x0,x1,y0,y1,z0,z1,mat,b=.25): P.box(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),(x1-x0,y1-y0,z1-z0),mat=mat,lo=False,bevel=b)
def prism(P,pts,z0,z1,mat,inset=0,b=.25):
    cx=sum(p[0] for p in pts)/len(pts); cy=sum(p[1] for p in pts)/len(pts); k=1-inset; P.loft([[(x,y,z0) for x,y in pts],[(cx+(x-cx)*k,cy+(y-cy)*k,z1) for x,y in pts]],mat=mat,lo=False,bevel=b)
def oct_(cx,cy,r,ry=None): ry=ry or r; c=.42; return [(cx+a*r,cy+b*ry) for a,b in ((1,-c),(1,c),(c,1),(-c,1),(-1,c),(-1,-c),(-c,-1),(c,-1))]
def pad(P,x,y,mat='concrete',h=1.6):
    bx(P,-x,x,-y,y,0,h,mat,.4); nx,ny=int(x/9),int(y/9); [bx(P,-x+.6,x-.6,-y+2*y*i/ny-.12,-y+2*y*i/ny+.12,h-.1,h+.06,'dark',0) for i in range(1,ny)]; [bx(P,-x+2*x*i/nx-.12,-x+2*x*i/nx+.12,-y+.6,y-.6,h-.1,h+.06,'dark',0) for i in range(1,nx)]
def wins(P,x0,x1,y,z0,z1,n,k,axis='x',mat='glass'):
    for i in range(n):
        a=x0+(x1-x0)*(i+.15)/n; b=x0+(x1-x0)*(i+.85)/n; q=(a,b,y-.25,y+.25,z0,z1) if axis=='x' else (y-.25,y+.25,a,b,z0,z1); bx(P,*q,mat,.05)
def fence(P,x0,y0,x1,y1,z=1.6,h=6,n=8):
    for i in range(n+1): t=i/n; beam(P,(x0+(x1-x0)*t,y0+(y1-y0)*t,z),(x0+(x1-x0)*t,y0+(y1-y0)*t,z+h),.25,'metal',5)
    [beam(P,(x0,y0,z+h*t),(x1,y1,z+h*t),.13,'metal',4) for t in (.15,.4,.65,.95)]
def mast(P,x,y,z,h,w=2.2,mat='metal',n=6):
    c=[(x+a*w,y+b*w) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))]; e=[(x+a*w*.25,y+b*w*.25) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))]; at=lambda i,t:(c[i%4][0]+(e[i%4][0]-c[i%4][0])*t,c[i%4][1]+(e[i%4][1]-c[i%4][1])*t,z+h*t)
    for i in range(4):
        beam(P,at(i,0),at(i,1),.32,mat,5)
        for j in range(n): beam(P,at(i,j/n),at(i+1,(j+1)/n),.18,mat,4); beam(P,at(i,j/n),at(i+1,j/n),.18,mat,4)
def dish(P,c,r,a,mat='pale'):
    c=V(c); a=V(a).normalized(); P.lathe(c,a,[(-.5,.3),(0,r*.3),(r*.13,r*.65),(r*.34,r),(r*.38,r),(r*.19,r*.62),(r*.06,r*.25),(.2,.05)],36,mat=mat,lo=False); beam(P,c,c+a*r*.75,.22); P.lathe(c+a*r*.72,a,[(0,.5),(1,.3)],10,mat='dark',lo=False)
def flag(P,x,y,z,h=18): beam(P,(x,y,z),(x,y,z+h),.25,'pale',6); bx(P,x-.1,x+.1,y,y+7,z+h-5,z+h-.3,'red',0)
def vent(P,x,y,z,r=2.2): bx(P,x-r,x+r,y-r,y+r,z,z+1.6,'metal'); cyl(P,x,y,z+1.5,r*.8,.4,'dark')
def tank(P,x,y,z,r,h,mat='pale'): cyl(P,x,y,z,r,h,mat); dome(P,(x,y,z+h),r,mat,.25); [P.lathe((x,y,z+h*t),(0,0,1),[(0,r+.12),(.35,r+.12)],36,mat='metal',lo=False) for t in (.1,.5,.9)]; beam(P,(x+r+.3,y-.6,z),(x+r+.3,y-.6,z+h),.15); beam(P,(x+r+.3,y+.6,z),(x+r+.3,y+.6,z+h),.15); [beam(P,(x+r+.3,y-.6,z+i),(x+r+.3,y+.6,z+i),.1) for i in range(1,int(h))]
# ---------------------------------------------------------------- buildings that exist, redrawn
def us_command():
    P=Part(); pad(P,66,62); prism(P,[(-50,-44),(10,-44),(18,-34),(18,26),(8,36),(-50,36)],1.6,16,'wall',.03); prism(P,[(-50,-44),(10,-44),(18,-34),(18,26),(8,36),(-50,36)],16,17.6,'roof',.0)
    bx(P,-49,16,-43.8,35.8,11.6,12.9,'red',0); wins(P,-46,4,-43.6,5,9.5,9,-1); wins(P,-30,22,17.9,5,9.5,8,1,'y'); prism(P,[(-44,-36),(-12,-36),(-6,-30),(-6,4),(-12,10),(-44,10)],17.6,30,'pale',.05); prism(P,[(-42,-34),(-13,-34),(-8,-29),(-8,3),(-13,8),(-42,8)],30,31.4,'roof'); wins(P,-29,3,-7.1,21,27.5,5,1,'y'); wins(P,-42,-13,-35.2,21,27.5,6,-1)
    cyl(P,-26,-14,31.4,7,3,'metal'); dome(P,(-26,-14,34.4),9.5,'pale',1.05); mast(P,-38,2,31.4,26); dish(P,(-14,2,35),5,(1,.3,.7)); beam(P,(-14,2,31),(-14,2,35),.6)
    for i in range(4): bx(P,-4,12,-38+9*i,-32+9*i,19,19.5,'blue',.1); beam(P,(4,-35+9*i,17.6),(4,-35+9*i,19),.4)
    vent(P,-2,12,17.6); vent(P,-2,20,17.6); cyl(P,44,-26,1.6,18,.8,'asphalt',48); P.lathe((44,-26,2.4),(0,0,1),[(0,15.2),(.15,15.2),(.15,14),(0,14)],48,mat='yellow',lo=False); bx(P,37,39.5,-34,-18,2.3,2.7,'pale',0); bx(P,48.5,51,-34,-18,2.3,2.7,'pale',0); bx(P,38,50,-27.3,-24.7,2.3,2.7,'pale',0)
    a=[(math.cos(t)*15,math.sin(t)*15) for t in (math.pi*i/14 for i in range(15))]; P.loft([[(x,38-15+15+y*1.0,1.6+z*1.15) for y,z in a] for x in (24,60)],mat='metal',lo=False); [P.loft([[(x+d,38+y*1.03,1.6+z*1.18) for y,z in a] for d in (0,1)],mat='roof',lo=False) for x in (25,34,43,52,58)]; bx(P,59.6,60.4,28,48,1.6,15,'dark'); [bx(P,60.2,60.8,28,48,2+2.2*i,3.2+2.2*i,'metal',.05) for i in range(6)]
    fence(P,-64,-60,64,-60,n=14); fence(P,-64,-60,-64,60,n=13); flag(P,30,8,1.6,26); [bx(P,62,64,y-3,y+3,1.6,4,'hazard') for y in (-12,2)]; return P
def cn_factory():
    P=Part(); pad(P,66,62,'concrete'); prism(P,oct_(-10,0,44,42),1.6,20,'wall',.02); prism(P,oct_(-10,0,50,48),19,21,'tile'); prism(P,oct_(-10,0,50,48),21,28,'tile',.30); [beam(P,(-10+a*50,b*48,21.2),(-10+a*35,b*33.6,28.1),.75,'tile') for a,b in ((1,-.42),(1,.42),(.42,1),(-.42,1),(-1,.42),(-1,-.42),(-.42,-1),(.42,-1))]
    prism(P,oct_(-10,0,30,28),27,36,'pale',.02); prism(P,oct_(-10,0,35,33),35.5,37,'tile'); prism(P,oct_(-10,0,35,33),37,42,'tile',.4); wins(P,-11,11,19.8,29.5,34,5,1,'y'); wins(P,-22,2,-27.8,29.5,34,5,-1); prism(P,oct_(-10,0,14),41,46,'metal',.1); dish(P,(-10,0,48),6,(.7,-.3,.8))
    prism(P,oct_(-10,0,50.6,48.6),18.2,19.2,'red'); bx(P,30,44,-17,17,1.6,20,'concrete'); bx(P,43.6,44.6,-14,14,1.6,16,'dark'); [bx(P,44.4,45,-14,14,2.2+2.3*i,3.6+2.3*i,'steel',.05) for i in range(6)]; bx(P,30,46,-18,18,20,22,'roof'); bx(P,44.4,45.4,-16,16,17,19.4,'red'); star(P,(45.4,0,18.2),(1,0,0),(0,0,1),1.9)
    for y in (-17,17): bx(P,44,47,y-1.4,y+1.4,1.6,20,'pale')
    bx(P,46,66,-14,14,1.5,1.8,'asphalt',0); [bx(P,46,66,y-.6,y+.6,1.7,2,'yellow',0) for y in (-13,13)]
    for y in (-50,-38): cyl(P,-44,y,1.6,5,44,'brick',28,3.4); P.lathe((-44,y,38),(0,0,1),[(0,4.1),(4,4.0)],28,mat='red',lo=False); P.lathe((-44,y,45.4),(0,0,1),[(0,3.9),(1,3.9),(1,2.8),(0,2.8)],28,mat='dark',lo=False)
    bx(P,-30,0,-58,-44,1.6,12,'brick'); prism(P,[(-32,-60),(2,-60),(2,-42),(-32,-42)],12,17,'tile',.25); [tank(P,16+11*i,-50,1.6,4.6,12,'metal') for i in range(2)]; beam(P,(-44,-44,20),(-20,-36,20),1.0,'metal',10)
    cyl(P,40,46,1.6,2.2,30,'yellow',16); beam(P,(28,50,33),(64,38,33),1.2,'yellow',4); beam(P,(28,50,30),(64,38,30),.5,'yellow',4); [beam(P,(28+36*i/9,50-12*i/9,33),(28+36*(i+.5)/9,50-12*(i+.5)/9,30),.3,'yellow',4) for i in range(9)]; bx(P,26,31,47,52,28,33,'dark'); beam(P,(58,40,30),(58,40,16),.18,'dark',4); bx(P,54,62,37,43,12,16,'olive'); flag(P,58,-30,1.6,28); return P
def gla_arms():
    P=Part(); pad(P,60,66,'mud',1.0); W=lambda x0,x1,y0,y1,z0,z1,m='sand':bx(P,x0,x1,y0,y1,z0,z1,m,.5)
    W(-56,-8,-58,-14,1,20); W(-58,-6,-60,-12,20,22,'mud'); W(-50,-14,-52,-20,22,31); W(-52,-12,-54,-18,31,32.6,'mud'); W(-46,-30,-48,-32,32.6,41); W(-47.5,-28.5,-49.5,-30.5,41,42.4,'mud'); bx(P,-30.2,-29.6,-43,-37,35,39,'dark'); tank(P,-20,-44,32.6,3.6,6,'metal'); [beam(P,(-44,-46+3*i,42.4),(-44,-46+3*i,54-i*3),.3,'steel') for i in range(3)]; wins(P,-50,-14,-7.9,8,14,0,1); [bx(P,-8.3,-7.6,y-2.2,y+2.2,7,14,'dark') for y in (-52,-42,-32,-22)]; [bx(P,-13.9,-13.5,y-1.6,y+1.6,24.5,29,'dark') for y in (-46,-36,-26)]; [bx(P,x-2.2,x+2.2,-58.4,-57.7,7,14,'dark') for x in (-46,-32,-18)]
    bx(P,-8.6,-7.2,-58,-14,16.5,18.6,'red',0)
    for x in (-50,-36,-22,-8,6,20,34): [beam(P,(x,y,1),(x,y,22 if y>20 else 27),.8,'steel',6) for y in (0,54)]; beam(P,(x,0,27),(x,54,22),.7,'steel',6)
    P.loft([[(-52,-3,28.2),(-52,-3,27.4),(-52,57,21.8),(-52,57,22.6)],[(37,-3,28.2),(37,-3,27.4),(37,57,21.8),(37,57,22.6)]],mat='brick',lo=False,bevel=0); [beam(P,(-52+2.0*i,-3,28.35),(-52+2.0*i,57,22.75),.34,'brick' if i%7 else 'metal',5) for i in range(45)]; [P.loft([[(x,y,28.9-(y+3)*.0933),(x+12,y,28.9-(y+3)*.0933),(x+12,y+14,28.9-(y+17)*.0933),(x,y+14,28.9-(y+17)*.0933)],[(x,y,29.2-(y+3)*.0933),(x+12,y,29.2-(y+3)*.0933),(x+12,y+14,29.2-(y+17)*.0933),(x,y+14,29.2-(y+17)*.0933)]],mat=m,lo=False,bevel=0) for x,y,m in ((-44,8,'metal'),(4,28,'olive'),(18,4,'metal'))]
    bx(P,-51,-50,0,54,1,22,'mud'); bx(P,-50,34,53.4,54.4,1,14,'mud'); [cyl(P,x,y,1,1.9,5.4,m,20) for x,y,m in ((40,8,'red'),(44,10,'olive'),(41,13,'olive'),(45,15,'blue'),(40,18,'red'))]; [bx(P,x,x+7,y,y+5,1,5,'tan') for x,y in ((40,24),(41,31),(48,26))]; bx(P,42,48,25,30,5,8.6,'olive')
    bx(P,0,24,16,30,4,8.6,'tan'); bx(P,18,28,16.4,29.6,4,7.4,'tan'); bx(P,8,18,17,29,8.6,13,'tan'); [P.lathe((x,y,4),(0,k,0),[(0,3),(2,3)],20,mat='rubber',lo=False) for x in (5,22) for y,k in ((15.6,-1),(30.4,1))]
    for i in range(16): a=-.5+i*.2; [bx(P,48+9*math.cos(a)-1.7,48+9*math.cos(a)+1.7,-34+13*math.sin(a)-1.5,-34+13*math.sin(a)+1.5,1+1.8*j,2.8+1.8*j,'sand',.7) for j in range(3)]
    beam(P,(48,-34,1),(48,-34,7),.7); beam(P,(46,-34,7),(56,-30,9.5),.45,'dark'); cyl(P,20,-46,1,9,18,'mud',10,8); W(10,30,-56,-36,19,20.5,'mud'); cyl(P,20,-46,20.5,4,7,'sand',10); dish(P,(20,-46,31),6.5,(.9,.3,.6),'metal'); beam(P,(20,-46,27),(20,-46,31),.6); dish(P,(-20,-24,36),3.6,(.9,.5,.5),'metal'); beam(P,(-20,-24,32),(-20,-24,36),.4); flag(P,54,58,1,24); return P
# ---------------------------------------------------------------- new buildings
def radar():
    P=Part(); pad(P,54,50); q=[(-40,-34),(6,-34),(6,34),(-40,34)]; P.loft([[(x,y,1.6) for x,y in q],[(-32,-24,46),(-16,-24,46),(-16,24,46),(-32,24,46)]],mat='pale',lo=False,bevel=.5)
    at=lambda u,v:V((6-22*v+.0,-34+68*u+(10-20*u)*v,1.6+44.4*v)); n=V((44.4,0,22)).normalized(); c=at(.5,.56); u=V((0,1,0)); w=n.cross(u); R_=17; P.loft([[c+(u*math.cos(t)+w*math.sin(t))*R_+n*d for t in (2*math.pi*(i+.5)/8 for i in range(8))] for d in (-.4,1.2)],mat='dark',lo=False)
    for i in range(-7,8):
        for j in range(-7,8):
            if i*i+j*j<56: p=c+u*i*2.05+w*j*2.05+n*1.2; P.loft([[p+u*a*.75+w*b*.75+n*d for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))] for d in (0,.5)],mat='metal' if (i+j)%5 else 'gold',lo=False,bevel=0)
    P.loft([[at(a,b)+n*d for a,b in ((.04,.1),(.96,.1),(.96,.16),(.04,.16))] for d in (-.2,.5)],mat='red',lo=False,bevel=0); bx(P,12,34,20,42,1.6,13,'wall'); bx(P,11,35,19,43,13,14.4,'roof'); wins(P,22,40,34.1,5,9.5,3,1,'y'); mast(P,23,31,14.4,18,3.4); cyl(P,23,31,32,1.6,2,'dark'); P.loft([[(23+a*1.0+b*.5,31+a*-10.0,39+b*4.2) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))],[(21.6+a*1.0+b*.5,31+a*-10.0,39+b*4.2) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))]],mat='metal',lo=False); [beam(P,(23.9,22+1.8*i,35.5),(24.1,22+1.8*i,42.6),.22,'pale',4) for i in range(11)]
    cyl(P,34,-26,1.6,9,8,'wall'); dome(P,(34,-26,9.6),11,'pale',1.1); [vent(P,-34+8*i,-29,1.6+0) for i in range(0)]; fence(P,-52,-48,52,-48,n=12); fence(P,-52,-48,-52,48,n=11); flag(P,46,10,1.6,20); bx(P,-44,-41,-10,10,1.6,14,'metal'); return P
def oil():
    P=Part(); pad(P,58,50,'concrete'); c=[(-36,-28),(-8,-28),(-8,0),(-36,0)]; z0,z1=1.6,72; bx(P,-40,-4,-32,4,1.6,7,'steel'); bx(P,-40,-4,-32,4,7,8,'hazard'); e=[(-25,-17),(-19,-17),(-19,-11),(-25,-11)]; at=lambda i,t:(c[i%4][0]+(e[i%4][0]-c[i%4][0])*t,c[i%4][1]+(e[i%4][1]-c[i%4][1])*t,8+(z1-8)*t)
    for i in range(4):
        beam(P,at(i,0),at(i,1),.85,'red' if 0 else 'pale',6)
        for j in range(8): t0,t1=1-(1-j/8)**1.0,(j+1)/8; m='red' if j%2 else 'pale'; beam(P,at(i,t0),at(i+1,t1),.38,m,4); beam(P,at(i+1,t0),at(i,t1),.38,m,4); beam(P,at(i,t1),at(i+1,t1),.45,m,4)
    bx(P,-27,-17,-19,-9,71,73,'hazard'); beam(P,(-22,-14,8),(-22,-14,71),.7,'dark'); bx(P,-25,-19,-17,-11,36,42,'yellow'); bx(P,-38,-28,-30,-22,8,16,'pale'); wins(P,-29,-23,-27.8,11,14,2,1,'y')
    # pump
    bx(P,4,46,-34,-20,1.6,3.4,'steel'); [beam(P,(18+a*6,-27+b*4,3.4),(18,-27+b*1,22),.8,'yellow',6) for a in (-1,1) for b in (-1,1)]; P.loft([[(2+t*33,-27+s*1.1,25+t*-5+h) for s,h in ((-1,-1.4),(1,-1.4),(1,1.4),(-1,1.4))] for t in (0,1)],mat='red',lo=False); P.side([(0,31),(-3,26),(-3,21),(0,17),(2.8,23),(2.8,27.4)],-28.6,-25.4,mat='red',lo=False); beam(P,(-1.5,-27,20),(-1.5,-27,2),.3,'dark'); P.lathe((34,-30,11),(0,1,0),[(0,6),(1.6,6)],28,mat='dark',lo=False); P.lathe((34,-25.6,11),(0,1,0),[(0,6),(1.6,6)],28,mat='dark',lo=False); beam(P,(34,-28,16),(34.4,-28,20.4),.5); bx(P,38,46,-31,-23,3.4,11,'olive')
    [tank(P,-38+24*i,32,1.6,10.5,18,'pale') for i in range(3)]; [P.lathe((-38+24*i,32,14),(0,0,1),[(0,10.7),(2.4,10.7)],36,mat='red',lo=False) for i in range(3)]; [beam(P,(-38,y,4),(46,y,4),.9,'metal',10) for y in (14,17)]; [beam(P,(-38+24*i,14,4),(-38+24*i,24,4),.8,'metal',10) for i in range(3)]; [beam(P,(x,11,1),(x,20,5.4),.4) for x in (-26,-4,18,40)]; cyl(P,48,8,1.6,1.3,38,'metal',12); P.lathe((48,8,39),(0,0,1),[(0,1.2),(2,2.4),(7,1.6),(11,.1)],14,mat='hazard',lo=False); fence(P,-56,-48,56,-48,n=13); return P
def nuclear():
    P=Part(); pad(P,74,62)
    for x,y in ((-44,-30),(-44,26)): P.lathe((x,y,1.6),(0,0,1),[(4,25),(12,21.6),(24,17.6),(38,15),(48,14.8),(58,16),(58,15),(48,13.6),(36,13.8)],56,mat='pale',lo=False); [beam(P,(x+25*math.cos(a),y+25*math.sin(a),1.6),(x+24.6*math.cos(a+.13),y+24.6*math.sin(a+.13),6),.6,'concrete',5) for a in (2*math.pi*i/28 for i in range(28))]; P.lathe((x,y,48),(0,0,1),[(0,15.0),(0,15.35),(4,15.6),(4,15.0),(0,15.0)],56,mat='red',lo=False); P.lathe((x,y,1.6),(0,0,1),[(0,23),(1,23)],40,mat='blue',lo=False)
    for y in (-26,20): cyl(P,14,y,1.6,16,24,'wall',48); dome(P,(14,y,25.6),16,'pale',.85,48); P.lathe((14,y,23),(0,0,1),[(0,16.4),(2.4,16.4)],48,mat='roof',lo=False); [bx(P,14+16.2*math.cos(a)-.9,14+16.2*math.cos(a)+.9,y+16.2*math.sin(a)-.9,y+16.2*math.sin(a)+.9,1.6,23,'concrete') for a in (math.pi*i/5+.2 for i in range(10))]
    bx(P,36,66,-44,38,1.6,18,'wall'); bx(P,35,67,-45,39,18,19.6,'roof'); [bx(P,42,60,-40+13*i,-32+13*i,19.6,22,'metal') for i in range(6)]; wins(P,-42,36,66.1,6,13,11,1,'y'); bx(P,65.8,66.8,-44,38,14.6,16.4,'red',0); [beam(P,(28,y,14),(37,y,14),1.5,'metal',12) for y in (-30,-22,16,24)]; cyl(P,14,-3,1.6,2.6,56,'pale',20,1.8); P.lathe((14,-3,50),(0,0,1),[(0,2.1),(4,2.0)],20,mat='red',lo=False)
    bx(P,-10,2,-58,-46,1.6,12,'concrete'); [cyl(P,46+8*i,50,1.6,2.6,9,'metal',16) for i in range(3)]; [beam(P,(44+8*i,50,10.6),(44+8*i,50,16),.3,'bare') for i in range(4)]; fence(P,-72,-60,72,-60,n=16); flag(P,68,50,1.6,24); return P
def silo():
    P=Part(); pad(P,58,54); prism(P,oct_(-4,0,34),1.6,7,'concrete',.08); cyl(P,-4,0,6.6,21,1.2,'dark',48); P.lathe((-4,0,7),(0,0,1),[(0,24),(1.6,24),(1.6,19),(0,19)],48,mat='hazard',lo=False)
    P.lathe((-4,0,3),(0,0,1),[(0,5.4),(40,5.4),(40,5.0),(52,4.2),(60,2.6),(66,.2)],40,mat='olive',lo=False); [P.lathe((-4,0,z),(0,0,1),[(0,5.55),(w,5.55)],40,mat=m,lo=False) for z,w,m in ((12,.8,'dark'),(24,2.6,'red'),(42.6,.8,'dark'))]; fins(P,10)
    for k in (1,-1): P.loft([[(-4+x,k*(25+t*13),8.5+t*24+h) for x,h in ((-19,0),(19,0),(19,3.4),(-19,3.4))] for t in (0,1)],mat='steel',lo=False); [beam(P,(-4+x,k*25,8),(-4+x,k*36,24),.9,'metal') for x in (-15,15)]
    mast(P,-30,0,6,56,4.6,'red',9); [beam(P,(-27,y,z),(-9,y*.6,z),.6,'metal') for z in (24,42) for y in (-3,3)]; bx(P,28,50,-44,-16,1.6,13,'wall'); bx(P,27,51,-45,-15,13,14.6,'roof'); wins(P,-42,-18,50.1,6,10,4,1,'y'); bx(P,49.8,50.8,-44,-16,10.8,12.2,'red',0); dish(P,(40,-30,20),5,(.8,.4,.8)); beam(P,(40,-30,14),(40,-30,20),.5); [tank(P,38,20+13*i,1.6,5,13,'pale') for i in range(2)]; beam(P,(33,20,5),(18,6,7),.8,'metal',8); beam(P,(33,33,5),(16,12,7),.8,'metal',8); fence(P,-56,-52,56,-52,n=13); fence(P,-56,-52,-56,52,n=12); flag(P,52,48,1.6,22); return P
def fins(P,z,x=-4,y=0,r=5.4,R_=9.5):
    for a in (math.pi/4+math.pi/2*i for i in range(4)): u=V((math.cos(a),math.sin(a),0)); n=V((-u.y,u.x,0))*.25; o=V((x,y,0)); P.loft([[o+u*r+V((0,0,z-4))+n*s,o+u*R_+V((0,0,z-5))+n*s,o+u*R_+V((0,0,z-1))+n*s,o+u*r+V((0,0,z+6))+n*s] for s in (1,-1)],mat='dkgreen',lo=False,bevel=0)
# ---------------------------------------------------------------- weapons
def truck(P,L,axles,mat,cabs=1,w=6.6):
    """heavy carrier, cab in front at x=L/2"""
    f=L/2; bx(P,-f,f-2,-w*.55,w*.55,3.4,5.6,'dark'); bx(P,-f,f-13,-w,w,5.6,7.2,mat); [[tyre(P,(x,k*(w-1.2),2.9),2.95,2.5,k) for k in (1,-1)] for x in axles]
    for k in (1,-1):
        for a,b in zip(sorted(axles),sorted(axles)[1:]):
            if b-a>7.4: bx(P,a+3.2,b-3.2,k*w-(k>0)*2.4,k*w+(k<0)*2.4,3.2,6,mat)
    P.loft([[(f-11.5,-w,4.2),(f+.6,-w,4.2),(f+.6,w,4.2),(f-11.5,w,4.2)],[(f-11.5,-w,8.2),(f+1.2,-w,8),(f+1.2,w,8),(f-11.5,w,8.2)],[(f-11,-w+.9,13.4),(f-1.6,-w+.9,13.4),(f-1.6,w-.9,13.4),(f-11,w-.9,13.4)]],mat=mat,lo=False,bevel=.2); win(P,[(f+1.0,-w+.6,8.5),(f+1.0,w-.6,8.5),(f-1.3,w-1.4,13),(f-1.3,-w+1.4,13)],(1,0,.5),bars=1); [sidewin(P,f-9.8,f-1.9,8.7,12.8,w-.05,w-.8,k,n=2) for k in (1,-1)]; grille(P,f+.95,-3,3,5,7.4,8); [lamp(P,f+.9,k*(w-1.3),6,(.6,1.4,1.1)) for k in (1,-1)]; bx(P,f+.4,f+1.7,-w-.2,w+.2,2.6,4.2,'dark'); [mirror(P,f+.6,w+.7,10.6,k) for k in (1,-1)]; bx(P,f-9,f-4,-4.4,4.4,13.3,13.7,'red',0)
def tel():
    P=Part(); truck(P,62,(23,15.5,1,-6.5,-17,-24.5),'olive'); a=V((math.cos(1.12),0,math.sin(1.12))); o=V((-27,0,9)); P.lathe(o,a,[(0,3.0),(1,3.4),(36,3.4),(36,3.2),(45,2.4),(53,.2)],36,mat='dkgreen',lo=False); [P.lathe(o+a*t,a,[(0,3.5),(h,3.5)],36,mat=m,lo=False) for t,h,m in ((6,.8,'dark'),(18,2.2,'red'),(35.4,.8,'dark'))]
    n=V((-a.z,0,a.x)); P.loft([[o+a*t+n*-3.6+V((0,y,0)),o+a*t+n*-3.6+V((0,-y,0)),o+a*t+n*-5.0+V((0,-y,0)),o+a*t+n*-5.0+V((0,y,0))] for t,y in ((0,3),(30,3))],mat='steel',lo=False); [P.loft([[o+a*(t+d)+n*h+V((0,k*3.6,0))+V((0,k*q,0)) for h,q in ((-4,0),(1,0),(1,.5),(-4,.5))] for d in (0,2)],mat='steel',lo=False) for t in (5,16,27) for k in (1,-1)]; [beam(P,(-6,y,6.6),o+a*20+n*-5+V((0,y,0)),.8,'bare',10) for y in (-2.4,2.4)]; bx(P,-31,-24,-5,5,7,9.6,'steel'); [bx(P,x-1,x+1,k*7.4-.9,k*7.4+.9,.3,6,'steel') for x in (-29,12) for k in (1,-1)]; [cyl(P,x,k*7.4,0,1.8,.4,'dark',16) for x in (-29,12) for k in (1,-1)]; bx(P,9,18,-6.2,6.2,7.2,13,'olive'); [bx(P,9.5+1.6*i,10.3+1.6*i,-6.4,6.4,8,12,'dark',.05) for i in range(5)]; return P
def sam_east():
    P=Part(); truck(P,48,(17,10,-9,-16),'olive'); a=V((-.10,0,1)).normalized()
    for y in (-4.9,-1.65,1.65,4.9): o=V((-19,y,6)); P.lathe(o,a,[(0,1.45),(.3,1.62),(33,1.62),(33.4,1.45)],24,mat='olive',lo=False); [P.lathe(o+a*t,a,[(0,1.75),(.7,1.75)],24,mat='dark',lo=False) for t in (3,12,21,31)]; P.lathe(o+a*31.9,a,[(0,1.72),(1.3,1.72),(1.5,1.3)],24,mat='red',lo=False)
    bx(P,-22.6,-16,-7,7,15,16.4,'steel'); bx(P,-22.6,-16,-7,7,28,29.4,'steel'); [beam(P,(-3,y,7),(-17,y,24),.7,'bare',10) for y in (-5,5)]; bx(P,2,11,-6.2,6.2,7.2,13,'olive'); cyl(P,6,0,13,1.4,6,'steel',14); P.loft([[(7+h*.35+d,y,24+h) for y,h in ((-5.5,-6),(5.5,-6),(5.5,6),(-5.5,6))] for d in (0,1.3)],mat='dkgreen',lo=False); [P.loft([[(8.35+h*.35+d,y+b,24+h+c) for b,c in ((-.42,-.42),(.42,-.42),(.42,.42),(-.42,.42))] for d in (0,.25)],mat='metal',lo=False,bevel=0) for y in (-4.4+1.1*i for i in range(9)) for h in (-4.9+1.1*j for j in range(10))]; [bx(P,x-1,x+1,k*7.4-.9,k*7.4+.9,.3,6,'steel') for x in (-22,2) for k in (1,-1)]; return P
def sam_west():
    P=Part(); pad(P,26,22,'concrete',1); P.lathe((0,0,1),(0,0,1),[(0,9),(2,9),(2,7),(4,7)],36,mat='tan',lo=False); [beam(P,(0,0,2),(18*math.cos(a),18*math.sin(a),1.4),1.1,'tan',8) for a in (math.pi/4+math.pi/2*i for i in range(4))]; bx(P,-5,5,-7.6,-5.8,4,13,'tan'); bx(P,-5,5,5.8,7.6,4,13,'tan'); a=V((math.cos(.62),0,math.sin(.62))); n=V((-a.z,0,a.x)); o=V((-10,0,7))
    for i in (-1,1):
        for j in (0,1): c=o+V((0,i*3.15,0))+n*(j*5.6); P.loft([[c+a*t+V((0,y*2.9,0))+n*(h*2.6) for y,h in ((-1,-1),(1,-1),(1,1),(-1,1))] for t in (0,26)],mat='tan',lo=False,bevel=.3); P.loft([[c+a*t+V((0,y*2.4,0))+n*(h*2.1) for y,h in ((-1,-1),(1,-1),(1,1),(-1,1))] for t in (25.8,26.3)],mat='red' if (i+j)%2==0 else 'dark',lo=False); [P.loft([[c+a*(t+d)+V((0,y*3.05,0))+n*(h*2.75) for y,h in ((-1,-1),(1,-1),(1,1),(-1,1))] for d in (0,.8)],mat='paint',lo=False) for t in (2,9,16,23)]
    bx(P,-22,-15,10,20,1,9,'tan'); [bx(P,-22.3,-14.7,11+1.5*i,11.8+1.5*i,3,7,'dark',.05) for i in range(6)]; bx(P,12,22,-20,-12,1,7,'tan'); cyl(P,17,-16,7,1,4,'steel',12); P.loft([[(17+h*.3+d,-16+y,15+h) for y,h in ((-4.5,-4.5),(4.5,-4.5),(4.5,4.5),(-4.5,4.5))] for d in (0,1)],mat='dark',lo=False); return P
def dronebody(P,o,a,s=1,mat='pale'):
    """delta wing drone with a pusher propeller, flying along a"""
    a=V(a).normalized(); y=V((0,1,0)); n=a.cross(y).normalized()*-1; n=n if n.z>=0 else -n; o=V(o); q=lambda f,b,h:o+a*f*s+y*b*s+n*h*s
    P.lathe(q(-7,0,0),a,[(0,1.2*s),(2*s,1.45*s),(11*s,1.35*s),(15*s,.9*s),(17.5*s,.1*s)],24,mat=mat,lo=False)
    for k in (1,-1): P.loft([[q(8.5,k*.9,h*.45),q(-5.4,k*10,h*.15),q(-7.4,k*10,h*.15),q(-7,k*.9,h*.45)] for h in (1,-1)],mat=mat,lo=False,bevel=0); P.loft([[q(-4.6,k*10+t,-2),q(-7.8,k*10+t,-2.6),q(-7.8,k*10+t,2.6),q(-5.8,k*10+t,2.4)] for t in (-.15,.15)],mat='red',lo=False,bevel=0)
    P.lathe(q(-8.4,0,0),a,[(0,.5*s),(1.6*s,.7*s)],12,mat='dark',lo=False); P.loft([[q(-8.3,b,h) for b,h in ((-.35,-3),(.35,-3),(.35,3),(-.35,3))],[q(-8.1,b,h) for b,h in ((-.35,-3),(.35,-3),(.35,3),(-.35,3))]],mat='dark',lo=False,bevel=0)
def drone():
    P=Part(); truck(P,44,(15,-6,-13),'tan'); a=V((.94,0,.34)); bx(P,-21,8,-10,10,7.2,8,'steel')
    for j in range(3): z=9+6.2*j; [beam(P,(-20,k*10.6,z),(8,k*10.6,z+8),.5,'steel') for k in (1,-1)]; dronebody(P,(-7,0,z+5),a,.95)
    [beam(P,(x,k*10.6,7.4),(x,k*10.6,29 if x>0 else 22),.5,'steel') for x in (-19,7) for k in (1,-1)]; dronebody(P,(24,2,46),(.98,0,.12),1.25); return P
# ---------------------------------------------------------------- aircraft; only the outlines differ
def jet(P,o,L,sect,wing,tail,fin,can,eng,mat,mat2,canard=None):
    """sect: (x, half width, bottom, middle, top, half width of the top); surfaces: (x,y) corners for one side; fin: root x0,x1, tip x0,x1, height, y at root, lean"""
    ox,oy,oz=o; P.loft([[(ox+x,oy+a*w,oz+z) for a,z,w in ((-1,zm,w),(-.62,zb,w),(.62,zb,w),(1,zm,w),(1,zt,wt),(-1,zt,wt))] for x,w,zb,zm,zt,wt in sect],mat=mat,lo=False,bevel=.12,smooth=False)
    for k in (1,-1):
        for S,z,t,m in ((wing,0,.34,mat),(tail,-.1,.24,mat2),(canard,.9,.22,mat2)):
            if S: P.loft([[(ox+x,oy+k*y,oz+z+h*t*(1 if i in (0,len(S)-1) else .35)) for i,(x,y) in enumerate(S)] for h in (1,-1)],mat=m,lo=False,bevel=0)
        x0,x1,u0,u1,h,y,l=fin; P.loft([[(ox+x0,oy+k*(y+s*.2),oz+.8),(ox+x1,oy+k*(y+s*.2),oz+.8),(ox+u1,oy+k*(y+l+s*.1),oz+h),(ox+u0,oy+k*(y+l+s*.1),oz+h)] for s in (1,-1)],mat=mat2,lo=False,bevel=0); P.loft([[(ox+x0+(u0-x0)*t,oy+k*(y+l*t+s*.24),oz+.8+(h-.8)*t) for t in (.72,.86)]+[(ox+x1+(u1-x1)*t,oy+k*(y+l*t+s*.24),oz+.8+(h-.8)*t) for t in (.86,.72)] for s in (1,-1)],mat='red',lo=False,bevel=0)
    a,b,zc,w=can; P.loft([[(ox+a+(b-a)*t,oy+w*r*math.cos(q),oz+zc+w*1.15*r*math.sin(q)) for q in (math.pi*i/10 for i in range(11))] for t,r in ((0,.08),(.15,.62),(.4,1),(.65,.92),(.88,.5),(1,.06))],mat='gold' if mat=='jet' else 'glass',lo=False,smooth=True)
    for y in eng[1]: P.lathe((ox+eng[0]+1.5,oy+y,oz+.1),(-1,0,0),[(0,eng[2]),(2.4,eng[2]*.92),(3.8,eng[2]*.72),(3.8,eng[2]*.6),(1.5,eng[2]*.6)],24,mat='steel',lo=False); P.lathe((ox+eng[0]-.6,oy+y,oz+.1),(-1,0,0),[(0,eng[2]*.6),(.1,eng[2]*.6)],20,mat='dark',lo=False)
def f22(o=(0,0,8)):
    P=Part(); jet(P,o,0,[(23,.1,0,.1,.2,.05),(17,1.5,-.9,.2,1.1,.8),(10,2.6,-1.5,.1,1.5,1.4),(6,4.4,-1.7,.1,1.6,2.2),(-8,4.6,-1.6,.1,1.5,2.6),(-15,3.6,-1.1,.1,1.1,2.4)],[(8,4),(-5,16),(-8.4,16),(-9.4,4)],[(-10,3.4),(-16.4,10),(-19.6,10),(-17.5,3.4)],(-5,-13,-11.4,-15.4,7.2,4.0,2.9),(9.5,18,1.1,1.25),(-15,(-1.6,1.6),1.5),'jet','jet2'); return P
def f35(o=(0,0,8)):
    P=Part(); jet(P,o,0,[(19,.1,0,.1,.2,.05),(14,1.6,-1.1,.2,1.2,.8),(8,3.0,-2.0,.1,1.8,1.6),(4,4.2,-2.3,.1,2.0,2.2),(-8,3.9,-2.0,.1,1.8,2.2),(-13,2.4,-1.3,.1,1.3,1.6)],[(6,4),(-4,13),(-7,13),(-8.6,3.6)],[(-9,2.8),(-14.4,8.6),(-17.6,8.6),(-16,2.4)],(-5.5,-12,-11,-14.6,6.6,3.2,2.4),(7.5,15,1.3,1.35),(-13,(0,),2.0),'jet','jet2'); return P
def su57(o=(0,0,8)):
    P=Part(); jet(P,o,0,[(25,.1,0,.1,.2,.05),(19,1.4,-.8,.2,1.1,.8),(13,2.3,-1.2,.1,1.6,1.1),(8,5.2,-1.3,.1,1.5,1.7),(-9,5.8,-1.3,.1,1.2,2.4),(-16,4.6,-.9,.1,.9,2.6)],[(11,4.6),(-6.5,17),(-9,17),(-10.6,5)],[(-11,4.6),(-16.6,11),(-19.8,11),(-18,4.4)],(-10,-16.4,-14.6,-17.6,5.6,4.6,1.9),(12,20,1.2,1.2),(-16,(-3.1,3.1),1.5),'navy','jet'); P.lathe((o[0]-20,o[1],o[2]+.2),(1,0,0),[(0,.2),(1.5,.9),(8,1.3)],16,mat='navy',lo=False); return P
def j20(o=(0,0,8)):
    P=Part(); jet(P,o,0,[(25,.1,0,.1,.2,.05),(19,1.5,-.9,.2,1.1,.8),(12,2.5,-1.5,.1,1.6,1.3),(8,4.2,-1.7,.1,1.6,2.0),(-11,4.4,-1.5,.1,1.5,2.4),(-17,3.6,-1.1,.1,1.1,2.4)],[(0,4),(-11.4,14.4),(-14.6,14.4),(-15.4,3.8)],None,(-10.5,-16,-14,-17.6,6.0,3.6,2.2),(11.5,20.4,1.1,1.25),(-17,(-1.6,1.6),1.45),'jet2','jet',canard=[(8.6,3.4),(3.6,9.4),(1.4,9.4),(2.6,3.4)]); return P
ALL=dict(us_command=us_command,cn_factory=cn_factory,gla_arms=gla_arms,radar=radar,oil=oil,nuclear=nuclear,silo=silo,tel=tel,sam_east=sam_east,sam_west=sam_west,drone=drone,f22=f22,f35=f35,su57=su57,j20=j20)
def look():
    out=[]
    for name,c in COL.items():
        m=bpy.data.materials.new(name); m.use_nodes=True; N=m.node_tree.nodes; K=m.node_tree.links; b=next(n for n in N if n.type=='BSDF_PRINCIPLED'); g=N.new('ShaderNodeNewGeometry'); t=N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=.22; t.inputs['Detail'].default_value=7; K.new(g.outputs['Position'],t.inputs['Vector'])
        r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.3; r.inputs[2].default_value=.7; r.inputs[3].default_value=.70; r.inputs[4].default_value=1.12; K.new(t.outputs[0],r.inputs[0]); a=N.new('ShaderNodeAmbientOcclusion'); a.samples=3; a.inputs['Distance'].default_value=5; p=N.new('ShaderNodeMath'); p.operation='MULTIPLY'; K.new(r.outputs[0],p.inputs[0]); K.new(a.outputs['AO'],p.inputs[1]); s=N.new('ShaderNodeVectorMath'); s.operation='SCALE'; s.inputs[0].default_value=[(x/255)**2.2 for x in c]; K.new(p.outputs[0],s.inputs['Scale']); K.new(s.outputs[0],b.inputs['Base Color'])
        b.inputs['Roughness'].default_value=dict(glass=.12,gold=.35,metal=.45,jet=.45,jet2=.45,navy=.45).get(name,.8); b.inputs['Metallic'].default_value=dict(metal=.35,gold=.5,bare=.5,steel=.3).get(name,0)
        if name=='lamp': b.inputs['Emission Color'].default_value=(1,.95,.8,1); b.inputs['Emission Strength'].default_value=1.5
        out.append(m)
    return out
if __name__=='__main__':
    out,*names=sys.argv[sys.argv.index('--')+1:]
    for name in names:
        bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.samples=24; S.cycles.use_denoising=True; S.view_settings.view_transform='Standard'; S.render.threads_mode='FIXED'; S.render.threads=int(os.environ.get('THREADS','4'))
        P=ALL[name](); o=obj(P.hi,name,look(),40); B=[V(c) for c in o.bound_box]; lo=V([min(b[i] for b in B) for i in range(3)]); hi=V([max(b[i] for b in B) for i in range(3)]); mid=(lo+hi)/2; R_=(hi-lo).length/2; air=name in ('f22','f35','su57','j20')
        bpy.ops.mesh.primitive_plane_add(size=4000); g=bpy.context.object; m=bpy.data.materials.new('g'); m.use_nodes=True; b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=(.40,.29,.17,1); b.inputs['Roughness'].default_value=1; t=m.node_tree.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=90; t.inputs['Detail'].default_value=9; r=m.node_tree.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[1].position=.7; r.color_ramp.elements[0].color=(.30,.20,.11,1); r.color_ramp.elements[1].color=(.47,.35,.21,1); m.node_tree.links.new(t.outputs[0],r.inputs[0]); m.node_tree.links.new(r.outputs[0],b.inputs['Base Color']); g.data.materials.append(m)
        l=bpy.data.objects.new('s',bpy.data.lights.new('s','SUN')); S.collection.objects.link(l); l.data.energy=3.6; l.data.angle=.015; l.rotation_euler=V((-.35,.75,-.72)).to_track_quat('-Z','Y').to_euler(); S.world=bpy.data.worlds.new('w'); S.world.use_nodes=True; q=S.world.node_tree.nodes['Background']; q.inputs[0].default_value=(.62,.68,.82,1); q.inputs[1].default_value=.75
        d=V((.80,-.62,.86 if not air else 1.05)).normalized(); c=bpy.data.objects.new('c',bpy.data.cameras.new('c')); S.collection.objects.link(c); c.data.angle=.40; c.data.clip_end=5000; c.location=mid+d*R_/math.sin(.2)*(1.02 if not air else .92); c.rotation_euler=(mid-c.location).to_track_quat('-Z','Y').to_euler(); S.camera=c; S.render.resolution_x,S.render.resolution_y=1000,750; S.render.image_settings.file_format='JPEG'; S.render.image_settings.quality=90; S.render.filepath=os.path.join(out,name+'.jpg'); bpy.ops.render.render(write_still=True); print('CONCEPT',name,len(P.hi.faces),[round(x) for x in hi-lo])
