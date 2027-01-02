"""gla_aiplace.py: room for the bigger GLA buildings in the computer's building lists (default\\aidata.ini), with the engine's rule as worked out in aiplace.py.
places(text) -> the text with new places for all GLA sides: what stands too close to a command center, barracks or arms dealer is pushed away as little as possible; the command center stays"""
import re, math, numpy as np, aiplace as A
AI=A.AI; NEW={'GLACommandCenter':(78,78),'GLABarracks':(47,53),'GLAArmsDealer':(53,71)}
def places(s,log=print):
    keep=A.NEW; A.NEW=NEW                                                             # aiplace.size() reads the sizes from there
    try: return places_(s,log)
    finally: A.NEW=keep
def places_(s,log):
    G=A.objects(); H=[*re.finditer(r'(?mi)^[ \t]*SkirmishBuildList[ \t]+(\S+)',s)]; new=[]; big=lambda q:any(k in q['n'] for k in NEW)
    for a,z in zip(H,[x.start() for x in H[1:]]+[len(s)]):
        if not a[1].startswith('GLA'): continue
        L=[]
        for m in re.finditer(r'(?ms)^[ \t]*Structure\s+(\S+)(.*?)^[ \t]*END\b',s[a.end():z],re.I): l=re.search(r'Location\s*=\s*X:\s*([-\d.]+)\s*Y:\s*([-\d.]+)',m[2],re.I); g=re.search(r'Angle\s*=\s*([-\d.]+)',m[2],re.I); o=a.end()+m.start(2); L.append(dict(n=m[1],at=np.array([float(l[1]),float(l[2])]),ang=math.radians(float(g[1])),pos=(o+l.start(),o+l.end())))
        old=[q['at'].copy() for q in L]; P=[(i,j) for i in range(len(L)) for j in range(i)]; was={p:A.rule(G,L[p[0]],L[p[1]],False)[0] for p in P}; want={p:0. if big(L[p[0]]) or big(L[p[1]]) else min(0.,was[p]) for p in P}; w=[0 if 'CommandCenter' in q['n'] else .5 if min(A.size(G,q['n'],True))>35 else 1. for q in L]
        before=sorted(round(v) for v in (A.rule(G,L[i],L[j])[0] for i,j in P if big(L[i]) or big(L[j])) if v<-.5); orig=sorted(round(v) for p,v in was.items() if v<-.5 and (big(L[p[0]]) or big(L[p[1]])))
        for _ in range(1500):
            worst=0
            for i,j in P:
                v,d=A.rule(G,L[i],L[j]); k=want[i,j]-v
                if k>.3 and w[i]+w[j]: worst=max(worst,k); L[i]['at']=L[i]['at']-d*(k+.1)*.5*w[i]/(w[i]+w[j]); L[j]['at']=L[j]['at']+d*(k+.1)*.5*w[j]/(w[i]+w[j])
            if worst<.5: break
        mv=[np.linalg.norm(q['at']-o) for q,o in zip(L,old)]; log(f'{a[1]}: {len(L)} buildings; too close in the original game {len(orig)} {orig[:4]}, with the new sizes {len(before)} {before[:4]}, left {worst:.1f}; moved {sum(m>1 for m in mv)}, farthest {max(mv):.0f} ({L[int(np.argmax(mv))]["n"]})')
        new+=[(q['pos'],f"Location = X:{q['at'][0]:.2f} Y:{q['at'][1]:.2f}") for q,m in zip(L,mv) if m>1]
    for (i,j),t in sorted(new,reverse=True): s=s[:i]+t+s[j:]
    return s
if __name__=='__main__':
    s=A.w3d.data(AI).decode('latin1'); t=places(s); d=[(x,y) for x,y in zip(s.split('\n'),t.split('\n')) if x!=y]; print(len(d),'lines changed; lines',len(s.split('\n')),len(t.split('\n'))); q=lambda t:re.search(r'(?ms)SkirmishBuildList America.*?(?=SkirmishBuildList China)',t)[0]; print('American list the same whether this runs before or after aiplace',q(A.places(t,lambda *_:None))==q(A.places(s,lambda *_:None)))
