"""Ideas for the two small extra power sources of the US and China (wind turbine, solar cells) as very simple pictures -> ../../docs/look-proposals/28-green-<us|china>-ideas.jpg"""
import sys; from supideas import *
WHITE,NAVY,CELL,FRAME,STONE=(232,232,226),(44,66,112),(40,66,124),(196,200,202),(168,158,138)
V=lambda *q:np.array(q,float)
def rotor(s,x,y,z,r,c,tip,hub,a0=.35,w=3.2,n=3,nose=6):
    """fan that looks at the front right; nose: how far the housing reaches in front of the mast"""
    d,p,u=V(.5,-.866,0),V(.866,.5,0),V(0,0,1); o=V(x,y,z)
    def ring(k,q): return [o+d*k+p*q*math.cos(2*PI*i/12)+u*q*math.sin(2*PI*i/12) for i in range(12)]
    for k0,q0,k1,q1,col in ((-6,2.2,nose-2,2.8,c),(nose-2,2.6,nose+1,2.4,hub),(nose+1,2.4,nose+3,.8,hub)):
        A,B=ring(k0,q0),ring(k1,q1); [s.face([A[i],A[(i+1)%12],B[(i+1)%12],B[i]],col,True) for i in range(12)]; s.face(B,col,True)
    for b in range(n):
        t=a0+2*PI*b/n; e=p*math.cos(t)+u*math.sin(t); g=p*-math.sin(t)+u*math.cos(t); f=o+d*nose; P=lambda k,m:f+e*k+g*m
        s.face([P(1.5,-.7),P(r*.22,-w*.45),P(r*.8,-w*.22),P(r*.8,w*.3),P(r*.22,w*.75),P(1.5,.7)],c,True); s.face([P(r*.8,-w*.22),P(r,-.25),P(r,.35),P(r*.8,w*.3)],tip,True)
def panel(s,x,y,z,w,h,c=CELL,rim=FRAME,tilt=.55,nx=4,ny=3):
    """one solar cell field: middle of its low edge at x,y,z; looks to the front (-y) and up"""
    v,n=V(0,math.cos(tilt),math.sin(tilt)),V(0,-math.sin(tilt),math.cos(tilt)); o=V(x,y,z); P=lambda a,b,k=0:o+V(a,0,0)+v*b+n*k
    s.solid([P(-w/2,0,-.6),P(w/2,0,-.6),P(w/2,h,-.6),P(-w/2,h,-.6)],[P(-w/2,0),P(w/2,0),P(w/2,h),P(-w/2,h)],rim)
    for i in range(nx):
        for j in range(ny): a0,a1,b0,b1=-w/2+.5+(w-1)*(i+.05)/nx,-w/2+.5+(w-1)*(i+.95)/nx,.5+(h-1)*(j+.05)/ny,.5+(h-1)*(j+.95)/ny; s.face([P(a0,b0,.1),P(a1,b0,.1),P(a1,b1,.1),P(a0,b1,.1)],[q*(1+.10*((i+j)%2)) for q in c],False,True)
    for a in (-w*.32,w*.32): q=P(a,h*.72,-.6); s.box(x+a-.5,x+a+.5,q[1]-.5,q[1]+.5,0,q[2],rim)
def wall3(s,x0,x1,y0,y1,h,c,t,cap=None,k=2):
    """low wall: back, left, right; the front stays open"""
    for q in ((x0,x1,y1-k,y1),(x0,x0+k,y0,y1-k),(x1-k,x1,y0,y1-k)): s.box(*q,0,h,c,t); cap and s.box(q[0]-.4,q[1]+.4,q[2]-.4,q[3]+.4,h,h+.9,cap)
def cabinet(s,x,y,c,top,w=7,d=5,h=8,sign=YEL): s.box(x,x+w,y,y+d,0,h,c,top); s.front(x+1,x+w/2-.3,y,1,h-1.5,[q*.8 for q in c]); s.front(x+w/2+.3,x+w-1,y,1,h-1.5,[q*.8 for q in c]); s.front(x+w/2+1,x+w-2,y-.1,h*.45,h*.45+1.8,sign)
def hut(s,x,y,w=10,d=8,h=8): s.box(x,x+w,y,y+d,0,h,WALLC); s.front(x+w/2-1.6,x+w/2+1.6,y,0,5.6,RED); s.gable(x,x+w,y,y+d,h,4.5,TILE_,e=1.8,hip=2.2,curl=.8)
def us_wind_a(s):
    s.box(-13,13,-13,13,-1,.8,SLAB); s.cyl(0,0,7,.8,3.5,CON,CON2); s.cyl(0,0,2.9,3.5,20,WHITE,r1=2.5); s.cyl(0,0,2.55,20,24,BLUE,r1=2.45); s.cyl(0,0,2.45,24,56,WHITE,r1=1.5); rotor(s,0,0,58,25,WHITE,BLUE,FRAME); cabinet(s,3.6,-11.5,CON,BLUE,6.5,4.5); wall3(s,-13,13,-13,13,4,CON,CON2,None,1.6); s.front(-1.4,1.4,-2.9,4,10,DARK)
def us_wind_b(s):
    s.box(-14,14,-14,14,-1,.8,SLAB); f=lambda z:6.5-4.9*z/52
    for z0,z1 in zip(range(0,52,13),range(13,65,13)):
        a,b=f(z0),f(z1); C0,C1=[(a*i,a*j,z0) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))],[(b*i,b*j,z1) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))]
        for i in range(4): k=(i+1)%4; s.solid([(C0[i][0]+u,C0[i][1]+v,z0) for u,v in ((-.55,-.55),(.55,-.55),(.55,.55),(-.55,.55))],[(C1[i][0]+u,C1[i][1]+v,z1) for u,v in ((-.55,-.55),(.55,-.55),(.55,.55),(-.55,.55))],FRAME); s.line(C0[i],C1[k],(92,94,96),3); s.line(C0[k],C1[i],(92,94,96),3); s.line(C1[i],C1[k],(92,94,96),4)
    s.box(-2.6,2.6,-2.6,2.6,52,54,BLUE); rotor(s,0,0,57,25,WHITE,(206,92,70),BLUE,.9); wall3(s,-14,14,-14,14,4,CON,CON2,None,1.6); cabinet(s,-3.5,-3,GREEN,CON2)
def us_solar_a(s):
    s.box(-24,24,-17,17,-1,.8,SLAB); wall3(s,-24,24,-17,17,4,CON,CON2,BLUE,1.6); [panel(s,x,y,2.2,13,10) for y in (-13,1) for x in (-15,-1,13)]; cabinet(s,-21,11,CON,BLUE,6,4,9); cabinet(s,-13,11,CON,BLUE,6,4,9)
def us_solar_b(s):
    s.box(-22,22,-16,16,-1,.8,SLAB); wall3(s,-22,22,-16,16,4,CON,CON2,None,1.6); s.cyl(0,2,4.5,.8,3,CON,CON2); s.cyl(0,2,1.8,3,12.4,WHITE); s.cyl(0,2,1.85,8,10,BLUE)
    v=V(0,math.cos(.6),math.sin(.6)); [panel_free(s,(i*12.6,-8,8),j*10.4,v) for i in (-1,0,1) for j in (0,1)]; cabinet(s,11,7,GREEN,CON2,8,5,7)
def panel_free(s,o,b0,v,w=12,h=9.8,c=CELL,rim=FRAME):
    o=V(*o)+v*b0; n=np.cross(V(1,0,0),v); P=lambda a,b,k=0:o+V(a,0,0)+v*b+n*k; s.solid([P(-w/2,0,-.8),P(w/2,0,-.8),P(w/2,h,-.8),P(-w/2,h,-.8)],[P(-w/2,0),P(w/2,0),P(w/2,h),P(-w/2,h)],rim,None,True)
    for i in range(4):
        for j in range(3): a0,a1,b,b1=-w/2+.5+(w-1)*(i+.05)/4,-w/2+.5+(w-1)*(i+.95)/4,.5+(h-1)*(j+.05)/3,.5+(h-1)*(j+.95)/3; s.face([P(a0,b,.1),P(a1,b,.1),P(a1,b1,.1),P(a0,b1,.1)],[q*(1+.10*((i+j)%2)) for q in c],False,True)
def ch_wind_a(s):
    s.cyl(0,0,15,-1,2.2,STONE,(182,172,150),n=8); s.cyl(0,0,9,2.2,10,WALLC,n=8); s.cyl(0,0,11.5,10,14,TILE_,r1=3.4,n=8); s.cyl(0,0,2.8,13.5,46,(214,208,194),r1=1.9); s.cyl(0,0,2.9,16,20,RED,r1=2.8); s.cyl(0,0,2.45,36,38.5,RED,r1=2.35); s.cyl(0,0,1.9,46,56,(214,208,194),r1=1.5); rotor(s,0,0,58,25,(226,222,210),RED,RED); s.front(-1.7,1.7,-8.4,2.2,8,RED)
    [s.box(11*math.cos(t)-.8,11*math.cos(t)+.8,11*math.sin(t)-.8,11*math.sin(t)+.8,2.2,5,STONE) or s.box(11*math.cos(t)-.5,11*math.cos(t)+.5,11*math.sin(t)-.5,11*math.sin(t)+.5,5,6.4,GOLD) for t in (-PI*.28,-PI*.72)]
def ch_wind_b(s):
    s.box(-13,13,-13,13,-1,1.5,STONE,(182,172,150)); s.box(-7,7,-7,7,1.5,15,STONE,None,2.4); s.box(-5.6,5.6,-5.6,5.6,15,16.6,(150,142,124)); [s.box(x-1,x+1,y-1,y+1,16.6,18.8,STONE) for x in (-4.4,0,4.4) for y in (-4.4,0,4.4) if x or y]; s.front(-2,2,-7,1.5,8,RED)
    s.cyl(0,0,2.2,16.6,56,(150,48,38),r1=1.5); s.cyl(0,0,2.1,30,32,GOLD,r1=2.0); s.cyl(0,0,1.9,42,44,GOLD,r1=1.8); rotor(s,0,0,58,25,(226,222,210),RED,GOLD,.9); hut(s,3.5,-12.5,8,6,5.5); wall3(s,-13,13,-13,13,4.5,WALLC,TILE_,TILE_,1.4)
def ch_solar_a(s):
    s.box(-24,24,-17,17,-1,1.2,STONE,(182,172,150)); wall3(s,-24,24,-17,17,5,WALLC,TILE_,TILE_,1.6); [panel(s,x,y,2.6,13,10,(38,58,104),RED) for y in (-13,1) for x in (-15,-1,13)]; hut(s,-21.5,11.6,7,4,10); [s.box(x-1.2,x+1.2,-17,-14.6,0,7.5,STONE) or s.box(x-.8,x+.8,-16.6,-15,7.5,9.4,GOLD) for x in (-22.8,22.8)]
def ch_solar_b(s):
    for k,(y0,y1) in enumerate(((-17,-6),(-6,5),(5,17))): s.box(-21,21,y0,y1,-1,1.5+k*5,STONE,(182,172,150)); s.box(-21,21,y0-.01,y0+.6,.4+k*5,1.5+k*5,RED)
    for k,y in enumerate((-15.5,-4.5,6.5)): [panel(s,x,y,2.6+k*5,17,9.5,(38,58,104),(206,166,70),.5) for x in (-7,11.5)]
    s.box(-21,-16.6,-17,17,-1,15.5,WALLC,(150,142,124)); s.box(-16.6,21,14.8,17,-1,15.5,WALLC,(150,142,124)); [s.box(*q,y,y+2,15.5,17.4,WALLC) for y in range(-17,16,4) for q in ((-21,-19.6),(-18,-16.6))]; [s.box(x,x+2,15.6,17,15.5,17.4,WALLC) for x in range(-14,20,4)]; s.box(-22,-15.6,10.6,18,-1,21,WALLC); s.front(-20,-17.6,10.6,16.5,19.5,RED); s.side(-15.6,13,15.6,16.5,19.5,RED); s.gable(-22,-15.6,10.6,18,21,4,TILE_,'y',e=1.6,hip=2,curl=.8)
def us_wind(s,h=90):
    """chosen form: tall, the mast stands straight in the ground"""
    s.cyl(0,0,3.5,0,h*.4,WHITE,r1=2.8); s.cyl(0,0,2.85,h*.4,h*.4+5,BLUE,r1=2.7); s.cyl(0,0,2.7,h*.4+5,h-2,WHITE,r1=1.6); rotor(s,0,0,h,31,WHITE,BLUE,FRAME); s.front(-1.3,1.3,-3.5,0,6,DARK)
LAC,LAC2=(176,44,34),(120,34,28)
def strut(s,a,b,w,c): a,b=V(*a),V(*b); s.solid([a+V(u*w,v*w,0) for u,v in ((-1,-1),(1,-1),(1,1),(-1,1))],[b+V(u*w,v*w,0) for u,v in ((-1,-1),(1,-1),(1,1),(-1,1))],c)
def ch_lattice(s,roofs=1,h=86,n=6):
    """like a telephone mast: four legs, rings and crosses between them; gold joints, a small tiled roof under the fan"""
    f=lambda z:8.2-5.9*(z/h)**.8; Z=[h*(1-(1-k/n)**1.18) for k in range(n+1)]; C=lambda z:[(f(z)*i,f(z)*j,z) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))]
    for z0,z1 in zip(Z,Z[1:]):
        A,B=C(z0),C(z1)
        for i in range(4): k=(i+1)%4; strut(s,A[i],B[i],.75,LAC); s.line(A[i],B[k],LAC2,4); s.line(A[k],B[i],LAC2,4); s.line(B[i],B[k],LAC,5); s.box(B[i][0]-1.1,B[i][0]+1.1,B[i][1]-1.1,B[i][1]+1.1,z1-.9,z1+.9,GOLD)
    for z in [h-.5]+([Z[3]-.5] if roofs>1 else []): w=f(z)+1.2; s.box(-w,w,-w,w,z,z+1.2,GOLD); s.solid([(a*(w+2.6),b*(w+2.6),z+1.9) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))],[(a*(1.6 if z>h-1 else f(z)),b*(1.6 if z>h-1 else f(z)),z+4.6) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))],TILE_)
    s.cyl(0,0,1.6,h+4,h+7,LAC); rotor(s,0,0,h+9,31,(226,222,210),RED,GOLD,.9)
def ch_lattice2(s): ch_lattice(s,2)
S4=dict(wind=((us_wind,'USA  Wind'),(ch_lattice,'China  1'),(ch_lattice2,'China  2')),us=((us_wind_a,'Wind A'),(us_wind_b,'Wind B'),(us_solar_a,'Solar A'),(us_solar_b,'Solar B')),china=((ch_wind_a,'Wind A'),(ch_wind_b,'Wind B'),(ch_solar_a,'Solar A'),(ch_solar_b,'Solar B')))
if __name__=='__main__':
    for k in sys.argv[1:]:
        if k=='wind':
            W,HH=520,820; F=ImageFont.truetype('arialbd.ttf',30); S=Image.new('RGB',(3*W+16,HH),(24,24,24))
            for i,(f,t) in enumerate(S4[k]): s=Sketch(); f(s); p=s.picture(W,HH,6.6,(0,0,50),(184,166,138)); d=ImageDraw.Draw(p); d.rectangle((0,0,d.textlength(t,F)+28,48),fill=(24,24,24)); d.text((14,7),t,(240,236,225),F); S.paste(p,((W+8)*i,0))
            S.save(f'{origview.H}/../../docs/look-proposals/29-wind-tall.jpg',quality=90); continue
        W,HH=700,640; F=ImageFont.truetype('arialbd.ttf',30); S=Image.new('RGB',(2*W+8,2*HH+8),(24,24,24))
        for i,(f,t) in enumerate(S4[k]):
            s=Sketch(); f(s); p=s.picture(W,HH,6.6 if i<2 else 10,(0,0,36 if i<2 else 8),(184,166,138)); t=('USA  ' if k=='us' else 'China  ')+t; d=ImageDraw.Draw(p); d.rectangle((0,0,d.textlength(t,F)+28,48),fill=(24,24,24)); d.text((14,7),t,(240,236,225),F); S.paste(p,((W+8)*(i%2),(HH+8)*(i//2)))
        S.save(f'{origview.H}/../../docs/look-proposals/28-green-{k}-ideas.jpg',quality=90)
