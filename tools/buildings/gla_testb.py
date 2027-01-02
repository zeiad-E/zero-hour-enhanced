"""gla_testb.py: test archives with the new GLA command center from ../perf/work/gla/out: ghb_new (next to the game's other buildings), ghb_s1 and ghb_s2 (its states in a row), ghp_old and ghp_new (24 of them, for measuring)"""
import sys, os, re, shutil; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../vehicles']; import pack, w3d, scene; W=H+'/../perf/work/'; O=W+'gla/out/'
OBJ=(('factionbuilding','GLACommandCenter'),('chemicalgeneral','Chem_GLACommandCenter'),('demogeneral','Demo_GLACommandCenter'),('stealthgeneral','Slth_GLACommandCenter'))
ALL=OBJ+tuple((f,o.replace('GLACommand','FakeGLACommand')) for f,o in OBJ)+(('gc_chem_glabuildings','GC_Chem_GLACommandCenter'),('gc_slth_glabuildings','GC_Slth_GLACommandCenter'))     # every object that shows the model
def files(F=None):
    """the model files and the six game data files with the new size. F: an archive whose own data files are to be changed instead of the game's"""
    R={('Art\\W3D\\' if n.endswith('.w3d') else 'Art\\Textures\\')+n:open(O+n,'rb').read() for n in os.listdir(O)}; L={k.lower():k for k in F or {}}
    for f,o in ALL:
        k=f'data\\ini\\object\\{f}.ini'; s=(R[L.get(k,k)] if L.get(k,k) in R else F[L[k]] if k in L else w3d.data(k)).decode('latin1'); a=re.search(rf'(?m)^Object\s+{o}\b',s).start(); e=re.search(r'(?m)^End\b',s[a:]).end()+a; b=s[a:e]
        for w,v in (('GeometryMajorRadius','78.0'),('GeometryMinorRadius','78.0'),('UnitCreatePoint','X: 24.0  Y:  0.0   Z:0.0'),('NaturalRallyPoint','X: 78.0  Y:  0.0   Z:0.0')): b,n=re.subn(rf'(?m)^(\s*{w}\s*=\s*)[^;\r\n]*',lambda m:m[1]+v,b); assert n==1 or 'Fake' in o and w in ('UnitCreatePoint','NaturalRallyPoint'),(o,w,n)
        R[L.get(k,k)]=(s[:a]+b+s[e:]).encode('latin1')
    return R
if __name__=='__main__':
    K='Data\\INI\\ObjectCreationList.ini'; old=pack.read(W+'bl_old.big'); F=dict(old); F.update(files(F))
    def write(t,G,objs=None):
        if objs: s=G[K].decode('latin1'); G={**G,K:(s[:s.index('ObjectCreationList OCL_Perf3')]+'ObjectCreationList OCL_Perf3\r\n'+''.join(f'  CreateObject\r\n    ObjectNames = {n}\r\n    Offset = X:{x} Y:{y} Z:0\r\n    Disposition = ON_GROUND_ALIGNED\r\n  End\r\n' for n,x,y in objs)+'End\r\n').encode('latin1')}
        pack.write(W+t+'.big',G); shutil.copy(W+'bl_old.rep',W+t+'.rep')
    write('ghb_new',F); N=[o for _,o in OBJ]; T=('','C','D','S')
    for t,S in (('ghb_s1',('EG','_D','_E','_N')),('ghb_s2',('_S','_DS','_ES','_DN'))):
        G=dict(F)
        for (a,o),p,x in zip(OBJ,T,S): k=next(q for q in G if q.lower()==f'data\\ini\\object\\{a}.ini'); G[k]=re.sub(rf'(?i)\bUBCmdHQ{p}(?![A-Z0-9_])',f'UBCmdHQ{"E" if p and x=="EG" else ""}{p if x!="EG" else ""}{x}' if x!='EG' else 'UBCmdHQ'+('EG' if not p else p+'E'),G[k].decode('latin1')).encode('latin1')
        write(t,G,[(n,scene.X0+(i%2)*210,scene.Y0-(i//2)*210) for i,n in enumerate(N)])
    row=[(N[0],scene.X0-200+(i%6)*170,scene.Y0+100-(i//6)*190) for i in range(24)]; write('ghp_old',old,row); write('ghp_new',F,row); print('ok',len(F))
