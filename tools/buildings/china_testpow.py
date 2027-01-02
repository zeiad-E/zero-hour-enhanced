"""china_testpow.py: chpowfiles(F) puts the new Chinese power plant into a set of game files: 24 models and 6 pictures. The data of the game stays as it is: same ground, same height, same names.
Chains like the others: F.update(china_testpow.chpowfiles(F)). Run alone it checks the result; no test in the game here"""
import sys, os, re; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../vehicles']; import w3d, model as M
W=H+'/../perf/work/'; OP=W+'chpowg/out/'; PO=(('factionbuilding','ChinaPowerPlant'),('nukegeneral','Nuke_ChinaPowerPlant'),('infantrygeneral','Infa_ChinaPowerPlant'),('tankgeneral','Tank_ChinaPowerPlant'))
def chpowfiles(F=None):
    R={('Art\\W3D\\' if n.endswith('.w3d') else 'Art\\Textures\\')+n:open(OP+n,'rb').read() for n in os.listdir(OP)}
    if 'art\\textures\\zhb_glow.dds' not in {k.lower() for k in F or {}}: R['Art\\Textures\\zhb_glow.dds']=open(W+'hq/out/zhb_glow.dds','rb').read()
    return R
def check(R,F=None):
    """every model whole, its pictures there; every model and bone that the data of the four objects names is there or was not there in the game either; the ground is the original's"""
    import numpy as np; L={k.lower():v for k,v in {**(F or {}),**R}.items()}; bad=0; box=lambda m:np.array([f(np.concatenate([x.v@x.world[:3,:3].T+x.world[:3,3] for x in m.mesh if x.name!='GLOW']),0) for f in (np.min,np.max)])
    for k,v in R.items():
        if not k.lower().endswith('.w3d'): continue
        q=k.split('\\')[-1][:-4]; m,o=M.Model(q,v),M.Model(q); miss=[t for x in m.mesh for t in x.tex if t.lower().startswith('zhb') and 'art\\textures\\'+t.lower().replace('.tga','.dds') not in L]; d=box(m)-box(M.Model('nbpwrplant'))
        if miss or any(x.bone>=len(m.bones) or not np.isfinite(x.v).all() for x in m.mesh) or [b[0] for b in m.bones]!=[b[0] for b in o.bones] or d[0,:2].min()<-.3 or d[1,:2].max()>.3: bad+=1; print('BAD',k,miss,d.round(1).tolist())
    get=lambda k:(L[k] if k in L else w3d.data(k)).decode('latin1'); have={a.lower() for a in w3d.index()}
    for f,o in PO:
        s=get(f'data\\ini\\object\\{f}.ini'); b=s[re.search(rf'(?m)^Object\s+{o}\b',s).start():]; b=b[:re.search(r'(?m)^End\b',b).end()]; u={q.lower() for q in re.findall(r'(?mi)^\s*Model\s*=\s*(NBPwr\w*)',b)}; new=[q for q in u if f'art\\w3d\\{q}.w3d' in {k.lower() for k in R}]; no=[q for q in u if f'art\\w3d\\{q}.w3d' not in L and f'art\\w3d\\{q}.w3d' not in have]; bad+=bool(no) or len(new)!=12
        print(o,'models',len(u),'new',len(new),'missing',no,[' '.join(x.split(';')[0].split()) for x in b.split('\n') if re.search(r'^\s*Geometry(Ma|Mi|H)',x)])
    print('files',len(R),'KB',sum(map(len,R.values()))//1024,'wrong',bad); return bad
if __name__=='__main__':
    import testwf, china_testb, china_testwf, china_testbar, china_testair; F=testwf.wffiles(); [F.update(f(F)) for f in (china_testb.chfiles,china_testwf.chwffiles,china_testbar.chbarfiles,china_testair.chairfiles)]; R=chpowfiles(F); both={k.lower() for k in F}&{k.lower() for k in R}; check(R,F); print('same names as the other buildings:',sorted(both) or 'none')
