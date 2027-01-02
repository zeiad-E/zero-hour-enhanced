"""The small power buildings in full detail: wind turbine and solar field of the US, wind tower and solar terraces of China.
blender -b --factory-startup --python green3d.py -- <uswind|ussun|cnwind|cnsun> <folder> <draft|final> [hero|night]
The front looks to -y. Every shape belongs to a piece (P.g), so that the game's version (greengame.py) can paint from the same shapes"""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import supply, powerplant as PP, airfield as A, real, china_hq as Q; from real import *; from barracks import Camp
PI=math.pi; rnd=random.Random(5)
M.update(cell=('new',(13,30,84),(30,66,150),.16,.25),back=('new',(150,160,172),(128,140,156),.35,.3),alu=('metal',(186,188,188),(160,162,162),.38,.55),navy=('metal',(34,58,112),(27,47,94),.45,.15),blade=('metal',(214,213,205),(198,196,186),.38,.05),lacq=('metal',(158,36,26),(126,26,19),.42,.05),lacqd=('metal',(104,26,20),(82,21,16),.5,.05),
  lantern=('emit',(236,34,14),(236,34,14),.5,0),warm=('emit',(255,196,110),(255,196,110),.5,0),tile=('stone',(146,70,42),(112,52,32),.6,0),tile2=('stone',(164,84,50),(126,60,38),.55,0),tile3=('stone',(152,76,45),(118,56,35),.55,0),goldn=('metal',(206,156,52),(178,128,40),.32,.55)); kit.MATS[:]=list(M)
def look3():
    """cells get the sheen of the sky: light bands that run across the panels"""
    m=real.look(); c=m['cell']; N=c.node_tree.nodes; K=c.node_tree.links; B=next(n for n in N if n.type=='BSDF_PRINCIPLED'); l=B.inputs['Base Color'].links[0].from_socket
    g=N.new('ShaderNodeNewGeometry'); d=N.new('ShaderNodeVectorMath'); d.operation='DOT_PRODUCT'; d.inputs[1].default_value=(.052,.02,.085); K.new(g.outputs['Position'],d.inputs[0]); w=N.new('ShaderNodeMath'); w.operation='PINGPONG'; w.inputs[1].default_value=.5; K.new(d.outputs['Value'],w.inputs[0]); r=N.new('ShaderNodeMapRange'); r.interpolation_type='SMOOTHSTEP'; r.inputs[1].default_value=.26; r.inputs[2].default_value=.5; r.inputs[4].default_value=.55; K.new(w.outputs[0],r.inputs[0])
    x=N.new('ShaderNodeMix'); x.data_type='RGBA'; i=[q for q in x.inputs if q.enabled]; K.new(r.outputs[0],i[0]); K.new(l,i[1]); i[2].default_value=(.055,.15,.40,1); K.new([q for q in x.outputs if q.enabled][0],B.inputs['Base Color']); return m
def bolts(P,z,r,n,mat='dsteel',s=.13): [bx(P,r*math.cos(a)-s,r*math.cos(a)+s,r*math.sin(a)-s,r*math.sin(a)+s,z-.1,z+.34,mat,0) for a in (2*PI*i/n for i in range(n))]
def lantern(P,x,y,z,r=1.2):
    beam(P,(x,y,z),(x,y,z-1),.08,'dsteel',5); P.lathe((x,y,z-1),(0,0,-1),[(0,r*.5),(.25,r*.55)],14,mat='goldn'); P.lathe((x,y,z-1.2),(0,0,-1),[(r*1.5*(1-math.cos(t))/2,max(.02,r*math.sin(t))*.72+r*.28) for t in (PI*i/8 for i in range(9))],16,mat='lantern'); P.lathe((x,y,z-1.2-r*1.5),(0,0,-1),[(0,r*.55),(.25,r*.5)],14,mat='goldn'); beam(P,(x,y,z-1.4-r*1.5),(x,y,z-2.8-r*1.5),.16,'lacq',6)
# --- the fan
def fan(P,z,R,cn,turn=PI/2+.14,short=(1,1,1)):
    """housing along y, hub in front at y=-7, three blades that turn about the y axis"""
    c=V((0,0,z)); P.g='nac'; skin='lacq' if cn else 'white'; trim='goldn' if cn else 'navy'; ring=lambda w,a,b:[(-w,a+.8),(-w+.8,a),(w-.8,a),(w,a+.8),(w,b-1.1),(w-1.1,b),(-w+1.1,b),(-w,b-1.1)]
    S=[(-5.2,2.3,-2.3,2.3),(-3.6,2.8,-2.65,2.75),(-.1,2.85,-2.65,2.85)],[(.05,2.85,-2.65,2.85),(5.5,2.8,-2.5,2.8)],[(5.65,2.78,-2.45,2.8),(8.6,2.15,-1.4,2.45)]
    for s in S: P.loft([[(x,y,z+k) for x,k in ring(w,a,b)] for y,w,a,b in s],mat=skin,bevel=.16)
    hoop(P,c+V((0,-1,0)),(0,-1,0),[(3.4,3.0),(4.3,2.75),(4.3,2.5),(3.4,2.5)],36,trim)
    for k in (1,-1):
        bx(P,*sorted((k*2.7,k*2.93)),.7,5.0,z-.95,z-.45,trim,.04); bx(P,*sorted((k*2.7,k*2.9)),5.9,8.1,z-.9,z+1.2,'black',0) if 0 else None
        [bx(P,*sorted((k*2.5,k*2.94)),5.95,7.9,z-1.0+j*.5,z-.74+j*.5,'dsteel',0) for j in range(5)]; bx(P,*sorted((k*2.7,k*2.95)),-3.2,-1.2,z-1.4,z+.9,skin,.08); bx(P,*sorted((k*2.9,k*3.02)),-1.55,-1.4,z-.5,z+.1,'black',0)
        star(P,(k*2.87,2.6,z+.95),(k,0,0),(0,0,1),1.25,'goldn' if cn else 'navy',.1)
    bx(P,-1.6,1.6,2.0,7.0,z+2.6,z+3.5,'alu' if not cn else 'goldn',.15); [bx(P,-1.5,1.5,2.35+j*.55,2.6+j*.55,z+3.4,z+4.0,'steel',.03) for j in range(8)]; rail(P,[(-1.9,1.6,z+2.7),(-1.9,-3.1,z+2.6),(1.9,-3.1,z+2.6),(1.9,1.6,z+2.7)],1.5,'steel')
    beam(P,(.9,7.7,z+2),(.9,7.7,z+5.2),.1,'steel',6); beam(P,(.1,7.7,z+5),(1.7,7.7,z+5),.07,'steel',6); [P.lathe((.9+q,7.7,z+5),(0,0,1),[(0,.05),(.1,.32),(.45,.32),(.5,.05)],10,mat='black') for q in (-.8,.8)]; beam(P,(-1.2,7.7,z+2),(-1.2,7.7,z+6.6),.07,'dsteel',5)
    for x,y in ((0,8.0),(0,-2.2)): cyl(P,x,y,z+2.2,.5,.9,'dsteel',seg=14); cyl(P,x,y,z+3.1,.52,.8,'redl',.34,14)
    P.g='rotor'; h=V((0,-5.4,z)); P.lathe(h,(0,-1,0),[(0,2.35),(2.6,2.35),(3.7,1.95),(4.6,1.15),(5.0,.02)],40,mat='goldn' if cn else 'blade',smooth=True); hoop(P,h,(0,-1,0),[(.15,2.5),(.55,2.5),(.55,2.2),(.15,2.2)],40,'dsteel'); hoop(P,h,(0,-1,0),[(2.45,2.43),(2.85,2.33),(2.85,2.1),(2.45,2.1)],40,'lacq' if cn else 'navy')
    for k in range(3):
        t=turn+2*PI*k/3; e=V((math.cos(t),0,math.sin(t))); g=V((-math.sin(t),0,math.cos(t))); d=V((0,-1,0)); L=R*short[k]; m=V((0,-7.2,z))
        pr=[(1.6,-.85,.85,.8,.0),(4.2,-.95,1.5,.75,.30),(.24*R,-1.3,2.6,.55,.30),(.5*R,-1.05,1.9,.40,.20),(.80*R,-.75,1.15,.28,.12),(.86*R,-.67,1.0,.25,.11),(.90*R,-.6,.88,.22,.10),(.96*R,-.45,.6,.16,.08),(R,-.15,.2,.07,.06)]; pr=[q for q in pr if q[0]<L-.5]+([(L,-.6,.9,.3,.1)] if L<R else [pr[-1]])
        def at(s,u,w,tw): return m+e*s+(g*math.cos(tw)+d*math.sin(tw))*u+(d*math.cos(tw)-g*math.sin(tw))*w
        foil=lambda s,f,b,h_,tw:[at(s,f+(b-f)*x,h_*y,tw) for x,y in ((0,0),(.06,.55),(.22,.95),(.45,.85),(.75,.45),(1,.05),(.75,-.25),(.45,-.5),(.2,-.5),(.06,-.35))]
        for lo,hi,mt in ((0,.80*R,'blade'),(.80*R,.86*R,'lacq' if cn else 'navy'),(.86*R,.90*R,'blade'),(.90*R,R,'goldn' if cn else 'navy')):
            q=[x for x in pr if lo-.01<=x[0]<=hi+.01]; len(q)>1 and P.loft([foil(*x) for x in q],mat=mt,bevel=0,smooth=True)
        P.lathe(m+e*1.1,e,[(0,1.25),(1.0,1.25),(1.0,1.0),(3,.92)],24,mat='steel'); a,b=e.cross(d).normalized(),d
        for i in range(8): q=m+e*2.15+(a*math.cos(i*PI/4)+b*math.sin(i*PI/4))*1.12; P.lathe(q,e,[(0,.14),(.3,.14)],6,mat='dsteel')
# --- United States: one tall white mast straight in the ground
def uswind(P,h=90,**k):
    P.g='mast'; f=lambda z:3.6-1.9*(max(z,0)/h)**.8; Z=[-.5]+[h*i/6 for i in range(1,6)]+[h-2.4]
    for a,b in zip(Z,Z[1:]):
        P.lathe((0,0,a),(0,0,1),[(0,f(a)),(b-a-.1,f(b)),(b-a-.1,f(b)-.12),(b-a,f(b)-.12)],64,mat='white',smooth=True); m=(a+b)/2; hoop(P,(0,0,m),(0,0,1),[(-.05,f(m)+.035),(.05,f(m)+.035),(.05,f(m)-.1),(-.05,f(m)-.1)],64,'steel')
        if b<h-3: hoop(P,(0,0,b),(0,0,1),[(-.55,f(b)+.1),(-.45,f(b)+.42),(.35,f(b)+.42),(.45,f(b)+.1),(.45,f(b)-.2),(-.55,f(b)-.2)],64,'steel'); bolts(P,b+.38,f(b)+.24,22)
    # door with steps, control box, cable up the mast, ladder with rest rings
    bx(P,-1.45,1.45,-4.0,-2.6,.2,6.4,'steel',.25); bx(P,-1.1,1.1,-4.12,-3.9,.7,6.0,'navy',.1); [bx(P,-.75,.75,-4.2,-4.05,4.2+j*.4,4.42+j*.4,'black',0) for j in range(4)]; bx(P,.65,.85,-4.3,-4.1,2.8,3.4,'yel',0); bx(P,-1.9,1.9,-4.7,-3.0,6.5,6.85,'steel',.08); walllamp(P,0,-4.1,6.95); [bx(P,-1.3,1.3,-4.3-.7*j,-3.6-.7*j,-.3,1.0-.33*j,'steel',.05) for j in range(1,4)]
    bx(P,2.4,4.3,-1.9,.7,1.4,5.0,'alu',.15); [bx(P,2.7+.35*j,2.85+.35*j,-2.0,-1.85,1.9,4.5,'dsteel',0) for j in range(4)]; bx(P,4.25,4.36,-1.3,-.9,3.9,4.3,'cyan',0); bx(P,4.25,4.36,-.6,.2,2.0,3.0,'yel',0)
    X=lambda z:f(z)+.34; zs=[2+4*i for i in range(21)]; path(P,[(X(z)*.94,X(z)*.35,z) for z in (5,30,60,h-3)],.24,'dsteel',8); [bx(P,X(z)*.94-.4,X(z)*.94+.3,X(z)*.35-.4,X(z)*.35+.4,z,z+.45,'steel',0) for z in zs[1:]]
    L=lambda z,s:(-(f(z)+.55)*.97,s-(f(z))*.3,z); [path(P,[L(z,s) for z in (1,30,60,h-10)],.1,'dsteel',6) for s in (-.65,.65)]; [beam(P,L(z,-.65),L(z,.65),.07,'dsteel',5) for z in [1.5+1.25*i for i in range(62)]]
    # service platform under the housing
    z=h-9; r=f(z); P.lathe((0,0,z),(0,0,1),[(-1.5,r),(-.3,r+2.5),(0,r+2.6),(.25,r+2.6),(.25,r)],40,mat='alu'); hoop(P,(0,0,z),(0,0,1),[(-.1,r+2.72),(.5,r+2.72),(.5,r+2.5),(-.1,r+2.5)],40,'navy'); rail(P,[((r+2.45)*math.cos(2*PI*i/10),(r+2.45)*math.sin(2*PI*i/10),z+.25) for i in range(10)],2.4,'steel',closed=True)
    for a in (PI*.25,PI*.75,PI*1.25,PI*1.75): q=V((math.cos(a),math.sin(a),0)); cyl(P,*(q*(r+2.4)).xy,z+2.6,.3,.55,'lamp',.2,10)
    hoop(P,(0,0,h-2.9),(0,0,1),[(-.7,f(h)+.5),(.6,f(h)+1.0),(.6,f(h)-.3),(-.7,f(h)-.3)],48,'steel'); fan(P,h,31,False,**k)
# --- China: a truss tower of red lacquer and gold, a tiled roof, lanterns
def cnwind(P,h=86,n=6,**k):
    f=lambda z:8.2-5.9*(max(z,0)/h)**.8; Z=[h*(1-(1-i/n)**1.18) for i in range(n+1)]; I=((-1,-1),(1,-1),(1,1),(-1,1)); C=lambda z:[V((f(z)*i,f(z)*j,z)) for i,j in I]
    P.g='base'
    for p in C(0): bx(P,p.x-2.0,p.x+2.0,p.y-2.0,p.y+2.0,-.6,.7,'stone2',.25); P.lathe((p.x,p.y,.7),(0,0,1),[(0,1.65),(.5,1.9),(1.2,1.9),(1.7,1.45),(2.0,1.45)],28,mat='lime2'); bolts(P,.75,1.0,1); [bx(P,p.x+a*1.65-.16,p.x+a*1.65+.16,p.y+b*1.65-.16,p.y+b*1.65+.16,.65,1.1,'dsteel',0) for a in (1,-1) for b in (1,-1)]
    P.g='legs'
    for z0,z1 in zip(Z,Z[1:]):
        A_,B=C(z0),C(z1); w=1.0 if z1<h else .8
        for i in range(4):
            a,b=A_[i],B[i]; beam(P,a+V((0,0,1.5 if z0==0 else 0)),b,.78,'lacq',20); d=(b-a).normalized(); m=a.lerp(b,.5); P.lathe(m-d*.35,d,[(0,.86),(.1,.95),(.6,.95),(.7,.86)],20,mat='goldn')
            if z1<h-1: P.lathe(b-V((0,0,1.1)),(0,0,1),[(0,.9),(.25,1.3),(.5,1.3),(.7,1.12),(1.5,1.12),(1.7,1.3),(1.95,1.3),(2.2,.9)],20,mat='goldn'); bx(P,b.x-1.25,b.x+1.25,b.y-1.25,b.y+1.25,b.z-.28,b.z+.28,'lacqd',.1)
    P.g='net'
    for z0,z1 in zip(Z,Z[1:]):
        A_,B=C(z0),C(z1)
        for i in range(4):
            j=(i+1)%4; a,b,c,d=A_[i],A_[j],B[j],B[i]; o=V(((a.x+b.x)/2,(a.y+b.y)/2,0)).normalized()*.18; bar(P,a+o,c+o,.34,'lacqd'); bar(P,b-o,d-o,.34,'lacqd'); z1<h-1 and (bar(P,d,c,.5,'lacq'),bar(P,d-V((0,0,1.5)),c-V((0,0,1.5)),.22,'lacqd')); t=(b-a).length/((b-a).length+(c-d).length); m=(a+o).lerp(c+o,t); P.lathe(m-o*2.2,o,[(0,.8),(.9,.8)],20,mat='goldn')
    # ladder and cable in the middle, work floor
    P.g='mid'; [beam(P,(s,0,1),(s,0,h-9),.12,'dsteel',6) for s in (-.7,.7)]; [beam(P,(-.7,0,z),(.7,0,z),.08,'dsteel',5) for z in [2+1.4*i for i in range(54)]]; beam(P,(0,1.0,.5),(0,1.0,h-4),.28,'black',8); bx(P,-1.6,1.6,1.6,4.0,.2,5.6,'lacq',.2); bx(P,-1.9,1.9,1.3,4.3,5.5,6.0,'goldn',.12); [bx(P,-1.2,1.2,1.5,1.62,2.6+j*.45,2.8+j*.45,'black',0) for j in range(4)]; bx(P,.8,1.15,1.45,1.6,1.5,1.9,'cyan',0)
    # gallery with crossed railing, brackets, the roof
    zg=h-11; w=f(zg)+2.6; P.g='gal'; bx(P,-w,w,-w,w,zg-.7,zg-.1,'lacqd',.1); bx(P,-w-.25,w+.25,-w-.25,w+.25,zg-.12,zg+.35,'goldn',.1); Q.xrail(P,rect(-w+.2,w-.2,-w+.2,w-.2),zg+.3,2.6,'lacq')
    for i,j in I: bar(P,(i*f(zg-4),j*f(zg-4),zg-4.2),(i*(w-.3),j*(w-.3),zg-.6),.4,'goldn'); P.lathe((i*(w-.2),j*(w-.2),zg+.3),(0,0,1),[(0,.36),(2.9,.36),(3.1,.55),(3.4,.45),(3.8,.05)],14,mat='goldn')
    w=f(h)+1.3; P.g='roof'; bx(P,-w,w,-w,w,h-1.0,h+.5,'lacq',.15); bx(P,-w-.2,w+.2,-w-.2,w+.2,h-.45,h-.05,'goldn',.06); Q.brackets(P,rect(-w,w,-w,w),h+.4,2.0,1.9,1.5,'goldn')
    lo,hi=rect(-w-3.2,w+3.2,-w-3.2,w+3.2),rect(-1.7,1.7,-1.7,1.7); Q.tiled(P,lo,h+2.0,hi,h+5.6,up=1.5,step=1.05); cyl(P,0,0,h+4.4,2.1,2.9,'lacq',seg=28); hoop(P,(0,0,h+6.4),(0,0,1),[(-.3,2.35),(.3,2.35),(.3,2.0),(-.3,2.0)],28,'goldn')
    for i,j in I: q=w+3.5; P.lathe((i*q,j*q,h+3.3),(i*.5,j*.5,1),[(0,.4),(.5,.55),(1.1,.3),(1.8,.03)],12,mat='goldn'); P.g='lan'; lantern(P,i*(q-.3),j*(q-.3),h+3.0,1.15); P.g='roof'
    # silk banner between two rings, on the front and the right side
    P.g='ban'
    for s in ([(-9,-f(Z[3])-1.2),(9,-f(Z[3])-1.2)],[(f(Z[3])+1.2,-9),(f(Z[3])+1.2,9)]): Q.cloth(P,s,9,Z[2]+2.2,Z[3]-1.2,4.6,.2,'team')
    fan(P,h+8.9,31,True,**k)
# --- solar cells
def panel(P,g_,x,y,z,w,h,rim,tilt=.55,mods=3,nx=4,ny=8,ground=0,led='cyan',gone=0):
    """modules of dark blue cells with cut corners in a frame, on a stand with a motor. x,y,z: middle of the low edge; looks to the front and up"""
    P.g=g_; v,n=V((0,math.cos(tilt),math.sin(tilt))),V((0,-math.sin(tilt),math.cos(tilt))); o=V((x,y,z)); at=lambda a,b,k=0:o+V((a,0,0))+v*b+n*k
    def sl(a0,a1,b0,b1,k0,k1,mat,bev=.05): P.loft([[at(a,b,k) for a,b in ((a0,b0),(a1,b0),(a1,b1),(a0,b1))] for k in (k0,k1)],mat=mat,bevel=bev)
    mw=w/mods
    for q in range(mods):
        a0=-w/2+mw*q; sl(a0+.05,a0+mw-.05,0,h,-.45,-.1,rim,.05); sl(a0+.22,a0+mw-.22,.2,h-.2,-.15,.0,'back',0); cw,ch=(mw-.56)/nx,(h-.56)/ny
        for i in range(nx):
            for j in range(ny):
                a,b=a0+.28+cw*(i+.5),.28+ch*(j+.5); u,t,e=cw*.47,ch*.47,min(cw,ch)*.17
                if gone and rnd.random()<gone: sl(a-u,a+u,b-t,b+t,.0,.05,'black',0); continue
                P.loft([[at(a+p,b+r,k) for p,r in ((-u+e,-t),(u-e,-t),(u,-t+e),(u,t-e),(u-e,t),(-u+e,t),(-u,t-e),(-u,-t+e))] for k in (-.02,.09)],mat='cell',bevel=0)
        sl(a0+.02,a0+.24,0,h,-.1,.2,rim,.03); sl(a0+mw-.24,a0+mw-.02,0,h,-.1,.2,rim,.03); sl(a0,a0+mw,-.02,.22,-.1,.2,rim,.03); sl(a0,a0+mw,h-.22,h+.02,-.1,.2,rim,.03)
    P.g='legs'; m=at(0,h*.5,-1.0); beam(P,(x-w*.46,m.y,m.z),(x+w*.46,m.y,m.z),.38,'steel',12); [sl(k*w/2-.14,k*w/2+.14,.4,h-.4,-.85,-.45,'steel',.04) for k in (-.72,-.24,.24,.72)]
    for a in (-w*.33,w*.33): bx(P,x+a-.75,x+a+.75,m.y-.75,m.y+.75,ground-.1,ground+.4,'conc2',.1); beam(P,(x+a,m.y,ground),(x+a,m.y,m.z),.42,'steel',12); q=at(a,h*.14,-.7); bar(P,(x+a,m.y-.2,ground+.7),tuple(q),.2,'steel')
    bx(P,x-.9,x+.9,m.y-.7,m.y+.7,m.z-1.0,m.z+.55,'dsteel',.15); bx(P,x-w*.33-.55,x-w*.33+.55,m.y-1.05,m.y-.4,ground+1.0,ground+2.5,'alu',.08); bx(P,x-w*.33-.3,x-w*.33+.3,m.y-1.14,m.y-1.0,ground+2.0,ground+2.25,led,0)
def ussun(P,gone=0):
    """walled field in the style of the command center: sloping concrete, corner blocks, blue stripe; battery, transformer and control cabin at the back"""
    X0,X1,Y0,Y1=-24,24,-17,17; G=.8; P.g='slab'; bx(P,X0,X1,Y0,Y1,-1,G-.3,'conc2',.2); xs=[X0+.1+(X1-X0-.2)*i/6 for i in range(7)]; ys=[Y0+.1,-9,-1.3,6.3,Y1-.1]
    [bx(P,a+.05,b-.05,c+.05,d-.05,G-.4,G,'slab',.06) for a,b in zip(xs,xs[1:]) for c,d in zip(ys,ys[1:])]; [bx(P,x,x+2.2,Y0+.45,Y0+1.0,G-.02,G+.05,'marky',0) for x in range(-22,22,4)]
    for y in (-.9,10.1): bx(P,-21.5,21.5,y-.55,y+.55,G,G+.5,'tray',.08); [bx(P,-21.5,21.5,y+k*.55-.08,y+k*.55+.08,G+.3,G+.62,'yel',0) for k in (1,-1)]; [beam(P,(-21.4,y+q,G+.56),(21.4,y+q,G+.56),.13,m,6) for q,m in ((-.25,'black'),(.05,'redw'),(.3,'black'))]
    P.g='wall'
    def run(a,b,h=4.6):
        a,b=V((*a,0)),V((*b,0)); L=(b-a).length; n=max(2,round(L/6)); d=(b-a)/L
        with A.place(P,a.x,a.y,math.atan2(d.y,d.x),0):
            bx(P,0,L,-.55,.9,-.5,h-.2,'conc2',0)
            for i in range(n): u,v=L*i/n+.05,L*(i+1)/n-.05; P.loft([[(u,-1.0,-.4),(v,-1.0,-.4),(v,1.1,-.4),(u,1.1,-.4)],[(u,-.65,h-.6),(v,-.65,h-.6),(v,1.0,h-.6),(u,1.0,h-.6)]],mat='conc',bevel=.14); [bx(P,(u+v)/2+q*1.9-.16,(u+v)/2+q*1.9+.16,-1.02,-.7,h*.55,h*.55+.32,'dsteel',0) for q in (1,-1)]
            bx(P,0,L,-.86,1.15,h-.7,h,'conc2',.16); bx(P,.2,L-.2,-.95,-.72,h-1.5,h-.95,'team',.04)
    run((X1-1,Y1-1),(X0+1,Y1-1)); run((X0+1,Y1-1),(X0+1,6.2)); run((X1-1,6.2),(X1-1,Y1-1))
    for x in (X0+1,X1-1):                                          # the front two thirds of the sides: wire fence on a concrete kerb
        P.g='wall'; bx(P,x-.6,x+.6,Y0+2,6.3,-.5,1.7,'conc2',.15); ys_=[Y0+3.2+(6.1-Y0-3.2)*i/4 for i in range(5)]; P.g='thin'; [(beam(P,(x,y,1.6),(x,y,6.3),.2,'steel',10),P.lathe((x,y,6.3),(0,0,1),[(0,.28),(.3,.2),(.4,.02)],10,mat='steel')) for y in ys_]; P.add([(x,Y0+3.2,1.8),(x,6.1,1.8),(x,6.1,6.0),(x,Y0+3.2,6.0)],[[0,1,2,3]],mat='mesh',bevel=0); [beam(P,(x,Y0+3.2,z),(x,6.1,z),.13,'steel',8) for z in (1.85,6.0)]; bx(P,x-.1,x+.1,-7.2,-5.0,3.4,4.9,'yel',.03); [bx(P,x+k*.13-.02,x+k*.13+.02,-6.3,-5.9,3.6+.35*j,3.8+.35*j,'black',0) for k in (1,-1) for j in range(3)]
    P.g='wall'
    for x,y,h in ((X0+1.3,Y0+1.6,6.6),(X1-1.3,Y0+1.6,6.6),(X0+1.3,Y1-1.3,8.0),(X1-1.3,Y1-1.3,8.0)):
        q=lambda s:rect(x-s,x+s,y-s,y+s); prism(P,q(2.1),-.5,q(1.7),h,'conc',.2); bx(P,x-1.95,x+1.95,y-1.95,y+1.95,h-.1,h+.55,'conc2',.15); [bx(P,*sorted(c),*sorted(e),h-1.5,h-.9,'team',.04) for c,e in (((x-1.86,x+1.86),(y-1.9,y-1.7)),((x-1.86,x+1.86),(y+1.9,y+1.7)),((x-1.9,x-1.7),(y-1.86,y+1.86)),((x+1.9,x+1.7),(y-1.86,y+1.86)))]
        [bx(P,x-1.9+j*.95,x-1.45+j*.95,y-2.14,y-1.9,.9,2.5,'yel' if j%2==0 else 'black',0) for j in range(4)] if y<0 else None
        cyl(P,x,y,h+.5,.75,.35,'dsteel',seg=16); cyl(P,x,y,h+.85,.6,.95,'lamp',.45,16)
    P.g='sun'
    for i,(x,y) in enumerate((x,y) for y in (-13.4,.2) for x in (-14.7,0,14.7)): panel(P,'sun',x,y,2.5,13.4,10.2,'alu',.5,3,4,9,G,gone=gone if i in (0,2,4) else 0)
    # battery container with lit status lines, transformer, control cabin with dish
    P.g='cab'; x0,x1,y0,y1=-21.4,-8.2,11.2,15.2; bx(P,x0-.3,x1+.3,y0-.3,y1+.3,G-.1,G+.6,'conc2',.1); bx(P,x0,x1,y0,y1,G+.5,9.3,'shell',.18); [bx(P,x0+(x1-x0)*i/6-.1,x0+(x1-x0)*i/6+.1,y0-.12,y1+.12,G+.7,9.2,'steel',0) for i in range(7)]; bx(P,x0-.08,x1+.08,y0-.16,y1+.16,7.5,8.3,'team',.03)
    [(bx(P,a+.3,a+1.9,y0-.2,y0,2.2,5.6,'dsteel',.05),bx(P,a+.3,a+1.9,y0-.26,y0-.1,6.3,6.7,'cyan',0),[bx(P,a+.4,a+1.8,y0-.3,y0-.1,2.5+.5*j,2.75+.5*j,'black',0) for j in range(6)]) for a in [x0+2.2*i for i in range(6)]]; [ac(P,x,13.2,9.3,4.6,3.2,1.7,'pipe',2) for x in (-18,-12)]
    x0,x1=-1.2,6.0; bx(P,x0,x1,11.6,15,G,G+.6,'conc2',.1); bx(P,x0+.8,x1-.8,12,14.6,G+.6,6.4,'tealp',.2); [bx(P,x0+1.1+.55*i,x0+1.35+.55*i,11.3,12.1,G+1.2,5.8,'teal',.04) for i in range(10)]; bx(P,x0+.5,x1-.5,11.8,14.8,6.3,6.8,'steel',.1); [PP.insul(P,x0+1.8+1.8*i,13.3,6.8,2.6,.5) for i in range(3)]; path(P,[(x0+1.8+1.8*i,13.3,9.4) for i in range(3)],.1,'black',6); bx(P,x1-2.3,x1-1.1,11.15,11.35,3.2,4.4,'yel',0)
    P.g='thin'; flood(P,16.5,13.2,G,14,(-.6,-1),2)
def cnsun(P,gone=0):
    """three stone terraces at a piece of the Great Wall, panels in gold frames, a guard tower with a tiled roof"""
    YS=((-17,-6),(-6,5),(5,17)); X0,X1=-21,21; S4=('stone','stone3','stone2','stone')
    for k,(y0,y1) in enumerate(YS):
        z=1.5+k*5; P.g='base'; bx(P,X0+.6,X1-.6,y0+.7,y1,-1,z-.2,'mortar',0); q=tuple(V(p) for p in ((X0,y0+.5,-1 if k==0 else z-5.2),(X1,y0+.5,-1 if k==0 else z-5.2),(X1,y0+.5,z-.7),(X0,y0+.5,z-.7))); Q.stones(P,q,1.35,3.4,seed=3+k,mats=S4); q=tuple(V(p) for p in ((X1-.5,y0,-1),(X1-.5,y1,-1),(X1-.5,y1,z-.1),(X1-.5,y0,z-.1))); Q.stones(P,q,1.35,3.2,seed=9+k,mats=S4)
        ye=y1+.5 if k<2 else 15; m=10; [bx(P,X0+4.4+(X1-X0-4.5)*i/m+.05,X0+4.4+(X1-X0-4.5)*(i+1)/m-.05,y0+.9+(ye-y0-.9)*j/3+.05,y0+.9+(ye-y0-.9)*(j+1)/3-.05,z-.6,z+.03*((i+j)%3),('stone3','stone','stone2')[(i*2+j)%3],.07) for i in range(m) for j in range(3)]
        bx(P,X0+4.3,X1+.15,y0-.1,y0+.95,z-.75,z+.1,'lime2',.12); P.g='post'
        # low white balustrade with round heads and a red rail
        xs=[X0+5.0+(X1-.5-X0-5.0)*i/8 for i in range(9)]; [(bx(P,x-.36,x+.36,y0+.06,y0+.78,z,z+1.7,'lime2',.08),P.lathe((x,y0+.42,z+1.7),(0,0,1),[(0,.42),(.2,.5),(.55,.42),(.95,.05)],12,mat='goldn')) for x in xs]; [bx(P,a+.3,b-.3,y0+.28,y0+.56,z+1.0,z+1.3,'lacq',.05) for a,b in zip(xs,xs[1:])]
    T=15.5; P.g='gw'
    def run_(x0,x1,y0,y1,seed,faces):
        bx(P,x0+.6,x1-.6,y0+.6,y1-.6,-1,T-.3,'mortar',0); c=rect(x0,x1,y0,y1,.5)
        for i in faces: a,b=c[i],c[(i+1)%4]; Q.stones(P,((*a,-1),(*b,-1),(*b,T-.5),(*a,T-.5)),1.45,3.4,seed=seed+i,mats=S4)
        bx(P,x0-.15,x1+.15,y0-.15,y1+.15,T-.6,T+.1,'lime2',.12)
    def teeth(a,b,w=1.9,gap=1.5):
        a,b=V((*a,0)),V((*b,0)); L=(b-a).length; n=int((L+gap)/(w+gap)); p=(L-w)/max(n-1,1); d=(b-a).normalized(); o=V((d.y,-d.x,0)); R=lambda c,u,t,z0,z1,m:bx(P,*sorted(((c-d*u-o*t).x,(c+d*u+o*t).x)),*sorted(((c-d*u-o*t).y,(c+d*u+o*t).y)),z0,z1,m,.1)
        R((a+b)/2,L/2,.62,T,T+.9,'stone3')
        for i in range(n): c=a+d*(p*i+w/2); R(c,w/2,.66,T+.8,T+2.5,('stone3','stone')[i%2]); R(c,w/2+.12,.8,T+2.4,T+2.85,'lime2'); R(c,.16,.72,T+1.25,T+2.0,'black')
    run_(-21.2,-16.6,-17.2,17.2,20,(0,1,2,3)); run_(-16.6,21.2,14.6,17.2,30,(0,1,2)); teeth((-20.5,-17),(-20.5,9.6)); teeth((-17.3,-17),(-17.3,9.6)); teeth((-14.2,16.5),(21,16.5))
    # red gate with gold studs in the end of the wall, arrow slits, silk and cables on its inner side
    xm=-18.9; bx(P,xm-1.75,xm+1.75,-17.3,-16.6,-.5,8.2,'lime2',.15); bx(P,xm-1.35,xm+1.35,-17.42,-16.8,-.4,7.5,'lacq',.08); bx(P,xm-.06,xm+.06,-17.5,-17.3,-.4,7.5,'black',0); [P.lathe((xm+a,-17.4,1.1+1.2*j),(0,-1,0),[(0,.2),(.18,.14),(.24,.02)],10,mat='goldn') for a in (-1,-.45,.45,1) for j in range(5)]; Q.emblem(P,(xm,-17.15,10.6),(0,-1,0),1.25)
    for y in (-11.5,-.5): bx(P,-21.35,-21.0,y-.4,y+.4,8.2,11.6,'black',0); bx(P,-21.45,-21.05,y-.8,y+.8,11.5,12.1,'lime2',.06)
    for x in (-4,8): bx(P,x-.4,x+.4,17.0,17.35,8.2,11.6,'black',0)
    P.g='ban'; [Q.cloth(P,[(-16.6,-20),(-16.6,20)],20+y,z,T-1.2,3.2,.15,'team') for y,z in ((-11.5,6.2),(-.8,10.2))] if 0 else None; [Q.cloth(P,[(20,14.6),(-20,14.6)][::-1],20+x,11.6,T-.9,2.6,.15,'team') for x in ()]
    P.g='gw'; path(P,[(-16.4,-15.5,T-1.6),(-16.4,9.5,T-1.6)],.2,'dsteel',8); path(P,[(-16.4,-14.9,T-1.6),(-16.4,-14.9,2)],.2,'dsteel',8); [(bx(P,-16.7,-15.7,y-1.1,y+1.1,z,z+3.0,'lacq',.12),bx(P,-15.8,-15.62,y-.7,y+.7,z+1.9,z+2.25,'cyan',0),[bx(P,-15.8,-15.64,y-.7,y+.7,z+.5+.4*j,z+.7+.4*j,'black',0) for j in range(3)],bx(P,-16.8,-15.5,y-1.3,y+1.3,z+2.9,z+3.3,'goldn',.08)) for y,z in ((-14.6,3.4),(-3.6,8.4))]
    # guard tower
    P.g='tow'; X,Y=(-22.6,-15.0),(10.2,17.8); r5=rect(*X,*Y,.5); [Q.stones(P,((*a,T-5),(*b,T-5),(*b,T+7),(*a,T+7)),1.35,2.8,seed=50+i,mats=S4) for i,(a,b) in enumerate((r5[i],r5[(i+1)%4]) for i in range(4))]; bx(P,X[0]+.6,X[1]-.6,Y[0]+.6,Y[1]-.6,T-5,T+7,'mortar',0); xm,ym=sum(X)/2,sum(Y)/2; bx(P,X[0]-.25,X[1]+.25,Y[0]-.25,Y[1]+.25,T-.5,T+.2,'lime2',.12)
    for (cx,cy),o in (((xm,Y[0]),(0,-1)),((X[1],ym),(1,0)),((X[0],ym),(-1,0))):
        with A.place(P,cx,cy,math.atan2(o[1],o[0])+PI/2,0): bx(P,-1.6,1.6,-.3,.5,T+1.3,T+5.3,'lacq',.12); bx(P,-1.2,1.2,-.36,.2,T+1.7,T+4.9,'warm',0); [bx(P,-1.2,1.2,-.46,-.3,T+1.7+.8*j-.06,T+1.7+.8*j+.06,'lacqd',0) for j in range(1,4)]; [bx(P,q-.06,q+.06,-.46,-.3,T+1.7,T+4.9,'lacqd',0) for q in (-.6,0,.6)]; bx(P,-1.9,1.9,-.55,.4,T+.95,T+1.35,'lime2',.08)
    r0=rect(*X,*Y); Q.brackets(P,r0,T+6.4,1.5,1.9,1.5,'goldn'); bx(P,X[0]-.15,X[1]+.15,Y[0]-.15,Y[1]+.15,T+5.6,T+6.5,'team',.05); Q.tiled(P,rect(X[0]-2.3,X[1]+2.3,Y[0]-2.3,Y[1]+2.3),T+8.0,rect(xm-1.5,xm+1.5,ym-.6,ym+.6),T+13.4,up=1.6,step=1.05)
    bx(P,xm-2.1,xm+2.1,ym-.42,ym+.42,T+13.1,T+14.1,'tile2',.15); [P.lathe((xm+a*2.1,ym,T+13.9),(a*.4,0,1),[(0,.45),(.6,.55),(1.2,.3),(2.0,.03)],12,mat='goldn') for a in (1,-1)]; P.lathe((xm,ym,T+14),(0,0,1),[(0,.5),(.3,.65),(.8,.35),(1.1,.6),(1.6,.5),(2.6,.04)],16,mat='goldn')
    P.g='lan'; [lantern(P,x,y,T+8.6,1.05) for x in (X[0]-2.2,X[1]+2.2) for y in (Y[0]-2.2,Y[1]+2.2)]
    for x,y in ((X1-.9,YS[0][0]+1.7),(X1-.9,YS[1][0]+1.9),(X1-.9,YS[2][0]+1.9)): z=1.5+5*[a for a,_ in YS].index(min((a for a,_ in YS),key=lambda a:abs(a-y))); P.g='thin'; cyl(P,x,y,z,.5,.5,'lime2',seg=12); beam(P,(x,y,z),(x,y,z+7),.2,'lacq',10); beam(P,(x+.3,y,z+6.6),(x-2.1,y,z+6.6),.14,'goldn',8); P.g='lan'; lantern(P,x-1.9,y,z+6.6,.85)
    P.g='thin'; real.flagpole(P,X1-1.2,16,T+.1,13) if 0 else None
    for i,(k,x) in enumerate((k,x) for k in range(3) for x in (-7.3,10.5)): panel(P,'sun',x,YS[k][0]+2.0,2.9+k*5,16.0,9.0,'goldn',.47,4,4,8,1.5+k*5,gone=gone if i%3==0 else 0)
CAMS=dict(uswind=((0,0,62),(120,-215,165),68),cnwind=((0,0,59),(120,-215,160),68),ussun=((0,-.5,3),(62,-106,84),62),cnsun=((-.5,.5,10),(70,-106,88),58))
if __name__=='__main__':
    import time; n,out,q,*views=sys.argv[sys.argv.index('--')+1:]; t=time.time(); bpy.ops.wm.read_factory_settings(use_empty=True); final=q=='final'; wind='wind' in n; w,h=(900,1350) if wind else (1400,960); k=1 if final else .62; S=studio(int(w*k),int(h*k),20 if final else 6); mats=look3(); S.view_settings.exposure=.74; S.world.node_tree.nodes['Background'].inputs[1].default_value=.145
    bs=lambda m:mats[m].node_tree.nodes['Principled BSDF']; [setattr(bs(m).inputs['Emission Strength'],'default_value',v) for m,v in (('redl',5),('cyan',5),('lamp',4),('lantern',.9),('warm',1.1))]; [setattr(bs(m).inputs['Base Color'],'default_value',(.03,.016,.006,1)) for m in ('redl','cyan','lantern','warm')]
    P=Camp(); globals()[n](P); finish(P,mats); print('BUILT',n,len(P.hi.faces),f'{time.time()-t:.0f}s',flush=True); ground(mats,(lambda x,y:False) if wind else (lambda x,y:abs(x)<25 and abs(y)<19))
    for v in views or ['hero']:
        if v=='night':
            [setattr(bs(m).inputs['Emission Strength'],'default_value',e) for m,e in (('redl',14),('cyan',16),('lamp',22),('lantern',5),('warm',5))]; S.objects['sun'].data.energy=.35; S.objects['sun'].data.color=(.5,.65,1); S.world.node_tree.nodes['Background'].inputs[1].default_value=.02; S.view_settings.exposure=1.2
        shoot(S,*CAMS[n],os.path.join(out,f'{n}_{v}{"" if final else "_d"}.jpg')); print('SHOT',v,f'{time.time()-t:.0f}s',flush=True)
