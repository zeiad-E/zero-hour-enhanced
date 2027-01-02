"""china_testbar.py: chbarfiles(F) puts the new Chinese barracks into a set of game files: models, pictures, the five data objects (size, exit) and the computer's building lists.
Chains like the others: F.update(china_testbar.chbarfiles(F)). Run alone it checks the result; no test in the game here"""
import sys, os, re; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../vehicles']; import w3d, model as M, china_aiplace
W=H+'/../perf/work/'; OB=W+'chbar/out/'; BN=('ChinaBarracks','Nuke_ChinaBarracks','Infa_ChinaBarracks','Tank_ChinaBarracks','Boss_Barracks'); BF=('factionbuilding','nukegeneral','infantrygeneral','tankgeneral','bossgeneral')
SIZE=(('GeometryMajorRadius','47.0'),('GeometryMinorRadius','57.0'),('GeometryHeight','45.0'),('UnitCreatePoint','X:-5.0 Y:-30.0 Z:0.0'),('NaturalRallyPoint','X:47.0 Y:-30.0 Z:0.0'))
def chbarfiles(F=None):
    R={('Art\\W3D\\' if n.endswith('.w3d') else 'Art\\Textures\\')+n:open(OB+n,'rb').read() for n in os.listdir(OB)}; L={k.lower():k for k in F or {}}
    get=lambda k:(F[L[k]] if k in L else w3d.data(k)).decode('latin1')
    if 'art\\textures\\zhb_glow.dds' not in L: R['Art\\Textures\\zhb_glow.dds']=open(W+'hq/out/zhb_glow.dds','rb').read()
    for f,o in zip(BF,BN):
        k=f'data\\ini\\object\\{f}.ini'; s=get(k); a=re.search(rf'(?m)^Object\s+{o}\b',s).start(); e=re.search(r'(?m)^End\b',s[a:]).end()+a; b=s[a:e]
        for w,v in SIZE: b,n=re.subn(rf'(?m)^(\s*{w}\s*=\s*)[^;\r\n]*',lambda m:m[1]+v,b); assert n==1,(f,w,n)
        R[L.get(k,k)]=(s[:a]+b+s[e:]).encode('latin1')
    R[L.get(china_aiplace.AI,china_aiplace.AI)]=china_aiplace.places(get(china_aiplace.AI),lambda *_:None).encode('latin1'); return R
def check(R,F=None):
    """every model whole, its pictures there; every model and animation that the data of the five objects names is there; prints the changed lines"""
    import numpy as np; low={k.lower() for k in {**(F or {}),**R}}; bad=0
    for k,v in R.items():
        if not k.lower().endswith('.w3d'): continue
        m=M.Model(k.split('\\')[-1][:-4],v); miss=[t for x in m.mesh for t in x.tex if t.lower().startswith('zhb') and 'art\\textures\\'+t.lower().replace('.tga','.dds') not in low]
        if miss or any(x.bone>=len(m.bones) or not np.isfinite(x.v).all() for x in m.mesh): bad+=1; print('BAD',k,miss)
    for f,o in zip(BF,BN):
        s=next(v for k,v in R.items() if k.lower()==f'data\\ini\\object\\{f}.ini').decode('latin1'); a=re.search(rf'(?m)^Object\s+{o}\b',s).start(); b=s[a:a+re.search(r'(?m)^End\b',s[a:]).end()]; u={q.lower() for q in re.findall(r'(?mi)^\s*Model\s*=\s*(NBBarracks\w*)',b)}; no=[q for q in u if f'art\\w3d\\{q}.w3d' not in low]; bad+=bool(no)
        print(o,'models',len(u),'missing',no,[' '.join(x.split(';')[0].split()) for x in b.split('\n') if re.search(r'^\s*(Geometry(Ma|Mi|H)|UnitCreate|NaturalR)',x)])
    print('files',len(R),'KB',sum(map(len,R.values()))//1024,'wrong',bad); return bad
if __name__=='__main__':
    import testwf, china_testb, china_testwf; F=testwf.wffiles(); F.update(china_testb.chfiles(F)); F.update(china_testwf.chwffiles(F)) if os.path.exists(W+'chwf/gb_dead.npz') else None; R=chbarfiles(F); F.update(R); check(R,F)
