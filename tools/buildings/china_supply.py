"""The Chinese supply center, idea B that the user chose from simple drawings (supideas.py, ch_b): six silos in two rows with a red bridge over them, loading tower with a sloping conveyor, freight train, long office.
Drawn 1.25 times the ground of the game's own (103 x 95 units); in the game it is made 1x. The lane along y = 0 from the middle to +x stays free: there the new supply trucks appear (under the small roof) and drive out.
In the game it is seen from the front right (+x,-y).
blender -b --factory-startup --python china_supply.py -- <b> <out folder> <draft|final> [view...]"""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import china_power as CP; from china_power import *; from industry import bags
M.update(silo=('conc',(206,200,184),(176,168,150),.85,0),wagon=('metal',(98,110,76),(78,88,60),.7,.1),wagon2=('metal',(150,92,58),(120,72,46),.75,.05),loco=('metal',(168,46,34),(132,36,28),.55,.1)); kit.MATS[:]=list(M); X0,X1,Y0,Y1=-64,65,-59,60; RY=-22
def silo(P,x,y,r=12,h=36):
    """concrete silo of rings, two rusty hoops, a flat metal cone"""
    cyl(P,x,y,G-.1,r+.7,1.8,'stone2',seg=56); n=6; [cyl(P,x,y,G+h*i/n,r,h/n,'silo',seg=56) for i in range(n)]; [cyl(P,x,y,G+h*i/n-.25,r+.05,.5,'stone2',seg=56) for i in range(1,n)]; [hoop(P,(x,y,G+h*t),(0,0,1),[(-.8,r+.4),(.8,r+.4),(.8,r-.2),(-.8,r-.2)],56,'rust') for t in (1/3,2/3)]
    P.lathe((x,y,G+h),(0,0,1),[(-.3,r+.7),(.6,r+.7),(1.0,r+.3),(5.6,2.4),(7.0,2.4),(7.0,.05)],56,mat='pipe'); [beam(P,(x+math.cos(a)*(r+.2),y+math.sin(a)*(r+.2),G+h+1.1),(x+math.cos(a)*2.4,y+math.sin(a)*2.4,G+h+5.7),.22,'steel',5) for a in (2*PI*i/16 for i in range(16))]; rail(P,[(x+(r+.4)*math.cos(a),y+(r+.4)*math.sin(a),G+h+.6) for a in (2*PI*i/20 for i in range(21))],2.4,'dsteel')
def track(P,x0,x1,y): bx(P,x0,x1,y-5.4,y+5.4,G,G+.15,'stone2',0); n=int((x1-x0)/2.6); [bx(P,x0+2.6*i+.5,x0+2.6*i+1.7,y-4.6,y+4.6,G+.1,G+.5,'timber',.03) for i in range(n)]; [bx(P,x0,x1,y+k*2.9-.3,y+k*2.9+.3,G+.4,G+1.2,'steel',0) for k in (1,-1)]
def under(P,x0,x1,y):
    """frame, wheels and buffers of a wagon"""
    bx(P,x0,x1,y-4,y+4,G+3.2,G+4.4,'dsteel',.1); [P.lathe((x,y+k*3.3,G+2.6),(0,k,0),[(0,.3),(0,1.6),(.8,1.6),(.8,.3)],20,mat='steel') for x in (x0+2.6,x0+6.2,x1-6.2,x1-2.6) for k in (1,-1)]; [bx(P,*sorted((e,e+s*1.3)),y+k*2.4-.5,y+k*2.4+.5,G+3.3,G+4.3,'steel',.05) for e,s in ((x0,-1),(x1,1)) for k in (1,-1)]; [bx(P,a,a+5.4,y+k*3.9-.3,y+k*3.9+.3,G+1.8,G+3.4,'rust',.1) for a in (x0+1.7,x1-7.1) for k in (1,-1)]
def wagon(P,x0,x1,y,mat):
    """covered goods wagon: ribbed sides, sliding door, arched roof"""
    under(P,x0,x1,y); bx(P,x0+.4,x1-.4,y-4.4,y+4.4,G+4.4,G+13.4,mat,.1); n=round((x1-x0)/2.2); m=(x0+x1)/2; [bx(P,x0+.4+(x1-x0-.8)*i/n-.2,x0+.4+(x1-x0-.8)*i/n+.2,y+k*4.5-.25,y+k*4.5+.25,G+4.5,G+13.2,mat,.03) for i in range(n+1) for k in (1,-1)]; [(bx(P,m-3,m+3,y+k*4.75-.2,y+k*4.75+.2,G+4.9,G+12.4,mat,.05),bx(P,m-4,m+6.4,y+k*4.9-.2,y+k*4.9+.2,G+12.4,G+12.9,'dsteel',0),bar(P,(m-2.8,y+k*4.98,G+5.2),(m+2.8,y+k*4.98,G+12),.16,'dsteel')) for k in (1,-1)]
    P.loft([[(x,y+4.8*math.cos(t),G+13.2+1.9*math.sin(t)) for t in (PI*i/10 for i in range(11))]+[(x,y-4.8,G+12.9),(x,y+4.8,G+12.9)] for x in (x0,x1)],mat='pipe',bevel=0)
def loco(P,x0,y):
    """red diesel engine, cab at the back"""
    x1=x0+22; under(P,x0,x1,y); bx(P,x0,x1,y-4.4,y+4.4,G+4.3,G+5.5,'dsteel',.1); bx(P,x0+9,x1-1,y-3.1,y+3.1,G+5.4,G+11.6,'loco',.4); bx(P,x0+1,x0+9,y-4.2,y+4.2,G+5.4,G+14.4,'loco',.3); bx(P,x0+.4,x0+9.8,y-4.7,y+4.7,G+14.4,G+15.3,'pipe',.2); [bx(P,x0+a,x0+b,y+k*4.25-.1,y+k*4.25+.1,G+10,G+13.2,'glass',0) for a,b in ((1.8,4.6),(5.4,8.2)) for k in (1,-1)]; [bx(P,x0+9-.05,x0+9.15,y+a,y+b,G+12,G+13.8,'glass',0) for a,b in ((-3.4,-.4),(.4,3.4))]
    [bx(P,x0+.8,x1-.8,y+k*4.45-.12,y+k*4.45+.12,G+4.5,G+5.3,'yel',0) for k in (1,-1)]; [louver(P,x0+a,x0+a+4,y-3.1,G+6.6,G+10.2) for a in (11,16)]; cyl(P,x0+14,y,G+11.5,.9,2.0,'rust',seg=14); bx(P,x1-1.05,x1-.8,y-1,y+1,G+8.4,G+9.8,'white',.05); bx(P,x0+17,x0+20,y-1.7,y+1.7,G+11.5,G+12.1,'dsteel',.1)
def convey(P,a_,b_,w=2.7,legs=()):
    """covered sloping conveyor; trestles only where legs says, so that the lane under it stays free"""
    a_,b_=V(a_),V(b_); d=b_-a_; s=V((-d.y,d.x,0)).normalized()*w; u=V((0,0,1)); P.loft([[p-s-u*.8,p+s-u*.8,p+s+u*3.2,p+s*.3+u*4.5,p-s*.3+u*4.5,p-s+u*3.2] for p in (a_,b_)],mat='pipe',bevel=.1); n=round(d.length/3.4); [P.loft([[p-s*1.04-u*.9,p+s*1.04-u*.9,p+s*1.04+u*3.3,p+s*.32+u*4.7,p-s*.32+u*4.7,p-s*1.04+u*3.3] for p in (a_.lerp(b_,(i+.42)/n),a_.lerp(b_,(i+.58)/n))],mat='steel',bevel=0) for i in range(n)]
    for t in legs: p=a_.lerp(b_,t); [bar(P,p+s*k-u*.8,V((p.x,p.y,G))+s*k*1.5,.5,'rust') for k in (1,-1)]; bar(P,p+s*1.2-u*p.z*.5,p-s*1.2-u*p.z*.5,.35,'rust'); [bx(P,p.x+k*w*1.5-1,p.x+k*w*1.5+1,p.y-1,p.y+1,G,G+1.2,'stone2',.15) for k in (1,-1)]
def pile(P,x,y,nx,ny,nz,seed=1,mat='wood',s=6):
    """wooden crates, one step lower to the outside"""
    r=random.Random(seed); [box_(P,x+(i+k*.5)*(s+.6)+r.uniform(-.3,.3),y+j*(s-.6),G+k*4.1,s,s-1.4,4,mat,r.uniform(-.1,.1)) for j in range(ny) for k in range(nz) for i in range(nx-k)]
def sacks(P,x,y): bx(P,x-3.6,x+3.6,y-2.8,y+2.8,G+.1,G+.9,'timber',.05); [bags(P,[(x-3.4,y+k,G+.9),(x+3.4,y+k,G+.9)],rows=4,L=2.3) for k in (-1.5,1.5)]
def b():
    AREA[:]=X0,X1,Y0,Y1; P=Camp(); P.g='all'; apron(P,[(X0,X1,Y0,Y1)],mat='slab',step=12); bx(P,X0-.8,X1+.8,Y0-.8,Y1+.8,-1,G-.35,'lime2',.3)
    track(P,X0+1,X1-1,RY); [silo(P,x,y) for x in (-50,-24,2) for y in (20.8,46.8)]
    y=33.8; z=G+43; bx(P,-62,27,y-3,y+3,z,z+5.4,'redw',.15); n=18; [bx(P,-62+89*i/n-.25,-62+89*i/n+.25,y+k*3.1-.2,y+k*3.1+.2,z,z+5.4,'redc',.03) for i in range(n+1) for k in (1,-1)]; [bx(P,-62+89*(i+.25)/n,-62+89*(i+.75)/n,y+k*3.05-.1,y+k*3.05+.1,z+2.4,z+4.4,'glass',0) for i in range(0,n) for k in (1,-1)]; slope_=[(y-3.8,z+5.2),(y+3.8,z+5.2),(y,z+7)]; P.loft([[(x,p,q) for p,q in slope_] for x in (-62.6,27)],mat='pipe',bevel=0)      # the red bridge
    for x in (-50,-24,2): [(beam(P,(x,y+k*2,z+.6),(x,y+k*12,G+42.4),1.1,'pipe',12)) for k in (1,-1)]; [bar(P,(x+a,y+k*2.6,z),(x+a*1.6,y+k*5.5,G+38),.4,'redc') for a in (-5,5) for k in (1,-1)]
    wall_=lambda p,q,sd:(rubble(P,((*p,G),(*q,G),(*q,G+6),(*p,G+6)),sd,2.2,(2,5)),P.loft([[(*(V(e)+(V(q)-V(p)).normalized().yx*V((1,-1))*o),G+h) for o,h in ((-1.9,0),(.1,0),(.1,6),(-1.9,6))] for e in (p,q)],mat='mortar',bevel=0),P.loft([[(*(V(e)+(V(q)-V(p)).normalized().yx*V((1,-1))*o),G+h) for o,h in ((1.1,5.7),(1.1,6.2),(-.9,7.8),(-2.9,6.2),(-2.9,5.7))] for e in (p,q)],mat='tile',bevel=.1))      # low wall with a tiled top on three sides; +x stays open
    for k,(p,q) in enumerate((((-64,59),(-64,RY+7)),((-64,RY-7),(-64,-58)),((-64,-58),(14,-58)),((65,59),(-64,59)))): wall_(p,q,70+k); [(bx(P,x-1.8,x+1.8,y-1.8,y+1.8,G,G+8.4,'lime2',.2),bx(P,x-2.3,x+2.3,y-2.3,y+2.3,G+8.2,G+9.2,'tile2',.2)) for x,y in ((p[0]+(1 if p[0]<0 else -1),p[1]+(1 if p[1]<0 else -1)),(q[0]+(1 if q[0]<0 else -1),q[1]+(1 if q[1]<0 else -1)))]
    T=rect(26,45,32,52); house(P,T,14,(30,46),9,10,6); poster(P,29.5,41.5,30.6,4.6,11.4,'物资供应',2.7)
    convey(P,(46,-21,15),(36,31.5,40),legs=(.20,.68))
    bx(P,35,58,-32,-12,G,14,'lime',.3); [bx(P,x-1,x+1,-32.5,-11.5,G,14.2,'lime2',.15) for x in (35.6,46.5,57.4)]; bx(P,34.2,58.8,-32.8,-11.2,13.6,15.4,'lime2',.2); [bx(P,*sorted((e,e+k*.3)),RY-5,RY+5,G,11.6,'soot',0) for e,k in ((35,-1),(58,1))]; [bx(P,*sorted((e+k*.1,e+k*.9)),a,c,G,12.6,'yel',.05) for e,k in ((35,-1),(58,1)) for a,c in ((RY-6,RY-5),(RY+5,RY+6))]; louver(P,38,44.5,-32.2,5,10); louver(P,48.5,55,-32.2,5,10); rail(P,[(35,-32,15.4),(58,-32,15.4),(58,-12,15.4)],2.4,'dsteel'); H.ac(P,53,-27,15.4,4.4,3.8,3.2,'armour')
    wagon(P,-46,-24,RY,'wagon'); wagon(P,-21.5,.5,RY,'wagon2'); loco(P,3,RY); house(P,rect(-58,-15,-54,-36),6,(16,),51,8,5.4)
    r=rect(-23,8,-7.4,6.6); [cyl(P,x,y_,G,.85,14.5,'red',seg=14) for x in (-22,-7.5,7) for y_ in (-6.6,5.8)]; [cyl(P,x,y_,G,1.5,1.4,'stone2',seg=14) for x in (-22,-7.5,7) for y_ in (-6.6,5.8)]; bx(P,-23.6,-22.4,-7,6.4,G,14,'lime',.1); roof8(P,r,14.2,6,2.2)      # the small roof where the trucks appear
    pile(P,-5,-50,3,2,2,2); pile(P,21,-52,4,3,2,5); pile(P,49,-47,2,2,1,7,'green'); [sacks(P,x,-4) for x in (-58,-48.5,-39)]; [barrel(P,x,y_,G,m,3.6,1.2) for x,y_,m in ((57,20,'redw'),(60,21,'green'),(58.5,23.6,'redw'),(61,47,'green'),(58.4,48.6,'green'))]; [worker(P,x,y_,G,t) for x,y_,t in ((12,-43,1),(-33,-5,2.4),(50,27,-1.2))]; flood(P,62,-56,G,19,(-.7,.7),3); flood(P,-61,8,G,22,(.5,-.9),2); return P,V_(1.3,(1,0,20))
if __name__=='__main__':
    import time; n,out,q,*views=sys.argv[sys.argv.index('--')+1:]; t=time.time(); bpy.ops.wm.read_factory_settings(use_empty=True); final=q=='final'; S=studio(*((1400,960) if final else (1000,686)),14 if final else 8); M['timber']=('stone',(120,92,64),(92,70,50),.9,0); M['glassc']=('glass',(44,66,78),(30,48,58),.06,0); kit.MATS[:]=list(M); mats=look(); [setattr(mats[k].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'],'default_value',v) for k,v in (('lamp',4),('winlit',.42),('lit',2.2))]
    P,cs=b(); finish(P,mats); print('BUILT',n,len(P.hi.faces),f'{time.time()-t:.0f}s',flush=True); ground(mats,lambda x,y:AREA[0]-2<x<AREA[1]+2 and AREA[2]-2<y<AREA[3]+2); worn(S); S.view_settings.exposure=.95
    if os.environ.get('CAM'): e=[float(q) for q in os.environ['CAM'].split(',')]; cs=dict(zoom=(e[:3],e[3:6],e[6]))
    for v in views or ['hero']: shoot(S,*cs[v],os.path.join(out,f'{n}_{v}{"" if final else "_d"}.jpg')); print('SHOT',v,f'{time.time()-t:.0f}s',flush=True)
