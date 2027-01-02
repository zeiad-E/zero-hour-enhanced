"""testwf.py: wffiles(F) puts the new American war factory into a set of game files: models, pictures, the four data objects (size, exit, chimney smoke, flare) and the computer's building lists.
Run alone it checks the result; the test in the game is done for all sides together"""
import sys, os, re; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../vehicles']; import w3d, model as M, aiplace
W=H+'/../perf/work/'; OW=W+'wfg/out/'; WN=('AmericaWarFactory','AirF_AmericaWarFactory','Lazr_AmericaWarFactory','SupW_AmericaWarFactory'); WFI=('factionbuilding','airforcegeneral','lasergeneral','superweapongeneral')
SMOKE=('Smoke01 ZHStackSmoke','Smoke02 ZHStackSmoke','ExitStart ZHStackSmoke','ExitEnd ZHGasFlare')
def particles():
    """two effects of our own, made from the game's chimney smoke and flame; the engine reads every file in this folder"""
    s=w3d.data('data\\ini\\particlesystem.ini').decode('latin1'); out=''
    for new,old,ch in (('ZHStackSmoke','ChimneySmokeSmall',dict(Size='4.00 5.00',SizeRate='0.60 0.90',Lifetime='70.00 80.00',Alpha2='0.35 0.45 6',Alpha3='0.00 0.00 78',Color1='R:96 G:92 B:88 0',BurstDelay='5.00 8.00',DriftVelocity='X:0.10 Y:0.16 Z:0.45',VelOutward='0.00 0.30',VelOutwardOther='0.30 0.50')),
                       ('ZHGasFlare','GLAPowerPlantFlame',dict(Size='1.60 2.20',SizeRate='1.10 1.50',Lifetime='16.00 22.00',Color2='R:0 G:0 B:0 18',BurstDelay='2.00 2.00',Gravity='0.10',DriftVelocity='X:0.10 Y:0.16 Z:0.35'))):
        b=re.search(rf'(?ms)^ParticleSystem\s+{old}\b.*?^End',s)[0].replace(old,new,1)
        for k,v in ch.items(): b,n=re.subn(rf'(?m)^(\s*{k}\s*=\s*)[^\r\n]*',lambda m:m[1]+v,b); assert n==1,(old,k,n)
        out+=b+'\r\n'
    return out.encode('latin1')
def wffiles(F=None):
    R={('Art\\W3D\\' if n.endswith('.w3d') else 'Art\\Textures\\')+n:open(OW+n,'rb').read() for n in os.listdir(OW)}; R['Art\\Textures\\zhb_glow.dds']=open(W+'hq/out/zhb_glow.dds','rb').read(); L={k.lower():k for k in F or {}}
    get=lambda k:(F[L[k]] if k in L else w3d.data(k)).decode('latin1')
    for f,o in zip(WFI,WN):
        k=f'data\\ini\\object\\{f}.ini'; s=get(k); a=re.search(rf'(?m)^Object\s+{o}\b',s).start(); e=re.search(r'(?m)^End\b',s[a:]).end()+a; b=s[a:e]
        for w,v in (('GeometryMajorRadius','74.0'),('GeometryMinorRadius','94.0'),('GeometryHeight','68.0'),('UnitCreatePoint','X:10.0 Y:-68.0 Z:0.0'),('NaturalRallyPoint','X:74.0 Y:-68.0 Z:0.0')): b,n=re.subn(rf'(?m)^(\s*{w}\s*=\s*)[^;\r\n]*',lambda m:m[1]+v,b); assert n==1,(f,w,n)
        b,n=re.subn(r'(?m)^\s*ParticleSysBone\s*=\s*Smoke0[12] SteamVent[^\n]*\n','',b); assert n==2,(f,n)
        for m in ('ABWarFact','ABWarFact_N','ABWarFact_S','ABWarFact_NS'): b,n=re.subn(rf'(?m)^(\s*Animation\s*=\s*{m}\.{m}\s*\n\s*AnimationMode\s*=\s*LOOP[^\n]*\n)(?=\s*End)',lambda q:q[1]+''.join(f'      ParticleSysBone = {x}\r\n' for x in SMOKE),b,count=1); assert n==1,(f,m,n)
        R[L.get(k,k)]=(s[:a]+b+s[e:]).encode('latin1')
    R[L.get(aiplace.AI,aiplace.AI)]=aiplace.places(get(aiplace.AI),lambda *_:None).encode('latin1'); R['Data\\INI\\ParticleSystem\\zhbuildings.ini']=particles(); return R
def check(R):
    low={k.lower():k for k in R}; bad=0
    for k,v in R.items():
        if not k.lower().endswith('.w3d'): continue
        m=M.Model('abwarfact',v); own={t.lower().replace('.tga','.dds') for x in m.mesh for t in x.tex if t.lower().startswith('zhb')}; miss=[t for t in own if 'art\\textures\\'+t not in low]; n=[len(x.v) for x in m.mesh if len(x.v)>65535]
        if miss or n or not all(__import__('numpy').isfinite(x.v).all() for x in m.mesh): bad+=1; print('BAD',k,miss,n)
    for f,o in zip(WFI,WN):
        s=R[f'data\\ini\\object\\{f}.ini'].decode('latin1'); a=re.search(rf'(?m)^Object\s+{o}\b',s).start(); b=s[a:a+re.search(r'(?m)^End\b',s[a:]).end()]
        for st in re.finditer(r'(?ms)^\s*(?:DefaultConditionState|ConditionState)[^\n]*\n(.*?)^\s*End\b',b):
            q=re.search(r'Model\s*=\s*(\S+)',st[1]); B=re.findall(r'ParticleSysBone\s*=\s*(\S+)',st[1])
            if q and B: d=R.get('Art\\W3D\\'+q[1].lower()+'.w3d'); names={x[0].lower() for x in M.Model(q[1].lower(),d).bones}; l=[x for x in B if x.lower() not in names]; bad+=bool(l); l and print('BAD',o,q[1],l)
        if f=='factionbuilding': print([x.strip() for x in b.split('\n') if re.search(r'^\s*(Geometry|UnitCreate|NaturalR|FactoryExit)|ZH',x)])
    print('files',len(R),'wrong',bad); return bad
if __name__=='__main__': check(wffiles())
