"""china_exportb.py [size]: puts the baked Chinese command center (china_gameb.py) into the game's files -> ../perf/work/china/out/
Skeletons and animations stay the game's own; the meshes are new, only the waving flag, the radar tower of the upgrade and the signs of the three generals are
the old ones. Four command centers (normal, Nuke, Infantry, Tank) in 12 states, the radar tower (_A2), the garage door (_A7) and the game's own
building site, crane and scaffold (_A4-_A6, _AB) fitted to the new size"""
import exportbar as R_, exportb as E; from exportb import *
E.O=O=H+'/../perf/work/china/out/'; E.NAME='zhb_chq'; E.S=S=.91; E.PLAIN={'pole':(.10,.10,.095),'white':(.26,.255,.235),'lampface':(.34,.32,.26),'wood':(.10,.06,.035)}
def g(v,off=True): v=np.asarray(v,'f8'); return np.stack([-v[...,1],v[...,0],v[...,2]],-1)*(S if off else 1)      # design -> game
E.g=g; SMOKE=[(-26,-30,30),(6,20,44),(-44,34,48),(54,20,34),(-26,-46,28),(-68,-46,20),(20,-52,26),(62,48,30),(-40,2,33),(-14,40,46)]
def sign(x,to):
    """the general's sign on the ground, in front of the garage"""
    w=x.v@x.world[:3,:3].T+x.world[:3,3]; w+=to-(w.min(0)+w.max(0))/2; lo,hi=w.min(0),w.max(0); h=bytearray(x.d[0x1f]); struct.pack_into('<10f',h,76,*lo,*hi,*((lo+hi)/2),float(np.linalg.norm(hi-lo)/2)); W=x.world[:3,:3].T.astype('f4'); t=np.frombuffer(x.d[0x20],[('i','<u4',3),('s','<u4'),('n','<f4',3),('d','<f4')]).copy(); t['n']=t['n']@W; t['d']=(t['n']*w[t['i'][:,0]]).sum(1)
    n={0x1f:bytes(h),2:w.astype('<f4').tobytes(),3:(x.n@x.world[:3,:3].T).astype('<f4').tobytes(),0x20:t.tobytes()}; return [x.name,0,b''.join(put(i,n.get(i,y),s) for i,s,y in x.parts if i!=0x90),x.attr]
def shoulders(D):
    """the two pieces of wall between the garage's stone pillars and its roof; painted like the beam between them"""
    U=D['garage_uv'][(abs(D['garage_v'][...,1]+10.3)<.05).all(1)][0]; a0,b0=U[0]; a1,b1=U[2]; u=lambda a,z:(a0+(a1-a0)*a/29,b0+(b1-b0)*z/6.4)
    for x0,x1 in ((31.3,39.6),(68.4,76.6)):
        q=np.array([(x0,-7.25,21.9),(x1,-7.25,21.9),(x1,-7.25,25.9),(x0,-7.25,25.9)]); w=np.array([u(.6,1.6),u(4.2,1.6),u(4.2,5.6),u(.6,5.6)]); t=[[0,1,2],[0,2,3]]; D['garage_v']=np.concatenate([D['garage_v'],q[t]]); D['garage_uv']=np.concatenate([D['garage_uv'],w[t]]); D['garage_n']=np.concatenate([D['garage_n'],np.tile([0,-1.,0],(2,3,1))]); D['garage_tag']=np.concatenate([D['garage_tag'],['','']])
    if 'ginner_v' in D: v=D['ginner_v']; v[v[...,0]>74,0]=76.5; v[v[...,1]>43,1]=61.5        # the floor under the hole in the roof reaches the walls
    return D
if __name__=='__main__':
    os.makedirs(O,exist_ok=True); A={}; C=H+'/../perf/work/china/'
    y,x=np.mgrid[:128,:128]/63.5-1; r=np.hypot(x,y); im=np.zeros((256,256,3)); im[:128,:128]=(np.clip(1-r,0,1)**1.3)[...,None]*(150,116,62); im[128:,:128]=(np.clip(1-r*1.05,0,1)**.8)[...,None]*(255,60,40); im[128:,128:]=(196,146,74); im[128:,128:]*=(.72+.28*np.cos(x*14)**2)[...,None]; dds(Image.fromarray(np.clip(im,0,255).astype('u1')),O+'zhb_cglow.dds')
    for st in STATE: D=shoulders(dict(np.load(f'{C}gb_{st}.npz'))); sp=picture(D,st,0); picture(D,st,1); A[st]=(D,sp)
    [R_.cutout(A['ok'][0][f'cut{k}'],f'{O}zhb_chq_cut{"_s" if k else ""}.dds') for k in (0,1)]
    for pre in ('','n','i','t'):
        for i,s in enumerate(SUF):
            f='nbconyard'+pre+s; m=M.Model(f); st=STATE[i%3]; snow=i>=6; night=i%6>=3; D,sp=A[st]; x_='_s' if snow else ''; tex=f'zhb_chq_{st}{x_}.tga'; own=OWN//4 if night else OWN*2//3 if snow else OWN; B=[b[0] for b in m.bones]
            v,nn,uv=part(D,[k[:-2] for k in D if k.endswith('_v') and k!='door_v'],sp); L=[mesh(CUT,'BUILDING',v,nn,uv,tex,own=own)]
            v=g(D['shadow']); L.append(mesh(SOLID,'SHADOW',v,flat(v),np.full((len(v),3,2),sp['pole']),tex,0x8000))
            Q,U=quads(g(D['team']),np.tile([[(.57,.53),(.93,.53),(.93,.68),(.57,.68)]],(len(D['team']),1,1))); L.append(mesh(SOLID,'HOUSECOLOR01',Q,flat(Q),U,'Housecolor2.tga',own=own))
            T_={k:u for k,u in zip(D['tilek'],D['tileu'])}; U=np.array([[(a,c),(b,c),(b,d),(a,d)] for k in D['cutk'] for a,c,b,d in [T_[k]]]); Q,U=quads(g(D['cutq']),U); L.append(mesh(CUT,'RAILS',Q,flat(Q),U,f'zhb_chq_cut{x_}.tga',own=own))
            if night and len(D['glow']): Q,U=glow(D); L.append(mesh(ADD,'GLOW',Q,flat(Q),U,'zhb_cglow.tga'))
            old=m.bones[B.index('HOUSECOLOR04')][2][:3,3]; top=next(x for x in m.mesh if x.name=='HOUSECOLOR04'); w=top.v@top.world[:3,:3].T+top.world[:3,3]; edge=np.array([w[:,0].min(),w[w[:,0].argmin(),1],w[:,2].max()]); mv={'HOUSECOLOR04':old+g(np.array([79.5,-12,46.4]))-edge}
            for k in ('04','05','06'): x=next(x for x in m.mesh if x.name=='HOUSECOLOR'+k); L.append(['HOUSECOLOR'+k,x.bone,x.raw,x.attr])
            F=[b for b in B if b.startswith(('SMOKE','FIRE'))]; mv.update({b:g(np.array(SMOKE[k%len(SMOKE)],float)) for k,b in enumerate(F)}); mv.update({b:g(np.array(p,float)) for b,p in (('EXITSTART',(54,20,.4)),('EXITEND',(54,-82,.4))) if b in B})
            L+=[sign(x,g(np.array([54,-40,1.35]))) for x in m.mesh if x.name.startswith('PLANE03')]; R=save(m,f,L,mv)
            if i<6 and pre in ('','n'): print(f'{f:14} triangles {sum(len(x.t) for x in m.mesh):4} -> {sum(len(x.t) for x in R.mesh):4} (shadow {len(R.mesh[1].t)})  pictures drawn {sum(max(1,len(x.tex)) for x in m.mesh):2} -> {len(R.mesh):2}  shadow open {shade.leaks(R.mesh[1]) if i<3 else "-"}  smoke {len(F)}',flush=True)
    m=M.Model('nbconyard'); d=mv['HOUSECOLOR04']-m.bones[[b[0] for b in m.bones].index('HOUSECOLOR04')][2][:3,3]; m=M.Model('ocflagcha'); save(m,'ocflagcha',[[x.name,x.bone,x.raw,x.attr] for x in m.mesh],{'HOUSECOLOR07':m.bones[1][2][:3,3]+d})      # the officers' club flag hangs on the same pole
    for st,e in zip(STATE,('','d','e')):
        f='nbconyard_a2'+e; m=M.Model(f); b=m.bones[1]; p=g(np.array([25.,41,0])); save(m,f,[[x.name,x.bone,x.raw,x.attr] for x in m.mesh],{b[0]:np.array([p[0],p[1],b[2][2,3]])})
    for st,e in zip(STATE,('','d','d')):
        if st=='dead': continue
        D,sp=A[st]; f='nbconyard_a7'+e; m=M.Model(f); x=m.mesh[0]; v,nn,uv=part(D,['door'],sp); w=x.world.copy(); w[:3,3]=g(np.array([54,-6.0,18.75])); save(m,f,[mesh(CUT,'GARAGE DOOR',v,nn,uv,f'zhb_chq_{st}.tga',0,x.bone,w,OWN)],{'GARAGE DOOR':w[:3,3]})
    import exportwf as F                                        # only now: it sets the names and places of the American war factory in exportb
    F.O=O; K=1.24                                               # building site, crane and scaffold; the scaffold stood 1 outside the old walls, now 2 outside the new ones
    for a in sorted(w3d.index()):
        q=re.fullmatch(r'art\\w3d\\(nbconyard_a[456b][a-z]*)\.w3d',a.lower())
        if q: F.refit(q[1],(K,K,K),lambda n,p:p*K)
    print(len(os.listdir(O)),'files',sum(os.path.getsize(O+q) for q in os.listdir(O))//1024,'KB')
