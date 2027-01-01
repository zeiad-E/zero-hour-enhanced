"""scene.py: test archive with the game's own buildings standing in rows (tag bl_old), for pictures with perf/still.py"""
import sys,os,shutil; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../vehicles'); import pack
W=H+'/../perf/work/'; K='Data\\INI\\ObjectCreationList.ini'; DX,DY=190,190; X0,Y0=1117,-330
ROWS=[['AmericaCommandCenter','AmericaPowerPlant','AmericaBarracks','AmericaWarFactory','AmericaAirfield','AmericaPatriotBattery'],
      ['ChinaCommandCenter','ChinaPowerPlant','ChinaBarracks','ChinaWarFactory','ChinaAirfield','ChinaNuclearMissileLauncher'],
      ['GLACommandCenter','GLABarracks','GLAArmsDealer','GLAPalace','GLAScudStorm','GLASupplyStash']]
POS={n:(1805+X0+DX*i,4163+Y0-DY*j) for j,r in enumerate(ROWS) for i,n in enumerate(r)}
if __name__=='__main__':
    F=pack.read(W+'t99_old.big'); s=F[K].decode('latin1'); head=s[:s.index('ObjectCreationList OCL_Perf3')]
    F[K]=(head+'ObjectCreationList OCL_Perf3\r\n'+''.join(f'  CreateObject\r\n    ObjectNames = {n}\r\n    Offset = X:{X0+DX*i} Y:{Y0-DY*j} Z:0\r\n    Disposition = ON_GROUND_ALIGNED\r\n  End\r\n' for j,r in enumerate(ROWS) for i,n in enumerate(r))+'End\r\n').encode('latin1')
    pack.write(W+'bl_old.big',F); shutil.copy(W+'x0.5.rep',W+'bl_old.rep'); print(POS)
