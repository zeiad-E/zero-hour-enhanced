import numpy as np, struct, re, sys, mapfile as m, enlarge as en, dress as ds, relief
from PIL import Image
from scipy import ndimage as nd
if __name__=='__main__':
    names,ch=m.read(m.from_big(r'Maps\Twilight Flame\Twilight Flame.map')); D={n:x for n,_,x in ch}; got={}
    def dress(C,H,cl,b,_,nn,old,K): got.update(H=H.copy(),cl=cl.copy(),b=b,ctx=relief.context(old,K,b,D['WaypointsList'])); return b''
    en.enlarge('Twilight Flame',2,dress); import pickle; pickle.dump(got,open('themes/base.pkl','wb')); out=[]
    for seed in map(int,sys.argv[1:] or ['11','23']):
        N,closed,mt,water,wet,blobs,nh=relief.shape(got['H'],got['cl'],got['b'],*got['ctx'],seed,8,(70+222,70+452),seed==23); b=got['b']; ids,lab=relief.reachable(~closed&~wet,got['ctx'][0]); print(seed,'lakes',[(q[2],q[1]) for q in water if q[2]!='river'],'massifs',len(blobs),'hills',nh,'closed %.2f'%closed[b:-b,b:-b].mean(),'starts',ids,'sizes',np.percentile(N,[1,50,95,100]))
        g=N*.625; gy,gx=np.gradient(nd.gaussian_filter(g,.6)); n=np.dstack([-gx,-gy,np.full(g.shape,10.)]); n/=np.linalg.norm(n,axis=-1,keepdims=True); L=np.array([.80,.35,.48]); L/=np.linalg.norm(L); s=np.clip(n@L,0,1); vis=np.ones(g.shape)
        for k in range(1,30): vis=np.minimum(vis,np.clip(.5+(g+1+k*10*L[2]/np.hypot(L[0],L[1])-nd.shift(g,(-k*L[1]/.873,-k*L[0]/.873),order=1,mode='nearest'))/(1.5+1.2*k),0,1))
        ao=np.clip(1-(nd.uniform_filter(nd.uniform_filter(g,13),13)-g)*.022,.5,1.18); c=(.42*ao+s*vis)[...,None]*np.array([150,135,105.]); c[closed&(mt<.05)]*=[1,.8,.8]
        for x,y in got['ctx'][0]: c[int(y)-5:int(y)+6,int(x)-5:int(x)+6]=(255,255,0)
        c[wet]=(40,90,150); out.append(np.clip(c,0,255).astype('u1')[b-20:-b+20,b-20:-b+20][::-1])
    Image.fromarray(np.hstack(out[:2])).save('../perf/work/relief.png')
