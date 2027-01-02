"""The game's version of the American supply center (design G of supply.py, the treasury fort): a light model with all the detail painted into one picture.
-> <out>_<state>.npz, see lowkit.py; exportsup.py makes the game's files at the original's size"""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import lowkit; from lowkit import *; import barracks as B, airfield as A, supply as S_; from contextlib import contextmanager
PI=math.pi; B.DMG=DMG; real.text=text; ALL=(0,0,-999); VX,VY,VZ,PX,PY=S_.VX,S_.VY,S_.VZ,S_.PX,S_.PY; X0,X1,Y0,Y1=S_.X0-.8,S_.X1+.8,S_.Y0-.8,S_.Y1+.8
for m_ in (S_,A,B): m_.text=text; [setattr(m_,k,none) for k in ('rail','flagpole','whip','light','bags','barrier') if hasattr(m_,k)]
def in_(g_,f):
    def w(P,*a,**k): o=P.g; P.g=g_; f(P,*a,**k); P.g=o
    return w
def radome_(P,c,r,z_cut=-.35):
    """the ball with painted seams: open joints would turn into black dots"""
    a0=math.asin(z_cut); P.lathe(V(c),(0,0,1),[(r*math.sin(a),max(r*math.cos(a),.02)) for a in (a0+(PI/2-a0)*i/20 for i in range(21))],56,mat='dishw',smooth=True); [hoop(P,V(c)+V((0,0,r*math.sin(a))),(0,0,1),[(-.09,r*math.cos(a)+.03),(.09,r*math.cos(a)+.03),(.09,r*math.cos(a)-.2),(-.09,r*math.cos(a)-.2)],48,'conc') for a in (.05,.5,.95)]
def dish_(P,c,r,a,mat='white',ribs=True):
    c=V(c); a=V(a).normalized(); f=lambda q:r*.34*(q/r)**2; P.lathe(c,a,[(f(r*i/12),max(r*i/12,.02)) for i in range(13)]+[(f(r*i/12)-.4,max(r*i/12,.02)) for i in range(12,-1,-1)],40,mat='dishw',smooth=True); P.lathe(c-a*.1,a,[(0,r*.16),(.9,r*.12),(.95,.01)],16,mat='dsteel')
S_.radome=radome_; S_.dish=dish_
import inspect; s_=inspect.getsource(S_.vault_)
for a_,b_ in (("r*.46-.7","r*.46-1.25"),(",.34,'gold',10)",",.62,'gold',10)"),("[(-.35,r*.46),(.35,r*.46),(.35,","[(-.6,r*.46),(.6,r*.46),(.6,"),("),(-.35,r*.46-1.25)","),(-.6,r*.46-1.25)")): assert a_ in s_,a_; s_=s_.replace(a_,b_)
exec(s_,S_.__dict__)
for k,g_ in dict(ac='mach',dish='dish',crates='stuff',barrel='stuff',cashtruck='truck',radome='ball').items(): setattr(S_,k,in_(g_,getattr(S_,k)))
S_.Camp=lambda:P; S_.g()
# --- damage on the detailed model (before the pieces are copied)
RE=wall(-51,53,23,51,G,23,4); HA=wall(-19,27,16,51.5,G,36,5); ST=wall(-51,-27,-43,25,G,18.5,3); LI=((-16,5.9,29.3),(24,5.9,29.3),(24,5.9,37.9),(-16,5.9,37.9)); W1=wall(-50.8,-38.2,-56.8,-44.2,G,18,6.3*.18); W2=wall(44.7,53.3,-56.3,-47.7,G,12.5,4.3*.18)
if DMG: [hole(*q) for q in (('rear',RE[0],.90,.35,2.6),('rear',RE[1],.38,.45,3),('hall',HA[1],.28,.55,3),('store',ST[0],.5,.3,2.4),('portal',LI,.86,.45,2.2),('watch',W1[0],.3,.3,1.8))]
if DMG==2: [hole(*q) for q in (('rear',RE[0],.83,.62,3.4),('rear',RE[1],.72,.6,3.4),('rear',RE[2],.3,.5,3.6),('hall',HA[1],.6,.35,3.6),('hall',HA[2],.5,.6,4),('store',ST[3],.45,.5,3.4),('store',ST[1],.30,.9,2),('portal',LI,.12,.5,2.6),('watch',W2[0],.6,.5,2),('watch',W1[1],.5,.5,2.4))]
# --- light model
@contextmanager
def at_(x,y,ang=0):
    n={g:len(p.lo.verts) for g,p in LO.items()}; l=len(SH); yield; c,s=math.cos(ang),math.sin(ang); f=lambda p:(x+p[0]*c-p[1]*s,y+p[0]*s+p[1]*c,p[2])
    for g,p in LO.items():
        p.lo.verts.ensure_lookup_table()
        for v in p.lo.verts[n.get(g,0):]: v.co=f(v.co)
    SH[l:]=[tuple([V(f(p)) for p in r] for r in a) for a in SH[l:]]
def flat_(g_,x0,x1,y0,y1,z,**k): poly(g_,[[(*p,z) for p in rect(x0,x1,y0,y1)]],ALL,**k)
def roof_(g_,r,inn,zt,zf):
    o,i=rect(*r),rect(*inn); c=((inn[0]+inn[1])/2,(inn[2]+inn[3])/2,zt+50); poly(g_,[[(*o[k],zt),(*o[(k+1)%4],zt),(*i[(k+1)%4],zt),(*i[k],zt)] for k in range(4)],ALL); poly(g_,[[(*i[k],zt),(*i[(k+1)%4],zt),(*i[(k+1)%4],zf),(*i[k],zf)] for k in range(4)],c,inside=True); flat_(g_,*inn,zf)
def band(q,u0,u1,v0,v1,e=.95): TEAM.append([onq(q,u,v,e) for u,v in ((u0,v0),(u1,v0),(u1,v1),(u0,v1))])
def hood(g_,q,u0,u1,v0,v1):
    """visor over a window, and its light at night"""
    L=(V(q[1])-V(q[0])).length; onwall(g_,q,u0-1/L,u1+1/L,v1,v1+.08,.6,2.6); shine('win',[onq(q,u,v,1.0) for u,v in ((u0,v0),(u1,v0),(u1,v1),(u0,v1))],.6)
# ground: only where nothing stands on it
[flat_('slab',*q,G) for q in ((-27,X1,Y0,23.5),(X0,-27,Y0,-42),(X0,-50.5,-42,Y1),(-50.5,X1,50.2,Y1),(52,X1,23.5,50.2))]; R_=rect(X0,X1,Y0,Y1); poly('slab',[[(*R_[k],-1),(*R_[(k+1)%4],-1),(*R_[(k+1)%4],G),(*R_[k],G)] for k in range(4)],(0,0,-5),tag='small')
# wings left and right of the treasury, the treasury itself, the long store
r=block_lo('rear',-51,-9,23,51,G,23,4,25.35,skip=(1,)); roof_('rear',r,(-44.8,-14,29.2,44.8),25.35,23.3); r=block_lo('rear',17,53,23,51,G,23,4,25.35,skip=(3,)); roof_('rear',r,(22,46.8,29.2,44.8),25.35,23.3)
r=block_lo('hall',-19,27,16,51.5,G,36,5,38.35); roof_('hall',r,(-12.3,20.3,22.7,44.8),38.35,36.3); r=block_lo('store',-51,-27,-43,25,G,18.5,3,20.85); roof_('store',r,(-46.1,-31.9,-38.1,21.8),20.85,18.8)
[hood('rear',RE[0],u,u+.075,.54,.73) for u in (.245,.80,.895)]; [hood('rear',RE[1],u,u+.20,.52,.72) for u in (.16,.58)]; [hood('hall',HA[1],u,u+.17,.74,.86) for u in (.10,.42,.72)]; [hood('store',ST[3],u,u+.10,.52,.70) for u in (.12,.34,.56,.78)]; hood('store',ST[0],.58,.80,.52,.70)
for a in (-36.2,-18.7,-1.2): cube('store',-30,-25.8,a,a+15.4,.9,14.6,shadow=True); cube('store',-27,-23,a-.4,a+15.8,13.3,14.5,bot=True)
# portal and vault door
for k in (1,-1): x=VX+k*16.6; body('portal',[(x-3.05,VY-5.5,.9),(x+3.05,VY-5.5,.9),(x+3.05,18,.9),(x-3.05,18,.9)],[(x-2.6,VY-3.5,29.5),(x+2.6,VY-3.5,29.5),(x+2.6,20,29.5),(x-2.6,20,29.5)],top=False,skip=(2,),shadow=True); shine('win',[(x-.9,VY-5.4,8),(x+.9,VY-5.4,8),(x+.9,VY-3.9,28),(x-.9,VY-3.9,28)])
cube('portal',VX-20.3,VX+20.3,VY-6.05,20.4,29.3,38.45,bot=True,skip=(2,),shadow=True); poly('back',[[(VX-14,VY-.5,.9),(VX+14,VY-.5,.9),(VX+14,VY-.5,29.5),(VX-14,VY-.5,29.5)]],(VX,30,15))
ring=lambda r,y,n=24:[(VX+r*math.cos(2*PI*(i+.5)/n),y,VZ-1.2+r*math.sin(2*PI*(i+.5)/n)) for i in range(n)]; a_,b_=ring(13.4,VY-.4),ring(13.15,VY-2.0); poly('vault',[[a_[i],a_[(i+1)%24],b_[(i+1)%24],b_[i]] for i in range(24)]+[b_],(VX,VY+5,VZ-1.2))
cube(None,VX-14,VX+14,VY+.2,19,1,29,shadow=True)
# things on the roofs
for x,y,z,w,d,h in ((41,37,23.3,7,7,4.6),(-28,38,23.3,6,6,4.4),(-8.5,42,36.3,6,4,3.6),(-39,-33,18.8,6,6,4.2),(-39,16,18.8,6,6,4.2)): cube('mach',x-w/2-.15,x+w/2+.15,y-d/2-.15,y+d/2+.15,z,z+h+.35)
body('rear',oc(-41,39,4.25,8,23.2),oc(-41,39,4.25,8,25.8)); body('rear',oc(44,31,.8,4,23.2),oc(44,31,.8,4,28),top=False)
if DMG<2:
    c=(-41,39,27.3); N_,K_,R_A=12,4,5.5; rg=lambda j,r:[V((c[0]+r*math.cos(t)*math.cos(2*PI*i/N_),c[1]+r*math.cos(t)*math.sin(2*PI*i/N_),c[2]+r*math.sin(t))) for t in (-.357+(PI/2+.357)*j/K_,) for i in range(N_)]
    L_=[rg(j,R_A) for j in range(K_)]; poly('ball',[[L_[j][i],L_[j][(i+1)%N_],L_[j+1][(i+1)%N_],L_[j+1][i]] for j in range(K_-1) for i in range(N_)]+[[L_[-1][i],L_[-1][(i+1)%N_],V((c[0],c[1],c[2]+R_A))] for i in range(N_)],c,smooth=True); SH.append(tuple(rg(j,R_A*.94) for j in (0,2,3)))
def dish_lo(g_,c,r,a,n):
    c=V(c); a=V(a).normalized(); u=a.orthogonal().normalized(); w=a.cross(u); f=lambda q:r*.34*(q/r)**2; R=lambda q,o:[c+(u*math.cos(2*PI*i/n)+w*math.sin(2*PI*i/n))*q+a*(f(q)+o) for i in range(n)]; A_,B_=R(r*.55,0),R(r+.1,0)
    poly(g_,[[c,A_[i],A_[(i+1)%n]] for i in range(n)]+[[A_[i],A_[(i+1)%n],B_[(i+1)%n],B_[i]] for i in range(n)],c-a*99,smooth=True); poly(g_,[[c-a*r*.2,B_[(i+1)%n],B_[i]] for i in range(n)],c+a*99,smooth=True,tag='small')
dish_lo('dish',(44,30.5,28.8),3.6,(.5,-.65,.55),10)
if DMG==2: tilt(['dish'],(44,31,26),'X',38)
# wall with teeth, gate, guard houses
def wall_lo(a,b,h=7.5,t=2.6):
    L=math.dist(a,b)
    with at_(*a,math.atan2(b[1]-a[1],b[0]-a[0])):
        q=rect(0,L,-t/2-.95,t/2+.95); p=rect(0,L,-t/2-.55,t/2+.55); body('wall',[(*c,.9) for c in q],[(*c,8.1) for c in p],shadow=True); n=max(1,round(L/9)); [cube('wall',L*(i+.5)/n-2.15,L*(i+.5)/n+2.15,-1.6,1.6,8.0,10.05) for i in range(n)]
wall_lo((50.5,-46),(50.5,24)); wall_lo((-37.5,-55),(-20,-55)); wall_lo((39.5,-55),(45,-55)); TEAM.extend([[(x,y0,5.5),(x,y1,5.5),(x,y1,6.8),(x,y0,6.8)][::s] for x,y0,y1,s in ((52.75,-46,23.5,1),(48.25,-46,22.8,-1))]); TEAM.append([(-37.5,-57.25,5.5),(-20,-57.25,5.5),(-20,-57.25,6.8),(-37.5,-57.25,6.8)])
for x,k in ((-17,1),(37,-1)): cube('gate',x-3.1,x+3.1,-58.7,-51.5,.9,12.6,top=False,shadow=True); cube('gate',x-3.1,x+3.1,-58.5,-51.5,12.5,14.3); shine('spot',[(x+k*10-12,-46-12,1.3),(x+k*10+12,-46-12,1.3),(x+k*10+12,-46+12,1.3),(x+k*10-12,-46+12,1.3)])
for (x,y,s,h),w in (((-44.5,-50.5,6.3,18),W1),((49,-52,4.3,12.5),W2)):
    a,b=rect(x-s-.7,x+s+.7,y-s-.7,y+s+.7),rect(x-s*.82-.6,x+s*.82+.6,y-s*.82-.6,y+s*.82+.6); body('watch',[(*p,.9) for p in a],[(*p,h+1.3) for p in b],shadow=True); cab=[[(*p,z) for p in rect(x-s*q,x+s*q,y-s*q,y+s*q)] for q,z in ((.80,h+1.2),(1.04,h+6.3))]; body('watch',*cab,top=False,shadow=True); cube('watch',x-s*1.34,x+s*1.34,y-s*1.34,y+s*1.34,h+6.2,h+8,bot=True,shadow=True)
    [hood('watch',q,.32,.68,.56,.74) for q in w[:2]]; [shine('win',[cab[0][k],cab[0][(k+1)%4],cab[1][(k+1)%4],cab[1][k]]) for k in range(4)]; c=rect(x-s-.12,x+s+.12,y-s-.12,y+s+.12); TEAM.extend([(*c[k],h-.2),(*c[(k+1)%4],h-.2),(*c[(k+1)%4],h+.7),(*c[k],h+.7)] for k in range(4)); pole('whips',(x+s*.7,y+s*.7,h+8),(x+s*.7,y+s*.7,h+22),.25,.1,3)
[pole('whips',(x,43.5,36.3),(x,43.5,36.3+h),.25,.1,3) for x,h in ((17,22),(19,14))]
for x in (-10.5,18.5): body('lamps',[(x-2,22.6,38.4),(x+2,22.6,38.4),(x+2,23.4,38.4),(x-2,23.4,38.4)],[(x-2,23,40),(x+2,23,40),(x+2,23.5,40),(x-2,23.5,40)],tag='lampface')
# colours of the player
band(RE[0],.03,.30,.915,.975); band(RE[0],.72,.97,.915,.975); band(RE[1],.06,.94,.915,.975); band(HA[1],.14,.98,.925,.965); band(ST[0],.1,.9,.89,.955); TEAM.append([(VX-20.3,VY-6.25,31.9),(VX+20.3,VY-6.25,31.9),(VX+20.3,VY-6.25,33.1),(VX-20.3,VY-6.25,33.1)]); TEAM.append([(VX+20.5,VY-6,31.9),(VX+20.5,18,31.9),(VX+20.5,18,33.1),(VX+20.5,VY-6,33.1)])
# gold, truck, crates, flag
for x,y,nx,ny,n,an in ((-16.5,0,4,2,3,.1),(-21.5,8.5,4,2,4,0),(-10.5,-8.5,3,2,2,.35),(38.5,13,4,2,4,PI/2),(44,2.5,3,2,3,0),(29.5,10.5,4,2,3,0),(44,-41,3,2,3,0)):
    w,d=nx*2.3/2+.3,ny*4.6/2+.25; h=G+.7+n*1.25; e=(n-1)*.45
    with at_(x,y,an): body('gold',[(*p,.9) for p in rect(-w,w,-d,d)],[(*p,h+.05) for p in rect(-w+e*.6+.3,w-e*.9-.3,-d+e*.5+.3,d-e*.3-.3)],shadow=True)
with at_(-16,-27,.12): body('truck',[(*p,1) for p in rect(-3.5,3.5,-8.4,-3)],[(*p,8.15) for p in rect(-3.3,3.3,-7.4,-3)],skip=(2,),shadow=True); cube('truck',-3.85,3.85,-3.05,8.5,1,9.95,shadow=True)
cube('stuff',32.2,37.8,16.6,20.6,.9,4.4); cube('stuff',33,37.6,17.2,20.4,4.3,6.8); cube('stuff',38.6,43.4,15.6,20.4,.9,5.1); [body('stuff',oc(x,y,1.55,5,.9),oc(x,y,1.55,5,5.2)) for x,y in ((45.5,10.5),(45.8,13.6))]
if DMG<2: pole('whips',(-21,-49,G),(-21,-49,G+34),.35,.2,4); fl=[(-21,-49),(-17.3,-48.3),(-13.6,-49.6),(-10,-49)]; TEAM.extend([q0[i] for i in k] for (a,b),(a2,b2) in zip(fl,fl[1:]) for q0 in [[(a,b,28.6),(a2,b2,28.2),(a2,b2,34.6),(a,b,35)]] for k in ((0,1,2,3),(1,0,3,2)))
# --- night
for x,y,r in ((PX,PY,24),(VX,-4,18),(-15,-30,15)): shine('spot',[(x-r,y-r,1.35),(x+r,y-r,1.35),(x+r,y+r,1.35),(x-r,y+r,1.35)])
for x_,y_,z_ in ((-48.9,-54.9,27),(46,-55,21.5),(-17,-55,15.6),(37,-55,15.6),(17,43.5,58)):
    for a,b in ((1.2,0),(0,1.2)): shine('red' if z_>16 else 'win',[(x_-a,y_-b,z_-1.2),(x_+a,y_+b,z_-1.2),(x_+a,y_+b,z_+1.2),(x_-a,y_-b,z_+1.2)])
if DMG==2:
    q=random.Random(21); P.g='rubble'
    for x_,y_,k in ((33,6,3),(-22,18,3),(-38,-41,3),(16,3,3)):
        for _ in range(k): X,Y,r_=x_+q.uniform(-3.5,3.5),y_+q.uniform(-3,3),q.uniform(1,2.4); C=[(X+r_*q.uniform(.7,1.2)*math.cos(a),Y+r_*q.uniform(.7,1.2)*math.sin(a),.9) for a in (2*PI*i/5+q.uniform(-.3,.3) for i in range(5))]; D=[(X+(p[0]-X)*.55+q.uniform(-.3,.3),Y+(p[1]-Y)*.55,.9+r_*q.uniform(.5,1)) for p in C]; body('rubble',C,D); P.loft([C,D],mat='conc2',bevel=.1)
_look=lowkit.look
def look_():
    ms=_look()
    own=dict(redl=(.75,.045,.02),cyan=(.05,.26,.85),winlit=(.42,.19,.055),lit=(.42,.19,.055),gold=(.72,.43,.075),vaultm=(.40,.41,.41))
    for n,m in ms.items():
        N=m.node_tree; b=next(x for x in N.nodes if x.type=='BSDF_PRINCIPLED').inputs['Base Color']; c_=own.get(n) or (None if b.links else b.default_value[:3])
        if c_: q=N.nodes.new('ShaderNodeRGB'); q.outputs[0].default_value=(*c_,1); N.links.new(q.outputs[0],b)
    return ms
CLEAR.append((PX-20,PX+20,PY-20,PY+20)); lowkit.look=look_; CAMS={k:v for k,v in S_.PP.V_(1.24,(2,-7,6)).items()}
if __name__=='__main__': run(CAMS[os.environ.get('VIEW','hero')],pair=dict(back=('vault','portal'),slab=('slab','pad','yard','vault')),dens=dict(slab=.9,rear=.85,stuff=.8,mach=.8,wall=.9),cage=dict(slab=1.5,vault=5,back=3.2,portal=1.2,gold=1.2,truck=1.2,store=1.3,ball=.7,dish=.8,wall=1.2))
