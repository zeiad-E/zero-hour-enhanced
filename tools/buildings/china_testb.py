"""china_testb.py: test archives with the new Chinese command center: chq_new (the four generals'), chq_s1, chq_s2 (the other states in a row), chq_old (the game's own, same places)"""
import testb, scene; from testb import *; OC=W+'china/out/'; CN=('ChinaCommandCenter','Nuke_ChinaCommandCenter','Infa_ChinaCommandCenter','Tank_ChinaCommandCenter','Boss_CommandCenter'); CF=('factionbuilding','nukegeneral','infantrygeneral','tankgeneral','bossgeneral'); CP=('','N','I','T')
def chfiles(F=None):
    """the model files and the five game data files with the new size, out of F or else the game's own"""
    R={('Art\\W3D\\' if n.endswith('.w3d') else 'Art\\Textures\\')+n:open(OC+n,'rb').read() for n in os.listdir(OC)}; L={k.lower():k for k in F or {}}
    for f,o in zip(CF,CN):
        k=f'data\\ini\\object\\{f}.ini'; s=(F[L[k]] if k in L else w3d.data(k)).decode('latin1'); a=re.search(rf'(?m)^Object\s+{o}\b',s).start(); e=re.search(r'(?m)^End\b',s[a:]).end()+a; b=s[a:e]
        for w,v in (('GeometryMajorRadius','71.0'),('GeometryMinorRadius','76.0'),('UnitCreatePoint','X:-18.0 Y:49.0 Z:0.0'),('NaturalRallyPoint','X:71.0 Y:49.0 Z:0.0')): b,n=re.subn(rf'(?m)^(\s*{w}\s*=\s*)[^;\r\n]*',lambda m:m[1]+v,b); assert n==1,(f,w,n)
        R[L.get(k,k)]=(s[:a]+b+s[e:]).encode('latin1')
    return R
if __name__=='__main__':
    K='Data\\INI\\ObjectCreationList.ini'; old=pack.read(W+'bl_old.big'); F=dict(old); F.update(chfiles(F)); AT=[(scene.X0+(i%2)*200,scene.Y0-(i//2)*200) for i in range(4)]
    def row(G,names): s=G[K].decode('latin1'); G[K]=(s[:s.index('ObjectCreationList OCL_Perf3')]+'ObjectCreationList OCL_Perf3\r\n'+''.join(f'  CreateObject\r\n    ObjectNames = {n}\r\n    Offset = X:{x} Y:{y} Z:0\r\n    Disposition = ON_GROUND_ALIGNED\r\n  End\r\n' for n,(x,y) in zip(names,AT))+'End\r\n').encode('latin1'); return G
    J=[('chq_old',row(dict(old),CN)),('chq_new',row(dict(F),CN))]
    for t,X in (('chq_s1',('','_D','_E','_N')),('chq_s2',('_S','_DS','_ES','_DNS'))):
        G=row(dict(F),CN)
        for x,a,p in zip(X,CF,CP):
            k=next(q for q in G if q.lower()==f'data\\ini\\object\\{a}.ini'); s=G[k].decode('latin1'); s=re.sub(rf'(?i)\bNBConYard{p}(?![A-Z0-9_])',f'NBConYard{p}{x}',s) if x else s
            if x[:2] in ('_D','_E'): s=re.sub(r'(?i)\bNBConYard_A7(?![A-Z0-9_])','NBConYard_A7D',s)
            G[k]=s.encode('latin1')
        J.append((t,G))
    # chq_a: the garage open, the radar tower of the upgrade up, tanks close behind the building
    G=row(dict(F),CN[:1]); k=next(q for q in G if q.lower()=='data\\ini\\object\\factionbuilding.ini'); s=G[k].decode('latin1'); i=re.search(r'(?m)^Object\s+ChinaCommandCenter\b',s).start(); e=re.search(r'(?m)^End\b',s[i:]).end()+i; b=s[i:e]
    b,n=re.subn(r'(W3DModelDraw ModuleTag_02\s+DefaultConditionState\s+)Model\s*=\s*NONE',r'\1Model = NBConYard_A2\r\n      Animation = NBConYard_A2.NBConYard_A2\r\n      AnimationMode = ONCE',b,flags=re.I); b,n2=re.subn(r'(W3DModelDraw ModuleTag_06\s+DefaultConditionState\s+Model[^\n]*\n\s*Animation[^\n]*\n\s*AnimationMode\s*=\s*)MANUAL',r'\1ONCE',b,flags=re.I); print('changed',n,n2); G[k]=(s[:i]+b+s[e:]).encode('latin1')
    x0,y0=AT[0]; s=G[K].decode('latin1'); G[K]=s.replace('ObjectCreationList OCL_Perf3\r\n','ObjectCreationList OCL_Perf3\r\n'+''.join(f'  CreateObject\r\n    ObjectNames = AmericaTankCrusader\r\n    Offset = X:{x0+dx} Y:{y0+dy} Z:0\r\n    Disposition = ON_GROUND_ALIGNED\r\n  End\r\n' for dy in (95,125,155) for dx in (-60,-20,20,60))).encode('latin1'); J.append(('chq_a',G))
    for t,G in J: pack.write(W+t+'.big',G); shutil.copy(W+'bl_old.rep',W+t+'.rep')
    print('ok',len(F),'middle',scene.X0,scene.Y0)
