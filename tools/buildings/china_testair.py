"""china_testair.py: chairfiles(F) puts the new Chinese airfield into a set of game files: models, pictures, the five data objects (size, 8 places, height of the platform) and the computer's building lists.
Chains like the others: F.update(china_testair.chairfiles(F)). Run alone it checks the result; no test in the game here.
LandingDeckHeightOffset only works with the small change in ParkingPlaceBehavior::reserveSpace (the jets must not get OBJECT_STATUS_DECK_HEIGHT_OFFSET there, that switches on the code of the aircraft carrier)"""
import sys, os, re; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../vehicles']; import numpy as np, w3d, model as M, china_aiplace; from testair import BONES, span
OC=H+'/../perf/work/chairg/out/'; CN=('ChinaAirfield','Nuke_ChinaAirfield','Infa_ChinaAirfield','Tank_ChinaAirfield','Boss_Airfield'); CFI=('factionbuilding','nukegeneral','infantrygeneral','tankgeneral','bossgeneral')
SIZE=(('GeometryMajorRadius','134.0'),('GeometryMinorRadius','95.0'),('NumRows','4')); MAIN=r'nbairfield(_[dnse]+)?$'
def deck():
    """how high the floor of the exported model lies over the ground, 0 when the platform was left out (LIFT=0)"""
    m=M.Model('nbairfield',open(OC+'nbairfield.w3d','rb').read()); z=next(b[2][2,3] for b in m.bones if b[0]=='HELIPARK01'); return round(float(z-44.25+.4),1) if z>45 else 0
def chairfiles(F=None):
    R={('Art\\W3D\\' if n.endswith('.w3d') else 'Art\\Textures\\')+n:open(OC+n,'rb').read() for n in os.listdir(OC)}; L={k.lower():k for k in F or {}}; get=lambda k:(F[L[k]] if k in L else w3d.data(k)).decode('latin1'); h=deck()
    for f,o in zip(CFI,CN):
        k=f'data\\ini\\object\\{f}.ini'; s=get(k); a,e=span(s,o); b=s[a:e]
        for w,v in SIZE: b,n=re.subn(rf'(?m)^(\s*{w}\s*=\s*)[^;\r\n]*',lambda m:m[1]+v,b); assert n==1,(f,w,n)
        new=[x for x in BONES if not re.search(rf'(?mi)ExtraPublicBone\s*=\s*{x}\b',b)]; b,n=re.subn(r'(?m)^([ \t]*ExtraPublicBone\s*=\s*)HeliPark01[^\n]*\n',lambda m:m[0]+''.join(f'{m[1]}{x}\r\n' for x in new),b); assert n==1,(f,n)
        if h and 'LandingDeckHeightOffset' not in b: b,n=re.subn(r'(?m)^([ \t]*)ApproachHeight(\s*=)[^\n]*\n',lambda m:m[0]+f'{m[1]}LandingDeckHeightOffset = {h}\r\n',b); assert n==1,(f,n)
        R[L.get(k,k)]=(s[:a]+b+s[e:]).encode('latin1')
    R[L.get(china_aiplace.AI,china_aiplace.AI)]=china_aiplace.places(get(china_aiplace.AI),lambda *_:None).encode('latin1'); return R
def check(R):
    low={k.lower() for k in R}; bad=0
    for k,v in R.items():
        if not k.lower().endswith('.w3d'): continue
        f=k.split('\\')[-1][:-4].lower(); m=M.Model(f,v); miss=[t for x in m.mesh for t in x.tex if t.lower().startswith('zhb') and 'art\\textures\\'+t.lower().replace('.tga','.dds') not in low]; w=[x.name for x in m.mesh if len(x.v)>65535 or not np.isfinite(x.v).all()]
        if miss or w: bad+=1; print('BAD',k,miss,w)
        if re.fullmatch(MAIN,f):
            P={b[0]:b[2] for b in m.bones}; l=[x for x in BONES+['RunwayStart1','RunwayStart2','RunwayEnd1','RunwayEnd2','HeliPark01'] if x.upper() not in P]; bad+=bool(l); l and print('BAD',k,l)
            fwd=[round(float(np.degrees(np.arctan2(P[x.upper()][1,0],P[x.upper()][0,0])))) for x in BONES if 'Parking' in x]; bad+=fwd!=[0,0]+[-90]*6; fwd!=[0,0]+[-90]*6 and print('BAD',k,fwd)
    for f,o in zip(CFI,CN):
        s=R[f'data\\ini\\object\\{f}.ini'].decode('latin1'); a,e=span(s,o); b=s[a:e]
        for st in re.finditer(r'(?ms)^\s*(?:DefaultConditionState|ConditionState)[^\n]*\n(.*?)^\s*End\b',b):
            q=re.search(r'Model\s*=\s*(\S+)',st[1]); B=re.findall(r'ParticleSysBone\s*=\s*(\S+)',st[1]); d=q and R.get('Art\\W3D\\'+q[1].lower()+'.w3d')
            if d and B:
                names=[x[0].lower() for x in M.Model(q[1].lower(),d).bones]; old=[x[0].lower() for x in M.Model(q[1].lower()).bones]; l=[x for x in B if x.lower() in old and x.lower() not in names]; bad+=bool(l); l and print('BAD',o,q[1],l)
        print(o,[' '.join(x.split(';')[0].split()) for x in b.split('\n') if re.search(r'^\s*(Geometry(Ma|Mi)|Num(Rows|Cols)|LandingDeck)|Runway1(Taxi2A|Parking4)',x)])
    print('files',len(R),'KB',sum(map(len,R.values()))//1024,'wrong',bad); return bad
if __name__=='__main__': check(chairfiles())
