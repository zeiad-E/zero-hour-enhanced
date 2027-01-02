"""sceneall.py: test archives out of all_new.big (testall.py): every new building standing in two rows, one archive per state -> ../perf/work/all_<state>.big for perf/still.py"""
import sys, os, re, shutil; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../vehicles']; import pack, w3d
W=H+'/../perf/work/'; K='Data\\INI\\ObjectCreationList.ini'
AT={'AmericaCommandCenter':(930,-270),'AmericaBarracks':(1110,-270),'AmericaWarFactory':(1290,-270),'AmericaAirfield':(1540,-270),'ChinaCommandCenter':(930,-540),'ChinaBarracks':(1100,-540),'ChinaWarFactory':(1270,-540),'GLACommandCenter':(1460,-540),'GLABarracks':(1630,-540),'GLAArmsDealer':(1790,-540)}
STATE={'ok':('',),'hurt':('_D',),'dead':('_E',),'night':('_N',),'snow':('_S',),'snowdead':('_ES','_SE'),'nighthurt':('_ND','_DN')}
def main(F,obj,suf):
    """the object shows its model of another state all the time"""
    for k in F:
        if k.lower()!='data\\ini\\object\\factionbuilding.ini': continue
        s=F[k].decode('latin1'); a=re.search(rf'(?m)^Object\s+{obj}\b',s).start(); e=re.search(r'(?m)^End\b',s[a:]).end()+a; b=s[a:e]; m=re.search(r'(?mi)^\s*Model\s*=\s*(\S+)',b)[1]
        have={q.lower().split('\\')[-1] for q in [*F,*w3d.index()] if q.lower().endswith('.w3d')}; x=next((x for x in suf if (m+x).lower()+'.w3d' in have),None)
        if x is None: print('no',obj,m,suf); return
        F[k]=(s[:a]+re.sub(rf'(?i)\b{m}(?![A-Z0-9_])',m+x,b)+s[e:]).encode('latin1')
if __name__=='__main__':
    N=pack.read(W+'all_new.big'); B=pack.read(W+'bl_old.big'); base={**N,**B}; s=base[K].decode('latin1')
    base[K]=(s[:s.index('ObjectCreationList OCL_Perf3')]+'ObjectCreationList OCL_Perf3\r\n'+''.join(f'  CreateObject\r\n    ObjectNames = {n}\r\n    Offset = X:{x} Y:{y} Z:0\r\n    Disposition = ON_GROUND_ALIGNED\r\n  End\r\n' for n,(x,y) in AT.items())+'End\r\n').encode('latin1')
    for t in sys.argv[1:]:
        G=dict(base)
        if t!='ok': [main(G,o,STATE[t]) for o in AT]
        pack.write(f'{W}all_{t}.big',G); shutil.copy(W+'bl_old.rep',f'{W}all_{t}.rep'); print(t,len(G))
