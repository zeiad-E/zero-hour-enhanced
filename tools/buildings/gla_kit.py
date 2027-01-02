"""GLA materials (mud brick, desert stone, tarpaulin, beaten copper...) and shapes, on top of real.py. Front looks to -y, 1 unit = about 25 cm"""
import sys, os, bmesh; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import real; from real import *
from mathutils import noise as _n
M=real.M
M.update(mud=('mud',(196,164,118),(172,140,98),.95,0),mudd=('mud',(168,136,98),(146,116,80),.95,0),mudroof=('earth',(178,146,104),(150,120,84),1,0),brick=('brick',(172,126,96),(148,106,80),.95,0),plate=('metal',(138,104,76),(112,84,62),.7,.2),plateb=('metal',(128,124,112),(106,100,88),.6,.25),pave=('pave',(176,150,114),(150,126,94),.95,0),earth=('earth',(170,136,94),(146,114,78),1,0),
  cliff=('cliff',(182,144,104),(154,118,84),1,0),brass=('metal',(182,138,78),(138,102,60),.42,.35),copper=('metal',(168,112,66),(132,88,54),.5,.3),wood=('wood',(134,100,64),(104,76,48),.85,0),woodd=('wood',(104,76,50),(80,58,38),.85,0),tile=('tile',(40,66,112),(32,54,92),.45,0),
  tarp=('cloth',(168,112,64),(144,92,52),.95,0),tarpg=('cloth',(112,110,78),(92,92,64),.95,0),tarpt=('cloth',(42,72,126),(34,60,106),.95,0),scrap=('rib',(150,112,82),(120,80,56),.7,.2),scrapb=('rib',(126,134,128),(104,104,94),.6,.3),rug=('rug',(150,62,46),(122,48,38),.95,0),rugb=('rug',(168,120,60),(140,98,48),.95,0),khaki=('metal',(112,112,76),(92,92,62),.6,.05),tyre=('flat',(58,56,53),(46,44,42),.95,0),rope=('flat',(150,128,92),(130,110,80),.95,0),block=('brick',(160,152,136),(136,128,112),.95,0))
kit.MATS[:]=list(M)
def finish_look(mats):
    """patterns that real.look() does not know: laid over its own weathering"""
    for name,(kind,c1,c2,_,_) in M.items():
        if kind not in ('mud','brick','pave','cliff','wood','tile','cloth','earth','rug') and name!='brass' or name in ('flag','rock','grass','sand','bag'): continue
        m=mats[name]; N=m.node_tree.nodes; K=m.node_tree.links; B=next(n for n in N if n.type=='BSDF_PRINCIPLED'); c=B.inputs['Base Color'].links[0].from_socket; bp=next(n for n in N if n.type=='BUMP'); h=bp.inputs['Height'].links[0].from_socket
        def put(s,v): K.new(v,s) if not isinstance(v,(int,float,tuple)) else setattr(s,'default_value',v)
        def ma(op,a,b=None): n=N.new('ShaderNodeMath'); n.operation=op; put(n.inputs[0],a); b is None or put(n.inputs[1],b); return n.outputs[0]
        def mix(f,a,b,mode='MIX'): n=N.new('ShaderNodeMix'); n.data_type='RGBA'; n.blend_type=mode; q=[i for i in n.inputs if i.enabled]; [put(s,v) for s,v in zip(q,(f,a,b))]; return [o for o in n.outputs if o.enabled][0]
        def step(v,a,b): n=N.new('ShaderNodeMapRange'); n.interpolation_type='SMOOTHSTEP'; put(n.inputs[0],v); n.inputs[1].default_value=a; n.inputs[2].default_value=b; return n.outputs[0]
        g=N.new('ShaderNodeNewGeometry'); p=N.new('ShaderNodeSeparateXYZ'); K.new(g.outputs['Position'],p.inputs[0]); X,Y,Z=p.outputs; nn=N.new('ShaderNodeSeparateXYZ'); K.new(g.outputs['True Normal'],nn.inputs[0]); side=ma('GREATER_THAN',ma('ABSOLUTE',nn.outputs[0]),ma('ADD',ma('ABSOLUTE',nn.outputs[1]),.03))      # the small lead settles walls at exactly 45 degrees
        U=ma('ADD',ma('MULTIPLY',Y,side),ma('MULTIPLY',X,ma('SUBTRACT',1,side))); wall=ma('LESS_THAN',ma('ABSOLUTE',nn.outputs[2]),.6)
        def at(x,y,z): n=N.new('ShaderNodeCombineXYZ'); [put(s,v) for s,v in zip(n.inputs,(x,y,z))]; return n.outputs[0]
        def noise(s,d=4,sz=None,o=0): n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1; n.inputs['Detail'].default_value=d; v=N.new('ShaderNodeVectorMath'); v.operation='MULTIPLY_ADD'; K.new(g.outputs['Position'],v.inputs[0]); v.inputs[1].default_value=(s,s,sz or s); v.inputs[2].default_value=(o,o,o); K.new(v.outputs[0],n.inputs['Vector']); return n.outputs[0]
        def bricks(w,r,mo,a,b,mc): n=N.new('ShaderNodeTexBrick'); K.new(at(U,Z,0),n.inputs['Vector']); [setattr(n.inputs[k],'default_value',v) for k,v in {'Scale':1,'Brick Width':w,'Row Height':r,'Mortar Size':mo,'Mortar Smooth':.3,'Color1':a,'Color2':b,'Mortar':mc}.items()]; return n.outputs
        if kind in ('mud','brick'):
            k=ma('MULTIPLY',step(noise(.075,7,.12,o=3),.55,.585),wall) if kind=='mud' else wall
            col,fac=(bricks(2.6,1.15,.11,(1.02,.84,.68,1),(.86,.70,.56,1),(.62,.52,.42,1)) if kind=='mud' else bricks(2.3,1.3,.10,(1.08,1.06,1.04,1),(.82,.80,.78,1),(1.15,1.2,1.25,1) if name=='brick' else (.66,.64,.62,1)))[:2]
            
            if kind=='mud':
                c=mix(1.0,c,mix(step(noise(.16,7,o=21),.38,.62),(.86,.82,.77,1),(1.14,1.13,1.10,1)),'MULTIPLY'); n=N.new('ShaderNodeTexVoronoi'); n.feature='DISTANCE_TO_EDGE'; v=N.new('ShaderNodeVectorMath'); v.operation='MULTIPLY_ADD'; nc=N.new('ShaderNodeTexNoise'); nc.inputs['Scale'].default_value=.4; nc.inputs['Detail'].default_value=5; K.new(g.outputs['Position'],nc.inputs['Vector']); K.new(nc.outputs[1],v.inputs[0]); v.inputs[1].default_value=(.5,.5,.5); sc=N.new('ShaderNodeVectorMath'); sc.operation='SCALE'; sc.inputs['Scale'].default_value=.16; K.new(g.outputs['Position'],sc.inputs[0]); K.new(sc.outputs[0],v.inputs[2]); K.new(v.outputs[0],n.inputs['Vector']); n.inputs['Scale'].default_value=1; q=ma('MULTIPLY',ma('SUBTRACT',1,step(n.outputs[0],.004,.018)),step(noise(.07,3,o=40),.50,.58)); c=mix(ma('MULTIPLY',q,.6),c,(.10,.065,.04,1)); h=ma('SUBTRACT',h,ma('MULTIPLY',q,.3))
            c=mix(k,c,mix(1.0,c,col,'MULTIPLY')); h=ma('ADD',h,ma('SUBTRACT',ma('MULTIPLY',ma('SUBTRACT',1,k),.30),ma('MULTIPLY',ma('MULTIPLY',fac,k),.16))); h=ma('ADD',h,ma('MULTIPLY',noise(.5,4),.35))
        if kind=='pave':
            v=[]; 
            for f in ('F1','DISTANCE_TO_EDGE'): n=N.new('ShaderNodeTexVoronoi'); n.feature=f; n.inputs['Scale'].default_value=.19; n.inputs['Randomness'].default_value=.75; K.new(g.outputs['Position'],n.inputs['Vector']); v.append(n.outputs)
            s=N.new('ShaderNodeSeparateColor'); K.new(v[0]['Color'],s.inputs[0]); j=ma('SUBTRACT',1,step(v[1][0],.015,.06)); sand=step(noise(.05,5,o=8),.50,.62); c=mix(.8,c,mix(s.outputs[0],(.80,.79,.78,1),(1.14,1.12,1.08,1)),'MULTIPLY'); c=mix(ma('MULTIPLY',j,.75),c,(.20,.135,.075,1)); c=mix(ma('MULTIPLY',sand,.85),c,(.42,.29,.165,1)); h=ma('SUBTRACT',h,ma('MULTIPLY',ma('MULTIPLY',j,ma('SUBTRACT',1,sand)),.35))
        if name=='brass':                                    # green and brown run-off from the top and the seams
            q=ma('MULTIPLY',step(noise(.9,5,.07,12),.50,.66),step(noise(.07,4,o=6),.36,.58)); c=mix(ma('MULTIPLY',q,.50),c,(.19,.25,.185,1)); q=ma('MULTIPLY',step(noise(.35,7,o=31),.54,.70),.45); c=mix(q,c,(.20,.105,.045,1))
        if kind=='rug':
            d=ma('ADD',ma('ABSOLUTE',ma('SUBTRACT',ma('FRACT',ma('DIVIDE',U,2.4)),.5)),ma('ABSOLUTE',ma('SUBTRACT',ma('FRACT',ma('DIVIDE',Z,3.2)),.5))); k=ma('MULTIPLY',ma('LESS_THAN',d,.42),ma('GREATER_THAN',d,.27)); c=mix(ma('MULTIPLY',k,.7),c,(.50,.38,.23,1)); k=ma('LESS_THAN',ma('FRACT',ma('DIVIDE',Z,6.4)),.09); c=mix(ma('MULTIPLY',k,.7),c,(.10,.07,.06,1))
        if kind=='earth': h=ma('ADD',h,ma('MULTIPLY',noise(.35,6),.6))
        if kind=='cliff':
            z=ma('ADD',Z,ma('MULTIPLY',noise(.05,4),7)); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1; n.inputs['Detail'].default_value=5; K.new(at(ma('MULTIPLY',X,.02),ma('MULTIPLY',Y,.02),ma('MULTIPLY',z,.55)),n.inputs['Vector']); b=n.outputs[0]; c=mix(1.0,c,mix(step(b,.34,.66),(.86,.82,.78,1),(1.12,1.11,1.09,1)),'MULTIPLY'); h=ma('ADD',ma('ADD',h,ma('MULTIPLY',b,1.5)),ma('MULTIPLY',noise(.28,8),1.3)); n=N.new('ShaderNodeTexVoronoi'); n.feature='DISTANCE_TO_EDGE'; w=noise(.2,6,o=5); K.new(at(ma('ADD',ma('MULTIPLY',X,.13),ma('MULTIPLY',w,1.1)),ma('ADD',ma('MULTIPLY',Y,.13),ma('MULTIPLY',w,1.1)),ma('MULTIPLY',Z,.055)),n.inputs['Vector']); n.inputs['Scale'].default_value=1; q=ma('MULTIPLY',ma('SUBTRACT',1,step(n.outputs[0],.0,.05)),ma('LESS_THAN',nn.outputs[2],.8)); c=mix(ma('MULTIPLY',q,.42),c,(.14,.085,.05,1)); h=ma('SUBTRACT',h,ma('MULTIPLY',q,1.2)); c=mix(1.0,c,mix(step(noise(.6,8),.3,.7),(.86,.85,.84,1),(1.12,1.12,1.12,1)),'MULTIPLY'); c=mix(ma('MULTIPLY',step(nn.outputs[2],.75,.97),.6),c,(.42,.29,.165,1))
        if kind=='wood':
            b=ma('ADD',noise(1.6,4,.12),0); c=mix(1.0,c,mix(step(b,.35,.65),(.72,.70,.68,1),(1.2,1.2,1.2,1)),'MULTIPLY'); h=ma('ADD',h,ma('MULTIPLY',b,.12))
        if kind=='tile':
            u=ma('ABSOLUTE',ma('SUBTRACT',ma('FRACT',ma('DIVIDE',U,2.6)),.5)); q=ma('ABSOLUTE',ma('SUBTRACT',ma('FRACT',ma('DIVIDE',Z,2.6)),.5)); d=ma('ADD',u,q); k=ma('ADD',ma('MULTIPLY',ma('LESS_THAN',d,.40),ma('GREATER_THAN',d,.28)),ma('LESS_THAN',d,.11)); c=mix(ma('MULTIPLY',k,.85),c,(.62,.54,.40,1))
        if name in ('tarp','tarpg','tarpt'): h=ma('ADD',h,ma('MULTIPLY',noise(.55,4),.4))
        bp.inputs['Strength'].default_value=.6; K.new(h,bp.inputs['Height']); K.new(c,B.inputs['Base Color'])
# --- shapes
def gdish(P,*a_,back='white',**k):
    """dish with a pale back"""
    n=len(P.hi.faces); dish(P,*a_,**k); P.hi.faces.ensure_lookup_table(); i,j=kit.MATS.index('steel'),kit.MATS.index(back)
    for f in P.hi.faces[n:]:
        if f.material_index==i: f.material_index=j
def nz(p,s=.11,o=0): return _n.noise(V(p)*s+V((o,o*1.7,o*.3)))
def ring(pts,i,z,r=1.0,stepl=3.0):
    """a polygon pulled in by i, corners rounded by r, cut into pieces of about stepl; always the same number of points"""
    n=len(pts); q=[V((*p[:2],0)) for p in pts]; out=[]; C=[]
    for k in range(n):
        a,b,c=q[k-1],q[k],q[(k+1)%n]; d,e=(b-a).normalized(),(c-b).normalized(); m=V((-d.y-e.y,d.x+e.x,0)); m=m/max(1+d.dot(e),.2); C.append((b+m*i,d,e))
    for k in range(n):
        b,d,e=C[k]; nb,nd,_=C[(k+1)%n]; out+=[b-d*r,b-d*r*.3+e*r*.3,b+e*r]; L=(Vq(pts[(k+1)%n])-Vq(pts[k])).length; m=max(1,round(L/stepl)); A,B_=b+e*r,nb-nd*r; out+=[A.lerp(B_,t/m) for t in range(1,m)]
    return [V((p.x,p.y,z)) for p in out]
def Vq(p): return V((p[0],p[1],0))
def adobe(P,pts,z0,z1,i=0,r=1.0,wob=.35,mat='mud',top=.7,sag=0):
    """hand-made wall block: slightly uneven, sloping in by i, soft top edge. pts: outline counter-clockwise (or (x0,x1,y0,y1))"""
    if not isinstance(pts[0],(tuple,list,V)): pts=rect(*pts)
    h=z1-z0; n=max(2,round(h/3.2)); R=[]
    for k in range(n+3):
        t=min(k/n,1) if k<=n else 1; q=i*t; z=z0+(h-top)*t
        if k==n+1: q+=top*.35; z=z1-top*.3
        if k==n+2: q+=top; z=z1
        rr=ring(pts,q,z,r); c=sum(rr,V())/len(rr); o=[]
        for p in rr: w=nz(p)*wob*2+nz(p,.35,4)*wob*.6; d=(p-c); d.z=0; d=d.normalized(); o.append(p+d*w*(0 if k==n+2 else 1)+V((0,0,(nz((p.x,p.y,0),.09,9)*sag if k>=n else 0))))
        R.append(o)
    a,b=V((pts[1][0]-pts[0][0],pts[1][1]-pts[0][1],0)),V((pts[2][0]-pts[1][0],pts[2][1]-pts[1][1],0)); a,b=(a,b) if a.length>b.length else (b,a); d=a.normalized(); c=sum((Vq(p) for p in pts),V())/len(pts); l=max(a.length/2-b.length/2,.3); o=[]
    for p in rr: q=c+d*min(max((p-c).dot(d),-l),l); o.append(V((q.x,q.y,z1+nz((q.x,q.y,0),.09,9)*sag)))    # the top closes along its middle line
    R.append(o); bm=P.hi; vs=[[bm.verts.new(p) for p in o] for o in R]; n=len(rr); k=kit.MATS.index(mat)     # not through add(): its search for the outside is fooled by the closed top
    for u,v in zip(vs,vs[1:]):
        for j in range(n): f=bm.faces.new((u[j],u[(j+1)%n],v[(j+1)%n],v[j])); f.material_index=k; f.smooth=True
    bmesh.ops.remove_doubles(bm,verts=vs[-1],dist=.04)
def awall(P,a,b,h,t=4.0,z=1.0,i=.6,mat='mud',sag=1.2,**k):
    """a free-standing mud wall from a to b"""
    a,b=V((*a,0)),V((*b,0)); d=(b-a).normalized(); s=V((-d.y,d.x,0))*t/2; adobe(P,[tuple(p)[:2] for p in (a-s,b-s,b+s,a+s)],z,z+h,i,.8,.3,mat,1.0,sag,**k)
def tower(P,x0,x1,y0,y1,z0,z1,i=2.0,horns=True,floor=True,mat='mud',gap=True,tp=1.7):
    """corner tower: sloping walls, parapet with raised corners. Gives back the height of its floor and the inner rectangle"""
    adobe(P,(x0,x1,y0,y1),z0,z1,i,1.4,.4,mat,.5); a,b,c,d=x0+i,x1-i,y0+i,y1-i; bx(P,a+1,b-1,c+1,d-1,z1-.3,z1+.15,'mudroof',0); ph=3.0
    for q in ((a,b,c,c+tp),(a,b,d-tp,d),(a,a+tp,c,d),(b-tp,b,c,d)): adobe(P,q,z1-1,z1+ph,.1,.5,.12,mat,.5,.6)
    if horns:
        for X,Y in ((a,c),(b,c),(b,d),(a,d)): sx,sy=(1 if X==a else -1),(1 if Y==c else -1); adobe(P,(min(X,X+sx*4),max(X,X+sx*4),min(Y,Y+sy*4),max(Y,Y+sy*4)),z1-1,z1+ph+3.4,.5,.6,.15,mat,.9)
    return z1+.15,(a,b,c,d)
def toron(P,x0,x1,y0,y1,z0,z1,i,zs,sides='FRBL',n=5,out=2.2):
    """rows of wooden beam ends that stick out of a sloping tower"""
    for z in zs:
        q=i*(z-z0)/(z1-z0); a,b,c,d=x0+q,x1-q,y0+q,y1-q
        for k in range(n):
            t=(k+.5)/n; W=dict(F=((a+(b-a)*t,c,z),(0,-1,0)),B=((a+(b-a)*t,d,z),(0,1,0)),L=((a,c+(d-c)*t,z),(-1,0,0)),R=((b,c+(d-c)*t,z),(1,0,0)))
            for s in sides: p,o=W[s]; p,o=V(p),V(o); beam(P,p-o*1.0,p+o*(out+nz(p,.9)*.8),.42,'wood',8)
def shutter(P,p,o,w,h,mat='wood',frame='mudd'):
    """small window in a thick wall: frame, shutters of boards, sill. p: middle of the lower edge, o: outward"""
    p,o=V(p),V(o).normalized(); s=V((-o.y,o.x,0)); B=lambda a,b,c,d,e,f,m,v=.06:P.loft([[p+s*q+V((0,0,r))+o*x for q,r in ((a,c),(b,c),(b,d),(a,d))] for x in (e,f)],mat=m,bevel=v)
    B(-w/2-.8,-w/2,-.3,h+.3,-1,.55,frame,.15); B(w/2,w/2+.8,-.3,h+.3,-1,.55,frame,.15); B(-w/2-1.3,w/2+1.3,h,h+.95,-1,.75,'woodd',.1); B(-w/2-1.1,w/2+1.1,-.9,-.1,-1,.95,frame,.15); n=max(2,round(w/.8)); [B(-w/2+w*k/n+.04,-w/2+w*(k+1)/n-.04,0,h,-1,.18+.06*(k%2),mat,.03) for k in range(n)]; [B(-w/2,w/2,q-.2,q+.2,-1,.36,'woodd',.03) for q in (h*.2,h*.8)]
def archpts(w,z0,zs,za,n=9):
    """pointed arch: half width w, straight up to zs, top at za"""
    L=[(-w,z0),(-w,zs)]; Tm=1.13; Q=[(-w+w*(1-math.cos(t))/(1-math.cos(Tm)),zs+(za-zs)*math.sin(t)/math.sin(Tm)) for t in (Tm*k/n for k in range(1,n+1))]; return L+Q+[(-x,z) for x,z in Q[-2::-1]]+[(w,zs),(w,z0)]
def archwall(P,x,y0,y1,z0,hw,zt,w,zs,za,mat):
    """wall with a pointed opening"""
    A=archpts(w,z0,zs,za); bx(P,x-hw,x-w,y0,y1,z0,zt,mat,.2); bx(P,x+w,x+hw,y0,y1,z0,zt,mat,.2)
    for (a,b),(c,d) in zip(A[1:-2],A[2:-1]): c-a>.001 and P.loft([[(x+a,y,b),(x+c,y,d),(x+c,y,zt),(x+a,y,zt)] for y in (y0,y1)],mat=mat,bevel=0)
def tarp(P,c,sag=2.5,mat='tarp',n=14,pull=1.3,wave=.35,seed=0,ropes=0):
    """cloth between four points, hanging through, edges drawn in"""
    a,b,c_,d=map(V,c); T=[]; m=(a+b+c_+d)/4
    for j in range(n+1):
        for i in range(n+1):
            u,v=i/n,j/n; p=(a*(1-u)+b*u)*(1-v)+(d*(1-u)+c_*u)*v; f=4*u*(1-u); g=4*v*(1-v); p=p+((b-a).normalized()*(.5-u)*2*g+(d-a).normalized()*(.5-v)*2*f)*pull*(1 if max(abs(u-.5),abs(v-.5))>.01 else 0); p.z-=sag*(f*g*.75+(f+g)*.22); p.z+=wave*(f+g)*math.sin(u*9+v*5+seed)*.6+nz(p,.3,seed)*wave; T.append(p)
    w=n+1; F=[[j*w+i,j*w+i+1,(j+1)*w+i+1,(j+1)*w+i] for j in range(n) for i in range(n)]; L=len(T); e=[i for i in range(w)]+[j*w+n for j in range(1,w)]+[n*w+i for i in range(n-1,-1,-1)]+[j*w for j in range(n-1,0,-1)]; P.add(T+[p-V((0,0,.18)) for p in T],F+[[q+L for q in x] for x in F]+[[e[i],e[(i+1)%len(e)],e[(i+1)%len(e)]+L,e[i]+L] for i in range(len(e))],mat=mat,smooth=True,bevel=0)
def pole(P,x,y,z0,z1,r=.38,mat='wood'): beam(P,(x,y,z0),(x+nz((x,y,0),.7)*.8,y+nz((x,y,5),.7)*.8,z1),r,mat,8)
def sheetp(P,a,b,h,z,mat='scrap',e=.25,tilt=0):
    """one sheet of corrugated iron standing between a and b"""
    a,b=V((*a,z)),V((*b,z+tilt)); s=(b-a).cross(V((0,0,1))).normalized(); P.loft([[p+s*q for p in (a,b,b+V((0,0,h)),a+V((0,0,h)))] for q in (0,e)],mat=mat,bevel=.04)
def tyres(P,x,y,z,n,seed=0):
    r=random.Random(seed)
    for k in range(n): hoop(P,(x+r.uniform(-.3,.3),y+r.uniform(-.3,.3),z+1.15*k),(0,0,1),[(.05,1.1),(.0,1.5),(.15,2.1),(.55,2.3),(.95,2.1),(1.1,1.5),(1.05,1.1)],22,'tyre')
def dome(P,c,r,h,mat='brass',seg=72,ribs=24,rib=.28,prof=None):
    """full round dome, slightly pointed, with raised seams and rows of plates"""
    f=prof or (lambda t:(math.cos(t)**.82 if t<math.pi/2-1e-6 else 0,math.sin(t))); S=[(h*f(math.pi/2*k/26)[1],max(r*f(math.pi/2*k/26)[0],.05)) for k in range(27)]; P.lathe(c,(0,0,1),S,seg,mat=mat); c=V(c)
    for k in range(ribs): t=2*math.pi*k/ribs; d=V((math.cos(t),math.sin(t),0)); path(P,[c+d*(q*1.003)+V((0,0,z)) for z,q in S[:-1:2]],rib,mat,6)
    return S
def flagp(P,x,y,z,h,w=10,H=6,mat='flag',d=1,seed=0):
    beam(P,(x,y,z),(x,y,z+h),.24,'wood',8); n=16; f=lambda u,v:(x+d*(.2+w*u*.93),y+1.1*math.sin(u*7+v*.8+seed)*u**.6,z+h-.4-H*v-1.6*u*u); P.add([f(i/n,j/6) for j in range(7) for i in range(n+1)],[[j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i] for j in range(6) for i in range(n)],mat=mat,smooth=True,bevel=0)
G=1.0
def banner(P,x0,x1,y,z0,z1,d=-1,mat='tarpt',axis='x'):
    """long cloth that hangs down a wall"""
    n,m=12,16; f=lambda u,v:(x0+(x1-x0)*u,y+d*(.5+.35*math.sin(u*11+v*2)*v+.5*v),z1-(z1-z0)*v+(.5*math.cos(u*9) if v==1 else 0)); g=lambda u,v:f(u,v) if axis=='x' else (f(u,v)[1],f(u,v)[0],f(u,v)[2]); P.add([g(i/n,j/m) for j in range(m+1) for i in range(n+1)],[[j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i] for j in range(m) for i in range(n)],mat=mat,smooth=True,bevel=0); beam(P,g(-.05,0),g(1.05,0),.25,'wood',8)
def base(P,pts,mat='pave',z=1.0,skirt=5.0,sk='earth'):
    """trodden yard with a soft uneven edge: no cut-off slab"""
    R=ring(pts,0,z,6,5); c=sum(R,V())/len(R); E=[p+(p-c).normalized()*(skirt*(.5+.9*abs(nz(p,.06,2)))+1) for p in R]; I=[p-(p-c).normalized()*3 for p in R]
    n=len(R); q=[V((p.x,p.y,z)) for p in I]; P.add(q,[list(range(n))],mat=mat,bevel=0); ou=[V((p.x,p.y,z-.05)) for p in R]; lo=[V((p.x,p.y,-.15)) for p in E]; mid=[a.lerp(b,.45)+V((0,0,.12)) for a,b in zip(ou,lo)]; P.add(q+ou+mid+lo,[[k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i] for k in range(3) for i in range(n)],mat=sk,smooth=True,bevel=0)
def crate(P,x,y,z,w=4,d=3.4,h=3,ang=0,mat='wood'):
    c,s=math.cos(ang),math.sin(ang); R=lambda a,b,e,f,g,i,m,v=.05:P.loft([[(x+X*c-Y*s,y+X*s+Y*c,Z) for X,Y in ((a,e),(b,e),(b,f),(a,f))] for Z in (g,i)],mat=m,bevel=v); R(-w/2,w/2,-d/2,d/2,z,z+h,mat); [R(-w/2-.12,w/2+.12,-d/2-.12,d/2+.12,q,q+.45,'woodd' if mat=='wood' else mat) for q in (z+.1,z+h-.5)]; [R(k*(w/2-.3)-.3,k*(w/2-.3)+.3,-d/2-.15,d/2+.15,z,z+h+.05,'woodd' if mat=='wood' else mat) for k in (1,-1)]
def sandnest(P,pts,z,rows=4): bags(P,[(*p,z) for p in pts],rows)
def mast(P,x,y,z,h,seed=1):
    """home-made radio mast: lattice, old TV aerials, wires"""
    lattice(P,x,y,z,h,1.7,.9,max(4,round(h/5)),'steel',.2); r=random.Random(seed)
    for q,w in ((.55,3.2),(.75,4.0),(.95,3.4)):
        Z=z+h*q; a=r.uniform(0,3.1); d=V((math.cos(a),math.sin(a),0)); s=V((-d.y,d.x,0)); p=V((x,y,Z)); beam(P,p-d*w,p+d*w,.14,'steel',6); [beam(P,p+d*t-s*(1.9-.2*k),p+d*t+s*(1.9-.2*k),.09,'steel',5) for k,t in enumerate((w*.35,w*.55,w*.75,w*.95,-w*.5))]
    beam(P,(x,y,z+h),(x,y,z+h+12),.12,'dsteel',6)
def watertank(P,x,y,z,r=3,h=6,mat='scrapb'): [bx(P,x+a*r*.6-.3,x+a*r*.6+.3,y+b*r*.6-.3,y+b*r*.6+.3,z,z+2.2,'rust',0) for a in (1,-1) for b in (1,-1)]; bx(P,x-r*.9,x+r*.9,y-r*.9,y+r*.9,z+2,z+2.4,'rust',.05); P.lathe((x,y,z+2.4),(0,0,1),[(0,r),(h*.3,r),(h*.3,r+.1),(h*.34,r+.1),(h*.34,r),(h*.66,r),(h*.66,r+.1),(h*.7,r+.1),(h*.7,r),(h,r),(h+.9,r*.35),(h+1.2,r*.3),(h+1.25,.05)],32,mat='white' if mat=='white' else 'tan'); path(P,[(x+r+.3,y,z+3),(x+r+.3,y,z+.4)],.2,'steel')

# --- things for the GLA yard
def merlons(P,a,b,z,n,h=3.0,w=2.6,t=1.7,mat='mud'):
    """row of rounded mud teeth on a wall"""
    a,b=V(a),V(b); d=(b-a).normalized(); s=V((-d.y,d.x,0))
    for i in range(n): c=a.lerp(b,(i+.5)/n); adobe(P,[(c+d*p*w/2+s*q*t/2)[:2] for p,q in ((-1,-1),(1,-1),(1,1),(-1,1))],z-.6,z+h*(1+nz(c,.5)*.35),.12,.35,.06,mat,.4)
def hall(P,x0,x1,y0,y1,z1,i=1.3,plinth=5,horn=4,teeth=0,wob=.45):
    """flat-roofed mud building with parapet, raised corners, plinth. Gives back its roof height and the inner rectangle"""
    adobe(P,(x0,x1,y0,y1),G,z1,i,1.6,wob,top=.4); adobe(P,(x0-1.1,x1+1.1,y0-1.1,y1+1.1),G,G+plinth,1.0,1.8,.4,'mudd'); a,b,c,d=x0+i,x1-i,y0+i,y1-i; bx(P,a+1,b-1,c+1,d-1,z1-.4,z1+.1,'mudroof',0); t=1.8
    for q in ((a,b,c,c+t),(a,b,d-t,d),(a,a+t,c,d),(b-t,b,c,d)): adobe(P,q,z1-1.2,z1+2.8,.1,.6,.18,'mud',.6,.5)
    if horn:
        for x,y in ((a,c),(b,c),(b,d),(a,d)): sx,sy=(1 if x==a else -1),(1 if y==c else -1); adobe(P,(min(x-sx*.3,x+4.6*sx),max(x-sx*.3,x+4.6*sx),min(y-sy*.3,y+4.6*sy),max(y-sy*.3,y+4.6*sy)),z1-3,z1+3+horn,.6,.8,.2,'mud',1.0)
    if teeth: nx,ny=round((b-a-10)/teeth),round((d-c-10)/teeth); [merlons(P,(a+5,y,0),(b-5,y,0),z1+2.8,nx) for y in (c+t/2,d-t/2)]; [merlons(P,(x,c+5,0),(x,d-5,0),z1+2.8,ny) for x in (a+t/2,b-t/2)]
    return z1+.1,(a,b,c,d)
def melon(P,c,r,h,n=16,mat='brass',bulge=.055,sub=6):
    """pointed dome of swelling ribs, full round"""
    K=[(-.02,.965),(0,1),(.16,1.045),(.34,1.015),(.52,.89),(.68,.69),(.82,.45),(.93,.225),(1,.05),(1.06,0)]; S=[]
    for k in range(1,len(K)-2):
        for j in range(4): t=j/4; p=[V((*K[q],0)) for q in (k-1,k,k+1,k+2)]; v=.5*(2*p[1]+(p[2]-p[0])*t+(2*p[0]-5*p[1]+4*p[2]-p[3])*t*t+(3*p[1]-p[0]-3*p[2]+p[3])*t**3); S.append((v.x,max(v.y,.02)))
    S.append(K[-2]); m=n*sub; f=lambda a:1-bulge*(1-abs(math.sin(a*n/2)))**2*1.6; at=lambda a,z,q,e=0:(c[0]+(r*q*f(a)+e)*math.cos(a),c[1]+(r*q*f(a)+e)*math.sin(a),c[2]+h*z); bm=P.hi; k=kit.MATS.index(mat); vs=[[bm.verts.new(at(2*math.pi*i/m,z,q)) for i in range(m)] for z,q in S]
    for u,v in zip(vs,vs[1:]):
        for i in range(m): g=bm.faces.new((u[i],u[(i+1)%m],v[(i+1)%m],v[i])); g.material_index=k; g.smooth=True
    for i in range(n): a=2*math.pi*i/n; path(P,[at(a,z,q,.02) for z,q in S[::2]],.2,mat,6)
    return lambda z:next((q0+(q1-q0)*(z-z0)/(z1-z0) for (z0,q0),(z1,q1) in zip(S,S[1:]) if z0<=z<=z1),0)*r
def spire(P,c,s=1,mat='brass'): P.lathe(c,(0,0,1),[(z*s,q*s) for z,q in ((0,2.6),(.8,2.7),(1.2,1.2),(2.2,1.0),(3,2.0),(4,2.0),(5,.9),(5.6,.8),(6.2,1.3),(7,1.3),(7.6,.5),(15,.08))],28,mat=mat)
def muddome(P,x,y,z,r): P.lathe((x,y,z),(0,0,1),[(0,r*1.08),(1.4,r*1.08),(1.5,r)]+[(1.5+r*.92*math.sin(t),max(r*math.cos(t),.04)) for t in (math.pi/2*k/12 for k in range(1,13))],40,mat='mud'); P.lathe((x,y,z+1.2+r*.92),(0,0,1),[(0,.9),(.8,.7),(1.4,.9),(2.2,.1)],14,mat='mudd')
def cable(P,a,b,sag=3,r=.1,n=10): a,b=V(a),V(b); p=[a.lerp(b,i/n)-V((0,0,sag*4*(i/n)*(1-i/n))) for i in range(n+1)]; [beam(P,u,v,r,'dsteel',5) for u,v in zip(p,p[1:])]; return p
def bunting(P,a,b,sag=3,n=10,mats=('tarpt','tarp','tarpt','mark')):
    """line of cloth pennants"""
    p=cable(P,a,b,sag,.08,n*2)
    for i in range(n): u,v=p[2*i],p[2*i+1]; P.add([u,v,(u+v)/2-V((0,0,2.3))],[[0,1,2]],mat=mats[i%len(mats)],bevel=0)
def lookout(P,p,o,w=7,h=8,d=3.4):
    """closed wooden bay window on brackets. p: middle of the lower edge on the wall, o: outward"""
    p,o=V(p),V(o).normalized(); s=V((-o.y,o.x,0)); B=lambda a,b,c,e,i,j,m,v=.06:P.loft([[p+s*q+V((0,0,z))+o*x for q,z in ((a,c),(b,c),(b,e),(a,e))] for x in (i,j)],mat=m,bevel=v); k=w/2
    B(-k,k,0,.7,-1.5,d+.3,'woodd',.1); B(-k+.2,k-.2,.7,h,-1.5,d-.25,'woodd',0); B(-k-.2,k+.2,h*.36,h*.36+.5,-1.5,d+.1,'wood'); B(-k-.2,k+.2,h-.6,h,-1.5,d+.1,'wood')
    [B(-k+w*i/4-.28,-k+w*i/4+.28,.7,h,d-.4,d+.05,'wood') for i in range(5)]; [B(-k+w*(i+.5)/12-.13,-k+w*(i+.5)/12+.13,h*.4,h-.5,d-.3,d-.05,'wood',0) for i in range(12)]; [B(-k+.2,k-.2,h*(.4+.09*i),h*(.4+.09*i)+.22,d-.3,d-.1,'wood',0) for i in range(1,6)]; n=7; [B(-k+.3+(w-.6)*i/n+.05,-k+.3+(w-.6)*(i+1)/n-.05,.8,h*.35,d-.3,d-.02,'wood',.03) for i in range(n)]
    for e in (1,-1): [B(min(e*(k-.1),e*(k+.12)),max(e*(k-.1),e*(k+.12)),.7,h,-1+(d+.6)*i/5,-1+(d+.6)*(i+.55)/5,'wood',0) for i in range(5)]; bar(P,p+s*e*(k-1)-V((0,0,3)),p+s*e*(k-1)+o*(d-.4),.34,'woodd')
    P.loft([[p+s*q+V((0,0,z))+o*x for x,z in ((-1.5,h+2.2),(d+1.2,h-.1),(d+1.2,h+.3),(-1.5,h+2.7))] for q in (-k-.9,k+.9)],mat='scrap',bevel=.05)
def aagun(P,x,y,z,ang=-1.57,el=.55):
    """twin-barrelled anti-aircraft gun on a cross mount"""
    c,s=math.cos(ang),math.sin(ang); W=lambda a,b,h:V((x+a*c-b*s,y+a*s+b*c,z+h)); B=lambda a0,a1,b0,b1,h0,h1,m,v=.08:P.loft([[W(a,b,h) for a,b in ((a0,b0),(a1,b0),(a1,b1),(a0,b1))] for h in (h0,h1)],mat=m,bevel=v)
    cyl(P,x,y,z,3.0,.7,'khaki',seg=28); cyl(P,x,y,z+.7,1.3,1.5,'khaki',seg=20); [bar(P,W(0,0,.5),W(5*a,5*b,.25),.34,'khaki') for a,b in ((.8,.6),(.8,-.6),(-.9,.5),(-.9,-.5))]; [cyl(P,*W(5*a,5*b,0),.8,.35,'khaki',seg=14) for a,b in ((.8,.6),(.8,-.6),(-.9,.5),(-.9,-.5))]
    B(-2.2,1.6,-1.7,1.7,2.0,2.6,'khaki'); [B(-1.2,1.0,e*1.9-.25,e*1.9+.25,2.2,5.0,'khaki') for e in (1,-1)]; B(-3.9,-2.1,-1.0,1.0,2.1,2.5,'woodd'); B(-4.1,-3.7,-1.0,1.0,2.4,4.2,'woodd'); D=V((c*math.cos(el),s*math.cos(el),math.sin(el)))
    for e in (1,-1): p=W(0,e*.75,4.3); bar(P,p-D*2.2,p+D*2.4,.52,'khaki'); beam(P,p+D*2.2,p+D*9.5,.24,'steel',10); beam(P,p+D*9.3,p+D*10.8,.40,'dsteel',10); B(-.9,.9,e*3.1-.8,e*3.1+.8,3.0,5.0,'green')
def missile(P,x,y,z,L=38,r=1.9):
    """ballistic missile on a home-made trolley, nose to the front (-y)"""
    a=V((0,-1,0)); c=V((x,y+L/2,z+5.2)); P.lathe(c,a,[(0,r*.72),(.3,r*.8),(1.2,r),(L*.70,r),(L*.80,r*.88),(L*.90,r*.55),(L*.975,r*.18),(L,.04)],32,mat='khaki'); [hoop(P,c+a*q,a,[(0,r-.1),(0,r+.1),(.45,r+.1),(.45,r-.1)],32,m) for q,m in ((1.3,'steel'),(L*.22,'khaki'),(L*.47,'khaki'),(L*.69,'team'),(L*.69+1,'mark'))]
    for k in range(4): t=math.pi/4+k*math.pi/2; d=V((math.cos(t),0,math.sin(t))); n=d.cross(a)*.14; P.loft([[q+n*e for q in (c+d*r*.8+a*.2,c+d*(r+2.5)-a*.6,c+d*(r+2.5)+a*1.4,c+d*r*.8+a*6)] for e in (-1,1)],mat='khaki',bevel=.04)
    for e in (1,-1): bx(P,x+e*1.9-.35,x+e*1.9+.35,y-L*.30,y+L*.42,z+2.1,z+2.9,'rust',.08); [P.lathe((x+e*2.5,y+q,z+1.55),(e,0,0),[(0,.8),(0,1.5),(.9,1.5),(.9,.8),(1.0,.1)],22,mat='tyre') for q in (-L*.22,-L*.13,L*.27,L*.36)]
    for q in (-L*.24,-.05*L,L*.16,L*.36): bx(P,x-2.6,x+2.6,y+q-.45,y+q+.45,z+1.9,z+2.9,'rust',.08); [P.loft([[(x+e*.5,y+q+w,z+2.8),(x+e*2.5,y+q+w,z+2.8),(x+e*2.5,y+q+w,z+4.9),(x+e*1.75,y+q+w,z+4.5),(x+e*1.0,y+q+w,z+3.5)] for w in (-.35,.35)],mat='woodd',bevel=.05) for e in (1,-1)]
    bar(P,(x,y-L*.30,z+2.4),(x,y-L*.44,z+1.2),.3,'rust')
def fueltank(P,x,y,z,L=18,r=3.2):
    a=V((0,-1,0)); P.lathe((x,y+L/2,z+r+2.6),a,[(0,.1),(.2,r*.55),(.7,r*.9),(1.1,r),(L-1.1,r),(L-.7,r*.9),(L-.2,r*.55),(L,.1)],36,mat='tan'); [hoop(P,(x,y+q,z+r+2.6),a,[(0,r-.1),(0,r+.14),(.5,r+.14),(.5,r-.1)],36,'rust') for q in (-L*.28,.2,L*.3)]
    for q in (-L*.28,L*.3): [bar(P,(x+e*2.6,y+q,z),(x+e*1.9,y+q,z+4.2),.32,'rust') for e in (1,-1)]; bx(P,x-3,x+3,y+q-.4,y+q+.4,z+2.3,z+3.0,'rust',.05)
    cyl(P,x,y,z+2*r+2.4,.9,.9,'rust',seg=16); path(P,[(x,y-L/2+.3,z+3.4),(x,y-L/2-1.6,z+3.4),(x,y-L/2-1.6,z+1.2)],.24,'rust')
def tunnel(P,x,y,z):
    """mouth of a tunnel: timbered hatch in a heap of dug-out earth, sandbags round it; the doors are closed"""
    n=28; R=[]
    for q,h in ((10.5,-.2),(8.6,1.5),(6.6,3.0),(5.0,3.5)): R.append([V((x+q*1.15*math.cos(t)*(1+nz((math.cos(t)*3,math.sin(t)*3,q),.5)*.25),y+q*math.sin(t)*(1+nz((math.cos(t)*3,math.sin(t)*3,q),.5,3)*.25),z+h)) for t in (2*math.pi*i/n for i in range(n))])
    P.loft(R,mat='earth',smooth=True,bevel=0); bx(P,x-4,x+4,y-7.6,y+3.6,z-.2,z+2.6,'woodd',.1); lo,hi=(y-8,z+2.4),(y+3.4,z+5.4); E=lambda x0,x1,e0,e1,m,v=.06:P.loft([[(q,lo[0],lo[1]+e0),(q,hi[0],hi[1]+e0),(q,hi[0],hi[1]+e1),(q,lo[0],lo[1]+e1)] for q in (x0,x1)],mat=m,bevel=v)
    P.front([(y-8,z),(y+3.6,z),(y+3.6,z+5.4),(y-8,z+2.4)],x-4,x+4,mat='woodd',bevel=.1); [E(x-3.8+.95*i+.05,x-3.8+.95*(i+1)-.05,0,.35+.08*(i%2),'wood',.03) for i in range(8)]; [E(q-.35,q+.35,0,.75,'woodd') for q in (x-4.1,x,x+4.1)]; [P.loft([[(x+a,lo[0]+(hi[0]-lo[0])*t+e,lo[1]+(hi[1]-lo[1])*t+f) for e,f in ((-.35,.4),(.35,.58),(.35,.86),(-.35,.68))] for a in (-3.9,3.9)],mat='rust',bevel=.03) for t in (.18,.82)]; hoop(P,(x+1,y-2.6,z+4.45),(0,-.25,1),[(0,.6),(.2,.6),(.2,.38),(0,.38)],14,'steel'); bags(P,[(x-6.2,y-6,z+.9),(x-6.2,y+4.6,z+1.6),(x+6.2,y+4.6,z+1.6),(x+6.2,y-6,z+.9)],3)
def speakers(P,x,y,z,dirs,r=1.5):
    for a in dirs: d=V((math.cos(a),math.sin(a),0)); P.lathe(V((x,y,z))+d*.4,d,[(0,.35),(1.2,.4),(2.2,.75),(3.0,r),(3.1,r),(2.3,.6),(1.4,.1)],20,mat='white')
def scaffold(P,x0,x1,y0,y1,z0,z1,levels):
    """wooden scaffold: poles, ledgers, boards"""
    for x in (x0,(x0+x1)/2,x1): [pole(P,x,y,z0,z1+1.5,.32) for y in (y0,y1)]
    for z in levels: [bar(P,(x0-1,y,z),(x1+1,y,z),.25,'wood') for y in (y0,y1)]; [bar(P,(x,y0-.8,z+.3),(x,y1+.8,z+.3),.22,'wood') for x in (x0,(x0+x1)/2,x1)]; n=3; [bx(P,x0-.8+.3*(i%2),x1+.8,y0+(y1-y0)*i/n+.1,y0+(y1-y0)*(i+1)/n-.1,z+.5,z+.85,'wood',.04) for i in range(n)]
    bar(P,(x0,y0-.3,z0),(x1,y0-.3,levels[-1]),.2,'wood')
def wladder(P,a,b,w=1.1): a,b=V(a),V(b); s=(b-a).cross(V((0,0,1))).normalized()*w; [beam(P,a+s*e,b+s*e,.2,'wood',6) for e in (1,-1)]; n=int((b-a).length/1.5); [beam(P,a.lerp(b,i/n)-s,a.lerp(b,i/n)+s,.14,'wood',6) for i in range(1,n)]
def hedgehog(P,x,y,z,r=3.4,t=0): c=V((x,y,z+r*.56)); [bar(P,c-d*r,c+d*r,.38,'rust') for d in (V((math.cos(t+q),math.sin(t+q),.72)).normalized() for q in (0,2.09,4.19))]
def rugw(P,x0,x1,y,z0,z1,d=-1,mat='rug',axis='x'): banner(P,x0,x1,y,z0,z1,d,mat,axis)
