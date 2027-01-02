"""gla_exportsup.py [size]: puts the baked GLA supply stash (gla_supg.py) into the game's files -> ../perf/work/gla/outsup/
24 files: plain and with the Fortified Structure upgrade, each in 12 states; all GLA armies, the fakes as well, use the same ones. Size, exits and the building site stay the game's own"""
import sys, os, numpy as np; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../vehicles']; import gla_exportb as GE; from gla_exportb import *
X.O=O=W+'outsup/'; X.NAME='zhb_gsup'; X.PLAIN={**X.PLAIN,'shade':(.020,.014,.009)}          # the shadow bodies are drawn too: dark as the inside of a lookout
def g(v,o=True): v=np.asarray(v,'f8'); return np.stack([-v[...,1],v[...,0],v[...,2]-(.43 if o else 0)],-1)          # design -> game; the floor lies .4 above the ground
X.g=g; SMOKE=[(12.3,25,23),(0,19,24),(-29,28.6,20),(29,28.6,25),(-27,6,16),(16,-10,10),(26,2,4),(-22,-21,16)]
if __name__=='__main__':
    os.makedirs(O,exist_ok=True); [os.remove(O+f) for f in os.listdir(O)]; A={}; open(O+'zhb_gglow.dds','wb').write(open(W+'out/zhb_gglow.dds','rb').read())
    for st in [s for s in X.STATE if os.path.exists(f'{W}sup_{s}.npz')]: D=dict(np.load(f'{W}sup_{st}.npz')); D['shadow']=np.load(f'{W}sup_{st}_shadow.npy'); sp=X.picture(D,st,0); X.picture(D,st,1); A[st]=(D,sp)
    [XB.cutout(A['ok'][0][f'cut{k}'],f'{O}zhb_gsup_cut{"_s" if k else ""}.dds') for k in (0,1)]
    for pre,fort in (('ubsupply',0),('ubspplyeg',1)):
        for i,s in enumerate(X.SUF):
            f=pre+s; st=X.STATE[i%3]; snow=i>=6; night=i%6>=3
            if st not in A: continue
            m=M.Model(f); D,sp=A[st]; x_='_s' if snow else ''; tex=f'zhb_gsup_{st}{x_}.tga'; own=X.OWN//4 if night else X.OWN*2//3 if snow else X.OWN
            v,nn,uv=X.part(D,[k[:-2] for k in D if k.endswith('_v') and (fort or k!='fort_v')],sp); L=[X.mesh(X.CUT,'BUILDING',v,nn,uv,tex,own=own)]
            v=g(D['shadow']); L.append(X.mesh(X.SOLID,'SHADOW',v,X.flat(v),np.full((len(v),3,2),sp['shade']),tex,0x8000))
            Q,U=X.quads(g(D['team']),np.tile([[(.57,.53),(.93,.53),(.93,.68),(.57,.68)]],(len(D['team']),1,1))); L.append(X.mesh(X.SOLID,'HOUSECOLOR01',Q,X.flat(Q),U,'Housecolor2.tga',own=own))
            J=[j for j,k in enumerate(D['cutk']) if fort or '#' not in str(k)]; T_=dict(zip(map(str,D['tilek']),D['tileu'])); Q,U=X.quads(g(D['cutq'][J]),np.array([[(a,c),(b,c),(b,d),(a,d)] if '<' not in k else [(b,c),(a,c),(a,d),(b,d)] for k in map(str,D['cutk'][J]) for a,c,b,d in [T_[k.strip('<#')]]])); L.append(X.mesh(X.CUT,'CUTS',Q,X.flat(Q),U,f'zhb_gsup_cut{x_}.tga',own=own))
            if night and len(D['glow']): Q,U=X.glow(D); L.append(X.mesh(X.ADD,'GLOW',Q,X.flat(Q),U,'zhb_gglow.tga'))
            F=[b[0] for b in m.bones if b[0].startswith(('SMOKE','FIRE'))]; mv={b:g(np.array(SMOKE[k%len(SMOKE)],float)) for k,b in enumerate(F)}
            if st=='ok': mv['SMOKE01']=g(np.array(SMOKE[0],float))                                                            # steam from the water tank on the roof
            R=X.save(m,f,L,mv)
            if i<6: print(f'{f:14} triangles {sum(len(x.t) for x in m.mesh):4} -> {sum(len(x.t) for x in R.mesh):4}  pictures drawn {sum(max(1,len(x.tex)) for x in m.mesh):2} -> {len(R.mesh):2}  shadow {len(R.mesh[1].t)}, open {shade.leaks(R.mesh[1]) if i<3 else "-"}  smoke {F}',flush=True)
    print(len(os.listdir(O)),'files',sum(os.path.getsize(O+q) for q in os.listdir(O))//1024,'KB')
