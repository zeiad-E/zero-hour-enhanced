"""parade.py [new]: a test archive in which one player starts with one of every army vehicle in rows; with "new" it has the files of work/pack too"""
import sys, os, re, math, glob, collections, w3d; sys.path.insert(0,'../perf'); sys.argv=[sys.argv[0],'0.5']+sys.argv[1:]; import importlib.util
P=os.path.abspath('../perf/work')
def fleet():
    U=collections.OrderedDict(); seen={}
    for f in w3d.I:
        if f.startswith('data\\ini\\object\\') and f.endswith('.ini'):
            for o in re.split(r'(?m)^(?=Object(?:Reskin)?\s)',w3d.data(f).decode('latin1')):
                n=o.split()[1] if o.startswith('Object') else ''
                k=re.search(r'(?m)^\s*KindOf\s*=(.*)',o); k=k[1] if k else ''
                if 'VEHICLE' in k and not re.search('AIRCRAFT|DRONE',k) and 'SELECTABLE' in k and not n.startswith(('CINE_','Convoy','AmericaVehicleBattleShip','AmericaVehiclePOW','GLAVehicleBombTruck','Amphib','Cine','Civ','CIV','Boss','Lazr','SupW','AirF','Tank_','Infa','Nuke','Demo','GC_','Slth','Chem')):
                    x=[q.lower() for q in re.findall(r'(?im)^\s*Model\s*=\s*(\w+)',o) if q.lower()[:2] in ('av','nv','uv') and f'art\\w3d\\{q.lower()}.w3d' in w3d.I]
                    if x and x[0] not in seen and 'ship' not in x[0] and 'shp' not in x[0]: seen[x[0]]=n; U[n]=list(dict.fromkeys(x))
    return U
if __name__=='__main__':
    F=fleet(); src=open('../perf/battle.py').read(); i=src.index('def replay('); ns={'__file__':os.path.abspath('../perf/battle.py'),'__name__':'x'}; exec(compile(src[:i],'battle','exec'),ns); big,original=ns['big'],ns['original']
    bx,by=1733,4205; more={}
    if 'air' in sys.argv: F=dict.fromkeys(['AmericaJetRaptor','AmericaJetStealthFighter','AmericaJetAurora','AmericaVehicleComanche','AmericaVehicleChinook','ChinaJetMIG','ChinaVehicleHelix','AmericaJetCargoPlane','AmericaJetB52','ChinaJetCargoPlane','GLAJetCargoPlane','AmericaJetB3'],['-'])
    if 'damaged' in sys.argv:                            # the whole vehicles use their damaged model
        D={x[0] for x in F.values() if f'art\\w3d\\{x[0]}_d.w3d' in w3d.I or f'art\\w3d\\{x[0]}d.w3d' in w3d.I}
        for f in w3d.I:
            if f.startswith('data\\ini\\object\\') and f.endswith('.ini'):
                o=w3d.data(f).decode('latin1'); q=re.sub(r'(?im)^(\s*Model\s*=\s*)(\w+)',lambda m: m[1]+m[2]+('' if m[2].lower() not in D else '_d' if f'art\\w3d\\{m[2].lower()}_d.w3d' in w3d.I else 'd'),o)
                if q!=o: more[f]=q.encode('latin1')
    names=list(F); S=85; W=8; T=next((a for a in sys.argv if a in ('air','damaged')),'parade')
    if 'crowd' in sys.argv: names=['ChinaTankBattleMaster','AmericaTankCrusader','AmericaVehicleHumvee','AmericaVehicleTomahawk','ChinaTankOverlord','AmericaVehicleMedic']*50; S=38; W=20; T='crowd'          # many of the same, for measuring
    ocl=original(r'Data\INI\ObjectCreationList.ini')+'\r\nObjectCreationList OCL_Perf3\r\n'; where={}
    for k,n in enumerate(names):
        x,y=2850+(k%W)*S,3800-(k//W)*S; where[n]=(x,y); ocl+=f'  CreateObject\r\n    ObjectNames = {n}\r\n    Offset = X:{x-bx} Y:{y-by} Z:0\r\n    Disposition = ON_GROUND_ALIGNED\r\n  End\r\n'
    ocl+='End\r\n'; obj=('Object PerfSpawner3\r\n  EditorSorting = SYSTEM\r\n  KindOf = NO_COLLIDE IMMOBILE\r\n  Body = InactiveBody ModuleTag_01\r\n  End\r\n  Behavior = OCLUpdate ModuleTag_02\r\n    OCL = OCL_Perf3\r\n    MinDelay = 1000\r\n    MaxDelay = 1000\r\n  End\r\n'
      '  Behavior = LifetimeUpdate ModuleTag_03\r\n    MinLifetime = 1500\r\n    MaxLifetime = 1500\r\n  End\r\n  Behavior = DestroyDie ModuleTag_04\r\n  End\r\n  Geometry = SPHERE\r\n  GeometryIsSmall = Yes\r\n  GeometryMajorRadius = 1.0\r\nEnd\r\n')
    pt,n=re.subn(r'(PlayerTemplate FactionAmerica\b.*?StartingUnit0[^\n]*\n)',lambda m:m[1]+'  StartingUnit1     = PerfSpawner3\r\n',original(r'Data\INI\PlayerTemplate.ini'),count=1,flags=re.S); assert n==1
    files={**more,r'Data\INI\ObjectCreationList.ini':ocl.encode('latin1'),r'Data\INI\PlayerTemplate.ini':pt.encode('latin1'),r'Data\INI\Object\PerfSpawner.ini':obj.encode('latin1')}; big(P+rf'\{T}_old.big',files)
    for f in glob.glob('work/*.w3d'): files['Art\\W3D\\'+os.path.basename(f)]=open(f,'rb').read()
    for f in glob.glob('work/zhv_*.dds'): files['Art\\Textures\\'+os.path.basename(f)]=open(f,'rb').read()
    big(P+rf'\{T}_new.big',files); import shutil; [shutil.copy(P+r'\x0.5.rep',P+rf'\{T}_{t}.rep') for t in ('old','new')]
    for n in names: print(n,F[n][0],where[n])
