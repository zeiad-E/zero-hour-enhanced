"""scene2.py: test archives for the American and GLA vehicles and the dozers. Tags: u america, g GLA; l healthy, d badly damaged, w wrecks; u/g + f 40 vehicles, u/g + c 300 vehicles; _old the game's own, _new the new ones"""
import sys, os, re, shutil; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import pack, w3d; from trial import files; from scene import hurt
H=os.path.dirname(os.path.abspath(__file__)); W=H+'/../../perf/work/'; K='Data\\INI\\ObjectCreationList.ini'
def hurt2(n):
    for d in ('_d','d','_D'):
        if 'art\\w3d\\'+(n+d).lower()+'.w3d' in w3d.I and not re.search(r'(_[AB]?\d?D\d?|_D\d)$',n.upper()): return n+d
    return n
def grow(text,name,lvl):
    """shows the salvage upgrade of a GLA vehicle from the start"""
    m=re.search(r'(?ms)^Object\s+'+name+r'\s.*?^End\b',text)
    if not m: return text
    t=m[0]; L=re.split(r'(?m)(?=^\s*(?:Default)?ConditionState\b)',t); up=next((x for x in L if re.match(r'\s*ConditionState\s*=\s*WEAPONSET_'+lvl+r'\s*(;.*)?\r?$',x.split('\n')[0]+'')),None); i=next(k for k,x in enumerate(L) if re.match(r'\s*(Default)?ConditionState\b',x))
    if up is None: print('no upgrade state',name,lvl); return text
    cut=lambda z:re.split(r'(?mi)^\s*End\b.*$',z.split('\n',1)[1],maxsplit=1)[0]; body=cut(up)+'    End\n'; L[i]=L[i].split('\n',1)[0]+'\n'+(body if re.search('(?i)Model',body) else cut(L[i])+body); return text[:m.start()]+''.join(L)+text[m.end():]
US=['AmericaTankCrusader','Lazr_AmericaTankCrusader','AmericaTankPaladin','AmericaVehicleTomahawk','AmericaTankMicrowave','AmericaTankAvenger','AmericaVehicleHumvee','AmericaVehicleMedic','AmericaVehicleSentryDrone','AmericaVehicleDozer']
GL=['GLATankScorpion','GLATankMarauder','GLAVehicleQuadCannon','GLAVehicleToxinTruck','GLAVehicleRocketBuggy','GLAVehicleBombTruck','GLAVehicleScudLauncher','GLAVehicleTechnical','GLAVehicleRadarVan','GLAVehicleBattleBus','GLAVehicleCombatBike']
UP=['Chem_GLATankScorpion','Chem_GLATankMarauder','Demo_GLATankMarauder','Chem_GLAVehicleQuadCannon','Demo_GLAVehicleQuadCannon','Chem_GLAVehicleToxinTruck','Demo_GLAVehicleToxinTruck','Chem_GLAVehicleRocketBuggy','GLAVehicleTechnicalChassisTwo','GLAVehicleTechnicalChassisThree']
UD=['DeadCrusaderHulk','DeadLaserTankHulk','DeadPaladinHulk','AmericaVehicleTomahawkHulk','DeadMicrowaveHulk','DeadAvengerHulk','AmericaVehicleHumveeDeadHull','AmericaVehicleAmbulanceDeadHull','AmericaDeadDozerHulk','ChinaDeadDozerHulk','DeadChinaSupplyTruckHulk']
GD=['DeadScorpionHulk','DeadMarauderHulk','DeadQuadCannonHulk','DeadToxinTractorHulk','DeadRocketBuggyHulk','DeadBombTruckHulk','DeadSCUDLauncherHulk','DeadTechnicalTruckHulk','DeadTechnicalJeepHulk','DeadTechnicalVanHulk','DeadRadarVanHulk','DeadBattleBusHulk']
FILES=['americavehicle.ini','airforcegeneral.ini','lasergeneral.ini','superweapongeneral.ini','chinavehicle.ini','glavehicle.ini','chemicalgeneral.ini','demogeneral.ini']
def main():
    F=pack.read(W+'t99_old.big'); s=F[K].decode('latin1'); head=s[:s.index('ObjectCreationList OCL_Perf3')]; N=files()
    def objs(L): return (head+'ObjectCreationList OCL_Perf3\r\n'+''.join(f'  CreateObject\r\n    ObjectNames = {n}\r\n    Offset = X:{x} Y:{y} Z:0\r\n    Disposition = ON_GROUND_ALIGNED\r\n  End\r\n' for n,x,y in L+[('ChinaVehicleDozer',960,-405)])+'End\r\n').encode('latin1')
    row=lambda L,y,d=68:[(n,1117+d*i,y) for i,n in enumerate(L)]; crowd=lambda L,k:[(L[(i+i//20*3)%len(L)],1117+i%20*44,-405-i//20*44) for i in range(k)]; few=lambda L:[(L[i%len(L)],1117+i%8*60,-405-i//8*60) for i in range(40)]
    ul=row(US[:5],-405)+row(US[5:],-470)+row(['ChinaVehicleDozer','ChinaVehicleSupplyTruck'],-540)+row(['GLAInfantryWorker']*6,-555,18); gl=row(GL[:6],-405)+row(GL[6:],-475)+row(UP[:5],-550)+row(UP[5:],-625)+row(['GLAInfantryWorker']*4,-440,18)
    for t,L,d,mod in (('ul',ul,0,1),('ud',ul,1,1),('uw',row(UD[:6],-405)+row(UD[6:],-490),0,0),('gl',gl,0,1),('gd',gl,1,1),('gw',row(GD[:6],-405)+row(GD[6:],-490),0,0),('uc',crowd(US,300),0,0),('gc',crowd(GL,300),0,0),('uf',few(US),0,0),('gf',few(GL),0,0)):
        G={**F,K:objs(L)}
        if mod:
            for f in FILES:
                k='data\\ini\\object\\'+f
                if k not in w3d.I: print('no file',k); continue
                x=w3d.data(k).decode('latin1')
                for n,l in (('Chem_GLATankScorpion','PLAYER_UPGRADE WEAPONSET_CRATEUPGRADE_TWO'),('Chem_GLATankMarauder','CRATEUPGRADE_ONE'),('Demo_GLATankMarauder','CRATEUPGRADE_TWO'),('Chem_GLAVehicleQuadCannon','CRATEUPGRADE_ONE'),('Demo_GLAVehicleQuadCannon','CRATEUPGRADE_TWO'),('Chem_GLAVehicleToxinTruck','CRATEUPGRADE_ONE'),('Demo_GLAVehicleToxinTruck','CRATEUPGRADE_TWO')): x=grow(x,n,l)
                if d: x=re.sub(r'(?im)^(\s*Model\s*=\s*)((?:AV|UV|NV)\w+)',lambda m:m[1]+hurt2(m[2]),x)
                G['Data\\INI\\Object\\'+f]=x.encode('latin1')
        for v in ('old','new'): pack.write(W+f'{t}_{v}.big',{**G,**N} if v=='new' else G); shutil.copy(W+'x0.5.rep',W+f'{t}_{v}.rep')
    for a,b_ in (('perf_x1','fleet_x1'),('perf_x4','fleet_x4')):
        if os.path.exists(W+a+'.big'): pack.write(W+b_+'.big',{**pack.read(W+a+'.big'),**N})
    print('archives written; new files',len(N),f'{sum(map(len,N.values()))/1e6:.0f} MB')
if __name__=='__main__': main()
