"""gla_testarm.py: files(F) puts the new GLA arms dealer into a set of game files: models, pictures, size, exit, chimney smoke and flare of every object that shows it, and the computer's building lists (gla_aiplace.py).
three(F) does it for all three new GLA buildings (command center, barracks, arms dealer). Run alone it checks the result; nothing is started, the test in the game is done for all sides together"""
import sys, os, re; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../vehicles']; import w3d, gla_testbar as BAR, gla_testb as TB, gla_aiplace as AP, testwf; OA=TB.W+'gla/outarm/'
ALL=tuple((f,o.replace('CommandCenter','ArmsDealer')) for f,o in TB.ALL)+(('factionbuilding','GLAArmsDealerNoHole'),)
SIZE=(('GeometryMajorRadius','53.0'),('GeometryMinorRadius','71.0'),('GeometryHeight','42.0'),('UnitCreatePoint','X:-20.0 Y:-15.0 Z:0.0'),('NaturalRallyPoint','X: 53.0 Y:-15.0 Z:0.0'))
PUFF=('ZHStack ZHStackSmoke','ZHFurn ZHStackSmoke','ZHKiln ZHStackSmoke','ZHFlare ZHGasFlare'); STATE=r'(?ms)^[ \t]*(?:Default)?ConditionState[^\n]*\n.*?^[ \t]*End\b'
def block(s,o): a=re.search(rf'(?m)^Object\s+{o}\b',s).start(); return a,re.search(r'(?m)^End\b',s[a:]).end()+a
def files(F=None):
    """F: an archive whose own data files are to be changed instead of the game's"""
    R={('Art\\W3D\\' if n.endswith('.w3d') else 'Art\\Textures\\')+n:open(OA+n,'rb').read() for n in os.listdir(OA)}; L={k.lower():k for k in F or {}}; get=lambda k:(R[L.get(k,k)] if L.get(k,k) in R else F[L[k]] if k in L else w3d.data(k)).decode('latin1')
    def smoke(m):
        """chimney smoke and flare in the undamaged states, in place of the small steam and smoke of the old building"""
        t=m[0]
        if 'ADJUST_HEIGHT' in t or not re.search(r'(?mi)^\s*Model\s*=\s*UBArmDl?E?(?:al|G)(?:_N|_S|_SN|_NS|N|S|SN|NS)?\s*(?:;[^\n]*)?$',t): return t
        t=re.sub(r'(?m)^[ \t]*ParticleSysBone[^\n]*\n','',t); i=t.rindex('\n')+1; global N_; N_+=1; return t[:i]+''.join(f'      ParticleSysBone = {x}\r\n' for x in PUFF)+t[i:]
    global N_
    for f,o in ALL:
        k=f'data\\ini\\object\\{f}.ini'; s=get(k); a,e=block(s,o); b=s[a:e]
        for w,v in SIZE: b,n=re.subn(rf'(?m)^(\s*{w}\s*=\s*)[^;\r\n]*',lambda m:m[1]+v,b); assert n==1 or 'Fake' in o and w in ('UnitCreatePoint','NaturalRallyPoint'),(o,w,n)
        N_=0; b=re.sub(STATE,smoke,b); assert N_==(4 if 'NoHole' in o else 8),(o,N_); R[L.get(k,k)]=(s[:a]+b+s[e:]).encode('latin1')
    R[L.get(AP.AI,AP.AI)]=AP.places(get(AP.AI),lambda *_:None).encode('latin1'); k='Data\\INI\\ParticleSystem\\zhbuildings.ini'; R[L.get(k.lower(),k)]=testwf.particles(); return R
def three(F): F=BAR.both(F); F.update(files(F)); return F
def check(R):
    import model as M, numpy as np; low={k.lower():k for k in R}; bad=0; ps=(w3d.data('data\\ini\\particlesystem.ini').decode('latin1')+testwf.particles().decode('latin1')).lower()
    for k,v in R.items():
        if not k.lower().endswith('.w3d'): continue
        m=M.Model('ubarmdeal',v); own={t.lower().replace('.tga','.dds') for x in m.mesh for t in x.tex if t.lower().startswith('zhb')}; miss=[t for t in own if 'art\\textures\\'+t not in low]
        if miss or not all(np.isfinite(x.v).all() for x in m.mesh): bad+=1; print('BAD',k,miss)
    seen=set()
    for f,o in ALL:
        s=R[low[f'data\\ini\\object\\{f}.ini']].decode('latin1'); a,e=block(s,o)
        for t in re.findall(STATE,s[a:e]):
            t=re.sub(r';[^\n]*','',t); q=re.search(r'(?i)Model\s*=\s*(\S+)',t)
            if not q or q[1].lower()=='none': continue
            n=q[1].lower(); d=low.get(f'art\\w3d\\{n}.w3d'); m=M.Model(n,R[d] if d else None); names={x[0].lower() for x in m.bones}; seen.add((n,bool(d)))
            l=[x for x in re.findall(r'ParticleSysBone\s*=\s*(\S+)',t) if x.lower() not in names]+[x for _,x in re.findall(r'ParticleSysBone\s*=\s*(\S+)\s+(\S+)',t) if 'particlesystem '+x.lower() not in ps]+[x for x in re.findall(r'(?i)Animation\s*=\s*(\S+)',t) for h,an in [x.lower().split('.')] if not any(i==0x200 and y[12:28].split(b'\0')[0].lower()==an.encode() and y[28:44].split(b'\0')[0].lower()==h.encode() for i,_,y in (m if an==n else M.Model(an,R.get(low.get(f'art\\w3d\\{an}.w3d')))).top)]
            bad+=bool(l); l and print('BAD',o,n,l)
        if o=='GLAArmsDealer': print([x.strip() for x in s[a:e].split('\n') if re.search(r'^\s*(Geometry|UnitCreate|NaturalR|FactoryExit)',x)])
    print('models asked for',len(seen),'still the original:',sorted(n for n,d in seen if not d)); print('files',len(R),'wrong',bad); return bad
if __name__=='__main__': F=three({}); check(F); print(len(F),'files for all three GLA buildings; the same again:',{k:v for k,v in three(F).items() if F[k]!=v}.keys())
