"""GLA worker: hard hat and work vest in the player's colour, overalls, gloves, boots, a sledgehammer. One part for every bone that moves it"""
from army import *
CAMO=([(196,142,104)]*3,.5); SIZE=256; SIDE=.1; MAIN='SPINE1'; SEE={}
from worker_bones import BONES
def ring(z,x,rx,ry,n,turn=.5): return [(x+rx*math.cos(a),ry*math.sin(a),z) for a in (2*math.pi*(i+turn)/n for i in range(n))]
def build():
    Q={n:Part() for n in BONES}; k=dict(bevel=.05)
    def limb(p,a,b,ra,rb,mat): p.lathe(a,V(b)-V(a),[(0,ra),((V(b)-V(a)).length,rb)],4,turn=.5,mat=mat,smooth=False,bevel=.12)
    Q['PELVIS'].loft([ring(6.9,-.35,1.15,1.2,6),ring(8.7,-.4,1.15,1.3,6)],mat='canvas',**k)
    s=Q['SPINE']; s.loft([ring(8.5,-.4,1.2,1.35,6),ring(10.3,-.45,1.2,1.4,6)],mat='canvas',**k); s.loft([ring(8.5,-.4,1.3,1.45,6),ring(8.9,-.4,1.3,1.45,6)],mat='dark',lo=False,**k); [s.box((-.4,y,8.55),(1.3,.5,.9),mat='dark',lo=False) for y in (1.35,-1.35)]
    c=Q['SPINE1']; c.tag='team'; c.loft([ring(10.0,-.5,1.3,1.5,6),ring(11.6,-.55,1.35,1.8,6),ring(12.45,-.7,.75,1.1,6)],mat='red',**k); c.loft([ring(10.55,-.52,1.38,1.6,6),ring(10.85,-.52,1.38,1.64,6)],mat='bare',lo=False,bevel=.02); [c.box((-.3,y,11.3),(2.5,.3,1.5),mat='bare',lo=False) for y in (.85,-.85)]; c.tag=''
    h=Q['HEAD']; h.loft([ring(12.3,-.7,.45,.45,6),ring(12.75,-.45,.72,.62,6),ring(13.9,-.5,.85,.72,6)],mat='paint',bevel=0,smooth=True); h.box((.28,0,13.0),(.3,.9,.5),mat='dark',lo=False); [h.box((.3,y,13.5),(.14,.24,.14),mat='dark',lo=False) for y in (.3,-.3)]; h.box((.42,0,13.3),(.22,.18,.3),mat='paint',lo=False)
    h.tag='team'; h.loft([ring(13.75,-.35,1.25,1.05,6),ring(13.95,-.4,1.1,1.0,6),ring(14.75,-.5,.6,.5,6)],mat='red',bevel=0,smooth=True); h.box((-.5,0,14.7),(1.6,.25,.3),mat='red',lo=False); h.tag=''
    for a,e in (('L',1),('R',-1)):
        limb(Q[a+'UA'],(-.5,e*1.3,11.95),(-.35,e*3.5,11.75),.75,.55,'canvas'); limb(Q[a+'FA'],(-.35,e*3.2,11.75),(.2,e*5.2,11.6),.52,.42,'paint'); Q[a+'H'].box((.25,e*5.75,11.4),(.9,1.3,.7),mat='steel',**k)
        limb(Q[a+'T'],(-.35,e*.68,8.0),(-.4,e*.78,3.9),.98,.72,'canvas'); limb(Q[a+'C'],(-.4,e*.78,4.4),(-.75,e*.82,.9),.72,.6,'canvas'); Q[a+'C'].box((.05,e*.78,4.3),(.5,.9,1.0),mat='dark',lo=False)
        Q[a+'F'].side([(-1.45,0),(-1.45,1.7),(-.1,1.7),(.3,.95),(1.6,.75),(1.7,0)],e*.85-.55,e*.85+.55,mat='rubber',**k); Q[a+'F'].side([(-1.5,-.05),(-1.5,.25),(1.75,.25),(1.75,-.05)],e*.85-.6,e*.85+.6,mat='dark',lo=False)
    t=Q['TOOL']; t.lathe((1.5,-5.65,.4),(0,0,1),[(0,.24),(9.2,.2)],4,mat='hazard',smooth=False,bevel=.05); t.box((1.5,-5.65,9.6),(2.9,.9,1.1),mat='steel'); return Q,{}
