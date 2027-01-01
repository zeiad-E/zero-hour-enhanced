"""The light armoured 4x4 that Humvee, ambulance and Avenger share: after the JLTV / Oshkosh L-ATV"""
from army import *
WHEEL=(10.4,5.7,2.9)
def front(H,roof=11.4):
    """bonnet, windscreen, cab, belly, bumpers"""
    H.side([(-10.6,4.0),(-10.6,6.4),(12.4,6.4),(12.9,5.0),(11.6,3.4),(6.6,2.7),(-3.4,2.7),(-9.4,3.4)],-4.3,4.3,mat='paint')
    for k in (1,-1):
        H.side([(-3.5,6.2),(-3.0,3.2),(6.2,3.2),(6.9,6.2)],k*4.2,k*6.5); H.box((1.6,k*6.9,3.3),(8.0,.9,.28),mat='dark',lo=False); lamp(H,13.3,k*4.9,6.9,(.5,1.3,1.0),lo=False); H.box((13.35,k*6.15,6.9),(.3,.5,.7),mat='yellow',lo=False); mirror(H,5.0,7.6,9.0,k)
        for i,(a,b) in enumerate(((-3.6,.3),(.5,4.5))): door(H,a,b,5.0,8.4,6.55,k); sidewin(H,a+.3,b-.3 if i==0 else b-.9,8.7,10.5,6.5,5.95,k); H.box(((a+b)/2,k*6.72,6.5),(1.2,.1,.9),mat='dark',lo=False,bevel=.02)
        for x in (10.4,-7.1): H.front([(k*4.2,5.9),(k*4.2,6.5),(k*7.0,6.5),(k*7.2,5.7),(k*7.2,5.0),(k*6.95,5.0),(k*6.9,5.9)],x-3.3,x+3.3,lo=False); H.lathe((x,k*3.2,2.9),(0,k,0),[(0,1.9),(1.2,1.9)],20,mat='dark',lo=False)
        rivets(H,(6.6,k*6.62,7.2),(12.0,k*6.5,6.9),6,(0,k,0))
    grille(H,13.25,-3.9,3.9,6.1,7.6,9); H.box((13.6,0,4.9),(1.0,11.6,1.3)); [H.box((14.2,y,5.0),(.3,.5,.9),mat='dark',lo=False) for y in (-3.4,3.4)]; H.lathe((14.0,-1.1,4.9),(0,1,0),[(0,.45),(2.2,.45)],12,mat='bare',lo=False)
    slats(H,7.6,10.8,-2.6,2.6,8.42,.4); [H.lathe((9,k*4.2,8.3),(0,0,1),[(0,.25),(.25,.25)],8,mat='dark',lo=False) for k in (1,-1)]
    for k in (1,-1): win(H,[(5.85,k*.25,9.2),(5.85,k*5.3,9.2),(4.6,k*4.9,10.9),(4.6,k*.25,10.9)],(1,0,.7))
CAB=[(13.3,5.9,5.9,6.6,5.3,7.6),(12.4,6.6,5.9,7.2,5.8,8.3),(6.1,6.6,5.9,8.2,5.9,8.7)]
def tail(H,x,z0,z1,w):
    """rear wall with a door, lights and a spare wheel"""
    doors(H,x-.05,-w+1.0,w-1.0,z0,z1); [(H.box((x-.1,k*(w-.5),z0+.9),(.25,.6,1.3),mat='red',lo=False),H.box((x-.1,k*(w-.5),z0+2.1),(.25,.6,.6),mat='yellow',lo=False)) for k in (1,-1)]
