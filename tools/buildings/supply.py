"""The American supply center, design G that the user chose from simple drawings (supideas.py, us_g): a walled treasury fort in the style of the approved command center.
Three sides closed, a gate on the open one (-y), round vault door, gold in the yard, landing pad on the ground. Drawn 1.2 times the original (87 x 99 units); in the game it stays 1x,
and the middle of the pad is where the game's helicopter lands (20.2,-16.4).
blender -b --factory-startup --python supply.py -- <g> <out folder> <draft|final> [view...]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import airfield as AF, powerplant as PP; from airfield import *
M.update(gold=('metal',(255,206,74),(240,182,52),.30,.55),vaultm=('metal',(176,178,178),(150,152,152),.34,.7),floor=('new',(160,154,140),(147,140,126),.9,0),armor=('metal',(62,76,84),(50,62,70),.5,.3)); kit.MATS[:]=list(M)
U=1.2; X0,X1,Y0,Y1=-52,54,-58,52; PX,PY=20.2*U,-16.4*U; VX,VY,VZ=4,11.5,16.5
def ingots(P,x,y,nx=4,ny=2,n=3,ang=0,z=G):
    """pallet of gold bars"""
    with place(P,x,y,ang,z):
        w,d=nx*2.3,ny*4.6; [bx(P,-w/2-.4,w/2+.4,a,a+1,.35,.7,'wood',.03) for a in (-d/2-.2,-d/4-.5,-.5,d/4-.5,d/2-.8)]; [bx(P,a,a+.7,-d/2-.2,d/2+.2,0,.35,'woodd',0) for a in (-w/2,-.35,w/2-.7)]
        for k in range(n):
            e=k*.45
            for i in range(nx-(k==n-1 and n>2)):
                for j in range(ny): a,b=-w/2+e*.6+i*2.3*(1-e*.10)+.12,-d/2+j*4.6+.15+e*.3; c,f=a+1.95,b+4.1-e*.3; zz=.7+k*1.25; prism(P,[(a,b),(c,b),(c,f),(a,f)],zz,[(a+.3,b+.35),(c-.3,b+.35),(c-.3,f-.35),(a+.3,f-.35)],zz+1.18,'gold',.08)
def vault_(P,x,y,z,r):
    """round vault door in a steel frame, wheel with spokes, bolts all around"""
    hoop(P,(x,y,z),(0,-1,0),[(-4,r+2.6),(.5,r+2.6),(1.2,r+1.9),(1.2,r+.3),(-4,r+.3)],64,'dsteel'); hoop(P,(x,y,z),(0,-1,0),[(1.1,r+1.5),(1.5,r+1.5),(1.5,r+.9),(1.1,r+.9)],64,'gold'); P.lathe((x,y,z),(0,-1,0),[(-1,r),(1.6,r),(2.3,r-.7),(2.3,r*.74),(1.7,r*.70),(1.7,r*.36),(2.7,r*.33),(2.7,.01)],64,mat='vaultm')
    at=lambda t,q,e:(x+q*math.cos(t),y-e,z+q*math.sin(t))
    for k in range(16): t=2*PI*(k+.5)/16; P.lathe(at(t,r*.86,2.2),(0,-1,0),[(0,.72),(.5,.72),(.7,.5),(.7,.01)],12,mat='dsteel')
    for k in range(8): t=2*PI*k/8; beam(P,at(t,r*.34,2.1),at(t,r*.76,2.1),.5,'dsteel',10); P.lathe(at(t,r*.53,2.0),(0,-1,0),[(0,.95),(.75,.95)],12,mat='vaultm')
    hoop(P,(x,y-4.3,z),(0,-1,0),[(-.35,r*.46),(.35,r*.46),(.35,r*.46-.7),(-.35,r*.46-.7)],40,'gold'); [beam(P,(x,y-4.2,z),at(t,r*.44,4.2),.34,'gold',10) for t in (PI/2+2*PI*k/5 for k in range(5))]; P.lathe((x,y-2.6,z),(0,-1,0),[(0,1.5),(1.6,1.2),(2.2,.8),(2.3,.01)],24,mat='gold')
    for q in (-.52,.52): bx(P,x-r-3.4,x-r+1.6,y-2.0,y+.5,z+q*r-1.4,z+q*r+1.4,'dsteel',.3); cyl(P,x-r-2.2,y-1.6,z+q*r-2.1,.9,4.2,'vaultm',seg=16)
def disc_(P,x,y,z,r):
    """the sign on the roof: dark round plate, gold ring, gold $ that reads from the game's camera"""
    cyl(P,x,y,z-.2,r,.7,'conc',seg=56); cyl(P,x,y,z+.45,r-.5,.15,'dsteel',seg=56); ringmark(P,(x,y,z+.6),r-.8,1.0,'gold',.12); text('$',(x,y,z+.72),r*1.75,'gold',(0,0,PI/4))
def battl(P,a,b,h=7.5,t=2.6):
    """low wall of cast blocks with teeth and a blue band, from a to b"""
    a,b=V((*a,0)),V((*b,0)); L=(b-a).length
    with place(P,a.x,a.y,math.atan2((b-a).y,(b-a).x)):
        n=max(1,round(L/9)); P.loft([[(x,-t/2-.5,G-.2),(x,t/2+.5,G-.2),(x,t/2,h),(x,-t/2,h)] for x in (0,L)],mat='conc2',bevel=.15)
        for i in range(n): u,v=L*i/n+.15,L*(i+1)/n-.15; [P.loft([[(x,k*(t/2+.62),G),(x,k*(t/2+.95),G),(x,k*(t/2+.4),h-2.0),(x,k*(t/2+.05),h-2.0)][::k] for x in (u,v)],mat='conc',bevel=.1) for k in (1,-1)]; bx(P,(u+v)/2-2.1,(u+v)/2+2.1,-t/2-.25,t/2+.25,h+.5,h+2.5,'conc',.25)
        bx(P,0,L,-t/2-.5,t/2+.5,h-1.9,h-.8,'team',.06); bx(P,0,L,-t/2-.45,t/2+.45,h-.1,h+.6,'conc',.15)
def gpost(P,x,y,k):
    """gate post with warning stripes and a lamp"""
    block(P,x-2.6,x+2.6,y-3,y+3,G,13,.5,1,1,2); bx(P,x-3,x+3,y-3.4,y+3.4,12.6,14.2,'conc2',.25); bx(P,x-2.9,x+2.9,y-3.2,y+3.2,10.4,11.6,'team',.06); stripes(P,x-2.1,x+2.1,y-3.75,2,6); cyl(P,x,y,14.2,.6,.5,'dsteel',seg=12); cyl(P,x,y,14.7,.8,1.0,'lamp',.5,12); flood(P,x+k*1.5,y+1.5,14,3,(k,1),1)
def watch(P,x,y,s,h):
    """guard house: sloping shaft, slanted glass all around, thick visor"""
    w=block(P,x-s,x+s,y-s,y+s,G,h,s*.18,2,2,2); [slit(P,q,.32,.68,.56,.74) for q in w[:2]]; bx(P,x-s*.95,x+s*.95,y-s*.95,y+s*.95,h-.3,h+1.3,'conc',.2); bx(P,x-s,x+s,y-s,y+s,h-.2,h+.7,'team',.06); a,b=rect(x-s*.78,x+s*.78,y-s*.78,y+s*.78),rect(x-s*1.02,x+s*1.02,y-s*1.02,y+s*1.02); prism(P,a,h+1.3,b,h+6.2,'cabin',0)
    for k in range(4): [bar(P,(*(a[k][j]+(a[(k+1)%4][j]-a[k][j])*u for j in (0,1)),h+1.3),(*(b[k][j]+(b[(k+1)%4][j]-b[k][j])*u for j in (0,1)),h+6.2),.42,'steel') for u in (0,.5)]
    bx(P,x-s*1.32,x+s*1.32,y-s*1.32,y+s*1.32,h+6.2,h+8,'conc',.3); bx(P,x-s*1.34,x+s*1.34,y-s*1.34,y+s*1.34,h+6.6,h+7.2,'dsteel',.05); whip(P,x+s*.7,y+s*.7,h+8,15); beacon(P,x-s*.7,y-s*.7,h+8); flood(P,x,y-s*.9,h+8,2.6,(.4,-1),2)
def cashtruck(P,x,y,ang=0):
    """armoured money truck, nose to -y"""
    with place(P,x,y,ang):
        bx(P,-3.3,3.3,-8.2,8.4,2.0,3.0,'dsteel',.15); prism(P,rect(-3.4,3.4,-8.2,-3.2),3.0,rect(-3.2,3.2,-7.2,-3.2),8.0,'armor',.3); P.add([(-2.8,-8.02,5.4),(2.8,-8.02,5.4),(2.6,-7.45,7.6),(-2.6,-7.45,7.6)],[[0,1,2,3]],mat='glass',bevel=0); [bx(P,*sorted((k*3.32,k*3.48)),-6.9,-4.3,5.3,7.3,'glass',0) for k in (1,-1)]; prism(P,rect(-3.7,3.7,-3.0,8.4),3.0,rect(-3.4,3.4,-2.8,8.1),9.8,'armor',.35); [bx(P,-3.75,3.75,a,a+.35,3.0,9.5,'dsteel',.05) for a in (-2.9,2.6,8.0)]; bx(P,-3.85,3.85,-2.7,8.0,5.0,5.9,'gold',.04)
        [P.lathe((k*2.5,a,1.55),(k,0,0),[(0,1.6),(1.1,1.6),(1.25,1.1),(1.25,.01)],20,mat='black') for k in (1,-1) for a in (-5.6,3.6,6.9)]; [cyl(P,k*2.2,-6.2,8.0,.3,.4,'redl',seg=8) for k in (1,-1)]; bx(P,-1.4,1.4,1.0,4.0,9.7,10.3,'dsteel',.1)
        [text('$',(k*3.9,2.6,7.5),3.0,'gold',(PI/2,0,k*PI/2)) for k in (1,-1)]
def g():
    P=Camp(); P.g='slab'; setarea(P,X0,X1,Y0,Y1); bx(P,X0-.8,X1+.8,Y0-.8,Y1+.8,-1,G-.35,'conc2',.3)
    # the wings behind, left and right of the treasury
    P.g='rear'; W=block(P,-51,53,23,51,G,23,4,9,3,2); [slit(P,W[0],u,u+.075,.54,.73) for u in (.245,.80,.895)]; [slit(P,W[1],u,u+.20,.52,.72) for u in (.16,.58)]; [slit(P,W[2],u,u+.075,.54,.73) for u in (.08,.2,.40,.54,.72,.86)]; bx(P,-47.9,49.9,26.1,47.9,21.3,22.5,'team',.1); Z=top_(P,-45,47,29,45,23); ac(P,41,37,Z,7,7,4.6,'tan',2); ac(P,-28,38,Z,6,6,4.4,'white'); dish(P,(44,30.5,Z+5.5),3.6,(.5,-.65,.55)); cyl(P,44,31,Z,.7,4.4,'steel',seg=14); radome(P,(-41,39,Z+4.0),5.4); cyl(P,-41,39,Z,4.2,2.4,'conc',seg=32)
    # the treasury: two steps, portal with the vault door
    P.g='hall'; T=block(P,-19,27,16,51.5,G,36,5,4,3,3); [slit(P,T[1],u,u+.17,.74,.86) for u in (.10,.42,.72)]; bx(P,-15.4,23.4,19.6,47.9,33.4,34.8,'team',.12); Z=top_(P,-12.5,20.5,22.5,45,36); rail(P,[(-13,22,Z+1.8),(21,22,Z+1.8)],2.4); disc_(P,VX+1,33,Z,9.6); ac(P,-8.5,42,Z,6,4,3.6,'white'); [whip(P,x,43.5,Z,h) for x,h in ((17,22),(19,14))]; [flood(P,x,23.6,Z,3.4,(k,-1),2) for x,k in ((-10.5,-.3),(18.5,.3))]
    P.g='portal'; h=33.5; bx(P,VX-14.6,VX+14.6,VY,20,G,h-2,'conc2',.2); bx(P,VX-13,VX+13,VY-.5,VY+.2,G,h-5,'steel',.2); [bx(P,VX+k*12.7-.5,VX+k*12.7+.5,VY-.9,VY,G+6*j+1,G+6*j+5.6,'dsteel',.08) for k in (1,-1) for j in range(5)]
    for k in (1,-1): x=VX+k*16.6; P.loft([[(x-3.0,VY-5.4,G),(x+3.0,VY-5.4,G),(x+3.0,22,G),(x-3.0,22,G)],[(x-2.5,VY-3.2,h),(x+2.5,VY-3.2,h),(x+2.5,24,h),(x-2.5,24,h)]],mat='conc',bevel=.35); [bx(P,x-1.1,x+1.1,VY-5.1+z*.066,VY-3.9+z*.066,z,z+5.2,'dsteel',.12) for z in (8,15,22)]; [bx(P,x-.75,x+.75,VY-5.3+z*.066,VY-4.5+z*.066,z+.5,z+4.7,'lamp',.05) for z in (8,15,22)]; stripes(P,x-2.5,x+2.5,VY-5.55,1.8,5.4); light(x-k*4,VY-9,12,900,WARM,1.4)
    P.front([(VY-5.0,h-4.2),(VY-5.6,h-1.6),(VY-5.6,h+4.4),(20,h+4.4),(20,h-4.2)],VX-20,VX+20,mat='conc',bevel=.35); bx(P,VX-20.2,VX+20.2,VY-6.0,VY-5.3,h-1.5,h-.5,'team',.08); bx(P,VX-15,VX+15,VY-6.0,VY-5.3,h+.1,h+3.9,'dsteel',.1); bx(P,VX-20.3,VX+20.3,VY-5.9,20,h+4.4,h+4.9,'steel',.08); stripes(P,VX-13.6,VX+13.6,VY-5.02,h-4.1,h-3.0); text('U.S. TREASURY',(VX,VY-6.05,h+2.0),3.1,'gold',(PI/2,0,0)); [bx(P,VX+k*6.5-4.6,VX+k*6.5+4.6,VY-1.5,VY+5.5,h+4.8,h+5.6,'steel',.12) for k in (-1,1)]; [louver(P,VX+k*6.5-3.8,VX+k*6.5+3.8,VY-1.5,h+4.9,h+5.5) for k in (-1,1)]; [bx(P,VX+k*6.5-4+1.15*i,VX+k*6.5-3.3+1.15*i,VY-.9,VY+4.9,h+5.5,h+5.9,'dsteel',.05) for k in (-1,1) for i in range(7)]; rail(P,[(VX-19.5,VY-4.8,h+4.9),(VX+19.5,VY-4.8,h+4.9)],2.2); P.g='vault'; vault_(P,VX,VY-.5,VZ-1.2,10.6); light(VX,VY-14,15,3200,WARM,2.2)
    bx(P,VX-12,VX+12,VY-7,VY-1,G-.1,G+.25,'steel',.05); stripes(P,VX-12,VX+12,VY-7.05,G,G+.3)
    # the long store on the left, roller doors to the yard
    P.g='store'; S=block(P,-51,-27,-43,25,G,18.5,3,2,6,2); [slit(P,S[3],u,u+.10,.52,.70) for u in (.12,.34,.56,.78)]; [slit(P,S[0],u,u+.22,.52,.70) for u in (.20,.58)]; bx(P,-48.6,-29.4,-40.6,22,16.6,17.7,'team',.1); Z=top_(P,-46.3,-31.7,-38.3,22,18.5); text('SUPPLY',(-39,-6,Z+.12),9.6,'paint',(0,0,PI/2)); [ac(P,-39,y,Z,6,6,4.2,m) for y,m in ((-33,'tan'),(16,'white'))]
    with place(P,-27.2,-43,PI/2):
        for i in range(3): a=9+i*17.5; bx(P,a-2.2,a+13.2,-1.4,3.4,G,14.6,'conc',.3); bx(P,a,a+11,-1.5,1,G,11.8,'black',0); rolldoor(P,a,a+11,-1.3,G,11.2 if i!=1 else 11.2); bx(P,a-2.6,a+13.6,-4.2,.6,13.4,14.3,'steel',.1); text(str(i+1),(a+5.5,-3.3,12.3),2.0,'mark',(PI/2,0,0)); walllamp(P,a-1.3,-1.4,9.8); [bar(P,(a+q,-4.0,13.5),(a+q,-.9,10.6),.3,'steel') for q in (-2,13)]
    # wall, gate, guards
    P.g='wall'; battl(P,(50.5,-46),(50.5,24)); battl(P,(-37,-55),(-20,-55)); battl(P,(39,-55),(45,-55)); P.g='gate'; gpost(P,-17,-55,1); gpost(P,37,-55,-1); P.g='watch'; watch(P,-44.5,-50.5,6.3,18); watch(P,49,-52,4.3,12.5)
    P.g='yard'; barrier(P,-13.2,-55.5,15,1.0); [bx(P,-11+i*6.4,-8+i*6.4,-55.6,-54.4,G,G+.1,'painty',0) for i in range(7)]; [bx(P,x,x+.5,-52,-44,G,G+.1,'paint',0) for x in (-12,32)]
    # landing pad, flat on the ground
    P.g='pad'; o=lambda q:[(PX+q*math.cos(t),PY+q*math.sin(t)) for t in (PI/4*(k+.5) for k in range(8))]; prism(P,o(22.4),G-.2,o(22.2),G+.22,'steel',.06); prism(P,o(21.4),G,o(21.4),G+.3,'run',0); z=G+.3; q=o(21.0); [P.loft([[(*V(q[k]).lerp(V(q[(k+1)%8]),u),e),(*V(q[k]).lerp(V(q[(k+1)%8]),u+.07),e),(*(V((PX,PY)).lerp(V(q[k]).lerp(V(q[(k+1)%8]),u+.07),.92)),e),(*(V((PX,PY)).lerp(V(q[k]).lerp(V(q[(k+1)%8]),u),.92)),e)] for e in (z-.03,z+.05)],mat='redw' if j%2 else 'paint',bevel=0) for k in range(8) for j,u in enumerate(x/14 for x in range(14))]; ringmark(P,(PX,PY,z),14.6,.95,'painty')
    [bx(P,PX+a,PX+b,PY+c,PY+d,z-.05,z+.06,'paint',0) for a,b,c,d in ((-5.6,-3.8,-7,7),(3.8,5.6,-7,7),(-3.8,3.8,-.9,.9))]; q=o(22.9); [dot(P,*(q[k][j]+(q[(k+1)%8][j]-q[k][j])*u for j in (0,1)),'cyan',.55) for k in range(8) for u in (0,.5)]
    P.g='gold'; [ingots(P,*a) for a in ((-16.5,0,4,2,3,.1),(-21.5,8.5,4,2,4,0),(-10.5,-8.5,3,2,2,.35),(38.5,13,4,2,4,PI/2),(44,2.5,3,2,3,0),(29.5,10.5,4,2,3,0),(44,-41,3,2,3,0))]; P.g='yard'; cashtruck(P,-16,-27,.12); crates(P,35,18.6,G,2); [barrel(P,x,y,G,m) for x,y,m in ((45.5,10.5,'green'),(45.8,13.6,'tan'))]; bags(P,[(-22.5,-50,G),(-22.5,-44,G)],3); flagpole(P,-21,-49,G,34)
    return P,PP.V_(1.24,(2,-7,6))
if __name__=='__main__':
    import time; n,out,q,*views=sys.argv[sys.argv.index('--')+1:]; t=time.time(); bpy.ops.wm.read_factory_settings(use_empty=True); final=q=='final'; S=studio(*((1400,960) if final else (1000,686)),16 if final else 6); PP.LO=.90; mats=look(); [setattr(mats[k].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'],'default_value',v) for k,v in (('redl',5),('cyan',5),('lamp',4),('winlit',.55),('lit',.8))]; [setattr(mats[k].node_tree.nodes['Principled BSDF'].inputs['Base Color'],'default_value',(.03,.016,.006,1)) for k in ('winlit','lit','redl','cyan')]
    P,cs=g(); finish(P,mats); print('BUILT',n,len(P.hi.faces),f'{time.time()-t:.0f}s',flush=True); ground(mats,lambda x,y:AREA[0]-2<x<AREA[1]+2 and AREA[2]-2<y<AREA[3]+2); PP.wear(); S.view_settings.exposure=.74; S.world.node_tree.nodes['Background'].inputs[1].default_value=.145
    if os.environ.get('CAM'): e=[float(q) for q in os.environ['CAM'].split(',')]; cs=dict(zoom=(e[:3],e[3:6],e[6]))
    for v in views or ['hero']: shoot(S,*cs[v],os.path.join(out,f'{n}_{v}{"" if final else "_d"}.jpg')); print('SHOT',v,f'{time.time()-t:.0f}s',flush=True)
