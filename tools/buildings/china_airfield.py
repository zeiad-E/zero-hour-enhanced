"""The Chinese airfield, in the style of the approved command center, barracks and war factory. 8 jets instead of 4. A stone platform with a low battlemented wall, a mountain with two
tunnels and the Great Wall on it, a long tiled row with a three-roofed hall. Plan as in airfield.py: +x is where the jets take off to, the camera looks from -y; a MiG needs 36 x 23,
places are 33 wide. The original: 168 x 148 units, 74 high. NIGHT=1 draws it at night, CAM=x,y,z,ex,ey,ez,lens with the view "zoom" looks at one spot
blender -b --factory-startup --python china_airfield.py -- <a|orig> <out folder> <draft|final> [view...]"""
import sys, os; os.environ['THREADS']=str(min(2,int(os.environ.get('THREADS','2')))); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import airfield as A, china_factory as K_; from china_factory import *; import china_hq as H, industry; import bmesh; from mathutils import noise as NZ
from airfield import strip,spot,dot,guide,arrow,holdbar,papi,mast,bank,wash,beacon,bowser,tug,bombs,setarea,place,cams,head,AREA,WARM,NIGHT
M.update(lantern=('emit',(190,16,8),(190,16,8),.5,0),tile=('stone',(104,71,51),(76,53,39),.85,0),tile2=('stone',(130,90,64),(94,66,48),.8,0),tile3=('stone',(114,81,59),(84,60,44),.85,0),glass=('glass',(40,62,78),(28,46,60),.06,0),floor=('new',(150,141,122),(138,129,111),.9,0),inner=('dish',(168,160,142),(146,138,120),.9,0),cliff=('stone',(132,118,96),(88,76,60),.97,0),pine=('cloth',(52,66,34),(34,46,22),1,0)); kit.MATS[:]=list(M); H.FINE=.85
A.W=os.path.dirname(os.path.abspath(__file__))+'/../perf/work/chair/'; jet=lambda x,y,ang=-PI/2,z=G: A.jet('mig',x,y,ang,z)
def helix(P,x,y,z,ang):
    """the Helix with its two rotors standing still"""
    A.jet('helix',x,y,ang,z)
    with place(P,x,y,ang,z):
        for h,t0 in ((17.2,.35),(22.6,.9)):
            for k in range(3): t=t0+k*2*PI/3; d=V((math.cos(t),math.sin(t),0)); s=V((-d.y,d.x,0)); e=lambda r,w,q:d*r+s*w+V((0,0,h+1.5-r*r*.0011+q)); P.loft([[e(r,-w,0),e(r,w,0),e(r,w,.22),e(r,-w,.22)] for r,w in ((1.5,.5),(7,.95),(38,.95))],mat='dsteel',bevel=0)
# --- pieces
def posts(P,r,z0,z1,gap=8.5):
    for s in sides(r):
        L=length(s); n=max(2,round(L/gap)); a_,b_=V(s[0]),V(s[1]); [(cyl(P,*a_.lerp(b_,i/n),z0,.5,z1-z0,'red',seg=10),cyl(P,*a_.lerp(b_,i/n),z0,.8,.6,'lime2',seg=10)) for i in range(n)]; on(P,s,0,L,-.4,.4,z1-1.1,z1-.1,'wood',.05)
def tier(P,r,z,hi,h=10.4,rise=3.4,out=2.6,bay=5.2,top=True):
    """a storey with a balcony around it and a tiled roof over it; hi: where the roof ends above. Gives back the floor on top"""
    q=grow(r,-2.8); prism(P,r,z-.5,r,z+.1,'roof',0); band(P,r,-.9,.8,z-.7,z+.35,'lime2',.08); storey(P,q,z+.1,z+h,bay,3.1,2.6); posts(P,grow(r,-.5),z+.3,z+h); xrail(P,grow(r,-.3),z+.3,2.5); teamband(P,q,z+h-1.7); brackets(P,q,z+h+.4,3.3,gap=3.5,h=1.4,mat='wood'); t=z+h+1.2; tiled(P,grow(r,out),t,hi,t+rise,soffit='wood',up=1.3)
    if top: flat(P,hi,t+rise+.5,.7)
    return t+rise+.5
def crown(P,r,z,h=8.6,rise=8,ridge=.55,horn=True):
    """top storey under a big hipped roof with a blue ridge"""
    (x0,y0),_,(x1,y1),_=r; m=(y0+y1)/2; w=(x1-x0)/2*ridge; c=(x0+x1)/2; tier(P,r,z,rect(c-w,c+w,m-.1,m+.1),h,rise,4.4,top=False); t=z+h+1.2+rise; tube(P,[V((c-w-1,m,t+.2)),V((c+w+1,m,t+.2))],1.2,2.0,'team')
    if horn: [P.side([(c+k*w,t),(c+k*(w+3.6),t+.6),(c+k*(w+4.6),t+4.6),(c+k*(w+2),t+3.2),(c+k*w,t+2)],m-.8,m+.8,mat='tile2',bevel=.15) for k in (1,-1)]
    return t
def cdoor(P,c,y,h,shut,o=28):
    """blast door in two leaves, with the army's star"""
    for k in (1,-1):
        if shut: u0,u1=sorted((c+k*.1,c+k*o/2)); bx(P,u0,u1,y,y+1.3,G,h,'door',0); [bx(P,a_,a_+1,y-.45,y+.1,G+.4,h-.3,'green',.08) for a_ in (u0+.3,(u0+u1)/2-.5,u1-1.3)]; [bx(P,u0+.3,u1-.3,y-.5,y+.1,q,q+1,'green',.08) for q in (G+.5,h*.52,h-1.4)]; stripes(P,u0,u1,y-.55,G+.1,G+1.3)
        else: u0,u1=sorted((c+k*(o/2-2.4),c+k*o/2)); bx(P,u0,u1,y,y+3,G,h,'door',0); bx(P,u0-.1,u1+.1,y-.3,y+.1,G,h,'green',.08)
    shut and star(P,(c,y-.62,h*.56),(0,-1,0),(0,0,1),4.3,'white',.3)
def room(P,c,y0,y1,top,num,o=28):
    """inside of a hangar: light walls, blue line, lamps"""
    bx(P,c-o/2,c+o/2,y0,y1,G-.1,G+.1,'slab',0); bx(P,c-o/2-.6,c+o/2+.6,y1,y1+1,G,top,'inner',0); bx(P,c-o/2,c+o/2,y1-.4,y1+.1,6.6,7.5,'team',0); [bx(P,c+a_*8-2,c+a_*8+2,y1-.5,y1+.1,9.4,12.4,'lamp' if a_ else 'dsteel',0) for a_ in (-1,0,1)]; [bx(P,*sorted((c+k*o/2,c+k*(o/2+1))),y0,y1,G,top,'inner',0) for k in (1,-1)]; light(c,(y0+y1)/2,13,8000,WARM)
def plaque(P,c,y,z,n): bx(P,c-3.2,c+3.2,y-.5,y,z-2,z+2,'board',.06); [bx(P,c-3.4,c+3.4,y-.65,y,q,q+.3,'gold',0) for q in (z-2.1,z+1.8)]; text(str(n),(c,y-.56,z),3.1,'gold',(PI/2,0,0))
def hangar(P,n,doors,num,d=48,top=21,w=33,seed=1,eave=(7,7,4),hi=None):
    """row of n hangars: pillars of rough stone, plaster above the doors, one long tiled roof over the whole front. Along x from 0, front at y=0 looking to -y. Gives back the floor on its roof"""
    L=n*w; R=rect(-3,L+3,-1,d); [side(P,s,12,(12,top),seed+i,6.4) for i,s in enumerate(sides(R)) if i]; bx(P,-2,L+2,0,d-1,top-2.6,top+.4,'mortar',0); [bx(P,w*j-1.4,w*j+1.4,1,25,G,top-2,'inner',0) for j in range(1,n)]
    for j in range(n): c=w*(j+.5); room(P,c,0,24,top-2.4,num+j); cdoor(P,c,1,15.2,doors[j]=='c'); stripes(P,c-14,c+14,-2.0,15.3,16.3); plaque(P,c,-2.2,18.8,num+j); [walllamp(P,c+k*9,-2.0,17.6) for k in (1,-1)]
    bx(P,-3,L+3,-1.9,3,15.2,top+.2,'lime',.1); bx(P,-3.2,L+3.2,-2.3,-1.5,top-.9,top+.3,'team',.05); bx(P,-3.2,L+3.2,-2.2,-1.6,14.9,15.4,'wood',.05)
    for j in range(n+1): x=min(max(w*j,.6),L-.6); pillar(P,x-2.6,x+2.6,-5,2.4,16.4,seed+30+j,.6); stripes(P,x-2.5,x+2.5,-5.9,G+1.8,5.4)
    [bx(P,x-.55,x+.55,-5.4,-1.8,top-.2,top+.9,'wood',.06) for x in [L*(i+.5)/round(L/3.6) for i in range(round(L/3.6))]]; a_,b_,c_=eave; hi=hi or rect(1,L-1,3.4,d-3); tiled(P,[(-b_,-a_),(L+b_,-a_),(L+b_,d+c_),(-b_,d+c_)],top+1.8,hi,top+6.4,soffit='wood',up=1.3); flat(P,hi,top+7,.7); return top+7
def bastion(P,r,h,seed,b=3,wall=3.8,z0=G):
    """leaning block of rough stone with battlements"""
    u=grow(r,-b); prism(P,r,z0,u,h,'mortar',0); [rubble(P,q,seed=seed+i,h=2.9,L=(2.6,6.4),e=.7) for i,q in enumerate(walls(r,z0,u,h))]; band(P,r,0,1.3,z0,z0+2,'lime2',.2); band(P,u,-.6,1.2,h-1,h+.4,'lime2',.1); prism(P,grow(u,-.5),h-.5,grow(u,-.5),h+.5,'roof',0); wall and merlons(P,grow(u,.7),h+.3,w=3.8,gap=2,h=wall); return h+.5
def holes(P,r,h,b,zs,gap=9,skip=(),z0=G):
    u=grow(r,-b); [[embrasure(P,q,size(q)[0]*(i+.5)/n,z,3,3) for z in zs for n in (max(1,round(size(q)[0]/gap)),) for i in range(n)] for k,q in enumerate(walls(r,z0,u,h)) if k not in skip]
def deck8(P,x,y,z,r,radar_=True):
    """armoured ring, glass deck leaning out, flat roof with the search radar: the head of the command center"""
    O=lambda q:octa(x,y,q); U=O(r); prism(P,U,z,U,z+5,'mortar',0); [[plate(P,q,i/3+.006,(i+1)/3-.006,j/2+.012,(j+1)/2-.012,-.2,.4,'armour',.05) for i in range(3) for j in range(2)] for q in walls(U,z,U,z+5)]; band(P,U,-.5,1.7,z+4.6,z+5.7,'lime2',.08); xrail(P,O(r+1.6),z+5.6,1.6,'dsteel'); a_,b_=O(r-.3),O(r+2.4); u,v=z+5.6,z+12.4; prism(P,a_,u,b_,v,'glassc',0)
    for i in range(8): j=(i+1)%8; bar(P,(*a_[i],u),(*b_[i],v),.42,'armour'); [bar(P,(*V(a_[i]).lerp(V(a_[j]),q),u),(*V(b_[i]).lerp(V(b_[j]),q),v),.17,'dsteel') for q in (.25,.5,.75)]
    E=O(r+4.4); prism(P,O(r+2.8),v-.1,E,v+1,'lime2',.1); prism(P,E,v+1,E,v+2,'armour',.08); band(P,E,-.3,.3,v+1.9,v+3.1,'team',.06); prism(P,O(r+4),v+1.9,O(r+4),v+2.3,'roof',0); xrail(P,O(r+3.7),v+2.3,2.0,'dsteel'); t=v+2.3; [whip(P,x+k*(r+2),y+q,t,h) for k,q,h in ((1,3,17),(-1,-3,13),(-.9,4,20))]; clutter(P,[(x+r*.75,y-r*.8),(x-r*.8,y-r*.75),(x-r*.3,y+r)],t,7)
    if radar_: cyl(P,x,y,t,3.6,1,'conc',seg=32); radar(P,x,y,t+.9,.3,17,8.6)
    beacon(P,x+r*.9,y-r*.95,t); return t
def pagoda(P,x,y,ap,z0,foot,n,seed=1,h=8.2,rise=4.4,shrink=1.25,deck=True):
    """eight-sided tower: foot of rough stone, n storeys with balconies and tiled roofs, the glass deck of the controllers on top"""
    O=lambda q:octa(x,y,q); lo,hi=O(ap+3.2),O(ap+1); prism(P,lo,z0,hi,foot,'mortar',0); W=walls(lo,z0,hi,foot); [rubble(P,q,seed=seed+k) for k,q in enumerate(W)]; foot-z0>9 and [embrasure(P,q,size(q)[0]*u,(foot-z0)*.5,2.6,2.4) for q in W for u in (.3,.7)]; band(P,hi,-1,1.1,foot-.8,foot+.3,'lime2',.1); z=foot; r=ap
    for k in range(n): storey(P,O(r-2.3),z,z+h,4.0,2.7,1.7); prism(P,O(r),z-.2,O(r),z+.25,'wood',0); gallery(P,O(r-.3),z+.2,z+h,3); xrail(P,O(r),z+.2,2.4); brackets(P,O(r-2.2),z+h+.4,3.2,gap=2.6,h=1.3,mat='wood'); t=z+h+1; r2=r-shrink; tiled(P,O(r+4.2),t,O(r2-1.4),t+rise,soffit='wood',up=1.3); k%2==0 and teamband(P,O(r-2.3),z+h-1.5); z=t+rise+.2; r=r2; band(P,O(r),-1.6,.3,z-1.1,z+.1,'lime2',.06)
    return deck8(P,x,y,z-.1,r-.4) if deck else z
def ball(P,x,y,z,r): cyl(P,x,y,z,r*.72,2.6,'conc',seg=40); cyl(P,x,y,z+2.4,r*.84,.8,'steel',seg=40); rail(P,[(x+r*.82*math.cos(t),y+r*.82*math.sin(t),z+3.1) for t in (2*PI*k/16 for k in range(17))],2.2); radome(P,(x,y,z+r*.78),r); beacon(P,x,y,z+r*1.77)
def bigdish(P,x,y,z,r,h=7): bx(P,x-4.6,x+4.6,y-4.2,y+4.2,z-.2,z+2.4,'conc',.15); lattice(P,x,y,z+2.3,h,3.2,2.2,2,'armour',.34); bx(P,x-2.6,x+2.6,y-2,y+2,z+h+2.2,z+h+6.4,'armour',.15); dish(P,(x,y-3.4,z+h+6),r,(.22,-.76,.60))
def hpad(P,x,y,z,r):
    """landing place for the Helix"""
    o=lambda q:octa(x,y,q); prism(P,o(r),z-.2,o(r),z+1.2,'lime2',.15); prism(P,o(r-.7),z+1.1,o(r-.7),z+1.35,'run',0); t=z+1.35; ringmark(P,(x,y,t),r*.80,.9,'painty'); ringmark(P,(x,y,t),r*.50,.6,'paint'); star(P,(x,y,t),(0,0,1),(0,1,0),r*.42,'paint',.06); [cyl(P,*V(a_).lerp(V(b_),u),t-.1,.4,.6,'lamp',seg=10) for a_,b_ in sides(o(r-.5)) for u in (.25,.75)]; return t
def edge(P,x0,x1,y0,y1,step=12): [dot(P,x,y,'cyan',.55) for x,y in [(x,y0) for x in range(x0,x1,step)]+[(x1,y) for y in range(y0+8,y1,step)]]
def row(P,X,y,T,lane,RY,sx,num,face=-PI/2,side_=1):
    """the places of one row, their lines to the taxiway, arrows and numbers; lane: where the taxiway turns to the runways"""
    for k,x in enumerate(X): spot(P,x,y,face,17); guide(P,[(x,y-25),(x,T)],5); text(str(num+k),(x+9.5*side_,y-15,G+.12),6,'painty')
    guide(P,[(max(X)+14,T),(lane,T),(lane,RY[0]),(sx,RY[0])]); [guide(P,[(lane,y_),(sx,y_)],4.5) for y_ in RY[1:]]; [arrow(P,(a_+b_)/2,T+4.4,PI) for a_,b_ in zip(X[::2],X[1::2])]; [holdbar(P,sx-.5,y_-11,y_+11) for y_ in RY]
def hull(P,c,pts):
    """angular block of rock around a cloud of points"""
    t=bmesh.new(); [t.verts.new(p) for p in pts]; bmesh.ops.convex_hull(t,input=t.verts); bmesh.ops.delete(t,geom=[v for v in t.verts if not v.link_faces],context='VERTS'); t.verts.ensure_lookup_table(); ix={v:i for i,v in enumerate(t.verts)}; P.add([tuple(v.co+V(c)) for v in t.verts],[[ix[v] for v in f.verts] for f in t.faces],mat='cliff',bevel=.3); t.free()
def cliff(P,x0,x1,y0,y1,h,w0,w1,yw,seed=5):
    """mountain of broken rock on the ground x0..x1, y0..y1; h(x): its height; between w0 and w1 its front is open at yw (there stands the wall with the tunnels)"""
    rnd=random.Random(seed); nz=lambda *p:NZ.noise(V(p)); st=2.2; nx,ny=round((x1-x0)/st),round((y1-y0)/st)
    def z(x,y):
        d=min(x-x0,x1-x,y1-y,99 if w0-1<x<w1+1 else y-y0)+2.2*nz(x/11,y/11,3)+1.1*nz(x/4,y/4,9); t=max(0,min(1,d/11)); q=h(x)*(1-(1-t)**2.4)+1.6*nz(x/8,y/8,1)*t; l=6.5; k=math.floor(q/l); f=q/l-k; return max(0,(k+min(1,f*f*1.6))*l)      # steep steps, as broken layers
    ys=lambda x,j:(yw if w0-1<x<w1+1 else y0)+((y1-(yw if w0-1<x<w1+1 else y0))*j/ny); X=[x0+(x1-x0)*i/nx for i in range(nx+1)]; P.add([(x,ys(x,j),z(x,ys(x,j))) for j in range(ny+1) for x in X],[[j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i] for j in range(ny) for i in range(nx)],mat='cliff',bevel=0)
    for _ in range(5200):
        x,y=rnd.uniform(x0+2,x1-2),rnd.uniform(y0+1.5,y1-1.5)
        if w0-3<x<w1+3 and y<yw+22:
            x,y=w1+rnd.uniform(.8,3.5),rnd.uniform(y0+1,yw-10)          # the end beside the wall with the tunnels
            if rnd.random()>.12: continue
            c=(x,y,z(w1+2.5,y)*rnd.uniform(.02,1)); hull(P,c,[(i*rnd.uniform(1,2),j*rnd.uniform(1.6,3.4),w*rnd.uniform(1.8,4)) for i in (-1,1) for j in (-1,1) for w in (-1,0,1)]); continue
        q=z(x,y); g=V((z(x+1.5,y)-z(x-1.5,y),z(x,y+1.5)-z(x,y-1.5)))/3
        if q<1 or g.length<.9: continue
        o=-g.normalized(); t=V((-o.y,o.x)); a_=rnd.uniform(1.6,3.9); b_=rnd.uniform(1.2,2.2); c_=rnd.uniform(1.8,5.2); k=rnd.uniform(-.25,.25); hull(P,(x,y,min(q,q*rnd.uniform(.75,1.05))),[(*(t*(i*a_*rnd.uniform(.7,1.1)+k*w*c_)+o*(j*b_*rnd.uniform(.7,1.1)-w*.5)),w*c_*rnd.uniform(.75,1.1)) for i in (-1,1) for j in (-1,1) for w in (-1,-.1,1)])
def boulders(P,pts,seed=2):
    rnd=random.Random(seed)
    for x,y,r in pts: n=9; a0=rnd.random()*6; P.loft([[(x+r*q*math.cos(a0+2*PI*i/n)*rnd.uniform(.84,1.16),y+r*q*math.sin(a0+2*PI*i/n)*rnd.uniform(.84,1.16),G-.4+z*r*rnd.uniform(.9,1.1)) for i in range(n)] for q,z in ((.94,0),(1.06,.42),(.84,.9),(.40,1.16))],mat='cliff',bevel=.25)
def pine(P,x,y,z,h=9,seed=1):
    """old mountain pine: crooked trunk, flat cushions of needles"""
    rnd=random.Random(seed+int(x*7+y)); p=[V((x,y,z-2))]; [p.append(p[-1]+V((rnd.uniform(-.8,1.0),rnd.uniform(-.7,.7),(h+2)/4))) for _ in range(4)]; path(P,p,.42,'timber',7)
    for k,(i,r) in enumerate(((2,3.6),(3,4.0),(3,3.0),(4,3.2))): c=p[i]+V((rnd.uniform(-2.2,2.2),rnd.uniform(-1.8,1.8),rnd.uniform(-.4,.6))); n=14; P.loft([[c+V((math.cos(t)*r*q*rnd.uniform(.78,1.2),math.sin(t)*r*q*rnd.uniform(.78,1.2),w*r*.3+rnd.uniform(-.25,.25))) for t in (2*PI*j/n for j in range(n))] for q,w in ((.35,-.5),(.95,-.2),(1,.15),(.7,.75),(.2,1.1))],mat='pine',bevel=0,smooth=False)
def gwall(P,a_,b_,z0,h,seed,T=4.4):
    """a piece of the Great Wall: rough stone on both faces, battlements on both sides; a_ to b_, stands on z0"""
    s=(a_,b_); A_,B_=V((*a_,0)),V((*b_,0)); L=length(s); d=(B_-A_)/L; o=V((d.y,-d.x,0)); f=lambda p,z:(p.x,p.y,z); I,J=A_-o*T,B_-o*T; on(P,s,.05,L-.05,-T+.1,-.1,z0,h,'mortar',0); rubble(P,(f(A_,z0),f(B_,z0),f(B_,h),f(A_,h)),seed=seed,h=2.5,L=(2,5)); rubble(P,(f(J,z0),f(I,z0),f(I,h),f(J,h)),seed=seed+1,h=2.5,L=(2,5)); on(P,s,-.2,L+.2,-T-.4,.7,h,h+.7,'lime2',.08); n=max(1,round(L/4.3)); w=L/n; 
    for e0,e1 in ((-.8,.5),(-T-.3,-T+.8)): on(P,s,0,L,e0,e1,h+.6,h+1.6,'stone2',.06); [(on(P,s,w*(i+.17),w*(i+.83),e0,e1,h+1.5,h+3.6,('stone','stone3')[i%2],.1),on(P,s,w*(i+.17)-.15,w*(i+.83)+.15,e0-.15,e1+.15,h+3.6,h+4.0,'lime2',.05)) for i in range(n)]
def tunnels(P,X,w0,w1,f0,h,num,doors,seed=700):
    """wall of rough stone in front of a mountain, with arched hangars at X; front at y=f0 looking to -y, battlements on top"""
    aw,ah,z_=14,17.5,10.5; ar=lambda z:aw if z<z_ else aw*math.sqrt(max(0,1-((z-z_)/(ah-z_))**2)); W=w1-w0; ed=[w0]+[(p+q)/2 for p,q in zip(X,X[1:])]+[w1]
    for k,c in enumerate(X):
        e0,e1=ed[k],ed[k+1]; stones(P,((e0,f0,G),(e1,f0,G),(e1,f0+2,h),(e0,f0+2,h)),2.8,5.4,lambda h0,h1,c=c,e0=e0:(c-e0-ar((h0+h1)/2+1),c-e0+ar((h0+h1)/2+1)) if h0<ah-1 else None,seed=seed+k,e=.5); arc_=[(c+aw*math.cos(t),z_+(ah-z_)*math.sin(t)) for t in (PI*i/24 for i in range(25))]; P.side([(c+aw,h-.2),(c-aw,h-.2)]+arc_[::-1],f0+2,f0+30,mat='mortar',bevel=0); bx(P,e0,c-aw,f0+2,f0+12,G,h-.2,'mortar',0); bx(P,c+aw,e1,f0+2,f0+12,G,h-.2,'mortar',0)
        P.side([(c+(aw+2)*math.cos(t),z_+(ah-z_+2)*math.sin(t)) for t in (PI*i/24 for i in range(25))]+arc_[::-1],f0-.6,f0+4,mat='lime2',bevel=.1); [bx(P,*sorted((c+s*aw,c+s*(aw+2))),f0-1.1,f0+4,G,z_,'lime2',.12) for s in (1,-1)]; [stripes(P,*sorted((c+s*aw,c+s*(aw+2))),f0-1.15,G+.4,6.4,n=2) for s in (1,-1)]
        room(P,c,f0+2,f0+28,ah-.4,num+k); cdoor(P,c,f0+5,ah-.3,doors[k]=='c'); plaque(P,c,f0+.9,21.6,num+k); [walllamp(P,c+s*9,f0+.9,20.4) for s in (1,-1)]
    bx(P,w0,w1,f0+1.6,f0+14,h-.6,h+.3,'roof',0); bx(P,w0-.3,w1+.3,f0+.8,f0+2.6,h-.9,h+.3,'lime2',.1); s=((w0,f0+1.2),(w1,f0+1.2)); n=round(W/5.8); on(P,s,0,W,-.9,.4,h+.2,h+1.7,'stone3',.05); [(on(P,s,W*(i+.16)/n,W*(i+.84)/n,-.95,.45,h+1.6,h+3.8,'stone3',.08),on(P,s,W*(i+.16)/n-.15,W*(i+.84)/n+.15,-1.1,.6,h+3.8,h+4.25,'lime2',.05)) for i in range(n)]; bx(P,w0,w1,f0+.3,f0+1.2,h-2.6,h-1.1,'team',.05)
LIFT=7.0        # the airfield stands this high over the ground
def terrace(P,x0,x1,y0,y1):
    """stone platform under the whole airfield: leaning walls of rough stone, a projecting rim with water spouts, as under the old palaces"""
    hi=rect(x0,x1,y0,y1); lo=grow(hi,2.6); z0=G-LIFT-1; prism(P,grow(lo,-.3),z0,grow(hi,-.3),G-.6,'mortar',0); [rubble(P,q,seed=1100+i,h=2.5,L=(2.6,6.2),e=.6) for i,q in enumerate(walls(lo,z0,hi,G-1.4))]; band(P,grow(lo,-.2),0,1.6,z0,z0+2.2,'lime2',.2); band(P,hi,-1.5,1.3,G-1.5,G+.25,'lime2',.12)
    for s in sides(hi): L=length(s); n=round(L/13); [(on(P,s,L*(i+.5)/n-.55,L*(i+.5)/n+.55,0,3.0,G-2.5,G-1.5,'lime',.18),on(P,s,L*(i+.5)/n-.75,L*(i+.5)/n+.75,2.3,3.3,G-2.9,G-1.3,'lime',.25)) for i in range(n)]
def lantern(P,x,y,z,r=1.35):
    """red silk lantern, z: where it hangs"""
    beam(P,(x,y,z),(x,y,z-1),.08,'dsteel',5); P.lathe((x,y,z-1),(0,0,-1),[(0,r*.5),(.25,r*.55)],12,mat='gold'); P.lathe((x,y,z-1.2),(0,0,-1),[(r*1.5*(1-math.cos(t))/2,max(.02,r*math.sin(t))*.72+r*.28) for t in (PI*i/8 for i in range(9))],14,mat='lantern'); P.lathe((x,y,z-1.2-r*1.5),(0,0,-1),[(0,r*.55),(.25,r*.5)],12,mat='gold'); beam(P,(x,y,z-1.4-r*1.5),(x,y,z-2.8-r*1.5),.16,'gold',6)
def parap(P,a_,b_,seed,ends=(1,1)):
    """the low wall on the edge of the platform: rough stone, small battlements, every 22 units a post with a lamp under a tiled cap. Outside is on the right of a_->b_"""
    s=(a_,b_); A_,B_=V((*a_,0)),V((*b_,0)); L=length(s); d=(B_-A_)/L; o=V((d.y,-d.x,0)); h=G+2.5; f=lambda p,z:(p.x,p.y,z); I,J=A_-o*1.8,B_-o*1.8; on(P,s,.05,L-.05,-1.7,-.1,G,h,'mortar',0); rubble(P,(f(A_,G),f(B_,G),f(B_,h),f(A_,h)),seed=seed,h=1.3,L=(1.6,3.8),e=.3); rubble(P,(f(J,G),f(I,G),f(I,h),f(J,h)),seed=seed+1,h=1.3,L=(1.6,3.8),e=.3); on(P,s,0,L,-2.1,.4,h-.1,h+.4,'lime2',.06)
    m=max(1,round(L/22)); P_s=[L*i/m for i in range(m+1)]; n=max(1,round(L/3.7)); w=L/n; [(on(P,s,w*(i+.2),w*(i+.8),-1.5,-.2,h+.3,h+1.9,('stone3','stone')[i%2],.1),on(P,s,w*(i+.2)-.15,w*(i+.8)+.15,-1.7,0,h+1.9,h+2.25,'lime2',.05)) for i in range(n) if min(abs(w*(i+.5)-q) for q in P_s)>2.4]
    for i,q in enumerate(P_s):
        if (i==0 and not ends[0]) or (i==m and not ends[1]): continue
        c=A_+d*q-o*.9; r=lambda e:rect(c.x-e,c.x+e,c.y-e,c.y+e); prism(P,r(1.9),G-.1,r(1.7),h+2.6,'lime',.12); prism(P,r(2.2),h+2.5,r(2.2),h+3.1,'lime2',.1); prism(P,r(1.2),h+3.1,r(1.2),h+5,'lamp',0); [bar(P,(c.x+k*1.25,c.y+j*1.25,h+3),(c.x+k*1.25,c.y+j*1.25,h+5.1),.28,'wood') for k in (1,-1) for j in (1,-1)]; P.loft([[(*p,z) for p in r(e)] for e,z in ((2.5,h+5),(2.4,h+5.35),(1.1,h+6.1),(.2,h+7))],mat='tile2',bevel=.08)
def pailou(P,c,y,w=12):
    """gate of honour over the stairs: four red posts on stone drums, carved beams in blue and gold, three tiled roofs, the sign and two lanterns"""
    X=(c-w,c-w*.42,c+w*.42,c+w); T=(14.5,20.5,20.5,14.5)
    for x,t in zip(X,T): bx(P,x-1.3,x+1.3,y-2.6,y+2.6,G,G+2.6,'lime2',.25); cyl(P,x,y,G+2.4,.95,t-3.4,'red',seg=16); [cyl(P,x,y,q,1.1,.35,'gold',seg=16) for q in (G+3,t-2.2)]
    for x0,x1,t in ((X[0],X[1],14.5),(X[1],X[2],20.5),(X[2],X[3],14.5)):
        bx(P,x0,x1,y-.6,y+.6,t-2.4,t-.9,'team',.08); bx(P,x0,x1,y-.75,y+.75,t-2.7,t-2.3,'gold',0); bx(P,x0,x1,y-.5,y+.5,t-6.0,t-5.0,'red',.08); bx(P,x0+.3,x1-.3,y-.3,y+.3,t-5,t-2.7,'board',0); e=1.6; brackets(P,rect(x0,x1,y-.7,y+.7),t-.2,1.7,gap=1.9,h=1.0,mat='wood'); tiled(P,rect(x0-e,x1+e,y-3.4,y+3.4),t+.9,rect(x0+1,x1-1,y-.1,y+.1),t+3.9,soffit='wood',up=.9); tube(P,[V((x0+.7,y,t+4)),V((x1-.7,y,t+4))],.45,.8,'tile2')
    text('中国空军',(c,y-.36,16.7),2.1,'gold',(PI/2,0,0)); [star(P,((a_+b_)/2,y-.36,10.7),(0,-1,0),(0,0,1),.95,'gold',.05) for a_,b_ in ((X[0],X[1]),(X[2],X[3]))]; [lantern(P,(a_+b_)/2,y-.2,8.6,1.1) for a_,b_ in ((X[0],X[1]),(X[2],X[3]))]
def stairs(P,c,y,w=9,n=9):
    """flight of steps down from the platform with a carved ramp in the middle"""
    d,r=1.25,LIFT/n; z0=G-LIFT-1
    for i in range(n): [bx(P,*sorted((c+k*2.9,c+k*w)),y-d*(i+1),y+.2,z0,G-r*(i+1)+.12,'lime2',.08) for k in (1,-1)]
    P.loft([[(c+k*3,y+.1,G+.1),(c+k*3,y-d*n,G-LIFT+.3),(c+k*3,y-d*n,z0),(c+k*3,y+.1,z0)] for k in (-1,1)],mat='lime',bevel=.1); a_=V((0,-d*n,-LIFT)).normalized(); nrm=V((0,-LIFT,d*n)).normalized(); [star(P,V((c,y-d*n*t,G-LIFT*t+.25)),nrm,-a_,1.7,'gold',.12) for t in (.28,.72)]
    [P.loft([[(c+k*w,y+.1,G+1.9),(c+k*w,y-d*n-.6,G-LIFT+2.2),(c+k*w,y-d*n-.6,z0),(c+k*w,y+.1,z0)],[(c+k*(w+1.6),y+.1,G+1.9),(c+k*(w+1.6),y-d*n-.6,G-LIFT+2.2),(c+k*(w+1.6),y-d*n-.6,z0),(c+k*(w+1.6),y+.1,z0)]],mat='stone3',bevel=.15) for k in (1,-1)]; [bx(P,c+k*(w+.8)-1.3,c+k*(w+.8)+1.3,y-d*n-1.6,y-d*n+1,z0,G-LIFT+4,'lime',.2) for k in (1,-1)]
def windows(m,part=.5,w=5.2,power=1.5,col=(1,.56,.22,1)):
    """light behind a part of the windows, for the night"""
    N=m.node_tree.nodes; K=m.node_tree.links; B=N['Principled BSDF']; g=N.new('ShaderNodeNewGeometry'); q=N.new('ShaderNodeVectorMath'); q.operation='SNAP'; q.inputs[1].default_value=(w,w,w*2); r=N.new('ShaderNodeTexWhiteNoise'); c=N.new('ShaderNodeMath'); c.operation='LESS_THAN'; c.inputs[1].default_value=part; x=N.new('ShaderNodeMath'); x.operation='MULTIPLY'; x.inputs[1].default_value=power
    K.new(g.outputs['Position'],q.inputs[0]); K.new(q.outputs[0],r.inputs['Vector']); K.new(r.outputs['Value'],c.inputs[0]); K.new(c.outputs[0],x.inputs[0]); K.new(x.outputs[0],B.inputs['Emission Strength']); B.inputs['Emission Color'].default_value=col
def pennant(P,x,y,z,h=15):
    """narrow army banner on a pole"""
    beam(P,(x,y,z),(x,y,z+h),.2,'wood',8); P.lathe((x,y,z+h),(0,0,1),[(0,.15),(.3,.42),(.7,.3),(1.5,.03)],10,mat='gold'); cloth(P,((x+.1,y),(x+3.9,y)),1.9,z+h-9.4,z+h-.6,3.4,0)
def a():
    """The Great Wall airfield: stone platform with a low battlemented wall and a gate of honour, hangars 1 and 2 as tunnels in a rocky mountain with the pagoda of the controllers on
    its peak and the Great Wall climbing up to it, hangars 3 to 8 under one long tiled roof with a three-roofed hall above and the radar ball on a fortress tower"""
    P=Camp(); E_=(-136,128,-92,92); setarea(P,*E_); terrace(P,*E_); R=(-70,-39); [strip(P,-28,127,y,27,y==R[0]) for y in R]
    # the mountain with two tunnels; here x runs along the world's y, y to the back of the mountain
    S=lambda x,a_,b_:(lambda t:t*t*(3-2*t))(max(0,min(1,(x-a_)/(b_-a_)))); hgt=lambda x:29+15*S(x,66,106)-9*S(x,146,176)
    with place(P,-101,-87,PI/2):
        cliff(P,-1,178,-14,34,hgt,-1,71,13); gwall(P,(-4,33.5),(-4,1),G,26.5,840); gwall(P,(-4,1.2),(1.5,1.2),G,26.5,842); tunnels(P,[17,51],-4,71,0,25,1,'oc'); bank(P,34,1.4,29.2)
        for i,(p0,p1,t_) in enumerate((((70,3),(80,1.5),33),((80,1.5),(90,1.5),39),((90,1.5),(99,3),45),((99,3),(112,7),50),((143,7),(154,8),47),((154,8),(165,11),42),((165,11),(175,18),38))): gwall(P,p0,p1,t_-17,t_,820+2*i)
        boulders(P,[(77,-15.5,2.6),(84,-16.5,1.7),(114,-16,2.4),(119,-15,3.2)]); [pine(P,x,y,hgt(x)-.5,q,i) for i,(x,y,q) in enumerate(((52,24,9),(62,20,7),(76,16,8),(84,24,10),(96,22,8),(152,22,9),(164,24,8),(58,29,8),(103,-7,7)))]
        prism(P,rect(17,40,12,33),20,rect(18.5,38.5,13.5,31.5),36,'mortar',0); z=bastion(P,rect(17,40,12,33),37,800,1.6,wall=3,z0=24); holes(P,rect(17,40,12,33),37,1.6,(6,),7,z0=24); watch(P,4,24,47,(1,-.3),880,5.6,G=22)
        with place(P,98,-15): [pillar(P,*sorted((k*8.4,k*13)),-3,8,17,600+k,1) for k in (1,-1)]; bx(P,-8.6,8.6,0,9,12.4,18,'lime',.1); bx(P,-8.6,8.6,2.4,3.4,G,13,'mortar',0); gate(P,-8.3,8.3,2.2,G+.1,12.4,'green'); sign(P,0,0,13.4,15,3.4,'空军指挥所',2.4); tiled(P,rect(-15.6,15.6,-6,8),18.8,rect(-9,9,2,4),23,soffit='wood',up=1.1); [lantern(P,k*7,-2.6,16.4) for k in (1,-1)]
    bigdish(P,-123.5,-58.5,z,12.5,4); pagoda(P,-110,40,14,30,50,3,560)
    # the long row
    with place(P,-76,42):
        Z=hangar(P,6,'oocooc',3,48,21,seed=11); z2=tier(P,rect(3,195,6,44),Z,rect(8,190,11,41)); [bank(P,33*j,-3,Z+1.0) for j in range(1,6)]; [lantern(P,33*j,-6.6,21.2,1.5) for j in range(7)]; c=103
        t=tier(P,rect(c-40,c+40,11.5,41),z2,rect(c-35,c+35,16,37.5),11,3.8,3); t=tier(P,rect(c-34,c+34,16.6,37),t,rect(c-29,c+29,21,33.6),9.6,3.8,3); crown(P,rect(c-27,c+27,20.4,34.6),t,8.6,9.5); emblem(P,(c,19.0,t+5.4),(0,-1,.05),4.6); sign(P,c,13.2,z2+2.8,38,5.2,'长城空军基地',4.4); [cloth(P,((x-3,13.6),(x+3,13.6)),3,z2+1.6,z2+9.4,4.6,1.6) for x in (c-27,c+27)]
        H_=hpad(P,30,26,z2,17); r=rect(158,190,10,41); z=bastion(P,r,z2+17,540,2.2,z0=z2-.5); holes(P,r,z2+17,2.2,(8,),9,z0=z2-.5); teamband(P,grow(r,-2),z2+13.4); ball(P,174,25.5,z,14); clutter(P,[(149,18),(149,27),(150,35),(57,36)],z2+.1,9); [whip(P,x,39,z2,q) for x,q in ((146,20),(61,16))]; [cloth(P,((x-3,8.8),(x+3,8.8)),3,Z+1.4,Z+8.6,4.4,3.0) for x in (30,c-16,c+16,174)]
        [cloth(P,((x+3,48),(x-3,48)),3,6,19,4.8,1.2) for x in (16.5,66,132,181.5)]; emblem(P,(99,49.0,13),(0,1,0),4.2)
    helix(P,-46,68,H_,-2.2)
    # edge of the platform
    parap(P,(-100,-91),(-58.5,-91),1200,(0,1)); parap(P,(-31.5,-91),(127,-91),1204); parap(P,(127,-91),(127,-85.5),1208,(0,0)); parap(P,(127,-23.5),(127,33),1210); stairs(P,-45,-92.2); pailou(P,-45,-90)
    [bx(P,126.6,128.2,y,y+2,G,G+.75,'yel' if i%2 else 'dsteel',.08) for i,y in enumerate(range(-85,-24,2))]; [pillar(P,123.6,128.4,y-2.4,y+2.4,9,1300+k,.5) for k,y in enumerate((-87.5,-21))]
    [pennant(P,x,-89.6,G+2.6) for x in (-74,-64,-26,-16)]; [pennant(P,125.4,y,G+2.6) for y in (-10,12)]
    # ground marks, lights, things lying about
    row(P,[-59.5+33*k for k in range(6)],18,-16.5,-42,R,-31,3); [spot(P,-76,y,0,14) for y in R]; [guide(P,[(-62,y),(-44,y)],4.5) for y in R]; [text(str(k+1),(-86,y+9,G+.12),6,'painty') for k,y in enumerate(R)]; papi(P,-10,-87.3); edge(P,-24,124,-87,30)
    [mast(P,x,y,to,h) for x,y,to,h in ((123,29,(72,-24),46),(-66,-87,(-18,-44),42))]; flagpole(P,-82,-19,G,42); bowser(P,117,24,1.9); tug(P,22,24,.9); bombs(P,53,32,1.57); bombs(P,59,32,1.57); crates(P,118,3,G,3); [barrel(P,x,y,G,m) for x,y,m in ((122.5,10,'green'),(120,12,'rust'),(122.6,13.5,'green'))]
    [jet(x,y,t) for x,y,t in ((-76,R[0],0),(-59.5,17,-PI/2),(-26.5,17,-PI/2),(39.5,17,-PI/2),(72.5,17,-PI/2),(20,R[1],0))]
    cs=cams((-2,-4),1.19,30); cs['back']=cams((0,10),1.24,18)['back']; cs['close']=((-46,-58,12),(24,-222,98),48); return P,cs,R
ALL=dict(a=a)
if __name__=='__main__':
    import time; n,out,q,*views=sys.argv[sys.argv.index('--')+1:]; t=time.time(); bpy.ops.wm.read_factory_settings(use_empty=True); final=q=='final'; S=studio(*((1400,880) if final else (1000,625)),14 if final else 5); M['timber']=('stone',(96,72,50),(70,52,36),.9,0); M['glassc']=('glass',(44,66,78),(30,48,58),.06,0); kit.MATS[:]=list(M); mats=look(); [setattr(mats[k].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'],'default_value',v) for k,v in (('redl',9 if NIGHT else 5),('cyan',8 if NIGHT else 4),('grn',7 if NIGHT else 4),('lamp',14 if NIGHT else 4),('winlit',1.5 if NIGHT else .42),('lit',2.2),('lantern',1.6 if NIGHT else .35))]; mats['lantern'].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.32,.012,.006,1)
    if n=='orig': AREA[:]=-85,83,-71,77; cs=cams((-2,-4),1.19,30); A.put(S,'airfield'); [jet(x,y,a_,.3) for x,y,a_ in ((-19,-49.6,0),(-19,-19.9,0),(-13.5,43,-PI/2),(-19,9.7,0))]; R=(-500,-400)
    else: P,cs,R=ALL[n](); finish(P,mats); print('BUILT',n,len(P.hi.faces),f'{time.time()-t:.0f}s',flush=True)
    if NIGHT: windows(mats['glass']); windows(mats['glassc'],1,power=.5,col=(.35,.75,1,1))
    ground(mats,lambda x,y:AREA[0]-5<x<AREA[1]+5 and AREA[2]-5<y<AREA[3]+5 or -60<x<-30 and -108<y<0)
    if n!='orig':
        for o in S.objects: o.location.z-=LIFT*(o.name.startswith(('Plane','stones')))
    [A.put(S,*j) for j in A.JETS]; A.asphalt(mats,R); volumes(S)
    keep=[m for m in bpy.data.materials if m.name in ('run','rune','paint','painty','floor','inner','glassc','cabin','glassb') or m.name.startswith('o_')]; names=[m.name for m in keep]; [setattr(m,'name','black.'+m.name) for m in keep]; worn(S); [setattr(m,'name',k) for m,k in zip(keep,names)]; S.view_settings.exposure=1.06; A.lights(S)
    if os.environ.get('CAM'): e=[float(q) for q in os.environ['CAM'].split(',')]; cs=dict(zoom=(e[:3],e[3:6],e[6]))
    for v in views or [*cs]: shoot(S,*cs[v],os.path.join(out,f'{n}_{v}{"_night" if NIGHT else ""}{"" if final else "_d"}.jpg')); print('SHOT',v,f'{time.time()-t:.0f}s',flush=True)
