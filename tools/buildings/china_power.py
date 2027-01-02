"""Three quick ideas for the Chinese power plant. Each keeps the parts of the game's own one (octagonal cooling tower on a square stone house, stone house with a tiled hip roof, two green tanks,
slanting cable tray on posts, generator hut with a ribbed round roof, red poster) in the style of the approved Chinese buildings and adds one idea: a steam, b high voltage, c reactor.
About 1.42 times the original (53 x 62 units). In the game it is seen from the front right (+x,-y).
blender -b --factory-startup --python china_power.py -- <a|b|c|orig> <out folder> <draft|final> [view...]"""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import powerplant as PP, china_airfield as CA; from china_airfield import *
from powerplant import transformer,switchyard,battery,dashes,worker,barrel,flood,insul,turbines,STEAM,V_
kit.MATS[:]=list(M); X0,X1,Y0,Y1=-39,43,-50,41; TX,TY=-18,20.5
def yard(P): AREA[:]=X0,X1,Y0,Y1; apron(P,[(X0,X1,Y0,Y1)],mat='slab',step=11); bx(P,X0-.8,X1+.8,Y0-.8,Y1+.8,-1,G-.35,'lime2',.3)
def roof8(P,r,z,rise=9,out=4.2):
    """hipped roof with brackets and a blue ridge over a rectangle"""
    (x0,y0),_,(x1,y1),_=r; w,d=x1-x0,y1-y0; brackets(P,r,z+.4,3.2,gap=3.6,h=1.4,mat='wood'); t=z+1.2; m=max((w-d)/2,.1); n=max((d-w)/2,.1); c,e=(x0+x1)/2,(y0+y1)/2; tiled(P,grow(r,out),t,rect(c-m,c+m,e-n,e+n),t+rise,soffit='wood',up=1.3); tube(P,[V((c-m-1,e-n-(n>m),t+rise+.2)),V((c+m+1,e+n+(n>m),t+rise+.2))],1.2,1.8,'team'); return t+rise
def house(P,r,foot,floors,seed=1,rise=9,bay=5.4):
    """stone below, plaster storeys with deep windows above, tiled roof"""
    [side(P,s,foot,(foot,*floors),seed+i,bay) for i,s in enumerate(sides(r))]; teamband(P,r,floors[-1]-1.9); return roof8(P,r,floors[-1]+.6,rise)
def tower8(P,x,y,z,r,h):
    """eight-sided cooling tower like the original's, with corner ribs, rings, a blue belt, a stair and steam"""
    f=lambda t:r*(.78+.22*((t-.82)/.82)**2); n=16; O=lambda q:octa(x,y,q); at=lambda q,w:[(*p,w) for p in O(q)]; A_=[at(f(i/n),z+h*i/n) for i in range(n+1)]; B_=[at(f(i/n)-1.1,z+h*i/n) for i in range(n+1)]
    for R in ([A_,B_[::-1]]): P.loft(R,mat='lime',bevel=0)
    band(P,O(f(1)),-1.3,.5,z+h-1.6,z+h+.5,'lime2',.1); prism(P,O(f(.84)-1.2),z+h*.80,O(f(.84)-1.2),z+h*.80+.2,'soot',0)
    for i in range(n): [beam(P,a_,b_,.5,'lime2',6) for a_,b_ in zip(A_[i],A_[i+1])]
    for t,e in ((.22,.35),(.45,.35),(.68,.35)): band(P,O(f(t)),-.4,e,z+h*t-.5,z+h*t+.5,'lime2',.06)
    band(P,O(f(.90)),-.4,.45,z+h*.90-1.3,z+h*.90+1.3,'team',.06); band(P,O(f(0)),-1,1.4,z-.3,z+2.2,'lime2',.2); band(P,O(f(0)),-.2,1.0,z+2.2,z+3.6,'team',.08); xrail(P,O(f(1)+.3),z+h+.5,2.2,'dsteel'); [cyl(P,*O(f(1)-.3)[k],z+h+.5,.45,1.0,'redl',seg=8) for k in (0,3,6)]
    for i in range(14): w=z+h*.06+i*h*.064; q=f((w-z)/h)*1.0+.35; [beam(P,(x+k,y-q,w),(x+k,y-f((w+h*.064-z)/h)-.35,w+h*.064),.12,'rust',5) for k in (-1,1)]; [beam(P,(x-1,y-f((w+h*.064*j/5-z)/h)-.35,w+h*.064*j/5),(x+1,y-f((w+h*.064*j/5-z)/h)-.35,w+h*.064*j/5),.08,'rust',4) for j in range(5)]
    star(P,(x+f(.55)+.35,y,z+h*.56),(1,0,0),(0,0,1),4.0,'redc',.2); STEAM.append(('steam',(x,y,z+h-4),f(1)-1,38,(.93,.93,.93)))
def block_(P,top,ht,seed=3,words='安全生产'):
    """square house of the original: rough stone, plaster with windows, tiled skirt roof, the cooling tower out of it"""
    r=rect(TX-18.5,TX+18.5,TY-18.5,TY+18.5); [side(P,s,15,(15,top),seed+i,6) for i,s in enumerate(sides(r))]; teamband(P,r,top-1.9); brackets(P,r,top+.9,3.2,gap=3.8,h=1.4,mat='wood'); hi=rect(TX-15.2,TX+15.2,TY-15.2,TY+15.2); tiled(P,grow(r,4),top+1.8,hi,top+7.2,soffit='wood',up=1.3); flat(P,hi,top+7.8,.8); tower8(P,TX,TY,top+8,15,ht)
    clutter(P,[(TX+12.6,TY-12.6),(TX-12.6,TY-12.8),(TX+12.4,TY+12.4)],top+7.8,seed); x1,y0=TX+18.5,TY-18.5; poster(P,TX-3,TX+13,y0-2.3,6.6,13,words,3.5)
    with place(P,x1,TY,PI/2): gate(P,-5.4,5.4,-1.2,G,12.5)
    cdy=y0-2.6; bx(P,TX-15,TX-7,cdy-2.2,y0+.4,G,8.5,'green',.25); louver(P,TX-14.2,TX-7.8,cdy-2.2,3.2,7.2); bx(P,TX-15.4,TX-6.6,cdy-2.6,y0+.4,8.3,9.2,'lime2',.1)
def tanks(P,x,y,d=10.6,n=2):
    """the two green pressure tanks with their pipe"""
    bx(P,x-d*n/2-1,x+d*n/2+1,y-6.4,y+6.4,G-.1,G+1.4,'stone2',.2)
    for i in range(n):
        c=x+(i-(n-1)/2)*d; [bx(P,c+a_*3-.5,c+a_*3+.5,y+b_*3-.5,y+b_*3+.5,G+1.2,G+4,'dsteel',.05) for a_ in (1,-1) for b_ in (1,-1)]; P.lathe((c,y,G+2.8),(0,0,1),[(0,1.2),(.9,3.3),(2.2,4.4),(6.6,4.4),(8,3.3),(9,1.3)],28,mat='green'); [hoop(P,(c,y,G+2.8+q),(0,0,1),[(-.3,4.75),(.3,4.75),(.3,4.2),(-.3,4.2)],28,'armour') for q in (2.3,6.4)]; cyl(P,c,y,G+11.5,1.2,2.2,'steel',seg=16)
    path(P,[(x-d*(n-1)/2,y,G+13),(x-d*(n-1)/2,y,G+16),(x+d*(n-1)/2,y,G+16),(x+d*(n-1)/2,y,G+13)],1.0,'pipe',12)
def gen(P,x,y,w=15,d=19,h=8):
    """generator hut under a ribbed round roof"""
    bx(P,x-w/2-2,x+w/2+2,y-d/2-2,y+d/2+2,G-.1,G+1.2,'stone2',.2); A_=lambda q:[(x+q*math.cos(t),h+q*.62*math.sin(t)) for t in (PI*i/18 for i in range(19))]; bx(P,x-w/2+.4,x+w/2-.4,y-d/2+.4,y+d/2-.4,G+1,h,'pipe',.1); P.side(A_(w/2),y-d/2,y+d/2,mat='pipe',smooth=True); n=8
    [P.side(A_(w/2+.55),y-d/2+d*i/n-.35,y-d/2+d*i/n+.35,mat='steel',smooth=True) for i in range(n+1)]; [bx(P,*sorted((x+k*(w/2-.5),x+k*(w/2+.5))),y-d/2+d*i/n-.35,y-d/2+d*i/n+.35,G+1,h+.2,'steel',.05) for i in range(n+1) for k in (1,-1)]; louver(P,x-5,x+5,y-d/2-.1,2.6,7.4); bx(P,x-5.6,x+5.6,y-d/2-.5,y-d/2+.2,7.6,8.5,'team',.05)
    with place(P,x+w/2,y,PI/2): louver(P,-6.5,-1.5,-.2,3,7); bx(P,1.5,5.5,-.5,.3,G+1,7.6,'green',.08)
    [cowl(P,x,y+q,h+w*.30) for q in (-4,4)]
def tray(P,x0=-35,x1=3,y=-32,z0=31,z1=9,w=5.4):
    """wide slanting cable tray of the original on posts, six cables in it, blue clamps"""
    a_,b_,c_=V((x0,y,z0)),V((x0+22,y,z0-9)),V((x1,y,z1)); s=V((0,1,0))
    for p,q in ((a_,b_),(b_,c_)):
        d=(q-p).normalized(); u=V((-d.z,0,d.x)); u=u if u.z>0 else -u; L=(q-p).length; B=lambda v0,v1,h0,h1,m,t0=0,t1=1:P.loft([[p.lerp(q,t)+s*v+u*h for v,h in ((v0,h0),(v1,h0),(v1,h1),(v0,h1))] for t in (t0,t1)],mat=m,bevel=.05)
        B(-w,w,-.5,0,'dsteel'); [B(k*w-.35,k*w+.35,-.8,1.5,'armour') for k in (1,-1)]; n=round(L/3); [B(-w-.5,w+.5,-1,-.5,'steel',(i+.35)/n,(i+.65)/n) for i in range(n)]; [beam(P,p+s*v+u*.6,q+s*v+u*.6,.5,m,8) for v,m in ((-4,'rust'),(-2.4,'tyre'),(-.8,'rust'),(.8,'tyre'),(2.4,'rust'),(4,'tyre'))]
    for c,top in ((x0+1.5,z0+4),(x0+21,z0-9.5)):
        for k in (1,-1): bx(P,c-.9,c+.9,y+k*(w+1.5)-.9,y+k*(w+1.5)+.9,G,top,'rust',.1); bx(P,c-2.1,c+2.1,y+k*(w+1.5)-2.1,y+k*(w+1.5)+2.1,G-.1,G+2.2,'stone2',.25); bx(P,c-1.3,c+1.3,y+k*(w+1.5)-1.3,y+k*(w+1.5)+1.3,top-2.4,top-.6,'team',.08)
        truss(P,(c,y-w-1.5,top-6.6),(c,y+w+1.5,top-6.6),2.4,5,.3,'steel')
    [insul(P,x0+1.5,y+k*(w+1.5),z0+4,2.6,.6) for k in (1,-1)]; transformer(P,x1+7,y,1.15); dashes(P,x0-2,x1-1,y-10,y+10)
def lines(P,x1,y1):
    """main pipes from the house to the generator hut"""
    for q,m in ((0,'pipe'),(2.6,'piper')): path(P,[(TX-12-q,TY-22,4.4),(TX-12-q,-9-q,4.4),(x1+q,-9-q,4.4),(x1+q,y1,4.4)],.95,m,12)
    [bx(P,x-.6,x+.6,-13,-7.8,G,6,'steel',.08) for x in range(-22,int(x1)-2,11)]
def yardlife(P): [worker(P,x,y,G,t) for x,y,t in ((14,-46,1),(12,-20,2.4),(-25,-19,-1.2))]; [barrel(P,x,y,G,m,3.2,1.05) for x,y,m in ((15.6,-41,'redw'),(18,-41.6,'redw'),(16.8,-39,'green'))]; flood(P,40,-47,G,17,(-.7,.7),3); flood(P,-36,-14,G,22,(.5,-.9),2); H.tyres(P,39.5,10.5,G,3)
def mast_(P,x,y,h=46):
    """high voltage pylon with three pairs of arms"""
    bx(P,x-4.4,x+4.4,y-4.4,y+4.4,G-.1,G+1.6,'stone2',.2); lattice(P,x,y,G+1.4,h-12,3.4,1.1,7,'pipe',.34); lattice(P,x,y,h-10.6,12,1.1,.5,4,'pipe',.26)
    for z,w in ((h-12,8),(h-6.5,6.5)): [(bar(P,(x-k*.6,y,z),(x+k*w,y,z+.6),.34,'steel'),bar(P,(x+k*.6,y,z+2.6),(x+k*w,y,z+.6),.26,'steel'),[cyl(P,x+k*w,y,z-.1-.45*j,.5 if j%2 else .3,.45,'tile2',seg=10) for j in range(6)]) for k in (1,-1)]
    cyl(P,x,y,h+1.2,.5,.9,'redl',seg=8)
def start(): P=Camp(); P.g='all'; yard(P); tray(P); return P
def a():
    """A, steam: one tall cooling tower, a turbine hall and a three-storey control house"""
    P=start(); block_(P,26,46); house(P,rect(17,38,16,36),11,(20,29),21,8); gen(P,31,-37); lines(P,31,-27)
    r=rect(19,39,-21,9); [side(P,s,8,(8,17),40+i,5) for i,s in enumerate(sides(r))]; brackets(P,r,17.9,3,gap=3.6,h=1.3,mat='wood'); hi=rect(22.5,35.5,-17.5,5.5); tiled(P,grow(r,3.4),18.8,hi,23,soffit='wood',up=1.2); flat(P,hi,23.7,.8); [cowl(P,29,y,23.7) for y in (-13,-6,1)]; [(cyl(P,25.5,y,23.5,1.3,5,'pipe',seg=18),STEAM.append(('steam',(25.5,y,28.4),1.0,12,(.93,.93,.93)))) for y in (-10,-2)]
    with place(P,39,-6,PI/2): glow_(P,-6,6,-1.1,3,7,700); star(P,(0,-1.5,13),(0,-1,0),(0,0,1),2.4,'gold',.2)
    path(P,[(1.5,9,18),(8,9,18),(8,4,18),(19,4,18)],1.5,'pipe',14); tanks(P,-2,-43); yardlife(P); return P,VIEW
def b():
    """B, high voltage: cooling tower, pagoda with a glass control deck, switchyard under steel frames, pylon and storage batteries"""
    P=start(); block_(P,24,34); pagoda(P,28,26,9.5,G,13,2,5,h=7.6,rise=4,deck=True); switchyard(P,16,41,-20,6,2); tanks(P,8,10,0,1); gen(P,31,-37); lines(P,31,-27); [battery(P,x,-45.4,0,'1') for x in (-27,-6)]; mast_(P,8,-12.5,48)
    for k in (1,-1): [cable(P,(8+k*w,-12.5,z),(-33.5,-32+k*6.9,37),3.4,.11) for z,w in ((38.4,6.5),)]; cable(P,(8+k*8,-12.5,33),(28+k*5,-18,20),2,.11)
    yardlife(P); return P,VIEW
def c():
    """C, reactor: cooling tower and next to it a reactor under a concrete dome with blue light, standing in an eight-sided stone house with a tiled roof"""
    P=start(); block_(P,24,36,words='核能发电'); x,y,ap=27,23,14.5; O=lambda q:octa(x,y,q); [side(P,s,11,(11,18),60+i,5) for i,s in enumerate(sides(O(ap)))]; teamband(P,O(ap),16.2); brackets(P,O(ap),18.9,2.8,gap=3.4,h=1.3,mat='wood'); tiled(P,O(ap+3.6),19.7,O(ap-2.6),24.4,soffit='wood',up=1.2); r=ap-2; cyl(P,x,y,22,r,13,'lime',seg=64)
    hoop(P,(x,y,28.4),(0,0,1),[(-1.5,r+.35),(1.5,r+.35),(1.5,r-.3),(-1.5,r-.3)],64,'cyan')
    for i in range(16): t=2*PI*(i+.5)/16; o=V((math.cos(t),math.sin(t),0)); u=V((-o.y,o.x,0)); m=V((x,y,0)); P.loft([[m+o*(r-.5)-u*.8+V((0,0,z)),m+o*(r+1.2)-u*.8+V((0,0,z)),m+o*(r+1.2)+u*.8+V((0,0,z)),m+o*(r-.5)+u*.8+V((0,0,z))] for z in (23,35)],mat='lime2',bevel=.12)
    hoop(P,(x,y,35),(0,0,1),[(-1,r+1.6),(1.4,r+1.6),(1.4,r-.5),(-1,r-.5)],64,'lime2'); hoop(P,(x,y,35.2),(0,0,1),[(-.4,r+1.8),(.6,r+1.8),(.6,r+1.5),(-.4,r+1.5)],64,'team'); rail(P,[(x+(r+1.3)*math.cos(t),y+(r+1.3)*math.sin(t),36.4) for t in (2*PI*i/28 for i in range(29))],2.2,'dsteel'); k=r-.4; D=lambda t:(k*.82*math.sin(t),max(k*math.cos(t),.05)); P.lathe((x,y,36),(0,0,1),[D(PI/2*i/18) for i in range(19)],64,mat='lime')
    [[bar(P,p,q,.32,'lime2') for p,q in zip(Q,Q[1:])] for Q in [[(x+(D(t)[1]+.08)*math.cos(w),y+(D(t)[1]+.08)*math.sin(w),36+D(t)[0]) for t in (PI/24*j*.9 for j in range(13))] for w in (2*PI*i/16 for i in range(16))]]; T=36+k*.82; cyl(P,x,y,T-1,3,2.2,'steel',seg=28); cyl(P,x,y,T+1,1.2,3.4,'pipe',seg=18); STEAM.append(('steam',(x,y,T+4.2),.9,12,(.93,.95,.97))); [light(x+(r+5)*math.cos(t),y+(r+5)*math.sin(t),28.4,1400,(.30,.66,1),1) for t in (-1.9,-1.1,-.3,.5)]
    [path(P,[(1.5,y+q,14),(6,y+q,14),(x-ap+1,y+q,14)],1.5,m,14) for q,m in ((-4,'pipe'),(4,'piper'))]; house(P,rect(21,39,-19,-1),8,(16,),70,7); gen(P,31,-37); lines(P,31,-27); tanks(P,-2,-43); yardlife(P); return P,VIEW
VIEW=V_(1.34,(3,0,32)); ALL=dict(a=a,b=b,c=c)
if __name__=='__main__':
    import time; n,out,q,*views=sys.argv[sys.argv.index('--')+1:]; t=time.time(); bpy.ops.wm.read_factory_settings(use_empty=True); final=q=='final'; S=studio(*((1400,960) if final else (1000,686)),14 if final else 6); M['timber']=('stone',(96,72,50),(70,52,36),.9,0); M['glassc']=('glass',(44,66,78),(30,48,58),.06,0); kit.MATS[:]=list(M); mats=look(); [setattr(mats[k].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'],'default_value',v) for k,v in (('redl',5),('cyan',5),('lamp',4),('winlit',.42),('lit',2.2),('lantern',.35))]
    cs=VIEW
    if n=='orig': AREA[:]=-26,27,-35,27; AF=PP.AF; AF.W=os.path.dirname(os.path.abspath(__file__))+'/../perf/work/chpow/'; AF.put(S,'orig')
    else: P,cs=ALL[n](); finish(P,mats); print('BUILT',n,len(P.hi.faces),f'{time.time()-t:.0f}s',flush=True)
    ground(mats,lambda x,y:AREA[0]-2<x<AREA[1]+2 and AREA[2]-2<y<AREA[3]+2); volumes(S); n!='orig' and worn(S); S.view_settings.exposure=.95
    if os.environ.get('CAM'): e=[float(q) for q in os.environ['CAM'].split(',')]; cs=dict(zoom=(e[:3],e[3:6],e[6]))
    for v in views or ['hero']: shoot(S,*cs[v],os.path.join(out,f'{n}_{v}{"" if final else "_d"}.jpg')); print('SHOT',v,f'{time.time()-t:.0f}s',flush=True)
