"""The GLA supply stash ("the money house"), idea B of supideas.py: a smugglers' walled depot, at the size of the original (1x: walls 71 x 69 units; original 72 x 70).
Drawn 1.2 times as large, like the other GLA buildings, and made smaller as a whole at the end (SIZE).
Front looks to -y (game +x). Workers appear at (0,0) and walk out through the gate: |x| < 7 stays free from y=0 to the front; what hangs on the crane is 11 up. The game's camera sees the front right.
blender -b --factory-startup --python gla_supply.py -- <out folder> <draft|sheet|final> [view...]     views: hero game back left right"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import gla_arms as A; from gla_arms import *; U=B.U
M.update(cgreen=('rib',(92,106,74),(74,84,58),.6,.2),crust=('rib',(150,84,54),(118,64,44),.65,.2),cblue=('rib',(54,88,124),(44,70,98),.6,.2),crane=('metal',(198,148,46),(162,116,38),.6,.1),gold=('metal',(226,170,66),(196,138,46),.34,.45),fblue=('metal',(46,72,104),(36,58,86),.6,.1),mast=('metal',(132,124,108),(108,98,84),.6,.2),tarpo=('cloth',(196,112,50),(164,90,42),.95,0)); kit.MATS[:]=list(M)
SIZE=.83; VIEWS={k:(tuple(SIZE*q for q in a),tuple(SIZE*q for q in b),55) for k,a,b in (('hero',(2,0,17),(122,-195,163)),('game',(0,1,13),(0,-205,194)),('back',(0,0,14),(-120,196,152)),('left',(0,0,14),(-212,-84,142)),('right',(0,0,13),(212,-30,142)))}
def iron_roof(P,x,y,r,z,h,seed=0):
    """four-sided roof of old iron sheets, with rafters and ridge caps"""
    rnd=random.Random(seed); T=V((x,y,z+h)); n=5
    for s in range(4):
        a=s*PI/2; d,u=V((math.cos(a),math.sin(a),0)),V((-math.sin(a),math.cos(a),0)); f=lambda q,t:V((x,y,z))+u*q*r+d*r*(1-t)+V((0,0,h*t))            # q across (-1..1), t up (0..1)
        for i in range(n):
            a_,b_=-1+2*i/n-.02,-1+2*(i+1)/n+.02; e=.10*(i%2); dr=rnd.uniform(0,.05); W=[(a_,-dr),(b_,-dr)]+([(b_,1-abs(b_)),(a_,1-abs(a_))] if a_*b_>0 else [(b_,1-abs(b_)),(0,1),(a_,1-abs(a_))]); W=[(q,max(t,-.05)) for q,t in W]; N=(d*h+V((0,0,r))).normalized()
            P.loft([[f(q,t)+N*(e+k) for q,t in W] for k in (0,.2)],mat=rnd.choice(('scrap','crust','scrap','plate','rust')),bevel=0)
        bar(P,f(1,0)+V((0,0,.15)),T+V((0,0,.1)),.5,'rust'); beam(P,f(-.97,0)-V((0,0,.3)),f(.97,0)-V((0,0,.3)),.3,'woodd')
    cyl(P,x,y,z+h-.5,.7,1.1,'rust',.3,10)
def watch(P,x,y,w=7,top=28,seed=0):
    """watch tower: sloping mud, beam ends, a room of poles under an iron roof"""
    x0,x1,y0,y1=x-w,x+w,y-w,y+w; i=1.7; z,(a,b,c,d)=tower(P,x0,x1,y0,y1,G,top,i,horns=False); adobe(P,(x0-.5,x1+.5,y0-.5,y1+.5),G,4.2,.8,1.4,.35,'mudd'); toron(P,x0,x1,y0,y1,G,top,i,(top-3.6,),'FRBL',4); e=lambda h:i*(h-G)/(top-G)
    q=e(top-9); prism(P,rect(x0,x1,y0,y1,q-.18),top-9,rect(x0,x1,y0,y1,q-.06),top-6.8,'team',.1)
    for n_ in ((0,-1),(1,0),(0,1),(-1,0)): shutter(P,V((x,y,top-15.6))+V((*n_,0))*(w-e(top-13)+.05),(*n_,0),2.2,3.8)
    for X in (a+.9,b-.9): [beam(P,(X,Y,z-.5),(X,Y,z+9.6),.42,'wood') for Y in (c+.9,d-.9)]
    iron_roof(P,x,y,w+.9,z+9.4,4.6,seed); bags(P,[(a+2,c+.8,z+2.9),(b-2,c+.8,z+2.9)],1); return z
def bars(P,w=5,d=4.4,n=4,z=.0):
    """gold bars stacked crosswise"""
    bx(P,-w*.36,w*.36,-d*.36,d*.36,z+.05,z+n*.8-.15,'gold',0)
    for k in range(n):
        m=(w,d) if k%2==0 else (d,w); q=max(2,round(m[1]/1.15)); L=m[0]-.35*k; W=(m[1]-.35*k)/q
        for i in range(q):
            for j in range(2):
                u0=-L/2+j*L/2+.06; u1=u0+L/2-.12; v0=-(m[1]-.35*k)/2+i*W+.03; v1=v0+W-.06; S=lambda e,h:[((u,v,z+h) if k%2==0 else (v,u,z+h))[:] for u,v in ((u0+e,v0+e),(u1-e,v0+e),(u1-e,v1-e),(u0+e,v1-e))]; lo,hi=S(0,k*.8),S(.1,k*.8+.76); P.loft([lo,hi] if k%2==0 else [lo[::-1],hi[::-1]],mat='gold',bevel=.05)
def pallet(P,w=6,d=5.4): [bx(P,-w/2,w/2,y-.35,y+.35,0,.45,'woodd',0) for y in (-d/2+.4,0,d/2-.4)]; [bx(P,-w/2+w*i/6+.06,-w/2+w*(i+1)/6-.06,-d/2,d/2,.45,.72,'wood',.03) for i in range(6)]
def goldcrate(P,w=5.2,d=4.6,h=3.2):
    """open crate full of gold bars"""
    crate(P,0,0,0,w,d,h); bx(P,-w/2+.3,w/2-.3,-d/2+.3,d/2-.3,h-.1,h+.08,'black',0); bars(P,w-.9,d-.9,2,h-.35)
def jib(P,x,y,X0,X1,z,hook,drop):
    """home-made slewing crane: lattice post, worn yellow beam held by rods, counterweight, winch. hook: place of the trolley, drop: height of what hangs on it"""
    bx(P,x-3,x+3,y-3,y+3,G-.3,G+1.6,'block',.25); lattice(P,x,y,G+1.5,z-G-1.5,2.0,1.6,8,'mast',.42); cyl(P,x,y,z-1.2,2.3,1.3,'rust',seg=24)
    [bx(P,X0,X1,y-1.1,y+1.1,a,b,'crane',.06) for a,b in ((z,z+.45),(z+2.6,z+3.05))]; bx(P,X0+.1,X1-.1,y-.35,y+.35,z+.3,z+2.8,'crane',0); n=round((X1-X0)/4); [bx(P,X0+(X1-X0)*i/n-.15,X0+(X1-X0)*i/n+.15,y-.95,y+.95,z+.4,z+2.7,'crane',0) for i in range(n+1)]
    lattice(P,x,y,z+3,6.6,1.5,.6,3,'crane',.3); T=V((x,y,z+9.4)); [beam(P,T+V((0,k*.5,0)),(X,y+k*.9,z+3),.17,'dsteel',6) for X in (X0+1.5,X0+(x-X0)*.45,X1-2) for k in (1,-1)]
    bx(P,X1-5.5,X1-.6,y-2,y+2,z-2.2,z+1.2,'block',.2); bx(P,x+3,x+6.6,y-1.4,y+1.4,z+3,z+5,'green',.12); P.lathe((x+4.8,y-2,z+4.2),(0,1,0),[(0,1.3),(.3,1.3),(.3,.9),(3.7,.9),(3.7,1.3),(4,1.3)],18,mat='rust')
    bx(P,hook-1.6,hook+1.6,y-1.4,y+1.4,z-.8,z-.1,'dsteel',.08); A.chain(P,(hook,y,z-.6),drop)
def cargo(P,x,y,z,ang,mat,L=24):
    """container with its frame in its own colour"""
    n=len(P.hi.faces); container(P,x,y,z,ang,mat,L,9,9.2); P.hi.faces.ensure_lookup_table(); i,j=kit.MATS.index('dsteel'),kit.MATS.index(dict(crust='rust',cgreen='green',cblue='fblue')[mat])
    for f in P.hi.faces[n:]:
        if f.material_index==i: f.material_index=j
def stash():
    P=P_(); base(P,rect(-43,43,-42,42),skirt=4)
    # ---- wall round the yard: high at the back and left, low where the camera looks in; open at the gate and at the right front corner
    awall(P,(-41,39.5),(41,39.5),13,3.6); awall(P,(-41,-40),(-41,39),13,3.6); awall(P,(-40,-39.6),(-20,-39.6),11.5,3.4); awall(P,(14,-39.6),(41.5,-39.6),7.4,3.4,sag=1.5); awall(P,(41,39),(41,4),10.5,3.4); merlons(P,(-24.6,39.5,0),(24.6,39.5,0),G+12.5,8,2.2,2.5); merlons(P,(-41,-32,0),(-41,26,0),G+12.5,9,2.2,2.5); merlons(P,(41,8,0),(41,27,0),G+10,4,2.0,2.4); merlons(P,(19,-39.6,0),(38,-39.6,0),G+6.9,4,1.8,2.4)
    # ---- gate posts, painted as round the original
    post(P,-18.5,-39.5,17,3.0); post(P,13,-39.5,14,2.8)
    # ---- the two watch towers
    watch(P,-35,34.5,seed=3); watch(P,35,34.5,seed=8); flagp(P,-35,34.5,42,13,9,5.6)
    # ---- main house with the gold dome
    X0,X1,Y0,Y1=-20.5,20.5,9,36; z,(a,b,c,d)=hall(P,X0,X1,Y0,Y1,22,1.2,plinth=4,horn=3.2,teeth=5.4); toron(P,X0,X1,Y0,Y1,G,22,1.2,(18.4,),'RL',5); [beam(P,(x,11,18.6),(x,7.8,18.6),.4,'wood') for x in (-17.5,-14,14,17.5)]
    archwall(P,0,5.6,11,G,10.6,20.4,6.6,10.4,17.4,'mud'); adobe(P,(-11.1,11.1,5.2,11.5),19.8,22.6,.15,.8,.15,'mud',.6); [adobe(P,(k*11-1.9,k*11+1.9,4.7,10.5),G,24.4,.6,.8,.2,'mud',1.0) for k in (1,-1)]; W=archpts(6.6,G,10.4,17.4); [bar(P,(p[0],5.5,p[1]),(q[0],5.5,q[1]),.55,'mudd') for p,q in zip(W,W[1:])]; bx(P,-6.9,6.9,8.6,10,G,17.6,'woodd',0)
    for k in (1,-1): [bx(P,min(k*(q+.05),k*(q+1.2)),max(k*(q+.05),k*(q+1.2)),7.9,8.7,G+.1,10.3+6.9*(1-((q+.6)/6.8)**1.7)-.2,'wood',.06) for q in (.1,1.35,2.6,3.85,5.1)]; [bx(P,min(k*.3,k*6.2),max(k*.3,k*6.2),7.6,8.0,h,h+.8,'rust',.05) for h in (3,7,11)]; hoop(P,(k*1.2,7.4,6),(0,-1,0),[(0,.75),(.25,.75),(.25,.5),(0,.5)],16,'brass')
    C=(0,23); o=lambda r:[(C[0]+r*math.cos(t),C[1]+r*math.sin(t)) for t in (2*PI*(i+.5)/8 for i in range(8))]; prism(P,o(11.4),z-.3,o(11.2),z+1.5,'mudd',.2); prism(P,o(10.9),z+1.5,o(10.7),z+2.6,'pale',.15); prism(P,o(11.2),z+2.6,o(11.3),z+3.3,'pale',.15); dome(P,(*C,z+3.3),10,11.4,'gold',64,16,.2); spire(P,(*C,z+14.2),.55,'gold')
    [shutter(P,(20,y,8),(1,0,0),3,5) for y in (16,29)]; [shutter(P,(-20,y,8),(-1,0,0),3,5) for y in (24,)]; [shutter(P,(x,35.2,15.2),(0,1,0),2.6,3.6) for x in (-13,0,13)]
    for x in (-16.6,16.6): banner(P,x-2.8,x+2.8,8.9,5.4,17.6,mat='tarpo'); scorpion(P,(x,7.5,11.6),(1,0,0),(0,0,1),2.5,'mark',.12)
    crate(P,-14.6,14.5,z,4.6,3.8,3.2,.1,'green'); crate(P,-14.4,14.6,z+3.2,3.6,3,2.4,-.15,'green'); crate(P,-14.8,29.6,z,4,3.4,2.8,-.1); watertank(P,14.8,30,z,2.5,4.6); gdish(P,(15,15.6,z+4.2),2.7,(.35,-.7,.6)); cyl(P,15,16.1,z,.3,3.4,'steel',seg=10)
    # ---- smuggled containers
    cargo(P,-33.4,8,G,PI/2,'crust',27); cargo(P,-33.1,7.2,G+9.2,PI/2+.03,'cgreen',27); cargo(P,-27,-25.5,G,PI,'cblue',22); cargo(P,-27.6,-25.2,G+9.2,PI-.04,'crust',20)
    cargo(P,19.5,-9.6,G,PI/2,'cgreen',23); bx(P,15.9,23.1,-21.3,-21.0,G+.8,G+8.4,'woodd',0); [crate(P,17.7+3.7*i,-21.6,G+.7+2.5*j,3.4,2.6,2.4,0,m) for i,j,m in ((0,0,'wood'),(1,0,'green'),(0,1,'green'),(1,1,'wood'),(0,2,'wood'))]      # this one is being unloaded
    for k,a_ in ((1,.5),(-1,.35)): at(P,19.5+k*4.4,-21.2,-PI/2+k*a_,G,bx,0,4.2,-.12,.12,.6,8.6,'cgreen',.05)
    # ---- crane with a crate on the hook
    jib(P,31,-15,3.5,45,32,10,19.4); crate(P,10,-15,13.6,7.4,6.6,5.4,.12); [beam(P,(10+i*2.6,-15+j*2.6,19.2),(10+i*3.3,-15+j*3.0,13.7),.12,'rope',5) for i in (1,-1) for j in (1,-1)]
    # ---- crates in the yard, gold at the right
    for x,y,h,an,m in ((-21.5,-5.5,0,.05,'wood'),(-15.2,-6,0,-.06,'wood'),(-21.2,.8,0,-.03,'wood'),(-14.8,.3,0,.08,'green'),(-20.6,-4.8,4.5,.12,'wood'),(-15.6,-.2,4.5,-.08,'wood'),(-10.8,-12.4,0,.3,'wood')): crate(P,x,y,G+h,5.8,5.2,4.5,an,m)
    for x,y,an in ((30,-4.4,.08),(37,-5.2,-.05),(33.6,1.6,.02)): at(P,x,y,an,G,pallet); at(P,x,y,an,G+.72,bars,5.4,4.8,4 if x<36 else 5)
    at(P,29.4,2.6,.2,G,goldcrate,4.4,4,3); at(P,38,-12,-.15,G,goldcrate)
    # ---- orange cloths, as on the original: one in the corner, one beside the house
    canopy(P,23.5,40,-37,-25,G,(9.6,9.6,13.4,13.4),'tarpo',1.9,4); at(P,31.5,-31.6,0,G,U.table,8,3.6,3.2,'pistol','rug'); at(P,37.4,-33.4,.1,G,goldcrate,4,3.6,2.8); drums(P,25.4,-34.6,ms=('rust','tan','green')); 
    tarp(P,[(20.6,13,17),(38.8,13,13.4),(38.8,26.5,13.4),(20.6,26.5,17)],2.0,'tarpo',14,1.0,.35,2); [pole(P,38.2,y,G,13.8,.38) for y in (13.6,26)]; [crate(P,x,y,G+h,4.6,4,3.4,an,m) for x,y,h,an,m in ((25.6,17,0,.05,'green'),(30.8,17.4,0,-.06,'wood'),(25.8,21.6,0,.02,'wood'),(26,17.2,3.4,.1,'green'),(31,22.6,0,.2,'green'))]; drums(P,34.6,14.6)
    # ---- small things
    drums(P,-36.6,-35,ms=('rust','tan','green','rust')); tyres(P,-24,-34.5,G,4,7); tyres(P,-10.6,-22,G,2,3); plates(P,-25.5,-13.6,4,7,5,.1); worklamp(P,24.8,5.6)
    cable(P,(35,28,39),(11,8,24),2); [hedgehog(P,x,y,.6,2.8,t) for x,y,t in ((-29,-46,.3),(27,-46,.8))]
    return P
if __name__=='__main__':
    import time; out,q,*views=sys.argv[sys.argv.index('--')+1:]; t=time.time(); bpy.ops.wm.read_factory_settings(use_empty=True); S=studio(*dict(final=(1400,880,24),sheet=(1010,635,18),draft=(900,566,8))[q]); S.render.threads=3; S.render.use_persistent_data=True; mats=look(); finish_look(mats); P=stash(); [setattr(v,'co',v.co*SIZE) for v in P.hi.verts]; finish(P,mats); ground(mats,lambda x,y:-41<x<41 and -40<y<40)
    print('BUILT',len(P.hi.faces),f'{time.time()-t:.0f}s',flush=True); cams=VIEWS
    if os.environ.get('CAM'): e=[float(w) for w in os.environ['CAM'].split(',')]; cams=dict(zoom=(e[:3],e[3:6],e[6])); views=['zoom']
    for v in views or ('hero',): shoot(S,*cams[v],os.path.join(out,f'sup_{v}{dict(final="",sheet="_s",draft="_d")[q]}.jpg')); print('SHOT',v,f'{time.time()-t:.0f}s',flush=True)
