"""Parts for heavy industry, for designs: walls with many storeys of steel windows, full roofs, pipes, chimneys, cooling tower, reactor dome, oil tanks, flare,
steam and fire, and the worn look. Runs inside Blender"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from barracks import *; import real
M.update(conc=('conc',(148,139,120),(112,104,88),.92,0),conc2=('conc',(106,98,85),(76,70,60),.95,0),slab=('slab',(126,118,101),(92,85,72),.95,0),tarmac=('slab',(66,64,60),(48,47,44),.95,0),roof=('conc',(82,77,68),(58,54,48),.95,0),
  sheet=('rib',(150,148,138),(114,110,100),.55,.3),sheetd=('rib',(82,82,76),(58,57,52),.6,.3),sheett=('rib',(116,103,80),(86,75,57),.65,.25),door=('ribz',(74,76,70),(54,55,50),.6,.4),white=('metal',(166,161,146),(128,122,108),.6,.05),tan=('metal',(116,102,77),(88,76,56),.7,.05),green=('metal',(64,69,50),(46,49,35),.7,.1),
  steel=('metal',(84,85,83),(60,60,57),.55,.6),dsteel=('metal',(46,46,45),(33,33,32),.6,.5),yel=('metal',(146,108,34),(104,76,26),.65,.05),rust=('metal',(96,58,37),(64,40,27),.85,.2),team=('metal',(36,58,104),(26,42,76),.65,.05),robot=('metal',(132,82,34),(90,58,28),.65,.05),belt=('metal',(50,51,52),(37,38,39),.65,.3),
  panel=('metal',(182,177,162),(150,144,129),.5,.1),pipe=('metal',(132,128,116),(98,93,82),.55,.3),piper=('metal',(112,70,45),(76,48,32),.75,.2),soot=('conc',(52,47,41),(34,31,28),.98,0),redw=('metal',(128,48,36),(92,36,28),.75,.05),copper=('metal',(74,96,84),(56,72,62),.7,.1),
  lit=('emit',(255,138,44),(255,138,44),.5,0),spark=('emit',(150,205,255),(150,205,255),.5,0)); kit.MATS[:]=list(M)
STEAM,LIGHT=[],[]
def light(x,y,z,w=16000,col=(1,.72,.42),r=2.5): LIGHT.append(((x,y,z),w,col,r))
# --- walls
def facade(P,a,b,z0,floors,h=10.5,bay=9,seed=1,wall='conc',kind='win',plinth=True,skip=(),litp=.07):
    """wall with piers, recessed steel windows and bands, outside to the right of a->b. skip: (bay,floor) left plain; kind may be a list for each floor: win, vent, clad"""
    a,b=V((*a,0)),V((*b,0)); L=(b-a).length; n=max(1,round(L/bay)); w=L/n; rnd=random.Random(seed); kinds=kind if isinstance(kind,(list,tuple)) else [kind]*floors
    with place(P,a.x,a.y,math.atan2((b-a).y,(b-a).x),z0):
        H=floors*h; bx(P,0,L,.6,1.4,0,H,'black',0)
        for i in range(n+1): x=w*i; bx(P,max(-.2,x-.95),min(L+.2,x+.95),-.75,1,0,H+.3,wall,.14); bx(P,x-.35,x+.35,-.95,-.7,h*.3,H-1,'conc2' if wall!='conc2' else 'conc',.05)
        for f in range(floors):
            z=h*f; k=kinds[f]; bx(P,0,L,-.45,1,z,z+h*.26,wall,.08); bx(P,-.3,L+.3,-1.15,.9,z+h-.95,z+h-.05,'conc2' if wall=='conc' else 'steel',.12); bx(P,0,L,-.95,-.55,z+h*.26,z+h*.26+.35,'conc2',.04)
            for i in range(n):
                x0,x1=w*i+.95,w*(i+1)-.95; lo,hi=z+h*.26+.35,z+h-.95; q=rnd.random()
                if k=='clad' or (i,f) in skip: bx(P,x0,x1,-.2,.7,lo,hi,'sheett' if k=='clad' else wall,0); continue
                if k=='vent' or q<.10: bx(P,x0,x1,.1,.7,lo,hi,'dsteel',0); m=int((hi-lo)/.75); [bx(P,x0+.1,x1-.1,-.25,.25,lo+.75*j+.12,lo+.75*j+.36,'steel',0) for j in range(m)]; continue
                bx(P,x0,x1,.3,.5,lo,hi,'glass',0); [bx(P,x-.16,x+.16,-.05,.45,lo,hi,'dsteel',0) for x in (x0+.16,x1-.16)]; [bx(P,x0,x1,-.05,.45,v-.16,v+.16,'dsteel',0) for v in (lo+.16,hi-.16)]
                c=max(3,round((x1-x0)/1.7)); r=max(2,round((hi-lo)/2.1)); [bx(P,x0+(x1-x0)*j/c-.07,x0+(x1-x0)*j/c+.07,.05,.4,lo,hi,'dsteel',0) for j in range(1,c)]; [bx(P,x0,x1,.05,.4,lo+(hi-lo)*j/r-.07,lo+(hi-lo)*j/r+.07,'dsteel',0) for j in range(1,r)]
                for u in range(c):
                    for v in range(r):
                        t=rnd.random(); m='lit' if t<litp else 'sheetd' if t<litp+.05 else 'black' if t<litp+.10 else None
                        if m: bx(P,x0+(x1-x0)*u/c+.07,x0+(x1-x0)*(u+1)/c-.07,.22,.34,lo+(hi-lo)*v/r+.07,lo+(hi-lo)*(v+1)/r-.07,m,0)
        bx(P,-.5,L+.5,-1.5,1.2,H-.1,H+1.1,'conc2' if wall=='conc' else 'steel',.18); bx(P,-.4,L+.4,-1.3,.2,H+1.1,H+1.5,'steel',.05)
        if plinth: P.front([(-2.1,0),(1,0),(1,4.6),(-.7,4.6),(-1.0,4.0)],-.6,L+.6,mat='conc2',bevel=.15)
        for _ in range(max(1,int(L/26))):                     # rain pipes, cable trays, wall units
            x=w*rnd.randint(0,n)+rnd.choice((-1.6,1.6)); x=min(max(x,.8),L-.8); beam(P,(x,-1.5,1),(x,-1.5,H),.3,rnd.choice(('rust','steel','pipe')),8); [bx(P,x-.5,x+.5,-1.9,-.9,z,z+.35,'dsteel',0) for z in [3+7*j for j in range(int(H/7))]]
        for _ in range(int(L/22)): x=w*(rnd.randrange(n)+.5); z=h*rnd.randrange(floors)+h*.28; bx(P,x-1.5,x+1.5,-2.0,-.3,z,z+2.2,rnd.choice(('white','tan','steel')),.12); hoop(P,(x,-2.0,z+1.1),(0,-1,0),[(0,.9),(.12,.9),(.12,.7),(0,.7)],14,'dsteel')
def deck(P,x0,x1,y0,y1,z,seed=1,n=6,rails=True,keep=()):
    """full roof: gravel with seams, units, ducts, vents, roof lights, pipes. keep: areas (x0,x1,y0,y1) left empty"""
    r=random.Random(seed); bx(P,x0,x1,y0,y1,z-.5,z+.3,'roof',0); parapet(P,x0-.4,x1+.4,y0-.4,y1+.4,z,1.7,.9); m=round((x1-x0)/8); [bx(P,x0+(x1-x0)*i/m-.12,x0+(x1-x0)*i/m+.12,y0,y1,z+.28,z+.36,'soot',0) for i in range(1,m)]; z+=.3; used=list(keep); done=[]
    def free(a,b,c,d): return a>x0+1.2 and b<x1-1.2 and c>y0+1.2 and d<y1-1.2 and all(b<q[0]-.6 or a>q[1]+.6 or d<q[2]-.6 or c>q[3]+.6 for q in used)
    for _ in range(n*14):
        if len(done)>=n: break
        k=r.choice('aaasvvbh'); w,d=dict(a=(r.uniform(6,10),r.uniform(5,7)),s=(r.uniform(8,13),6),v=(3.4,3.4),b=(7,6),h=(4,4))[k]; x,y=r.uniform(x0+w/2+1.5,max(x0+w/2+1.6,x1-w/2-1.5)),r.uniform(y0+d/2+1.5,max(y0+d/2+1.6,y1-d/2-1.5))
        if not free(x-w/2,x+w/2,y-d/2,y+d/2): continue
        used.append((x-w/2,x+w/2,y-d/2,y+d/2)); done.append((k,x,y))
        if k=='a': ac(P,x,y,z,w,d,r.uniform(3.6,5.2),r.choice(('white','tan','steel')),2 if w>8 else 1)
        elif k=='s': bx(P,x-w/2,x+w/2,y-d/2,y+d/2,z,z+1.3,'steel',.08); P.front([(y-d/2+.3,z+1.3),(y+d/2-.3,z+1.3),(y,z+3.3)],x-w/2+.3,x+w/2-.3,mat='glass',bevel=0); [bar(P,(x-w/2+.3+(w-.6)*i/5,y+j*(d/2-.3),z+1.3),(x-w/2+.3+(w-.6)*i/5,y,z+3.4),.2,'dsteel') for i in range(6) for j in (1,-1)]; bar(P,(x-w/2,y,z+3.4),(x+w/2,y,z+3.4),.3,'dsteel')
        elif k=='v': cyl(P,x,y,z,1.3,2.6,'steel',seg=16); P.lathe((x,y,z+2.4),(0,0,1),[(0,1.9),(.7,2.0),(1.6,.3)],18,mat=r.choice(('steel','rust','sheet')))
        elif k=='b': bx(P,x-3.5,x+3.5,y-3,y+3,z,z+6.5,'sheett',.1); bx(P,x-3.9,x+3.9,y-3.4,y+3.4,z+6.5,z+7,'steel',.06); mandoor(P,x,y-3,z-1); louver(P,x+1.9,x+3.1,y-3,z+2,z+5)
        else: bx(P,x-1.8,x+1.8,y-1.8,y+1.8,z,z+.9,'dsteel',.1)
    U=[q for q in done if q[0] in 'ab']
    for p,q in zip(U,U[1:]): duct(P,[(p[1],p[2],z+1.5),(q[1],p[2],z+1.5)],.8); duct(P,[(q[1],p[2],z+1.5),(q[1],q[2],z+1.5)],.8)
    for o in (2.0,2.8): path(P,[(x0+o,y0+o,z+.5),(x1-o,y0+o,z+.5),(x1-o,y1-o,z+.5)],.24,'rust' if o<2.5 else 'pipe',6)
    if rails: rail(P,[(x0-.2,y0-.2,z+1.3),(x1+.2,y0-.2,z+1.3)],2.3,'dsteel'); rail(P,[(x0-.2,y1,z+1.3),(x0-.2,y0,z+1.3)],2.3,'dsteel')
def bldg(P,x0,x1,y0,y1,floors,h=10.5,bay=9,seed=1,wall='conc',kind='win',z0=G,n=6,skip=({},{},{},{}),sides=(0,1,2,3),keep=(),plinth=True):
    """whole building; gives back the height of its roof"""
    H=z0+floors*h; bx(P,x0+.5,x1-.5,y0+.5,y1-.5,z0,H,'soot',0); c=rect(x0,x1,y0,y1); [facade(P,c[i],c[(i+1)%4],z0,floors,h,bay,seed+i,wall,kind,plinth,skip[i]) for i in sides]; deck(P,x0+.6,x1-.6,y0+.6,y1-.6,H+.2,seed,n,keep=keep); return H+.5
def portal(P,c,w,h,y,d,top,half,mat='conc',sign=None,ch=6):
    """huge gate with cut corners, as on the original: wall from c-half to c+half, `top` high, `d` deep, opening w x h"""
    for k in (1,-1):
        a,b=sorted((c+k*w/2,c+k*half)); bx(P,a,b,y,y+d,G,top,mat,.3); P.side([(c+k*w/2,h-ch),(c+k*w/2,h),(c+k*(w/2-ch),h)],y,y+d,mat=mat,bevel=0); P.loft([[(x,yy,z) for x,yy in ((a,y-e),(b,y-e),(b,y+1),(a,y+1))] for z,e in ((G,2.8),(8,.9))],mat='conc2',bevel=.25)
        m=(a+b)/2; louver(P,m-2.6,m+2.6,y,top-11,top-5); beam(P,(m+k*3.6,y-.5,G),(m+k*3.6,y-.5,top),.35,'rust',8); stripes(P,*sorted((c+k*w/2-.0,c+k*(w/2+1.6))),y-.95,8.2,15,n=1); walllamp(P,m,y-.1,top-13); bx(P,m-1.6,m+1.6,y-1.2,y,11,15,'steel',.12)
    bx(P,c-w/2,c+w/2,y,y+d,h,top,mat,.3); bx(P,c-w/2+ch*.9,c+w/2-ch*.9,y-.35,y,h,h+1.4,'yel',0); stripes(P,c-w/2+ch*.9,c+w/2-ch*.9,y-.36,h+.1,h+1.3); bx(P,c-half-.5,c+half+.5,y-1.1,y+d,top,top+1.6,'conc2',.25); bx(P,c-half-.6,c+half+.6,y-1.25,y-.9,top+.3,top+1.2,'team',.04)
    if sign: bx(P,c-w*.36,c+w*.36,y-.9,y-.1,h+2.6,top-1.6,'dsteel',.15); text(sign,(c,y-.95,(h+top+1)/2),min(3.2,(top-h-5)*.62),'mark',(PI/2,0,0))
    [flood(P,c+k*(w/2+2),y+.6,top+1.6,2.6,(0,-1),3) for k in (1,-1)]
def steps(P,x,y,z0,z1,d=-1,w=3.2,L=11):
    """zigzag steel stairs on the outside of a wall"""
    z=z0; k=0; f=5.25
    while z<z1-.5: a,b=(x,x+L) if k%2==0 else (x+L,x); q=y+d*(2+(k%2)*w); [bar(P,(a,q+e*w*.42,z),(b,q+e*w*.42,z+f),.26,'dsteel') for e in (1,-1)]; [bx(P,min(a+(b-a)*i/8,a+(b-a)*(i+.8)/8),max(a+(b-a)*i/8,a+(b-a)*(i+.8)/8),q-w*.4,q+w*.4,z+f*(i+1)/8-.14,z+f*(i+1)/8,'steel',0) for i in range(8)]; beam(P,(a,q+d*w*.42,z+3.4),(b,q+d*w*.42,z+f+3.4),.1,'dsteel',5); z+=f; k+=1; bx(P,b-1.8,b+1.8,y+d*.2,y+d*(3.8+w),z-.15,z+.05,'steel',.03); rail(P,[(b+(1.8 if b>a else -1.8),y+d*.5,z),(b+(1.8 if b>a else -1.8),y+d*(3.8+w),z)],3.2,'dsteel')
    [beam(P,(u,y+d*(3.6+w),z0),(u,y+d*(3.6+w),z1),.28,'dsteel',6) for u in (x-1.6,x+L+1.6)]
# --- power
def chimney(P,x,y,z,h,r=3.6,top='redw',smoke=True):
    """tall tapering chimney: cast rings, platforms, ladder, soot at the mouth"""
    R=lambda t:r*(1-.34*t); cyl(P,x,y,z,r*1.5,4,'conc2',r*1.3,28); n=int(h/5); [cyl(P,x,y,z+h*i/n,R(i/n),h/n-.12,('soot' if i>=n-1 else top if top and i in (n-3,n-5) else 'conc'),R((i+1)/n),28) for i in range(n)]; [cyl(P,x,y,z+h*i/n-.15,R(i/n)+.14,.3,'conc2',seg=28) for i in range(1,n)]
    for t in (.62,.90): q=R(t); cyl(P,x,y,z+h*t,q+1.7,.3,'dsteel',seg=20); rail(P,[(x+(q+1.6)*math.cos(a),y+(q+1.6)*math.sin(a),z+h*t+.3) for a in (2*PI*i/12 for i in range(13))],2.4,'dsteel')
    hoop(P,(x,y,z+h),(0,0,1),[(-.3,R(1)+.35),(.9,R(1)+.35),(.9,R(1)-.5),(-.3,R(1)-.5)],28,'soot'); cyl(P,x,y,z+h+.1,R(1)-.5,.1,'black',seg=20); [beam(P,(x+k*.7,y-r-.5,z+4),(x+k*.7,y-R(1)-.5,z+h),.12,'dsteel',5) for k in (1,-1)]; [beam(P,(x-.7,y-R(i*1.6/h)-.5-.0,z+4+i*1.6),(x+.7,y-R(i*1.6/h)-.5,z+4+i*1.6),.09,'dsteel',4) for i in range(int((h-5)/1.6))]; [cyl(P,x+k*(R(.9)+1.5),y,z+h*.9+2.6,.45,.8,'redw',seg=8) for k in (1,-1)]
    if smoke: STEAM.append(('smoke',(x,y,z+h),R(1)*.8,34,(.42,.40,.38)))
def cooling(P,x,y,r=22,h=72,steam=True):
    """cooling tower: curved concrete shell on slanting legs, ribs, water basin, steam"""
    f=lambda t:r*(.60+.40*((t-.76)/.76)**2); z0=G+7; n=26; seg=56; cyl(P,x,y,G-.4,r*1.10,2.2,'conc2',seg=seg); cyl(P,x,y,G+1.5,r*1.02,.5,'black',seg=seg); K=[(h*i/n,f(i/n)) for i in range(n+1)]; P.lathe((x,y,z0),(0,0,1),K+[(a,b-.9) for a,b in K[::-1]],seg,mat='conc')
    for i in range(28):
        a,b=2*PI*i/28,2*PI*(i+.5)/28; A=lambda q,s,z:(x+s*math.cos(q),y+s*math.sin(q),z); e=f(0); [bar(P,A(p,e*1.06,G+1.4),A(q,e-.3,z0+.3),.85,'conc') for p,q in ((a,b),(a+PI/14,b))]; [bar(P,A(a,f(j/9)+.05,z0+h*j/9),A(a,f((j+1)/9)+.05,z0+h*(j+1)/9),.34,'conc2') for j in range(9)]
    for t in (0,.5,1): q=f(t); hoop(P,(x,y,z0+h*t),(0,0,1),[(-.7,q+.7),(.7,q+.7),(.7,q-.9),(-.7,q-.9)],seg,'conc2')
    q=f(1); rail(P,[(x+(q+.3)*math.cos(a),y+(q+.3)*math.sin(a),z0+h+.7) for a in (2*PI*i/28 for i in range(29))],2.2,'dsteel'); cyl(P,x,y,z0+h*.80,f(.8)-1,.2,'soot',seg=seg); a=-2.2; [beam(P,(x+(f(j/14)+.5)*math.cos(a+k*.03),y+(f(j/14)+.5)*math.sin(a+k*.03),z0+h*j/14),(x+(f((j+1)/14)+.5)*math.cos(a+k*.03),y+(f((j+1)/14)+.5)*math.sin(a+k*.03),z0+h*(j+1)/14),.14,'dsteel',5) for j in range(14) for k in (1,-1)]
    if steam: STEAM.append(('steam',(x,y,z0+h-7),q-1.4,62,(.93,.93,.93)))
def reactor(P,x,y,r=25,h=36):
    """round concrete building with ribs and a dome, for the steam boiler"""
    cyl(P,x,y,G-.3,r+2.4,5,'conc2',r+1.4,64); cyl(P,x,y,G+4,r,h-4,'conc',seg=64); n=14
    for i in range(n):
        a=2*PI*(i+.5)/n; c,s=math.cos(a),math.sin(a); u=V((-s,c,0)); o=V((c,s,0)); m=V((x,y,0)); P.loft([[m+o*(r-.6)-u*1.3+V((0,0,z)),m+o*e-u*1.1+V((0,0,z)),m+o*e+u*1.1+V((0,0,z)),m+o*(r-.6)+u*1.3+V((0,0,z))] for z,e in ((G,r+4.2),(h*.72,r+1.6),(h+1.5,r+1.3))],mat='conc2',bevel=.2)
    [hoop(P,(x,y,z),(0,0,1),[(0,r+.5),(1.1,r+.5),(1.1,r-.5),(0,r-.5)],64,'conc2') for z in (h*.33,h*.66)]; hoop(P,(x,y,h),(0,0,1),[(-1,r+1.9),(2.2,r+1.9),(2.2,r-.6),(-1,r-.6)],64,'conc2'); hoop(P,(x,y,h+.3),(0,0,1),[(0,r+2.0),(.9,r+2.0),(.9,r+1.8),(0,r+1.8)],64,'team'); rail(P,[(x+(r+1.5)*math.cos(a),y+(r+1.5)*math.sin(a),h+2.2) for a in (2*PI*i/32 for i in range(33))],2.6,'dsteel')
    k=r-1.2; D=lambda t:(k*.80*math.sin(t),max(k*math.cos(t),.05)); P.lathe((x,y,h+1),(0,0,1),[D(PI/2*i/16) for i in range(17)],64,mat='conc')
    for i in range(20): a=2*PI*i/20; q=[(x+(D(t)[1]+.1)*math.cos(a),y+(D(t)[1]+.1)*math.sin(a),h+1.05+D(t)[0]) for t in (PI/2*j/10*.94 for j in range(11))]; [bar(P,u,v,.42,'conc2') for u,v in zip(q,q[1:])]
    for t in (.5,.95): e,g=D(t); hoop(P,(x,y,h+1+e),(0,0,1),[(-.25,g+.35),(.3,g+.25),(.3,g-.4),(-.25,g-.4)],56,'conc2')
    T=h+1+D(PI/2)[0]; cyl(P,x,y,T-.8,5,3,'steel',seg=28); [(cyl(P,x+3*math.cos(a),y+3*math.sin(a),T+2,1.0,4.5,'pipe',seg=16),STEAM.append(('steam',(x+3*math.cos(a),y+3*math.sin(a),T+6.4),.8,20,(.9,.9,.9)))) for a in (.6,2.7,4.8)]; rail(P,[(x+4.9*math.cos(a),y+4.9*math.sin(a),T+2.2) for a in (2*PI*i/10 for i in range(11))],2.4,'dsteel')
    a=-2.0; W=[(x+(r+.5)*math.cos(a),y+(r+.5)*math.sin(a),G),(x+(r+.5)*math.cos(a),y+(r+.5)*math.sin(a),h)]; [beam(P,V(W[0])+V((k_,-.3,0)),V(W[1])+V((k_,-.3,2)),.15,'dsteel',5) for k_ in (.8,-.8)]; [beam(P,(W[0][0]-.8,W[0][1]-.3,z),(W[0][0]+.8,W[0][1]-.3,z),.09,'dsteel',4) for z in [G+1.5*i for i in range(1,int(h/1.5))]]
def turbines(P,x0,x1,y0,y1,h=14,seed=1):
    """turbine hall: low walls with windows and a ribbed vault"""
    cy=(y0+y1)/2; r=(y1-y0)/2; c=rect(x0,x1,y0,y1); bx(P,x0+.5,x1-.5,y0+.5,y1-.5,G,G+h,'soot',0); [facade(P,c[i],c[(i+1)%4],G,1,h,8.5,seed+i) for i in range(4)]; z=G+h+.8; k=.62; Q=lambda e,n=26:[(cy-(r+e)*math.cos(t),z+(r+e)*k*math.sin(t)) for t in (PI*i/n for i in range(n+1))]
    P.front(Q(.3)+Q(-.4)[::-1],x0-.8,x1+.8,mat='sheet',smooth=True); m=round((x1-x0)/7); [P.front(Q(.75)+Q(.1)[::-1],x0-.9+(x1-x0+1.8)*i/m-.3,x0-.9+(x1-x0+1.8)*i/m+.3,mat='steel',smooth=True) for i in range(m+1)]; [P.front(Q(-.3),x-.3,x+.3,mat='sheetd',bevel=0) for x in (x0+.2,x1-.2)]; T=z+r*k
    bx(P,x0+4,x1-4,cy-2.4,cy+2.4,T-.6,T+2.6,'sheett',.1); bx(P,x0+3.4,x1-3.4,cy-3.2,cy+3.2,T+2.6,T+3.1,'steel',.05); [bx(P,x0+5+i*2.0,x0+6.4+i*2.0,cy-2.6,cy+2.6,T+.3,T+2.1,'black',0) for i in range(int((x1-x0-11)/2))]; n=round((x1-x0)/14)
    for i in range(n): x=x0+(x1-x0)*(i+.5)/n; q=.95; a=V((x,cy-r*math.cos(q),z+r*k*math.sin(q)+.6)); bx(P,x-2.4,x+2.4,a.y-1.6,a.y+1.6,a.z-1.4,a.z+1.2,'steel',.12); hoop(P,(x,a.y,a.z+1.2),(0,0,1),[(0,1.5),(.5,1.5),(.5,1.2),(0,1.2)],16,'dsteel')
def transformer(P,x,y,s=1.0):
    bx(P,x-4*s,x+4*s,y-2.4*s,y+2.4*s,G+.6,G+7*s,'steel',.25); [bx(P,x-3.6*s+.9*i*s,x-3.2*s+.9*i*s,y+k*3.3*s-1*s,y+k*3.3*s+1*s,G+1.2,G+6.2*s,'dsteel',.03) for i in range(9) for k in (1,-1)]; cyl(P,x-3*s,y,G+8*s,.01,.01,'steel'); P.lathe((x-3.4*s,y+1.2*s,G+8.6*s),(1,0,0),[(0,1.1*s),(5.6*s,1.1*s)],16,mat='steel')
    for i in (-1,0,1): [cyl(P,x+i*2.2*s,y-.9*s,G+7*s+j*.62*s,(.62 if j%2==0 else .38)*s,.6*s,'rust',seg=12) for j in range(6)]; beam(P,(x+i*2.2*s,y-.9*s,G+10.6*s),(x+i*2.2*s,y-.9*s,G+12*s),.14,'steel',6)
    bx(P,x-5.4*s,x+5.4*s,y-4.8*s,y+4.8*s,G-.2,G+.7,'conc2',.1)
def switchyard(P,x0,x1,y0,y1,n=3):
    """transformers under steel frames with cables, behind a fence"""
    bx(P,x0,x1,y0,y1,G-.1,G+.16,'tarmac',0); w=(x1-x0)/n; cy=(y0+y1)/2; [transformer(P,x0+w*(i+.5),cy-1.5,.86) for i in range(n)]
    for y in (y0+2,y1-2):
        for i in range(n+1): lattice(P,x0+w*i*.985+.6,y,G,19,.9,.6,5,'steel',.2)
        truss(P,(x0,y,G+18),(x1,y,G+18),1.6,n*5,.22); [[cyl(P,x0+w*(i+.5)+j*2.2,y,G+15.4+u*.55,.42 if u%2==0 else .26,.5,'rust',seg=8) for u in range(5)] for i in range(n) for j in (-1,0,1)]
    for i in range(n):
        for j in (-1,0,1):
            X=x0+w*(i+.5)+j*2.2; A,B_=V((X,y0+2,G+15.4)),V((X,y1-2,G+15.4)); q=[A.lerp(B_,t/8)-V((0,0,2.2*math.sin(PI*t/8))) for t in range(9)]; [beam(P,u,v,.1,'black',4) for u,v in zip(q,q[1:])]
    fence(P,[(x0-1,y1+1,G),(x0-1,y0-1,G),(x1+1,y0-1,G),(x1+1,y1+1,G)],8)
def truss(P,a,b,h=3,n=8,w=.45,mat='steel'):
    a,b=V(a),V(b); u=V((0,0,h)); q=[a.lerp(b,i/n) for i in range(n+1)]; bar(P,a,b,w,mat); bar(P,a+u,b+u,w,mat); [bar(P,p,p+u,w*.6,mat) for p in q]; [bar(P,q[i]+(u if i%2 else u*0),q[i+1]+(u*0 if i%2 else u),w*.6,mat) for i in range(n)]
# --- pipes, oil, gas
def pipes(P,pts,n=3,r=.8,gap=.5,legs=True,mats=('pipe','piper','pipe','steel'),z0=G):
    """bundle of pipes along a path of points, with flanges and, where level, legs"""
    pts=[V(p) for p in pts]
    for k in range(n):
        o=(k-(n-1)/2)*(2*r+gap); q=[]
        for i,p in enumerate(pts):
            d=[(pts[j+1]-pts[j]) for j in (i-1,i) if 0<=j<len(pts)-1]; s=V((0,0,0))
            for e in d:
                if abs(e.x)+abs(e.y)>.1: t=V((-e.y,e.x,0)).normalized(); s=s+t if (s-t).length>.1 else s
            s=s or V((1,0,0)); q.append(p+s*o)
        path(P,q,r*(1 if k%2==0 else .72),mats[k%len(mats)],12)
        for a,b in zip(q,q[1:]): m=max(1,int((b-a).length/9)); [P.lathe(a.lerp(b,(i+.5)/m)-(b-a).normalized()*.25,b-a,[(0,r*1.38),(.5,r*1.38)],14,mat='dsteel') for i in range(m)]
    if legs:
        W=n*(2*r+gap)/2
        for a,b in zip(pts,pts[1:]):
            d=b-a
            if abs(d.z)>.1: continue
            s=V((-d.y,d.x,0)).normalized(); m=max(1,round(d.length/14))
            for i in range(m): p=a.lerp(b,(i+.5)/m); [bar(P,(*(p+s*W*k).xy,z0),p+s*W*k-V((0,0,r)),.55,'steel') for k in (1,-1)]; bar(P,p+s*(W+.4)-V((0,0,r+.3)),p-s*(W+.4)-V((0,0,r+.3)),.6,'steel'); bar(P,(*(p+s*W).xy,z0+1),p-s*W-V((0,0,r+1)),.25,'steel')
def oiltank(P,x,y,r=12,h=17,mat='white',bund=True):
    """steel tank with plate seams, stair around it and a low wall against spills"""
    n=int(h/4.2); [cyl(P,x,y,G+h*i/n,r,h/n-.1,mat,seg=48) for i in range(n)]; [cyl(P,x,y,G+h*i/n-.12,r+.08,.2,'steel',seg=48) for i in range(1,n)]; [bx(P,x+(r)*math.cos(a)-.08,x+(r)*math.cos(a)+.08,y+r*math.sin(a)-.08,y+r*math.sin(a)+.08,G+h*(i/n),G+h*(i+1)/n,'rust',0) for i in range(n) for a in (2*PI*(j+.5*(i%2))/12 for j in range(12))]; P.lathe((x,y,G+h),(0,0,1),[(0,r+.35),(.35,r+.35),(.5,r-.1),(2.0,1.2),(2.3,.05)],48,mat=mat); rail(P,[(x+r*math.cos(a),y+r*math.sin(a),G+h+.3) for a in (2*PI*i/24 for i in range(25))],2.5,'dsteel')
    m=34; a0=-2.9; S_=lambda i,e:V((x+(r+e)*math.cos(a0+2.3*i/m),y+(r+e)*math.sin(a0+2.3*i/m),G+h*(i+1)/m)); [P.loft([[S_(i,.1)+V((0,0,e)),S_(i,2.2)+V((0,0,e)),S_(i+.9,2.2)-V((0,0,h*.9/m))+V((0,0,e)),S_(i+.9,.1)-V((0,0,h*.9/m))+V((0,0,e))] for e in (-.15,0)],mat='steel',bevel=0) for i in range(m)]; [beam(P,S_(i,2.2),S_(i,2.2)+V((0,0,2.8)),.1,'dsteel',5) for i in range(0,m,3)]; [beam(P,S_(i,2.2)+V((0,0,2.8)),S_(i+1,2.2)+V((0,0,2.8)),.1,'dsteel',5) for i in range(m)]
    if bund: [bx(P,*q,G,G+2.6,'conc2',.12) for q in ((x-r-3.4,x+r+3.4,y-r-3.4,y-r-2.6),(x-r-3.4,x+r+3.4,y+r+2.6,y+r+3.4),(x-r-3.4,x-r-2.6,y-r-3.4,y+r+3.4),(x+r+2.6,x+r+3.4,y-r-3.4,y+r+3.4))]
def gasball(P,x,y,r=10,mat='white'):
    c=G+r+4; P.lathe((x,y,c),(0,0,1),[(-r*math.cos(PI*i/20),max(r*math.sin(PI*i/20),.03)) for i in range(21)],40,mat=mat); hoop(P,(x,y,c),(0,0,1),[(-.25,r+.25),(.25,r+.25),(.25,r-.2),(-.25,r-.2)],40,'steel'); n=10; A=lambda a,s,z:(x+s*math.cos(a),y+s*math.sin(a),z)
    for i in range(n): a,b=2*PI*i/n,2*PI*(i+1)/n; beam(P,A(a,r+.3,G),A(a,r+.3,c),.6,'steel',10); cyl(P,*A(a,r+.3,0)[:2],G-.1,1.1,1,'conc2',seg=12); bar(P,A(a,r+.3,G+1),A(b,r+.3,c-2),.2,'steel'); bar(P,A(b,r+.3,G+1),A(a,r+.3,c-2),.2,'steel')
    cyl(P,x,y,c+r-.3,2.2,.9,'steel',seg=18); rail(P,[A(2*PI*i/10,2.6,c+r) for i in range(11)],2.3,'dsteel'); path(P,[(x,y,c+r),(x,y,c+r+2.4),(x+r+1.5,y,c+r+2.4),(x+r+1.5,y,G)],.35,'pipe',8)
def column_(P,x,y,h,r=3,mat='pipe'):
    """refinery column with ring platforms, ladder and side pipes"""
    cyl(P,x,y,G-.1,r*1.5,2.4,'conc2',seg=20); cyl(P,x,y,G+2,r*1.12,h*.16,'steel',r,28); cyl(P,x,y,G+2+h*.16,r,h*.84-2,mat,seg=28); P.lathe((x,y,G+h),(0,0,1),[(0,r),(r*.45,r*.8),(r*.7,.1)],28,mat=mat); n=max(2,int(h/13))
    for i in range(1,n+1):
        z=G+h*i/n-1.6; cyl(P,x,y,z,r+2.0,.28,'dsteel',seg=18); rail(P,[(x+(r+1.9)*math.cos(a),y+(r+1.9)*math.sin(a),z+.2) for a in (2*PI*j/12 for j in range(13))],2.5,'dsteel'); [cyl(P,x,y,z-h/n*e,r+.14,.5,'steel',seg=28) for e in (.35,.7)]
    ladder(P,x,y-r,G+2,G+h-2); path(P,[(x+r*.5,y-r-.4,G+h*.9),(x+r*.5,y-r-1.1,G+h*.9),(x+r*.5,y-r-1.1,G+2)],.42,'piper',8); path(P,[(x,y,G+h+r*.6),(x,y,G+h+r*.6+2.4),(x+r+1.3,y,G+h+r*.6+2.4),(x+r+1.3,y,G+1)],.55,'pipe',10)
def flare(P,x,y,h=84):
    lattice(P,x,y,G,h*.8,4.6,1.5,9,'steel',.42); beam(P,(x,y,G),(x,y,G+h),.75,'piper',12); [beam(P,(x+1.1,y,G),(x+1.1,y,G+h*.97),.25,'pipe',6)]; cyl(P,x,y,G+h-5,1.3,5,'soot',seg=18); hoop(P,(x,y,G+h),(0,0,1),[(-.3,1.7),(.8,1.9),(.8,1.4),(-.3,1.2)],18,'soot'); cyl(P,x,y,G+h*.8,2.8,.3,'dsteel',seg=14); STEAM.append(('fire',(x,y,G+h+.4),1.5,17,None)); light(x,y-2,G+h+8,24000,(1,.45,.12),4)
def frame_(P,x0,x1,y0,y1,levels,h=12,seed=1):
    """open steel frame, several floors high, full of boilers, pipes and platforms"""
    r=random.Random(seed); xs=[x0+(x1-x0)*i/max(1,round((x1-x0)/13)) for i in range(max(1,round((x1-x0)/13))+1)]; ys=[y0,(y0+y1)/2,y1]; H=G+levels*h
    [bx(P,x-.8,x+.8,y-.8,y+.8,G,H+1,'steel',.06) for x in xs for y in ys]; [bx(P,x-1.6,x+1.6,y-1.6,y+1.6,G,G+1.4,'conc2',.15) for x in xs for y in ys]
    for l in range(1,levels+1):
        z=G+l*h; [bx(P,x0-.6,x1+.6,y-.5,y+.5,z-1.3,z-.1,'steel',.05) for y in ys]; [bx(P,x-.5,x+.5,y0-.6,y1+.6,z-1.3,z-.1,'steel',.05) for x in xs]; bx(P,x0-2,x1+2,y0-2.4,y0+3,z-.1,z+.15,'belt',0); bx(P,x0-2,x0+3,y0,y1,z-.1,z+.15,'belt',0); bx(P,x0+6,x1,y0+6,y1,z-.1,z+.15,'belt',0) if l<levels else None; rail(P,[(x0-2,y1,z+.1),(x0-2,y0-2.4,z+.1),(x1+2,y0-2.4,z+.1),(x1+2,y1,z+.1)],3.2,'yel')
        for i in range(len(xs)-1):
            if (i+l)%2: [bar(P,(xs[i],y,z-h+.5),(xs[i+1],y,z-1),.4,'steel') for y in (y0,y1)]
            cx=(xs[i]+xs[i+1])/2; k=r.choice('bbvhd'); w=(xs[i+1]-xs[i])*.36; cy=(y0+y1)/2+r.uniform(-3,2); q=z-h+.2
            if k=='b': P.lathe((cx-w,cy,q+h*.42),(1,0,0),[(-1,.3),(0,h*.28),(2*w,h*.28),(2*w+1,.3)],22,mat=r.choice(('pipe','rust','steel'))); [hoop(P,(cx+e*w,cy,q+h*.42),(1,0,0),[(-.3,h*.28+.25),(.3,h*.28+.25),(.3,h*.28-.2),(-.3,h*.28-.2)],22,'dsteel') for e in (-.6,0,.6)]
            elif k=='v': cyl(P,cx,cy,q,w*.9,h*.72,r.choice(('pipe','sheett','white')),seg=22); P.lathe((cx,cy,q+h*.72),(0,0,1),[(0,w*.9),(1.4,w*.3)],22,mat='steel')
            elif k=='h': bx(P,cx-w,cx+w,cy-w,cy+w,q,q+h*.7,'sheett',.12); louver(P,cx-w*.7,cx+w*.7,cy-w,q+1.5,q+h*.55)
            else: duct(P,[(cx,y0+1,q+h*.5),(cx,y1-1,q+h*.5)],1.7,'rust')
            y=y0-.9; path(P,[(xs[i]+1.4,y,z-h+.3),(xs[i]+1.4,y,z-3.2-i%2),(xs[i+1],y,z-3.2-i%2)],r.choice((.45,.6,.8)),r.choice(('piper','pipe','steel')),10)
    steps(P,x0+1,y0-2.2,G,H-2,-1); return H
# --- the picture: steam, fire, lights, wear
def volumes(S):
    for i,(k,at,r,h,col) in enumerate(STEAM):
        x,y,z=at; n=16; B=P_(); R=[]; wind=V((.55,.20,0))*h*.62
        for j in range(n+1): t=j/n; q=r*(1+(2.0 if k=='steam' else 3.4)*t**.8) if k!='fire' else r*(.9+2.2*math.sin(PI*min(1,t*.9+.12)))*(1-t*.55); c=V((x,y,z+h*t))+wind*t**1.6*(1 if k!='fire' else .7); R.append([c+V((math.cos(a),math.sin(a),0))*q for a in (2*PI*m/20 for m in range(20))])
        B.loft(R,bevel=0,mat=kit.MATS[0]); me=bpy.data.meshes.new('vol'); B.hi.to_mesh(me); o=bpy.data.objects.new('vol',me); S.collection.objects.link(o); m=bpy.data.materials.new('vol%d'%i); m.use_nodes=True; N=m.node_tree.nodes; K=m.node_tree.links; N.clear(); O=N.new('ShaderNodeOutputMaterial'); g=N.new('ShaderNodeNewGeometry'); p=N.new('ShaderNodeSeparateXYZ'); K.new(g.outputs['Position'],p.inputs[0]); me.materials.clear(); me.materials.append(m); [setattr(f,'material_index',0) for f in me.polygons]
        def ma(op,a,b=0.,c=0.,cl=False):
            q=N.new('ShaderNodeMath'); q.operation=op; q.use_clamp=cl
            for s,v in zip(q.inputs,(a,b,c)):
                if isinstance(v,(int,float)): s.default_value=v
                else: K.new(v,s)
            return q.outputs[0]
        t=ma('DIVIDE',ma('SUBTRACT',p.outputs[2],z),h,0,True); f=ma('POWER',t,1.6); w=1 if k!='fire' else .7
        dx=ma('SUBTRACT',p.outputs[0],ma('MULTIPLY_ADD',f,wind.x*w,x)); dy=ma('SUBTRACT',p.outputs[1],ma('MULTIPLY_ADD',f,wind.y*w,y)); d=ma('SQRT',ma('ADD',ma('MULTIPLY',dx,dx),ma('MULTIPLY',dy,dy)))
        rr=ma('MULTIPLY',r,ma('MULTIPLY_ADD',ma('POWER',t,.8),2.0 if k=='steam' else 3.4,1.0)) if k!='fire' else ma('MULTIPLY_ADD',ma('SINE',ma('MULTIPLY_ADD',t,2.83,.38)),r*2.0,r*.35); e=ma('DIVIDE',d,rr)
        tx=N.new('ShaderNodeTexNoise'); tx.inputs['Scale'].default_value=(2.6/r if k!='fire' else .42)/(1.5 if k!='fire' else 1); tx.inputs['Detail'].default_value=5; tx.inputs['Roughness'].default_value=.62; K.new(g.outputs['Position'],tx.inputs['Vector'])
        den=ma('SUBTRACT',ma('MULTIPLY_ADD',tx.outputs[0],1.9,.05),ma('POWER',e,1.5),0,True)
        if k=='fire':
            E=N.new('ShaderNodeEmission'); q=N.new('ShaderNodeValToRGB'); K.new(ma('SUBTRACT',ma('MULTIPLY',den,1.5),ma('MULTIPLY',t,.55),0,True),q.inputs[0]); e0=q.color_ramp.elements; e0[0].color=(.9,.07,.005,1); e0[1].color=(1,.72,.22,1); e0.new(.45).color=(1,.26,.03,1); K.new(q.outputs[0],E.inputs[0]); K.new(ma('MULTIPLY',ma('MULTIPLY',den,ma('SUBTRACT',1.05,t,0,True)),7.0),E.inputs[1]); K.new(E.outputs[0],O.inputs['Volume'])
        else:
            T=N.new('ShaderNodeVolumePrincipled'); T.inputs['Color'].default_value=(*col,1); T.inputs['Anisotropy'].default_value=.25; fade=ma('POWER',ma('SUBTRACT',1,t,0,True),1.1 if k=='steam' else 1.5); K.new(ma('MULTIPLY',ma('MULTIPLY',den,fade),(1.9/max(r,14 if r<6 else 6.5) if k=='steam' else .28)),T.inputs['Density']); K.new(T.outputs[0],O.inputs['Volume'])
    for at,w,col,r in LIGHT: l=bpy.data.objects.new('l',bpy.data.lights.new('l','POINT')); S.collection.objects.link(l); l.location=at; l.data.energy=w; l.data.color=col; l.data.shadow_soft_size=r
    S.cycles.volume_step_rate=2; S.cycles.volume_max_steps=128; S.cycles.volume_bounces=2
def worn(S):
    """darker and used: stains, soot under edges and in corners, a lower sun (after china_hq.py)"""
    for m in bpy.data.materials:
        n=m.name.split('.')[0]
        if n in ('lamp','lit','spark','mesh','glass','flag','black') or n.startswith('vol') or n in ('v_glass','v_lamp') or not m.use_nodes: continue
        N=m.node_tree.nodes; K=m.node_tree.links; B=next((x for x in N if x.type=='BSDF_PRINCIPLED'),None)
        if not B or not B.inputs['Base Color'].links: continue
        c=B.inputs['Base Color'].links[0].from_socket; g=N.new('ShaderNodeNewGeometry')
        def ramp(v,a,b,lo,hi): q=N.new('ShaderNodeMapRange'); K.new(v,q.inputs[0]); [setattr(q.inputs[i+1],'default_value',x) for i,x in enumerate((a,b,lo,hi))]; return q.outputs[0]
        def noise(s,d,off): q=N.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=s; q.inputs['Detail'].default_value=d; q.inputs['Roughness'].default_value=.66; v=N.new('ShaderNodeVectorMath'); v.operation='ADD'; v.inputs[1].default_value=(off,off*2,off*.5); K.new(g.outputs['Position'],v.inputs[0]); K.new(v.outputs[0],q.inputs['Vector']); return q.outputs[0]
        L=[ramp(noise(.09,9,40),.40,.62,.72,1.06),ramp(noise(.8,7,90),.36,.66,.76,1.10)]
        if n!='ground': a=N.new('ShaderNodeAmbientOcclusion'); a.samples=4; a.inputs['Distance'].default_value=9; L.append(ramp(a.outputs['AO'],.10,.80,.56,1.05))
        else: L.append(ramp(noise(.02,6,10),.35,.65,.72,.95))
        for f in L: v=N.new('ShaderNodeVectorMath'); v.operation='SCALE'; K.new(c,v.inputs[0]); K.new(f,v.inputs['Scale']); c=v.outputs[0]
        K.new(c,B.inputs['Base Color'])
    u=bpy.data.objects['sun']; u.data.energy=4.5; u.data.color=(1,.87,.68); u.rotation_euler=V((.70,.50,-.56)).to_track_quat('-Z','Y').to_euler(); S.world.node_tree.nodes['Background'].inputs[1].default_value=.105; S.view_settings.exposure=.80
