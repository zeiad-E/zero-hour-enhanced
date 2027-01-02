"""The game's version of the GLA command center (design A2 of gla_hq.py): a light model with all the detail painted into one picture.
blender -b --factory-startup --python gla_gameb.py -- <ok|hurt|dead> <out prefix> <size> [lo|hi|snow|shape]     -> <out>_<state>.npz, see lowkit.py; gla_exportb.py makes the game's files"""
import sys, os, inspect; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from gla_light import *; import gla_light as T
C=(-21.5,30); SPLIT=[('    # entrance hall','gate'),('    # domed hall at the left','hall'),('    og=lambda','oct'),('    z=z3+.8; R=17.2','drum'),('    D=z+9.8; NR','dome'),('    [muddome(P,x,y,54.1','domes'),('    # command keep','keep'),('    x0,x1,y0,y1=-66,-43,-64,-41;','tfl'),('    bcx,bcy=54,-52;','bast'),('    x0,x1,y0,y1=-66,-44,34,57','tbl'),('    x0,x1,y0,y1=43,66,34,57','tbr'),('    # yard walls','walls'),('    # yard, left','yard')]
src=inspect.getsource(H.a2)
for a,g in SPLIT: assert src.count(a)==1,(a,src.count(a)); src=src.replace(a,f"    P.g='{g}'\n"+a)
# the dome: whole, with a hole, or broken off along a jagged line that is open to the front right
cut=lambda a:.44-.24*math.cos(a+.85)+.06*math.sin(5*a)+.035*math.sin(11*a); D0=dict(); gone=lambda a,u:DMG==2 and u>cut(a) or DMG==1 and any(((math.remainder(a-b,2*PI))*.9)**2+((u-w)*1.3)**2<(k*(1+.25*math.sin(5*a+9*u)))**2 for b,w,k in ((-.75,.33,.24),(2.0,.45,.20),(-2.6,.2,.15)))
old_melon=K.melon
def melon(P,c,r,h,n=16,mat='brass',bulge=.055,sub=6):
    b=P.hi; k=len(b.faces); rz=old_melon(P,c,r,h,n,mat,bulge,sub); D0.update(c=c,r=r,h=h,rz=rz); f_=lambda a:1-bulge*(1-abs(math.sin(a*n/2)))**2*1.6
    if DMG:
        b.faces.ensure_lookup_table(); bmesh.ops.delete(b,geom=[f for f in list(b.faces)[k:] for m in [f.calc_center_median()] if gone(math.atan2(m.y-c[1],m.x-c[0]),(m.z-c[2])/h)],context='FACES')
        g=P.g; P.g='dome' if DMG==1 else 'dome_in'; S=[(h*u,max(rz(u)*.955,.02)) for u in (i/16 for i in range(17))]; S=S if DMG==1 else [s for s in S if s[0]<h*.8]; P.lathe(c,(0,0,1),S,48,mat='black'); P.g=g
    N=20; U=(0,.22,.48,.72,.90,1.0); at_=lambda i,u,q=1:(c[0]+rz(u)*q*math.cos(2*PI*i/N),c[1]+rz(u)*q*math.sin(2*PI*i/N),c[2]+h*u); cen=(*c[:2],c[2]+h*.3)
    top=lambda i:min(1,cut(2*PI*i/N)) if DMG==2 else 1; R=[[at_(i,min(u,1)*top(i)) for i in range(N)] for u in U]; F=[[A[i],A[(i+1)%N],B[(i+1)%N],B[i]] for A,B in zip(R,R[1:]) for i in range(N)]; poly('dome',F,cen,smooth=True)
    if DMG==2: R=[[at_(i,u*top(i),.95) for i in range(N)] for u in U[::2]]; poly('dome_in',[[A[i],A[(i+1)%N],B[(i+1)%N],B[i]] for A,B in zip(R,R[1:]) for i in range(N)],cen,inside=True,smooth=True)
    q=[oc(c[0],c[1],rz(u)*.93,8,c[2]+h*u) for u in ((0,.45,.85) if DMG<2 else (0,.2))]; D0['sh']=q; return rz
H.melon=melon
old_add=type(P).add
def add(s,pts,faces,mat='conc',**k):
    if s.g=='dome' and DMG and mat=='copper': return                       # the new sheets went with the hits
    old_add(s,pts,faces,mat=mat,**k)
type(P).add=add; H.P_=lambda:P; P.g='slab'
exec(compile(src,'a2','exec'),H.__dict__); H.a2()
# the parts that have no shape of their own in the kit
b=54,-52; n_=12; R=lambda r,z:[(b[0]+r*math.cos(2*PI*i/n_),b[1]+r*math.sin(2*PI*i/n_),z if z<26 or 1.3<2*PI*i/n_<2.9 else z+1.9) for i in range(n_)]; S=[R(13.6,G-.1),R(11.7,26.4),R(9.6,26.4),R(9.6,22.6)]; F=lambda A,B:[[A[i],A[(i+1)%n_],B[(i+1)%n_],B[i]] for i in range(n_)]       # the sandbags are the raised part of the rim
poly('bast',F(S[0],S[1]),(*b,10)); poly('bast',F(S[1],S[2])+[S[3]],DOWN); poly('bast',F(S[2],S[3]),(*b,24),inside=True); n_=8; SH.append((R(12.4,G),R(11.0,25.9),R(10.0,25.9),R(10.0,22.3)))
body('drum',oc(*C,18.15,16,88.2),oc(*C,17.5,16,90.2))                       # cornice that closes the gap under the dome
body('oct',oc(*C,20.45,8,78.5),oc(*C,20.25,8,80.75))                            # cornice over the eight-sided floors
z3=80.3; o8=oc(*C,19.9,8,0); SH.append((at([p[:2] for p in o8],55),at(off([p[:2] for p in o8],1.4),z3),*D0['sh']))
cube('keep',27.6,32.4,30.6,34.6,50,54.1); body('keep',oc(30,32,3.5,6,43.1),oc(30,32,3.0,6,45.2)); cube('keep',28.7,31.3,30.7,33.3,45.2,50,top=False); cube('keep',10.5,17,23,26,45.2,45.9)
H_=lambda n,x0,x1,y0,y1,z0,z1,i:(n,H.slopeq(x0,x1,y0,y1,z0,z1,i)); hallq,keepq,tflq,tbrq,tblq=H_('hall',-46,3,7,53,G,54,2.5),H_('keep',1,43,10,51,G,30,2),H_('tfl',-66,-43,-64,-41,G,33,2.2),H_('tbr',43,66,34,57,G,48,3),H_('tbl',-66,-44,34,57,G,31,2)
octq=('oct',[((*a,55),(*c,55),(*d,79.5),(*e,79.5)) for p in [[q[:2] for q in oc(*C,20.3,8,0)]] for s in [off(p,1.5)] for a,c,d,e in ((p[i],p[(i+1)%8],s[(i+1)%8],s[i]) for i in range(8))])
def hits(L_): [hole(n,Q[k],u,v,r) for (n,Q),k,u,v,r in L_]
if DMG: hits(((hallq,0,.2,.62,3.6),(hallq,3,.5,.5,4.4),(hallq,2,.4,.55,4),(keepq,1,.5,.62,4),(tflq,0,.35,.6,3),(tbrq,1,.45,.6,3.6),(octq,6,.45,.5,3.4),(tblq,2,.5,.5,3)))
if DMG==2: hits(((hallq,0,.62,.8,4.6),(hallq,3,.2,.75,4),(hallq,2,.75,.3,5),(keepq,0,.75,.55,4.4),(keepq,1,.2,.35,3.6),(keepq,2,.5,.55,4.8),(tflq,1,.55,.75,3.8),(tflq,3,.4,.4,3.6),(tbrq,0,.5,.72,4.2),(tbrq,2,.45,.5,4.4),(tbrq,1,.55,.25,3),(tblq,3,.5,.6,4),(octq,7,.5,.45,4.2),(octq,5,.5,.55,4),(octq,2,.5,.5,4.4),(('gate',H.slopeq(-27,27,-17,12,G,22,1.2)),1,.55,.5,3.2))); rubble(((4,-36,G,7),(-22,-26,G,5),(36,-20,G,6),(-52,-8,G,4),(24,2,22.3,3),(12,62,-.1,4)))
if DMG==2: [stick('dome',V((C[0]+D0['rz'](u)*math.cos(a),C[1]+D0['rz'](u)*math.sin(a),D0['c'][2]+D0['h']*u)),V((C[0]+D0['rz'](u+.16)*.97*math.cos(a+.03),C[1]+D0['rz'](u+.16)*.97*math.sin(a+.03),D0['c'][2]+D0['h']*(u+.16))),.28,'lampface') for a in (.9,1.7,2.3,3.0,3.8,4.6,-.9,-.3) for u in (cut(a)-.02,)]
# yard floor: only what can be seen of it, and the trodden edge
poly('slab',[[(*p,G) for p in rect(*q)] for q in ((-66,66,-66,-17),(-66,-27,-17,7),(27,66,-17,10),(-66,-46,7,58),(43,66,10,58),(-46,43,51,58))],DOWN)
I_=rect(-66,66,-66,58); O_=[(-66,-72.5),(66,-72.5),(72.5,-66),(72.5,58),(66,64.5),(-66,64.5),(-72.5,58),(-72.5,-66)]; E_=[I_[0],I_[1],I_[1],I_[2],I_[2],I_[3],I_[3],I_[0]]
poly('slab',[[(*E_[i],G),(*O_[i],-.25),(*O_[(i+1)%8],-.25),(*E_[(i+1)%8],G)] if i%2==0 else [(*E_[i],G),(*O_[i],-.25),(*O_[(i+1)%8],-.25)] for i in range(8)],DOWN,tag='small')
for x,y,z,r in ((0,-45,1.15,15),(-34,-20,1.15,14),(38,-26,1.15,15),(0,-28,1.15,11),(52,0,1.15,14)): shine('spot',[(x-r,y-r,z),(x+r,y-r,z),(x+r,y+r,z),(x-r,y+r,z)])
# what the Fortified Structure upgrade adds (only in the GARRISONED models): sandbags at the walls, on the roofs and at the gate, scrap iron, tank traps
P.g='fort'; [H.bags(P,p,n) for p,n in (([(-41,-64.2,0),(-20.5,-64.6,0)],6),([(20.5,-64.6,0),(40.5,-64.2,0)],6),([(65.6,-37,0),(65.6,-9,0)],6),([(65.6,14,0),(65.6,31,0)],6),([(-65.6,2,0),(-65.6,31,0)],5),([(11.5,-31,G),(21,-31,G),(25.5,-24,G)],5),([(-11.5,-31,G),(-21,-31,G)],5),([(8,13.4,32.8),(33,13.4,32.8)],2),([(-41,10.8,57),(-32,10.8,57)],1))]
[H.hedgehog(P,x,y,.4,3.6,t) for x,y,t in ((72,-28,.2),(72.5,-16,1.0),(72,22,.6),(-15,-70,.4),(15.5,-70,1.2))]; [H.sheetp(P,(x,y),(x+5.2,y+.1),8.2,z,m) for x,y,z,m in ((-61.8,-63.9,9.5,'scrap'),(-56,-63.6,9.3,'scrapb'),(-61,-62.9,18.6,'scrapb'),(-53.6,-62.9,18.4,'scrap'))]
P.parts.pop('_drop',None); type(P).add=old_add; P.g='slab'
old_obj=L.obj
def obj(me,n,*a):
    o=old_obj(me,n,*a)
    if n=='hi_fort': o.visible_shadow=False                            # the upgrade is not always there: no shade from it on the walls
    return o
L.obj=obj
if __name__=='__main__':
    print('flags',T.FLAGS,'team',len(TEAM),'glow',len(GLOW),flush=True)
    L.run(tuple(eval(os.environ['CAM'])) if os.environ.get('CAM') else ((0,6,45),(150,-330,290),50),tiles=T.tiles,dens=dict(slab=.6,yard=.7,fort=.5),cage=dict(cloth=.6,dome=.9,dome_in=.6))
