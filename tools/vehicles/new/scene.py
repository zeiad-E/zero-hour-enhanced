"""scene.py: test archives with all Chinese vehicles. fl_*: healthy, fd_*: badly damaged, fw_*: wrecks and flying pieces; *_old the game's own models, *_new the new ones
fleet_count_*: 300 vehicles for measuring"""
import sys, os, re, shutil; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import pack, w3d; from trial import files
H=os.path.dirname(os.path.abspath(__file__)); W=H+'/../../perf/work/'; K='Data\\INI\\ObjectCreationList.ini'
def ini(text,dmg=False):
    """three Overlords are born with their upgrades, the nuclear general's cannon is born dug in"""
    def obj(name,f):
        nonlocal text; m=re.search(r'(?ms)^Object\s+'+name+r'\s.*?^End\b',text)
        if m: text=text[:m.start()]+f(m.group(0))+text[m.end():]
    for n,u in (('Nuke_ChinaTankOverlord','GattlingCannon'),('Boss_TankOverlord','PropagandaTower'),('Tank_ChinaTankEmperor','GattlingCannon'),('Infa_ChinaVehicleInfernoCannon','')):
        if u: obj(n,lambda t:re.sub(r'\bEnd$',f'  Behavior = GrantUpgradeCreate ModuleTag_Test99\n    UpgradeToGrant = Upgrade_ChinaOverlord{u}\n    ExemptStatus = UNDER_CONSTRUCTION\n  End\nEnd',t))
    def nuke(t):
        i=t.index('DefaultConditionState'); j=t.index('End',i); s=t[i:j].replace('= TURRET01\r','= @\r').replace('= TURRETFRONT TURRETBACK','= TURRET01').replace('= @','= TURRETFRONT TURRETBACK'); return t[:i]+s+'  Animation = NVNukeCn.NVNukeCn\r\n      AnimationMode = ONCE\r\n      Flags = START_FRAME_LAST\r\n    '+t[j:]
    obj('Nuke_ChinaVehicleNukeLauncher',nuke)
    if dmg: text=re.sub(r'(?im)^(\s*(?:Model|Animation)\s*=\s*)(NV\w+)(\.NV\w+)?',lambda m:m[1]+hurt(m[2])+('.'+hurt(m[3][1:]) if m[3] else ''),text)
    return text
def hurt(n):
    for d in ('D','_D'):
        if 'art\\w3d\\'+(n+d).lower()+'.w3d' in w3d.I and not re.search(r'_[A-Z]?D\d?$',n.upper()): return n+d
    return n
FILES=['chinavehicle.ini','nukegeneral.ini','tankgeneral.ini','bossgeneral.ini','infantrygeneral.ini','chinainfantry.ini']
def main():
    F=pack.read(W+'t99_old.big'); s=F[K].decode('latin1'); head=s[:s.index('ObjectCreationList OCL_Perf3')]; N=files()
    def objs(L): return (head+'ObjectCreationList OCL_Perf3\r\n'+''.join(f'  CreateObject\r\n    ObjectNames = {n}\r\n    Offset = X:{x} Y:{y} Z:0\r\n    Disposition = ON_GROUND_ALIGNED\r\n  End\r\n' for n,x,y in L)+'  CreateObject\r\n    ObjectNames = ChinaVehicleDozer\r\n    Offset = X:960 Y:-405 Z:0\r\n    Disposition = ON_GROUND_ALIGNED\r\n  End\r\nEnd\r\n').encode('latin1')
    row=lambda L,y:[(n,1117+75*i,y) for i,n in enumerate(L)]
    live=row(['ChinaTankOverlord','Nuke_ChinaTankOverlord','Boss_TankOverlord','ChinaTankOverlord','Tank_ChinaTankEmperor'],-405)+row(['ChinaTankGattling','ChinaTankDragon','ChinaTankECM','ChinaVehicleInfernoCannon','ChinaTankBattleMaster'],-480)+row(['ChinaVehicleNukeLauncher','Nuke_ChinaVehicleNukeLauncher','ChinaVehicleTroopCrawler','Infa_ChinaVehicleTroopCrawler','ChinaVehicleListeningOutpost'],-565)
    dead=row(['ChinaTankOverlordDeadHull','DeadChinaGattlingTankHulk','ChinaTankDragonDeadHull','DeadChinaECMTankHulk','InfernoCannonHulk'],-405)+row(['ChinaVehicleNukeCannonHulk','ChinaVehicleTroopCrawlerDeadHull','ChinaVehicleAssaultTroopCrawlerDeadHull','ChinaVehicleListeningOutpostDeadHull','ChinaVehicleBattleMasterDeadHull'],-490)
    KIND=['ChinaTankOverlord','ChinaTankGattling','ChinaTankDragon','ChinaTankECM','ChinaVehicleInfernoCannon','ChinaVehicleNukeLauncher','ChinaVehicleTroopCrawler','Infa_ChinaVehicleTroopCrawler','ChinaVehicleListeningOutpost','ChinaTankBattleMaster']
    crowd=[(KIND[(k+k//20*3)%10],1117+k%20*44,-405-k//20*44) for k in range(300)]; few=[(KIND[k%10],1117+k%8*60,-405-k//8*60) for k in range(40)]
    for t,L,d,mod in (('fl',live,0,1),('fd',live,1,1),('fw',dead,0,0),('fc',crowd,0,0),('ff',few,0,0)):
        G={**F,K:objs(L)}
        if mod:
            for f in FILES:
                k='data\\ini\\object\\'+f
                if k in w3d.I: G['Data\\INI\\Object\\'+f]=ini(w3d.data(k).decode('latin1'),d).encode('latin1')
        for v in ('old','new'): pack.write(W+f'{t}_{v}.big',{**G,**N} if v=='new' else G); shutil.copy(W+'x0.5.rep',W+f'{t}_{v}.rep')
    for a,b in (('perf_x1','fleet_x1'),('perf_x4','fleet_x4'),('t99_old','fleet_t')): 
        if os.path.exists(W+a+'.big'): pack.write(W+b+'.big',{**pack.read(W+a+'.big'),**N})
    pack.write(W+'fleet_only.big',N); print('archives written; new files',len(N),f'{sum(map(len,N.values()))/1e6:.0f} MB')
if __name__=='__main__': main()
