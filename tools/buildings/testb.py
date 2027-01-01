"""testb.py: test archives with the new command center from ../perf/work/hq/out: hqb_new (next to the game's other buildings)"""
import sys, os, re, shutil; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../vehicles']; import pack, w3d; W=H+'/../perf/work/'; O=W+'hq/out/'
def files(F=None):
    """the model files and the four game data files with the new size. F: an archive whose own data files are to be changed instead of the game's"""
    R={('Art\\W3D\\' if n.endswith('.w3d') else 'Art\\Textures\\')+n:open(O+n,'rb').read() for n in os.listdir(O)}; L={k.lower():k for k in F or {}}
    for f,o in (('factionbuilding','AmericaCommandCenter'),('airforcegeneral','AirF_AmericaCommandCenter'),('lasergeneral','Lazr_AmericaCommandCenter'),('superweapongeneral','SupW_AmericaCommandCenter')):
        k=f'data\\ini\\object\\{f}.ini'; s=(F[L[k]] if k in L else w3d.data(k)).decode('latin1'); a=re.search(rf'(?m)^Object\s+{o}\b',s).start(); e=re.search(r'(?m)^End\b',s[a:]).end()+a; b=s[a:e]
        for w,v in (('GeometryMajorRadius','72.0'),('GeometryMinorRadius','84.0'),('UnitCreatePoint','X:-30.0 Y:55.8 Z:0.0'),('NaturalRallyPoint','X:72.0 Y:55.8 Z:0.0')): b,n=re.subn(rf'(?m)^(\s*{w}\s*=\s*)[^;\r\n]*',lambda m:m[1]+v,b); assert n==1,(f,w,n)
        R[L.get(k,k)]=(s[:a]+b+s[e:]).encode('latin1')
    return R
if __name__=='__main__':
    F=pack.read(W+'bl_old.big'); F.update(files(F)); pack.write(W+'hqb_new.big',F); shutil.copy(W+'bl_old.rep',W+'hqb_new.rep'); print('ok',len(F))
    # the other states, standing in a row: hqb_s1 = whole, damaged, destroyed, night; hqb_s2 = the same in snow (night: damaged)
    import scene; K='Data\\INI\\ObjectCreationList.ini'; N=('AmericaCommandCenter','AirF_AmericaCommandCenter','Lazr_AmericaCommandCenter','SupW_AmericaCommandCenter'); P={'AirF':'A','Lazr':'L','SupW':'S'}; A=('factionbuilding','airforcegeneral','lasergeneral','superweapongeneral')
    for t,X in (('hqb_s1',('','_D','_E','_N')),('hqb_s2',('_S','_DS','_ES','_DNS'))):
        G=dict(F); s=G[K].decode('latin1'); G[K]=(s[:s.index('ObjectCreationList OCL_Perf3')]+'ObjectCreationList OCL_Perf3\r\n'+''.join(f'  CreateObject\r\n    ObjectNames = {n}\r\n    Offset = X:{scene.X0+(i%2)*200} Y:{scene.Y0-(i//2)*200} Z:0\r\n    Disposition = ON_GROUND_ALIGNED\r\n  End\r\n' for i,n in enumerate(N))+'End\r\n').encode('latin1')
        for n,x,a in zip(N,X,A):
            k=next(q for q in G if q.lower()==f'data\\ini\\object\\{a}.ini'); s=G[k].decode('latin1'); p=P.get(n[:4],''); s=re.sub(rf'(?i)\bABBtCmdHQ{p}(?![A-Z0-9_])',f'ABBtCmdHQ{p}{x}',s) if x else s
            if x[:2] in ('_D','_E'): s=re.sub(r'(?i)\bABBtCmdHQ_A([7C])(?![A-Z0-9_])',rf'ABBtCmdHQ_A\g<1>{x[1]}',s)
            G[k]=s.encode('latin1')
        pack.write(W+t+'.big',G); shutil.copy(W+'bl_old.rep',W+t+'.rep')
    # for measuring: 24 command centers standing close, old against new
    row=''.join(f'  CreateObject\r\n    ObjectNames = AmericaCommandCenter\r\n    Offset = X:{scene.X0-200+(i%6)*170} Y:{scene.Y0+100-(i//6)*190} Z:0\r\n    Disposition = ON_GROUND_ALIGNED\r\n  End\r\n' for i in range(24))
    for t,G in (('hqp_old',pack.read(W+'bl_old.big')),('hqp_new',dict(F))): s=G[K].decode('latin1'); G[K]=(s[:s.index('ObjectCreationList OCL_Perf3')]+'ObjectCreationList OCL_Perf3\r\n'+row+'End\r\n').encode('latin1'); pack.write(W+t+'.big',G); shutil.copy(W+'bl_old.rep',W+t+'.rep')
