"""gla_exportb.py [size]: puts the baked GLA command center (gla_gameb.py) into the game's files -> ../perf/work/gla/out/
Skeletons and animations stay the game's own; the meshes are new, only the waving flag, the fire and the sign of the three generals are the old ones. 96 files:
four command centers (normal, Toxin, Demolition, Stealth), each plain and with the Fortified Structure upgrade, in 12 states"""
import sys, os, struct, numpy as np; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../vehicles']; import w3d, model as M, shade, exportb as X, exportbar as XB; from model import put; from remake import dds; from PIL import Image
W=H+'/../perf/work/gla/'; X.O=O=W+'out/'; X.NAME='zhb_ghq'; X.S=1; X.PLAIN={'pole':(.10,.10,.095),'white':(.42,.41,.38),'lampface':(.13,.062,.032),'wood':(.185,.108,.054)}; X.GAIN=float(os.environ.get('GAIN','1.95'))
def g(v,o=True): v=np.asarray(v,'f8'); return np.stack([-(v[...,1]+(4 if o else 0)),v[...,0],v[...,2]-(.6 if o else 0)],-1)          # design -> game; the floor lies .4 above the ground, so that units do not stand in it
X.g=g; FLAG=np.array([-63.2,-61.2,57.0]); FIRE=np.array([29,-39,1.25]); SMOKE=[(-47,-30,11),(-30,7,40),(20,-14,26),(-21,30,92),(36,11,30),(54,-52,25),(-54,-52,34),(54,45,49),(-40,54,40)]
def moved(x,to):
    """an old mesh put somewhere else, its middle at `to`, not hanging on a bone any more"""
    w=x.v@x.world[:3,:3].T+x.world[:3,3]; w+=to-(w.min(0)+w.max(0))/2; lo,hi=w.min(0),w.max(0); h=bytearray(x.d[0x1f]); struct.pack_into('<10f',h,76,*lo,*hi,*((lo+hi)/2),float(np.linalg.norm(hi-lo)/2)); R=x.world[:3,:3].T.astype('f4'); t=np.frombuffer(x.d[0x20],[('i','<u4',3),('s','<u4'),('n','<f4',3),('d','<f4')]).copy(); t['n']=t['n']@R; t['d']=(t['n']*w[t['i'][:,0]]).sum(1)
    n={0x1f:bytes(h),2:w.astype('<f4').tobytes(),3:(x.n@x.world[:3,:3].T).astype('<f4').tobytes(),0x20:t.tobytes()}; return [x.name,0,b''.join(put(i,n.get(i,y),s) for i,s,y in x.parts if i!=0x90),x.attr]
if __name__=='__main__':
    os.makedirs(O,exist_ok=True); [os.remove(O+f) for f in os.listdir(O)]; A={}
    y,x=np.mgrid[:128,:128]/63.5-1; r=np.hypot(x,y); im=np.zeros((256,256,3)); im[:128,:128]=(np.clip(1-r,0,1)**1.3)[...,None]*(150,112,58); im[128:,:128]=(np.clip(1-r*1.05,0,1)**.8)[...,None]*(255,60,40); im[128:,128:]=(190,138,66); im[128:,128:]*=(.72+.28*np.cos(x*12)**2)[...,None]; dds(Image.fromarray(np.clip(im,0,255).astype('u1')),O+'zhb_gglow.dds')
    for st in X.STATE: D=dict(np.load(f'{W}gb_{st}.npz')); D['shadow']=np.load(f'{W}gb_{st}_shadow.npy'); sp=X.picture(D,st,0); X.picture(D,st,1); A[st]=(D,sp)
    [XB.cutout(A['ok'][0][f'cut{k}'],f'{O}zhb_ghq_cut{"_s" if k else ""}.dds') for k in (0,1)]
    for pre,fort in (('',0),('eg',1),('c',0),('ce',1),('d',0),('de',1),('s',0),('se',1)):
        for i,s in enumerate(X.SUF):
            f='ubcmdhq'+pre+s; m=M.Model(f); st=X.STATE[i%3]; snow=i>=6; night=i%6>=3; D,sp=A[st]; tex=f'zhb_ghq_{st}{"_s" if snow else ""}.tga'; own=X.OWN//4 if night else X.OWN*2//3 if snow else X.OWN
            v,nn,uv=X.part(D,[k[:-2] for k in D if k.endswith('_v') and (fort or k!='fort_v')],sp); L=[X.mesh(X.CUT,'BUILDING',v,nn,uv,tex,own=own)]
            v=g(D['shadow']); L.append(X.mesh(X.SOLID,'SHADOW',v,X.flat(v),np.full((len(v),3,2),sp['pole']),tex,0x8000))
            Q,U=X.quads(g(D['team']),np.tile([[(.57,.53),(.93,.53),(.93,.68),(.57,.68)]],(len(D['team']),1,1))); L.append(X.mesh(X.SOLID,'HOUSECOLOR01',Q,X.flat(Q),U,'Housecolor2.tga',own=own))
            J=[j for j,k in enumerate(D['cutk']) if fort or '#' not in str(k)]; T_=dict(zip(map(str,D['tilek']),D['tileu'])); Q,U=X.quads(g(D['cutq'][J]),np.array([[(a,c),(b,c),(b,d),(a,d)] if '<' not in k else [(b,c),(a,c),(a,d),(b,d)] for k in map(str,D['cutk'][J]) for a,c,b,d in [T_[k.strip('<#')]]])); L.append(X.mesh(X.CUT,'TEETH',Q,X.flat(Q),U,f'zhb_ghq_cut{"_s" if snow else ""}.tga',own=own))
            if night and len(D['glow']): Q,U=X.glow(D); L.append(X.mesh(X.ADD,'GLOW',Q,X.flat(Q),U,'zhb_gglow.tga'))
            old=m.bones[[b[0] for b in m.bones].index('HOUSECOLOR15')][2][:3,3]; x=next(x for x in m.mesh if x.name=='HOUSECOLOR15'); w=x.v@x.world[:3,:3].T+x.world[:3,3]; mv={'HOUSECOLOR15':old+g(FLAG)-(w[:,0].min(),w[w[:,0].argmin(),1],w[:,2].max())}
            for k in ('15','13','14'): x=next(x for x in m.mesh if x.name=='HOUSECOLOR'+k); L.append(['HOUSECOLOR'+k,x.bone,x.raw,x.attr])
            F=[b[0] for b in m.bones if b[0].startswith(('SMOKE','FIRE'))]; mv.update({b:g(np.array(SMOKE[k%len(SMOKE)],float)) for k,b in enumerate(F)}); mv['FIRE01']=g(FIRE); mv['SMOKE01']=g(np.array(SMOKE[0],float))
            for x in m.mesh:
                if x.name=='RECTANGLE04' and not snow: L.append(moved(x,g(FIRE)))
                if x.name=='PLANE01': L.append(moved(x,np.array([40,0,.55])))                    # the general's sign lies in the yard, behind the gate
            R=X.save(m,f,L,mv)
            if pre in ('','eg') and i<6: print(f'{f:14} triangles {sum(len(x.t) for x in m.mesh):4} -> {sum(len(x.t) for x in R.mesh):4}  pictures drawn {sum(max(1,len(x.tex)) for x in m.mesh):2} -> {len(R.mesh):2}  shadow {len(R.mesh[1].t)}, open {shade.leaks(R.mesh[1]) if i<3 else "-"}  smoke {len(F)}',flush=True)
    print(len(os.listdir(O)),'files',sum(os.path.getsize(O+q) for q in os.listdir(O))//1024,'KB')
