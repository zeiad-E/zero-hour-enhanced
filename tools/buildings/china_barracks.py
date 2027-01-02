"""The Chinese barracks as a walled training camp, 1.2 times the size of the original (112 x 93 units): a school behind a piece of the Great Wall. The wall
climbs in steps from the front right, where the game's camera looks in, to the back left, where the drum tower stands. As in the original the soldiers come
out of the eight-sided tower and leave on the left of the front: from (-30, 0) straight to the gate at (-30, -46); they pass the weapon store on the way.
blender -b --factory-startup --python china_barracks.py -- <out folder> <draft|final> [view...]"""
import sys, os; os.environ['THREADS']=str(min(2,int(os.environ.get('THREADS','2')))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import barracks as U, china_hq as Q; from china_hq import *
M.update(WORN); M.update(ember=('emit',(255,112,30),(255,112,30),.5,0),skin=('cloth',(196,176,136),(160,140,104),.9,0),timber=('stone',(150,116,76),(112,84,54),.85,0),burnt=('metal',(64,48,38),(34,30,28),.9,.2)); kit.MATS[:]=list(M); Q.FINE=.62
G=1.0; PI=math.pi; place=U.place; _at=U._at; GX=-30
def gwall(P,a,b,h,seed,T=4.2):
    """a piece of the Great Wall: rough stone on both faces, a walk on top, battlements outside. a to b with the outside on the right"""
    s=(a,b); A,B=V((*a,0)),V((*b,0)); L=length(s); d=(B-A)/L; o=V((d.y,-d.x,0)); f=lambda p,z:(p.x,p.y,z); I,J=A-o*T,B-o*T
    on(P,s,.05,L-.05,-T+.1,-.1,G,h,'mortar',0); rubble(P,(f(A,G),f(B,G),f(B,h),f(A,h)),seed=seed,h=2.2,L=(2,5)); rubble(P,(f(J,G),f(I,G),f(I,h),f(J,h)),seed=seed+1,h=2.2,L=(2,5)); on(P,s,0,L,-T-.35,.75,h,h+.7,'lime2',.08); on(P,s,0,L,-T+.5,-1.2,h+.6,h+.78,'roof',0); on(P,s,0,L,-T-.2,-T+.4,h+.6,h+1.5,'stone2',.08)
    n=max(1,round(L/4.3)); w=L/n; on(P,s,0,L,-.75,.45,h+.6,h+1.6,'stone2',.06)
    for i in range(n): on(P,s,w*(i+.17),w*(i+.83),-.8,.5,h+1.55,h+3.7,('stone','stone3')[i%2],.1); on(P,s,w*(i+.17)-.15,w*(i+.83)+.15,-.95,.65,h+3.7,h+4.1,'lime2',.05)
def pier(P,x,y,h,seed,w=3.1,roof=False):
    """thick post where the wall takes a step"""
    q,u=rect(x-w,x+w,y-w,y+w),rect(x-w,x+w,y-w,y+w,.4); prism(P,q,G,u,h,'mortar',0); [rubble(P,w_,seed=seed+i,h=2.1,L=(1.8,3.8),e=.5) for i,w_ in enumerate(walls(q,G,u,h))]; band(P,u,-1,.8,h,h+.8,'lime2',.08); prism(P,u,h-.1,u,h+.7,'roof',0)
    if roof: tiled(P,grow(u,1.7),h+1.9,rect(x-.05,x+.05,y-.05,y+.05),h+4.6,soffit='wood',up=.5); bx(P,x-.35,x+.35,y-.35,y+.35,h+4.4,h+5.6,'tile2',.1)
    else: merlons(P,grow(u,.6),h+.7,1.9,1.1,2.4,.9,low=.8)
def rocket(P,c,u,L=6.4,mat='green'):
    """shoulder launcher with its grenade; u: the way it points"""
    c,u=V(c),V(u).normalized(); P.lathe(c-u*L/2,u,[(0,.42),(.5,.24),(L*.72,.24),(L*.72,.30),(L*.78,.50),(L*.88,.52),(L,.04)],14,mat=mat); q=u.cross(V((0,0,1))); q=(q if q.length>.1 else V((1,0,0))).normalized(); v=q.cross(u); [beam(P,c+u*t,c+u*t-v*.9,.13,'dsteel',6) for t in (-.3,.8)]; beam(P,c-u*.9,c+u*.2,.33,'wood',10)
def store(P,w,d):
    """weapon store, open to -y over its whole width; front edge at y=0"""
    h=10.6; e=6.4; r=rect(-w/2,w/2,0,d); bx(P,-w/2,w/2,e,d,0,h,'mortar',0); [bx(P,min(k*w/2,k*(w/2-2)),max(k*w/2,k*(w/2-2)),0,e+.2,0,h,'mortar',0) for k in (1,-1)]; W=walls(r,0,r,h); [rubble(P,W[i],seed=200+i,h=2.1,L=(1.8,4.2),e=.45) for i in (1,2,3)]; [rubble(P,((a,0,0),(b,0,0),(b,0,h),(a,0,h)),seed=210+i,h=2.1,L=(1.6,2.1),e=.45) for i,(a,b) in enumerate(((-w/2,-w/2+2),(w/2-2,w/2)))]
    bx(P,-w/2+2,w/2-2,-.6,e,0,.35,'slab',.05); bx(P,-w/2+2,w/2-2,e-.25,e,.3,h,'lime',0); [bx(P,k*(w/2-2)-.1,k*(w/2-2)+.1,.3,e,.3,h,'lime',0) for k in (1,-1)]; bx(P,-w/2-.3,w/2+.3,-.5,.6,h-.7,h+.3,'wood',.06); n=3; [cyl(P,-w/2+2.3+(w-4.6)*i/n,-.2,.3,.45,h-.9,'red',seg=10) for i in range(n+1)]
    u=(w-4.6)/3; [_at(P,-w/2+2.3+u*(i+.5),e-1.3,0,.35,U.rack,u-1,int(u*.72),6.8,k) for i,k in enumerate(('rifle','mg'))]
    x=w/2-2.3-u/2; bx(P,x-u/2+.5,x+u/2-.5,e-1.8,e-.3,.35,1.0,'wood'); bx(P,x-u/2+.5,x+u/2-.5,e-.9,e-.3,4.6,5.1,'wood'); [rocket(P,(x-u/2+1.3+(u-2.6)*i/4,e-1.5,4.3),(0,.16,1),6.6) for i in range(5)]
    tiled(P,rect(-w/2-1.9,w/2+1.9,-1.2,d+1.3),h+1.3,rect(-w/2+4.4,w/2-4.4,d/2+.9,d/2+1.1),h+5.6,soffit='wood',up=.7); tube(P,[V((-w/2+4,d/2+1,h+5.5)),V((w/2-4,d/2+1,h+5.5))],.6,1.0,'team'); bx(P,-4.2,4.2,-1.05,-.5,h-1.6,h+.5,'board',.05); text('武器库',(0,-1.1,h-.5),1.7,'gold',(PI/2,0,0)); [walllamp(P,k*w*.33,-.5,h-1.2) for k in (1,-1)]
def drum(P,c,ang,r=3.5,L=5.4):
    """the big drum that calls the soldiers, lying on a wooden stand"""
    c=V(c); u=V((math.cos(ang),math.sin(ang),0)); q=V((-u.y,u.x,0)); P.lathe(c-u*L/2,u,[(L*i/10,r*(.84+.16*math.sin(PI*i/10))) for i in range(11)],32,mat='redc'); [(P.lathe(c+u*k*L/2,u*k,[(0,r*.86),(.14,r*.84)],32,mat='skin'),hoop(P,c+u*k*(L/2-.35),u,[(-.22,r*.87),(-.22,r*.95),(.22,r*.95),(.22,r*.87)],32,'gold')) for k in (1,-1)]; [(bar(P,c+u*k*L*.3+q*r*1.02-V((0,0,r+1.2)),c+u*k*L*.3+q*r*.95+V((0,0,.4)),.25,'wood'),bar(P,c+u*k*L*.3-q*r*1.02-V((0,0,r+1.2)),c+u*k*L*.3-q*r*.95+V((0,0,.4)),.25,'wood'),bar(P,c+u*k*L*.3+q*r-V((0,0,r+.2)),c+u*k*L*.3-q*r-V((0,0,r+.2)),.28,'wood')) for k in (1,-1)]
def dummy(P,x,y,ang=0):
    """wooden man of the kung fu school: a post with three arms and a leg"""
    with place(P,x,y,ang,G): cyl(P,0,0,0,.95,7.0,'timber',seg=14); cyl(P,0,0,5.6,1.02,.3,'redc',seg=14); cyl(P,0,0,3.9,1.02,.25,'redc',seg=14); [beam(P,(0,0,z),(x_,-2.9,z+.1),.26,'timber',8) for z,x_ in ((5.3,1.2),(5.0,-1.2),(3.5,0))]; path(P,[(0,0,2.3),(0,-1.9,2.1),(0,-2.3,.5)],.3,'timber')
def heavybags(P,x0,x1,y,n,h=9.2):
    """frame with hanging sand bags"""
    [(bar(P,(x,y-2,G),(x,y,G+h),.3,'red'),bar(P,(x,y+2,G),(x,y,G+h),.3,'red')) for x in (x0,x1)]; beam(P,(x0-.8,y,G+h),(x1+.8,y,G+h),.34,'red',10)
    for i in range(n): x=x0+(x1-x0)*(i+.5)/n; beam(P,(x,y,G+h),(x,y,G+h-1.6),.08,'dsteel',5); P.lathe((x,y,G+h-6.4),(0,0,1),[(0,.5),(.15,.85),(4.5,.85),(4.85,.3)],16,mat='tan' if i%2 else 'redc'); cyl(P,x,y,G+h-4.4,.89,.3,'dsteel',seg=16)
def hulk(P):
    """burnt-out tank as a target for the launchers, long in x, front to +x"""
    for k in (1,-1): P.side([(-5.6,1.0),(-4.9,.25),(4.6,.25),(5.9,1.3),(5.9,1.9),(-5.6,2.1)],k*2.5-.75,k*2.5+.75,mat='burnt',bevel=.1); [P.lathe((-4.3+1.75*i,k*2.5-.85*1,1.0),(0,1,0),[(0,.82),(1.7,.82)],16,mat='dsteel') for i in range(6)]
    P.side([(-5.7,2.0),(5.2,2.0),(6.2,2.5),(4.1,3.3),(-5.7,3.3)],-3.2,3.2,mat='rust',bevel=.12); prism(P,[(-3.2,-1.6),(-1.6,-2.3),(1.6,-2.0),(2.9,-.8),(2.9,.8),(1.6,2.0),(-1.6,2.3),(-3.2,1.6)],3.2,[(-2.8,-1.2),(-1.4,-1.7),(1.1,-1.5),(2.2,-.6),(2.2,.6),(1.1,1.5),(-1.4,1.7),(-2.8,1.2)],5.2,'burnt',.12); beam(P,(2.4,0,4.2),(8.6,.5,3.5),.27,'rust',10); hoop(P,(-.8,.3,5.2),(0,0,1),[(0,.8),(.25,.8),(.25,.5),(0,.5)],16,'dsteel'); bx(P,-5.6,-3.4,-1.6,1.4,3.3,3.9,'dsteel',.1)
    P.lathe((.2,-3.22,2.66),(0,-1,0),[(0,.62),(.06,.62)],20,mat='mark'); P.lathe((-.6,-1.95,4.2),(0,-1,.3),[(0,.85),(.12,.85)],22,mat='mark'); P.lathe((-.6,-2.07,4.23),(0,-1,.3),[(0,.42),(.1,.42)],16,mat='red')
def firebowl(P,x,y):
    """the fire bowl of the original in the middle of the yard"""
    for r,h,m in ((6.4,.5,'lime2'),(5.5,1.0,'stone2')): prism(P,octa(x,y,r),G,octa(x,y,r),G+h,m,.12)
    band(P,octa(x,y,3.9),-1.0,0,G+.9,G+3.3,'conc2',.15); band(P,octa(x,y,3.9),-1.25,.3,G+3.3,G+3.9,'armour',.08); prism(P,octa(x,y,3.0),G+.9,octa(x,y,3.0),G+2.9,'burnt',0); rnd=random.Random(7)
    for i in range(46): t,r=rnd.uniform(0,2*PI),2.5*rnd.random()**.6; box_(P,x+r*math.cos(t),y+r*math.sin(t),G+2.8+(2.5-r)*.34,rnd.uniform(.5,1.1),rnd.uniform(.4,.8),rnd.uniform(.3,.6),'burnt' if i%3 else 'ember',rnd.uniform(0,3)) if i%3 else P.lathe((x+r*math.cos(t),y+r*math.sin(t),G+2.8+(2.5-r)*.34),(0,0,1),[(0,.45),(.35,.3),(.5,.05)],7,mat='ember')
def horns(P,x,y,z,h):
    """loudspeaker tower: four big horns on a steel mast"""
    bx(P,x-1.8,x+1.8,y-1.8,y+1.8,z,z+1.2,'conc',.12); lattice(P,x,y,z+1,h-1,1.15,.75,5,'rust',.16); bx(P,x-1.5,x+1.5,y-1.5,y+1.5,z+h,z+h+.4,'armour',.05); bx(P,x-.9,x+.9,y-.9,y+.9,z+h+.4,z+h+3.4,'armour',.08); bx(P,x-1.6,x+1.6,y-1.6,y+1.6,z+h+3.4,z+h+3.8,'team',.05)
    for i in range(4): t=PI/4+PI/2*i; a=V((math.cos(t),math.sin(t),-.16)); c=V((x,y,z+h+1.9))+a*.7; P.lathe(c,a,[(0,.5),(.9,.6),(1.9,1.0),(2.9,1.9),(3.0,2.05),(3.0,1.85),(1.9,.85),(1.2,.3),(1.2,.02)],20,mat='white'); P.lathe(c-a*.3,a,[(0,.75),(.9,.75)],14,mat='dsteel')
def washing(P,a,b,z,seed=2):
    """line with washing"""
    rnd=random.Random(seed); a,b=V(a),V(b); L=(b-a).length; d=(b-a)/L; [beam(P,(p.x,p.y,G),(p.x,p.y,G+z+.3),.18,'rust',8) for p in (a,b)]; beam(P,a+V((0,0,G+z)),b+V((0,0,G+z)),.05,'rope',4); t=.8
    while t<L-1.6: w=rnd.uniform(1.1,1.7); h=rnd.uniform(1.7,2.5); p=a+d*t+V((0,0,G+z)); q=V((-d.y,d.x,0)); P.add([p+d*w*i/3+q*(.16*math.sin(i*2.2+t))*j/2-V((0,0,h*j/2)) for j in range(3) for i in range(4)],[[j*4+i,j*4+i+1,j*4+i+5,j*4+i+4] for j in range(2) for i in range(3)],mat=rnd.choice(('green','tan','mark','green')),smooth=True,bevel=0); t+=w+rnd.uniform(.3,.7)
def camp():
    P=U.Camp(); rnd=random.Random(6); apron(P,[(-56,56,-46,46)],step=9)
    # the wall, lowest at the front right
    for i,(a,b,h) in enumerate((((-16,-46),(18,-46),5.8),((18,-46),(47,-46),5),((56,-36),(56,-8),5.4),((56,-8),(56,18),7.6),((56,18),(56,36),9.4),((46,46),(20,46),9.4),((20,46),(-10,46),11.2),((-10,46),(-50,46),13),((-56,40),(-56,14),13),((-56,14),(-56,-14),11),((-56,-14),(-56,-46),9))): gwall(P,a,b,h,300+10*i)
    gwall(P,(-56,-46),(-45,-46),9,420)
    for i,(x,y,h) in enumerate(((18,-44,7.2),(54,-8,9.2),(54,18,11),(20,44,13),(-10,44,14.6),(-54,14,14.6),(-54,-14,12.6))): pier(P,x,y,h,500+10*i,2.7)
    pier(P,-52.4,42.4,17,600,3.6,True); pier(P,-52.6,-42.6,12.4,610,3.4,True)
    # low bastion with a machine gun at the front right corner, guard tower at the back right
    q,u=rect(45.4,56.6,-46.6,-35.4),rect(45.4,56.6,-46.6,-35.4,1.0); prism(P,q,G,u,9.4,'mortar',0); [rubble(P,w_,seed=620+i,h=2.2,L=(2,4.6)) for i,w_ in enumerate(walls(q,G,u,9.4))]; band(P,u,-1,.9,9.3,10.2,'lime2',.08); prism(P,u,9,u,10,'roof',0); merlons(P,grow(u,.6),10.1,2.4,1.3,2.9,1.0,low=1.0); cyl(P,51,-41,10,.5,2.4,'dsteel',seg=12); U.gun(P,(51,-41.6,12.9),(.5,-1,0),(0,0,1),6.5,'mg',t=.5); bags(P,[(48.6,-42.6,9.7),(51.6,-44,9.7)],2); U._at(P,49,-38.4,.4,10,U.ammo,1,2)
    watch(P,50,40,21,(-.4,-1),640,5.4)
    # gate at the left of the front
    for k in (1,-1):
        X=GX+k*11.2; a_,b_=rect(X-4.6,X+4.6,-47.6,-39),rect(X-4.6,X+4.6,-47.6,-39,1.0); prism(P,a_,G,b_,15,'mortar',0); [rubble(P,w_,seed=660+i+5*k,h=2.2,L=(2,4.4)) for i,w_ in enumerate(walls(a_,G,b_,15))]; band(P,a_,0,.9,G,G+1.6,'lime2',.12); band(P,b_,-1,.9,14.8,15.7,'lime2',.08); cloth(P,(a_[0],a_[1]),4.6,4.6,13.6,3.9,1.1); walllamp(P,X,-47.4,14.3)
    bx(P,GX-7.2,GX+7.2,-46,-40.2,13,14.2,'wood',.08); bx(P,GX-7.2,GX+7.2,-46.2,-45.2,14,18.4,'lime',.08); bx(P,GX-7.2,GX+7.2,-41,-40,14,18.4,'lime',.08); bx(P,GX-6.4,GX+6.4,-46.8,-46.1,14.4,17.8,'board',.06); [bx(P,GX-6.6,GX+6.6,-46.95,-46.1,z,z+.25,'gold',0) for z in (14.2,17.7)]; text('步兵训练营',(GX,-46.85,16.1),2.2,'gold',(PI/2,0,0)); r=rect(GX-14.2,GX+14.2,-46.2,-40.2); storey(P,r,15.6,19.6,3.2,1.3,.8,1.0); brackets(P,r,19.9,1.5,gap=2.6,h=1.0,mat='wood'); tiled(P,grow(r,2.3),20.5,rect(GX-9.6,GX+9.6,-43.25,-43.15),24.8,soffit='wood',up=1.0); tube(P,[V((GX-10,-43.2,24.7)),V((GX+10,-43.2,24.7))],.7,1.2,'team'); [P.loft([[(GX+k*10-.5,-43.7,z),(GX+k*10+.5,-43.7,z),(GX+k*10+.5,-42.7,z),(GX+k*10-.5,-42.7,z)] for z in (24.6,26.8)],mat='tile2',bevel=.15) for k in (1,-1)]
    for k in (1,-1):                                          # the two leaves of the gate stand open
        with place(P,GX+k*6.5,-40.4,PI/2*k,G): bx(P,min(0,k*6),max(0,k*6),-.35,.35,.3,11.6,'green',.08); [bx(P,min(0,k*6)+.3,max(0,k*6)-.3,-.55,.55,z,z+.8,'green',.06) for z in (.9,5.4,10.2)]
    [walllamp(P,GX+k*4,-46.8,13.1) for k in (1,-1)]; [camera(P,GX+k*6.4,-47.2,12.2,(-k*.5,-1)) for k in (1,-1)]; [bx(P,GX+k*6.1-.2,GX+k*6.1+.2,-36,6,G,G+.09,'marky',0) for k in (1,-1)]; ringmark(P,(GX,-21,G+.05),5.2,.5); star(P,(GX,-21,G+.05),(0,0,1),(0,1,0),4.1)
    # drum tower: the eight-sided house of the original, grown up; the soldiers come out of its door
    cx,cy=GX,26; O=lambda ap:octa(cx,cy,ap); lo,hi=O(15.6),O(14.6); prism(P,lo,G,hi,11.6,'mortar',0); W=walls(lo,G,hi,11.6); [rubble(P,w_,seed=680+k,h=2.2,L=(2,5)) for k,w_ in enumerate(W)]; band(P,lo,0,1.2,G,G+1.6,'lime2',.15); [embrasure(P,w_,size(w_)[0]*.5,6,2.8,1.9) for k,w_ in enumerate(W) if k]
    f=cy-15.6; bx(P,cx-5.2,cx+5.2,f-1.5,f+3,G,11.2,'lime',.15); bx(P,cx-3.5,cx+3.5,f-1.7,f,G,9.6,'dsteel',.05); gate(P,cx-3.2,cx+3.2,f-1.5,G+.1,9.3,'green'); bx(P,cx-5.5,cx+5.5,f-1.9,f+2,11,11.9,'lime2',.08); [cyl(P,cx+k*5.4,f-8,G,.42,10.0,'red',seg=10) for k in (1,-1)]; [cyl(P,cx+k*5.4,f-8,G,.75,.7,'lime2',seg=10) for k in (1,-1)]
    nx,ny=10,8; g=[(cx-5.9+11.8*i/nx,f-8.6+7*j/ny,G+10.1+1.1*j/ny-.55*math.sin(PI*i/nx)*math.sin(PI*j/ny)) for j in range(ny+1) for i in range(nx+1)]; P.add(g,[[j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i] for j in range(ny) for i in range(nx)],mat='team',smooth=True,bevel=0); star(P,(cx,f-5.1,G+10.35),(0,-.15,1),(0,1,.15),2.3,'gold',.1); beam(P,(cx-5.9,f-8.6,G+10.1),(cx+5.9,f-8.6,G+10.1),.2,'red',8)
    band(P,hi,-1,1,11.5,12.4,'lime2',.08); storey(P,O(12.9),12.4,20.8,3.9,2.8,1.6); gallery(P,O(14.9),12.4,20.8,3); xrail(P,O(15.1),12.4,2.6); brackets(P,O(13.3),21,3.6,gap=2.9,h=1.3,mat='wood'); tiled(P,O(18.2),21.9,O(10.9),26.8,soffit='wood',up=1.1); band(P,O(17.6),-.3,.3,20.5,21.5,'team',.05)
    D=O(11.2); prism(P,D,25,D,28,'lime2',.08); prism(P,O(10.7),27.9,O(10.7),28.2,'wood',0); xrail(P,O(10.8),28.1,2.5); [cyl(P,*p,28,.45,13,'red',seg=12) for p in O(9.6)]; band(P,O(9.6),-.35,.35,39.6,40.8,'team',.06); brackets(P,O(9.6),41.4,1.9,gap=3,h=1.0,mat='wood'); drum(P,(cx+1.2,cy-1.6,33.6),-PI*.27,4.3,5.2); tiled(P,O(12.2),42,O(1.5),48.2,soffit='wood',up=1.2); cyl(P,cx,cy,48,1.5,.9,'lime2',seg=20); cyl(P,cx,cy,48.8,.9,1.3,'gold',.25,seg=20); beam(P,(cx,cy,49),(cx,cy,58.4),.22,'dsteel',8); [cloth(P,((cx-4.4 if k<0 else cx+.4,cy),(cx-.4 if k<0 else cx+4.4,cy)),2,52,57.8,3.4,0) for k in (1,-1)]
    # dormitory: two storeys with a balcony, on a terrace that is also the stand for the officers
    x0,x1,y0,y1=-12.5,20.5,26,41; m=(x0+x1)/2; T=G+2.6; bx(P,x0-1.5,x1+1.5,16.6,y1+.6,G,T-.4,'mortar',0); tq=rect(x0-1.5,x1+1.5,16.6,y1+.6); tw=walls(tq,G,tq,T-.4); [rubble(P,tw[i],seed=700+i,h=1.1,L=(1.6,3.6),e=.35) for i in (0,1,3)]; bx(P,x0-2,x1+2,16.1,y1+.8,T-.5,T,'slab',.1); [bx(P,m-5,m+5,13.1+.9*i,17,G,G+.62*(i+1),'lime2',.05) for i in range(4)]; [xrail(P,[(a,16.8),(b,16.8)],T,2.3,closed=False) for a,b in ((x0-1.6,m-5.4),(m+5.4,x1+1.6))]
    r=rect(x0,x1,y0,y1); storey(P,r,T,12.6,4.1,2.9,1.5); band(P,r,-1,3.0,12.5,13.3,'lime2',.08); gallery(P,grow(r,2.5),13.3,21.8,7); xrail(P,grow(r,2.7),13.3,2.6); storey(P,r,13.2,22,4.1,2.9,1.7); brackets(P,r,22.2,3.0,gap=3.2,h=1.3,mat='wood'); [cyl(P,x0-2.4+(x1-x0+4.8)*i/7,y0-2.4,T,.5,12.6-T,'red',seg=10) for i in range(8) if i not in (3,4)]
    bx(P,m-3.6,m+3.6,y0-.9,y0+.5,T,11.4,'lime',.1); gate(P,m-2.6,m+2.6,y0-.9,T+.1,T+7.4,'green'); bx(P,m-4.6,m+4.6,y0-3.4,y0-2.7,10.4,12.6,'board',.06); text('第一宿舍',(m,y0-3.45,11.5),1.7,'gold',(PI/2,0,0)); emblem(P,(m,y0-3.1,17.9),(0,-1,.1),2.7); tiled(P,grow(r,4.3),23,rect(x0+5.5,x1-5.5,33.45,33.55),31.6,soffit='wood',up=1.1); tube(P,[V((x0+4.8,33.5,31.5)),V((x1-4.8,33.5,31.5))],.8,1.5,'team'); [bx(P,X-.6,X+.6,32.9,34.1,31.3,34.4,'tile2',.2) for X in (x0+4.6,x1-4.6)]; [dormer(P,(X,25.4),(0,-1),25.6,4.4,6,3.0) for X in (m-10.5,m,m+10.5)]; [cowl(P,X,37.4,27) for X in (m-8,m+8)]
    for i,(a,b) in enumerate(((x0-1,m-5),(m+5,x1+1))):           # blankets over the railing
        t=a
        while t<b-2: w=rnd.uniform(1.6,2.4); bx(P,t,t+w,y0-3.05,y0-2.45,14.0+rnd.uniform(-.3,.3),16.15,rnd.choice(('green','green','tan','redc')),.05); t+=w+rnd.uniform(.8,2.6)
    beam(P,(m-2,17.9,T),(m-2,17.9,T+4.2),.12,'dsteel',6); bx(P,m-1,m+2.4,17.4,18.8,T,T+3.5,'redc',.08); star(P,(m+.7,17.38,T+2),(0,-1,0),(0,0,1),.9,'gold',.05); [speakers(P,X,13,G,16) for X in (x0-3.5,x1+1.2)]; flagpole(P,13.5,11.5,G,33)
    # yard
    U.frame(P,-20.5,21,-20.5,11,.35,'mark'); firebowl(P,m,1.6); [U.formation(P,m+k*13,0,3,6,4.2) for k in (1,-1)]; U.formation(P,m,-13.5,9,3,4.2)
    # weapon store beside the way to the gate
    with place(P,-41.6,-13,PI/2,G): store(P,28,10.2)
    for y,l in ((-21.5,'pistol'),(-13,'mg'),(-4.5,'rifle')): _at(P,-38.9,y,PI/2,G,U.table,7.4,3.6,3.2,l,'green')
    _at(P,-49,-33.4,0,G,U.ammo,2,3); washing(P,(-50.4,6,0),(-50.4,19,0),7); washing(P,(-47.6,6,0),(-47.6,14,0),7,5); [barrel(P,x,y,G,c_) for x,y,c_ in ((-50,-37,'rust'),(-46.8,-36.6,'green'),(-39,-36.6,'green'))]; horns(P,22.2,8.6,G,17)
    # ranges: three lanes for rifles, one for rocket launchers with a burnt-out tank as the target
    U.firing(P,25,40.6,-18,40.4,G,3,shed=False,bermh=9.5,dist=(.38,.64,.90)); U.berm(P,41.2,51.8,30.4,40.4,G,9.5); bx(P,41.2,51.6,-8,40,G-.4,G+.12,'pit',0); [bx(P,x-.25,x+.25,-8,29,G,G+.9,'woodd',0) for x in (41,51.7)]
    with place(P,46.3,19,.30,G): hulk(P)
    ringmark(P,(46.3,19,G+.12),7.6,.45,'mark',.06); bags(P,[(42,-14,G),(42,-9.6,G),(50.6,-9.6,G),(50.6,-14,G)],3,2.6); [(beam(P,(X,-10.6,G+4.2),(X+q,-10.9+w,G),.13,'dsteel',6)) for X in (44.3,48.3) for q,w in ((1,-1),(-1,-1),(0,1.4))]; [rocket(P,(X,-10.4,G+4.7),(.05*k,1,.05),8) for X,k in ((44.3,1),(48.3,-1))]; box_(P,46.2,-17,G,7,2.6,1.9,'green'); [rocket(P,(46.2,-17.9+.9*i,G+2.2),(1,0,0),5.6,'green' if i%2 else 'rust') for i in range(3)]; text('火箭筒',(46.3,-5.4,G+.16),2.5,'mark')
    rnd2=random.Random(12); [P.lathe((46.3+rnd2.uniform(-4,4),rnd2.uniform(4,28),G+.1),(0,0,1),[(0,rnd2.uniform(.9,1.6)),(.05,.3)],12,mat='burnt') for _ in range(7)]
    # kung fu school and obstacles, low, in front
    U.pit(P,-11,15,-40.4,-23.6,G); _at(P,-2.6,-27,PI/2,G,U.monkey,15,4,8.2,'red'); _at(P,-3.2,-36,PI/2,G,U.crawl,6.4,13,2.4); _at(P,10.4,-33.4,.25,G,U.net,8.4,9.6,6)
    U.pit(P,21,44,-40.4,-23.6,G)
    for j in range(4):                                       # plum flower poles: one walks and fights on top of them
        for i in range(5): x,y=23+3.1*i+(j%2)*1.5,-37.6+3.6*j; h=2.0+.6*(i+j)+rnd.uniform(-.25,.25); cyl(P,x,y,G,.72,h,'timber',seg=12); cyl(P,x,y,G+h,.8,.16,'mark',seg=12)
    for x,y,t in ((41.4,-38,.5),(41.4,-32.2,.5),(41.4,-26.4,.5)): dummy(P,x,y,t)
    heavybags(P,25,39,-21.2,5,8.4)
    return P
CAMS=dict(hero=((0,-1,11),(104,-176,128),50),play=((0,0,11),(146,-146,186),55),game=((0,0,11),(0,-186,172),52),back=((0,0,12),(-118,168,126),50))
if __name__=='__main__':
    import time; out,q,*views=sys.argv[sys.argv.index('--')+1:]; t=time.time(); bpy.ops.wm.read_factory_settings(use_empty=True); final=q=='final'; S=studio(*((1400,880) if final else (900,565)),16 if final else 6); mats=look(); P=camp(); finish(P,mats); ground(mats,lambda x,y:-58<x<58 and -49<y<48); worn({n:m for n,m in mats.items() if n!='ember'},S)
    print('BUILT',len(P.hi.faces),max(v.co.z for v in P.hi.verts),f'{time.time()-t:.0f}s',flush=True); cams=CAMS
    if os.environ.get('CAM'): e=[float(x) for x in os.environ['CAM'].split(',')]; cams=dict(zoom=(e[:3],e[3:6],e[6]))
    for v in views or cams: shoot(S,*cams[v],os.path.join(out,f'{v}{"" if final else "_d"}.jpg')); print('SHOT',v,f'{time.time()-t:.0f}s',flush=True)
