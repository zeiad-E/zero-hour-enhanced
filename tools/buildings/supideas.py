"""Ideas for the supply centers (the "money house") of the three sides as very simple pictures -> ../../docs/look-proposals/25-supply-<us|china|gla>-ideas.jpg"""
import sys; from sketch import *; from PIL import ImageFont; import origview
CON,CON2,PALE,DARK,BLUE,GLASS=(186,178,160),(150,143,128),(222,220,210),(84,84,82),(52,92,178),(70,112,146); CRATE,GREEN,RUST,GOLD,RED=(168,134,84),(104,116,82),(150,92,58),(224,172,58),(178,48,38); SLAB,ASPH,YEL=(172,166,150),(104,104,102),(228,186,62)
TILE_,WALLC,GREY=(146,84,56),(190,178,154),(140,140,134); ADOBE,ADOBE2,CLOTH,CLOTH2=(214,182,122),(184,148,92),(196,112,52),(150,60,44)
def crates(s,x,y,n=2,c=CRATE,w=5,z=1): [s.box(x+i*(w+.6),x+i*(w+.6)+w,y+j*(w+.6),y+j*(w+.6)+w,z+k*w,z+(k+1)*w-.2,c) for i in range(n) for j in range(2) for k in range(2-(i+j)%2)]
def cont(s,x,y,z,c,ax='x',L=20,w=8,h=8): s.box(x,x+(L if ax=='x' else w),y,y+(w if ax=='x' else L),z,z+h,c); [s.front(x+L*(i+.3)/7,x+L*(i+.5)/7,y,z+1,z+h-1,[q*.72 for q in c]) for i in range(7) if ax=='x']; [s.side(x+w,y+L*(i+.3)/7,y+L*(i+.5)/7,z+1,z+h-1,[q*.72 for q in c]) for i in range(7) if ax!='x']
def pad(s,x,y,w,z=1.2): s.box(x-w-2,x+w+2,y-w-2,y+w+2,0,z,ASPH); z+=.1; [s.on(*q,z+k*.1,c) for k,(q,c) in enumerate((((x-w,x+w,y-w,y+w),(206,92,70)),((x-w+1.8,x+w-1.8,y-w+1.8,y+w-1.8),ASPH)))]; s.disc(x,y,w*.66,z+.2,YEL,r0=w*.58); [s.on(x+a,x+b,y+c,y+d,z+.3,(236,236,230)) for a,b,c,d in ((-w*.34,-w*.2,-w*.4,w*.4),(w*.2,w*.34,-w*.4,w*.4),(-w*.2,w*.2,-w*.08,w*.08))]
def shutters(s,x0,x1,y,n,z0=1,h=13,c=(146,148,148)):
    w=(x1-x0)/n
    for i in range(n): a=x0+w*(i+.18); b=x0+w*(i+.82); s.box(a-1.4,b+1.4,y-1.6,y,z0,z0+h+2,CON2); s.front(a,b,y-1.6,z0,z0+h,c); [s.front(a,b,y-1.75,z0+h*k/6,z0+h*k/6+.5,(108,110,110)) for k in range(1,6)]
def wins(s,x0,x1,y,z,n,w=3,h=4,c=GLASS): [s.front(x0+(x1-x0)*(i+.5)/n-w/2,x0+(x1-x0)*(i+.5)/n+w/2,y,z,z+h,c) for i in range(n)]
def winx(s,x,y0,y1,z,n,w=3,h=4,c=GLASS): [s.side(x,y0+(y1-y0)*(i+.5)/n-w/2,y0+(y1-y0)*(i+.5)/n+w/2,z,z+h,c) for i in range(n)]
def fence(s,pts,h=8):
    for (a,b),(c,d) in zip(pts,pts[1:]): n=max(1,round(math.hypot(c-a,d-b)/9)); P=[(a+(c-a)*i/n,b+(d-b)*i/n) for i in range(n+1)]; [s.line((*p,1),(*p,h),w=3) for p in P]; [s.line((*p,z),(*q,z),w=2) for p,q in zip(P,P[1:]) for z in (1.5,h)]; [s.line((*p,1.5),(*q,h),(120,116,108),1) for p,q in zip(P,P[1:])]
def warehouse(s,x0,x1,y0,y1,h,n=3,ribs=8): s.box(x0,x1,y0,y1,0,h,CON); s.box(x0-.5,x1+.5,y0-.5,y1+.5,h-2,h,BLUE); s.vault(x0,x1,y0,y1,h,8,PALE,ribs=ribs); shutters(s,x0+4,x1-4,y0,n)
def us_a(s):
    s.box(-46,46,-47,47,-1,.8,SLAB); warehouse(s,-42,44,20,44,17,4); s.box(-42,-16,20,44,17,31,CON,CON2); s.box(-42.5,-15.5,19.5,44.5,29,31,BLUE); wins(s,-41,-17,20,22,4,4,5); s.box(-36,-22,26,38,31,34,CON2); s.solid([(-35,27,34),(-23,27,34),(-23,37,34),(-35,37,34)],[(-37,25,41),(-21,25,41),(-21,39,41),(-37,39,41)],GLASS,PALE); s.line((-29,32,41),(-29,32,56),w=3); s.dome(-18.5,40,3.4,32,PALE)
    pad(s,14,-18,24); [s.box(-44+i*13,-33+i*13,-4,7,1,1.6,YEL) for i in range(2)]; cont(s,-42,-2,1,BLUE,'x',20); cont(s,-42,-2,9,GREEN,'x',20); cont(s,-42,8,1,RUST,'x',20); cont(s,-42,-14,1,GREY,'x',20); s.cyl(-32,-34,9,0,22,PALE,CON2); s.cyl(-32,-34,9.4,20,22,RUST,CON2); crates(s,-16,6,3); fence(s,[(-45,-45),(-45,18)]); fence(s,[(-45,-45),(-22,-45)])
def us_b(s):
    s.box(-46,46,-47,47,-1,.8,SLAB); warehouse(s,-6,44,24,45,16,3,6); s.box(-44,-8,24,45,0,24,CON,CON2); s.box(-44.5,-7.5,23.5,45.5,21.5,23.5,BLUE); wins(s,-42,-10,24,13,5,4,5); wins(s,-42,-10,24,4,5,4,5); pad(s,18,-20,22)
    for y in (-36,16): [s.box(x-1.3,x+1.3,y-1.3,y+1.3,0,34,YEL) for x in (-42,-14)]
    [s.box(x-1.6,x+1.6,-38,18,34,38,YEL) for x in (-42,-14)]; s.box(-45,-11,-14,-8,38,42,YEL); s.box(-32,-24,-15,-7,40,45,DARK); [s.line((-28+a,-11+b,40),(-28+a,-11+b,25),w=3) for a in (-3,3) for b in (-2,2)]; cont(s,-38,-15,17,RED,'x',20)
    for i,(y,c) in enumerate(((-34,BLUE),(-24,GREEN),(0,RUST),(10,GREY))): cont(s,-38,y,1,c,'x',20); i in (0,3) and cont(s,-38,y,9,(RUST,BLUE)[i//3],'x',20)
    crates(s,-6,8,3)
def us_c(s):
    s.box(-46,46,-47,47,-1,.8,SLAB); s.box(-44,30,14,46,0,22,CON,CON2,4); s.box(-38,8,18,42,22,36,CON,CON2,3); s.box(-41,27,17,43,19.5,21.5,BLUE); s.box(-35.5,5.5,20.5,39.5,33.8,35.6,BLUE)
    n=28; c=(-20,12.5,12); [s.face([(c[0],c[1],c[2])]+[(c[0]+r*math.cos(t),c[1],c[2]+r*math.sin(t)) for t in (2*PI*i/n,2*PI*(i+1)/n)],q) for r,q in () for i in range(n)]
    def wheel(x,y,z,r,col): f=lambda i:(x+r*math.cos(2*PI*i/n),y,z+r*math.sin(2*PI*i/n)); [s.face([(x,y,z),f(i),f(i+1)],col) for i in range(n)]; [s.face([f(i),(f(i)[0],y+5,f(i)[2]),(f(i+1)[0],y+5,f(i+1)[2]),f(i+1)],col,True) for i in range(n)]
    wheel(-20,13,12,11,DARK); wheel(-20,11.5,12,9.4,(196,196,190)); wheel(-20,10.8,12,4,GOLD); [s.box(-20+8*math.cos(t)-.8,-20+8*math.cos(t)+.8,10.6,11.4,12+8*math.sin(t)-.8,12+8*math.sin(t)+.8,DARK) for t in (2*PI*i/12 for i in range(12))]
    shutters(s,2,26,15.5,2); wins(s,-34,4,20,26,6,4,5); s.cyl(38,36,7,0,26,PALE,CON2); s.dome(-26,31,6,37,PALE); s.box(0,4,28,32,36,42,CON2); pad(s,16,-20,23)
    [s.box(-42+i*9,-35+i*9,-2+j*9,5+j*9,1,3.4+2*((i+j)%2),GOLD) for i in range(2) for j in range(1)]; cont(s,-42,-16,1,GREEN,'x',20); cont(s,-42,-26,1,BLUE,'x',20); s.box(-44,-28,-45,-33,0,11,CON,CON2); winx(s,-28,-44,-34,4,2); wins(s,-43,-29,-45,4,3); fence(s,[(-45,-32),(-45,12)])
def froof(s,x0,x1,y0,y1,z,h,ax='x',e=3): s.gable(x0,x1,y0,y1,z,h,TILE_,ax,e,hip=min(x1-x0,y1-y0)*.38); s.box(x0-e+.5,x1+e-.5,y0-e+.5,y1+e-.5,z-1,z+.2,GOLD)
def train(s,x,y,n,flat=False):
    for i in range(n): a=x+i*25; s.box(a,a+22,y,y+9,2.4,4,DARK); cont(s,a+1,y+.6,4,(GREEN,RUST,RED,GREY)[i%4],'x',20,7.8,7.5)
    a=x+n*25; s.box(a,a+20,y,y+9,2.4,11,RED); s.box(a+2,a+9,y+.5,y+8.5,11,16,RED,DARK); winx(s,a+9,y+1,y+8,12,2,2.6,2.6); s.side(a+20,y+.5,y+8.5,4,5,YEL)
def rails(s,x0,x1,y): [s.on(x,x+1.6,y-1,y+10,.9,(112,90,68)) for x in np.arange(x0,x1-1,4)]; [s.on(x0,x1,y+k,y+k+.9,1.0,(150,150,150)) for k in (1,7)]
def ch_a(s):
    s.box(-54,54,-49,49,-1,.8,SLAB); rails(s,-54,54,-16); rails(s,-54,54,-30); train(s,-50,-16,3); s.box(-46,30,10,40,0,18,WALLC); wins(s,-44,28,10,6,9,4,7); froof(s,-46,30,10,40,18,11); s.box(-24,8,14,36,24,38,WALLC); wins(s,-22,6,14,29,5,4,6); froof(s,-24,8,14,36,38,10); s.front(-12,-4,14,24.5,27.5,RED)
    [s.box(x-.9,x+.9,-3,-1.2,0,13,RED) for x in np.arange(-44,32,12)]; s.gable(-46,30,-4,8,13,3,TILE_,'x',1); [s.cyl(44,y,9,0,26,PALE,CON2) for y in (38,18)]; [s.cyl(44,y,9.3,24,26.5,RUST,CON2) for y in (38,18)]; crates(s,-40,-44,4); crates(s,10,-44,3); cont(s,-12,-44,1,GREEN)
def ch_b(s):
    s.box(-54,54,-49,49,-1,.8,SLAB); [(s.cyl(x,y,10,0,40,PALE,CON2),s.cyl(x,y,10.3,13,14.5,RUST),s.cyl(x,y,10.3,27,28.5,RUST),s.cyl(x,y,10.3,40,46,GREY,r1=2)) for x in (-40,-18,4) for y in (38,16)]; s.box(-46,10,24,30,47,52,RED); s.box(20,34,26,42,0,50,WALLC); froof(s,20,34,26,42,50,9); winx(s,34,28,40,38,2,3,6); wins(s,21,33,26,38,2,3,6)
    s.solid([(33,-6,2),(38,-6,2),(38,0,2),(33,0,2)],[(24,26,46),(29,26,46),(29,31,46),(24,31,46)],GREY); rails(s,-54,54,-18); train(s,-46,-18,2); s.box(-48,-10,-46,-26,0,14,WALLC); wins(s,-46,-12,-46,5,5,4,6); froof(s,-48,-10,-46,-26,14,9); winx(s,-10,-44,-28,5,2,4,6); s.box(28,46,-12,4,0,11,CON2); crates(s,6,-44,4); crates(s,32,-44,2); [s.box(x,x+7,0,6,1,4,(212,186,120)) for x in (-40,-30,-20)]
def ch_c(s):
    s.box(-54,54,-49,49,-1,.8,SLAB); s.box(-46,40,4,46,0,7,CON2,CON); s.box(-42,36,10,42,7,28,WALLC); [s.cyl(x,7.5,1.7,7,26,RED,n=12) for x in np.arange(-40,36,9.2)]; wins(s,-40,34,10,12,8,4,10,(60,48,40)); froof(s,-42,36,8,42,28,10); s.box(-24,18,16,38,34,48,WALLC); wins(s,-22,16,16,38,6,4,6); froof(s,-24,18,16,38,48,12); s.box(-7,1,15,15.8,38,46,RED); s.front(-5,-1,14.8,40,44,GOLD)
    [s.box(-8-k*1.5,4+k*1.5,4-2*(k+1),4-2*k,0,7-k*1.7,CON) for k in range(4)]; [(s.line((x,-4,1),(x,-4,30),w=5),s.face([(x,-4,20),(x+9,-4,20),(x+9,-4,29),(x,-4,29)],RED,True)) for x in (-30,18)]
    [(s.box(x,x+12,-46,-34,0,16,CON2,i=1.5),froof(s,x,x+12,-46,-34,16,6)) for x in (-50,38)]; rails(s,-30,54,-22); train(s,-26,-22,2); [s.box(-50+i*8,-44+i*8,-22+j*8,-16+j*8,1,4+2*((i+j)%2),GOLD) for i in range(2) for j in range(2)]; crates(s,-30,-44,4); cont(s,4,-44,1,GREEN); cont(s,4,-44,9,RUST)
def awning(s,x,y,w,d,z=12,c=CLOTH,drop=4): [s.line((x+a,y+b,0),(x+a,y+b,z-(drop if b==0 else 0)),(104,78,50),5) for a in (0,w) for b in (0,d)]; m=5; f=lambda i,j:(x+w*i/m,y+d*j/m,z-drop*(1-j/m)-2.2*math.sin(PI*i/m)*math.sin(PI*j/m)); [s.face([f(i,j),f(i+1,j),f(i+1,j+1),f(i,j+1)],c if i%2 else [q*.86 for q in c],True) for i in range(m) for j in range(m)]
def adobe(s,x0,x1,y0,y1,z0,z1,c=ADOBE): s.box(x0,x1,y0,y1,z0,z1,c,ADOBE2,.8); [s.box(*q,z1,z1+2,ADOBE) for q in ((x0+.8,x1-.8,y0+.8,y0+2.2),(x0+.8,x1-.8,y1-2.2,y1-.8),(x0+.8,x0+2.2,y0+2.2,y1-2.2),(x1-2.2,x1-.8,y0+2.2,y1-2.2))]
def arch(s,x,y,w,h,c=(70,52,36)): s.front(x-w/2,x+w/2,y-.1,.8,h-w/2,c); s.face([(x+w/2*math.cos(t),y-.25,h-w/2+w/2*math.sin(t)) for t in (PI*i/10 for i in range(11))],c)
def archx(s,x,y,w,h,c=(70,52,36)): s.side(x+.1,y-w/2,y+w/2,.8,h-w/2,c); s.face([(x+.25,y+w/2*math.cos(t),h-w/2+w/2*math.sin(t)) for t in (PI*i/10 for i in range(11))],c)
def gl_a(s):
    s.box(-38,38,-37,37,-1,.8,(188,166,122)); adobe(s,-34,16,6,34,0,18); adobe(s,-34,-8,12,34,20,34); [arch(s,x,6,7,13) for x in (-26,-13,0,11)]; wins(s,-32,-10,12.6,25,3,3,5,(70,52,36)); adobe(s,18,35,14,34,0,26); s.cyl(26.5,24,8.6,26,29,PALE); s.dome(26.5,24,8,29,GOLD,1.05); s.line((26.5,24,37),(26.5,24,44),w=4)
    awning(s,-34,-10,15,14); awning(s,-17,-10,15,14,12,CLOTH2); awning(s,0,-10,15,14); awning(s,18,-6,16,16,15,CLOTH2); awning(s,-30,-32,16,14,11,CLOTH2); awning(s,-10,-32,16,14,11)
    [crates(s,x,y,2,c,3) for x,y,c in ((-32,-8,CRATE),(-14,-8,GREEN),(3,-8,CRATE),(-27,-29,CRATE),(-7,-29,GREEN),(22,-3,CRATE))]; [s.cyl(x,y,2.2,0,6,RUST) for x,y in ((14,-28),(19,-26),(15,-22))]; cont(s,16,-16,1,GREEN,'x',18); crates(s,2,20,2,GREEN,5,20)
def gl_b(s):
    s.box(-38,38,-37,37,-1,.8,(188,166,122)); [s.box(*q,0,13,ADOBE,ADOBE2) for q in ((-37,37,33,37),(-37,-33,-37,33),(33,37,2,33),(-33,-16,-37,-33),(10,37,-37,-33))]; [(s.box(x-6,x+6,y-6,y+6,0,24,ADOBE,ADOBE2,1),s.box(x-6.5,x+6.5,y-6.5,y+6.5,24,26,ADOBE2),[s.box(x+a*4.6-.6,x+a*4.6+.6,y+b*4.6-.6,y+b*4.6+.6,26,33,(104,78,50)) for a in (1,-1) for b in (1,-1)],s.gable(x-6,x+6,y-6,y+6,33,4,RUST,'x',1.5,hip=5)) for x,y in ((-31,31),(31,31))]
    adobe(s,-18,18,8,31,0,20); arch(s,0,8,12,16); s.dome(0,20,9,20,GOLD); cont(s,-31,-6,1,RUST,'y',24); cont(s,-31,-6,9,GREEN,'y',24); cont(s,-20,-26,1,BLUE,'x',20); cont(s,-18,-26,9,RUST,'x',18); cont(s,12,-20,1,GREEN,'y',22); s.box(24,28,-16,-12,0,32,DARK); s.box(2,46,-15.4,-12.6,30,33,YEL); s.line((8,-14,30),(8,-14,16),w=4); s.box(4,12,-18,-10,11,16,CRATE); crates(s,-12,-10,3); crates(s,23,-4,2,GOLD,4); awning(s,20,-34,15,13,13)
def gl_c(s):
    s.box(-38,38,-37,37,-1,.8,(188,166,122)); adobe(s,-36,36,18,36,0,17); adobe(s,-36,-20,-22,18,0,17); [arch(s,x,18,7,13) for x in (-13,-2,9,20,30)]; [archx(s,-20,y,7,13) for y in (10,-1,-12)]; adobe(s,-36,-8,20,36,19,31); wins(s,-34,-10,20.6,23,4,3,5,(70,52,36)); s.cyl(14,27,8.4,19,22,PALE); s.dome(14,27,8,22,GOLD,.95); s.cyl(29,28,5,19,21,PALE); s.dome(29,28,4.6,21,GOLD,.95)
    s.box(-36,-22,-36,-22,0,34,ADOBE,ADOBE2,1.5); s.box(-36.5,-21.5,-36.5,-21.5,34,36,ADOBE2); [s.box(-29+a*5.4-.8,-29+a*5.4+.8,-29+b*5.4-.8,-29+b*5.4+.8,36,43,ADOBE) for a in (1,-1) for b in (1,-1)]; s.gable(-35,-23,-35,-23,43,5,CLOTH,'x',1.5,hip=6); awning(s,-16,-8,18,16,13); awning(s,10,-6,20,17,14,CLOTH2)
    crates(s,-13,-5,2,CRATE,3.4); crates(s,14,-3,3,GREEN,4); s.box(0,16,-32,-24,2,5,GREEN); s.box(0,10,-32,-24,5,12,CLOTH); s.box(11,16,-32,-24,5,11,GREEN,GREEN); s.side(16,-31,-25,7.5,10.4,GLASS); [s.cyl(x,-32.4,1.8,0,3.4,DARK,n=10) for x in (3,13)]; [s.cyl(x,y,2.2,0,6,RUST) for x,y in ((26,-28),(31,-27),(28,-23))]; crates(s,-16,-32,2)
def chinook(s,x,y,z=2,a=0):
    """the cargo helicopter, to show the size"""
    c=(96,104,78); s.box(x-3.2,x+3.2,y-13,y+13,z+1,z+8,c); s.box(x-2.6,x+2.6,y-16,y-13,z+1.5,z+6.5,GLASS,c); s.box(x-1.5,x+1.5,y-12,y-7,z+8,z+11,c); s.box(x-1.5,x+1.5,y+8,y+14,z+8,z+14,c)
    for yy,zz,q in ((y-10,z+11.3,.3),(y+11,z+14.3,1.1)): [s.face([(x+r*math.cos(t)-.6*math.sin(t),yy+r*math.sin(t)+.6*math.cos(t),zz) for r in (0,12)]+[(x+r*math.cos(t)+.6*math.sin(t),yy+r*math.sin(t)-.6*math.cos(t),zz) for r in (12,0)],(70,70,68),True) for t in (q+2*PI*i/3 for i in range(3))]
def slope(s,x0,x1,y0,y1,z0,z1,i=3,band=True): s.box(x0,x1,y0,y1,z0,z1,CON,CON2,i); q=i*(1-2.2/(z1-z0)); band and s.box(x0+q-.5,x1-q+.5,y0+q-.5,y1-q+.5,z1-2.6,z1-.8,BLUE)
def tower(s,x,y,z,h,w=6): s.box(x-w*.6,x+w*.6,y-w*.6,y+w*.6,z,z+h,CON,CON2); q=z+h; s.solid([(x-w*.7,y-w*.7,q),(x+w*.7,y-w*.7,q),(x+w*.7,y+w*.7,q),(x-w*.7,y+w*.7,q)],[(x-w,y-w,q+6),(x+w,y-w,q+6),(x+w,y+w,q+6),(x-w,y+w,q+6)],GLASS,CON2); s.box(x-w-.6,x+w+.6,y-w-.6,y+w+.6,q+6,q+7.6,PALE,CON2); s.line((x,y,q+7.6),(x,y,q+20),w=3)
def truck(s,x,y,c=GREEN): s.box(x-3.5,x+3.5,y-9,y-4,1.8,7.5,c); s.box(x-3.5,x+3.5,y-3.5,y+9,2,3.4,DARK); s.box(x-3.3,x+3.3,y-3.3,y+8.8,3.4,9.4,(132,124,92)); s.front(x-2.8,x+2.8,y-9,4.8,7,GLASS)
def us_d(s):
    """like the new command center: thick sloping concrete in steps, radome, tower; the pad raised in front, supplies go in through big doors"""
    s.box(-46,46,-47,47,-1,.8,SLAB); slope(s,-45,45,10,46,0,20,4); slope(s,-40,18,16,43,20,34,3); slope(s,-36,-10,20,40,34,45,2); s.dome(-23,30,7.5,45,PALE,1.1); tower(s,30,31,20,22); wins(s,-36,14,17.5,25,8,4,5); wins(s,-34,-12,21,37.5,4,4,4)
    shutters(s,-12,40,13,3,1,15); [s.box(x,x+4,6,14,0,14,CON,CON2,1) for x in (-16,40)]; s.box(-10,46,-46,4,0,3,CON2,ASPH); pad(s,18,-21,21,3); chinook(s,18,-21,3.4); [s.box(a,a+5,b,b+5,0,7,CON) for a in (-12,42) for b in (-47,-3)]
    [cont(s,-44,-4-i*10,1+8*j,c,'x',20) for i,j,c in ((0,0,BLUE),(0,1,GREEN),(1,0,RUST),(2,0,GREY),(2,1,BLUE))]; crates(s,-22,-22,2); s.box(-44,-28,-45,-34,0,10,CON,CON2); wins(s,-43,-29,-45,4,3); winx(s,-28,-44,-35,4,2); truck(s,-19,-37)
def us_e(s):
    """the original grown up: its two white curved roofs over a tall glass-fronted hall, loading docks with trucks, covered belt to the pad"""
    s.box(-46,46,-47,47,-1,.8,SLAB); s.box(-45,45,12,46,0,28,CON); s.box(-45.5,45.5,11.5,46.5,25.6,27.6,BLUE); s.vault(-45,45,12,29,28,7,PALE,ribs=10); s.vault(-45,45,29,46,28,7,PALE,ribs=10); [s.box(x,x+5,26.5,31.5,31,36,CON2) for x in (-34,-4,26)]
    shutters(s,-42,10,12,5,1,10); wins(s,-42,10,12,17,9,4.4,6.5); s.front(14,41,12,2,23,GLASS); [s.box(x-.5,x+.5,11,12,1,24,PALE) for x in (14,20.7,27.5,34.2,41)]; [s.box(13.5,41.5,11,12,z,z+1,PALE) for z in (8,15.5,23)]; winx(s,45,14,44,16,6,3,6); winx(s,45,14,44,5,6,3,6)
    [truck(s,x,0,c) for x,c in ((-37,GREEN),(-26,GREEN),(-5,GREEN))]; pad(s,20,-22,21); chinook(s,20,-22,1.6); s.box(24,31,0,12,10,16,PALE,BLUE); [s.box(x-.7,x+.7,1,2.4,0,10,DARK) for x in (25,30)]
    slope(s,-45,-20,-46,-24,0,18,2); wins(s,-42,-22,-45,9,4,4,5); winx(s,-21,-43,-27,9,3,4,5); tower(s,-37,-32,18,12,5); cont(s,-45,-20,1,BLUE,'x',20); cont(s,-45,-20,9,RUST,'x',20); crates(s,-16,-44,2); crates(s,-16,-30,2,GREEN)
def us_f(s):
    """a great arched hangar that swallows the helicopter, two-storey wings on both sides, supplies stacked inside"""
    s.box(-46,46,-47,47,-1,.8,SLAB); n=16; X0,X1,Y0,Y1=-12,44,4,46; m,w=(X0+X1)/2,(X1-X0)/2; f=lambda r,t:(m-(w-r)*math.cos(t),12+(26-r)*math.sin(t)); Q=[PI*i/n for i in range(n+1)]
    for r,c in ((0,PALE),(3,(112,112,108))): [s.face([(f(r,a)[0],Y0,f(r,a)[1]),(f(r,a)[0],Y1,f(r,a)[1]),(f(r,b)[0],Y1,f(r,b)[1]),(f(r,b)[0],Y0,f(r,b)[1])],c,True) for a,b in zip(Q,Q[1:])]
    [s.face([(f(0,a)[0],Y0,f(0,a)[1]),(f(3,a)[0],Y0,f(3,a)[1]),(f(3,b)[0],Y0,f(3,b)[1]),(f(0,b)[0],Y0,f(0,b)[1])],BLUE,True) for a,b in zip(Q,Q[1:])]; [[s.face([(f(-.7,a)[0],y,f(-.7,a)[1]),(f(-.7,a)[0],y+1.6,f(-.7,a)[1]),(f(-.7,b)[0],y+1.6,f(-.7,b)[1]),(f(-.7,b)[0],y,f(-.7,b)[1])],(150,150,146),True) for a,b in zip(Q,Q[1:])] for y in (4,14,24,34,44)]; s.box(X0,X0+3,Y0,Y1,0,12,CON); s.box(X1-3,X1,Y0,Y1,0,12,CON); s.box(X0,X1,Y1-1,Y1,0,12,CON); s.face([(f(0,a)[0],Y1-.5,f(0,a)[1]) for a in Q],CON,True)
    crates(s,-4,26,4,CRATE,6); crates(s,20,26,3,GREEN,6); cont(s,18,12,1,RUST,'x',20); s.box(-5,1,8,18,1,5,YEL); s.box(-5,1,15,18,5,10,DARK); winx(s,X1,6,44,4,7,3,5)
    slope(s,-45,-13,8,46,0,18,2); slope(s,-42,-16,12,43,18,32,2); wins(s,-42,-15,8.6,6,5,4,6); wins(s,-40,-18,13,22,4,4,5); tower(s,-31,31,32,10,6); s.dome(-20,20,4,32,PALE); pad(s,16,-22,22); chinook(s,16,-22,1.6)
    [cont(s,-44,-6-i*10,1+8*j,c,'x',20) for i,j,c in ((0,0,BLUE),(0,1,GREY),(1,0,GREEN))]; s.cyl(-36,-36,8,0,20,PALE,CON2); s.cyl(-36,-36,8.3,18,20,BLUE,CON2); truck(s,-17,-33)
def ingots(s,x,y,z=1,n=3,w=8,d=6): s.box(x-.5,x+w+.5,y-.5,y+d+.5,z,z+.9,CRATE); [s.box(x+i*w/4+.15+.25*k,x+(i+1)*w/4-.15-.0*k,y+j*d/2+.15,y+(j+1)*d/2-.15,z+.9+1.5*k,z+2.3+1.5*k,GOLD,(246,204,92),.25) for k in range(n) for i in range(4) for j in range(2)]
def rampart(s,x0,x1,y0,y1,h=9): s.box(x0,x1,y0,y1,0,h,CON,CON2,.6); s.box(x0+.2,x1-.2,y0+.2,y1-.2,h-2.4,h-1,BLUE); a=x1-x0>y1-y0; L=(x1-x0) if a else (y1-y0); n=max(1,round(L/8)); [s.box(*((x0+L*(i+.2)/n,x0+L*(i+.8)/n,y0+.8,y1-.8) if a else (x0+.8,x1-.8,y0+L*(i+.2)/n,y0+L*(i+.8)/n)),h,h+2,CON) for i in range(n)]
def post(s,x,y,w=5,h=17): s.box(x-w,x+w,y-w,y+w,0,h,CON,CON2,1.2); s.box(x-w+1.2,x+w-1.2,y-w+1.2,y+w-1.2,h,h+5,GLASS); s.box(x-w+.2,x+w-.2,y-w+.2,y+w-.2,h+5,h+6.6,PALE,CON2); s.line((x,y,h+6),(x,y,h+13),w=3)
def gate(s,x0,x1,y): [(s.box(x-2.2,x+2.2,y-3,y+3,0,13,CON,CON2,.6),s.box(x-2.4,x+2.4,y-3.2,y+3.2,10,11.5,YEL)) for x in (x0,x1)]
def wheel_(s,x,y,z,r):
    """round vault door"""
    n=32; f=lambda q,i,d:(x+q*math.cos(2*PI*i/n),y-d,z+q*math.sin(2*PI*i/n))
    for q,d,c in ((r+2,1.2,DARK),(r,3,(190,190,186)),(r*.72,3.8,(160,160,156)),(r*.34,5,GOLD)): [(s.face([(x,y-d,z),f(q,i,d),f(q,i+1,d)],c),s.face([f(q,i,d),f(q,i,-1),f(q,i+1,-1),f(q,i+1,d)],c,True)) for i in range(n)]
    for i in range(12): a=2*PI*i/12; q=r*.86; s.box(x+q*math.cos(a)-.7,x+q*math.cos(a)+.7,y-4,y-3,z+q*math.sin(a)-.7,z+q*math.sin(a)+.7,DARK)
    for i in range(4): a=PI/4+PI/2*i; s.face([(x+.5*math.cos(a+PI/2)*k+e*math.cos(a),y-5.2,z+.5*math.sin(a+PI/2)*k+e*math.sin(a)) for k,e in ((-1,0),(-1,r*.66),(1,r*.66),(1,0))],DARK,True)
UP=((1,0,0),(0,0,1)); ROOF=((.7071,.7071,0),(-.7071,.7071,0))
def us_g(s):
    """walls on three sides, open in front: a treasury like a fort, with the round vault door looking at the yard"""
    s.box(-47,47,-47,47,-1,.8,SLAB); slope(s,-46,46,20,46,0,20,3); slope(s,-20,24,13,46,0,33,4); wheel_(s,2,14.5,14,10.5); [s.box(x,x+4,10,16,0,27,CON,CON2,1.2) for x in (-17,17)]; s.box(-18,22,11,16,26,29,CON2); s.disc(2,31,9.5,33.1,GOLD); s.disc(2,31,8.2,33.2,(60,62,66)); s.label('$',(2,31,33.4),*ROOF,13,GOLD); wins(s,-43,-22,21,9,3,4,6); wins(s,26,43,21,9,3,4,6)
    slope(s,-46,-26,-34,20,0,16,2); shx=(-26.3,); [s.box(-27.4,-25.4,y-1,y+10,0,11,CON2) for y in (-30,-16,-2)]; [(s.side(-25.4,y,y+9,.8,9.6,(146,148,148)),[s.side(-25.2,y,y+9,z,z+.5,(106,108,108)) for z in (3,5,7)]) for y in (-30,-16,-2)]; s.label('SUPPLY',(-36,-7,16.2),(0,1,0),(-1,0,0),7.5,(236,236,230))
    post(s,-40,-41,5.5,18); rampart(s,41,46,-40,20); post(s,41.5,-41.5,4.6,14); rampart(s,-34,-15,-46,-42); rampart(s,31,37,-46,-42); gate(s,-13,29,-44); pad(s,11,-18,19); chinook(s,11,-18,1.6); [ingots(s,x,y) for x,y in ((-21,2),(-21,-7),(27,8),(-10,4))]; truck(s,-18,-26); s.box(33,40,-34,-10,0,2,CON2); [ingots(s,32.5,y,1,4,6,6) for y in (-32,-23,-14,-5)]
def us_h(s):
    """supply terminal: the yard lies between three buildings under a travelling crane; each kind of supply has its own bay"""
    s.box(-47,47,-47,47,-1,.8,SLAB); s.box(-46,46,24,46,0,22,CON); s.box(-46.4,46.4,23.6,46.4,20,22,BLUE); s.vault(-46,46,24,46,22,9,PALE,ribs=11); shutters(s,-20,40,24,4,1,13); wins(s,-20,40,24,17,10,3.4,2.6)
    for i,c in enumerate((GOLD,CRATE,RUST,GREEN)):
        y=-38+i*15; s.box(-46,-22,y-1.4,y,0,12,CON,CON2)
        if i==0: [ingots(s,a,y+b,1,4,8,5) for a in (-43,-32) for b in (1.5,8)]
        if i==1: crates(s,-43,y+1.5,3,CRATE,5.6)
        if i==2: [s.cyl(-42+a*5,y+3+b*5,2.3,.8,8.4,(RUST,BLUE)[(a+b)%2]) for a in range(4) for b in range(2)]
        if i==3: cont(s,-44,y+2,1,GREEN,'x',20); cont(s,-44,y+2,9,BLUE,'x',20)
    s.box(-46,-43.5,-40,24,0,14,CON,CON2); s.box(-46,-22,20.6,22,0,12,CON,CON2); [s.box(x-1.5,x+1.5,y-1.5,y+1.5,0,28,YEL) for x in (-20,44) for y in (-38,20)]; [s.box(x-1.7,x+1.7,-40,22,28,31,YEL) for x in (-20,44)]; s.box(-22,46,1,4,31,34.5,YEL); s.box(-22,46,9,12,31,34.5,YEL); s.box(-6,4,1,12,34.5,39,DARK); [s.line((a,b,31),(a,b,23),w=3) for a in (-5,3) for b in (4,9)]; cont(s,-11,2.5,15,RED,'x',20)
    rampart(s,42,46,-36,18,7); rampart(s,-44,-18,-46,-42,7); gate(s,-16,34,-44); post(s,41,-41.5,4.6,15); pad(s,13,-20,18); chinook(s,13,-20,1.6); s.box(30,45,26,45,22,38,CON,CON2,1); s.box(30.2,44.8,26.2,44.8,31,36,GLASS); s.box(29,46,25,46,38,39.6,PALE,CON2); s.label('SUPPLY',(37.5,35.5,39.8),(.7071,.7071,0),(-.7071,.7071,0),3.6,BLUE)
def us_i(s):
    """underground treasury: a ring of thick buildings, in the middle the steel hatch is open and a lift brings the gold up"""
    s.box(-47,47,-47,47,-1,.8,SLAB); slope(s,-46,46,24,46,0,18,3); slope(s,-46,-24,-42,24,0,18,3); slope(s,-46,-18,18,46,18,34,3); tower(s,-32,32,34,8,7); wins(s,-42,-21,19.2,24,4,4,5); wins(s,-16,40,25.2,8,9,3.6,5); winx(s,-25,-20,20,8,6,3.6,5); s.dome(34,35,6.5,18,PALE); s.label('$',(6,35,18.2),*ROOF,13,GOLD); s.label('SUPPLY',(-35,-12,18.2),(0,1,0),(-1,0,0),8,(236,236,230))
    x0,x1,y0,y1=-18,14,-4,20; s.box(x0-2,x1+2,y0-2,y0,0,3,YEL); s.box(x0-2,x1+2,y1,y1+2,0,3,YEL); s.box(x0-2,x0,y0,y1,0,3,YEL); s.box(x1,x1+2,y0,y1,0,3,YEL); s.on(x0,x1,y0,y1,1.0,(38,38,40)); s.solid([(x0-1,y1+.5,3),(x1+1,y1+.5,3),(x1+1,y1+2.5,3),(x0-1,y1+2.5,3)],[(x0-1,y1-2,21),(x1+1,y1-2,21),(x1+1,y1,21),(x0-1,y1,21)],(136,138,138)); [s.face([(x0+a,y1+.3-.0,4.5),(x0+a+3.4,y1+.3,4.5),(x0+a+3.4,y1-1.9,19.5),(x0+a,y1-1.9,19.5)],YEL,True,True) for a in (3,13,23)]
    s.box(x0+3,x1-3,y0+2.5,y1-5,1,4.5,DARK); [ingots(s,x0+5+i*8,y0+4+j*6.4,4.5,4 if j else 3,6.4,5) for i in range(3) for j in range(2)]; rampart(s,41.5,46,-38,24); rampart(s,-24,-14,-46,-42); rampart(s,34,38,-46,-42); gate(s,-12,32,-44); post(s,41,-41.5,4.6,15); pad(s,19,-25,15.5); chinook(s,19,-25,1.6); truck(s,-15,-22); [s.box(20,26,y,y+10,0,7,CON,CON2,.6) for y in (4,)]; crates(s,28,2,2); crates(s,28,14,2,GREEN); cont(s,-20,-38,1,BLUE,'x',14)
SIDES=dict(us3=('absupplyct',(us_g,'G  Walled treasury fort'),(us_h,'H  Supply terminal + crane'),(us_i,'I  Underground gold vault'),3.9),us2=('absupplyct',(us_d,'D  Fortified supply base'),(us_e,'E  Great depot, glass + docks'),(us_f,'F  Cargo hangar'),3.9),us=('absupplyct',(us_a,'A  Air cargo hub'),(us_b,'B  Container port + crane'),(us_c,'C  Army treasury vault'),3.9),china=('nbsupcent',(ch_a,'A  Freight rail station'),(ch_b,'B  Silos + loading tower'),(ch_c,'C  State treasury'),3.45),gla=('ubsupply',(gl_a,'A  Market (souk)'),(gl_b,'B  Smugglers\' walled depot'),(gl_c,'C  Caravan courtyard'),4.9))
if __name__=='__main__':
    k=sys.argv[1]; file,*I,q=SIDES[k]; W,HH=820,610; F=ImageFont.truetype('arialbd.ttf',27); S=Image.new('RGB',(2*W+8,2*HH+8),(24,24,24))
    p,_=origview.view(file,W=W,HH=HH,scale=q); z=Image.new('RGB',(W,HH),(184,166,138)); z.paste(p,(0,0),p); L=[(z,'Original')]
    for f,t in I: s=Sketch(); f(s); L.append((s.picture(W,HH,q*.98,(0,0,14),(184,166,138)),t))
    for i,(p,t) in enumerate(L): d=ImageDraw.Draw(p); d.rectangle((0,0,d.textlength(t,F)+28,44),fill=(24,24,24)); d.text((14,7),t,(240,236,225),F); S.paste(p,((W+8)*(i%2),(HH+8)*(i//2)))
    S.save(f'{origview.H}/../../docs/look-proposals/25-supply-{k}-ideas.jpg',quality=90)
