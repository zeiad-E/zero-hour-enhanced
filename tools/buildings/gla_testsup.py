"""gla_testsup.py: files(F) gives the new GLA supply stash as game files: models and pictures only. Size, exits, docking and every data file stay the game's own (1x), so nothing else changes.
Run alone it checks the files; nothing is started, the test in the game is done for all sides together"""
import sys, os, re; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../vehicles']; import w3d, gla_testb as TB; OS_=TB.W+'gla/outsup/'
ALL=tuple((f,o.replace('CommandCenter','SupplyStash')) for f,o in TB.ALL); STATE=r'(?ms)^[ \t]*(?:Default)?ConditionState[^\n]*\n.*?^[ \t]*End\b'
def files(F=None): return {('Art\\W3D\\' if n.endswith('.w3d') else 'Art\\Textures\\')+n:open(OS_+n,'rb').read() for n in sorted(os.listdir(OS_))}
def check(R):
    import model as M, numpy as np; low={k.lower():k for k in R}; bad=0; seen=set()
    for k,v in R.items():
        if not k.lower().endswith('.w3d'): continue
        n=k.split('\\')[-1][:-4]; m=M.Model(n,v); o=M.Model(n); own={t.lower().replace('.tga','.dds') for x in m.mesh for t in x.tex if t.lower().startswith('zhb')}; miss=[t for t in own if 'art\\textures\\'+t not in low]; P=np.concatenate([x.v@x.world[:3,:3].T+x.world[:3,3] for x in m.mesh if x.name not in ('GLOW','SHADOW')])
        if miss or [b[:2] for b in m.bones]!=[b[:2] for b in o.bones] or not all(np.isfinite(x.v).all() for x in m.mesh) or abs(P[:,:2]).max()>43 or [x for x in m.top if x[0]==0x200]!=[x for x in o.top if x[0]==0x200]: bad+=1; print('BAD',n,miss,P.min(0).round(1).tolist(),P.max(0).round(1).tolist())
        if n in ('ubsupply','ubspplyeg'): print(n,'from',P.min(0).round(1).tolist(),'to',P.max(0).round(1).tolist())
    for f,o in ALL:
        s=w3d.data(f'data\\ini\\object\\{f}.ini').decode('latin1'); a=re.search(rf'(?m)^Object\s+{o}\b',s).start(); e=re.search(r'(?m)^End\b',s[a:]).end()+a
        for t in re.findall(STATE,s[a:e]):
            t=re.sub(r';[^\n]*','',t); q=re.search(r'(?i)Model\s*=\s*(\S+)',t)
            if not q or q[1].lower()=='none': continue
            n=q[1].lower(); d=low.get(f'art\\w3d\\{n}.w3d'); m=M.Model(n,R[d] if d else None); names={x[0].lower() for x in m.bones}; seen.add((n,bool(d)))
            l=[x for x in re.findall(r'ParticleSysBone\s*=\s*(\S+)',t) if x.lower() not in names]+[x for x in re.findall(r'(?i)Animation\s*=\s*(\S+)',t) for h,an in [x.lower().split('.')] if not any(i==0x200 for i,_,y in (m if an==n else M.Model(an)).top)]
            was=M.Model(n); wn={x[0].lower() for x in was.bones}; l=[x for x in l if '.' in x or x.lower() in wn]                    # what the original lacks as well is not ours
            bad+=bool(l); l and print('BAD',o,n,l)
    print('objects',len(ALL),'models asked for',len(seen),'still the original:',sorted(n for n,d in seen if not d)); print('files',len(R),'wrong',bad); return bad
if __name__=='__main__': sys.exit(bool(check(files())))
