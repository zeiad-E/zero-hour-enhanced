"""The game's version of the American airfield (design A of airfield.py, 8 jets): a light model with all the detail painted into one picture.
-> <out>_<state>.npz, see lowkit.py; exportair.py makes the game's files. Design place = place in the game, moved by 4 along x"""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import lowkit; from lowkit import *; import barracks as B, airfield as A; from contextlib import contextmanager
PI=math.pi; B.DMG=DMG; real.text=text; ALL=(0,0,-999); DOTS=[]; NEW=A.Camp
M.update(glassb=('glass',(70,108,136),(50,82,106),.05,0),cabin=('glass',(84,128,158),(64,104,134),.05,0)); kit.MATS[:]=list(M)
# the dome that loses panels comes from the command center
s_=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'gameb.py'),encoding='utf8').read(); exec(s_[s_.index('def shell('):s_.index('hq.radome=radome_')])
# what the game's version leaves out or has as shapes of its own; what would stand in the way of the jets stands elsewhere
[setattr(A,k,none) for k in ('rail','flagpole','whip','light','entry','bags','jet')]; A.text=text; A.radome=radome_; A.Camp=lambda:P
_h,_d,_b,_m,_c,_l=A.hall,A.dot,A.bowser,A.bombs,A.crates,A.leaf
def hall_(P,n,w,d,top,doors,*a,**k): A.leaf=none; k['deep']=d-6; r=_h(P,n,w,d,top,'o'*n,*a,**k); A.leaf=_l; return r      # the doors are parts that move; every hangar is open behind them and deep enough for a jet (40 long)
def crates_(P,x,y,z,s):
    with A.place(P,-79.5,6,PI/2): _c(P,0,0,z,s)
A.hall=hall_; A.crates=crates_; A.dot=lambda P,x,y,mat,r=.62:(DOTS.append((x,y,mat)),_d(P,x,y,mat,r)); A.bowser=lambda P,x,y,a:_b(P,123.2,26,PI/2); A.bombs=lambda P,x,y,a:_m(P,56,30,PI/2) if x<56 else None
A.a(); P.g='door'
with A.place(P,0,-400): _l(P,-13.9,-.12,0,15.5); _l(P,.12,13.9,0,15.5)
# --- light model
@contextmanager
def at_(x,y,ang=0):
    """like place, for the light model"""
    n={g:len(p.lo.verts) for g,p in LO.items()}; L=[len(q) for q in (SH,TEAM,CUTS,GLOW)]; yield; c,s=math.cos(ang),math.sin(ang); f=lambda p:(x+p[0]*c-p[1]*s,y+p[0]*s+p[1]*c,p[2])
    for g,p in LO.items():
        p.lo.verts.ensure_lookup_table()
        for v in p.lo.verts[n.get(g,0):]: v.co=f(v.co)
    SH[L[0]:]=[tuple([V(f(p)) for p in r] for r in a) for a in SH[L[0]:]]; TEAM[L[1]:]=[[f(p) for p in q] for q in TEAM[L[1]:]]
    for Q,k in ((CUTS,L[2]),(GLOW,L[3])): Q[k:]=[(m,[f(p) for p in q]) for m,q in Q[k:]]
def flat_(g_,x0,x1,y0,y1,z,**k):
    if x1-x0>.3 and y1-y0>.3: poly(g_,[[(*p,z) for p in rect(x0,x1,y0,y1)]],ALL,**k)
def cut(k,q): q=[tuple(V(p)) for p in q]; CUTS.append((k,q)); CUTS.append((k,[q[i] for i in (1,0,3,2)]))
def fence_(a,b,z,h=2.4):
    n=max(1,round(math.dist(a,b)/24)); p=lambda k:(a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n)
    for k in range(n): cut('rail',[(*p(k),z),(*p(k+1),z),(*p(k+1),z+h),(*p(k),z+h)])
def roof_(g_,r,inn,zt,zf,holes=None):
    """rim, inner side of the rim and floor; holes: the storey that stands on the floor"""
    o,i=[*r],rect(*inn); o=rect(*o); c=((inn[0]+inn[1])/2,(inn[2]+inn[3])/2,zt+50); poly(g_,[[(*o[k],zt),(*o[(k+1)%4],zt),(*i[(k+1)%4],zt),(*i[k],zt)] for k in range(4)],ALL); poly(g_,[[(*i[k],zt),(*i[(k+1)%4],zt),(*i[(k+1)%4],zf),(*i[k],zf)] for k in range(4)],c,inside=True); x0,x1,y0,y1=inn
    if holes: a,b,c_,d=max(holes[0],x0),min(holes[1],x1),max(holes[2],y0),min(holes[3],y1); [flat_(g_,*q,zf) for q in ((x0,x1,y0,c_),(x0,x1,d,y1),(x0,a,c_,d),(b,x1,c_,d))]
    else: flat_(g_,*inn,zf)
def slits(g_,q,L,skip=None,p=.45):
    """visors over the windows, and the windows that are lit at night"""
    n=max(1,round(L/11))
    for k in range(n):
        u0,u1=(k+.14)/n,(k+.86)/n
        if skip and u1>skip[0] and u0<skip[1]: continue
        onwall(g_,q,u0-1/L,u1+1/L,.75,.82,.7,2.6); shine('win',[onq(q,u,v,1.0) for u,v in ((u0,.42),(u1,.42),(u1,.73),(u0,.73))],p)
def storey(g_,x0,x1,y0,y1,z,i,hole=None,face=None,h=12.5):
    r=block_lo(g_,x0,x1,y0,y1,z,z+h,i,z+h+2.35); roof_(g_,r,(x0+i+1.9,x1-i-1.9,y0+i+1.9,y1-i-1.9),z+h+2.35,z+h+.3,hole); w=wall(x0,x1,y0,y1,z,z+h,i); L=x1-x0; u=(face-x0)/L if face else 0; slits(g_,w[0],L,(u-8.5/L,u+8.5/L) if face else None); fence_((x0+i+.6,y0+i+.6),(x1-i-.6,y0+i+.6),z+h+2.1,2.2); return w
def hall_lo(g_,n,d,deep,i,hole):
    L=33*n; e=.75; zt=24.0; f=i/21; xs=lambda z:-4-e+f*(z-1); j=xs(zt); yb=d+e-f*(zt-1); body(g_,[(-4-e,-1.2,.9),(L+4+e,-1.2,.9),(L+4+e,d+e,.9),(-4-e,d+e,.9)],[(j,-1.65,zt),(L-j,-1.65,zt),(L-j,yb,zt),(j,yb,zt)],top=False,skip=(0,)); C=(L/2,d/2,12)
    a,b=xs(15.5),xs(19.8); poly(g_,[[(-4-e,-1.2,.9),(.1,-1.2,.9),(.1,-1.2,15.5),(a,-1.2,15.5)],[(L-.1,-1.2,.9),(L+4+e,-1.2,.9),(L-a,-1.2,15.5),(L-.1,-1.2,15.5)],[(a,-1.2,15.5),(L-a,-1.2,15.5),(L-b,-1.65,19.8),(b,-1.65,19.8)],[(b,-1.65,19.8),(L-b,-1.65,19.8),(L-j,-1.65,zt),(j,-1.65,zt)]],C)
    roof_(g_,(j,L-j,-1.65,yb),(2.2,L-2.2,4.9,yb-1.9),zt,22.3,hole); TEAM.append([(b,-2.0,18.3),(L-b,-2.0,18.3),(L-b,-2.0,20.1),(b,-2.0,20.1)])
    for k in range(n):
        x0,x1=33*k+1,33*k+32; y=deep-1.65; flat_('bays' if g_=='back' else 'bays1',x0,x1,0,y,1.12); poly('bays' if g_=='back' else 'bays1',[[(x0,y,1.1),(x1,y,1.1),(x1,y,19.6),(x0,y,19.6)],[(x0,0,1.1),(x0,y,1.1),(x0,y,19.6),(x0,0,19.6)],[(x1,0,1.1),(x1,y,1.1),(x1,y,19.6),(x1,0,19.6)]],((x0+x1)/2,y/2,9),inside=True)
    for k in range(n+1):
        x=33*k; a,b=max(x-2.55,-.05),min(x+2.55,L+.05); body(g_,[(a,-3.45,.9),(b,-3.45,.9),(b,1,.9),(a,1,.9)],[(a,-1.1,20),(b,-1.1,20),(b,1,20),(a,1,20)],top=False,skip=(2,)); x=min(max(x,2.3),L-2.3); body(g_,[(x-2.25,-5.65,.9),(x+2.25,-5.65,.9),(x+2.25,-2,.9),(x-2.25,-2,.9)],[(x-2.05,-4.95,7.5),(x+2.05,-4.95,7.5),(x+2.05,-1.5,11.7),(x-2.05,-1.5,11.7)],skip=(2,)); cube(None,a,b,-1,deep,1.05,15.4,shadow=True)
    cube(None,-1,L+1,-1.4,yb-.5,15.6,23.5,shadow=True); cube(None,-3.5,L+3.5,deep,d-.5,1.05,15.4,shadow=True)
def machine(g_,x,y,z,w,d,h): cube(g_,x-w/2,x+w/2,y-d/2,y+d/2,z,z+h)
# ground, with the places of the buildings left out
[flat_('slab',*q,G) for q in ((-100,128,-92,-14),(-84,128,-14,42),(-136,-100,-17.2,-13.5),(-136,-100,-92,-90.7),(-84,-79.5,42,92),(-79.5,128,90,92),(-136,-84,86,92),(126,128,42,90))]; R_=rect(-136,128,-92,92); poly('slab',[[(*R_[k],-1),(*R_[(k+1)%4],-1),(*R_[(k+1)%4],G),(*R_[k],G)] for k in range(4)],(0,0,0),tag='small')
with at_(-100,-87,PI/2): hall_lo('left',2,36,30,4,(3,63,7,33)); W1=storey('left',3,63,7,33,22.3,2.4,(7,59,10.5,31)); W2=storey('left',7,59,10.5,31,35.1,2.4); [machine('left',*q) for q in ((16,20,47.9,8,6,4.6),(46,20,47.9,7,6,4.6))]; cube('left',21,41,18.8,21.2,48.5,50.9); fence_((3,2.6),(63,2.6),23.8)
with at_(-76,42):
    hall_lo('back',6,48,42,5,(3,195,9,41.3)); O1=storey('office',3,195,9,44,22.3,2.4,(7,143,13,42)); O2=storey('office',7,143,13,42,35.1,2.4,(11,100,16.5,40.5),38); O3=storey('office',11,100,16.5,40.5,47.9,2.2,(15,92,19.5,39)); O4=storey('office',15,92,19.5,39,60.7,2.0); fence_((3,2.6),(195,2.6),23.8)
    cube('stair',106.7,121.3,6.4,30.2,21,75.6,top=False,shadow=True); cube('stair',106.2,121.8,6.4,30.8,75.4,78.7); TEAM.append([(106.2,6.2,76.2),(121.8,6.2,76.2),(121.8,6.2,77.7),(106.2,6.2,77.7)]); shine('win',[(109,6.2,26),(119,6.2,26),(119,6.2,73),(109,6.2,73)])
    o=lambda r,z:oc(168,26.5,r,8,z); body('pad',o(14.7,35),o(16.9,37.4),top=False); body('pad',o(17.6,37.3),o(17.6,38.5),shadow=True,bot=True); q,e=o(17.4,37.9),o(21,39.2); [cut('net',[q[k],q[(k+1)%8],e[(k+1)%8],e[k]]) for k in range(8)]; shine('spot',[(150,8,38.9),(186,8,38.9),(186,45,38.9),(150,45,38.9)])
    [machine('roofs',*q) for q in ((25,29,73.5,8,6,4.6),(40,29,73.5,7,6,4.6),(132,28,47.9,8,6,4.6))]; cube('roofs',30,36,27.8,30.2,74.1,76.5); body('roofs',oc(70,29,6.6,8,73.4),oc(70,29,4.7,8,78.5)); body('dish',oc(70,29.5,2.1,6,78),oc(70,29.5,2.1,6,86.5),top=False)
    def dish_lo(g_,c,r,a,n):
        """as in gameb.py"""
        c=V(c); a=V(a).normalized(); u=a.orthogonal().normalized(); w=a.cross(u); f=lambda q:r*.34*(q/r)**2; R=lambda q,o:[c+(u*math.cos(2*PI*i/n)+w*math.sin(2*PI*i/n))*q+a*(f(q)+o) for i in range(n)]; A_,B_,D=R(r*.55,0),R(r+.2,0),R(r*.5,-.6); m=c+a*99
        poly(g_,[[c,A_[i],A_[(i+1)%n]] for i in range(n)]+[[A_[i],A_[(i+1)%n],B_[(i+1)%n],B_[i]] for i in range(n)],c-a*99,smooth=True); poly(g_,[[D[i],D[(i+1)%n],B_[(i+1)%n],B_[i]] for i in range(n)]+[[c-a*r*.24,D[i],D[(i+1)%n]] for i in range(n)],m,smooth=True,tag='small'); F=c+a*r*.86
        for i in range(3): t=2*PI*i/3+.5; e=u*math.cos(t)+w*math.sin(t); s=a.cross(e)*.2; p=c+e*r*.72+a*f(r*.72); poly(g_,[[p-s,p+s,F+s,F-s],[F-s,F+s,p+s,p-s]],tag='pole')
        body(g_,[F+(u*math.cos(q)+w*math.sin(q))*.9-a for q in (0,1.57,3.14,4.71)],[F+(u*math.cos(q)+w*math.sin(q))*.6+a*1.2 for q in (0,1.57,3.14,4.71)],tag='white'); SH.append((R(r*.25,-r*.2),R(r*.97,-.4)))
    dish_lo('dish',(70,27.5,88.5),13,(.30,-.74,.60),16); [pole('whips',(x,36,73.5),(x,36,73.5+h),.25,.1,3) for x,h in ((19,17),(50,24),(88,15))]
    for x in range(33,166,33): body('lamps',[(x-3.4,-2.2,24),(x+3.4,-2.2,24),(x+3.4,-.2,24),(x-3.4,-.2,24)],[(x-3.4,-1.4,26.6),(x+3.4,-1.4,26.6),(x+3.4,-.1,26.6),(x-3.4,-.1,26.6)],tag='lampface')
if DMG==2: tilt(['dish'],(-6,71.5,78),'X',34)
for y in (-70.5,-37.5): body('lamps',[(-98.2,y-3.4,24),(-98.2,y+3.4,24),(-100,y+3.4,24),(-100,y-3.4,24)],[(-98.9,y-3.4,26.6),(-98.9,y+3.4,26.6),(-100,y+3.4,26.6),(-100,y-3.4,26.6)],tag='lampface')
# block on the left: foot, radar block with the dome, control tower
r=block_lo('base',-134,-84,-14,86,G,22,7,24.35); roof_('base',r,(-124.8,-93.2,-4.8,76.8),24.35,22.3,(-124,-93,24,77)); WB=wall(-134,-84,-14,86,G,22,7)
r=block_lo('radar',-124,-92,24,80,22.3,66,4.6,68.35); roof_('radar',r,(-117.5,-98.5,30.5,73.5),68.35,66.3); WR=wall(-124,-92,24,80,22.3,66,4.6); c=(-108,56,80.8); body('radar',oc(-108,56,12.7,12,66),oc(-108,56,12.7,12,70.5),top=False,smooth=True); body('radar',oc(-108,56,14.7,12,70.4),oc(-108,56,14.7,12,71.4)); [fence_(p[:2],q[:2],71.4) for p,q in zip(oc(-108,56,14.3,8,0),oc(-108,56,14.3,8,0)[1:]+oc(-108,56,14.3,8,0)[:1])]
RA=18.6; N_=16; K_=6; ring=lambda j,r:[V((c[0]+r*math.cos(t)*math.cos(2*PI*i/N_),c[1]+r*math.cos(t)*math.sin(2*PI*i/N_),c[2]+r*math.sin(t))) for t in (-.357+(PI/2+.357)*j/K_,) for i in range(N_)]
if DMG<2: L_=[ring(j,RA) for j in range(K_+1)]; poly('ball',[[L_[j][i],L_[j][(i+1)%N_],L_[j+1][(i+1)%N_],L_[j+1][i]] if j<K_-1 else [L_[j][i],L_[j][(i+1)%N_],V((c[0],c[1],c[2]+RA))] for j in range(K_) for i in range(N_)],c,smooth=True); SH.append(tuple(ring(j,RA*.95) for j in (0,2,4,5)))
else: F=[p for p,there,_ in shell(18.5) if there]; poly('ball',[[V(c)+a for a in p] for p in F],c,smooth=True); poly('ball_in',[[V(c)+a*.95 for a in p] for p in F],c,inside=True,smooth=True)
x,y,s=-108,7,9.6; r=s*1.08; i=s*.26; a=rect(x-s-.75,x+s+.75,y-s-.75,y+s+.75); b=rect(x-s-.75,x+s+.75,y-s-.75,y+s+.75,i); body('tower',[(*p,22.2) for p in a],[(*p,102) for p in b],top=False,shadow=True); WT=wall(x-s,x+s,y-s,y+s,22.3,102,i); o=lambda r_,z:oc(x,y,r_,8,z)
body('tower',o(r*.80,100.4),o(r*1.34,105.4),top=False,shadow=True); body('tower',o(r*1.63,105.3),o(r*1.63,106.3),bot=True); body('tower',o(r*1.17,106.2),o(r*1.17,108.4),top=False); body('cab',o(r*1.12,108.4),o(r*1.40,114.7),top=False); body('tower',o(r*1.67,114.6),o(r*1.51,117.3),bot=True,shadow=True); body(None,o(r*1.0,106),o(r*1.3,114.8),shadow=True)
[onwall('tower',q,.25,.75,v+.085,v+.10,.7,2.6) for q in WT[:2] for v in (.14,.34,.54,.74)]; pole('whips',(x,y,117),(x,y,121),1.5,None,5); cube('tower',x-r,x+r,y-1.05,y+.95,120.1,123.7,shadow=True); [pole('whips',(x+u*r,y+v*r,117),(x+u*r,y+v*r,117+q),.25,.1,3) for u,v,q in ((1.05,.7,17),(-1.1,.5,21))]; q=o(r*1.57,0); [fence_(q[k][:2],q[(k+1)%8][:2],106.3,2.8) for k in range(8)]; q=[o(r*1.44,z) for z in (103.6,105.2)]; TEAM.extend([q[0][k],q[0][(k+1)%8],q[1][(k+1)%8],q[1][k]] for k in range(8))
q=[o(r*1.16,108.6),o(r*1.44,114.5)]; [shine('win',[q[0][k],q[0][(k+1)%8],q[1][(k+1)%8],q[1][k]]) for k in range(8)]
# things on the ground
body('stuff',[(-132.9,87.2,.9),(-85.1,87.2,.9),(-85.1,89.8,.9),(-132.9,89.8,.9)],[(-132.9,87.8,16.1),(-85.1,87.8,16.1),(-85.1,89.2,16.1),(-132.9,89.2,16.1)]); cube('stuff',120.9,125.5,17.1,34.8,2,8.4,shadow=True); cube('stuff',53.5,58.5,24.9,35.4,.9,3.9)
with at_(22,24,.9): cube('stuff',-3.5,3.5,-2.1,2.1,.9,3.8); cube('stuff',-1.1,1.1,-1.7,1.7,3.7,5.9)
with at_(-79.5,6,PI/2): cube('stuff',-2.9,2.9,-2.2,2.2,.9,6.7); cube('stuff',3.6,8.3,-2.9,1.7,.9,5.1); cube('stuff',-7.4,-3.5,-1.1,2.3,.9,3.3)
[body('stuff',oc(x_,y_,1.5,6,.9),oc(x_,y_,1.5,6,5.2)) for x_,y_ in ((125,10),(122.5,12),(125.2,13.5))]
for x_,y_,(a_,b_),h in ((124,37,(72,-24),48),(-93,-24,(-52,-34),48),(-91,-89,(-18,-44),44)):
    lamp(x_,y_,G,h,(a_-x_,b_-y_),5); d=V((a_-x_,b_-y_,0)).normalized(); s_=V((-d.y,d.x,0)); m=V((x_,y_,G+h+3)); body('lamps',[m-s_*5.2+d*.3+V((0,0,-.6)),m+s_*5.2+d*.3+V((0,0,-.6)),m+s_*5.2+d*1.5+V((0,0,-1.1)),m-s_*5.2+d*1.5+V((0,0,-1.1))],[m-s_*5.2+d*.5+V((0,0,.6)),m+s_*5.2+d*.5+V((0,0,.6)),m+s_*5.2+d*1.7+V((0,0,.1)),m-s_*5.2+d*1.7+V((0,0,.1))],bot=True,tag='lampface')
if DMG<2: pole('whips',(-84,-19,G),(-84,-19,G+34),.35,.2,4); fl=[(-84,-19),(-80.3,-18.3),(-76.6,-19.6),(-73,-19)]; TEAM.extend([q0[i] for i in k] for (a,b),(a2,b2) in zip(fl,fl[1:]) for q0 in [[(a,b,28.6),(a2,b2,28.2),(a2,b2,34.6),(a,b,35)]] for k in ((0,1,2,3),(1,0,3,2)))
cube('door',-13.95,13.95,-400.78,-398.5,1.0,15.55)
# --- night: pools of the floodlights on the ground, red lights, the lights along the way
for x_,y_,r in ((-43,10,24),(-10,10,24),(23,10,24),(56,10,24),(89,10,24),(-72,-70,24),(-72,-38,24),(20,-54,34),(85,-54,34)): shine('spot',[(x_-r,y_-r,1.3),(x_+r,y_-r,1.3),(x_+r,y_+r,1.3),(x_-r,y_+r,1.3)])
def point(k,x,y,z,r): shine(k,[(x-r,y-r,z),(x+r,y-r,z),(x+r,y+r,z),(x-r,y+r,z)],1 if DMG<2 else 0)
[point({'grn':'grn','cyan':'blu','redl':'red'}[m],x,y,1.5,2.0) for x,y,m in DOTS]; [point('blu',-28+155*(k+.5)/11,y_+s*14.1,1.5,1.8) for k in range(11) for s in (1,-1) for y_ in (-70,-39)]
for x_,y_,z_ in ((-108,56,99.8),(-60,63,80),(31.4,50,79),(44.6,50,79),(124,37,55),(-93,-24,55),(-91,-89,51),(-117,-3,118.5)):
    for a,b in ((1.3,0),(0,1.3)): shine('red',[(x_-a,y_-b,z_-1.3),(x_+a,y_+b,z_-1.3),(x_+a,y_+b,z_+1.3),(x_-a,y_-b,z_+1.3)])
# --- damage on the detailed model
def holes(at,L):
    with A.place(P,*at): [hole(*q) for q in L]
FB=((-.5,-1.6,19.8),(198.5,-1.6,19.8),(198.5,-1.6,23.6),(-.5,-1.6,23.6))
if DMG: holes((-76,42),[('office',O1[0],.24,.5,3.6),('office',O2[0],.70,.5,3.4),('office',O3[0],.8,.45,3.2),('back',FB,.58,.4,2.6)]); holes((-100,-87,PI/2),[('left',W1[0],.62,.5,3.4)]); [hole(*q) for q in (('tower',WT[0],.45,.44,3.4),('radar',WR[0],.72,.62,4.2),('base',WB[0],.5,.5,3.6))]
if DMG==2: holes((-76,42),[('office',O1[0],.55,.5,4.2),('office',O1[1],.5,.5,4),('office',O2[0],.45,.5,4),('office',O4[0],.3,.5,4),('office',O4[0],.75,.45,3.4),('back',FB,.2,.5,3),('back',FB,.84,.4,2.8),('stair',((107,6.9,22),(121,6.9,22),(121,6.9,75),(107,6.9,75)),.5,.7,4.4)]); holes((-100,-87,PI/2),[('left',W1[0],.25,.5,4),('left',W2[0],.6,.5,4)]); [hole(*q) for q in (('tower',WT[1],.5,.7,3.6),('tower',WT[0],.6,.78,3.2),('radar',WR[1],.5,.5,5),('radar',WR[0],.3,.3,4),('base',WB[1],.3,.5,4),('base',WB[3],.6,.5,4))]
if DMG==2:
    q=random.Random(21); P.g='rubble'
    for x_,y_,k in ((-43,34,5),(23,35,4),(89,36,5),(-92,-20,5),(-81,30,5),(-97,-54,3)):
        for _ in range(k): X,Y,r_=x_+q.uniform(-3.5,3.5),y_+q.uniform(-5,3),q.uniform(1,2.6); C=[(X+r_*q.uniform(.7,1.2)*math.cos(a),Y+r_*q.uniform(.7,1.2)*math.sin(a),.9) for a in (2*PI*i/5+q.uniform(-.3,.3) for i in range(5))]; D=[(X+(p[0]-X)*.55+q.uniform(-.3,.3),Y+(p[1]-Y)*.55,.9+r_*q.uniform(.5,1)) for p in C]; body('rubble',C,D); P.loft([C,D],mat='conc2',bevel=.1)
# --- pictures with holes, colours of the lights and the asphalt
def rail_(Q): [A.beam(Q,(x,0,0),(x,0,2.4),.16,'steel',6) for x in [-12+2*i for i in range(13)]]; [A.beam(Q,(-12,0,z),(12,0,z),.13,'steel',6) for z in (.9,1.6,2.3)]
def net_(Q): [A.beam(Q,(x,0,0),(x,0,4),.14,'steel',6) for x in (-6.9,0,6.9)]; [A.beam(Q,(-7,0,z),(7,0,z),.14,'steel',6) for z in (.1,3.9)]; [A.beam(Q,(x,0,0),(x+4*a,0,4),.07,'steel',4) for x in [-11+1.1*i for i in range(21)] for a in (1,-1)]
tiles=lowkit.tiler((512,256),dict(rail=((0,0,512,64),(-12,0,12,2.4),0,rail_),net=((0,72,448,128),(-7,0,7,4),0,net_)),NEW); _look=lowkit.look
def look_():
    ms=_look(); A.asphalt(ms,(-70,-39))
    for n,c_ in dict(redl=(.75,.045,.02),cyan=(.05,.26,.85),grn=(.04,.55,.14),winlit=(.42,.19,.055),lit=(.42,.19,.055),spark=(.25,.45,.8)).items(): N=ms[n].node_tree; q=N.nodes.new('ShaderNodeRGB'); q.outputs[0].default_value=(*c_,1); N.links.new(q.outputs[0],next(x for x in N.nodes if x.type=='BSDF_PRINCIPLED').inputs['Base Color'])
    return ms
CLEAR.append((-90,140,-100,-11)); lowkit.look=look_; CAMS={k:v for k,v in A.cams((-4,6),1.17,33).items()}; CAMS['door']=((0,-400,8),(20,-450,26),40)
if __name__=='__main__': run(CAMS[os.environ.get('VIEW','game')],pair=dict(bays='back',bays1='left',ball_in='ball'),dens=dict(slab=1,base=.8),cage=dict(stuff=2,slab=1.8,stair=1.2,bays=.4,bays1=.4,ball=.6,ball_in=.3,cab=1,door=1),tiles=tiles)
