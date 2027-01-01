"""finds ground below the water level close to the edge of a water area: water would end there in a straight cut"""
import struct, sys, numpy as np, scipy.ndimage as nd, mapfile as m
from matplotlib.path import Path
for n in ('ZH Green Valley','ZH Dry Hills','ZH Lava Fields','ZH Swamp','ZH War Zone','ZH Snow'):
    L=m.read(open(f'out/{n}/{n}.map','rb').read())[1]; D={a:d for a,_,d in L}; V={a:v for a,v,_ in L}; d=D['HeightMapData']; w,h,b,nb=struct.unpack_from('<4i',d); o=16+8*nb; H=np.frombuffer(d,'u1',w*h,o+4).reshape(h,w)*.625
    d=D['PolygonTriggers']; k=struct.unpack_from('<i',d)[0]; o=4; P=[]
    for _ in range(k):
        l=struct.unpack_from('<H',d,o)[0]; o+=2+l; o+=(2+struct.unpack_from('<H',d,o)[0] if V['PolygonTriggers']>=4 else 0); o+=4; water,river,_s=struct.unpack_from('<BBi',d,o); o+=6; c=struct.unpack_from('<i',d,o)[0]; o+=4; q=np.array(struct.unpack_from(f'<{3*c}i',d,o)).reshape(-1,3); o+=12*c
        if water: P.append(q)
    Y,X=np.mgrid[:h,:w]; pts=np.c_[(X.ravel()-b)*10,(Y.ravel()-b)*10]; lev=np.full((h,w),-1.)
    for q in P: lev[Path(q[:,:2]).contains_points(pts,radius=.01).reshape(h,w)]=q[0,2]
    a=lev>=0; edge=a&~nd.binary_erosion(a,iterations=2,border_value=1); bad=edge&(H<lev); print(n,'equal',int((a&(H==lev)).sum()),'parts',len(P),'trailing',len(d)-o,'bad',bad.sum(),[((x-b)*10,(y-b)*10,H[y,x],lev[y,x]) for y,x in np.argwhere(bad)[:8]])
    wet=a&(H<lev); lab,c=nd.label(wet); S=nd.sum(wet,lab,range(1,c+1)); print('   small puddles',[(int((xs.mean()-b)*10),int((ys.mean()-b)*10),len(ys),round(float((lev-H)[ys,xs].max()),2)) for i in range(c) if S[i]<40 for ys,xs in [np.nonzero(lab==i+1)]][:12])
