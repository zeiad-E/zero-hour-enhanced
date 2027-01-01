"""exportbar.py [size]: puts the baked barracks (bargame.py) into the game's files -> ../perf/work/bar/out/ (12 models, 8 pictures).
Skeletons and animations stay the game's own; the lamp light picture zhb_glow.dds is the command center's"""
import io, struct, exportb as E; from exportb import *
E.O=O=H+'/../perf/work/bar/out/'; E.NAME='zhb_bar'; E.PLAIN.update(wood=(.235,.150,.075),white=(.24,.235,.215),lampface=(.34,.32,.26))
def g(v,off=True): v=np.asarray(v,'f8'); return np.stack([-v[...,1],v[...,0],v[...,2]-(.6 if off else 0)],-1)   # design -> game; the floor lies .4 above the ground, so that soldiers do not stand in it
E.g=g; SPOT=[(-33,22,26),(24,-40,16),(-40,40,26),(6,50,16),(30,-12,13),(-46,-59,16),(46,59,24),(-30,-20,2)]
def cutout(a,path):
    """the see-through picture: DXT5 with all smaller sizes; each keeps as much of the nets and bars as the big one shows"""
    a=a.astype('f4'); m=(a[...,3]>.02)[...,None]*a[...,3:]; c=np.clip(a[...,:3],0,None); L=[(c*m,m)]
    while min(L[-1][1].shape[:2])>1: L.append(tuple(x.reshape(x.shape[0]//2,2,x.shape[1]//2,2,-1).mean((1,3)) for x in L[-1]))
    f=L[-1][0]/np.maximum(L[-1][1],1e-6)
    for q,w in L[-2::-1]: f=f.repeat(2,0).repeat(2,1); f=np.where(w>.15,q/np.maximum(w,1e-6),f)
    f=f*GAIN/(1+.35*f*GAIN); f=np.clip(f,0,1)**(1/2.2); al=a[...,3]; share=(al>.5).mean(); D=[]; h,w=al.shape
    while True:
        k=np.quantile(al,1-share) if 0<share<1 else .5; x=np.clip(al*.5/max(k,.05),0,1); im=Image.fromarray((np.dstack([f,x])*255+.5).astype('u1'),'RGBA'); b=io.BytesIO(); W_,H_=im.size
        if min(W_,H_)<4: break
        im.save(b,'DDS',pixel_format='DXT5'); D.append(b.getvalue()[128:]); f=f.reshape(H_//2,2,W_//2,2,3).mean((1,3)); al=al.reshape(H_//2,2,W_//2,2).mean((1,3))
    n=len(D); hd=bytearray(128); hd[:4]=b'DDS '; struct.pack_into('<7I',hd,4,124,0xA1007,h,w,len(D[0]),0,n); struct.pack_into('<II4s',hd,76,32,4,b'DXT5'); struct.pack_into('<I',hd,108,0x401008); open(path,'wb').write(bytes(hd)+b''.join(D))
if __name__=='__main__':
    os.makedirs(O,exist_ok=True); A={}
    for st in STATE: D=dict(np.load(f'{H}/../perf/work/bar/gb_{st}.npz')); sp=picture(D,st,0); picture(D,st,1); A[st]=(D,sp)
    [cutout(A['ok'][0][f'cut{k}'],f'{O}zhb_bar_cut{"_s" if k else ""}.dds') for k in (0,1)]
    for i,s in enumerate(SUF):
        f='abbarracks'+s; m=M.Model(f); st=STATE[i%3]; snow=i>=6; night=i%6>=3; D,sp=A[st]; x_='_s' if snow else ''; tex=f'zhb_bar_{st}{x_}.tga'; own=OWN//4 if night else OWN*2//3 if snow else OWN
        v,nn,uv=part(D,[k[:-2] for k in D if k.endswith('_v')],sp); L=[mesh(CUT,'BUILDING',v,nn,uv,tex,own=own)]
        v=g(D['shadow']); L.append(mesh(SOLID,'SHADOW',v,flat(v),np.full((len(v),3,2),sp['pole']),tex,0x8000))
        Q,U=quads(g(D['team']),np.tile([[(.57,.53),(.93,.53),(.93,.68),(.57,.68)]],(len(D['team']),1,1))); L.append(mesh(SOLID,'HOUSECOLOR01',Q,flat(Q),U,'Housecolor2.tga',own=own))
        T_={k:u for k,u in zip(D['tilek'],D['tileu'])}; U=np.array([[(a,c),(b,c),(b,d),(a,d)] if j%2==0 or k in('badgeb','manb','bullb') else [(b,c),(a,c),(a,d),(b,d)] for j,k in enumerate(D['cutk']) for a,c,b,d in [T_[k]]]); Q,U=quads(g(D['cutq']),U); L.append(mesh(CUT,'NETS',Q,flat(Q),U,f'zhb_bar_cut{x_}.tga',own=own))
        if night and len(D['glow']): Q,U=glow(D); L.append(mesh(ADD,'GLOW',Q,flat(Q),U,'zhb_glow.tga'))
        B=[b[0] for b in m.bones]; old=m.bones[B.index('HOUSECOLOR04')][2][:3,3]; top=next(x for x in m.mesh if x.name=='HOUSECOLOR04'); w=top.v@top.world[:3,:3].T+top.world[:3,3]; edge=np.array([w[:,0].min(),w[w[:,0].argmin(),1],w[:,2].max()]); d=g(np.array([10,32,36.]))-edge-(0,0,.5); mv={}
        for k in ('04','05','06'): x=next(x for x in m.mesh if x.name=='HOUSECOLOR'+k); L.append(['HOUSECOLOR'+k,x.bone,x.raw,x.attr]); b=m.bones[x.bone]; mv.update({b[0]:b[2][:3,3]+d} if b[1]<=0 else {})
        F=[b for b in B if b.startswith(('SMOKE','FIRE'))]; mv.update({b:g(np.array(SPOT[k%len(SPOT)],float)) for k,b in enumerate(F)}); R=save(m,f,L,mv)
        print(f'{f:16} triangles {sum(len(x.t) for x in m.mesh):4} -> {sum(len(x.t) for x in R.mesh):4}  pictures drawn {sum(max(1,len(x.tex)) for x in m.mesh):2} -> {len(R.mesh):2}  shadow open {shade.leaks(R.mesh[1]) if i<3 else "-"}  flag at {R.mesh[-3].world[:3,3].round(0) if 0 else [b[2][:3,3].round(0).tolist() for b in R.bones if b[0].startswith("HOUSE")]}',flush=True)
    print(sum(os.path.getsize(O+q) for q in os.listdir(O))//1024,'KB')
