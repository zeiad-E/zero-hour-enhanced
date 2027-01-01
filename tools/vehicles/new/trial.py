"""trial.py: test archives for the new tank. t99_*: a few to look at; t99c_*: 300 of them, for measuring. old = original game, new = with the new tank"""
import sys, os, glob, re, shutil; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import pack
def files():
    """the new tank as files of a game archive"""
    O=os.path.dirname(os.path.abspath(__file__))+'/out/'; R={}
    for f in glob.glob(O+'*'): n=os.path.basename(f); R[('Art\\W3D\\' if n.endswith('.w3d') else 'Art\\Textures\\' if n.endswith('.dds') or n.startswith('ZHCA') else 'Data\\English\\Art\\Textures\\')+n]=open(f,'rb').read()
    return R
if __name__=='__main__':
    H=os.path.dirname(os.path.abspath(__file__)); P=H+'/../../perf/work/'; F=pack.read(P+'parade_old.big'); K='Data\\INI\\ObjectCreationList.ini'; s=F[K].decode('latin1'); head=s[:s.index('ObjectCreationList OCL_Perf3')]
    def objs(L): return (head+'ObjectCreationList OCL_Perf3\r\n'+''.join(f'  CreateObject\r\n    ObjectNames = {n}\r\n    Offset = X:{x} Y:{y} Z:0\r\n    Disposition = ON_GROUND_ALIGNED\r\n  End\r\n' for n,x,y in L)+'End\r\n').encode('latin1')
    B='ChinaTankBattleMaster'; look=[(B,1117,-405),(B,1157,-405),('Nuke_'+B,1287,-405),('CINE_'+B,1372,-405),('ChinaVehicleBattleMasterDeadHull',1457,-405),('ChinaTankOverlord',1542,-405),('AmericaTankCrusader',1627,-405),('ChinaVehicleDozer',1712,-405),('ChinaVehicleDozer',1712,-325)]
    for t,L in (('t99',look),('t99c',[(B,1117+k%20*38,-405-k//20*38) for k in range(300)]+[('ChinaVehicleDozer',1000,-405)])):
        for v in ('old','new'):
            G={**F,K:objs(L)}
            if v=='new': G.update(files())
            pack.write(P+f'{t}_{v}.big',G); shutil.copy(P+'x0.5.rep',P+f'{t}_{v}.rep')
    open(P+'pos_t99.csv','w').write('name,x,y,player\n'+''.join(f'{n},{1805+x},{4163+y},3\n' for n,x,y in look[1:]))
