"""testgreen.py: greenfiles(F): wind turbines and solar fields of the US and China for a set of game files: models, pictures, two-line objects, build buttons, names.
US bulldozer: the two free buttons (10, 12). China has one free button (13): it opens a second page of buttons, the way the GLA worker of the game switches to its fake buildings"""
import os, re, struct, sys; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../vehicles']; import w3d; OP=H+'/../perf/work/green/out/'
# name: object, side, price, power, seconds, health, half width, half depth, height, speed of the fan, text, explanation
WHAT=dict(uswind=('ZHB_AmericaWindTurbine','America',400,2,6,500,6,6,88,.45,'Wind Turbine','Cheap power: +2. Small, but easy to knock down.'),ussun=('ZHB_AmericaSolarField','America',600,3,8,600,24,17,11,0,'Solar Field','Quiet power: +3. Needs no fuel and does not explode.'),
  cnwind=('ZHB_ChinaWindTower','China',400,3,6,600,8,8,92,.45,'Wind Tower','Cheap power: +3. Small, but easy to knock down.'),cnsun=('ZHB_ChinaSolarTerrace','China',600,5,8,900,21,17,28,0,'Solar Terraces','Quiet power: +5. Needs no fuel and does not explode.'))
def obj(w):
    n,side,cost,power,sec,hp,a,b,h,fan,*_=WHAT[w]; C=[]; m='ZHB_'+w.upper()
    for site in (0,1):
        for night in (0,1):
            for snow in (0,1):
                for d,c in (('','') ,('d','DAMAGED'),('e','REALLYDAMAGED' if site else 'REALLYDAMAGED RUBBLE')):
                    s=('d' if d=='d' else 'e' if d=='e' else '')+('n' if night else '')+('s' if snow else ''); f=m+('_'+s.upper() if s else ''); k=' '.join(x for x in (('AWAITING_CONSTRUCTION PARTIALLY_CONSTRUCTED ACTIVELY_BEING_CONSTRUCTED' if site else ''),'NIGHT' if night else '','SNOW' if snow else '',c) if x) or 'NONE'
                    C+=[f'    ConditionState = {k}',f'      Model = {f}']+([f'      Animation = {f}.{f}','      AnimationMode = LOOP',f'      AnimationSpeedFactorRange = {fan*(.5 if d else 1)} {fan*(.5 if d else 1)}'] if fan and d!='e' and not site else [])+(['      Flags = ADJUST_HEIGHT_BY_CONSTRUCTION_PERCENT'] if site else [])
                    if d and not site: C+=[f'      ParticleSysBone = Smoke01 SmolderingSmoke',f'      ParticleSysBone = Smoke02 SmolderingSmoke']
                    C.append('    End')
    draw='\n'.join(C)
    return f'''Object {n}
  SelectPortrait = ZHB_{w}_L
  ButtonImage = ZHB_{w}
  Draw = W3DModelDraw ModuleTag_01
    OkToChangeModelColor = Yes
{draw}
  End
  PlacementViewAngle = -45
  DisplayName = OBJECT:ZHB_{w}
  Side = {side}
  EditorSorting = STRUCTURE
  BuildCost = {cost}
  BuildTime = {sec:.1f}
  EnergyProduction = {power}
  VisionRange = 150.0
  ShroudClearingRange = 150
  ArmorSet
    Conditions = None
    Armor = StructureArmor
    DamageFX = StructureDamageFXNoShake
  End
  CommandSet = ZHB_GreenPowerCommandSet
  ExperienceValue = 50 50 50 50
  VoiceSelect = {'ColdFusionReactorSelect' if side=='America' else 'NuclearReactorSelect'}
  SoundOnDamaged = BuildingDamagedStateLight
  SoundOnReallyDamaged = BuildingDestroy
  UnitSpecificSounds
    UnderConstruction = UnderConstructionLoop
  End
  RadarPriority = STRUCTURE
  KindOf = PRELOAD STRUCTURE SELECTABLE IMMOBILE SCORE CAPTURABLE FS_POWER MP_COUNT_FOR_VICTORY
  Body = StructureBody ModuleTag_02
    MaxHealth = {hp:.1f}
    InitialHealth = {hp:.1f}
    SubdualDamageCap = {hp+200}
    SubdualDamageHealRate = 500
    SubdualDamageHealAmount = 100
  End
  Behavior = BaseRegenerateUpdate ModuleTag_03
  End
  Behavior = DestroyDie ModuleTag_04
  End
  Behavior = CreateObjectDie ModuleTag_05
    CreationList = OCL_SmallStructureDebris
  End
  Behavior = FXListDie ModuleTag_06
    DeathFX = FX_StructureSmallDeath
  End
  Behavior = FlammableUpdate ModuleTag_07
    AflameDuration = 5000
    AflameDamageAmount = 5
    AflameDamageDelay = 500
  End
  Behavior = TransitionDamageFX ModuleTag_08
    DamagedParticleSystem1 = Bone:None RandomBone:No PSys:StructureTransitionSmallSmoke
    ReallyDamagedParticleSystem1 = Bone:None RandomBone:No PSys:StructureTransitionSmallSmoke
    ReallyDamagedParticleSystem2 = Bone:None RandomBone:No PSys:StructureTransitionSmallExplosion
  End
  Geometry = BOX
  GeometryMajorRadius = {a:.1f}
  GeometryMinorRadius = {b:.1f}
  GeometryHeight = {h:.1f}
  GeometryIsSmall = No
  Shadow = SHADOW_VOLUME
  BuildCompletion = PLACED_BY_PLAYER
End
'''
def csf(d,new):
    """adds texts to the game's table"""
    n,m=struct.unpack_from('<II',d,8); b=b''.join(b' LBL'+struct.pack('<II',1,len(k))+k.encode()+b' RTS'+struct.pack('<I',len(t))+bytes(x^255 for x in t.encode('utf-16le')) for k,t in new.items()); return d[:8]+struct.pack('<II',n+len(new),m+len(new))+d[16:]+b
def greenfiles(F=None):
    F=F or {}; low={k.lower():k for k in F}; R={}
    def get(n): return F[low[n.lower()]] if n.lower() in low else w3d.data(n.lower())
    R.update({('Art\\W3D\\' if n.endswith('.w3d') else 'Art\\Textures\\')+n:open(OP+n,'rb').read() for n in os.listdir(OP)})
    if 'art\\textures\\zhb_glow.dds' not in {k.lower() for k in F or {}}: R['Art\\Textures\\zhb_glow.dds']=open(H+'/../perf/work/hq/out/zhb_glow.dds','rb').read()
    R['Data\\INI\\Object\\ZHBGreen.ini']='\n'.join(map(obj,WHAT)).replace('\n','\r\n').encode('latin1')
    K='Data\\INI\\CommandButton.ini'; S='Data\\INI\\CommandSet.ini'; U='Data\\INI\\Upgrade.ini'; T={}
    b=get(K).decode('latin1'); c=get(S).decode('latin1'); u=get(U).decode('latin1'); add=''
    for w,(n,side,cost,power,*_,name,help_) in WHAT.items():
        add+=f'CommandButton Command_Construct_{n}\n  Command = DOZER_CONSTRUCT\n  Object = {n}\n  TextLabel = CONTROLBAR:ZHB_{w}\n  ButtonImage = ZHB_{w}\n  ButtonBorderType = BUILD\n  DescriptLabel = CONTROLBAR:ZHB_{w}_Help\nEnd\n'; T.update({f'OBJECT:ZHB_{w}':name,f'CONTROLBAR:ZHB_{w}':name,f'CONTROLBAR:ZHB_{w}_Help':help_})
    for k,img,t,h in (('More','ZHB_cnwind','Green Power','Wind tower and solar terraces'),('Back','SNReactor','Back','All other buildings')):
        add+=f'CommandButton Command_ZHB_{k}\n  Command = OBJECT_UPGRADE\n  Upgrade = Upgrade_ZHB_{k}\n  TextLabel = CONTROLBAR:ZHB_{k}\n  ButtonImage = {img}\n  ButtonBorderType = UPGRADE\n  DescriptLabel = CONTROLBAR:ZHB_{k}_Help\nEnd\n'; T.update({f'CONTROLBAR:ZHB_{k}':t,f'CONTROLBAR:ZHB_{k}_Help':h}); u+=f'\nUpgrade Upgrade_ZHB_{k}\n  Type = OBJECT\n  BuildTime = 0.0\n  BuildCost = 0\n  ButtonImage = {img}\nEnd\n'.replace('\n','\r\n')
    def sets(m):
        n,t=m[1],m[2]
        if n.startswith(('AmericaDozer','AirF_America','Lazr_America','SupW_America')) and n.endswith('DozerCommandSet'): free=(10,12); q=[f'Command_Construct_{WHAT[w][0]}' for w in ('uswind','ussun')]
        elif re.match(r'(Nuke_|Infa_|Tank_|)ChinaDozerCommandSet$',n): free=(13,); q=['Command_ZHB_More']
        else: return m[0]
        assert not any(re.search(rf'(?m)^\s*{i}\s*=',t) for i in free),n; hit.append(n); return f'CommandSet {n}{t}'+''.join(f' {i} = {x}\r\n' for i,x in zip(free,q))+'End'
    hit=[]; c=re.sub(r'(?ms)^CommandSet (\S*DozerCommandSet)\b(.*?)^End\b',sets,c); assert len(hit)==8,hit
    c+='\r\nCommandSet ZHB_GreenPowerCommandSet\r\n 14 = Command_Sell\r\nEnd\r\n\r\nCommandSet ZHB_ChinaGreenPage\r\n 1 = Command_Construct_ZHB_ChinaWindTower\r\n 2 = Command_Construct_ZHB_ChinaSolarTerrace\r\n 13 = Command_ZHB_Back\r\n 14 = Command_DisarmMinesAtPosition\r\nEnd\r\n'
    R[K]=(b+'\r\n'+add.replace('\n','\r\n')).encode('latin1'); R[S]=c.encode('latin1'); R[U]=u.encode('latin1')
    for f in ('chinavehicle','infantrygeneral','nukegeneral','tankgeneral'):     # the Chinese bulldozers can turn the page
        p=f'Data\\INI\\Object\\{f}.ini'; s=get(p).decode('latin1'); k=[0]
        def doz(m):
            n=m[1]; t=m[2]; cs=re.search(r'(?m)^\s*CommandSet\s*=\s*(\S+)',t)[1]; i=re.search(r'(?m)^\s*Geometry\s*=',t).start(); k[0]+=1
            return f'Object {n}{t[:i]}  Behavior = CommandSetUpgrade ModuleTag_ZHB1\r\n    TriggeredBy = Upgrade_ZHB_More\r\n    RemovesUpgrades = Upgrade_ZHB_Back\r\n    CommandSet = ZHB_ChinaGreenPage\r\n  End\r\n  Behavior = CommandSetUpgrade ModuleTag_ZHB2\r\n    TriggeredBy = Upgrade_ZHB_Back\r\n    RemovesUpgrades = Upgrade_ZHB_More Upgrade_ZHB_Back\r\n    CommandSet = {cs}\r\n  End\r\n'+('' if re.search(r'Behavior\s*=\s*ProductionUpdate',t) else '  Behavior = ProductionUpdate ModuleTag_ZHB3\r\n    MaxQueueEntries = 1\r\n  End\r\n')+t[i:]+'End'
        s=re.sub(r'(?ms)^Object (\S*ChinaVehicleDozer)\b(.*?)^End\b',doz,s); assert k[0]==1,(f,k); R[p]=s.encode('latin1')
    R['Data\\English\\generals.csf']=csf(get('Data\\English\\generals.csf'),T)
    R['Data\\INI\\MappedImages\\HandCreated\\ZHBGreen.ini']=''.join(f'MappedImage {n}\r\n  Texture = zhb_icons.tga\r\n  TextureWidth = 256\r\n  TextureHeight = 256\r\n  Coords = Left:{x} Top:{y} Right:{x+a} Bottom:{y+b}\r\n  Status = NONE\r\nEnd\r\n' for i,w in enumerate(WHAT) for n,x,y,a,b in ((f'ZHB_{w}',i*62,0,60,48),(f'ZHB_{w}_L',(i%2)*124,50+(i//2)*100,122,98))).encode()
    return R
if __name__=='__main__':
    R=greenfiles(); print(len(R),'files',[k for k in R if not k.startswith('Art')])
