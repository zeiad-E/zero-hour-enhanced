"""wfshadow.py: war factory: sinks the shadow body below the drawn roofs (it lay a little above them and showed as plain grey) -> ../perf/work/wfg/gb_<state>_shadow.npy"""
import os, numpy as np
W=os.path.dirname(os.path.abspath(__file__))+'/../perf/work/wfg/'
for st in ('ok','hurt','dead'):
    s=np.load(f'{W}gb_{st}.npz')['shadow']; v=s.reshape(-1,3).astype(float); x,y,z=v.copy().T; n=[]
    def put(name,m,ax,val): n.append(f'{name} {m.sum()}'); v[m,ax]=val
    near=lambda a,b:abs(a-b)<.15
    put('gate',near(z,35.8)&(x<-40),2,34.7); put('annex',near(z,23)&(x<-40)&(y>22),2,22.0); put('plant',near(z,14)&(x>40)&(x<66)&(y>18),2,13.0)
    m=(z>46)&(z<66)&(x>-44.2)&(x<26.2)&(y>-2.8)&(y<20.8)&(near(x,-42)|near(x,24)); put('shop roof',m&(y<9),1,np.maximum(y[m&(y<9)],-1.2)); put('shop roof',m&(y>9),1,np.minimum(y[m&(y>9)],19.2)); put('shop top',m&near(z,65.5),2,64.9)
    m=(x>78)&(x<86)&(y>46)&(y<54)&(z>.5); c=np.array((82,50)); r=np.hypot(*(v[m,:2]-c).T)[:,None]; n.append(f'mast {m.sum()}'); v[m,:2]=c+(v[m,:2]-c)/np.maximum(r,1e-6)*np.minimum(r,.85)
    np.save(f'{W}gb_{st}_shadow.npy',v.reshape(s.shape).astype(s.dtype)); print(st,n)
