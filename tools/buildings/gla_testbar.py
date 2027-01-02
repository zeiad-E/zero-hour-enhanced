"""gla_testbar.py: test archives with the new GLA barracks from ../perf/work/gla/outbar and the new command center: gbar_new (next to the game's other buildings), gbar_s1 and gbar_s2 (states in a row),
gbp_old and gbp_new (24 barracks, for measuring), gai_old and gai_new (the playable game without and with both GLA buildings; seven computer players, for perf/playtest.py)"""
import sys, os, re, shutil; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../vehicles']; import pack, w3d, scene, gla_testb as TB; W=TB.W; OB=W+'gla/outbar/'
OBJ=tuple((f,o.replace('CommandCenter','Barracks')) for f,o in TB.OBJ); SIZE=(('GeometryMajorRadius','47.0'),('GeometryMinorRadius','53.0'),('NaturalRallyPoint','X: 52.0  Y:  0.0   Z:0.0'))
ALL=tuple((f,o.replace('CommandCenter','Barracks')) for f,o in TB.ALL)
def files(F=None):
    """as gla_testb.files"""
    R={('Art\\W3D\\' if n.endswith('.w3d') else 'Art\\Textures\\')+n:open(OB+n,'rb').read() for n in os.listdir(OB)}; L={k.lower():k for k in F or {}}
    for f,o in ALL:
        k=f'data\\ini\\object\\{f}.ini'; s=(R[L.get(k,k)] if L.get(k,k) in R else F[L[k]] if k in L else w3d.data(k)).decode('latin1'); a=re.search(rf'(?m)^Object\s+{o}\b',s).start(); e=re.search(r'(?m)^End\b',s[a:]).end()+a; b=s[a:e]
        for w,v in SIZE: b,n=re.subn(rf'(?m)^(\s*{w}\s*=\s*)[^;\r\n]*',lambda m:m[1]+v,b); assert n==1 or 'Fake' in o and w in ('UnitCreatePoint','NaturalRallyPoint'),(o,w,n)
        R[L.get(k,k)]=(s[:a]+b+s[e:]).encode('latin1')
    return R
def both(F): F=dict(F); F.update(TB.files(F)); F.update(files(F)); return F
if __name__=='__main__':
    K='Data\\INI\\ObjectCreationList.ini'; old=pack.read(W+'bl_old.big'); F=both(old); N=[o for _,o in OBJ]
    def write(t,G,objs=None,rep=W+'bl_old.rep'):
        if objs: s=G[K].decode('latin1'); G={**G,K:(s[:s.index('ObjectCreationList OCL_Perf3')]+'ObjectCreationList OCL_Perf3\r\n'+''.join(f'  CreateObject\r\n    ObjectNames = {n}\r\n    Offset = X:{x} Y:{y} Z:0\r\n    Disposition = ON_GROUND_ALIGNED\r\n  End\r\n' for n,x,y in objs)+'End\r\n').encode('latin1')}
        pack.write(W+t+'.big',G); shutil.copy(rep,W+t+'.rep')
    write('gbar_new',F)
    for t,S in (('gbar_s1',('UBBarrksEG','UBBarracks_D','UBBarracks_E','UBBarracks_N')),('gbar_s2',('UBBarracks_S','UBBarracks_DS','UBBarracks_ES','UBBarracks_DN'))):
        G=dict(F)
        for (a,o),x in zip(OBJ,S): k=next(q for q in G if q.lower()==f'data\\ini\\object\\{a}.ini'); G[k]=re.sub(r'(?i)\bUBBarracks(?![A-Z0-9_])',x,G[k].decode('latin1')).encode('latin1')
        write(t,G,[(n,scene.X0+(i%2)*190,scene.Y0-(i//2)*190) for i,n in enumerate(N)])
    row=[(N[0],scene.X0-200+(i%6)*150,scene.Y0+100-(i//6)*170) for i in range(24)]; write('gbp_old',old,row); write('gbp_new',F,row)
    P=pack.read(H+'/../../play/ZHLooks-us-base.big'); r=H+'/../perf/twilight.rep'; write('gai_old',P,rep=r); write('gai_new',both(P),rep=r); print('ok',len(F),len(P))
