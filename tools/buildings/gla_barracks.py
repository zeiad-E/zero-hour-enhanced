"""The GLA barracks: an old caravan inn (khan) that the fighters turned into a training camp. 1.2 times the size of the original (104 x 90 units; original 87 x 74).
Front looks to -y (game +x). Soldiers appear at (0,0) and walk out through the gate: |x| < 7 stays free from y=0 to the front. The game's camera sees the front right, so low things stand there.
blender -b --factory-startup --python gla_barracks.py -- <out folder> <draft|sheet|final> [view...]     views: hero game back left right"""
import sys, os, bmesh; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import barracks as U; from gla_kit import *; import gla_hq as H
from contextlib import contextmanager
from gla_hq import canopy, drums
PI=math.pi; VIEWS=dict(hero=((-1,0,21),(136,-216,168),55),game=((0,2,21),(0,-230,216),54),back=((0,0,21),(-132,212,160),55),left=((0,0,21),(-226,-84,150),55),right=((0,0,20),(226,-24,150),55))
@contextmanager
def put(P,x,y,ang=0,z=0,s=1):
    """what is built inside around the origin is made smaller, turned and moved to its place"""
    keep=P.hi; P.hi=t=bmesh.new(); yield; c,q=math.cos(ang)*s,math.sin(ang)*s       # a mesh of its own: after remove_doubles() new points may take old places in the list
    for v in t.verts: a,b,h=v.co; v.co=(x+a*c-b*q,y+a*q+b*c,z+h*s)
    me=bpy.data.meshes.new('t'); t.to_mesh(me); t.free(); keep.from_mesh(me); bpy.data.meshes.remove(me); P.hi=keep
def at(P,x,y,ang,z,f,*a,s=1,**k):
    with put(P,x,y,ang,z,s): f(P,*a,**k)
# --- things of this camp
def rpg(P,c,u,L=5.4,mat='khaki'):
    """launcher with its rocket; u: the way it points"""
    c,u=V(c),V(u).normalized(); up=V((0,0,1)) if abs(u.z)<.8 else V((0,-1,0)); P.lathe(c-u*L*.5,u,[(0,.36),(.35,.2),(L*.62,.2),(L*.62,.13),(L*.72,.13),(L*.74,.36),(L*.84,.40),(L,.04)],12,mat=mat); P.lathe(c-u*L*.28,u,[(0,.27),(L*.24,.27)],12,mat='wood'); [bar(P,c+u*q,c+u*(q-.15)-up*.95,.24,'woodd') for q in (-.1,.75)]
def bed(P,m='rug',roll=True):
    """string bed with a blanket, head to +y"""
    [bx(P,i*1.45-.14,i*1.45+.14,j*2.9-.14,j*2.9+.14,0,1.5,'woodd',0) for i in (1,-1) for j in (1,-1)]; bx(P,-1.6,1.6,-3.1,3.1,1.2,1.5,'wood',.05); bx(P,-1.45,1.45,-2.9,2.9,1.5,1.85,'tan',.12); bx(P,-1.5,1.5,-2.7,.9,1.8,2.1,m,.12); roll and bx(P,-1.0,1.0,1.7,2.7,1.8,2.45,'mark',.2)
def bedroll(P,m='rugb'): P.lathe((-1.5,0,.65),(1,0,0),[(0,.1),(.02,.62),(3,.62),(3.02,.1)],14,mat=m); [hoop(P,(q,0,.65),(1,0,0),[(0,.6),(0,.68),(.2,.68),(.2,.6)],14,'rope') for q in (-.8,.7)]
def dummy(P,m='bag'):
    """straw man on a cross, target on the chest"""
    bar(P,(0,0,0),(0,0,7.0),.34,'woodd'); bar(P,(-2.1,0,5.0),(2.1,0,5.0),.3,'woodd'); P.lathe((0,0,1.9),(0,0,1),[(0,.3),(.2,1.0),(1.4,1.15),(2.9,1.35),(3.5,1.0),(3.8,.4)],16,mat=m); P.lathe((0,0,5.5),(0,0,1),[(0,.3),(.3,.75),(.9,.85),(1.5,.6),(1.75,.1)],14,mat=m); [P.lathe((0,-1.2-.05*i,4.0),(0,-1,0),[(0,r),(.06,r)],18,mat=c) for i,(r,c) in enumerate(((.95,'mark'),(.62,'red'),(.28,'mark')))]; [P.lathe((k*.9,0,5.0),(k,0,0),[(0,.5),(1.2,.42),(1.3,.1)],10,mat=m) for k in (1,-1)]
def doorboard(P,w=4.6,h=6,m='plateb'):
    """scrap sheet on two posts with a painted target"""
    [bar(P,(k*w*.42,.25,0),(k*w*.42,.25,h+.5),.34,'woodd') for k in (1,-1)]; bx(P,-w/2,w/2,-.12,.1,1.1,h+.2,m,.05); [P.lathe((0,-.13-.04*i,h*.6),(0,-1,0),[(0,r),(.05,r)],26,mat=c) for i,(r,c) in enumerate(((2.0,'mark'),(1.45,'red'),(.9,'mark'),(.4,'red')))]
def cans(P,w=7):
    """plank on two drums with bottles and tins to shoot at"""
    [barrel(P,k*(w/2-1),0,0,m) for k,m in ((1,'rust'),(-1,'tan'))]; bx(P,-w/2-.4,w/2+.4,-.7,.7,4.25,4.6,'wood',.05); [cyl(P,-w/2+.6+i*(w-1.2)/5,0,4.6,.28,1.0 if i%2 else .75,('green','steel','red','green','copper','steel')[i],.12 if i%2 and i!=5 else .28,12) for i in range(6)]
def hulk(P):
    """burnt-out tank, target for the rocket men; gun to -x"""
    bx(P,-8.6,8.6,-3.0,3.0,1.4,3.4,'rust',.3); P.side([(-9.2,2.6),(-7.6,4.3),(8.2,4.3),(9.0,3.0),(8.4,2.4),(-8.4,2.0)],-3.9,3.9,mat='rust',bevel=.15)
    for k in (1,-1):
        P.side([(-9.0,1.9),(-7.6,.2),(7.4,.2),(9.0,1.8),(8.6,3.0),(-8.6,3.0)],k*4.0-1.0,k*4.0+1.0,mat='dsteel',bevel=.15); [P.lathe((-6.4+2.6*i,k*5.02-.25*k,1.45),(0,k,0),[(0,1.25),(.3,1.25),(.34,.8),(.3,.3),(.42,.05)],18,mat='rust') for i in range(6)]; bx(P,-8.8,8.4,k*4.0-1.2,k*4.0+1.2,3.3,3.6,'plate',.06)
    with put(P,-.6,0,-.28,4.1): P.lathe((0,0,0),(0,0,1),[(0,3.5),(.5,3.7),(1.5,3.1),(2.3,2.0),(2.5,.1)],28,mat='plate'); beam(P,(-2.8,0,1.1),(-11,0,.5),.42,'rust',12); hoop(P,(-10.4,0,.55),(1,0,0),[(0,.4),(0,.62),(.9,.62),(.9,.4)],14,'rust'); cyl(P,1.2,-1.1,2.1,.95,.5,'dsteel',seg=18)      # turret knocked out of its seat
def campfire(P):
    [P.lathe((2.1*math.cos(t),2.1*math.sin(t),-.1),(0,0,1),[(0,.65),(.5,.62),(.85,.1)],9,mat='conc2') for t in (2*PI*i/10 for i in range(10))]; cyl(P,0,0,.05,1.7,.12,'dsteel',seg=20); [bar(P,(1.5*math.cos(t),1.5*math.sin(t),.25),(-.3*math.cos(t),-.3*math.sin(t),1.2),.42,'woodd') for t in (.2,1.5,2.7,3.9,5.2)]; [bar(P,(3*math.cos(t),3*math.sin(t),0),(0,0,5.4),.2,'dsteel') for t in (.9,3.0,5.1)]; beam(P,(0,0,5.3),(0,0,3.6),.07,'dsteel',5); P.lathe((0,0,2.2),(0,0,1),[(0,.5),(.2,.95),(.9,1.0),(1.3,.6),(1.5,.15)],18,mat='copper')
def mat_(P,w,l,m): bx(P,-w/2,w/2,-l/2,l/2,.02,.16,m,.04)
def well(P): hoop(P,(0,0,0),(0,0,1),[(0,2.9),(2.6,2.7),(2.9,2.3),(2.6,2.0),(0,2.0)],28,'block'); cyl(P,0,0,1.5,2.0,.05,'glass',seg=24); [pole(P,k*2.5,0,2,8.2,.3) for k in (1,-1)]; beam(P,(-3.2,0,7.6),(3.2,0,7.6),.3,'woodd'); beam(P,(0,0,7.4),(0,0,4.2),.08,'rope',5); cyl(P,0,0,3.2,.55,1.0,'wood',.7,14)
def wash(P,a,b,n,seed=1):
    """washing on a line"""
    r=random.Random(seed); a,b=V(a),V(b); cable(P,a,b,.5,.07); d=(b-a).normalized(); s=V((-d.y,d.x,0))
    for i in range(n): c=a.lerp(b,(i+.5)/n)-V((0,0,.45)); w=r.uniform(.9,1.35); h=r.uniform(2.2,3.4); g=[c+d*(-w+2*w*u/4)+s*(.18*math.sin(u*2+v))*v-V((0,0,h*v/4)) for v in range(5) for u in range(5)]; P.add(g,[[v*5+u,v*5+u+1,(v+1)*5+u+1,(v+1)*5+u] for v in range(4) for u in range(4)],mat=('mark','tarpg','tarpt','tan','rug','tarpg')[(i*5+seed)%6],smooth=True,bevel=0)
def arcade(P,n,w,zt,depth,r=3.0):
    """row of pointed arches along x, front at y=0, flat roof behind it that is the gallery of the upper floor"""
    for i in range(n): archwall(P,(i-(n-1)/2)*w,0,1.9,G,w/2,zt,r,zt-7.4,zt-2.6,'mud'); A=archpts(r,G,zt-7.4,zt-2.6); x=(i-(n-1)/2)*w; [bar(P,(x+p[0],-.05,p[1]),(x+q[0],-.05,q[1]),.34,'mudd') for p,q in zip(A,A[1:])]
    L=n*w/2; [adobe(P,(x-1.5,x+1.5,-1.0,2.2),G,zt+1.6,.35,.6,.12,'mud',.6) for x in ((i-n/2)*w for i in range(n+1))]; bx(P,-L-.4,L+.4,.1,depth,zt-.9,zt,'mudroof',.1); adobe(P,(-L-.6,L+.6,-.3,1.5),zt-.5,zt+1.7,.1,.5,.12,'mudd',.4); [beam(P,(-L+(k+.5)*2*L/(2*n),2,zt-1.5),(-L+(k+.5)*2*L/(2*n),-1.5,zt-1.5),.34,'wood',8) for k in range(2*n)]
def gunline(P,w,z=0):
    """what is trained with today: sandbag wall, rugs to lie on, rifles and a machine gun on the bags"""
    n=round(w/6.6)
    for i in range(n):
        x=-w/2+w*(i+.5)/n; bags(P,[(x-2.4,0,z),(x+2.4,0,z)],2); at(P,x,-4.4,0,z,mat_,3.0,6.2,('rug','rugb','tarpg')[i%3]); U.gun(P,(x,-.3,z+2.95),(.1,1,.04),(0,0,1),5.0,'mg' if i==1 else 'rifle'); box_(P,x+2.0,-3.0,z,1.3,1.9,1.1,'green',.2)
def camp():
    P=P_(); base(P,rect(-53,53,-46,46),skirt=4)
    # ---- outer wall: high at the back and at the left, low where the camera looks in; one piece fell and was closed with scrap
    awall(P,(-50.5,43.5),(50,43.5),13,3.6); awall(P,(-50.5,-44),(-50.5,43),13,3.6); awall(P,(50.5,43),(50.5,2),9.5,3.4); awall(P,(50.5,-9),(50.5,-43),7.4,3.4,sag=1.6); awall(P,(50.5,3),(50.5,-10),3.2,3.8,sag=1.8); awall(P,(-49,-43.5),(-15,-43.5),9.5,3.4); awall(P,(15,-43.5),(50,-43.5),7.4,3.4)
    [sheetp(P,(52.4,-9+4.2*i),(52.4,-4.9+4.2*i),7.4+(i%2)*.8,G+.3,m,tilt=.3*(i-1)) for i,m in enumerate(('scrap','scrapb','scrap'))]; [pole(P,51.9,y,G,9.4,.3) for y in (-7.5,2.6)]; merlons(P,(19,-43.5,0),(40,-43.5,0),G+7,5,2.0,2.4); merlons(P,(50.5,5,0),(50.5,31,0),G+9.1,5,2.2,2.4); merlons(P,(-17,-43.5,0),(-35,-43.5,0),G+9.1,4,2.2,2.4); merlons(P,(18,43.5,0),(38,43.5,0),G+12.6,4,2.4,2.6)
    # ---- gate: two posts, palm trunks across, cloth with two crossed rifles
    at(P,0,5,0,.2,H.gateposts,s=.8); [beam(P,(-14.5,y,23.6+e),(14.5,y+.3,23.3+e),.62,'woodd',10) for y,e in ((-43.8,0),(-42.3,.15))]; tx=lambda u,v:(-6+12*u,-44.7-.45*math.sin(u*8+v*3)*v,23.4-8.4*v-.9*abs(math.sin(u*PI*3))*(v==1)); n,m=18,10; P.add([tx(i/n,j/m) for j in range(m+1) for i in range(n+1)],[[j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i] for j in range(m) for i in range(n)],mat='tarpt',smooth=True,bevel=0); U.crossed(P,(0,-45.35,19.6),(1,0,0),(0,0,1),8.6,'mark',.12); [path(P,[(x,-44.6,23.2),(x,-42,24.4)],.12,'rope') for x in (-5,-1.7,1.7,5)]
    # ---- hall with the dome: classroom and quarters of the trainers; its doorway is where the soldiers come from
    z,(a,b,c,d)=hall(P,-22,17,15,44,18,1.1,horn=3.4,teeth=5); at(P,-2.5,26.3,0,.38,H.portal,s=.62); toron(P,-22,17,15,44,G,18,1.1,(14.6,),'RB',7); [beam(P,(x,17,14.6),(x,13.6,14.6),.4,'wood') for x in (-20,-16.4,-13.2,8.4,11.8,15)]; [shutter(P,(x,15.8,7),(0,-1,0),3.0,5) for x in (-16.8,12)]; [shutter(P,(16.3,y,7),(1,0,0),3,5) for y in (24,35)]; [shutter(P,(x,43.3,7),(0,1,0),3.2,5) for x in (-16,-3,10)]
    C=(-2.5,31); o=lambda r,n=16:[(C[0]+r*math.cos(t),C[1]+r*math.sin(t)) for t in (2*PI*(i+.5)/n for i in range(n))]; R=10.2; prism(P,o(R+.7),z-.3,o(R+.4),z+1.2,'mudd',.2); prism(P,o(R),z+1,o(R-.2),z+6.4,'mud',.15); prism(P,o(R+.12),z+4.5,o(R+.1),z+6.4,'tile',.08); prism(P,o(R+.9),z+6.4,o(R+1),z+7.3,'team',.12); prism(P,o(R+.5),z+7.3,o(R+.1),z+7.9,'mudd',.12); D=z+7.8
    for i in range(0,16,2): t=2*PI*(i+1)/16; q=V((math.cos(t),math.sin(t),0)); shutter(P,V((*C,z+1.7))+q*(R*math.cos(PI/16)-.15),q,1.9,2.4)
    melon(P,(*C,D),9.5,13.6,20,bulge=.03,sub=5); spire(P,(*C,D+13.8),.55); [muddome(P,x,y,z-.1,2.6) for x,y in ((-17,20.4),(12,20.4),(-17,39),(12,39))]; at(P,11.6,30,.2,z,crate,0,0,0,3.6,3,2.6); gdish(P,(12,33.5,z+4.4),2.9,(.35,-.7,.6)); cyl(P,12,34,z,.3,3.6,'steel',seg=10)
    # ---- dormitory at the left: arcade below, gallery and rooms above, beds on the roof
    Y0,Y1=-3,43.5; m=(Y0+Y1)/2; adobe(P,(-51,-30.5,Y0,Y1),G,13.6,.3,1.2,.3); 
    with put(P,-24,m,PI/2,0): arcade(P,5,9.3,13.2,8)
    [at(P,-31.2,m+(i-2)*9.3,PI/2,0,shutter,(0,0,G+.3),(0,-1,0),3.4,7.0,'green' if i%2 else 'wood') for i in range(5)]; [at(P,-28.6,m+(i-2)*9.3+k,PI/2+.1*k,G,bedroll,mm) for i,k,mm in ((0,1.8,'rug'),(0,-2.2,'rugb'),(1,2,'tarpg'),(3,-1.5,'rug'),(3,2.2,'tarpt'),(4,-2,'rugb'))]; [adobe(P,(-30.5,-22.6,y-1.1,y+1.1),G,13.4,.2,.6,.15) for y in (Y0+.3,Y1-.4)]
    z2,(a,b,c,d)=hall(P,-51,-31,Y0,Y1,26.5,1.1,plinth=14,horn=2.6,teeth=5.4); toron(P,-51,-31,Y0,Y1,13,26.5,.9,(23.3,),'FRL',9); [shutter(P,(-31.7,m+(i-2)*9.3,14),(1,0,0),3.0,6.4,'green' if i%2==0 else 'wood') for i in range(5)]; [shutter(P,(-31.8,m+(i-1.5)*9.3,16.6),(1,0,0),2.2,3.2) for i in range(4)]; lookout(P,(-41,Y0+.8,14.5),(0,-1,0),8,8); [lookout(P,(-50.3,y,14.5),(-1,0,0),8,8) for y in (6,24)]; [shutter(P,(-50.4,y,16),(-1,0,0),2.8,4.6) for y in (-.0,15,)]; [shutter(P,(-50.6,y,6),(-1,0,0),2.6,3.6) for y in (-.0,8,16,24)]
    wash(P,(-25.6,2,20),(-25.6,18,20),7,2); wash(P,(-25.6,24,20),(-25.6,38,20),6,5); [pole(P,-25.2,y,13.2,20.6,.24) for y in (2,18,24,38)]
    [at(P,x,y,.04*((i*7)%5-2)+(PI if x>-41 else 0),z2,bed,mm) for i,(x,y,mm) in enumerate(((-46.6,3.4,'rug'),(-42.6,3.4,'tarpg'),(-38.4,3.6,'rugb'),(-34.8,3.4,'tarpt'),(-46.6,12.4,'tarpg'),(-42.5,12.4,'rugb'),(-38.4,12.2,'rug'),(-34.8,12.4,'tarpg'),(-38.4,21,'tarpt'),(-34.8,21.2,'rug')))]; canopy(P,-48.8,-40.6,16.8,28.4,z2,(8,8,7,7),'tarpt',2.0,3); at(P,-44.6,22,PI/2,z2,mat_,8,5.6,'rug')
    # ---- corner tower behind it, with radio
    x0,x1,y0,y1=-54,-37,30,47; zt,q=tower(P,x0,x1,y0,y1,G,37,1.9); e=lambda h:1.9*(h-G)/36-.25; toron(P,x0,x1,y0,y1,G,37,1.9,(33,),'FRBL',4); toron(P,x0,x1,y0,y1,G,37,1.9,(21,),'LB',4); adobe(P,(x0-.5,x1+.5,y0-.5,y1+.5),G,4,.8,1.4,.35,'mudd'); mx,my=(x0+x1)/2,(y0+y1)/2
    for h,S in ((28.6,'FRBL'),(15,'BL'),(8,'BL')):
        for s,p,n_ in (('F',(mx,y0),(0,-1,0)),('R',(x1,my),(1,0,0)),('B',(mx,y1),(0,1,0)),('L',(x0,my),(-1,0,0))): s in S and [shutter(P,V((*p,h))-V(n_)*e(h+2)+V((-n_[1],n_[0],0))*k*3.2,n_,2.0,3.6) for k in (1,-1)]
    i=1.9*23.6/36; prism(P,rect(x0,x1,y0,y1,i-.22),24.4,rect(x0,x1,y0,y1,i-.1),26.8,'team',.1); canopy(P,q[0]+1,q[1]-1,q[2]+1,q[3]-1,zt,(8.6,8.6,7,7),'tarp',2.2,1); bags(P,[(q[0]+3.6,q[2]+.8,zt+2.9),(q[1]-3.6,q[2]+.8,zt+2.9)],1); speakers(P,-38.4,31.4,zt+7.4,(-1.3,-.1)); beam(P,(-38.9,31.9,zt+2),(-38.9,31.9,zt+8),.22,'steel'); flagp(P,q[0]+.6,q[3]-.6,zt+4,17,10,6)
    # ---- weapon market at the front left, open to the yard: store rooms, pergola, tables
    ya,yb=-30,-5.5; my=(ya+yb)/2; z3,(a,b,c,d)=hall(P,-51,-36.5,ya,yb,13.5,.8,horn=2.4,plinth=3.5); toron(P,-51,-36.5,ya,yb,G,13.5,.8,(10.6,),'F',4)
    with put(P,-37.1,my,PI/2,G): [at(P,x,-.7,0,0,U.rack,7.2,5,6.6,k) for x,k in ((-7.6,'rifle'),(7.6,'mg'))]; U.wallboard(P,6.4,7.4); [rpg(P,(-2.4+1.6*i,-1.0,2.7),(.05,.1,1)) for i in range(4)]
    for x in (-24.4,-36): [pole(P,x,y,G,11.6 if x>-30 else 12.4,.42) for y in (ya+1,my,yb-1)]
    beam(P,(-24.2,ya-.4,11.2),(-24.2,yb+.4,11.2),.4,'woodd'); [beam(P,(-36.9,ya+1+2.45*i,12.0),(-22.6,ya+1+2.45*i,11.7),.26,'wood',7) for i in range(10)]; tarp(P,[(-37,ya+.6,12.6),(-22.6,ya+.6,12.0),(-22.6,ya+8.4,12.0),(-37,ya+8.4,12.6)],1.5,'tarpg',12,.5,.3,3); tarp(P,[(-37,yb-7.2,12.6),(-22.6,yb-7.2,12.0),(-22.6,yb-.4,12.0),(-37,yb-.4,12.6)],1.5,'tarp',12,.5,.3,6)
    [at(P,-28.6,y,-PI/2,G,U.table,7.0,3.6,3.2,l,m) for y,l,m in ((my-7.6,'rifle','rug'),(my+.2,'pistol','tarpt'),(my+7.6,'mg','rugb'))]; [at(P,-20.4,y,.3*k,G,mat_,4.4,6.4,m) for k,y,m in ((0,my-7,'rugb'),(1,my+6.6,'rug'))]; [rpg(P,(-20.2+.1*i,my-9+1.5*i,G+.6),(1,.12,.02)) for i in range(4)]; at(P,-20.2,my+6.6,.3,G,crate,0,0,.15,3.2,2.4,1.7,0,'green'); at(P,-20.3,my+.2,-.25,G,crate,0,0,0,4.4,2.6,2); [rpg(P,(-20.3,my-.4+.8*i,G+2.2),(1,.02,0),4.6) for i in range(3)]; 
    watertank(P,-46,-12.5,z3,2.5,5); at(P,-44.5,-22.5,.1,z3,crate,0,0,0,5,3.6,3,0,'green'); at(P,-44.2,-22.6,0,z3+3.1,crate,0,0,0,4,3,2.4,0,'green'); bags(P,[(-38.2,-29,z3+2.9),(-38.2,-21,z3+2.9)],1)
    # ---- front left corner: watch tower; tunnel hatch beside it
    x0,x1,y0,y1=-53.5,-39,-47,-32.5; zt,q=tower(P,x0,x1,y0,y1,G,23,1.5); toron(P,x0,x1,y0,y1,G,23,1.5,(19.2,),'FRBL',4); adobe(P,(x0-.5,x1+.5,y0-.5,y1+.5),G,4,.8,1.4,.35,'mudd'); mx,my_=(x0+x1)/2,(y0+y1)/2; [shutter(P,V((mx,my_,h))+V((*o_,0))*(7.25-1.5*(h+1)/22+.25),(*o_,0),2.2,3.8) for h,S in ((12.6,((0,-1),(1,0),(0,1),(-1,0))),(6,((0,-1),(-1,0)))) for o_ in S]
    i=1.5*15.2/22; prism(P,rect(x0,x1,y0,y1,i-.2),16.2,rect(x0,x1,y0,y1,i-.1),18,'team',.1); canopy(P,q[0]+1,q[1]-1,q[2]+1,q[3]-1,zt,(8.4,8.4,7,7),'tarp',2,2); bags(P,[(q[0]+3,q[2]+.8,zt+2.9),(q[1]-3,q[2]+.8,zt+2.9)],1); pole(P,mx,q[2]+3,zt,zt+3.8,.2,'steel'); U.gun(P,(mx,q[2]+1.6,zt+4.6),(.15,-1,.05),(0,0,1),7.5,'mg',t=.5)
    at(P,-27.5,-37,0,.35,tunnel,0,0,G,s=.62); drums(P,-19.5,-38.6,ms=('rust','tan','green'))
    # ---- training ground at the front right: sand, things made of scrap
    U.pit(P,15.5,48.5,-41.5,-17,G); W=U.tyres; W(P,22,-39.5,G+.2,6,1.7)
    at(P,31,-20,0,G,U.climb,11,9.5); at(P,43,-20.5,0,G,U.net,10,10.5,6.5); at(P,31.6,-32,0,G+.1,U.crawl,8,15); at(P,42.4,-31.5,0,G,U.monkey,13,4,7.6,'rust')
    beam(P,(37.2,-40.4,G+4.5),(48,-40.4,G+4.5),.5,'wood',10); [barrel(P,x,-40.4,G+.1,m) for x,m in ((38.4,'rust'),(46.8,'tan'))]
    with put(P,20.8,-24,0,G): awall(P,(-3.6,0),(3.6,0),6.4,1.8,0,.2,sag=.6); wladder(P,(-2,-3.2,0),(-2,-.9,6.6),.8); beam(P,(1.8,-1,6.4),(2,-1.5,.2),.14,'rope',6)
    # ---- shooting range at the back right: rugs and sandbags at the line, straw men, drums, burnt tank
    U.pit(P,20.5,48.4,-9,35,G); at(P,34.5,-10.5,0,G,gunline,27); U.berm(P,20,40.5,33,42,G,11); canopy(P,20.5,34,-16,-7,G,(9.6,9.6,8.6,8.6),'tarpg',1.9,4)
    [at(P,x,y,a_,G+.1,f,*r) for x,y,a_,f,r in ((24,8,.1,dummy,()),(30,15,-.1,dummy,('rugb',)),(44.6,5,0,dummy,()),(38,10,.05,doorboard,()),(25,19,-.12,doorboard,(4.4,5.6,'plate')),(45.4,15,-.08,doorboard,(4,5.4,'scrapb')),(37.4,20,.06,cans,(7,)))]; at(P,31,27.4,.12,G,hulk); [tyres_(P,x,y,G,n,s) for x,y,n,s in ((21.6,29,3,1),(44.5,25,2,4))]
    # low rope fence between the range and the yard
    [pole(P,19.6,y,G,G+3.6,.28) for y in (-6,1,8)]; [cable(P,(19.6,y,G+h),(19.6,y+7,G+h),.25,.09) for y in (-6,1) for h in (3.2,1.9)]
    x0,x1,y0,y1=40.5,53.5,33,47; zt,q=tower(P,x0,x1,y0,y1,G,19,1.2); toron(P,x0,x1,y0,y1,G,19,1.2,(15.4,),'FRBL',4); adobe(P,(x0-.5,x1+.5,y0-.5,y1+.5),G,4,.8,1.4,.35,'mudd'); [shutter(P,(47,y1-.5,8),(0,1,0),2.4,4),shutter(P,(x1-.5,40,8),(1,0,0),2.4,4)]; [P.lathe((46.6,y0+.42-.05*i,9.4),(0,-1,0),[(0,r),(.25,r)],30,mat=c) for i,(r,c) in enumerate(((2.9,'mark'),(2.1,'red'),(1.3,'mark'),(.6,'red')))]; canopy(P,q[0]+.9,q[1]-.9,q[2]+.9,q[3]-.9,zt,(7.8,7.8,6.6,6.6),'tarp',1.8,5)
    # ---- yard: fire with rugs, well, loudspeaker, small things
    at(P,-13,-3.5,.3,G,campfire); [at(P,-13+5.6*math.cos(t),-3.5+5.4*math.sin(t),t+PI/2,G,mat_,4.6,2.8,m_) for t,m_ in ((1.9,'rug'),(3.1,'rugb'),(4.3,'rug'))]; at(P,14,4.5,.5,G,well); at(P,14.6,-12.6,.1,G,crate,0,0,0,4.2,3,2.4,0,'green'); at(P,14.5,-12.5,-.1,G+2.5,crate,0,0,0,3.4,2.4,1.7); tyres_(P,-11.6,-38.6,G,4,7)
    bunting(P,(-11,-42.5,22),(-22.8,-29,12),2.2,8); bunting(P,(-8.5,16,24),(-24,2,20.6),2.4,8); cable(P,(-45.5,38.5,46),(-2.5,31,44.5),3); [hedgehog(P,x,y,.6,3.0,t) for x,y,t in ((-20,-49.5,.3),(-29,-50,1.1),(20.5,-49.6,.8),(28.5,-49.8,.1))]
    return P
tyres_=tyres
if __name__=='__main__':
    import time; out,q,*views=sys.argv[sys.argv.index('--')+1:]; t=time.time(); bpy.ops.wm.read_factory_settings(use_empty=True); S=studio(*dict(final=(1400,880,24),sheet=(1010,635,18),draft=(760,478,6))[q]); S.render.threads=2; S.render.use_persistent_data=True; mats=look(); finish_look(mats); P=camp(); finish(P,mats); ground(mats,lambda x,y:-59<x<59 and -53<y<52)
    print('BUILT',len(P.hi.faces),f'{time.time()-t:.0f}s',flush=True); cams=VIEWS
    if os.environ.get('CAM'): e=[float(w) for w in os.environ['CAM'].split(',')]; cams=dict(zoom=(e[:3],e[3:6],e[6])); views=['zoom']
    for v in views or ('hero','game'): shoot(S,*cams[v],os.path.join(out,f'{v}{dict(final="",sheet="_s",draft="_d")[q]}.jpg')); print('SHOT',v,f'{time.time()-t:.0f}s',flush=True)
