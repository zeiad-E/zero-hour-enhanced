"""testbar.py: test archives with the new barracks: bar_new (next to the game's other buildings), bar_s1, bar_s2 (the other states in a row), barp_old/barp_new (24 barracks, for measuring)"""
import testb, scene; from testb import *; OB=W+'bar/out/'; BN=('AmericaBarracks','AirF_AmericaBarracks','Lazr_AmericaBarracks','SupW_AmericaBarracks'); BF=('factionbuilding','airforcegeneral','lasergeneral','superweapongeneral')
def barfiles(F=None):
    """the model files and the four game data files with the new size, out of F or else the game's own"""
    R={('Art\\W3D\\' if n.endswith('.w3d') else 'Art\\Textures\\')+n:open(OB+n,'rb').read() for n in os.listdir(OB)}; R['Art\\Textures\\zhb_glow.dds']=open(O+'zhb_glow.dds','rb').read(); L={k.lower():k for k in F or {}}
    for f,o in zip(BF,BN):
        k=f'data\\ini\\object\\{f}.ini'; s=(F[L[k]] if k in L else w3d.data(k)).decode('latin1'); a=re.search(rf'(?m)^Object\s+{o}\b',s).start(); e=re.search(r'(?m)^End\b',s[a:]).end()+a; b=s[a:e]
        for w,v in (('GeometryMajorRadius','66.0'),('GeometryMinorRadius','53.0'),('UnitCreatePoint','X:-21.0 Y:-12.0 Z:0.0'),('NaturalRallyPoint','X:66.0 Y:0.0 Z:0.0')): b,n=re.subn(rf'(?m)^(\s*{w}\s*=\s*)[^;\r\n]*',lambda m:m[1]+v,b); assert n==1,(f,w,n)
        R[L.get(k,k)]=(s[:a]+b+s[e:]).encode('latin1')
    return R
if __name__=='__main__':
    K='Data\\INI\\ObjectCreationList.ini'; old=pack.read(W+'bl_old.big'); F=dict(old); F.update(barfiles(F)); J=[('bar_new',F)]
    def row(G,names,at): s=G[K].decode('latin1'); G[K]=(s[:s.index('ObjectCreationList OCL_Perf3')]+'ObjectCreationList OCL_Perf3\r\n'+''.join(f'  CreateObject\r\n    ObjectNames = {n}\r\n    Offset = X:{x} Y:{y} Z:0\r\n    Disposition = ON_GROUND_ALIGNED\r\n  End\r\n' for n,(x,y) in zip(names,at))+'End\r\n').encode('latin1'); return G
    for t,X in (('bar_s1',('','_D','_E','_N')),('bar_s2',('_S','_DS','_ES','_DNS'))):
        G=row(dict(F),BN,[(scene.X0+(i%2)*200,scene.Y0-(i//2)*200) for i in range(4)])
        for x,a in zip(X,BF):
            k=next(q for q in G if q.lower()==f'data\\ini\\object\\{a}.ini'); G[k]=re.sub(r'(?i)\bABBarracks(?![A-Z0-9_])','ABBarracks'+x,G[k].decode('latin1')).encode('latin1')
        J.append((t,G))
    at=[(scene.X0-200+(i%6)*150,scene.Y0+100-(i//6)*170) for i in range(24)]; J+=[('barp_old',row(dict(old),[BN[0]]*24,at)),('barp_new',row(dict(F),[BN[0]]*24,at))]
    for t,G in J: pack.write(W+t+'.big',G); shutil.copy(W+'bl_old.rep',W+t+'.rep')
    print('ok',len(F))
