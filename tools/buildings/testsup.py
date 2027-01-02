"""testsup.py: supfiles(F): the new American supply center for a set of game files. Models and pictures only: size, places and prices stay the game's own"""
import os; H=os.path.dirname(os.path.abspath(__file__)); OP=H+'/../perf/work/supg/out/'
def supfiles(F=None): return {**{('Art\\W3D\\' if n.endswith('.w3d') else 'Art\\Textures\\')+n:open(OP+n,'rb').read() for n in os.listdir(OP)},'Art\\Textures\\zhb_glow.dds':open(H+'/../perf/work/hq/out/zhb_glow.dds','rb').read()}
if __name__=='__main__':
    # test archives: sup_s1, sup_s2 (the eight states in rows), sup_old, supp_old / supp_new (24 supply centers, for measuring)
    import sys, re, shutil; sys.path[:0]=[H,H+'/../vehicles']; import pack, scene, w3d; W=H+'/../perf/work/'; K='Data\\INI\\ObjectCreationList.ini'; N=('AmericaSupplyCenter','AirF_AmericaSupplyCenter','Lazr_AmericaSupplyCenter','SupW_AmericaSupplyCenter'); A=('factionbuilding','airforcegeneral','lasergeneral','superweapongeneral'); old=pack.read(W+'bl_old.big'); F=dict(old); F.update(supfiles())
    def row(G,names,at): s=G[K].decode('latin1'); G[K]=(s[:s.index('ObjectCreationList OCL_Perf3')]+'ObjectCreationList OCL_Perf3\r\n'+''.join(f'  CreateObject\r\n    ObjectNames = {n}\r\n    Offset = X:{x} Y:{y} Z:0\r\n    Disposition = ON_GROUND_ALIGNED\r\n  End\r\n' for n,(x,y) in zip(names,at))+'End\r\n').encode('latin1'); return G
    J=[]; at=[(scene.X0+(i%2)*130,scene.Y0-(i//2)*130) for i in range(4)]
    for t,X in (('sup_s1',('','_D','_E','_N')),('sup_s2',('_S','_DS','_ES','_EN')),('sup_old',None)):
        G=row(dict(F if X else old),N,at)
        for x,a in zip(X or (),A):
            k=next((q for q in G if q.lower()==f'data\\ini\\object\\{a}.ini'),f'data\\ini\\object\\{a}.ini'); G.setdefault(k,w3d.data(k)); G[k],n=re.subn(r'(?i)\bABSupplyCT(?![A-Z0-9_])','ABSupplyCT'+x,G[k].decode('latin1')); G[k]=G[k].encode('latin1'); assert n,a
        J.append((t,G))
    at=[(scene.X0-250+(i%6)*105,scene.Y0+150-(i//6)*120) for i in range(24)]; J+=[('supp_old',row(dict(old),[N[0]]*24,at)),('supp_new',row(dict(F),[N[0]]*24,at))]
    for t,G in J: pack.write(W+t+'.big',G); shutil.copy(W+'bl_old.rep',W+t+'.rep')
    print('ok',len(F))
