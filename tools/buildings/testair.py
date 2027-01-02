"""testair.py: airfiles(F) puts the new American airfield into a set of game files: models, pictures, the four data objects (size, 8 places) and the computer's building lists.
Run alone it checks the result; the test in the game is done for all sides together. The way of the jets along the taxi line needs our engine (ParkingPlaceBehavior.cpp, Runway1Taxi2A ...)"""
import sys, os, re; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../vehicles']; import numpy as np, w3d, model as M, aiplace
OA=H+'/../perf/work/airg/out/'; AN=('AmericaAirfield','AirF_AmericaAirfield','Lazr_AmericaAirfield','SupW_AmericaAirfield'); AFI=('factionbuilding','airforcegeneral','lasergeneral','superweapongeneral')
BONES=[f'Runway{c}{w.replace("#",str(r))}' for r in (1,2,3,4) for c in (1,2) for w in ('Parking#','Park#Han','Prep#')]+[f'Runway{c}Taxi{r}{k}' for r in (2,3,4) for c in (1,2) for k in 'AB']
def span(s,o): a=re.search(rf'(?m)^Object\s+{o}\b',s).start(); return a,re.search(r'(?m)^End\b',s[a:]).end()+a
def airfiles(F=None):
    R={('Art\\W3D\\' if n.endswith('.w3d') else 'Art\\Textures\\')+n:open(OA+n,'rb').read() for n in os.listdir(OA)}; L={k.lower():k for k in F or {}}; get=lambda k:(F[L[k]] if k in L else w3d.data(k)).decode('latin1')
    for f,o in zip(AFI,AN):
        k=f'data\\ini\\object\\{f}.ini'; s=get(k); a,e=span(s,o); b=s[a:e]
        for w,v in (('GeometryMajorRadius','132.0'),('GeometryMinorRadius','92.0'),('NumRows','4')): b,n=re.subn(rf'(?m)^(\s*{w}\s*=\s*)[^;\r\n]*',lambda m:m[1]+v,b); assert n==1,(f,w,n)
        new=[x for x in BONES if not re.search(rf'(?mi)ExtraPublicBone\s*=\s*{x}\b',b)]; b,n=re.subn(r'(?m)^(\s*ExtraPublicBone\s*=\s*)HeliPark01[^\n]*\n',lambda m:m[0]+''.join(f'{m[1]}{x}\r\n' for x in new),b); assert n==1,(f,n)
        R[L.get(k,k)]=(s[:a]+b+s[e:]).encode('latin1')
    R[L.get(aiplace.AI,aiplace.AI)]=aiplace.places(get(aiplace.AI),lambda *_:None).encode('latin1'); return R
def check(R):
    low={k.lower() for k in R}; bad=0
    for k,v in R.items():
        if not k.lower().endswith('.w3d'): continue
        m=M.Model('abarfrccmd',v); miss=[t for x in m.mesh for t in x.tex if t.lower().startswith('zhb') and 'art\\textures\\'+t.lower().replace('.tga','.dds') not in low]; w=[x.name for x in m.mesh if len(x.v)>65535 or not np.isfinite(x.v).all()]
        if miss or w: bad+=1; print('BAD',k,miss,w)
        if re.search(r'abarfrccmd(_[a-z]+)?\.w3d$',k.lower()) and not re.search(r'_a\d|_ab',k.lower()):
            P={b[0]:b[2] for b in m.bones}; l=[x for x in BONES+['RunwayStart1','RunwayStart2','RunwayEnd1','RunwayEnd2','HeliPark01'] if x.upper() not in P]; bad+=bool(l); l and print('BAD',k,l)
            fwd=[round(float(np.degrees(np.arctan2(P[x.upper()][1,0],P[x.upper()][0,0])))) for x in BONES if 'Parking' in x]; bad+=fwd!=[0,0]+[-90]*6; fwd!=[0,0]+[-90]*6 and print('BAD',k,fwd)
    for f,o in zip(AFI,AN):
        s=R[f'data\\ini\\object\\{f}.ini'].decode('latin1'); a,e=span(s,o); b=s[a:e]
        for st in re.finditer(r'(?ms)^\s*(?:DefaultConditionState|ConditionState)[^\n]*\n(.*?)^\s*End\b',b):
            q=re.search(r'Model\s*=\s*(\S+)',st[1]); B=re.findall(r'ParticleSysBone\s*=\s*(\S+)',st[1]); d=q and R.get('Art\\W3D\\'+q[1].lower()+'.w3d')
            if d and B:
                names=[x[0].lower() for x in M.Model(q[1].lower(),d).bones]; old=[x[0].lower() for x in M.Model(q[1].lower()).bones]; l=[x for x in B if x.lower() in old and x.lower() not in names]; bad+=bool(l); l and print('BAD',o,q[1],l)
        if f=='factionbuilding': print([x.strip() for x in b.split('\n') if re.search(r'^\s*(Geometry|Num(Rows|Cols|Door)|BuildCost)|Runway1(Taxi|Parking)',x)])
    print('files',len(R),'wrong',bad); return bad
if __name__=='__main__': check(airfiles()); aiplace.places(w3d.data(aiplace.AI).decode('latin1'))
