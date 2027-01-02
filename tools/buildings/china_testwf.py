"""china_testwf.py: chwffiles(F) puts the new Chinese war factory into a set of game files: models, pictures, the five data objects (size, exit, chimney smoke) and the computer's building lists.
Chains like the others: F.update(china_testwf.chwffiles(F)), after testwf.wffiles(F), whose zhbuildings.ini holds the chimney smoke ZHStackSmoke. Run alone it checks the result; no test in the game here"""
import sys, os, re; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../vehicles']; import w3d, model as M, china_aiplace
W=H+'/../perf/work/'; OW=W+'chwf/out/'; WN=('ChinaWarFactory','Nuke_ChinaWarFactory','Infa_ChinaWarFactory','Tank_ChinaWarFactory','Boss_WarFactory'); WFI=('factionbuilding','nukegeneral','infantrygeneral','tankgeneral','bossgeneral')
SMOKE=(('Smoke01','Sparks05','Sparks06'),('Glow','Basket04','Mesh01')); SIZE=(('GeometryMajorRadius','69.0'),('GeometryMinorRadius','84.0'),('GeometryHeight','60.0'),('UnitCreatePoint','X:-3.0 Y:-27.0 Z:0.0'),('NaturalRallyPoint','X:69.0 Y:-27.0 Z:0.0'))
def chwffiles(F=None):
    R={('Art\\W3D\\' if n.endswith('.w3d') else 'Art\\Textures\\')+n:open(OW+n,'rb').read() for n in os.listdir(OW)}; L={k.lower():k for k in F or {}}
    get=lambda k:(F[L[k]] if k in L else w3d.data(k)).decode('latin1'); glow='art\\textures\\zhb_glow.dds'
    if glow not in L: R['Art\\Textures\\zhb_glow.dds']=open(W+'hq/out/zhb_glow.dds','rb').read()
    for f,o in zip(WFI,WN):
        k=f'data\\ini\\object\\{f}.ini'; s=get(k); a=re.search(rf'(?m)^Object\s+{o}\b',s).start(); e=re.search(r'(?m)^End\b',s[a:]).end()+a; b=s[a:e]
        for w,v in SIZE: b,n=re.subn(rf'(?m)^(\s*{w}\s*=\s*)[^;\r\n]*',lambda m:m[1]+v,b); assert n==1,(f,w,n)
        for m in ('NBWarFact','NBWarFact_N','NBWarFact_S','NBWarFact_NS'): b,n=re.subn(rf'(?mi)^(\s*Model\s*=\s*{m}[ \t]*\r?\n)(?=\s*End)',lambda q:q[1]+''.join(f'      ParticleSysBone = {x} ZHStackSmoke\r\n' for x in SMOKE['N' in m[9:]]),b,count=1); assert n==1,(f,m,n)
        R[L.get(k,k)]=(s[:a]+b+s[e:]).encode('latin1')
    R[L.get(china_aiplace.AI,china_aiplace.AI)]=china_aiplace.places(get(china_aiplace.AI),lambda *_:None).encode('latin1'); return R
def check(R,F=None):
    """every model whole, its pictures there, every smoke bone that the data of a whole state names there; prints the changed lines"""
    import numpy as np; low={k.lower():k for k in {**(F or {}),**R}}; bad=0
    for k,v in R.items():
        if not k.lower().endswith('.w3d'): continue
        f=k.split('\\')[-1][:-4]; m=M.Model(f,v); miss=[t for x in m.mesh for t in x.tex if t.lower().startswith('zhb') and 'art\\textures\\'+t.lower().replace('.tga','.dds') not in low]
        if miss or any(len(x.v)>65535 or not np.isfinite(x.v).all() for x in m.mesh): bad+=1; print('BAD',k,miss)
    for f,o in zip(WFI,WN):
        s=R[low[f'data\\ini\\object\\{f}.ini']].decode('latin1'); a=re.search(rf'(?m)^Object\s+{o}\b',s).start(); b=s[a:a+re.search(r'(?m)^End\b',s[a:]).end()]; n=0
        for st in re.finditer(r'(?ms)^\s*(?:DefaultConditionState|ConditionState)[^\n]*\n(.*?)^\s*End\b',b):
            q=re.search(r'Model\s*=\s*(\S+)',st[1]); B=re.findall(r'ParticleSysBone\s*=\s*(\S+)\s+ZHStackSmoke',st[1])
            if B: N={x[0].lower() for x in M.Model(q[1].lower(),R['Art\\W3D\\'+q[1].lower()+'.w3d']).bones}; n+=len(B); l=[x for x in B if x.lower() not in N]; bad+=bool(l); l and print('BAD',o,q[1],l)
        print(o,'smoke lines',n,[' '.join(x.split(';')[0].split()) for x in b.split('\n') if re.search(r'^\s*(Geometry(Ma|Mi|H)|UnitCreate|NaturalR)',x)])
    print('files',len(R),'KB',sum(map(len,R.values()))//1024,'wrong',bad); return bad
if __name__=='__main__':
    import testwf; F=testwf.wffiles(); R=chwffiles(F); F.update(R); print('smoke file there:',any(k.lower().endswith('zhbuildings.ini') for k in F)); check(R,F)
